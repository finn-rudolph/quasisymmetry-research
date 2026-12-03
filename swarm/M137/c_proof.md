# (C) X73's zeros of k, recomputed by faces

M137, 3 Dec 2026. Exact over Q, internally checked, own engine (no code of X73 or X75 used).
Program: [`c_fam.py`](c_fam.py) with [`slice2d.py`](slice2d.py) (`sign_a = −1`), [`engine.py`](engine.py),
[`cells.py`](cells.py), [`b_cert.py`](b_cert.py). Transcripts `c_<family>.txt`, and `c_<family>_g0.txt` for the
stage ω_G = 0. Reproduce with [`run_all.sh`](run_all.sh).

## Statement (X73, [`small_curvature.md`](../X73/small_curvature.md))

At every zero of k (nonconstant, algebraic orbit, levels through five, w_0 ≠ 0), with β = 1, ρ = 1/k:
A = lim x/ρ and B = lim ℓ/ρ are finite, (A² − 1)((B − A)² − 1) = 0, kiτ and the two ρ^{−1}-scaled Frenet
quadrupoles have finite limits (A + 1)(A + 1 − B)/4 and −(A − 1)(A − 1 − B)/4, and at least one of them is 0.

**Recomputed in full; no disagreement with X73.**

## Setting

Same frame, rows and face lemma as [`b_proof.md`](b_proof.md), at a place over k = 0: ρ = 1/k → ∞, orders in
ρ, and the face of a row is the sum of its groups of **largest** ρ-order at the limits (corrections 0). The slope
equation is Dx = h_F − x² + ρz, D = ℓE, E = k d/dk, Dρ = −ℓρ; h_F stays a free constant. Exponents are rational
(Puiseux series on the normalization), so a stratum is excluded once its faces have no solution with rational
exponents in it.

| family | data (exact orders in ρ unless said) | domain | slope constraint |
|---|---|---|---|
| CU | x ~ Xρ^m (corrections kept), ℓ ~ Lρ^d, z dependent | m > 1, d ∈ Q | – |
| CU1 (CU10) | d = m, L = X/m, z ~ Zρ^q independent (z ≡ 0) | m > 1, q < 2m − 1 | nominal z-coefficient X(X − mL) = 0 |
| CU2b/u (…0) | as CU1, barred / unbarred quadrupole ~ Vρ^t small, z through it (≡ 0) | m > 1, t < m | – |
| CB (CB0) | x = ρξ, ξ → A (upper order 1, no corrections), ℓ ~ Lρ^d, z ~ Zρ^q (≡ 0) | d > 1, q ≤ d | q = d ⇔ Z = −LA ≠ 0; q < d or z ≡ 0 ⇒ A = 0 |
| CB2b/u (…0) | CB on q = d with A = ±1 and the small quadrupole independent | d > 1, t < d | – |
| CB3b/u | x = ±ρ + ρ^nβ (β exact, corrections), small quadrupole dependent through the Riccati equation | d > 1, 0 < n < 1 | – |
| CB4b/u (…0) | x = ±ρ + β (β bounded, upper order 0, Dβ = h_F − β² ∓ 4ρQ_small), small quadrupole ~ Vρ^t (≡ 0) | d > 1, t < d | – |
| C1 | x = ρξ, ℓ = ρλ (upper order 1, corrections kept), z dependent | – | – |

Coverage: x has ρ-order m > 1 (CU) or x = O(ρ). In the latter, ℓ has order d > 1 (CB) or ℓ = O(ρ) (C1). In CU the
nominal coefficient of z/ρ^{2m−1} is X² (d < m), −mLX (d > m) or X(X − mL) (d = m), so z is of the order used
except on d = m, X = mL (CU1). In CB, ρz = x² − h_F − ℓEx gives the constraint shown. On CB's q = d, A = ±1 means
b = x − ρ = o(ρ) (A = 1) or a = x + ρ = o(ρ) (A = −1); b (resp. a) is of order 0 < n < 1 (CB3) or bounded (CB4).
CB2 (x = ρξ with ξ → ±1) is a valid but coarser parametrization: it excludes part of the domain and its faces
vanish identically on the rest, which CB3 and CB4 then cover entirely.

## Results

