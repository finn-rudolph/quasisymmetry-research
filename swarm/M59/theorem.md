Last updated 2026-11-19 18:00 by M59 (Claude Opus 5.5)

# M59: (AX0_2)(i) at stage 10, exact over Q for all (h, s) with h s != 0

DRAFT (numbers marked TBD are filled in from the runs).

Setting: M34 `theorem.md` Sec. 5 ("The pointwise statements (AX0_M)"), M = 2: X29's (chi, u) jet model
(`swarm/X29/inv_model.py`) driven as in M34 `ax0_par.py`, at an axis-type point with second jet
(a, h, k, r, t) = (0, h, 1, h, 2s - h), [x^1] gamma = g_1 = 0 imposed and g_2 = [x^2] gamma != 0, stage <= 10.
(AX0_2)(i) says: every such jet has s = 0.

## Statements

**Theorem 1 (off an explicit curve).** Let A in Z[h, s] be the polynomial of Sec. 2 (total degree 233; the stripped
denominator of the certificate of order degasc_rev). For every complex (h, s) with h s C7(h, s) A(h, s) != 0, where
C7 = (3h - 4s)(4h + 3s)(32h^5 + 32h^3 + 48h^2 s + 3s), there is no stage-10 jet as above.

**Theorem 2 ((AX0_2)(i) at stage 10).** For every complex (h, s) with h s != 0 there is no stage-10 jet as above.
Equivalently: for every complex h != 0, every such jet has s = 0.

With M53 Theorem 2 ((AX0_2)(ii) at stage 10 for every complex h != 0, refereed) the finite hypothesis (AX0_2) of
Theorem A0^(2) (M34 Sec. 5; h(x0) != 0 is a hypothesis there) is exact over Q at stage 10, for complex parameters.

Status: exact (TBD); unrefereed.  Before: CLAIM, `[1]` mod 65521 and 32003 for (h, s) symbolic (cluster jobs AX0M2i,
29430040 / 29436046, M34).

## 1. The system

Reduction (exact, over Q[h, s]). `ax0_q59.py` is M53's `ax0/ax0_q.py` (the refereed export path of M53 Theorem 2) with
only the output path changed; run with `--stage 10 --M 2 --h sym --s sym --elim 1 --prime 0`. It runs M34's exporter
path over Q: the stage <= 10 conditions after X29's constant-pivot elimination, g_1 = 0 appended, then M34's
`parelim.lin_eliminate` with pivots that are non-zero polynomials in (h, s) (each substitution x = -r/c, numerators
kept, contents in (h, s) divided out). Every pivot and every removed content factors into powers of h and s times
constants (printed guard list: `h`, `s`). So for h s != 0 every jet gives a common zero
x = (k3v1, k3v3, k4v2, k4v4, k5v1, k6v2) of the 45 reduced equations F_1..F_45 (rational coefficients, denominators
dividing 35) with g_M(x) != 0 (g_M the reduced numerator of g_2); with T2 = 1/g_M it is a common zero of F_1..F_46,
F_46 = T2 g_M - 1.  Export: `work/m2iq_L10.json` (sha256 63f35dc7202ed0df13837d4fdf48a924d07c3d35d2a8330355c2e0b01194387d;
committed as `runs/m2iq_L10.json.xz`).

K57 (export): reduced mod 65521 and mod 32003 the 45 equations, g_M and the guards equal the output of M34's driver
(the AX0M2i command of M34 `cluster/README.md`) up to scalars (`export_check.py`, `runs/export_check.txt`; TBD: the
original script run verbatim from a scratch tree, `control/run_m34_original.py`).

## 2. The certificates

