"""Development only: makes `import qslib` resolve to swarm/M39/qslib (first on sys.path), whatever the caller's
PYTHONPATH.  After the move of the package to the repository root this file is not needed (pytest qslib/tests)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
