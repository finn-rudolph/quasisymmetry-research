"""qslib: the shared library of the quasisymmetry project (small, essential, tested).

Modules (import the one you need; nothing heavy is imported here):
    qslib.exact       rational parsing, reduction mod p, rational reconstruction, sympy <-> flint
    qslib.msolve      msolve input writer, linter, runner, answer parser
    qslib.acceptance  the acceptance tests of PROBLEM_STATEMENT.md for a closed-form candidate (JAX, imported lazily)
    qslib.engines     reference jet engines (M35: symmetry line and axis-type point; M36: generic points) with a
                      regression suite

Policy and usage: qslib/README.md.
"""
