module

public import Mathlib.RingTheory.Derivation.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

/-! # Terminal projection, free coefficient and increments of the disk rows

Pilot G of `rounds/R24/formalization/implementation.md` for companion 19 (`PressureRows`, graph
[b29712d1]). Source: `swarm/X162/disk.md` §3 equation (4) and the table of increments, checked there by
`swarm/X162/terminal.py`; the same increments in `swarm/X152/REVIEW.md`, "Equations and pilot".

The setting is algebraic and general. `A` is a commutative ring with three derivations: `D` (arclength,
`d/dl`) and `dx`, `dy` (the disk coordinates `u_d, v_d`, here `x, y`), with `dx x = 1`, `dy y = 1`,
`dx y = dy x = 0` and `D x = D y = 0`. The profile and frame quantities (`k`, `σ`, `τ`, `n`, the free binormal
coefficient `f`, ...) are elements killed by `dx` and `dy`. Any model works: polynomials in `x, y` over a
differential ring of smooth functions of arclength, Taylor coefficients, formal series. Nothing assumes
that the elements are algebraically independent; a coefficient extraction is replaced by an explicit
expansion `curl = Σ eᵢ xᵐ⁻¹⁻ⁱ yⁱ` which identifies the coefficients in any model where monomials are
independent (for instance polynomials over the coefficient ring).

The displacement is in the Frenet frame `(N, L, T)` along the axis: a displacement with components `(a, b, c)`
has velocity `(D + n R)(a, b, c) + (k c - τ b, τ a, -k a)` on a constant-transform plateau `ω = n`, where
`R = x ∂_y - y ∂_x` (`swarm/X162/terminal.py`, `velocity`).

Main results.
* `euler_projection`: for a covector homogeneous of degree `m`,
  `(m+1) E_θ - R E = q (∂_x P_y - ∂_y P_x)`, `q = x² + y²` (left side of disk.md (4)).
* `riccati_curl`: the disk curl of the covariant pairing of the linear displacement
  `X₁ = (x/k, k(σx + y), 0)` at zero is `2τ + k² Dσ + n(k⁻² + k²(1 + σ²))`.
* `variation_curl`: for every shape degree `m = j + 2 ≥ 2`, the curl of the variation of the covariant
  pairing by the free binormal term `f xᵐ L` and a new radial difference `h` is
  `m k ((Df + (2nσ - D log k) f) xᵐ⁻¹ - (m-1) n f xᵐ⁻² y) + R h` (disk.md §3, display after (4)).
* `terminal_projection`: for `h` homogeneous of degree `m - 1` the actual variation covector is homogeneous of
  degree `m`, so the terminal projection `(m+1) E_θ - R E` of disk.md (4) is `q` times that curl.
* `riccati_forced`: Riccati in the forced variables, disk.md (3).
* `solve_increment`: after solving the `xᵐ⁻² y` coefficient for `f`, the row `Q_m = (m-1) n c₀` changes by
  `(m-1) n δ₀ + D δ₁ - 2 p δ₁`, `p = D log k - n σ`, with `δᵢ` the coefficients of `R h / (m+1)`.
* `increments_two`, ..., `increments_five`: the four lines of the table of disk.md §3, with all phases.

The definitions are exposed, so that a consumer can unfold `IsAxial`, `rot` and `varCurl`. -/

@[expose] public section

namespace QS.DiskTerminal

/-- Disk coordinates in a differential ring: the arclength derivation `D`, the coordinate derivations
`dx`, `dy` and the coordinates `x`, `y`. -/
structure DiskRing (A : Type*) [CommRing A] where
  /-- The arclength derivative `d/dl`. -/
  D : Derivation ℤ A A
  /-- The derivative in the first disk coordinate. -/
  dx : Derivation ℤ A A
  /-- The derivative in the second disk coordinate. -/
  dy : Derivation ℤ A A
  /-- The first disk coordinate `u_d`. -/
  x : A
  /-- The second disk coordinate `v_d`. -/
  y : A
  dx_x : dx x = 1
  dx_y : dx y = 0
  dy_x : dy x = 0
  dy_y : dy y = 1
  D_x : D x = 0
  D_y : D y = 0

variable {A : Type*} [CommRing A]

namespace DiskRing

variable (S : DiskRing A)

/-- An element independent of the disk coordinates (a function of arclength only). -/
def IsAxial (c : A) : Prop := S.dx c = 0 ∧ S.dy c = 0

/-- The rotation `R = x ∂_y - y ∂_x`. -/
def rot (f : A) : A := S.x * S.dy f - S.y * S.dx f

