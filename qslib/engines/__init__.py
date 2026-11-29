"""Reference jet engines (copies of lane engines, pinned by the regression suite tests/test_engines.py).

    qslib.engines.pline    M35: normal expansion of the quasisymmetric one-system WITH PRESSURE about a stellarator
                           symmetry line (exact over Q; vacuum as a special case)
    qslib.engines.pcross   M35: the same engine at an axis-type point (the crossing), over F_p or Q, as truncated
                           power series in the unknown Taylor coefficients of the adapted line data; no division by
                           g0.  `crossing(L, par, ...)`, `conditions(SB, LS, L)`
    qslib.engines.axis     the finite statements (AX) / (AX_p) as msolve inputs (port of M35's script ax1.py):
                           `axis_system`, `write_axis_inputs`, `lin_elim`; `python -m qslib.engines.axis ...`
    qslib.engines.jetsys   M36: the stage-L jet equations of the vacuum witness system at a generic point of U as an
                           explicit bilinear system with integer structure constants (numpy only): `JetSys(L)`

Why these: M35's engine covers vacuum and pressure, does not divide by g0, and was checked by the referee against
Cartesian residuals through level 10 (K38 of the old knowledge base, commit 1c3e235); M36's is written from the definition and independent of
the others.  The copies differ from the lane files only as stated at the top of each file.  Cross-check engines are
NOT part of the library: the regression suite imports them from their lanes (swarm/M31/qexp.py, which divides by
g0; swarm/M16/vj.py) and compares.  A decisive claim still needs a second, independently written engine
(rules/COMMON.md, Standards).

Stage and level: "stage L" is the order of the jets; a condition of level n is visible at stage L to order L - 1 - n
in the line variable (pcross); in jetsys the level of chi[m] is |m| and of u[c][m] is |m| + 1.  A claim about stage L
needs an export of stage L alone (K29 of the old knowledge base, commit 1c3e235).

python-flint keeps polynomial contexts for the life of the process: run many slices in separate processes.
"""
