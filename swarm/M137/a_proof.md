# (A) The pole part of X73's table [58f63063], recomputed by faces

M137, 3 Dec 2026. Exact over Q, internally checked, own engine (no code of X73 or X75 used).
Program: [`a_fam.py`](a_fam.py) (families), [`slice2d.py`](slice2d.py) (strata and decisions),
[`engine.py`](engine.py), [`cells.py`](cells.py), [`b_cert.py`](b_cert.py) (`decide`, `presolve`).
Transcripts: `a_<family>.txt` for the families U, U1, U10, U2b, U2u, U2b0, U2u0, B, B0, B2b, B2u, B2b0, B2u0.
Reproduce: `swarm/M137/run_all.sh` from the repository root (a few minutes on four cores).

## Statement (what X75 uses)

At every place over k = ∞ of a level-five solution with w_0 ≠ 0 whose orbit closure is an algebraic curve
(normalize β = k(a − b)/2 = 1; x = (a + b)/2, ℓ = Dk/k, z = k(x² + Dx − h_F), iτ = (1/k − z)/2):

1. **x, ℓ bounded, x² → h_F.** ℓ has order d ≤ 0, z order q < 1, and
   - if h_F ≠ 0: d = 0 and R = L/X = lim ℓ/x satisfies: q ≤ 0 (bounded torsion) and R ∈ {1, 2}; or q = 1/2
     (torsion of exact order √k, Y = lim z²/k = Z²) and R = 2, or R = 4/3 with Y = 4; or z ≡ 0 and R ∈ {1, 2};
   - if h_F = 0: x → 0 and d < 0, i.e. x, ℓ → 0.
2. **x, τ bounded, ℓ²/k → −1**: d = 1/2, L² = −1, and q = 0 or q < −1/2 or z ≡ 0 (so τ → 0 implies √k τ → 0).
3. **x unbounded**: x ~ X k^{1/2}, ℓ ~ −2X k^{1/2} (so Dx/x² → −1, ℓ/x → −2), T = k/x² → 1/X²,
   S = (iτ/x)² → Z²/(4X²) (= 0 unless q = 1/2), and
   - q < 0, q = 0 or z ≡ 0: S = 0, (T, ω_F) = (−9, 40/9) or (583/5, −200/583);
   - q = 1/2: T = −57904/3711, S = (64 − 29T)/16, ω_F = −145/8;
   - in all three: 2ℓ_FG + ω_Fω_G = 0 and m_FGG = −ℓ_GG ω_F.

This is X73's theorem ([`curvature_ends.md`](../X73/curvature_ends.md)) restricted to what X75 uses, sharpened in
two places: in alternative 3 the range 0 < q < 1/2 (and q > 1/2) is excluded, so S = 0 occurs only with q ≤ 0
or z ≡ 0; and every statement is attached to an explicit exponent stratum. The optional parts (X73's h_FF
formula, the h_FFF count and the real elliptic corollary) are checked at the end.

## Method

The face lemma, the strata and the decision procedure are those of [`b_proof.md`](b_proof.md) (Setting): rows
C3, W11, P = W12 + W21, N = W12 − W21, H03, H04 on the X75 referee's symmetric Frenet section; exponents as ring
symbols; corrections (Euler derivatives of the normalized leading functions) as symbols that tend to 0; the face of
a row on a stratum is the sum of its top groups at the limits and must vanish; every open cell, open edge and
vertex of the exact common refinement is decided by exact Gröbner bases with guards and rational-root tests.
New here: profile constants that occur linearly with a constant (or guarded-monomial) coefficient are first solved
exactly (`presolve`); this only removes equations that fix such a constant.

On the normalization every function is a Puiseux series in k at the place, and D = ℓE with E = k d/dk. ℓ ≢ 0
because k is nonconstant. The families cover every place:

