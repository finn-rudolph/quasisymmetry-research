"""qslib: the shared library of the quasisymmetry project (small, essential, tested).

Modules (import the one you need; nothing heavy is imported here):
    qslib.exact       rational parsing, reduction mod p, rational reconstruction, sympy <-> flint
    qslib.msolve      msolve input writer, linter, runner, answer parser
    qslib.acceptance  the acceptance tests of PROBLEM_STATEMENT.md for a closed-form candidate (JAX, imported lazily)

Policy and usage: qslib/README.md.
"""
