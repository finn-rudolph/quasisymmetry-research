module

import QS.Lib.DiskTerminal
import Mathlib.Tactic.Ring

/-! M190 measurement: the same m = 5 expansion as `M190_reuse.lean`, proved directly from the definitions
(the intermediate `variation_curl` is produced inline instead of reused). -/

open QS.DiskTerminal DiskRing

variable {A : Type*} [CommRing A] (S : DiskRing A)

example {n k ki τ σ L s1 f f1 a b c d : A} (hk : k * ki = 1)
    (hn : S.IsAxial n) (hkc : S.IsAxial k) (hkic : S.IsAxial ki) (hτ : S.IsAxial τ)
    (hσ : S.IsAxial σ) (hL : S.IsAxial L) (hs1 : S.IsAxial s1) (hf : S.IsAxial f)
    (hf1 : S.IsAxial f1) (ha : S.IsAxial a) (hb : S.IsAxial b) (hc : S.IsAxial c) (hd : S.IsAxial d)
    (hDk : S.D k = k * L) (hDσ : S.D σ = s1) (hDf : S.D f = f1) :
    varCurl S n k ki τ σ f ((S.x ^ 2 + S.y ^ 2) * (a * (S.x ^ 2 - S.y ^ 2) + 2 * b * S.x * S.y)
      + c * (S.x ^ 4 - 6 * S.x ^ 2 * S.y ^ 2 + S.y ^ 4) + 4 * d * S.x * S.y * (S.x ^ 2 - S.y ^ 2)) 5 =
      (5 * k * (f1 + (2 * n * σ - L) * f) + (2 * b + 4 * d)) * S.x ^ 4
      + (-(20 * n * k * f) + (-(4 * a) - 16 * c)) * S.x ^ 3 * S.y + (-(24 * d)) * S.x ^ 2 * S.y ^ 2
      + (-(4 * a) + 16 * c) * S.x * S.y ^ 3 + (-(2 * b) + 4 * d) * S.y ^ 4 := by
  have hDki := D_inv S hk hDk
  obtain ⟨hnx, hny⟩ := hn; obtain ⟨hkx, hky⟩ := hkc; obtain ⟨hkix, hkiy⟩ := hkic
  obtain ⟨hτx, hτy⟩ := hτ; obtain ⟨hσx, hσy⟩ := hσ; obtain ⟨hLx, hLy⟩ := hL
  obtain ⟨hs1x, hs1y⟩ := hs1; obtain ⟨hfx, hfy⟩ := hf; obtain ⟨hf1x, hf1y⟩ := hf1
  obtain ⟨hax, hay⟩ := ha; obtain ⟨hbx, hby⟩ := hb
  obtain ⟨hcx, hcy⟩ := hc; obtain ⟨hdx, hdy⟩ := hd
  simp only [varCurl, dot3, velN, velL, velT, rot, map_add, map_sub, map_neg, map_zero,
    Derivation.map_natCast, deriv_ofNat,
    Derivation.leibniz, Derivation.leibniz_pow, Derivation.map_one_eq_zero, smul_eq_mul, nsmul_eq_mul,
    smul_zero, mul_zero, S.dx_x, S.dx_y, S.dy_x, S.dy_y, S.D_x, S.D_y, hDk, hDki, hDσ,
    hDf, hnx, hny, hkx, hky, hkix, hkiy, hτx, hτy, hσx, hσy, hLx, hLy, hs1x, hs1y, hfx, hfy, hf1x, hf1y,
    hax, hay, hbx, hby, hcx, hcy, hdx, hdy]
  push_cast
  ring
