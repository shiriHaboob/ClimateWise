#!/bin/sh
# Install opt-in source checks in this clone, leaving other Git settings intact.
set -eu
cd "$(git rev-parse --show-toplevel)"
current=$(git config --get core.hooksPath || true)
case "$current" in
  .githooks) ;;
  "")
    for hook in "$(git rev-parse --git-path hooks)"/*; do
      case "$hook" in *.sample) continue ;; esac
      if [ -f "$hook" ]; then
        echo "Existing Git hooks found. Keep them and review setup with A first." >&2
        exit 1
      fi
    done ;;
  *) echo "A custom hooks path is active. No change made." >&2; exit 1 ;;
esac
test -f .githooks/pre-commit && test -f .githooks/pre-push || exit 1
sh scripts/check-source.sh --check-install
chmod +x .githooks/pre-commit .githooks/pre-push
git config --local core.hooksPath .githooks
echo "Local source checks enabled. Run course tests in Databricks before merging."
