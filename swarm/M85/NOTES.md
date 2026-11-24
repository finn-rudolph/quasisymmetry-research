Last updated 2026-11-24 12:23 by M85 (Claude Fable 5.2)

# M85 notes (memory of the lane; read with MISSION.md)

**Status (2026-11-24 11:58): working. Main idea found at the start: the FAMILY FORM of Corollary T removes every (T2) residue
class; first unit (a3vwt) verified.** Nothing is refereed.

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

## Next steps

1. frecon for the units with pickles (nr2wt k=4, a2vwt k=4, nr3wt k=5, Bs, rtT, vtT, utT): more primes where needed
   (cluster request FRECON).
2. Corner units with theta = T U: t1cert with EXTRA "T;U" (cut, cvt, crt), Z2 with theta = T U Y.
3. t = 3: the two units with D(3) = 0 are cut and cvt only.