- **CU** (6 strata): all excluded except the edge d = m, where the Gröbner basis contains (2m − 1)(9m − 4)(Lm − X)²,
  so X = mL (CU1); the branch X ≠ mL is excluded (C3 + W11). Cells: C3 = −1 for d < m, C3 =
  −m²(d + m − 1)(3d + 2m − 1) for d > m. X73: "d = m, ℓ/x → 1/m".
- **CU1** (7 strata): all excluded except q = m: (2Xm − X − Zm)(2Xm − X + Zm) = 0, i.e. X73's
  (s + 2z_0 + 2)(−s + 2z_0 − 2) with s = −1/m, z_0 = −Z/(2X): a Frenet quadrupole cancels at order ρ^m (CU2).
  **CU10**: excluded.
- **CU2b, CU2u** (stage 1): −m < t < m: C3 = 2(2m − 1)(3m + 2t)(t − m + 1), root t = m − 1 (X73: t = s + 1),
  excluded with W11; t = −m: C3 = −2(2m − 1)(VX(2m − 1) + mω_G) (X73: βω_G = −V(s + 2)), excluded with W11;
  t < −m and the vanishing component (CU2b0, CU2u0): every face is a multiple of ω_G(2m − 1), so **ω_G = 0**.
- **CU2b, CU2u, CU2b0, CU2u0 with ω_G = 0** (stage 2, `--omG0`): ω_G is a constant fixed by a stage-1 face, so
  substituting it in the ring is exact. Dividing line t = −m − 1 (X73: t = s − 1). Above: C3 as before, excluded
  with W11. Below and for the vanishing component: C3 = −mω_F + 2m + 1 fixes ω_F, and W11 = (2m − 1)(5m² − 8m + 2)
  has no rational root. On the line: C3 + W11 + P inconsistent. Hence x = O(ρ).
- **CB** (16 strata): A = 0 (q < d) excluded everywhere (C3 + W11; X73: C3 coefficient L⁴d(3d + 1)).
  q = d: C3 = −d(3d + 1)(A² − 1) (X73: L²d(3d + 1)(L² − Z²) with Z = −LA), so A = ±1. **CB0**: excluded.
- **CB3b, CB3u**: C3 = −n(3d + n)(2d + n − 1) ≠ 0 on the domain (X73: −b_0L⁴n(3d + n)(2d + n − 1)).
- **CB4b, CB4u**: t > −1 − d: C3 = −4(d + t)(2d + t + 1) (X73 identical up to L³V), root t = −d excluded with W11;
  t < −1 − d: C3 = −d (X73: −L²d/2); t = −1 − d: C3 = d(8LV − 1) (X73: 8LV = 1), excluded with W11.
  **CB4b0, CB4u0**: C3 = −d. Hence d ≤ 1.
- **C1**: the top groups of C3, W11, P, N, H03, H04 have ρ-orders 3, 5, 15/2, 15/2, 13/2, 9 and contain
  corrections; each face (corrections 0) is divisible by H = (A² − 1)((B − A)² − 1). With H ≠ 0 (guard) the Gröbner
  basis of C3, W11, H03 is [1] (and of all six rows). After division by H, the lex basis of C3, W11, H03
  (variables B, A last) is **(8A⁵ − 25A³ + 17A + 108B)/108, (A − 1)³(A + 1)³** — X73's basis
  B + 2A⁵/27 − 25A³/108 + 17A/108, (A² − 1)³ exactly. The quadrupoles divided by ρ tend to (A + 1)(A − B + 1)/4
  and −(A − 1)(A − B − 1)/4, as X73 states; their product is −H/16.

## Comparison with X73

Every face X73 states was found, with the same factors: C3 at q = d, at q < d, the cancelling coefficient at
q = m, t = s ± 1 and t = −1 lines, ω_G = 0 below, the b-refinement −n(3d + n)(2d + n − 1), the bounded-b faces
(d + t)(2d + t + 1), d, 8LV − 1, the quadrupole limits and the final Gröbner basis. Routes differ in two places:
X73 excludes the dividing line t = s − 1 by positivity of a resultant quartic and the region below it by the mixed
cubic W21; here C3 + W11 + P (line) and C3 + W11 with rationality of exponents (below) do it. Disagreements: none.

## Scope and grade

Exact over Q, internally checked, not refereed. Rows C3, W11, W12 ± W21, H03, H04 only.