| family | data (exact orders unless said) | domain | constraint from the slope equation |
|---|---|---|---|
| U | x ~ Xk^m, m > 0 (corrections of ξ kept); ℓ ~ Lk^d; z := k(x² + ℓEx − h_F) | m > 0, d ∈ Q | none needed (z dependent) |
| U1 | x ~ Xk^m, ℓ ~ Lk^m; z ~ Zk^q independent (U10: z ≡ 0) | m > 0, q < 1 + 2m | L = −X/m |
| U2b, U2u | as U1, with the barred / unbarred Frenet quadrupole ~ Vk^t small, z expressed through it (…0: ≡ 0) | m > 1/2, t < m | L = −X/m |
| B | x = ξ → a_0 (upper order 0, a_0 = 0 allowed, no corrections); ℓ ~ Lk^d; z ~ Zk^q (B0: z ≡ 0) | d ≤ 0: q ≤ 1; d > 0: q < 1 + d | d ≤ 0, q < 1: h_F = a_0²; d ≤ 0, q = 1: Z = a_0² − h_F |
| B2b, B2u | as B, q = d, with a small quadrupole ~ Vk^t (…0: ≡ 0) | d > 1/2, t < d | – |

Why this is complete: either x is unbounded (U), or bounded (B). In U the nominal coefficient of z is X² (d < m),
mLX (d > m) or X(X + mL) (d = m), so U's upper-order faces are exact except on d = m, X + mL = 0, which is U1.
In B, z/k = ξ² − h_F + ℓEξ with Eξ → 0 gives the constraints listed. The families U2 and B2 are entered only from
the strata where U1 and B leave a cancelling Frenet quadrupole (see below); both signs are run, so no exchange
symmetry is used. Upper-order normalizations (B's ξ) are legitimate because ξ never acquires a correction symbol:
its derivative is given by the slope equation.

## Results by family

- **U** (6 strata): all excluded except the stratum d = m, where the faces contain (2m+1)(9m+4)(X + mL)²; the
  branch X + mL ≠ 0 is excluded (C3 + W11 + P). So d = m, ℓ/x → −1/m, Dx/x² → −1, z = o(k^{1+2m}): family U1.
  (X73: "d = m, ℓ/x → −1/m, Dx/x² → −1".)
- **U1** (71 strata): survivors only
  - m = 1/2, q < 0 (edge), q = 0 (vertex): (9X² + 1)(583X² − 5) = 0 from N, ω_F = −40X² from C3, so
    (T, ω_F) ∈ {(−9, 40/9), (583/5, −200/583)}; H03: 2ℓ_FG + ω_Fω_G = 0; H04: 2ℓ_FGω_G + 3ℓ_GGω_F + 3m_FGG +
    ω_Fω_G² = 0, i.e. m_FGG = −ℓ_GG ω_F;
  - m = 1/2, q = 1/2 (vertex): C3: −80X² + 5Z² − 2ω_F = −2X²(Tω_F − 10S + 40), W11: −64X² + 4Z² + 29 =
    X²(29T + 16S − 64), N: 335808X⁴ − 12716X²Z² + 34432X² − 517Z⁴ − 5232Z² − 320, which is −4X⁴ times X73's
    80T² + 5232TS − 8608T + 2068S² + 12716S − 83952 exactly; basis 57904X² + 3711, 14476Z² + 119795, so
    T = −57904/3711, ω_F = −145/8; H03, H04 as above;
  - q = m > 1/2 (edges and the vertices (2/3, 2/3), (3/4, 3/4)): Z = ±(2m+1)X/m, i.e. X73's
    (s + 2z_0 + 2)(−s + 2z_0 − 2) = 0 with s = 1/m, z_0 = lim iτ/x = −Z/(2X): one Frenet quadrupole cancels
    at order k^m. These go to U2.
  - all of 0 < m < 1/2, m = 1/2 with 0 < q < 1/2 or q > 1/2, m > 1/2 with q ≠ m, are excluded.
- **U10** (z ≡ 0): only m = 1/2, T ∈ {−9, 583/5}.
- **U2b, U2u, U2b0, U2u0**: every stratum excluded (C3 + W11, or C3 + W11 + P). This is X73's small-component
  analysis (t against s − 1, here t against 1 − m in k-orders), including the identically vanishing component.
- **B** (75 strata):
  - d < 0 (every cell, edge and vertex): the Gröbner basis of the faces contains a_0² or a_0³ (e.g. W11 = 4a_0²,
    P = 27a_0², N = −4a_0³, or C3 = 3a_0²), so a_0 = 0, h_F = a_0² = 0 and x, ℓ → 0; with h_F ≠ 0, ℓ = o(1) is
    impossible. At d = 0 the relation (L − 2a_0)²(L − a_0) with L ≠ 0 forces a_0 ≠ 0, so h_F = 0 implies d < 0.
  - d = 0: q < 0 and q = 0: (L − 2a_0)²(L − a_0) = 0 with L ≠ 0, so a_0 ≠ 0 (h_F ≠ 0) and R ∈ {1, 2};
    0 < q < 1/2: excluded; q = 1/2: (L − 2a_0)(3L − 4a_0) = 0 and (L − 2a_0)(Z² − 4) = 0, a_0 ≠ 0;
    1/2 < q < 1: excluded; q = 1 (Z = a_0² − h_F ≠ 0): excluded.
  - d ≤ 0, q = 1: excluded. d > 0: excluded except d = 1/2 and q = d > 1/2.
  - d = 1/2: L² = −1, and q ∈ {0} ∪ (−∞, −1/2); q = −1/2, −1/2 < q < 0, 0 < q ≤ 1/2 excluded.
  - q = d > 1/2: L² = Z², i.e. Z = ±L: the Frenet quadrupole (a − ℓ/2 ∓ iτ)/2 cancels at order k^d. These go to B2.
- **B0** (z ≡ 0): d < 0 needs a_0 = 0; d = 0 needs R ∈ {1, 2}; d = 1/2 needs L² = −1; all else excluded.
- **B2b, B2u, B2b0, B2u0**: every stratum excluded (C3 + W11), X73's table row d = q > 1/2.

Together: alternative 1 (B with d ≤ 0, q < 1, plus B0), alternative 2 (B and B0 with d = 1/2) and alternative 3
(U1 and U10 at m = 1/2) with exactly the refinements of the statement.

## Comparison with X73's faces

Agreements (exact): the fast-spin exclusion (U); d = m, ℓ/x → −1/m; the residue m = 1/2 with Tω_F = 10S − 40,
29T + 16S − 64 = 0 (at q = 1/2) and the mixed-cubic relation, coefficient by coefficient; the three (T, S, ω_F)
rows; 2ℓ_FG + ω_Fω_G = 0 and m_FGG = −ℓ_GGω_F; the cancelling component C3 factor at m > 1/2; the bounded-x
equations (L − 2a_0)²(L − a_0), (R − 2)(3R − 4) = (R − 2)(Y − 4) = 0, the exclusion of 0 < q < 1/2 and
1/2 < q < 1 and of Z ≠ 0 at q = 1; h_F = 0 ⇒ ℓ → 0; L² = −1 at d = 1/2 with z → finite limit and
z = o(k^{−1/2}) if the limit is 0; L² = Z² at d = q > 1/2 and its small-component exclusion.

Disagreements: none. Differences of statement: X73 allows S = 0 in alternative 3 for every q < 1/2; the faces
exclude 0 < q < 1/2 there (edge m = 1/2, 0 < q < 1/2: W11 + P + N inconsistent). This only sharpens the table.

## Optional parts: h_FF formula, h_FFF count, real elliptic corollary

[`a_coroll.py`](a_coroll.py) → [`a_coroll.txt`](a_coroll.txt) reads the faces of family B at the vertices
(d, q) = (0, 0) and (0, 1/2) from `a_B.txt` (branch h_F = a_0², R = L/a_0, Y = Z²) and checks exactly:
- the bounded-torsion C3 and H03 faces are the q = 1/2 faces at Y = 0 (times 1/2 and 1/4);
- C3 = 4(a_0²(6 + 3R/2 − ω_F − 2a_0ω_G − (6R − 3)Y/4) − h_FF), X73's h_FF formula;
- H03 is linear in h_FFF with constant coefficient −16 and even in Z, so it fixes h_FFF = f_R(a_0): with two
  choices of a_0 and R ∈ {1, 4/3, 2} (Y fixed by the C3 formula, 6R − 3 ≠ 0) at most six values;
- for real profiles with h_F < 0 (a_0 imaginary): R = 1 (Y = 0) and R = 4/3 (Y = 4) force ω_G = 0 by the h_FF
  formula, and the a_0-linear coefficient of f_R (mod a_0² = h_F) is −8h_Fℓ_FG; for R = 2, with Y from C3, it is
  −8[81h_Fℓ_FG + 23(h_Fω_F + h_FF)ω_G]/81. These are X73's coefficients exactly.

## Scope and grade

Exact over Q, internally checked, not refereed. The pole part of [58f63063] is recomputed in full, including the
optional h_FFF count and real elliptic corollary. Zeros of k: [`c_proof.md`](c_proof.md).
