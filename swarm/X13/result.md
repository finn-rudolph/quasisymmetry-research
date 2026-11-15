# X13 result

Finished with a proved restricted exclusion and a computational impasse
on the main question. Vacuum stage 10 on
U={G!=0, dF wedge dG!=0} remains open. No field or stage-10 point on U
was found. All X13 computation jobs have ended.

## Proved restricted exclusion

**Evidence: exact over Q, with an independently verified Bezout identity.**

Prescribe

    chi1 = z,
    chi2 = x*z + (y^2-z^2)/2,
    chi3 = -x^3/3 - 3*x^2*y/2 + 2*x*y^2 + 3*x*y*z
           + y^3 - x*z^2 - 3*y*z^2/2,
    u0 = (1,0,1),
    u1 = (x+z,-y,-x),
    u2 = (-4*x*z-z^2, 4*y*z, 2*x^2-y^2).

Here G0=-2, grad F cross grad G=(-12,0,-12), and the witness strain is
diag(1,-1,0). These data cannot extend to a complex or real stage-9
vacuum witness jet, and consequently cannot extend to stage 10.

Exact elimination reduces stage 9 to ten polynomials in five active
variables. Ten explicit rational polynomial multipliers, containing 995
monomials altogether, satisfy sum h_i*f_i=1. Python-flint independently
checks literal equality; a separate regeneration reproduces exactly the
certificate's ten input equations. This is a restricted stage-9
obstruction, not a universal stage-10 obstruction.

Proof: `theorem.md`, Proposition 3. Certificate:
`runs/point3_span_L9.json`, `runs/point3_span_L9_bezout_*.txt.gz`.
Verifier: `bezout.py --verify-only`; check outputs:
`runs/bezout_final_check.txt`, `runs/final_audit.json`.
Exact rational Singular calculations also return the unit ideal at stages
9 and 10. The stage-8 active-coordinate ideal has complex dimension 3;
that calculation does not assert real stage-8 existence.

## Other established results and tools

**Written algebraic proofs and exact implementations:** `theorem.md`
Lemmas 1-2 prove the equivalence of constant-symbol elimination, constant
linear substitutions, localization by a stated nonzero parameter, and
the single rank-two test W=B0.(grad F cross grad G)!=0 in the normalized
witness system. `model.py` retains all compatibility equations and never
silently divides by an unknown polynomial. `localize_model.py` explicitly
records its coordinate change and inverse relation.

All raw equations of reconstructed families vanish exactly through stage
6 over Q and F_32003, and through stage 7 in the tested localized charts.
The separate M16 implementation agrees. Files: `audit.py`,
`runs/audit.json`, `runs/rankchart_audit.txt`.

**Exact finite-field computation, not a Q theorem for the whole family:**
replace the four y-odd terms of chi3 above by eta times those terms,
keeping all other pieces fixed. Then G=-2 and W=-12*eta. Its stage-10
ideal saturated by W is unit over F_32003, F_32009 and F_65521. Over
F_32003 its stage-9 saturated ideal is already unit, and its stage-10
unsaturated ideal is unit too. These calculations therefore need not
represent a new stage-10 obstruction. The Q cases eta=1 and eta=-1 are
excluded by the certificate and reflection y -> -y; the whole Q family
was not decided. Rational std/slimgb attempts, including a localized
seven-variable model, timed out.

Files: `runs/line3_L9.json`, `runs/line3_L10.json`,
`runs/solve_line3_9p.txt`, `runs/solve_line3_p32009.txt`,
`runs/solve_line3_p65521.txt`, `runs/solve_line3_rank_Q.txt`.

## Main fixed-second-jet experiment: undecided

Only the following lower data are fixed; all third and higher
coefficients remain free:

    B0=e_z, u0=(1,0,1),
    H=[[0,0,1],[0,1,0],[1,0,-1]],
    U=[[1,0,1],[0,-1,0],[-1,0,0]].

The full F_32003 stage-10 model has **59 retained equations in 17 active
variables**, degree <=12. Its exact W-localization has **51 equations in
14 variables**, including W^{-1}, degree <=13. These are representation
sizes, not independent-condition counts or dimensions. The models are
equivalent on W!=0 by the recorded exact operations.

- `runs/full2_p32003_L10.json`: full fixed-second-jet model.
- `runs/full2_rank_p32003.json`: equivalent localized model.
- Referenced polynomial chunks are losslessly compressed; `artifacts.py`
  reads them. `runs/packed_manifest.json` verifies unchanged equation
  hashes and counts. Every file is below 2 MB.
- Direct msolve timed out after 120s. The localized 256-pair run timed
  out after 180s. A longer attempt, allowed 900s under the 6GB cap,
  ended after 505.8s with return code -11 (SIGSEGV). Its last completed
  matrix had 144355 rows and 858516 columns at degree 12. This is a
  recorded solver crash under the cap, not diagnosed memory exhaustion.
- No final basis, dimension, unit ideal, finite-field point or real
  conclusion follows from those runs. Logs:
  `runs/solve_full2_p32003.txt`, `runs/solve_full2_rank.txt`,
  `runs/solve_full2_rank_long.txt` and their full solver transcripts.

This **17-variable model fixes the second jet**. It is not the desired
fully general seven-parameter normal form. In particular a=1 restricts
|B0 cross u0|; it is not an extra gauge choice.

## Validation against the earlier certificates

**Evidence: numerical arithmetic validation at 100 decimal digits.**
The exact raw assembly reproduces X3's stage-9 center with maximum
residual 3.455e-79 and X12's optimized center with 1.777e-79. Their
degree-6 cubic compatibility maxima are respectively 2244.73059 and
3.3557324e-6, both nonzero. Direct cubic evaluation and the independent
cokernel formula agree to <8e-78. This validates the assembly; the fixed
lower-data slices above do not contain those centers, and no new
existence certification of them is claimed.

## What remains open and why the lane stops

The global stage-10 decision, the general seven-parameter normal-form
elimination, and even the full fixed-second-jet F_32003 decision remain
open. There is no real stage-10 point to certify and no stage-11 test to
perform. Restricted finite-field unit ideals are not promoted to
characteristic-zero conclusions.

The current expanded polynomial/F4 route reached a computational impasse
after direct, localized, rational and finite-field attempts. Adding the
missing lower-jet parameters makes this representation larger. A useful
next step would be to derive additional affine pivots whose nonvanishing
follows from the physical stratum, beyond the explicit W pivot, or a
structural identity that avoids these large expansions. The saved models
can also be used by a stronger elimination method; their failure to solve
is not evidence of a positive obstruction.

`reproduce.md` gives commands. `NOTES.md` records failed attempts and
implementation corrections. Only `swarm/X13/` was edited directly;
all git and bulletin operations used `swarm/sw`.
