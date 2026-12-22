#!/usr/bin/env bash
# Read-only with respect to the public repository. All temporary data is local to this directory.
# Light builds and symbolic replays have separate drivers and logs.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LEAN_NUM_THREADS=1
python3 -B compare.py | tee final-compare.log
python3 -B lexer.py | tee lean-lexer.log
python3 -B scan.py | tee final-scan.log
python3 -B check_generators.py | tee python-final.log
python3 -B index_check.py
python3 -B links.py
python3 -B references.py
python3 -B markdown_check.py
node math-check.cjs
python3 -B measure.py 36
node --disable-warning=MODULE_TYPELESS_PACKAGE_JSON diagram-check.mjs
python3 -B publication_check.py
