#!/bin/bash
# Build, validate and audit the book. Pass source filters (e.g. 01/01) to limit the math check output.
cd "$(dirname "$0")"
python3 build.py && python3 validate.py; python3 check_math.py "$@"; python3 run_snippets.py; python3 audit.py | grep -v '^ABS'; python3 longest.py | tail -1; python3 tick.py
