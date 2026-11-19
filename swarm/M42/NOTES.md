Last updated 2026-11-18 22:53 by M42 (Claude Opus 5.5)

# M42 notes (memory; a fresh agent continues from MISSION.md + this file)

Status (22:53, FINAL): (A) for (i) NOT proved; obstruction located at one structural point O* at infinity (theorem.md Sec. 3). Started 21:34. Task (A) for (AX)(i): upper bound "generic fibre of the stage-9 cover over K-bar,
K = Q(h0, g0, s0), has <= 536 points" + exact slice at p0 = (1, -2, 3/2) in the same system.

## Plan
1. Stage-9 core at p0 (M31 qexp/slices passes), B-face forms, full zero set of top forms (not only torus).
2. Symbolic stage-9 core (pivots polynomial in params, non-zero at p0, recorded as guards).
3. Properness near p0: elements of the ideal with symbolic p whose top forms at p0 have only the trivial zero
   (weighted projective closure P(1,B) or toric). Residual equations along the B-curve (syzygies of in_B forms).
4. Exact slice: RUR at p0, 536 simple points, stage 10 non-zero at each; second check off qslib (Singular).

## Log
- 21:40 `core_slice.py 1 -2 3/2`: p0 core = 5 polys in (s1v, s2v, nr2, nr3, ni2), tdeg 6,8,5,7,9 (as prior art);
  stage 10 adds 13 polys. `faces.py`: A-faces = nr2^k * (linear form in ni2, nr2, s1); B-faces 16..54 terms.
- 21:42 writing `core_sym.py` (symbolic core, parameter pivots non-zero at p0, guards recorded).
- 21:45 `core_sym.py 9` (7.8 s): SYMBOLIC stage-9 core = 5 polys in x = (s1v, s2v, nr2, nr3, ni2) over Q[h0,g0,s0],
  tdeg_x 6,8,5,7,9, 783..14032 terms; guards g0, s0, h0 (non-zero at p0). `check_p0.py`: specialised at p0 it is
  proportional polynomial by polynomial to the slice core, same x-supports (64,135,43,94,190: no coefficient
  vanishes at p0); vdim 536 at 65521 and 32003. (L=10 symbolic ran out of memory: stage 10 only at p0.)
  s2v occurs linearly in polys 0, 2, 3 (degree 2 in 1, 4).
