Last updated 2026-11-24 12:53 by M85 (Claude Fable 5.2)

# M85 notes (memory of the lane; read with MISSION.md)

**Status (2026-11-24 12:53): working.** Family form of Corollary T written (`theorem.md`); (T2f) verified for a3vwt and rtT;
product theta gives D = 1 for the r-corner (local); cluster request CERTP submitted (jobs 30365374-76, 78-81).
Nothing is refereed.

## The idea (to be written as theorem.md Sec. 1)

M83 used Corollary T in the *arc form*: S = O[x], I = I(P) for one arc P, (T2) = O-flatness of O[x]/J_k(P). That
asks more than is needed: flatness on every arc fails where J_k(t) jumps over Q (t = 3, ...), and with Lemma G' over
Q(t) every root of a leading coefficient becomes an exceptional residue class.
Family form: S = Z_(p)[t, zg, x] (t a ring VARIABLE), I = the chart ideal with zg g(t) - 1, q a maximal ideal above p
(a boundary point over t0). Lemma N of M83 is stated for any noetherian S, so Corollary T applies verbatim:
- (T1f) theta^k in I_q + p S_q: Lemma C at t0 with D(t0) != 0 gives exactly this (the proof of Lemma C is in the
  family ring);
- (T2f) p a nonzerodivisor on S_q/(I + theta^k)_q: Lemma G' with Lambda = Z_(p), fraction field Q, t a variable: the
  FULL Groebner basis of J_k in Q[x, zg, t] (rational NUMBERS as coefficients), reconstructed from msolve bases at
  several primes, verified in Singular over Q. One computation gives (T2f) at EVERY t0: no exceptional class.
- conclusion: theta^k in I_q, so every zero over every arc through the residue disc of t0 that reduces to q has
  theta = 0. Flatness of the single arcs is not needed (it can fail and does at t = 3).
So the only residue classes left are the roots of D(t) of Lemma C ((T1f) fails there: the family order of theta
jumps). D = 1 for a3vwt, a2vwt (localised), nr2wt, nr3wt, Bs, Bn. D != 1 only for the corner units with theta = T:
cut, cvt (degree 9: roots 3, 6, 27/5 double, -98/129, two quadratics), crt (degree 8: the same without 3), Z2
(degree 2: 149/53, -191/60).
Plan for the corner units: theta = the product of the boundary variables (T U; T U Y), localised at the corner:
the roots of D are where boundary zeros of the other divisor (U = 0: the 20 points of Bs, ...) run into the corner;
with theta = T they are an obstruction, with theta = T U they are part of the boundary. Test whether D = 1 then.

## Done

- 11:57 a3vwt, k = 1, family form (T2f): full block-order basis (78 elements, t a variable) reconstructed from M83's
  28 pickles (122-bit coefficients), validated at 65521, 65519, 1000003, same leading monomials at all 31 primes;
  Singular over Q: G1 1/1, G2 0 of 25 (4 s). `runs/frecon_a3vwt_k1.txt`. With D = 1: **a3vwt closed at every t0
  mod 65521 except the guards (CLAIM)**. Tool: `work/frecon.py`; structure probe `work/fstruct.py`.
- fstruct on M83's pickles: rtT and vtT need a few more primes than 28 (5 elements fail at the 434-bit bound), utT
  many more (93 of 102 elements fail).

- 12:15 a3vwt rerun with the second engine for (G'3): Singular alone at 65521 and 65519 (degrevlex std of J_1 mod q,
  G mod q in it, G mod q a Groebner basis for the block order, J_1 mod q in (G mod q)): all pass, 3 s each. (The first
  form of this check, Singular std with the block order mod q, gave no answer in 20 min and was dropped.)
- 12:09 `runs/thick_t3.txt` (`work/thick.py`, thickenings t = 3 + s, s^m = 0, p = 65521): with theta = T the corner
  units utT, vtT have T in J at m = 1 and NOT at m >= 2 (4 resp. 8 corner points with multiplicity): the family order
  jumps at t0 = 3, as D(3) = 0 says. With theta = T*U (T*W), localised at the corner: theta in J_m for m = 1..4, k = 1
  and 2. So theta = product looks right at t0 = 3 (to order s^4; the certificate is a cluster job: local msolve run
  for utP killed at 3 GB after 5.5 min, unfinished; the local-order standard basis in Singular ran out of memory).
  At t0 = 3 the T = 0 zero set of utT/vtT has dimension 2 (generic t0: 1): the wt-top forms degenerate at t = 3.