/-- Normal component of the velocity `(D + n R) X + (k X_T - τ X_L, τ X_N, -k X_N)`. -/
def velN (n k τ a b c : A) : A := S.D a + n * S.rot a + (k * c - τ * b)

/-- Binormal component of the velocity. -/
def velL (n τ a b : A) : A := S.D b + n * S.rot b + τ * a

/-- Tangential component of the velocity. -/
def velT (n k a c : A) : A := S.D c + n * S.rot c - k * a

/-- The dot product of two triples. -/
def dot3 (a b c a' b' c' : A) : A := a * a' + b * b' + c * c'

end DiskRing

open DiskRing

section Ring

variable (S : DiskRing A)

/-- `D (k⁻¹) = -k⁻¹ D log k` for an explicit inverse `ki` of `k`. -/
theorem D_inv {k ki L : A} (hk : k * ki = 1) (hDk : S.D k = k * L) : S.D ki = -(ki * L) := by
  have h := congrArg S.D hk
  rw [Derivation.leibniz, Derivation.map_one_eq_zero, hDk, smul_eq_mul, smul_eq_mul] at h
  linear_combination ki * h - (S.D ki + ki * L) * hk

/-- Euler projection: for a covector `(P_x, P_y)` homogeneous of degree `m`,
`(m+1)(x P_y - y P_x) - R(x P_x + y P_y) = (x² + y²)(∂_x P_y - ∂_y P_x)`. -/
theorem euler_projection (m : A) {Px Py : A}
    (hx : S.x * S.dx Px + S.y * S.dy Px = m * Px) (hy : S.x * S.dx Py + S.y * S.dy Py = m * Py) :
    (m + 1) * (S.x * Py - S.y * Px) - S.rot (S.x * Px + S.y * Py) =
      (S.x ^ 2 + S.y ^ 2) * (S.dx Py - S.dy Px) := by
  simp only [rot, map_add, Derivation.leibniz, smul_eq_mul, S.dx_x, S.dx_y, S.dy_x, S.dy_y]
  linear_combination S.y * hx - S.x * hy

/-- The disk curl of the covariant pairing of the linear displacement `X₁ = (x/k, k(σx + y), 0)` with its
velocity `W = (D + n R) X₁ + frame`: `∂_x (W · ∂_y X₁) - ∂_y (W · ∂_x X₁)`. -/
theorem riccati_curl {n k ki τ σ L s1 : A} (hk : k * ki = 1)
    (hn : S.IsAxial n) (hkc : S.IsAxial k) (hkic : S.IsAxial ki) (hτ : S.IsAxial τ)
    (hσ : S.IsAxial σ) (hL : S.IsAxial L) (hs1 : S.IsAxial s1)
    (hDk : S.D k = k * L) (hDσ : S.D σ = s1) :
    let bN := S.x * ki
    let bL := k * (σ * S.x + S.y)
    let WN := S.velN n k τ bN bL 0
    let WL := S.velL n τ bN bL
    let WT := S.velT n k bN 0
    S.dx (dot3 WN WL WT (S.dy bN) (S.dy bL) 0) - S.dy (dot3 WN WL WT (S.dx bN) (S.dx bL) 0) =
      2 * τ + k ^ 2 * s1 + n * (ki ^ 2 + k ^ 2 * (1 + σ ^ 2)) := by
  intro bN bL WN WL WT
  have hDki := D_inv S hk hDk
  obtain ⟨hnx, hny⟩ := hn; obtain ⟨hkx, hky⟩ := hkc; obtain ⟨hkix, hkiy⟩ := hkic
  obtain ⟨hτx, hτy⟩ := hτ; obtain ⟨hσx, hσy⟩ := hσ; obtain ⟨hLx, hLy⟩ := hL
  obtain ⟨hs1x, hs1y⟩ := hs1
  simp only [bN, bL, WN, WL, WT, dot3, velN, velL, velT, rot, map_add, map_sub, map_neg, map_zero,
    Derivation.leibniz, Derivation.map_one_eq_zero, smul_eq_mul, S.dx_x, S.dx_y, S.dy_x, S.dy_y,
    S.D_x, S.D_y, hDk, hDki, hDσ,
    hnx, hny, hkx, hky, hkix, hkiy, hτx, hτy, hσx, hσy, hLx, hLy, hs1x, hs1y]
  linear_combination 2 * τ * hk

/-- The disk curl `∂_x P_y - ∂_y P_x` of the variation `P` of the covariant pairing at shape degree `m`, caused
by the free binormal term `f xᵐ L` and a new radial difference `h` (`swarm/X162/terminal.py`,
`covariant_variation`): `P_z = V · ∂_z X₁ + W · ∂_z (f xᵐ L) - z h`, with `W` the velocity of
`X₁ = (x/k, k(σx + y), 0)` and `V` that of `f xᵐ L`. -/
def varCurl (n k ki τ σ f h : A) (m : ℕ) : A :=
  let bN := S.x * ki
  let bL := k * (σ * S.x + S.y)
  let WN := S.velN n k τ bN bL 0
  let WL := S.velL n τ bN bL
  let WT := S.velT n k bN 0
  let vL := f * S.x ^ m
  let VN := S.velN n k τ 0 vL 0
  let VL := S.velL n τ 0 vL
  let VT := S.velT n k 0 0
  let Px := dot3 VN VL VT (S.dx bN) (S.dx bL) 0 + dot3 WN WL WT 0 (S.dx vL) 0 - S.x * h
  let Py := dot3 VN VL VT (S.dy bN) (S.dy bL) 0 + dot3 WN WL WT 0 (S.dy vL) 0 - S.y * h
  S.dx Py - S.dy Px

/-- **Free coefficient and terminal projection** (disk.md §3, display after (4)): at every shape degree
`m = j + 2 ≥ 2`, `varCurl = m k ((Df + (2nσ - D log k) f) xᵐ⁻¹ - (m-1) n f xᵐ⁻² y) + R h`. -/
theorem variation_curl (j : ℕ) {n k ki τ σ L s1 f f1 h : A} (hk : k * ki = 1)
    (hn : S.IsAxial n) (hkc : S.IsAxial k) (hkic : S.IsAxial ki) (hτ : S.IsAxial τ)
    (hσ : S.IsAxial σ) (hL : S.IsAxial L) (hs1 : S.IsAxial s1) (hf : S.IsAxial f)
    (hf1 : S.IsAxial f1) (hDk : S.D k = k * L) (hDσ : S.D σ = s1) (hDf : S.D f = f1) :
    varCurl S n k ki τ σ f h (j + 2) =
      ((j : A) + 2) * k * ((f1 + (2 * n * σ - L) * f) * S.x ^ (j + 1)
        - ((j : A) + 1) * n * f * S.x ^ j * S.y) + S.rot h := by
  have hDki := D_inv S hk hDk
  obtain ⟨hnx, hny⟩ := hn; obtain ⟨hkx, hky⟩ := hkc; obtain ⟨hkix, hkiy⟩ := hkic
  obtain ⟨hτx, hτy⟩ := hτ; obtain ⟨hσx, hσy⟩ := hσ; obtain ⟨hLx, hLy⟩ := hL
  obtain ⟨hs1x, hs1y⟩ := hs1; obtain ⟨hfx, hfy⟩ := hf; obtain ⟨hf1x, hf1y⟩ := hf1
  have e1 : j + 2 - 1 = j + 1 := by omega
  have e2 : j + 1 - 1 = j := by omega
  have h2 : ∀ d : Derivation ℤ A A, d 2 = 0 := fun d => by
    simpa using d.map_natCast 2
  simp only [varCurl, dot3, velN, velL, velT, rot, map_add, map_sub, map_neg, map_zero, h2,
    Derivation.map_natCast,
    Derivation.leibniz, Derivation.leibniz_pow, Derivation.map_one_eq_zero, smul_eq_mul, nsmul_eq_mul,
    smul_zero, mul_zero, zero_mul, e1, e2, S.dx_x, S.dx_y, S.dy_x, S.dy_y, S.D_x, S.D_y, hDk, hDki, hDσ,
    hDf, hnx, hny, hkx, hky, hkix, hkiy, hτx, hτy, hσx, hσy, hLx, hLy, hs1x, hs1y, hfx, hfy, hf1x, hf1y,
    Nat.cast_add, Nat.cast_ofNat, Nat.cast_one]
  ring

/-- The first component `P_x` of the variation covector of `varCurl`. -/
def varPx (n k ki τ σ f h : A) (m : ℕ) : A :=
  let bN := S.x * ki
  let bL := k * (σ * S.x + S.y)
  let vL := f * S.x ^ m
  dot3 (S.velN n k τ 0 vL 0) (S.velL n τ 0 vL) (S.velT n k 0 0) (S.dx bN) (S.dx bL) 0
    + dot3 (S.velN n k τ bN bL 0) (S.velL n τ bN bL) (S.velT n k bN 0) 0 (S.dx vL) 0 - S.x * h

/-- The second component `P_y` of the variation covector of `varCurl`. -/
def varPy (n k ki τ σ f h : A) (m : ℕ) : A :=
  let bN := S.x * ki
  let bL := k * (σ * S.x + S.y)
  let vL := f * S.x ^ m
  dot3 (S.velN n k τ 0 vL 0) (S.velL n τ 0 vL) (S.velT n k 0 0) (S.dy bN) (S.dy bL) 0
    + dot3 (S.velN n k τ bN bL 0) (S.velL n τ bN bL) (S.velT n k bN 0) 0 (S.dy vL) 0 - S.y * h

theorem varCurl_eq (n k ki τ σ f h : A) (m : ℕ) :
    varCurl S n k ki τ σ f h m = S.dx (varPy S n k ki τ σ f h m) - S.dy (varPx S n k ki τ σ f h m) := rfl

/-- **Terminal projection of the actual covector** (disk.md (4)): if the new radial difference `h` is
homogeneous of degree `m - 1`, the variation covector `P` is homogeneous of degree `m`, hence with
`E = x P_x + y P_y`, `E_θ = x P_y - y P_x`: `(m+1) E_θ - R E = (x² + y²) varCurl`. -/
theorem terminal_projection (j : ℕ) {n k ki τ σ L s1 f f1 h : A} (hk : k * ki = 1)
    (hn : S.IsAxial n) (hkc : S.IsAxial k) (hkic : S.IsAxial ki) (hτ : S.IsAxial τ)
    (hσ : S.IsAxial σ) (hL : S.IsAxial L) (hs1 : S.IsAxial s1) (hf : S.IsAxial f)
    (hf1 : S.IsAxial f1) (hDk : S.D k = k * L) (hDσ : S.D σ = s1) (hDf : S.D f = f1)
    (hh : S.x * S.dx h + S.y * S.dy h = ((j : A) + 1) * h) :
    ((j : A) + 3) * (S.x * varPy S n k ki τ σ f h (j + 2) - S.y * varPx S n k ki τ σ f h (j + 2))
      - S.rot (S.x * varPx S n k ki τ σ f h (j + 2) + S.y * varPy S n k ki τ σ f h (j + 2)) =
      (S.x ^ 2 + S.y ^ 2) * varCurl S n k ki τ σ f h (j + 2) := by
  have hDki := D_inv S hk hDk
  obtain ⟨hnx, hny⟩ := hn; obtain ⟨hkx, hky⟩ := hkc; obtain ⟨hkix, hkiy⟩ := hkic
  obtain ⟨hτx, hτy⟩ := hτ; obtain ⟨hσx, hσy⟩ := hσ; obtain ⟨hLx, hLy⟩ := hL
  obtain ⟨hs1x, hs1y⟩ := hs1; obtain ⟨hfx, hfy⟩ := hf; obtain ⟨hf1x, hf1y⟩ := hf1
  have e1 : j + 2 - 1 = j + 1 := by omega
  have e2 : j + 1 - 1 = j := by omega
  have h2 : ∀ d : Derivation ℤ A A, d 2 = 0 := fun d => by
    simpa using d.map_natCast 2
  have homog : ∀ (P : A), (P = varPx S n k ki τ σ f h (j + 2) ∨ P = varPy S n k ki τ σ f h (j + 2)) →
      S.x * S.dx P + S.y * S.dy P = ((j : A) + 2) * P := by
    rintro P (rfl | rfl)
    · simp only [varPx, dot3, velN, velL, velT, rot, map_add, map_sub, map_neg, map_zero,
        Derivation.map_natCast, h2, Derivation.leibniz, Derivation.leibniz_pow,
        Derivation.map_one_eq_zero, smul_eq_mul, nsmul_eq_mul, smul_zero, mul_zero, e1, e2, S.dx_x,
        S.dx_y, S.dy_x, S.dy_y, S.D_x, S.D_y, hDk, hDki, hDσ, hDf, hnx, hny, hkx, hky, hkix, hkiy, hτx,
        hτy, hσx, hσy, hLx, hLy, hs1x, hs1y, hfx, hfy, hf1x, hf1y, Nat.cast_add, Nat.cast_ofNat,
        Nat.cast_one]
      linear_combination (-S.x) * hh
    · simp only [varPy, dot3, velN, velL, velT, rot, map_add, map_sub, map_neg, map_zero,
        Derivation.map_natCast, h2, Derivation.leibniz, Derivation.leibniz_pow,
        Derivation.map_one_eq_zero, smul_eq_mul, nsmul_eq_mul, smul_zero, mul_zero, e1, e2, S.dx_x,
        S.dx_y, S.dy_x, S.dy_y, S.D_x, S.D_y, hDk, hDki, hDσ, hDf, hnx, hny, hkx, hky, hkix, hkiy, hτx,
        hτy, hσx, hσy, hLx, hLy, hs1x, hs1y, hfx, hfy, hf1x, hf1y, Nat.cast_add, Nat.cast_ofNat,
        Nat.cast_one]
      linear_combination (-S.y) * hh
  have := euler_projection S ((j : A) + 2) (homog _ (Or.inl rfl)) (homog _ (Or.inr rfl))
  rw [varCurl_eq]
  linear_combination this

/-- **Solve and increment.** Write the curl as `e₀ xᵐ⁻¹ + e₁ xᵐ⁻² y + …` with `e₀ = m k (Df + (2nσ - L) f) + ρ₀`
and `e₁ = -m(m-1) n k f + ρ₁`, where `ρᵢ` are the coefficients of `R h`. If `f` solves `e₁ = 0`, then
`(m-1) n e₀ = (m-1) n ρ₀ + D ρ₁ - 2 p ρ₁` with `p = D log k - n σ`. Dividing by `m + 1` this is
`ΔQ_m = (m-1) n δ₀ + D δ₁ - 2 p δ₁` of disk.md §3. -/
theorem solve_increment (m : ℕ) {n k L σ f f1 ρ0 ρ1 : A}
    (hDk : S.D k = k * L) (hDn : S.D n = 0) (hDf : S.D f = f1)
    (hsolve : -((m : A) * ((m : A) - 1) * n * k * f) + ρ1 = 0) :
    ((m : A) - 1) * n * ((m : A) * k * (f1 + (2 * n * σ - L) * f) + ρ0) =
      ((m : A) - 1) * n * ρ0 + S.D ρ1 - 2 * (L - n * σ) * ρ1 := by
  have h := congrArg S.D hsolve
  simp only [map_add, map_neg, map_sub, Derivation.leibniz, Derivation.map_natCast,
    Derivation.map_one_eq_zero, map_zero, smul_eq_mul, hDk, hDn, hDf] at h
  linear_combination -h + 2 * (L - n * σ) * hsolve

/-- **Riccati in the forced variables** (disk.md (3)): with `K = k²`, `x = -nσ`, `p = D log k + x` and
`Y = τ - I₂ + n/K`, the disk Riccati `2τ + k² Dσ + n(k⁻² + k²(1 + σ²)) = 2 I₂` gives `Dk = k (p - x)` and
`Dx = x² + n² (1 - K⁻²) + 2 n Y / K`. Here `ki = k⁻¹`, so `K⁻¹ = ki²`. -/
theorem riccati_forced {n k ki τ σ L I2 : A} (hk : k * ki = 1) (hDk : S.D k = k * L) (hDn : S.D n = 0)
    (hric : 2 * τ + k ^ 2 * S.D σ + n * (ki ^ 2 + k ^ 2 * (1 + σ ^ 2)) = 2 * I2) :
    S.D k = k * ((L + -(n * σ)) - -(n * σ)) ∧
      S.D (-(n * σ)) = (-(n * σ)) ^ 2 + n ^ 2 * (1 - (ki ^ 2) ^ 2)
        + 2 * n * (τ - I2 + n * ki ^ 2) * ki ^ 2 := by
  refine ⟨by rw [hDk]; ring, ?_⟩
  simp only [map_neg, Derivation.leibniz, smul_eq_mul, hDn, mul_zero, add_zero]
  linear_combination (-(n * ki ^ 2)) * hric + n * (S.D σ + n * (1 + σ ^ 2)) * (k * ki + 1) * hk

/-- A derivation kills numerals. -/
theorem deriv_ofNat (d : Derivation ℤ A A) (m : ℕ) [m.AtLeastTwo] :
    d (no_index (OfNat.ofNat m : A)) = 0 := by
  exact d.map_natCast m

/-! ### The table of disk.md §3

Each theorem has three parts: the new radial difference `h` of degree `m - 1` is transported,
`(D + n R) h = 0`; the curl expands as `Σ eᵢ xᵐ⁻¹⁻ⁱ yⁱ` with `e₀ = m k (Df + (2nσ - L) f) + ρ₀`,
`e₁ = -m(m-1) n k f + ρ₁`, `eᵢ = ρᵢ` for `i ≥ 2`, `ρᵢ` the coefficients of `R h`; and after solving `e₁ = 0` for
`f`, the rows `Q_m = (m-1) n e₀ / (m+1)`, `C_{mi} = eᵢ / (m+1)` are the table entries. They are stated cleared
of the factor `m + 1`, with `p = L - n σ`, `L = D log k`. -/

/-- Line `j = 1` of the table: `ΔQ₂ = 2(pa + nb)/3`. -/
theorem increments_two {n k ki τ σ L s1 f f1 a b : A} (hk : k * ki = 1)
    (hn : S.IsAxial n) (hkc : S.IsAxial k) (hkic : S.IsAxial ki) (hτ : S.IsAxial τ)
    (hσ : S.IsAxial σ) (hL : S.IsAxial L) (hs1 : S.IsAxial s1) (hf : S.IsAxial f)
    (hf1 : S.IsAxial f1) (ha : S.IsAxial a) (hb : S.IsAxial b)
    (hDk : S.D k = k * L) (hDσ : S.D σ = s1) (hDf : S.D f = f1) (hDn : S.D n = 0)
    (hDa : S.D a = -(n * b)) (hDb : S.D b = n * a) :
    let h := a * S.x + b * S.y
    let e0 := 2 * k * (f1 + (2 * n * σ - L) * f) + b
    let e1 := -(2 * n * k * f) - a
    S.D h + n * S.rot h = 0 ∧
    varCurl S n k ki τ σ f h 2 = e0 * S.x + e1 * S.y ∧
    (e1 = 0 → n * e0 = 2 * ((L - n * σ) * a + n * b)) := by
  intro h e0 e1
  obtain ⟨hax, hay⟩ := ha; obtain ⟨hbx, hby⟩ := hb
  refine ⟨?_, ?_, fun he1 => ?_⟩
  · simp only [h, rot, map_add, Derivation.leibniz, smul_eq_mul, S.dx_x, S.dx_y, S.dy_x, S.dy_y,
      S.D_x, S.D_y, hDa, hDb, hax, hay, hbx, hby]
    ring
  · refine (variation_curl S 0 hk hn hkc hkic hτ hσ hL hs1 hf hf1 hDk hDσ hDf).trans ?_
    simp only [h, e0, e1, rot, map_add, Derivation.leibniz, smul_eq_mul, S.dx_x, S.dx_y, S.dy_x,
      S.dy_y, hax, hay, hbx, hby, Nat.cast_zero]
    ring
  · have hs := solve_increment S 2 (σ := σ) (ρ0 := b) (ρ1 := -a) hDk hDn hDf
      (by push_cast; linear_combination he1)
    simp only [map_neg, hDa] at hs
    push_cast at hs
    linear_combination hs

/-- Line `j = 2` of the table: `ΔQ₃ = 2pa + 3nb`, `ΔC₃₂ = -b/2`. -/
theorem increments_three {n k ki τ σ L s1 f f1 a b : A} (hk : k * ki = 1)
    (hn : S.IsAxial n) (hkc : S.IsAxial k) (hkic : S.IsAxial ki) (hτ : S.IsAxial τ)
    (hσ : S.IsAxial σ) (hL : S.IsAxial L) (hs1 : S.IsAxial s1) (hf : S.IsAxial f)
    (hf1 : S.IsAxial f1) (ha : S.IsAxial a) (hb : S.IsAxial b)
    (hDk : S.D k = k * L) (hDσ : S.D σ = s1) (hDf : S.D f = f1) (hDn : S.D n = 0)
    (hDa : S.D a = -(2 * n * b)) (hDb : S.D b = 2 * n * a) :
    let h := a * (S.x ^ 2 - S.y ^ 2) + 2 * b * S.x * S.y
    let e0 := 3 * k * (f1 + (2 * n * σ - L) * f) + 2 * b
    let e1 := -(6 * n * k * f) - 4 * a
    let e2 := -(2 * b)
    S.D h + n * S.rot h = 0 ∧
    varCurl S n k ki τ σ f h 3 = e0 * S.x ^ 2 + e1 * S.x * S.y + e2 * S.y ^ 2 ∧
    (e1 = 0 → 2 * n * e0 = 4 * (2 * (L - n * σ) * a + 3 * n * b)) := by
  intro h e0 e1 e2
  obtain ⟨hax, hay⟩ := ha; obtain ⟨hbx, hby⟩ := hb
  refine ⟨?_, ?_, fun he1 => ?_⟩
  · simp only [h, rot, map_add, map_sub, Derivation.leibniz, Derivation.leibniz_pow, smul_eq_mul,
      nsmul_eq_mul, deriv_ofNat, S.dx_x, S.dx_y, S.dy_x, S.dy_y, S.D_x, S.D_y, hDa, hDb, hax, hay, hbx, hby]
    push_cast
    ring
  · refine (variation_curl S 1 hk hn hkc hkic hτ hσ hL hs1 hf hf1 hDk hDσ hDf).trans ?_
    simp only [h, e0, e1, e2, rot, map_add, map_sub, Derivation.leibniz, Derivation.leibniz_pow,
      smul_eq_mul, nsmul_eq_mul, deriv_ofNat, S.dx_x, S.dx_y, S.dy_x, S.dy_y, hax, hay, hbx, hby]
    push_cast
    ring
  · have hs := solve_increment S 3 (σ := σ) (ρ0 := 2 * b) (ρ1 := -(4 * a)) hDk hDn hDf
      (by push_cast; linear_combination he1)
    simp only [map_neg, Derivation.leibniz, smul_eq_mul, deriv_ofNat, hDa] at hs
    push_cast at hs
    linear_combination hs

/-- Line `j = 3` of the table: `ΔQ₄ = (2p(a+9c) + 4n(b+9d))/5`, `ΔC₄₂ = (b-9d)/5`, `ΔC₄₃ = (3c-a)/5`. -/
theorem increments_four {n k ki τ σ L s1 f f1 a b c d : A} (hk : k * ki = 1)
    (hn : S.IsAxial n) (hkc : S.IsAxial k) (hkic : S.IsAxial ki) (hτ : S.IsAxial τ)
    (hσ : S.IsAxial σ) (hL : S.IsAxial L) (hs1 : S.IsAxial s1) (hf : S.IsAxial f)
    (hf1 : S.IsAxial f1) (ha : S.IsAxial a) (hb : S.IsAxial b) (hc : S.IsAxial c) (hd : S.IsAxial d)
    (hDk : S.D k = k * L) (hDσ : S.D σ = s1) (hDf : S.D f = f1) (hDn : S.D n = 0)
    (hDa : S.D a = -(n * b)) (hDb : S.D b = n * a) (hDc : S.D c = -(3 * n * d)) (hDd : S.D d = 3 * n * c) :
    let h := (S.x ^ 2 + S.y ^ 2) * (a * S.x + b * S.y) + c * (S.x ^ 3 - 3 * S.x * S.y ^ 2)
      + d * (3 * S.x ^ 2 * S.y - S.y ^ 3)
    let e0 := 4 * k * (f1 + (2 * n * σ - L) * f) + (b + 3 * d)
    let e1 := -(12 * n * k * f) + (-a - 9 * c)
    let e2 := b - 9 * d
    let e3 := 3 * c - a
    S.D h + n * S.rot h = 0 ∧
    varCurl S n k ki τ σ f h 4 =
      e0 * S.x ^ 3 + e1 * S.x ^ 2 * S.y + e2 * S.x * S.y ^ 2 + e3 * S.y ^ 3 ∧
    (e1 = 0 → 3 * n * e0 = 2 * (L - n * σ) * (a + 9 * c) + 4 * n * (b + 9 * d)) := by
  intro h e0 e1 e2 e3
  obtain ⟨hax, hay⟩ := ha; obtain ⟨hbx, hby⟩ := hb
  obtain ⟨hcx, hcy⟩ := hc; obtain ⟨hdx, hdy⟩ := hd
  refine ⟨?_, ?_, fun he1 => ?_⟩
  · simp only [h, rot, map_add, map_sub, Derivation.leibniz, Derivation.leibniz_pow, smul_eq_mul,
      nsmul_eq_mul, deriv_ofNat, S.dx_x, S.dx_y, S.dy_x, S.dy_y, S.D_x, S.D_y, hDa, hDb, hDc, hDd,
      hax, hay, hbx, hby, hcx, hcy, hdx, hdy]
    push_cast
    ring
  · refine (variation_curl S 2 hk hn hkc hkic hτ hσ hL hs1 hf hf1 hDk hDσ hDf).trans ?_
    simp only [h, e0, e1, e2, e3, rot, map_add, map_sub, Derivation.leibniz, Derivation.leibniz_pow,
      smul_eq_mul, nsmul_eq_mul, deriv_ofNat, S.dx_x, S.dx_y, S.dy_x, S.dy_y,
      hax, hay, hbx, hby, hcx, hcy, hdx, hdy]
    push_cast
    ring
  · have hs := solve_increment S 4 (σ := σ) (ρ0 := b + 3 * d) (ρ1 := -a - 9 * c) hDk hDn hDf
      (by push_cast; linear_combination he1)
    simp only [map_neg, map_sub, Derivation.leibniz, smul_eq_mul, deriv_ofNat, hDa, hDc] at hs
    push_cast at hs
    linear_combination hs

/-- Line `j = 4` of the table: `ΔQ₅ = (4p(a+4c) + 8n(b+5d))/3`, `ΔC₅₂ = -4d`, `ΔC₅₃ = (-2a+8c)/3`,
`ΔC₅₄ = (-b+2d)/3`. -/
theorem increments_five {n k ki τ σ L s1 f f1 a b c d : A} (hk : k * ki = 1)
    (hn : S.IsAxial n) (hkc : S.IsAxial k) (hkic : S.IsAxial ki) (hτ : S.IsAxial τ)
    (hσ : S.IsAxial σ) (hL : S.IsAxial L) (hs1 : S.IsAxial s1) (hf : S.IsAxial f)
    (hf1 : S.IsAxial f1) (ha : S.IsAxial a) (hb : S.IsAxial b) (hc : S.IsAxial c) (hd : S.IsAxial d)
    (hDk : S.D k = k * L) (hDσ : S.D σ = s1) (hDf : S.D f = f1) (hDn : S.D n = 0)
    (hDa : S.D a = -(2 * n * b)) (hDb : S.D b = 2 * n * a) (hDc : S.D c = -(4 * n * d))
    (hDd : S.D d = 4 * n * c) :
    let h := (S.x ^ 2 + S.y ^ 2) * (a * (S.x ^ 2 - S.y ^ 2) + 2 * b * S.x * S.y)
      + c * (S.x ^ 4 - 6 * S.x ^ 2 * S.y ^ 2 + S.y ^ 4) + 4 * d * S.x * S.y * (S.x ^ 2 - S.y ^ 2)
    let e0 := 5 * k * (f1 + (2 * n * σ - L) * f) + (2 * b + 4 * d)
    let e1 := -(20 * n * k * f) + (-(4 * a) - 16 * c)
    let e2 := -(24 * d)
    let e3 := -(4 * a) + 16 * c
    let e4 := -(2 * b) + 4 * d
    S.D h + n * S.rot h = 0 ∧
    varCurl S n k ki τ σ f h 5 = e0 * S.x ^ 4 + e1 * S.x ^ 3 * S.y + e2 * S.x ^ 2 * S.y ^ 2
      + e3 * S.x * S.y ^ 3 + e4 * S.y ^ 4 ∧
    (e1 = 0 → 4 * n * e0 = 8 * (L - n * σ) * (a + 4 * c) + 16 * n * (b + 5 * d)) := by
  intro h e0 e1 e2 e3 e4
  obtain ⟨hax, hay⟩ := ha; obtain ⟨hbx, hby⟩ := hb
  obtain ⟨hcx, hcy⟩ := hc; obtain ⟨hdx, hdy⟩ := hd
  refine ⟨?_, ?_, fun he1 => ?_⟩
  · simp only [h, rot, map_add, map_sub, Derivation.leibniz, Derivation.leibniz_pow, smul_eq_mul,
      nsmul_eq_mul, deriv_ofNat, S.dx_x, S.dx_y, S.dy_x, S.dy_y, S.D_x, S.D_y, hDa, hDb, hDc, hDd,
      hax, hay, hbx, hby, hcx, hcy, hdx, hdy]
    push_cast
    ring
  · refine (variation_curl S 3 hk hn hkc hkic hτ hσ hL hs1 hf hf1 hDk hDσ hDf).trans ?_
    simp only [h, e0, e1, e2, e3, e4, rot, map_add, map_sub, Derivation.leibniz, Derivation.leibniz_pow,
      smul_eq_mul, nsmul_eq_mul, deriv_ofNat, S.dx_x, S.dx_y, S.dy_x, S.dy_y,
      hax, hay, hbx, hby, hcx, hcy, hdx, hdy]
    push_cast
    ring
  · have hs := solve_increment S 5 (σ := σ) (ρ0 := 2 * b + 4 * d) (ρ1 := -(4 * a) - 16 * c) hDk hDn hDf
      (by push_cast; linear_combination he1)
    simp only [map_neg, map_sub, Derivation.leibniz, smul_eq_mul, deriv_ofNat, hDa, hDc] at hs
    push_cast at hs
    linear_combination hs

end Ring

end QS.DiskTerminal