Fixed-support linear system (K65/K67): cofactor supports from one Singular lift mod 2147483629 at a point of the line
(h, s) = (3, -7) + t(2, 5) (`runs/gen.supp.json`, 620 unknowns); pivot columns from one RREF in the column orders
degasc_rev, degasc_r1, degasc_r3 (`runs/gen.<order>.struct.json`, square 422 x 422).  The canonical solution
(bivariate engine `biv59.py`, M57's engine; `recon59.py`) gives, for k = 1, 2, 3, integer polynomials D_k(h, s) and
N^(k)_U(h, s) with

        D_k(h, s) = sum_U N^(k)_U(h, s) x^(m_U) F_(i_U)(h, s, x)        in Q[h, s, x, T2].

TBD table: order | D_k = h^a s^b C7-factors D''_k | numerators | bits | primes | content sha256.

Checks: `verify59_flint.py` (flint fmpz_mpoly, Lam D = sum N x^m (Lam F_i), Lam = 35, every x-monomial separately) and
`verify59_sing.py` (independently written; Singular, characteristic 0, ring Q[h, s], rows made integral by their own
denominators, every y-monomial separately); faults TBD.

Consequence: evaluation at (h0, s0) and at a common zero (x0, 1/g_M(x0)) gives D_k(h0, s0) = 0 for k = 1, 2, 3.

## 3. The curve C7

The exact factorisations D_k = c h^a s^b (3h - 4s)^e1 (4h + 3s)^e2 (32h^5 + 32h^3 + 48h^2 s + 3s)^e3 D''_k
(TBD exponents; exact division in Z[h, s]).  On the three components, one-parameter certificates over Q(t) (M53's line
tool `cert_line.py`, refereed; line systems by `mkline59.py`):
- h = 4t, s = 3t (all of 3h = 4s): orders degasc_rev, rev; gcd TBD (a power of t);
- h = 3t, s = -4t (all of 4h + 3s = 0): orders degasc_rev, rev; gcd TBD;
- the quintic, h = t, s = -32 t^3 (t^2 + 1) / (3 (16 t^2 + 1)): every affine point has 16 h^2 + 1 != 0 (else
  48 h^2 s + 3 s = 0 forces h^3 (h^2 + 1) = 0, impossible for h^2 = -1/16), so this parametrisation covers all of it;
  every row multiplied by (3 (16 t^2 + 1))^(its s-degree), the guard row T2' (Q^B g_M) - 1; orders degasc_rev and
  degdesc (the probed orders degasc_rev, rev, degasc_r1, degasc, degasc_lex all vanish at 4t^2 + 1 = 0, i.e. at the
  non-real points (+-i/2, -+i/3); degdesc does not); gcd TBD = t^a (t^2 + 1)^b (16 t^2 + 1)^c.

## 4. Lemma C and the proof of Theorem 2

**Lemma C.** A = D''_1 (degasc_rev), B = D''_2 (degasc_r1), C = D''_3 (degasc_r3) have no common zero (h, s) in C^2
with s != 0.

Tools (classical): (F1), (F2), (M), (N) as in M57 `theorem.md` 3.1 (refereed), and:
(M') i_P(F, G) = m_P(F) m_P(G) iff F and G have no common tangent line at P; so with a common tangent
i_P >= m_P(F) m_P(G) + 1 (Fulton, Algebraic Curves, Sec. 3.3, Theorem 3 (5)).
(L) If L is a curve smooth at P, then i_P(F, G) >= min(i_P(F, L), i_P(G, L)).  Proof: local coordinates with
L = {s = 0}, P = 0, F(x, 0) = x^k u, G(x, 0) = x^l v (u, v units, k <= l); G - x^(l-k) (v/u) F = s G1, so
i_P(F, G) = i_P(F, s G1) = i_P(F, s) + i_P(F, G1) >= k.  (In (N), applied at a common root tau of the face
polynomials with multiplicities e_F, e_G: i_(0,tau)(F~, G~) >= min(e_F, e_G).)
(B) If F is smooth at P = 0 with dF/ds (0) != 0, then F = (s - phi(x)) * unit and i_0(F, G) = ord_x G(x, phi(x)).
(N) is used for the edge directions of weight (1, k) (branches s ~ tau h^k) and, with the variables exchanged, for
(k, 1) (branches h ~ tau s^k).

TBD: exact data (`lemmac59.py`, second checker `lemmac59_check2.py`), modular data (`closure59.py`), proof.

## 5. Evidence, controls, reproduction

TBD.

## 6. Trust base and scope

TBD.
