module

import QS.Lib.DiskTerminal
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! M190 negative control: the j = 3 line of the table with the sign of `9d` in `ΔQ₄` flipped
(`4n(b - 9d)` instead of `4n(b + 9d)`). POSITIVE CONTROL (correct sign): this copy must compile. -/

open QS.DiskTerminal DiskRing

variable {A : Type*} [CommRing A] (S : DiskRing A)

example {n k ki τ σ L s1 f f1 a b c d : A} (hk : k * ki = 1)
    (hn : S.IsAxial n) (hkc : S.IsAxial k) (hkic : S.IsAxial ki) (hτ : S.IsAxial τ)
    (hσ : S.IsAxial σ) (hL : S.IsAxial L) (hs1 : S.IsAxial s1) (hf : S.IsAxial f)
    (hf1 : S.IsAxial f1) (ha : S.IsAxial a) (hb : S.IsAxial b) (hc : S.IsAxial c) (hd : S.IsAxial d)
    (hDk : S.D k = k * L) (hDσ : S.D σ = s1) (hDf : S.D f = f1) (hDn : S.D n = 0)
    (hDa : S.D a = -(n * b)) (hDb : S.D b = n * a) (hDc : S.D c = -(3 * n * d)) (hDd : S.D d = 3 * n * c)
    (he1 : -(12 * n * k * f) + (-a - 9 * c) = 0) :
    3 * n * (4 * k * (f1 + (2 * n * σ - L) * f) + (b + 3 * d)) =
      2 * (L - n * σ) * (a + 9 * c) + 4 * n * (b + 9 * d) := by
  have hs := solve_increment S 4 (σ := σ) (ρ0 := b + 3 * d) (ρ1 := -a - 9 * c) hDk hDn hDf
    (by push_cast; linear_combination he1)
  simp only [map_neg, map_sub, Derivation.leibniz, smul_eq_mul, deriv_ofNat, hDa, hDc] at hs
  push_cast at hs
  linear_combination hs
