Last updated 2026-11-18 22:53 by M42 (Claude Opus 5.5)

# M42: generic validity of (AX)(i): a reduction, the structure at infinity, and where the proof stops

Evidence words as in `rules/COMMON.md`. Nothing here has been refereed. Statement (A) of the brief ("(i) holds for all
(h0, g0, s0) off a proper algebraic subset", exact over Q) is NOT proved. What is proved is a reduction (Lemma 1),
exact facts about the system (Section 2), and a precise location of the obstruction (Section 3): one structural point
O* at infinity.

## 0. Objects

- Raw conditions: M31's exporter `swarm/M31/qexp.py` (QEng(L, 'sym', 'sym', 'sym'), (h0, g0, s0) symbolic, k = 1).
- Stage-9 core (`core_sym.py`, 8 s): stage-pure fraction-free elimination as in `swarm/M31/slices.py`, but a pivot may be
  a polynomial in the parameters only, non-zero at p0 = (1, -2, 3/2). Result: five polynomials F = (f_0..f_4) in
  x = (s1, s2, nr2, nr3, ni2) over Q[h0, g0, s0], total degrees in x 6, 8, 5, 7, 9 (783 to 14032 terms); the guards
  (irreducible factors of the parameter pivots) are g0, s0, h0. Off {h0 g0 s0 = 0} the stage-<=9 conditions are
  equivalent to F = 0 (the 14 eliminated jets are polynomials in x divided by guard monomials). X9 := V(F) over
  U = {h0 g0 s0 != 0}.
- Stage 10: the 13 further polynomials G of the slice elimination (`core_slice.py`, pass 10; the symbolic stage-10
  elimination exceeds 3 GB). X10 := V(F, G).
- (AX)(i) at stage 10 says: X10 has no point over U. Exceptional set E := pi(X10) (pi = projection to the parameters).

Check (exact): F specialised at p0 is proportional, polynomial by polynomial, to the slice core of `core_slice.py` at
p0, with the same x-supports (64, 135, 43, 94, 190 monomials): no coefficient polynomial vanishes at p0
(`check_p0.py`). Both cores have vdim 536 at 65521 and 32003 (CLAIM) and the same reduced basis.

## 1. Lemma 1 (reduction; proved)

Let H be any finite set of polynomials in the stage-10 ideal (F, G) over Q[h0, g0, s0], let w in Z_{>0}^5 and let
d_h be the w-degree of h in x for generic p. Let Z be the closure of X10 in U x P(1, w) (x0 of weight 1). If

  (a) V(F, G)(p0) = empty (affine part of the fibre over p0), and
  (b) the w-top forms top_w(h)(p0, x), h in H, taken in degree d_h, have no common zero in C^5 \ {0},

then E is contained in a proper Zariski-closed subset of A^3 defined over Q.

Proof. pi: U x P(1, w) -> U is proper, so pi(Z) is closed in U. The w-homogenisations h^w(p, x0, x) (degree d_h)
vanish on X10 (embedded by x0 = 1), so their common zero set, which is closed, contains Z. Points of Z over p0:
(1) with x0 = 0: [0 : x] with top_w(h)(p0, x) = h^w(p0, 0, x) = 0 for all h in H, so x = 0 by (b): no such point;
(2) with x0 != 0: Z n {x0 != 0} is the closure of X10 in U x A^5, which is X10 itself (X10 = V(F, G) is closed there),
and its fibre over p0 is V(F, G)(p0) = empty by (a). So p0 is not in pi(Z), pi(Z) is a proper closed subset of the
irreducible U, and E = pi(X10) lies in it (in its closure in A^3 together with the guard planes). The same holds for
any proper toric compactification of A^5, with (b) replaced by "for every cone outside the negative orthant, the
facial system of H at p0 has no root in the torus". QED

Local form. It suffices that every point z at infinity over p0 (of the closure of V(H)(p0) in the compactification)
has a neighbourhood N in U x (compactification) with N n X10 = empty; the proof is the same (cover the compact fibre).

Remarks. (1) The brief's route (degree lemma: generic fibre of X9 has <= 536 points, plus 536 simple points at p0 none
in X10) is the special case H = F of the same properness argument; it needs more (finiteness and the count) than
generic validity does. (2) (a) holds: exact certificate at p0 in the (chi, u) jet model by X29; in the present model
CLAIM (Section 4). (3) h may be any element of the ideal, e.g. sum_j mu_j h_j for a syzygy mu of top forms
(degree falls): this is how (b) could be reached; the multipliers must be polynomial in p, not only valid at p0.

