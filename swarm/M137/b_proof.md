# (B) X75's h_F = 0 classification, recomputed parametrically in (r, q)

M137, 3 Dec 2026. Exact over Q, internally checked, own engine (no code of X73 or X75 used).
Certificates: [`b_cert.py`](b_cert.py) → [`b_cert.txt`](b_cert.txt) (z ≢ 0), [`b_zero.py`](b_zero.py) →
[`b_zero.txt`](b_zero.txt) (z ≡ 0). Engine: [`engine.py`](engine.py), [`bspec.py`](bspec.py), [`cells.py`](cells.py).

## Statement

Let a level-five solution with w_0 ≠ 0 and h_F = 0 have a place over k = ∞ of X73's alternative 1, so x, ℓ → 0.
Normalize β = 1. Let r > 0 be the decay order of (x, ℓ) in 1/k, X = lim k^r x, L = lim k^r ℓ, V = X(X − rL),
and let q be the order of z = k(Dx + x²) when z ≢ 0. Then:

1. h_FF = h_FFF = h_FFFF = 0 at every surviving place. At the corner too: there C3's face is −h_FF, H03's is
   (3L²X²h_FF − 24LX³h_FF + 48X⁴h_FF − 144h_FF − 32h_FFF)/192 and H04's is −(… h_FF terms + 9216h_FFF +
   1024h_FFFF)/24576, all with correction-free top groups (`b_cert.txt`, corner block).
2. The place is one of:
   - **the corner** r = 1/4, q = 1/2 (V = Z ≠ 0);
   - **r = 1/2**, with V = 0, X = L/2 ≠ 0 (so ℓ ~ 2x), ω_F = 4, and q < 0 or z ≡ 0 (so iτ → 0);
   - **r = 1, q = −1** with Z = V = X(X − L) ≠ 0.
3. At r = 1/2 and r = 1: ℓ_FF = −o² + 6o − 12, m_FFF = 2o³ − 18o² + 54o − 48,
   m_FFG = −(4o − 10)ℓ_FG − (2o² − 8o + 6)ω_G, with o = ω_F.

This is X75's theorem ([`alt1_zero.md`](../X75/alt1_zero.md)), slightly sharpened: at r = 1 the strata V = 0
(q < −1) and z ≡ 0 are excluded by faces, and at r = 1/2 the case V ≠ 0 (q = 0) is excluded. The corner, r = 1/2
and r = 1 are excluded elsewhere (ACCEPTED), so (B) leaves no alternative-1 pole with h_F = 0.

## Setting

**Frame and rows.** The X75 referee's symmetric Frenet section K = K̄ = k^{1/2}, a = x + 1/k, b = x − 1/k,
iτ = (1/k − z)/2, Q^F = (a − ℓ/2 − iτ)/2, Q̄^F = (b − ℓ/2 + iτ)/2, Q_{j+1} = (D + 2iτ)Q_j,
Q̄_{j+1} = (D − 2iτ)Q̄_j, with Dk = ℓk and the slope equation Dx = −x² + z/k (this defines z). Rows: X64's C3, the
level-4/5 rows of X73's `res_L45.json` (confirmed by two referees), P = W12 + W21, N = W12 − W21. They are gauge
homogeneous, so on this section they are units times their Bishop values; each vanishes on a solution.

**Variables.** π = k^{−r}, ρ = k^q, with r, q ring symbols; x = πξ, ℓ = πλ, z = ρζ (z ≢ 0). D = ℓE, E = k d/dk:
Dπ = −rℓπ, Dρ = qℓρ, Dλ_j = ℓλ_{j+1}, Dζ_j = ℓζ_{j+1} with λ_j = E^jλ, ζ_j = E^jζ (the *corrections*, kept as
symbols), and Dξ = −πξ² + π^{−1}ρk^{−1}ζ + rπλξ from the slope equation, so ξ never acquires a correction symbol.
At the place ξ → X, λ → L, ζ → Z ≠ 0, and every correction tends to 0 (E of a Puiseux series with finite limit
tends to 0). X = 0 or L = 0 is allowed (but not both), so x ≡ 0 is the branch X = 0.

**The slope constraint.** z/k^{1−2r} = ξ(ξ − rλ) + λEξ → V. Hence q ≤ 1 − 2r, and
- on the **line** q = 1 − 2r: Z = V ≠ 0 (guards X ≠ 0, X ≠ rL);
- in the **interior** q < 1 − 2r and for z ≡ 0: V = 0, so L ≠ 0 and X ∈ {0, rL} (two branches; guards L, Z).

**Faces.** Every row is a polynomial in k^{±1/2}, π^{±1}, ρ, ξ, λ, ζ, the corrections, r, q and the profile
constants. Group its monomials by the exponent (a, b, c) of (k^{1/2}, π, ρ); a group has k-order
a/2 − br + cq, affine in (r, q). At an exact place (r, q), let T be the set of groups of maximal order. All other
groups are of strictly smaller order, and each group's coefficient converges, so the row equals
k^{ord T}(Σ_{g∈T} c_g(X, L, Z, 0) + o(1)). Since the row vanishes, **the face Σ_{g∈T} c_g(X, L, Z, 0) is 0**.
This needs no assumption on the corrections: the face is read at corrections 0 whether or not a tied group
contains corrections. (A face that vanishes identically on a stratum simply gives no information there.)

**Strata.** The domain {r > 0, q ≤ 1 − 2r} is mapped to a triangle by homogeneous coordinates (r, s = 1 − 2r − q
scaled by w), so that every order comparison is a linear form; points with w = 0 are at infinity. `cells.py`
computes the exact common refinement of the top-group subdivisions of the six rows, and the strata are its open
cells, open edges and vertices with r > 0 and w > 0. On each, the top set T of each row is constant (checked at an
interior point; an affine order difference that is ≥ 0 on a closed convex cell is > 0 inside unless it is ≡ 0).
Unbounded cells are included through their points at infinity, so no recession direction is missed. Exponents are
rational, so on a stratum only rational (r, q) need be excluded.

