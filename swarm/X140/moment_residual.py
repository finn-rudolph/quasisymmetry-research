"""Reconcile the two intermediate binormal expressions in moment.md §2."""
from contextlib import redirect_stdout
import importlib.util
import io
from pathlib import Path
import sys

import sympy as sp

def check_residual():
    path = Path(__file__).resolve().parent / "brief" / "moment_check.py"
    spec = importlib.util.spec_from_file_location("scalar_moment", path)
    mod = importlib.util.module_from_spec(spec)
    try:
        with redirect_stdout(io.StringIO()):
            spec.loader.exec_module(mod)
    except SystemExit as finish:
        if finish.code != 0:
            print("INCOMPLETE scalar calculation", finish.code)
            return 3
    if mod.rest != 2 or mod.on != 0:
        print("INCOMPLETE unexpected free coefficient or nonzero on-shell residual")
        return 3
    print("PASS scalar calculation leaves the binormal-square equation")
    derivative = sp.diff(mod.y * sp.diff(mod.E, mod.L), mod.L)
    if sp.cancel(mod.offshell + 16 * derivative) != 0:
        print("FAIL off-shell residual")
        return 1
    print("PASS difference is exactly -16 (y E')'")
    return 0

if __name__ == "__main__":
    sys.exit(check_residual())