## 2. Exact facts about the stage-9 core

2.1 Mixed volume (exact; MixedSubdivisions via HomotopyContinuation.jl, `mvtest.py`): the generic supports of F (0
included) have MV = 628 (as M31 at slices). With s1 = u - ni2 (or ni2 = u - s1) the supports shrink (43 -> 41,
94 -> 92, 190 -> 187 monomials: structural cancellations) and MV = 618. Keeping a2 / a2, a3 / ni3 as unknowns (other
eliminations, `mvpart.py`): MV 629 / 629 / 628.

2.2 B-faces (B = (2, 4, 1, 3, 2) on x; exact, symbolic in p; `comps_sym.py`, `face_nr3.py`). Let in_B f_j be the
terms of maximal B-degree (B-degrees 7, 9, 6, 8, 10 for j = 0..4; 20, 38, 16, 29, 54 terms).
 (a) All five in_B f_j vanish identically on C1 = {nr2 = nr3 = 0, s1 + ni2 = 0}, for all (h0, g0, s0).
 (b) Restricted to {nr3 = 0, s1 = -ni2} the five in_B f_j have the greatest common divisor
         h0 * nr2 * (4 g0 s0 s2 + 96 nr2^2 ni2 - 3 g0 ni2^2)
     (flint gcd over Q[h0, g0, s0, s2, nr2, ni2]). Hence all in_B f_j vanish on
         C5 = {nr3 = 0, s1 = -ni2, 4 g0 s0 s2 + 96 nr2^2 ni2 - 3 g0 ni2^2 = 0}   for all p.
 (c) Each in_B f_j has nr3-free terms, so for w = B - eps e_nr3 (eps > 0 small) the facial forms are the nr3-free parts
     of the B-faces, and they vanish on {s1 = -ni2, 4 g0 s0 s2 + 96 nr2^2 ni2 - 3 g0 ni2^2 = 0}, which meets the torus
     of (s1, s2, nr2, ni2) in a 2-dimensional set (a curve modulo the weight action; rational torus points checked
     exactly for p0 and (3, 5, 7)). By Bernstein's theorem B, for every p with h0 g0 s0 != 0 at which no coefficient
     polynomial of F vanishes (a dense open set containing p0) the number of isolated torus roots of F(p, .) is
     strictly less than MV = 628: the BKK bound is not attained in these coordinates, and no facial (toric)
     properness certificate exists for F.
 Second check of (a), (b) in Singular, characteristic 0, on text written by `check_bfaces_singular.py` (off
 python-flint): C1 identically zero; each restricted B-face divisible by h0 * nr2 * (4 g0 s0 s2 + 96 nr2^2 ni2 - 3 g0 ni2^2).
 (d) The point O* := C5 n {s2 = 0} = {s1 = -ni2, nr3 = 0, s2 = 0, nr2^2 = g0 ni2 / 32} (one B-orbit, real when g0 ni2 > 0)
     and C1 n C5 = {nr2 = nr3 = 0, s1 = -ni2, s2 = 3 ni2^2 / (4 s0)} are defined for all p. At p0: O* has nr2^2 = -ni2/16.

## 3. The obstruction (CLAIM: Singular mod 32003; at p0 and at (3,5,7), 2/3,-7/5,11/4), (-5/2,9,1/3) where stated)

3.1 Points at infinity of P(1, B) for the stage-9 core (`bzero.py`; at p0 also mod 65521): V(in_B f_0..f_4) in C^5 is a 2-dimensional cone
with six minimal primes: C1 and C5 of 2.2 (dim 2, deg 1), C6 = {nr3 = 0, s1 = a nr2^2 + b ni2, s2 = ...} (dim 2, deg 1),
a torus curve cone C2 of degree 6 (s1 = a' nr2^2 + b' ni2, s2 = ..., a sextic in nr2, nr3, ni2), and two single
B-orbits C3, C4 in the torus. Same dimensions and degrees at all four parameter points (structural).

3.2 Weighted closures fail for every weight tried (`wscan.py`, `wscan10.py`): over all w in {1..5}^5 (57 distinct
top-form systems) the w-top forms of F at p0 have common zeros of dimension >= 2; the same for ALL 18 stage-10
polynomials (minimum dimension 2, at B and five neighbours; at B the torus part is 2-dimensional), and for all w in
{1..6}^5 in the coordinates (u, s2, nr2, nr3, ni2), u = s1 + ni2 (`wscan10u.py`; minimum dimension 2). The 18 stage-10
B-faces vanish on exactly the same six components as the 5 stage-9 ones (`bcurve10.py`): in the B-limit, stage 10
adds no condition at infinity.