- 12:21 **Diagnosis of the failed reconstructions (orchestrator's question, RECON400 Bn 30353966: 54435 failures at
  6200 bits against 54449 at 1116 bits).** `work/diag_recon.py`, `runs/diag_recon_Bn.txt`, `runs/diag_recon_Bs.txt`
  (31 local primes each). The families ARE one object: identical full sets of leading monomials and identical
  minimal-element structure at all 31 primes. The cause is the FORM of the elements trecon.py reconstructs: of Bn's
  21 minimal elements, one (a3*sig*mp, leading coefficient of degree 131 in t) has ordinary heights (2879 of 2886
  terms reconstructed at 28 primes, growing steadily with the number of primes); the other 20 have leading
  coefficients of degree 0-66 but tails of t-degree 143 with about 2870 terms each, of which 1-30 are reconstructed
  at every n from 4 to 28 primes (flat). These are block-order elements with t a VARIABLE: their tails are
  polynomial representatives modulo the degree-131/143 polynomials in t (Bezout-type cofactors), with heights of the
  order of degree x height (10^4-10^5 bits or more), not rational functions of small height. More primes will not
  help in any practical range. Bs: the same picture (t-degree 41-47; 8401 of about 12000 terms fail, flat in n).
  Fixes: (a) reconstruct the Q(t)-REDUCED basis (divide by the leading coefficient, inter-reduce over F_p(t),
  rational-function reconstruction in t, then CRT), or (b) drop the Q(t) form: the family form needs a Groebner
  basis in Q[x, t] for ANY order, and degrevlex with t a variable is cheap (J_1 at 65521: Bn 4.9 s, 424 elements;
  Bs 10.8 s, 269; rtT 1.2 s; utT, vtT 25 s; `runs/ffam_drl_cost.txt`). (b) is what this lane does next.

- 12:36 Old-style jobs: told the orchestrator to cancel RECON400 Bs and qtT, Z2U fams/recon/t1fam (block order; Z2
  families OOM at 64 GB) and to keep RECON72 utT 30350455, T1HIGH 30349424, QTT cert 30349464 (bulletin 12:36).
- 12:32 `runs/jump_65521.txt` (`work/jump.py`; NOTE in the log: its "dim" is the fibre dimension minus 1): where
  J_k jumps in the family mod p (thickenings s^m, m <= 3). t0 = 3 is a genuine jump (fibre dimension 2 instead of 1)
  for a3vwt, utT, vtT (theta = T) and utP, vtP; NOT for rtT, Bs, Bn (Bs, Bn: 18 points instead of 20, flat: two
  points leave the chart). (T2f) of a3vwt holds all the same: the jump is (t - 3)-torsion over Q, not p-torsion.
- 12:40 `runs/thick_roots.txt`, `runs/thick_Z2.txt`: at t0 = 6, 27/5, -98/129 (roots of D for theta = T) the
  product theta = T U (T W, T Z) lies in J_m for m <= 4, T alone does not (not even in the fibre). Z2 at a root of
  42t^2 - 108t - 5: T, T U and T Y fail, **T U Y** passes: Z2 needs the product of all three boundary variables.
- 12:44 **crt with theta = T Z: D = 1** (`runs/cert_rtP_k1_65521.txt`, driver `cluster/job.sh cert 65521 rtP 1 2 600
  "T;Z"`; 722 basis elements, 194 s, 1.7 GB): (T1f) of the r-corner at EVERY t0 mod 65521 (with theta = T: D of
  degree 8). Since D = 1 the certificate ideal equals J_1 = I + T Z (same 722 elements; one prime costs 105 s here).
- 12:47 **rtT (theta = T, k = 1): (T2f) verified** (`runs/frecon_rtT_k1.txt`): degrevlex basis with t a variable, 95
  elements, 72 CRT primes (529-bit coefficients; 28 primes were not enough), Singular over Q 54 s, (G'3) by Singular
  at 65521 and 65519. So crt with theta = T is closed at every t0 off the roots of its D (degree 8), guards excepted.
- 12:37 full block bases of M83's pickles (`runs/fstruct_block.txt`): a2vwt k=4 (139 elements, 321 bits) and nr3wt
  k=5 (62 elements, 355 bits) reconstruct from 28 primes: verification running (`runs/frecon_a2vwt_k4.txt`,
  `runs/frecon_nr3wt_k5.txt`). nr2wt k=4: one element of 75 (829 terms) is not reconstructed at 28 primes
  (`runs/hprofile_nr2wt_block.txt`): more primes or degrevlex.
- 12:28 Bn in degrevlex with t a variable: 424 elements, 279044 terms; at 28 primes 4 % of a sample is reconstructed,
  growing slowly with the number of primes (`runs/hprofile_Bn_drl.txt`, `runs/frecon_Bn_k1.txt`): heights of the
  order of 10^4 bits. Unfinished; 72 primes running locally for a better estimate.
- CERTP submitted 12:45 from a worktree pinned at 44f643d: utP 30365374, vtP 30365375, rtP 30365376 (65521);
  utP 30365378, vtP 30365379, rtP 30365380 (65519); Z2P 30365381 (65521).

## Next steps

1. Put in CERTP results as the orchestrator sends them (what each answer means: `cluster/README.md`).
2. Request FRECON: (T2f) for the product-theta corner units (rtP, utP, vtP, Z2P), nr2wt k=4, and a height
   measurement for Bs, Bn.
3. utT, vtT (theta = T) degrevlex families are running locally (`runs/fams_utT_k1_drl.txt`, `fams_vtT_k1_drl.txt`),
   then `frecon.py`.
4. Bs, Bn: if the heights are out of reach, the alternative is I62 (raw coordinates: no zero of the raw core on
   nr2 = 0 off L modulo p, L-rigidity; no characteristic-0 input).
