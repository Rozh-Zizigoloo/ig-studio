import json, os, re
import requests

MODEL = os.environ.get("LLM_MODEL") or "claude-sonnet-5-5"

def ask(system, user, search=False, max_tokens=8000):
    messages = [{"role": "user", "content": user}]
    out = []
    for _ in range(5):
        body = {"model": MODEL, "max_tokens": max_tokens, "system": system, "messages": messages}
        if search:
            body["tools"] = [{"type": "web_search_20250305", "name": "web_search", "max_uses": 6}]
        r = requests.post("https://api.anthropic.com/v1/messages", json=body, timeout=600,
                          headers={"x-api-key": os.environ["ANTHROPIC_API_KEY"],
                                   "anthropic-version": "2023-06-01"})
        if r.status_code >= 400:
            raise RuntimeError(f"LLM {r.status_code}: {r.text[:300]}")
        data = r.json()
        out += [b["text"] for b in data["content"] if b["type"] == "text"]
        if data.get("stop_reason") == "max_tokens":
            raise RuntimeError("LLM output truncated")
        if data.get("stop_reason") != "pause_turn":
            return "".join(out).strip()
        messages.append({"role": "assistant", "content": data["content"]})
    raise RuntimeError("LLM did not finish")

def parse_json(text):
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        raise ValueError("no JSON in model output")
    return json.loads(m.group(0))

def ask_json(system, user, **kw):
    return parse_json(ask(system + "\nOutput only one valid JSON object, no other text.", user, **kw))
