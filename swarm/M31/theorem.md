# M31: statements and proofs

Evidence levels used below. **PROVED (certificate)**: a polynomial identity over Q, or a chain of such identities
(straight-line certificate, Section 2), checked by exact multiplication with two independent programs (python-flint and
Singular). What such a proof trusts is stated in Section 1.4. **CLAIM**: exact arithmetic mod p, or a characteristic-0
computation that is not certified (msolve's multi-modular mode, a Singular `std` without lift), or numerics.
Statements about jets are not statements about fields: they enter the field theorem only through M27's Theorem A
(`swarm/M27/theorem.md` Sec. 3) and the guide's Section 4.4.

## 1. The object: the pointwise line system at an axis-type point, in characteristic 0

### 1.1 Variables
Notation of `swarm/M27/theorem.md` Sec. 1 and `swarm/M25/linesys.py`. The symmetry line l is the x-axis, w = y + i z, the
base point is x0 = 0 with a(0) = 0 (axis-type point) and k(0) = 1 (scaling). Real variables:

    parameters   h0, g0 (g0 != 0), s0
    adapted jets a_n (n >= 2), s_j (j >= 1), nr_n, ni_n (n >= 2)        [n_n = nr_n + i ni_n]
    a(X) = a_1 X + a_2 X^2 + ...,   m(X) = 1 + p X + n_2 X^2 + ...,   s(X) = s0 + s_1 X + ...
    a_1 = g0/2 - 2 h0 + 2 s0,       p = -1 + i (h0 - g0/2 - 2 s0)

From them (all series in X with polynomial coefficients, because a(0) = 0, m(0) = 1):

    c_1 = (1 - i a)/m,      lambda = c_1'/c_1 = k + i h,
    (1 + a^2) g = 2 (k a)' + 4 k h - 4 (k^2 + h^2) a - 4 k s                                  (E0)
    24 gamma_3 = (-5 k^2 - 3 h^2 + 3 k' - 2 g a) + i (2 g - 6 k h + h'),     c_3 = gamma_3 c_1^2 / conj(c_1)

and, for odd m >= 5, further complex unknowns c_{m,j} (Taylor coefficients of c_m). The potential is the odd harmonic
polynomial

    chi = Re sum_{m odd} sum_{j >= 0} a_{m,j} |w|^(2j) c_m^(2j)(x) w^m,     a_{m,j} = (-1)^j m! / (4^j j! (j+m)!)

and F = |grad chi|^2, G = B.grad F, H = B.grad G, T = det(grad F, grad G, grad H), W = det(grad F, grad G, B),
D = grad W . (grad F x grad G). The symmetric jets (Killing witness along the line) are s0 = 0, s_j = 0, n_j = 0 with
the a_n free (M27 Fact 1). In these variables (AX) reads: (i) s0 = 0; (ii-a) s0 = 0 => n_2 = 0; (ii-b) s0 = 0, n_2 = 0
=> s_1 = 0 and n_3 = 0 (M27 theorem.md Sec. 3, Remark 3; U(x0) = 2 n_2, and with n_2 = 0: U'(x0) = 6 n_3).

### 1.2 Conditions
**Definition.** For L >= 5 the *conditions of nominal stage <= L* are the coefficients of total degree <= L - 4 in
(x, y, z) of the Taylor expansions of T and D at the base point, as polynomials over Q in the variables of 1.1 (chi is
needed to total degree L only: the jets a_n, n_n with n <= L - 1, s_j with j <= L - 3, c_{m,j} with m + j <= L).

**Fact E (exporter, `qexp.py`).** Stage by stage (w = 5, ..., L) the coefficients of total degree w - 4 are affine in
the jets c_{m,w-m} (m >= 5), and these can be solved with pivots that are non-zero rational multiples of g0 (the
program accepts no other pivot and stops if one is missing; it reports "pending []" at every stage). Hence, for
g0 != 0, the conditions of nominal stage <= L are equivalent to: explicit formulas for the c_{m,j}, and the vanishing
of finitely many polynomials

    F_1, ..., F_N  in  Q[h0, g0, s0, a_n, s_j, nr_n, ni_n]                (the RAW conditions of stage <= L),

obtained from the remaining coefficients by multiplying with a power of g0 and removing the g0-content. The raw
conditions are what the dumps `runs/<tag>_L<L>.json` contain; all statements below are about them.

Sizes (seconds on one core): (ii-b) [s0 = 0, n_2 = 0], stage 9, (h0, g0) symbolic: 37 conditions <= 587 terms, 0.7 s;
(ii-a) [s0 = 0], stage 10: 55 conditions <= 4383 terms, 9 s; (i) [(h0, g0, s0) all symbolic], stage 10: 55 conditions
<= 12305 terms in 27 variables, 30 s.

### 1.3 Cross-check against the mod-p engine
`cmp_m27.py`: M25/M27's pointwise engine (`swarm/M25/pjet2.py`, complex (w, wbar) series over F_p, fed as in
`swarm/M27/ax4_adapted_par.py`) against `qexp.py` (real Cartesian series over Q, written independently), for the (ii-b)
system at stage 9:
- (h0, g0) symbolic in both, then specialised at random values: the raw conditions have the SAME F_p-span at every
  stage 5, ..., 9 (ranks 1, 2, 8, 8, 18), modulo 65521 and modulo 32009 (unspecialised, the two lists differ by a change
  of basis with coefficients in F_p[h0, g0]);
- (h0, g0) numeric in both, e.g. (3, 5): the two lists generate the SAME ideal (mutual membership by Groebner bases,
  Singular mod 65521); here the lists differ by multiples of lower-stage conditions, so the per-stage spans differ.
- `cmp_self.py`: the numeric export of `qexp.py` equals its symbolic export specialised (cumulative spans, exact).
This compares the two exporters, not the derivation of the line system (M25, accepted in outline by the referee).

`check_dict.py` (exact rationals; random data that do NOT solve the equations; five data sets, L = 8, 9): with
u := grad F x grad G / W computed from chi as a Taylor series, the adapted variables have the meaning used in M27's
Theorem A, as identities of x-series on the line (orders 0..2): W = 2 k g b^6; b u0 . e_perp = a (e_perp = e_par x e_x);
b S_u(e_x, e_perp) = s (so the strain identity (E0) is kinematic: it holds for every odd harmonic chi with W != 0);
u_y + i u_z = (1 - i a)/c_1 = m. So s_j are the Taylor coefficients of the strain function on the line and n_j those of
u_c: Theorem 1 is the statement "s'(x0) = 0 and U'(x0) = 0" of (AX)(ii-b).

### 1.4 What a certificate proves and what it trusts
A certificate (Section 2) proves a statement about the polynomials F_i in a dump. It trusts (1) `qexp.py`, i.e. that
the F_i are the raw conditions of 1.2 (supported by 1.3); (2) M25's Lemma 1 / M27's Theorem A for the passage from
fields to these conditions. It does not trust any Groebner-basis program: every step is re-multiplied.

## 2. Certificates

A *straight-line certificate* (`*.slp`, text) is a list of polynomials e_0, e_1, ... in Q[variables]:
RAW elements (the F_i of a dump, with the sha256 of the dump), optional GEN elements (the equation of a parameter locus),
and STEP elements e_k = (sum_j m_j e_j)/d with explicit multipliers m_j (j < k) and a divisor d that is a rational
multiple of a product of declared GUARD polynomials; finally CLAIMs e_k = P. By induction every e_k vanishes at every
common zero of the RAW and GEN elements at which no guard vanishes; the identities hold in Q[variables], so the common
zero may have complex coordinates.
Checkers: `slp_verify.py` (python-flint: recomputes every combination by multiplication, checks every division by
multiplying back, checks that every divisor is a product of guards, compares the claims) and `slp2singular.py` (writes
the same checks as a Singular script and runs it: independent parser and arithmetic). The generator (`slp.py`,
`iib_cert.py`) is not trusted; multipliers come from pseudo-substitution of variables that occur linearly and from
Singular's `lift` / `liftstd` in small rings.

## 3. Theorem 1: (AX)(ii-b) off the line 16 h0 + g0 = 0, at stage 9, over Q

**Theorem 1 (PROVED, certificates).** Let s0 = 0 and n_2 = 0. Let h0, g0 be complex numbers with g0 != 0 and
16 h0 + g0 != 0. Then every common zero (real or complex) of the raw conditions of nominal stage <= 9 has

    s_1 = 0,     nr_3 = 0,     ni_3 = 0.

In particular for real (h0, g0) with g0 (16 h0 + g0) != 0: every real solution of the pointwise line system of nominal
stage 9 with s(x0) = 0 and U(x0) = 0 has s'(x0) = 0 and U'(x0) = 0, the hypothesis of M27's Lemma F.
No reality is used, and there is no exceptional point: the complex statement holds on the whole chart.

Proof. Put d := 12 h0^2 - 5 h0 g0 - 2. The set {g0 != 0, 16 h0 + g0 != 0} is the union of three charts, each with a
certificate whose claims are (unit of the chart) x target:

| chart | parameters | certificate | claims (checked) |
|---|---|---|---|
| C | h0 = 0, g0 != 0 (raw conditions exported at h0 = 0) | `cert/cert_iib_C.slp` (113 steps) | s_1; nr_3; ni_3 |
| A | g0 h0 (16 h0 + g0) d != 0 | `cert/cert_iib_A.slp.xz.part00,01` (248 steps, 7.9 MB) | (16 h0 + g0) s_1; d^4 nr_3; ni_3 |
| B | d = 0, g0 h0 (16 h0 + g0) != 0 (GEN: d) | `cert/cert_iib_B.slp` (210 steps) | (16 h0 + g0) s_1; g0^3 h0^3 (16 h0 + g0)^3 nr_3; ni_3 |

(In chart A, B the claim "ni_3" means: ni_3 lies in the ideal of the raw conditions after localisation at the guards;
it is obtained from the pivot relation of ni_3 by removing the multiples of s_1 and nr_3.)
`verify_iib.sh` regenerates the two raw dumps with `qexp.py`, compares them with the certified dumps, and runs both
checkers on the three certificates: output `runs/verify_iib.txt`.  QED

**How the certificates were found (the readable part of the proof).** All relations below are elements of the ideal of
the raw conditions, over Q[h0, g0]; write h, g for h0, g0 and n := nr_3.
1. Stage 5 is one condition: (16 h + g) s_1 = 0. (This is Lemma F's coefficient 4 (16 h0 + g0) j sig_0 at j = 1.)
2. With s_1 = 0 the conditions of stages 6, 7 contain two relations that are linear in (nr_3, ni_3, s_2):
       12 (1 + 4 h g - 8 h^2) nr_3 - 6 (8 h + g) ni_3 - 2 (16 h + g) s_2 = 0,
       (96 h^2 - 51 h g - 3) nr_3 + 12 h ni_3 + 8 h s_2 = 0,
   hence 4 h g s_2 = -3 C3 nr_3 with C3 = 192 h^3 - 72 h^2 g - 17 h g^2 - g (M27's guard C3) and
   12 h g ni_3 = (1152 h^3 - 528 h^2 g - 51 h g^2 - 3 g) nr_3. So n = 0 gives ni_3 = s_2 = 0 where h g != 0.
3. Eliminating s_2, ni_3, s_3, ni_4, nr_4, s_4, ni_5, nr_5, s_5, ni_6, nr_6 in this order, each from a condition in which
   it occurs linearly, uses only pivots that are monomials in g, h and 16 h + g. What remains is

       n f_i(h, g, a_2, a_3, a_4, n) = 0,     i = 1, ..., 11,

   with cofactors f_i of 13 to 153 terms (M27's order left 26 to 535 terms and the additional guards 8 h + g, C3).
4. Two cofactors are linear in (a_2, n):
       f_1 = 16 (6 h^2 + 2 h g - 3) a_2 - 1152 h n + A_1(h, g),     f_4 = 16 (18 h^2 - 12 h g - 1) a_2 + 1152 h n + A_4(h, g),
   so f_1 + f_4 = 32 d a_2 + B(h, g): on a non-symmetric branch (n != 0), where d != 0,
       a_2 = -B/(32 d),     n = R(h, g)/(1152 d)
   with explicit B (9 terms) and R (13 terms, degree 6 in h); a_3 and a_4 are then determined by cofactors in which
   they occur with coefficients c g h^2 and c g^2 h^4, and three cofactors remain: polynomials Q_1, Q_2, Q_3 in (h, g)
   alone (40, 34, 80 terms; bidegrees (13,8), (12,7), (20,12)), pairwise coprime.
5. Chart A: the ideal (Q_1, Q_2, Q_3) of Q[h, g] is zero-dimensional of degree 24: one primary component over the six
   points 194625 g^6 + 1556269 g^4 - 1305472 g^2 + 29584 = 0, h = h(g) (four of them real), multiplicity 4 each; at
   these points d = 0 and R = 0. Singular's `lift` gives d^4 = sum u_j Q_j (the u_j have coefficients with about 16000
   digits: this is why the certificate has 7.9 MB). So n d^4 lies in the ideal: n = 0 on chart A.
   The six points are an artefact of the division by d, not exceptional parameters:
6. Chart B (d = 0): the 11 cofactors together with d generate the unit ideal after inverting g h (16 h + g)
   (Singular `liftstd` with a Rabinowitsch variable; multipliers of at most 826 terms): there is no common zero of the
   cofactors at all on the conic. So again n = 0.
   (Both facts together: after eliminating n, a_3, a_4 with monomial pivots, four polynomials p_j(a_2; h, g) remain, and
   they generate exactly the prime ideal (h, 16 a_2 - 9 g) of Q[a_2, h, g]: Singular `std`, not part of the proof.)
7. Chart C (h = 0): here the elimination is linear throughout and leaves nothing: s_1 = 0 (stage 5: g s_1), nr_3 = 0
   (stage 7: -3 nr_3 after s_1 = 0), then ni_3 = s_2 = 0.

Remarks. (a) Theorem 1 is the statement M27 had modulo 65521 and 32009 ("(ii-b) for all (h0, g0) off the line
16 h0 + g0 = 0 at nominal stage 9"), now in characteristic 0 and without the guard loci 8 h0 + g0 = 0, C3 = 0 (they were
artefacts of the elimination order). (b) Stage 9 does not decide the line 16 h0 + g0 = 0 (M27): see Section 4.
(c) The statement is complex: (ii-b) needs no positivity.

## 4. The line 16 h0 + g0 = 0

### 4.1 Theorem 1' (PROVED, certificate): on the line, s_1 = 0 implies n_3 = 0 (stage 9)
Let s0 = 0, n_2 = 0, g0 = -16 h0 with h0 != 0 complex. Every common zero of the raw conditions of nominal stage <= 9 on
the line (exported with `qexp.py --L 9 --n2zero 1 --g0 '*-16'`) that has s_1 = 0 has nr_3 = ni_3 = 0.
Certificate `cert/cert_iib_D2.slp` (207 steps; guard h0; GEN element s_1): claims h0^5 nr_3 and ni_3; checked by both
programs (`verify_iib.sh`). So on the line the only missing part of (ii-b) is s_1 = 0.

### 4.2 s_1 = 0 on the line (stage 10): CLAIM
On the line the stage-5 condition (16 h0 + g0) s_1 = 0 is void and s_1 is a second unknown. Raw conditions at stage 10:
`qexp.py --L 10 --n2zero 1 --g0 '*-16'` (50 conditions, 0.4 s). After the linear elimination of the s_j, n_j (pivots:
powers of h0) 26 conditions in (h0; a_2, ..., a_6; s_1, n) remain (19 to 284 terms); with s_1 inverted, a_3, ..., a_6 are
slaved (pivots h0^i s_1^j) and 18 polynomials in (a_2, n, s_1; h0) remain (18 to 206 terms). **CLAIM**: with s_1 h0
inverted they generate the unit ideal: modulo 65521 (msolve, coefficients reduced mod p) and in characteristic 0 by
msolve's multi-modular computation (3 s; not a certificate). The stage <= 9 part alone is not the unit ideal: a
minimal generating subset has five polynomials E1, E2, F3 (stage 9) and F4, F5 (stage 10), so over each h0 the
non-symmetric stage-9 jets with s_1 != 0 form a finite set, and stage 10 excludes them. This agrees with M27 (two
primes, larger formulation). A certificate needs a lift over Q(h0): Singular exceeded the lane's 3 GB after 8 minutes;
prepared as cluster job LD (`cluster/README.md`: two variable orders, exact verifier, gcd of the two targets).

## 5. Slices of (i) and (ii-a) by pure stage (CLAIM: msolve mod 65521 with reduced coefficients, and msolve char 0)

`slices.py`: at a rational parameter point the raw conditions over Q, elimination of all variables with constant pivots
in stage-pure passes (after pass w the conditions of stage <= w are equivalent to the raw ones of stage <= w), then
Groebner bases (msolve) and dimension / degree of the leading-monomial ideal (Singular).

**(i)** [s0 != 0]. Five unknowns remain: (s_1, s_2, nr_2, ni_2, nr_3); stage 9 is a square system (5 conditions of
degrees 6, 8, 5, 7, 9), stage 10 adds 13 more.
- Stage 9: zero-dimensional. Degree 536 at 142 of 150 random rational points (h0, g0, s0); it drops exactly on four
  planes found in the sample: h0 = s0 (by 1), 4 h0 + 5 g0 = 0 (by 1), g0 = 2 h0 (by 2), 2 h0 + s0 = 0 (by 2), additively
  on intersections. So the non-symmetric stage-9 jets form a cover of degree 536 of the parameter space, and solutions
  go to infinity over these planes. At (1, 6, 1) (degree 535) the eliminating polynomial over Q (msolve -P 2, 52 s;
  coefficients of 5177 digits) is irreducible: the 535 points are one Galois orbit; 55 of them are real (M32).
- Stage 10: the unit ideal at all 150 points, modulo 65521 and in characteristic 0, including the eight points on the
  four planes. No candidate counterexample.
- The plane h0 = 0 (umbilic crossing) is different: there (i) is decided one stage earlier. At (0, 6, 1), (0, -3, 5/2),
  (0, 2, -7): stage 7 leaves a 4-dimensional family (degree 9), stage 8 a 4-dimensional family (degree 62), and stage 9
  is the unit ideal (`stage_unit.py`, mod 65521). The parametric system at h0 = 0, stage 9, over Q
  (`qexp.py --L 9 --h0 0 --s0 sym`, then `elim_explore.py --with-a --high-first`: 3 s) has 21 conditions (73 to 6161
  terms) in 10 unknowns with the guards g0, s0, g0 + 8 s0, g0 + 16 s0, g0 + 24 s0; allowing pivots in Q[g0, s0, nr_2] it
  reduces to 6 conditions (1931 to 56024 terms) in (a_2, nr_2, ni_2, ni_3). msolve on the 21 conditions with (g0, s0)
  as variables exceeded 2.8 GB after 4 min: a small cluster job, and the queued job AXh0 could run at stage 9.
  (Six conditions for four unknowns and two parameters: finitely many exceptional (g0, s0) at stage 9 are not
  excluded by the count; none was met.)
**(ii-a)** [s0 = 0]. Unknowns (a_2, ..., a_6, s_1, nr_2, nr_3) after elimination.
- Stage 9: the symmetric component {s_1 = nr_2 = nr_3 = 0} and a zero-dimensional non-symmetric part (nr_2 != 0) of
  degree 338 at 75 of 79 random rational (h0, g0); 337 on g0 = h0 (3 points), 331 at (1, 3).
- Stage 10: the ideal is exactly the linear ideal (s_1, nr_2, nr_3) (reduced), and the part with nr_2 != 0 is the unit
  ideal, at all 79 points, modulo 65521 and in characteristic 0.
- On the line h0 = 0 the non-symmetric part is already the unit ideal at stage 9 (slices (0, 6), (0, -5/2)), as for (i).
  The one-parameter system (h0 = 0, g0 symbolic, stage 9) is small over Q (24 conditions of at most 625 terms after the
  elimination of the ni_j; with pivots in Q[g0, nr_2]: 7 conditions of at most 1790 terms in (a_2, nr_2, ni_2, ni_3, ni_5)),
  but msolve mod 65521 exceeded 2.9 GB after 4 minutes on both forms: cluster job H9 (`cluster/README.md`).
So over C, at every point tried, the symmetric linear component is the only component of the stage-10 variety, and it
is reduced; all structure (degree-536 and degree-338 covers) lives at stage 9. Logs: `runs/sweep_i_s11.txt`,
`runs/sweep_iia_s12.txt`. Homotopy continuation (HomotopyContinuation.jl, polyhedral start, 2080 paths) found only 396
of the 535 points at (1, 6, 1): the solutions have norms up to 1e6 in these coordinates; exact slices are both cheaper
(0.1 s to 3 s) and reliable.

## 6. What the slices do not prove, and a test that failed

Let E be the set of complex parameters over which a non-symmetric stage-10 solution exists. E is constructible; empty
fibres at random points are evidence that E lies in a proper algebraic subset, not a proof (p x - 1 = 0 has no solution
at p = 0 and one for every other p). E is contained in a proper CLOSED subset as soon as, at one point p0 with empty
fibre, no solution of nearby fibres can escape to infinity (properness of a compactified family over p0); then generic
validity would follow from ONE exact slice. Two cheap sufficient tests were tried for (i) and both fail:
- weighted top forms of the parametric core (20 conditions in (a_2, nr_2, ni_2, nr_3, ni_3) over Q[h0, g0, s0],
  `proper_i.py`, `proper_search.py`): for every weight vector in {1,..,4}^5 the top forms at (1, 6, 1) have common
  non-trivial zeros (for the standard and the dilation weights every top form is a power of nr_2);
- Bernstein's bound for the stage-9 square system: mixed volume 628 > 536 (`hc_mv9.jl`): the bound is not attained,
  92 roots are structurally at toric infinity, and the stage-9 solutions do go to infinity over the four planes above.
So a proof of generic validity from slices would need the toric (tropical) structure at infinity; not done.
The parametric core itself is cheap to produce over Q ((i): 150 s, 20 conditions of 1895 to 111103 terms; (ii-a): 2 min, 26
conditions of 398 to 14069 terms in (nr_2, ni_2, nr_3; a_2..a_6)), but it is NOT a better msolve input than M25's
variables: the line (1, 6, s0) with all 20 conditions and the guard (msolve, grevlex, mod 65521) was stopped at 2.85 GB
after 9 min (M25's s-line in its own variables: 191 s, 650 MB). Over-elimination raises the degrees.

## 7. A defect of msolve 0.11.0 in prime characteristic (verified)

A leading coefficient >= 2^31 is truncated to 32 bits before the polynomial is made monic; non-leading large
coefficients are reduced correctly. Minimal example: the input `x,y / 65521 / 4294967301*x^2+7*x*y+5` returns
x^2 + 39314 x y + 1 (the basis of 5 x^2 + 7 x y + 5) instead of x^2 + 40737 x y + 38458. Consequence here: for three
polynomials E1, E2, E3 = E2 - 36 s_1 h0^2 E1 with a Rabinowitsch polynomial msolve returned `[1]` although the ideal is
not the unit ideal (Singular: 61-element basis; msolve with reduced coefficients: the same 61). Inputs written from
python-flint nmod polynomials (M25, M27) are reduced and not affected; characteristic 0 was not affected in the tests.
