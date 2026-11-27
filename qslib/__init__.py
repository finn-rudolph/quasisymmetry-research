"""qslib: the shared library of the quasisymmetry project (small, essential, tested).

Modules (import the one you need; nothing heavy is imported here):
    qslib.exact       rational parsing, reduction mod p, rational reconstruction, sympy <-> flint; CRT and
                      multi-modular reconstruction with hold-out primes; Pade mod p
    qslib.msolve      msolve input writer, linter, runner (with provenance), answer parser, -P 1 parametrisations,
                      the F4 profile of a -v 2 log
    qslib.weights     weighted inputs (Kummer substitution, guard rows, line restriction)
    qslib.calibrate   the line check for guard weights (g = 1 against g = 4 on a generic line)
    qslib.singular    Singular: fail-closed runner, polynomials as Singular text, check_basis
    qslib.acceptance  the acceptance tests of PROBLEM_STATEMENT.md for a closed-form candidate (JAX, imported lazily)
    qslib.engines     reference jet engines (M35: symmetry line and axis-type point; M36: generic points) with a
                      regression suite
    qslib.lanes       import an engine from a lane directory by path, pinned by sha256
    qslib.stacks      the Stacks Project offline (a local mirror): tag lookup, keyword search, citation check

Policy and usage: qslib/README.md.
"""