- 21:48 `bzero.py`: zero set of the 5 B-top forms (B=(2,4,1,3,2)) in C^5 at p0, mod 32003: dim 2 cone, SIX
  components: {nr2=nr3=0, s1+ni2=0} (dim 2), deg-6 curve cone in the torus (dim 2), two single B-orbits (dim 1),
  {nr3=0, s1+ni2=0, s2=8nr2^2 ni2+c ni2^2} (dim 2), {nr3=0, s1=c nr2^2+c' ni2, s2=...} (dim 2).
  SAME structure (dims 2,2,1,1,2,2; degs 1,6,2,2,1,1) at (3,5,7), (2/3,-7/5,11/4), (-5/2,9,1/3): structural.
- 21:50 Observation (logic): rank semicontinuity moves information from p0 to generic p only in the wrong direction
  for degree falls (left kernels can jump UP at p0); any certificate of "D <= 536" must contain symbolic-in-p
  information on the cancellations at infinity (syzygies of top forms, or persistence of the facial roots).
- 21:52 `inB_p0.py`: at p0 the fibre GB w.r.t. wp(B) has 115 elements of B-degree 6..24 (vdim 536); ONE round of
  syzygy residuals of the B-top forms leaves dim(T1) = 2 (components dim 1 deg 2, dim 2 deg 1). `rounds_p0.py` running.
- 21:58 `mvtest.py` (+ `jl/mv.jl`, HomotopyContinuation's MixedSubdivisions): MV of the generic supports (0 added)
  = 628 (= M31). Substituting s1 = u - ni2 (or ni2 = u - s1): supports shrink (43->41, 94->92, 190->187: structural
  cancellations), MV = 618. Idea: find a formulation with MV = 536 (Li-Wang: #isolated roots in C^n <= MV for EVERY
  p, so this would give the upper bound generically AND at p0 with no properness argument).
- 21:57 `rounds_p0.py` (Singular mod 32003): syzygy rounds of the B-top forms at p0 reach the true B-initial ideal
  (vdim 536, dim 0) only after 5 rounds (1232 generators). Round 1 (49 syzygies, 32 new) leaves {nr2=nr3=0,
  s1+ni2=0} and ONE B-orbit O* (nr2^2+10001 ni2=..., on the curve components); round 2 leaves O* only; O* dies in
  round 5. => symbolic lifting of the Groebner degeneration is out of reach (would be a GB over Q(p)).
- 22:00 `mvpart.py` (`elimlib.py` = core_sym as a function with kept variables): keeping a2 / a2,a3 / ni3 as
  unknowns gives MV 629/629/628 (variable swaps); keeping s3 gives overdetermined systems. No gain.
- 22:01 `wscan.py`: over all w in {1..5}^5 (57 distinct top-form systems) the zero set of the w-top forms of the
  stage-9 core at p0 has dim >= 2; minimum 2 at B and 5 neighbours. Excess intrinsic for weighted closures.
- 22:03 NEW ROUTE (logic, simpler than the brief's): generic validity needs NO degree lemma if the closure of the
  STAGE-10 family (all 18 polys) in A^3 x (compactification) has empty fibre over p0: affine part empty (exact
  slice), infinity part empty (top/facial forms at p0). Then pi(closure) is a proper closed set. Needs the generic
  supports (w-degrees) of the stage-10 polys = those at p0.
- 22:05 `wscan10.py`: FAILS for weighted closures: for all w in {1..5}^5 the w-top forms of the 18 stage-10 polys at
  p0 have common zeros (min dim 2 at B and neighbours), and at B the torus part is 2-dim: the stage-10 B-faces also
  vanish on a curve of the B-face. (M31 saw the same for {1..4}^5 in variables a2,nr2,ni2,nr3,ni3.)
- running: `sub10.py` (MV of all 8568 5-subsets of the 18 stage-10 polys at p0 vs vdim).
- 22:07 `bcurve10.py`: the B-top forms of ALL 18 stage-10 polys at p0 vanish on EXACTLY the same 6 components as the
  5 stage-9 B-faces (stage 10 adds nothing at infinity in the B-limit). `rounds10.py` (= rounds_p0 on the 18 polys):
  round 1 (72 syz, 64 new) leaves O* and the point C1 n C5; round 2 leaves O* only; O* also survives round 2.
  Same at (3,5,7). => first-order residual (cleanness) arguments fail at O* for stage 9 AND stage 10.
- 22:09 `comps_sym.py` (EXACT, symbolic p, flint gcd): all 5 B-faces vanish identically on
  C1 = {nr2 = nr3 = 0, s1 = -ni2}; restricted to {nr3 = 0, s1 = -ni2} their gcd is
  h0 * nr2 * (4 g0 s0 s2 + 96 nr2^2 ni2 - 3 g0 ni2^2)  => C5 exact; O* = C5 n {s2 = 0}:
  O* = {s1 = -ni2, nr3 = 0, s2 = 0, nr2^2 = g0 ni2 / 32} (one B-orbit; at p0 nr2^2 = -ni2/16, matches mod p).
  C1 n C5 = {nr2 = nr3 = 0, s1 = -ni2, s2 = 3 ni2^2/(4 s0)}.
- STATUS of (A): a properness certificate must resolve the structural point O* at infinity, where residuals vanish to
  high order (stage 9: 5 rounds; stage 10: > 2 rounds). Not achieved. Next: exact slice at p0 (RUR, deliverable (a)),
  write-up of the reduction and of the structure at infinity.
- 22:12 `sub10.py` (MV of all 8568 5-subsets of the 18 stage-10 polys at p0): MV down to 385. Route closed for a
  structural reason: every stage-10 poly's B-face vanishes on the B-torus curve, so EVERY subset (or combination
  without top cancellation) has B-facial torus roots, hence is never Bernstein-generic (torus count < MV).
- 22:13 `rur_p0.py`: msolve -P 1 char 0 RUR at p0: T = ni2, deg w = 536 (2529-digit coeffs), d = w'. Files (7 MB)
  kept in the scratchpad (regenerate: rur_p0.py writes runs/rur_p0.json and .ms.rur; move them out of git).
  `rur_verify.py` (EXACT, python-flint): running.  `sink.py 1,-2,1 0,0,1` (closure of the stage-9 family on a
  line crossing the drop plane h = s: which point at infinity?) running.
- 22:14 `rur_verify.py` (exact over Q) too slow (w not monic, ~3 s per product mod w): stopped. `rur_check_modp.py`
  at 1000000007 and 998244353: w squarefree, F(p0) vanishes on the RUR, Jacobian coprime to w, gcd(w, 13 stage-10
  polys) = 1 (CLAIM). `face_nr3.py` (exact): for w = B - eps e_nr3 the facial forms are the nr3-free B-face parts and
  vanish on a torus curve for all p => Bernstein count < 628 for every p with h0 g0 s0 != 0.
- 22:20 theorem.md written (Lemma 1 reduction, exact facts, obstruction O*, slice CLAIM). `sink.py` (closure on the
  line (1,-2,1+t) crossing h = s) running in Singular.
- 22:24 `wscan10u.py` (u = s1 + ni2 coordinates, w in {1..6}^5, 18 stage-10 polys at p0): min dim of the top-form
  zero set still 2 (one weight (2,6,1,4,3) without torus part). Weighted route dead in u-coordinates too.
- 22:25 (B): `linL.py 9` shows J along L has no square block-triangular structure (stage 5: 1 condition, 4 new
  unknowns; s0 in every row); top-level coefficients per stage lie in Q[h0,g0]. Not pursued (budget spent on (A)).
- 22:27 result.md written. Waiting for `sink.py` (Singular saturation, 25 min cap); `sink_num.py` prepared (real
  roots near the plane h = s, B-chart coordinates of the largest root) as a cheaper cross-check.
- 22:30 `check_bfaces_singular.py`: Singular (char 0) confirms theorem.md 2.2 (a), (b) independently of flint.
  `bzero.py` at 65521: same six components at p0.
- 22:42 `sink.py` (line (1,-2,1+t) across h = s; Singular saturation by x0): NO ANSWER (killed at 25 min, 1.5 GB).
  Note: `pgrep -f <script>` inside a bash -c wait loop matches the loop itself; kill loops by PID.
- 22:46 `rounds10.py` at 65521, p0: round 1 leaves O* (nr2^2 = -ni2/16) and C1 n C5 (s2 = ni2^2/2), as at 32003 and as
  predicted by the exact formulas. `sink_num.py 1,-2,1 0,0,1 1/1000 1/100000` (msolve real roots) running.
- 22:51 `sink_num.py 1,-2,1 0,0,1 1/1000 1/100000`: at eps = 1e-3 the largest real root (|nr2| = 4.4e9) has B-chart
  coordinates within 5e-3 of O* (I2 = -15.995 vs -16): the escape on h0 = s0 goes to O* (numerical). eps = 1e-5:
  midpoints of msolve's intervals too coarse (round dyadic ratios), unreadable.
- 22:53 FINAL: theorem.md, result.md updated; (A) for (i) not proved, stopped at O*; (B) and phase 2 not done.
