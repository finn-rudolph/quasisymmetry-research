module

public import QS.Lib.CertMinorWord
import Mathlib.Tactic.Ring

public section
namespace QS.Cert.Packed
open ModArith

@[expose] def quotient (p v : ℕ) := v * (scale/p) / scale
@[expose] def remainder (p v : ℕ) := v - quotient p v * p
@[expose] def combine (p a h x y : ℕ) := remainder p (a*x+(2*p-h)*y)

private theorem quotient_bounds {p v : ℕ} (hp : 0 < p) (hv : v < scale) :
    quotient p v * p ≤ v ∧ remainder p v < 2*p := by
  let μ := scale/p
  let q := quotient p v
  have hμ : μ * p ≤ scale := Nat.div_mul_le_self _ _
  have hq : q * scale ≤ v * μ := Nat.div_mul_le_self _ _
  have hlow : q*p ≤ v := by
    apply Nat.le_of_mul_le_mul_right (c := scale) _ (by decide : 0 < scale)
    calc
      q*p*scale = (q*scale)*p := by ring
      _ ≤ v*μ*p := Nat.mul_le_mul_right p hq
      _ ≤ v*scale := by rw [Nat.mul_assoc]; exact Nat.mul_le_mul_left _ hμ
  have hmu' : scale < (μ+1)*p := Nat.lt_mul_div_succ _ hp |>.trans_eq (Nat.mul_comm ..)
  have hq' : v*μ < (q+1)*scale := (Nat.div_lt_iff_lt_mul (by decide : 0 < scale)).mp (Nat.lt_succ_self q)
  have hupper : v < q*p+2*p := by
    apply Nat.lt_of_mul_lt_mul_right (a := scale)
    calc
      v*scale ≤ v*((μ+1)*p) := Nat.mul_le_mul_left _ hmu'.le
      _ = (v*μ)*p + v*p := by ring
      _ < ((q+1)*scale)*p + scale*p := Nat.add_lt_add (Nat.mul_lt_mul_of_pos_right hq' hp) (Nat.mul_lt_mul_of_pos_right hv hp)
      _ = (q*p+2*p)*scale := by ring
  exact ⟨hlow, by change v-q*p < 2*p; omega⟩

private theorem scalar_bound {p a h x y : ℕ} (hp : p < 65536)
    (ha : a < 2*p) (hx : x < 2*p) (hy : y < 2*p) :
    a*x + (2*p-h)*y ≤ 2^35 := by
  have hb : (2*p-h) ≤ 131072 := by omega
  exact (Nat.add_le_add (Nat.mul_le_mul (by omega : a ≤ 131072) (by omega : x ≤ 131072))
    (Nat.mul_le_mul hb (by omega : y ≤ 131072))).trans (by decide)

theorem combine_spec {p a h x y : ℕ} (hp : 0 < p) (hp' : p < 65536)
    (ha : a < 2*p) (hh : h < 2*p) (hx : x < 2*p) (hy : y < 2*p) :
    combine p a h x y < 2*p ∧ (combine p a h x y : ZMod p) = a * (x : ZMod p) - h * (y : ZMod p) := by
  have hv := (scalar_bound (h := h) hp' ha hx hy).trans_lt (by decide : 2^35 < scale)
  obtain ⟨hle,hlt⟩ := quotient_bounds hp hv
  refine ⟨hlt, ?_⟩
  simp [combine, remainder, Nat.cast_sub hle, Nat.cast_sub hh.le, sub_eq_add_neg]

private theorem split_remainders (p : ℕ) (hp : 0 < p) (vs : List ℕ) (hv : ∀ v ∈ vs, v < scale) :
    little vs = little (vs.map (remainder p)) + little (vs.map (quotient p)) * p := by
  induction vs with
  | nil => simp [little]
  | cons v vs ih =>
    have he : remainder p v + quotient p v * p = v := Nat.sub_add_cancel (quotient_bounds hp (hv v (by simp))).1
    change v + radix * little vs = (remainder p v + radix * little _) + (quotient p v + radix * little _) * p
    rw [ih (fun z hz => hv z (by simp [hz]))]
    calc
      _ = (remainder p v + quotient p v * p) + _ := congrArg (· + _) he.symm
      _ = _ := by ring

private theorem little_comb {p a h : ℕ} (hp : 32768 < p) (hp' : p < 65536) (ha : a < 2*p)
    (xs ys : List ℕ) (hlen : xs.length = ys.length) (n : ℕ) (hn : xs.length ≤ n)
    (hx : ∀ x ∈ xs, x < 2*p) (hy : ∀ y ∈ ys, y < 2*p) :
    combPk p slotS (scale/p) (slotMask slotW slotS n) a h (little xs) (little ys) =
      little (List.zipWith (combine p a h) xs ys) := by
  let vs := List.zipWith (fun x y => a*x+(2*p-h)*y) xs ys
  have hv : ∀ v ∈ vs, v ≤ 2^35 := by
    intro v hm; obtain ⟨j,hj,rfl⟩ := List.getElem_of_mem hm
    simp only [vs, List.getElem_zipWith]
    apply scalar_bound hp' ha <;> first | apply hx; exact List.getElem_mem _ | apply hy; exact List.getElem_mem _
  have hμ : scale / p ≤ 2^34 := Nat.div_le_div_left (a := scale) hp.le (by decide : 0 < 32768)
  have he : (vs.map (remainder p)) = List.zipWith (combine p a h) xs ys := by
    simp only [vs, List.map_zipWith]; rfl
  have hV := little_linear xs ys hlen a (2*p-h)
  have hQ := little_mask (vs.map (· * (scale/p))) n (by simp [vs,← hlen,hn]) (by
    intro z hz; obtain ⟨v,hv',rfl⟩ := List.mem_map.mp hz
    exact (Nat.mul_le_mul (hv _ hv') hμ).trans_lt (by decide : 2^35*2^34 < radix))
  rw [little_scale] at hQ
  change ((little vs * (scale/p) / scale) &&& _) = little _ at hQ
  have hm : ((vs.map (· * (scale/p))).map (· / scale)) = vs.map (quotient p) := by simp [List.map_map, quotient, Function.comp_def]
  rw [hm] at hQ
  unfold combPk
  simp only [forceN_eq,raw_sub,raw_mul,raw_add]
  rw [show ∀ x, Nat.shiftRight x slotS = x / scale from fun x => Nat.shiftRight_eq_div_pow x slotS]
  change _ - (( (a*little xs+(2*p-h)*little ys) * (scale/p) / scale) &&& slotMask slotW slotS n) * p = _
  rw [← hV]
  change little vs - ((little vs * (scale/p) / scale) &&& _) * p = _
  rw [hQ, ← he]
  exact Nat.sub_eq_of_eq_add (split_remainders p (by omega) vs (fun v hv' => (hv v hv').trans_lt (by decide)))

theorem word_comb {p a h : ℕ} (hp : 32768 < p) (hp' : p < 65536) (ha : a < 2*p)
    (xs ys : List ℕ) (hlen : xs.length = ys.length) (n : ℕ) (hn : xs.length ≤ n)
    (hx : ∀ x ∈ xs, x < 2*p) (hy : ∀ y ∈ ys, y < 2*p) :
    combPk p slotS (scale/p) (slotMask slotW slotS n) a h (word xs) (word ys) =
      word (List.zipWith (combine p a h) xs ys) := by
  unfold word; rw [List.reverse_zipWith hlen]
  exact little_comb hp hp' ha _ _ (by simpa) _ (by simpa) (by simpa) (by simpa)

end QS.Cert.Packed
