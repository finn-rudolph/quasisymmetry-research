# M36 result: the stage-9 axis-type variety has a second real component; (AXG'_9) is false

Status (17 Nov 2026): **the question of the brief is answered at stage 9: NOT every component of the stage-9 variety Y
of jets with strain at an axis-type point lies over {P = u11 = 0}.** There is a second 3-dimensional family Y' with
REAL points over second jets that are not of stellarator-symmetric type (two points certified by interval arithmetic,
one of them over a second jet of elliptic type).
So the pointwise hypothesis (AXG'_9) of M32's Theorem G is false, and the theorem needs a statement at stage >= 10,
naturally (AXG_10): no real stage-10 jet with strain at an axis-type point with W != 0. For (AXG_10) there is only
numerical evidence (none of 186 sampled real points of Y' extends to stage 10; a direct search finds nothing), and it
cannot be tested by slices with fixed second jet. No field was constructed or excluded. Jets are not fields.
Statements and proofs: `theorem.md`. Log: `NOTES.md`.

## 1. Results, with evidence levels

| # | Statement | Level | Where |
|---|---|---|---|
| 1 | **Real stage-9 jets at an axis-type point (kappa = 1) with strain and W(0) != 0 exist over second jets that are not of symmetric type:** jet A: (P, u11) = (0.4759, -0.3824), W(0) = -0.4566, det Hess_perp psi = -0.0042 (hyperbolic type); jet E: (P, u11) = (0.1212, -0.2830), W(0) = -5.505, s2 = 0.960, Hess_perp psi positive definite, det = 1.0324 (ELLIPTIC type). (AXG'_9) is false, also when restricted to elliptic second jets. | proved, computer-assisted: Krawczyk test in ball arithmetic (arb, 400 bits) on a square system whose zeros are stage-9 jets by guide Prop. 4.2; independent 58-digit check of all 765 defining equations | theorem.md Thm 4, 4', Prop. 3; `cert9.py`, `runs/cert9_a.txt`, `runs/cert9_ell.txt`, `runs/real_jet9_a.json`, `runs/real_jet9_ell.json`, `v2_verify_jet.py` |
| 2 | Linearity in the high levels: with the 6-jet fixed, the stage-L equations (L <= 12) are linear in the coefficients of levels 7..L; "a 6-jet extends to stage L" is a linear consistency test | proved (two lines) | theorem.md Lemma 1 |
| 3 | Why a second component had to be expected: with the half-turn parity the reduced system has as many odd equations as odd variables including (P, u11) (M32's square matrix M(e)); the non-zero branches of this square odd system give a second 3-fold. The count 14 - 11 = 3 never singled out the invariant family | heuristic | theorem.md Sec. 2 |
| 4 | Local structure: at 16 independently found real jets with (P, u11) != 0, S != 0, W0 != 0 the stage-9 variety in normal form is smooth of dimension 26 = 3 + 23 (23 affine directions of levels 7-9), the projection to the second jet has rank 3, and each jet is isolated over its second jet | numerical (float64, singular-value gaps 1e5..1e8) | `search9.py`, `ana9.py`, `runs/s9_seed2.npz` |
| 5 | The image V' of Y' in the parameter 5-space is 3-dimensional, not inside {P = u11 = 0}, and satisfies no polynomial relation of degree <= 5 (221 real samples); it contains second jets with det Hess_perp psi > 0 (elliptic type; observation of M37 on these samples) | numerical | `e2_sample.py`, `e4_interp.py`, `runs/samp_A.npz` |
| 6 | Many sheets: over one triple (T, u12, u21), 60 monodromy loops gave 10 further verified stage-9 jets with pairwise different complex (P, u11), no return to a known point: the degree of Y' over the (T, u12, u21)-space is large (not determined) | numerical (verified end points; lower bound) | `mono.py`, `runs/mono_a2.txt`, `runs/mono_a.npz` |
| 7 | Stage 10 on Y': relative extension defect rho_10 between 4.7e-7 and 3.7e-3 at all 186 sampled real points with S(0) != 0 (the same test at stage 9 gives <= 4e-14): none extends, including points next to W0 = 0 (|W0| = 3e-5: rho_10 = 4.7e-7). rho_10 is small where the strain is small and vanishes (1e-14) at the 11 points where a walk ran into S(0) = 0 | numerical; the test itself is exact linear algebra (item 2) | `e5_defect.py`, `runs/defect_a.txt`, `runs/defect_a.npz` |
| 8 | Direct search at stage 10 (staged Gauss-Newton, 12 starts in the chart kappa = 1, 40 in the chart T + u12 = 1): limits are a jet with W0 = 0, four jets with S(0) = 0, one spurious uniform-field limit (kappa -> 0), and stalls, several near symmetric type; no real stage-10 jet with W0 != 0 and S(0) != 0 | numerical, no proof of absence | `e3_stage10.py`, `runs/s10_seed3.txt`, `runs/s10W_seed11.txt` |
| 9 | Over second jets of symmetric type (P = u11 = 0 fixed, general starts): the invariant family Y_inv is found (8 jets, nullity 26, parameter rank 3, odd part < 1e-11), and 4 NON-invariant jets with strain and W0 != 0 of nullity 24, parameter rank 1: Y' meets {P = u11 = 0} in a real curve. Over a generic symmetric-type second jet only invariant jets were seen. The 8 invariant jets do not extend to stage 10 either (rho_10 = 5.9e-8 .. 3.8e-3; rho_9 <= 6e-14): (AX)(i) at 8 real points by an independent method | numerical | `e6_symtype.py`, `runs/symtype.txt` |
| 10 | M37's slice (base point (P + u11, T + u12, T + u21) fixed at the values of jet A, (u11, T) free: no invariant jet over it, W0 != 0): besides jet A three more real jets with strain, each isolated over the base point, stage-10 defects 1.4e-3, 1.9e-5, 8.7e-6; and one jet with S(0) = 0 (defect 7e-15) | numerical | `e8_base.py`, `runs/base_a.txt` |

## 2. Answers to the brief

1. *Symbolic second jet.* Not built in full. M32's exporter with (P, u11) symbolic over a fixed triple (T, u12, u21)
   (copied here unmodified) gives, after constant-pivot elimination, 20 equations in 22 variables of degree up to 19
   with up to 28205 terms (`gx8_reduce_sym.py t2_3_m1 --mode full`): the coordinates of levels 5-7 lose their constant
   pivots. This is far beyond msolve at 3 GB and not a sensible cluster job in this form.
2. *Witness sets by slicing the total space.* Done numerically instead of mod p, in plain coefficient space
   (706 unknowns, 765 bilinear equations with integer structure constants, `jetsys.py`): a total-space slice has 11
   variables and 11 equations of degree up to 11+ and is out of reach of Groebner bases here, while Gauss-Newton on
   the unreduced bilinear system finds real (and complex) points of components directly. What "random" buys in this version:
   a random start converges to SOME solution; components are distinguished by the local dimension (nullity) and the
   rank of the projection to the parameters. Not obtained: the complete list of components and their degrees (the
   monodromy orbit did not saturate).
3. *Extra components.* Y': dimension 3, real points, image V' 3-dimensional of high degree, generic point certified
   (item 1). Also present in the same variety, outside the guards: jets with W0 = 0 and strain (nullity 34 at stage
   10) and jets with S(0) = 0 (nullity 34 at stage 9).
4. *Stage 10.* Items 7, 8. An exact decision would be the full parametric elimination (25 equations in 14 variables);
   slicing does not apply because the expected answer is the empty set (no Krull bound).

## 3. What this changes

- Theorem G of M32 stays a correct implication but must be fed with (AXG_10) (or (AXG'_L), L >= 10). With (AXG_10) its
  proof is shorter (S = 0 on the axis wherever W != 0; Corollary 4 is not needed).
- The cluster jobs G9a-e, G10a of M32 (fixed generic second jet, expected [1]) remain correct tests of "no component
  dominates the parameter space", and their expected answer is unchanged; they say nothing about Y' and nothing
  about (AXG_10). I9 / I10 (second jet of symmetric type) keep their meaning.
- M37 (structural lane) confirmed on the 16 jets of `runs/s9_seed2.npz`, by a tangency test with stage-9 data only,
  that none extends to stage 10, and is building stage-9 criteria on Y' (first integrals along the axis): see its
  bulletin lines of 17 Nov.
- A statement at stage 10 must be made on Y' as well. Y' has no explicit description: its image V' has high degree
  and is multi-sheeted over (T, u12, u21). Exact points of Y' (mod p) are not available; the tools here work over R
  and C.
- Stage-10 jets with strain exist on {W0 = 0} (one found by the direct search: P = 0, T = -u12, u11 = 0.35; the W = 0
  family is known from X7), so (AXG_10) needs its guard W != 0. On Y' itself the defect stays positive up to W0 = 0
  and becomes small only with the strain. (An earlier version of this file said that Y' runs into {W0 = 0} with
  vanishing defect; the points in question have S(0) = 0.)

## 4. Not done / open

1. (AXG_10): proof or counterexample. Numerically: a certified lower bound for the stage-10 defect on compact pieces
   of Y'(R) is possible in principle (interval arithmetic along the variety) but not attempted.
2. Irreducible decomposition of the stage-9 variety over C (number of components besides Y_inv, degrees). The
   monodromy tool exists; it needs a path-faithful tracker (certified steps) and hours of loops.
3. A complete count over one second jet of symmetric type (M32's job I9: 535 expected). Item 9 only says that general
   starts found nothing but invariant jets off a curve.
4. An exact (mod p or Q) confirmation of Y' by Groebner bases: only through the system of Sec. 2, item 1.

## 5. Files (swarm/M36/)

`theorem.md`, `result.md`, `NOTES.md`;
engine: `jetsys.py` (bilinear system from the definition), `v1_jetsys_check.py` (sympy check), `v3_prop42_check.py`
(numerical check of guide Prop. 4.2 in this engine), `jetlib.py` (staged
Gauss-Newton, charts, tangent spaces, walk);
finding: `search9.py`, `ana9.py`, `refine.py` (mpmath, 70 digits), `v2_verify_jet.py` (independent check),
`cert9.py` (Krawczyk certificate), `e7_elliptic.py` (jets over elliptic second jets from the samples);
structure: `e1_fibre.py`, `e2_sample.py`, `e4_interp.py`, `mono.py`, `e5_defect.py`, `e3_stage10.py`, `e6_symtype.py`,
`e8_base.py`;
exact attempt: `gx7_export_sym.py`, `gx8_reduce_sym.py` (unmodified copies of M32's), `deg_look.py`;
data: `runs/real_jet9_a.json`, `runs/cert9_a.txt`, `runs/s9_seed2.npz`, `runs/samp_A.npz`, `runs/defect_a.*`,
`runs/mono_a*`, `runs/s10*`.

Reproduce (repository root):

    swarm/sw run M36 swarm/M36/v1_jetsys_check.py                               # engine = definition (sympy): OK
    swarm/sw run M36 swarm/M36/v3_prop42_check.py                               # consistency of level n <=> [Phi]_(n-4) = 0, n = 5..9: ALL OK (1 min)
    swarm/sw run M36 swarm/M36/search9.py --L 9 --n 24 --seed 2 --out swarm/M36/runs/s9_seed2.npz    # 2 min: 16 real jets
    swarm/sw run M36 swarm/M36/ana9.py swarm/M36/runs/s9_seed2.npz              # nullity 26, parameter rank 3
    swarm/sw run M36 swarm/M36/refine.py swarm/M36/runs/s9_seed2.npz 1 swarm/M36/runs/real_jet9_a.json   # 70 digits
    swarm/sw run M36 swarm/M36/v2_verify_jet.py swarm/M36/runs/real_jet9_a.json # all equations <= 1.6e-59, W(0), S(0)
    swarm/sw run M36 swarm/M36/cert9.py swarm/M36/runs/real_jet9_a.json         # KRAWCZYK TEST PASSED (10 s)
    swarm/sw run M36 swarm/M36/cert9.py swarm/M36/runs/real_jet9_ell.json       # the same for the elliptic-type jet
    swarm/sw run M36 swarm/M36/e5_defect.py swarm/M36/runs/s9_seed2.npz --steps 12   # stage-10 defect on Y' (15 min)
