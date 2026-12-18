#!/usr/bin/env bash
set -euo pipefail
git config user.name "ig-studio-bot"
git config user.email "bot@users.noreply.github.com"
git add -A pages rules queue inbox README.md
git diff --cached --quiet && exit 0
git commit -qm "${1:-update}"
for i in 1 2 3 4 5; do
  git pull --rebase -q && git push -q && exit 0
  sleep $((i*5))
done
exit 1
