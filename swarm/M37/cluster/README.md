# M37 cluster jobs TS10 / BS10: (AXG_10) on a slice that MEETS the new stage-9 component Y' (exact, mod p)

Why. M36 has shown that (AXG'_9) is false: besides the invariant family there is a second real 3-dimensional family Y'
of stage-9 jets with strain at axis-type points (W != 0), over a 3-dimensional set V' of second jets of high degree.
Slices with a FIXED second jet (M32's jobs G9*, G10*, I9, I10) cannot see Y': a rational second jet is not on V'
(I10 = [1] says nothing about Y'). A 2-parameter slice of the 5-dimensional second-jet space does meet V' (in finitely
many points) and every other 3-dimensional component. So: two second-jet parameters symbolic, stage 10, expected
answer the UNIT IDEAL. This is (AXG_10) for all second jets of a 2-parameter family, all components at once, over the
algebraic closure of F_p: the first exact evidence about Y' at stage 10 (so far: M36's floating-point defect at 186
points, M37's tangency and first-integral tests at 44 points).

Second jet (normal form, kappa = 1): Hess chi(0) = [[-P,-T,1],[-T,P,0],[1,0,0]], grad u(0) = [[u11,u12,1],[u21,-u11,0],[-1,0,0]],
W0 = -4 (T + u12), strain s1 = u11, s2 = (u12 + u21)/2, det Hess_perp psi = -(T + u12)(T + u21) - (P + u11)^2.

**Slice "triple" (primary).** (T, u12, u21) fixed integers with T + u12 != 0 and u12 + u21 != 0; Pp = P and q11 = u11 are
variables. Then W0 != 0 and s2 != 0 on the WHOLE slice: no saturation, no guard variable. The slice contains the
symmetric-type second jet Pp = q11 = 0 (so [1] also re-proves (AX)(i) mod p at the corresponding (h, g, s), for general
jets), and the points of Y' over the triple (M36: at least 11 over (2, 3, -1), numerically).
**Slice "base" (secondary).** (x, y, t) = (P + u11, T + u12, T + u21) fixed, q11 = u11 and Tt = T variables: the
"velocity over a base point" of `swarm/M37/theorem.md`, Lemma H; no invariant jet lies over it when x != 0, but jets
with S(0) = 0 do (at q11 = 0, 2 Tt = y + t), so two saturated runs are needed (`--sat q11`, `--sat s2`).

All commands from the repository root of a clean checkout of branch `swarm`; python3 with numpy and python-flint (as for
M32's jobs: the exporter is a modified copy of M32's gx7_export_sym.py, same linear algebra, only the two symbolic
directions of the second jet differ; it imports swarm/M21/gen21.py, lib21.py and swarm/M16/vj.py by path and prints
"validation ... True"); msolve NOT under `ulimit -v`. Coefficients are reduced mod p and first in every monomial; no
parentheses.

    # triple slice: JET = "T u12 u21", prime p, tag
    python3 swarm/M37/gb1_export_base.py $JET --slice triple --p $p --L 10 --tag $TAG     # 25 s, < 1 GB; "validation ... True"
    python3 swarm/M37/gb2_reduce.py $TAG --maxstage 10 --noelim                            # writes swarm/M37/runs/${TAG}_raw10.ms  (3.7 MB)
    msolve -g 2 -t 32 -f swarm/M37/runs/${TAG}_raw10.ms -o swarm/M37/runs/${TAG}_raw10.ms.out
    # optional second form (fully reduced by constant pivots; 4 min, 1 GB to generate; 35 MB):
    python3 swarm/M37/gb2_reduce.py $TAG --maxstage 10                                     # writes swarm/M37/runs/${TAG}_red10.ms

| Job | slice | data | what it contains | primes | Expected |
|---|---|---|---|---|---|
| TS10e | triple | JET = "1 1 -3", TAG = tr10_1_1_m3 | W0 = -8, 2 s2 = -2; det Q = 4 - (P + u11)^2: ELLIPTIC second jets for \|P + u11\| < 2; symmetric-type point (h, g, s) = (-1, -4, -1) | 65521, then 32003 | `[1]` |
| TS10h | triple | JET = "2 3 -1", TAG = tr10_2_3_m1 | W0 = -20, 2 s2 = 2; all second jets hyperbolic; M36's triple (11 points of Y' known numerically) | 65521 | `[1]` |
| TS9e | triple | JET = "1 1 -3", `--L 9`, `--maxstage 9` | stage 9 on the same slice | 65521 | NOT unit, dimension 0: please report the number of solutions (535 or 536 invariant ones at Pp = q11 = 0, plus the degree of Y' over the triple) |
| BS10 | base | `gb1_export_base.py 1 2 -3 --p 65521 --L 10 --tag bs10_1_2_m3`; `gb2_reduce.py bs10_1_2_m3 --maxstage 10 --noelim --sat q11` and `--sat s2` | base point with det Q = 5 (elliptic), W0 = -8; velocity free | 65521 | `[1]` for both guards |

Priority: TS10e (65521), TS10h, TS10e (32003), TS9e, BS10.

Sizes and local experience (workstation, 3 cores, 3 GB cap).
- Model (raw form): 84 generators (1, 3, 6, 10, 15, 21, 28 at stages 4..10) in 76 variables (74 kernel coordinates of
  levels 3..9 that occur + Pp, q11), degrees 3..9, at most 4928 terms. msolve -g 2 on TS10h raw: above 3 GB after
  180 s, no output. Not decided locally.
- Fully reduced form (constant pivots only): 37 generators in 25 variables, degrees 7..23, up to 113516 terms, 35 MB.
  The symbolic parameters destroy most constant pivots (with a numeric second jet: 25 generators in 9 variables,
  which the cluster decided in 110 s, job I10).
- Structure that a smarter run can use: (a) the kernel coordinates of levels 7, 8, 9 (names e7_*, o7_*, ..., o9_*; 36
  variables) occur only LINEARLY and are never multiplied with each other (M36/theorem.md, Lemma 1; checked on the
  exported model by `gb3_check_linear.py`): the 64 generators of stages 8, 9, 10 are an affine-linear system
  A(w) k = b(w) in these 36 unknowns k with coefficients polynomial in the other 40 variables w, and the 20 generators
  of stages 4..7 involve w only. Listing the 36 first and eliminating them (msolve `-e 36` after reordering the
  variable line, or Singular with a block ordering) is linear algebra over the remaining 40 variables; (b) weights: e<L>_i, o<L>_i have weight L - 1, Pp and q11 weight 1,
  and a generator of stage n has weighted degree <= n - 1 (dilation); a weighted ordering wp(...) in Singular should
  keep the computation at weighted degree about 10-20.
- If memory is the limit: `-m` cap as for the (AX) jobs; the raw form first.

Meaning of the outcomes.
- TS10* = `[1]`: no stage-10 jet at an axis-type point over ANY second jet of the slice (all have W != 0 and S != 0),
  over the algebraic closure of F_p: (AXG_10) on a 2-parameter slice that contains points of Y' and a symmetric-type
  second jet (CLAIM, mod p). Two primes make it strong evidence for characteristic 0.
- TS10* NOT unit: stage-10 jets with strain exist over the slice (possibly only complex ones). Please send dimension
  and degree (msolve without `-g 2` if dimension 0): a first-order finding; then the real points must be examined and
  the slice repeated at stage 11 (`--L 11`).
- TS9e: the degree of the stage-9 variety over a triple (Y_inv + Y' + anything else).
