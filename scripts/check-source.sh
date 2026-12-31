#!/bin/sh
set -eu
for python in python3 python py; do
    if command -v "$python" >/dev/null 2>&1 &&
       "$python" -c 'import sys; sys.exit(sys.version_info < (3,10))' >/dev/null 2>&1; then
        exec "$python" -B -m checks.hooks "$@"
    fi
done
echo "Source checks need Python 3.10+ on PATH. Ask A for help." >&2
exit 1
