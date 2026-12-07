Last updated 2026-12-06 22:58 by the brief writer of M148 (Claude Opus 5.5)

# M148: brief notes

Problem as agreed (R17 `FOLLOWUPS.md`, S2-3; `rounds/R17/N_proof_map/proof_map.tex`, Follow-ups item 3; X88 REVIEW
open question 2): a projected-boundary proof that every level-5 invariant threefold dominates the positions, in place
of X78 verdict 1's four computed cases in [5d4db2d5]. Statement: `statements/threefold_dominance.md` (new),
dictionary next to it.

**Closest earlier work.**
- X78 verdict 1 (`swarm/X78/proj6_surfaces.md`, 144 lines; ACCEPTED, addendum 5 Dec) proves the statement: a hand
  frame (boundary components of the closure over B carry the induced top-degree field; on the conics the residues of
  dc/c force c, d or q = cd algebraic over C(t); at the isolated directions two first integrals, q - C/t and c or d),
  then four computed cases: q algebraic over t (leading y-coefficients of W11), the stationary position curve at
  omega_F = 4 (coefficient -108 c d delta), moving isolated directions (-108 R delta), a position algebraic over t (unit
  ideal of five principal polynomials). Three of the four use delta != 0 explicitly.
- X88 (`swarm/X88/proof.md` Sec. 5): the model, (III) no fourfold over a position surface, and (I) dim S <= 2 dim B.
- X89 (`swarm/X89/result.md`, CLAIM, referee running): N = 0 at every profile; it uses dominance. M146 (running): curves
  and surfaces, same rows package and the same K1-K4.
So the statement is proved; what is open is a geometric proof. Graph index, R17 lanes and reviews searched: no other
work on it.

**What is new.** Only the demand for a geometric proof.

**First test** (`brief/firsttest.txt`; scripts `brief/case_alpha.py`, `brief/case_gamma.py`; seconds each; exact over
Q at random rational constants, jets and points, so CLAIM).
- By hand, from the brief's (K3) and the top field (2): the projected boundary alone cannot finish. Over every surface
  of X78's special types the top field has an invariant boundary section: (a:u:v:eta) = (0:0:1:0) over c = gamma(t)
  (conic branch point), (0:1:-1:0) over q = kappa(t) (the double point of the conics), the isolated directions over
  surfaces ruled by their position curves. These are the points where X89 found the excess length (conic branch
  points, axial collision). So a proof must go one order below the boundary there.
- Below the boundary the generic member of each class dies at once by the field and Xi_4 alone: for c = gamma(t),
  W = D eta - E and D Xi_4 have gcd 1 in (a, v) at random jets (also for c constant, for c = C t^(-1/2), and at
  delta = 0); for q = kappa(t), D'^2 Rel and D Xi_4 are nonzero at random points (also at delta = 0). The special jets
  are differential conditions: the top a-coefficient of Res_v(W, D Xi_4) is gm^8 (2 g1 + 1) F10 F60 in the jets
  (`case_alpha_jets.txt`). The full jet ideal (modular std) exceeded the 1 GB cap: not a result.

**Likely failure point.** The special surfaces: the lane will likely rediscover the frame quickly and then need the
first order below the boundary at the conic branch points, the double point and the isolated directions (with their
collision at omega_F = 4), where X78 used delta-dependent coefficients and an Euler equation with t^(1/4) terms. A
case-free argument is unlikely in 3 h; a frame plus short exact closures of some classes is plausible.

**Recommendation: launch** (Fable, xhigh, 3 h, cores 10-13, 1.5 GB). It is cheap, the problem is short and
self-contained, and a fresh look at the special surfaces may unify them; the realistic gain is a cleaner proof than
X78's, not a computation-free one.

**What the brief changed against the problem as given, and why.**
- Statement at every complex h_F, delta != 0 (X78 v1's scope; X89's use at h_F = 0 needs it). "D != 0 on C(S)"
  dropped: automatic for threefolds (stationary set has dimension <= 2; dictionary).
- X78 v1 withheld entirely, its hand frame included: the setup names only X88's field and (III), and the frame is a
  method. X89 not mentioned (it concerns dominant threefolds, CLAIM).
- K1-K4 are M146's rewrite of X88 Sec. 1-3, 5, verbatim; Sec. 4 left out. The angle is X88's open question 2 in
  plain words.

**For the launcher.** `cp -r swarm/M146/attach/rows ~/Code/lanes/M148/rows` right after the launch returns
(`independent_lane.sh` refuses an existing directory). The six sha256 are in `swarm/M146/BRIEF_NOTES.md`; rechecked
unchanged at 22:50.
