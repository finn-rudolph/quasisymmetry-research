module

public import QS.Lib.CertWeightedBand

public section
namespace QS.Cert.Place
open MvPolynomial

private theorem form_sum {n : ℕ} (bs : List (Poly × Poly)) (h : ∀ b ∈ bs, b.2.valid n = true)
    (acc : Poly) (ha : 0 < acc.den) :
    0 < (bs.foldl (fun a b => a.add b.2) acc).den ∧
    (bs.foldl (fun a b => a.add b.2) acc).qeval (polyLetters n) =
      acc.qeval (polyLetters n) + (bs.map fun b => b.2.ordinary n).sum := by
  induction bs generalizing acc with
  | nil => simp [ha]
  | cons b bs ih =>
    have hv := h b List.mem_cons_self
    have hb : 0 < b.2.den := of_decide_eq_true (Bool.and_eq_true_iff.mp hv).1
    obtain ⟨hd,he⟩ := ih (fun t ht => h t (.tail _ ht)) (acc.add b.2) (add_den ha hb)
    exact ⟨hd, by simp [he, qeval_add _ ha hb, ordinary_as_qeval hv, add_assoc]⟩

theorem blocks_spec (c : WeightedBlocks) (h : checkBlocks c = true) :
    let n := c.weights.length
    let f := normalForm c.inverses ((c.blocks.map fun b => b.1.ordinary n).sum)
    weightedTotalDegree' c.weights.get f = (c.degree : WithBot ℤ) ∧
    weightedHomogeneousComponent c.weights.get c.degree f = c.form.ordinary n := by
  simp only [checkBlocks, Bool.and_eq_true, Bool.not_eq_true', List.all_eq_true] at h
  obtain ⟨⟨⟨⟨hp,hq⟩,hn⟩,hb⟩,he⟩ := h
  have hv (b) (ht : b ∈ c.blocks) : b.2.valid c.weights.length = true := by
    have hh := hb b ht
    rcases b with ⟨p,q⟩
    simp only [checkBand, Bool.and_eq_true] at hh
    exact hh.1.2
  obtain ⟨hd, es⟩ := form_sum _ hv Poly.zero (by decide)
  rw [qeval_zero, zero_add] at es
  have et := qeval_equal (polyLetters c.weights.length) hd (of_decide_eq_true (Bool.and_eq_true_iff.mp hq).1) he
  rw [es, ← ordinary_as_qeval hq] at et
  have aux (bs : List (Poly × Poly)) (hh : ∀ b ∈ bs, checkBand c.weights c.inverses c.degree b = true) :
      let f := normalForm c.inverses ((bs.map fun b => b.1.ordinary c.weights.length).sum)
      (∀ e > c.degree, weightedHomogeneousComponent c.weights.get e f = 0) ∧
      weightedHomogeneousComponent c.weights.get c.degree f = (bs.map fun b => b.2.ordinary c.weights.length).sum := by
    induction bs with
    | nil => simp [normalForm]
    | cons b bs ih =>
      obtain ⟨hb₁,hb₂⟩ := band_spec hp (hh b List.mem_cons_self)
      obtain ⟨ht₁,ht₂⟩ := ih (fun t ht => hh t (.tail _ ht))
      simp only [List.map_cons, List.sum_cons, normalForm_add, map_add, hb₂, ht₂, and_true]
      intro e hgt
      simp [hb₁ _ hgt, ht₁ _ hgt]
  obtain ⟨hu,ht⟩ := aux _ hb
  rw [et] at ht
  exact ⟨degree_of_band hu ht (ordinary_ne_zero hq hn),ht⟩

end QS.Cert.Place