3.3 Syzygy rounds (`rounds_p0.py`, `rounds10.py`): T_0 = B-top forms; round k adds the B-top forms of sum_j mu_j h_j for
generators mu of the syzygies of the current top forms. Stage-9 core at p0: round 1 (49 syzygies, 32 new generators)
leaves O* and the whole of C1, rounds 2, 3, 4 leave O* only; the true B-initial ideal (vdim 536, dim 0) is reached only in round 5, with 1232 generators; the fibre's
reduced GB w.r.t. wp(B) has 115 elements of B-degree 6..24. Stage-10 system (18 polynomials) at p0: round 1 (72
syzygies, 64 new generators) leaves O* and the point C1 n C5; round 2 (212 syzygies) leaves O* only; same at
(3, 5, 7) (there O*: nr2^2 = 5 ni2 / 32, as 2.2 (d) predicts). So: all of infinity except the single orbit O* is
removed by two rounds of degree falls; at O* the residuals vanish to high order.

3.4 O* is a genuine sink (numerical, `sink_num.py`, msolve real-root isolation, interval midpoints): at
p = (1, -2, 1 + 10^-3), at distance 10^-3 from M31's drop plane h0 = s0, the largest real stage-9 solution has
|nr2| = 4.4e9 and B-chart coordinates (s1+ni2)/nr2^2 = 7e-4, s2/nr2^4 = -7e-4, nr3/nr2^3 = 1e-7,
ni2/nr2^2 = -15.995 (O*: -16): the point that escapes on h0 = s0 goes to O*. (At 10^-5 the midpoints are too coarse
to read. The exact closure on that line, `sink.py`, gave no answer in 25 min.) So solutions really reach O* over
special parameters; a local analysis at O* must reproduce (at least) the factor h0 - s0.

3.5 Consequence. A proof of (A) along Lemma 1 needs either (i) degree-falling elements of the ideal, polynomial in p,
whose top forms at p0 do not vanish at O* (at p0 they exist from round 5 of the stage-9 core on; lifting rounds 1-5 to
symbolic p is a Groebner computation over Q(h0, g0, s0) of the size that failed on the cluster), or (ii) a local
analysis at O*: show that no branch of X10 (or X9) tends to O* as p -> p0. O* is a structural point where first-order
(cleanness / residual) arguments fail for stage 9 AND stage 10; a weighted blow-up at O* with p-dependence to some
order is the natural next step (Section 5).

## 4. The slice at p0 in this system (CLAIM)

`rur_p0.py`: msolve -P 1 in characteristic 0 (multi-modular: evidence) on the p0 core: separating variable ni2,
eliminating polynomial w of degree 536 (coefficients up to 2529 digits), d = w'. `rur_check_modp.py` modulo
1000000007 and 998244353: w squarefree; all five f_j(p0) vanish on x(T) = (-v_i(T)/(c_i d(T)), ni2 = T); the scaled
Jacobian determinant is coprime to w (536 simple points); the 13 stage-10 polynomials have no common zero with w
(gcd 1). Exact verification over Q in python-flint (`rur_verify.py`) is correct but too slow (w is not monic: about
3 s per product mod w; hours); not run to the end. The upper bound "no further points at p0" is the same properness
problem as Section 3 (it is not implied by the RUR).

## 5. What would finish (A) (suggestions, not done)

- Local analysis at O*: coordinates sigma = 1/nr2, U = (s1 + ni2)/nr2^2, S2 = s2/nr2^4, N3 = nr3/nr2^3,
  V = ni2/nr2^2 - 32/g0; equations sigma^{m_j} f_j and sigma^{m_k} g_k; C5 is a smooth curve through O* (parameter V).
  Compute the local expansions to a few orders in (sigma, V) and to first order in p - p0 (truncated elimination over
  Q[dp]/(dp)^2 is cheap), and run a Newton-polygon / tropical analysis of branches with sigma != 0. The branches
  exist over h0 = s0 (3.4); check the other drop planes (4h + 5g = 0, g = 2h, 2h + s = 0) the same way.
- The generic B-degrees of the stage-10 polynomials must be shown equal to those at p0 (needed for Lemma 1 (b) with
  stage-10 elements); a support-propagation bound through the elimination suffices.
