# M32 cluster jobs: the general axis-type statement (AXG') on slices

Why. `swarm/M32/theorem.md`, Theorem G (proved implication): if every real stage-L jet of the vacuum witness system at an
axis-type point (u(0) x B(0) = 0) with W(0) != 0 has S_u(0) = 0, or P = 0 and u11 = 0 [statement (AXG'_L), no symmetry
assumed], then no vacuum field with a normalised witness has a closed elliptic axis: no stellarator symmetry, no Lemma F,
no (ii-a)/(ii-b). Normal form of the second jet (kappa = 1): five parameters (P, T, u11, u12, u21),

    Hess chi(0) = [[-P,-T,1],[-T,P,0],[1,0,0]],   grad u(0) = [[u11,u12,1],[u21,-u11,0],[-1,0,0]],
    strain s1 = u11, s2 = (u12+u21)/2;  W(0) = -4 (T + u12);  stellarator-symmetric type: P = u11 = 0
    ((h, g, s) of (AX): T = -h, u12 = h - g/2, u21 = 2s - h + g/2).

Count (M32/NOTES.md Sec. 2): over a fixed second jet the system reduces to 9 unknowns; stage 9 gives 11 equations. Expected:
over a second jet with (P, u11) != (0, 0) NO stage-9 jet (unit ideal); over a second jet of symmetric type finitely many
(the invariant ones: 535 over the algebraic closure on the slice (h,g,s) = (1,6,1), and possibly others); at stage 10
nothing anywhere. Locally (2 GB): only "finite or empty" is decided (unit ideal with one unknown fixed), and no
F_p-rational point for small p (`runs/gx5.txt`).

All commands from the repository root of a clean checkout of branch `swarm`; python3 with numpy and python-flint (as for
the M21 / M25 jobs); msolve NOT under `ulimit -v`. The exporter is a copy of M21's `export21.py` (model A63) with
axis-type second jets; it imports `swarm/M21/gen21.py`, `lib21.py` and `swarm/M16/vj.py` by path.

    # one slice: JET = "P,T,u11,u12,u21" (integers), p a prime (32003, 65521), ST = 9 or 10
    python3 swarm/M32/gx1_export.py "axis:$JET" $p A63        # 40 s, < 2 GB; prints "guard W0 = ..." (must be non-zero) and "validation V1 ... True True"
    python3 swarm/M32/gx2_reduce.py core_axis_<tag>_p${p}_A63 $ST   # <tag> = JET with "," -> "_" and "-" -> "m"; seconds; prints "left: N equations in 9 variables"
    msolve -g 2 -t 16 -f swarm/M32/runs/core_axis_<tag>_p${p}_A63_red${ST}.ms -o swarm/M32/runs/core_axis_<tag>_p${p}_A63_red${ST}.ms.out

(The exporter also writes two `.xz` files into `swarm/M32/runs/`; they are not needed afterwards.)

| Job | JET | ST | primes | Expected | Local experience |
|---|---|---|---|---|---|
| G9a | 1,2,1,3,-1 | 9 | 32003, 65521 | `[1]` | 11 equations, 9 variables, degree <= 11; msolve > 2.2 GB after 300 s (killed); with one variable fixed: `[1]` in 59 s, 0.5 GB |
| G9b | 2,-1,3,1,5 | 9 | 32003 | `[1]` | not run |
| G9c | -1,3,2,-2,7 | 9 | 32003 | `[1]` | not run |
| G9d | 1,2,0,3,-1 (u11 = 0, P != 0) | 9 | 32003 | `[1]` | not run |
| G9e | 0,2,1,3,-1 (P = 0, u11 != 0) | 9 | 32003 | `[1]` | not run |
| I9  | 0,-1,0,-2,4 (symmetric type, = (h,g,s) = (1,6,1)) | 9 | 32003 | NOT unit: zero-dimensional; please report the number of solutions (run msolve without `-g 2`: the degree of the parametrisation; 535 = only the invariant jets) | 11 equations (47-924 terms); > 1.4 GB after 110 s |
| G10a | 1,2,1,3,-1 | 10 | 32003 | `[1]` (follows from G9a) | 25 equations, degree <= 13; > 2.2 GB |
| I10 | 0,-1,0,-2,4 | 10 | 32003, 65521 | `[1]` (this is (AX)(i) for GENERAL jets over a symmetric-type second jet: also excludes non-invariant jets there) | not run |
| I10b | 0,-3,0,-1,3 (symmetric type, hyperbolic axis) | 10 | 32003 | `[1]` | not run |

Priority: G9a (both primes), I9, I10, then the rest.

Meaning of the outcomes.
- G9* = `[1]`: over that second jet there is no stage-9 jet at all (over the algebraic closure of F_p); evidence (CLAIM,
  mod p, one slice each) for (AXG'_9) at generic second jets, i.e. for "non-symmetric stage-9 jets at an axis point exist
  only over second jets of stellarator-symmetric type".
- G9* NOT unit: a non-symmetric stage-9 jet over a second jet that is not of symmetric type. Then (AXG'_9) is false as
  stated; please send the first lines of the basis (dimension, degree) and run the same slice at ST = 10.
- I9 = 535 solutions: over a symmetric-type second jet all stage-9 jets are invariant under the half-turn; more than 535:
  there are non-invariant ones (not an obstacle for Theorem G, but then (AXG_10) is not implied by (AX)(i)).
- I10 = `[1]`: (AXG_10) on that slice.
A parametric decision (second jet symbolic) needs a new exporter (M21's linear algebra is numeric in the second jet);
see M32/NOTES.md "Next steps".