**Decision.** For each stratum and branch the faces (with known nonzero factors removed) and the guard
inv·Π(guards) − 1 go into a lex Gröbner basis over Q with the free exponents last. [1] excludes the branch.
Otherwise the rational roots of the eliminant in the last exponent are tested for membership in the stratum
(including whether the slice at that root meets an open cell), and the procedure recurses. Small row subsets are
tried first; any subset of necessary conditions that is inconsistent suffices.

## Stage 1 (profile constants free), all r > 0

Every stratum with r ≤ 1/4 is excluded except the corner. The main cells (V = 0 interior; branch X = 0 | X = rL):

| stratum | deciding face(s) |
|---|---|
| 0 < r < 1/3, q < min(2r, 1−2r) (incl. r = 1/4, q < 1/2) | N: −(2r²−r−2)/2 \| −(r−2)(2r−1)²/2, no root in (0, 1/3) |
| r < 1/4, 2r < q < 1/2 | N as above |
| r < 1/4, q > 1/2, q < r + 1/2 (two cells) | W11: 2q(2q−r−1) \| (8q²−7qr−4q+3r²+r)/2 with P: −(29q²−13qr−19q+r+2)/2 \| −(29q²−17qr−19q+8r²+2r+2)/2 |
| q > r + 1/2 | C3: −q(2q−r−1) \| −(4q−r)(2q+2r−1)/4 with H03 |
| line q = 1−2r, 0 < r < 1/6 | C3 and H03 (quadratics in X, L) |
| line, 1/6 < r < 1/4 | W11: X² + (8r−2)LX + 4(1−2r)(1−5r)L², P: X² + (15r−3)LX + (142r²−90r+12)L² |

Edges and vertices (q = 2r; q = 1/2; q = r + 1/2; q = 2/3 − 2r/3; the vertices (1/10, 3/5), (1/6, 2/3)) are
listed with their faces in `b_cert.txt`; all are excluded, by N, W11+P or C3+H03(+H04). The strata with r > 1/4
(cell r > 1/3; interior edge r = 1/3; line for r > 1/4; vertex (1/3, 1/3)) are passed to stage 2. On each of them
the script checks that the tops of C3, W11, P, H03, H04 are single groups equal, **corrections included**, to
−h_FF, 4(ℓ_FF + o² − 6o + 12), 12ℓ_FF o + 3ℓ_FF + 4m_FFF + 4o³ + 3o² − 90o + 228, −(9h_FF + 2h_FFF)/12 and
−(75h_FF + 36h_FFF + 4h_FFFF)/96, and for r > 1/3 that N's top is the single group
4(ℓ_FF ω_G + 4ℓ_FG o − 10ℓ_FG + m_FFG + 3o²ω_G − 14oω_G + 18ω_G). These fix h_FF = h_FFF = h_FFFF = 0, ℓ_FF and
m_FFF (and m_FFG for r > 1/3) as in the statement. Being constants, after the substitution these groups vanish
identically, so the next groups are genuinely on top: this is what makes "specialize, then read the next face"
legitimate.

## Stage 2 (r > 1/4; h's, ℓ_FF, m_FFF substituted in the ring; m_FFG free)

| stratum | result |
|---|---|
| r > 1 (all cells, edges, vertices) | C3: 5 − o, H03: −(6o² − 41o + 51)/12 = 1/3 at o = 5 |
| interior 1/3 < r < 1 | X = 0: C3 = −r/2. X = rL: C3 gives o = (2r+1)/r, H03 then (2r−1)(4r−3), H04 = −1/48 at r = 3/4: **survivor r = 1/2, o = 4** |
| interior r = 1 (q < −1) | C3 + H03 + H04 inconsistent (both branches) |
| line 1/4 < r < 1 (and the vertex 1/3) | C3, H03, H04 = X75's three quadratics; eliminant (2r−1)(10368r⁵ − …), only rational root 1/2, where R = L/X = 2 gives V = 0: excluded |
| line vertex r = 1, q = −1 | **survivor** |
| interior 1/4 < r ≤ 1/3 | N (as in stage 1), or C3 = −1/6, −(o−5)/9 with H03 |

z ≡ 0 (`b_zero.txt`): one exponent r; stage 1 leaves only r ≥ 1/3 (checked as above), stage 2 only r = 1/2,
X = rL (with o = 4 from C3+H03+H04; the trace rows add ω_G-relations).

## Comparison with X73's and X75's faces

All faces derived here agree with X75's stated ones where X75 states them: the top-edge quadratics of W and P,
N at ratio 0 and r ((2r² − r − 2)/2 and (r − 2)(2r − 1)²/2), the constant faces −h_FF, −h_FFF/6, ℓ_FF, m_FFF,
m_FFG, the three quadratics of C3, H03, H04 at k^{−2r} and their eliminant, and the r > 1 test (o = 5, 1/3).
No disagreement was found. Routes differ: X75's fast-spin and r < 1/4 arguments use resultants of W, P, N; here the
interior cell 0 < r < 1/3 below q = 2r dies on N alone and the cells above q = 1/2 on W11 + P or C3 + H03.

## Scope and grade

Exact over Q (sympy Gröbner bases and rational-root tests; flint polynomial arithmetic), internally checked;
independent of X73's and X75's code, sharing only the rows and the frame of the X75 referee. Not yet refereed.
The rows used are C3, W11, W12 ± W21, H03, H04; using more rows could only add conditions.
