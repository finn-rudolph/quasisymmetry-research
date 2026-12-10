module

public import QS.Lib.CertMinorSelection
public import QS.Lib.CertMinorRows

public section
namespace QS.Cert.Packed
open ModArith

private theorem steps_chain (p W s mu mask k n : ℕ) (rs out : List ℕ) (hle : k ≤ n)
    (h : stepsPkR p W s mu mask k n rs = some out) (he : elimPkR p W s mu mask (n-k) out = true) :
    elimPkR p W s mu mask n rs = true := by
  induction k generalizing n rs with
  | zero =>
    change some rs = some out at h; simpa [Option.some.inj h] using he
  | succ k ih =>
    cases n with
    | zero => omega
    | succ n =>
      change Option.rec none (fun rs' => stepsPkR p W s mu mask k n rs') (stepPkR p W s mu mask (n+1) rs) = some out at h
      change Option.rec false (fun rs' => elimPkR p W s mu mask n rs') (stepPkR p W s mu mask (n+1) rs) = true
      cases hh : stepPkR p W s mu mask (n+1) rs with
      | none => simp [hh] at h
      | some rs' => simpa [hh] using ih n rs' (by omega) (by simpa [hh] using h) (by simpa using he)

private theorem stepsBefore_zero (cs : List (ℕ × List ℕ)) : stepsBefore cs 0 = 0 := by cases cs <;> rfl

private theorem stepsBefore_succ (cs : List (ℕ × List ℕ)) (k : ℕ) :
    stepsBefore cs (k+1) = stepsBefore cs k + (cpAt cs k).1 := by
  induction cs generalizing k with
  | nil => rfl
  | cons cp cs ih =>
    cases k with
    | zero => change cp.1 + stepsBefore cs 0 = 0 + cp.1; rw [stepsBefore_zero]; omega
    | succ k =>
      change cp.1 + stepsBefore cs (k+1) = cp.1 + stepsBefore cs k + (cpAt cs k).1
      rw [ih]; omega

private theorem stepsBefore_le (cs : List (ℕ × List ℕ)) (k : ℕ) : stepsBefore cs k ≤ (cs.map Prod.fst).sum := by
  induction cs generalizing k with
  | nil => rfl
  | cons cp cs ih =>
    cases k with
    | zero => rw [stepsBefore_zero]; exact Nat.zero_le _
    | succ k => exact Nat.add_le_add_left (ih k) cp.1

private noncomputable def source (c : MinorCert) (k : ℕ) :=
  bif Nat.beq k 0 then packMinor c else some (cpAt c.cps (k-1)).2

private theorem seg_result (c : MinorCert) (k : ℕ) (h : minorSeg c k = true) :
    let n := c.rowSel.length - stepsBefore c.cps k
    let mu := scale/c.p
    let mask := slotMask slotW slotS (c.rowSel.length+1)
    ∃ rs, source c k = some rs ∧ if k < c.cps.length then
      stepsPkR c.p slotW slotS mu mask (cpAt c.cps k).1 n rs = some (cpAt c.cps k).2
      else elimPkR c.p slotW slotS mu mask n rs = true := by
  dsimp only
  simp only [minorSeg, forceN_eq, lenL_eq] at h
  change Option.rec false (fun rs => bif Nat.blt k c.cps.length then
    Option.rec false (fun rs' => eqListN rs' (cpAt c.cps k).2)
      (stepsPkR c.p slotW slotS (scale/c.p) (slotMask slotW slotS (c.rowSel.length+1)) (cpAt c.cps k).1
        (c.rowSel.length - stepsBefore c.cps k) rs) else elimPkR c.p slotW slotS (scale/c.p)
          (slotMask slotW slotS (c.rowSel.length+1)) (c.rowSel.length - stepsBefore c.cps k) rs)
    (source c k) = true at h
  cases hs : source c k with
  | none => simp [hs] at h
  | some rs =>
    refine ⟨rs,rfl,?_⟩
    simp only [hs] at h
    by_cases hk : k < c.cps.length
    · rw [ite_eq_left hk]
      simp only [Nat.blt_eq.mpr hk, Bool.cond_true] at h
      cases he : stepsPkR c.p slotW slotS (scale/c.p) (slotMask slotW slotS (c.rowSel.length+1))
        (cpAt c.cps k).1 (c.rowSel.length - stepsBefore c.cps k) rs with
      | none => simp [he] at h
      | some ts => simp [he] at h; rw [h]
    · rw [ite_eq_right hk]
      simpa only [Bool.eq_false_iff.mpr (fun e => hk (Nat.blt_eq.mp e)), Bool.cond_false] using h

theorem minor_eliminates (c : MinorCert) (hc : MinorInfo c) (hs : ∀ k, k ≤ c.cps.length → minorSeg c k = true) :
    ∃ rs, packMinor c = some rs ∧ elimPkR c.p slotW slotS (scale/c.p)
      (slotMask slotW slotS (c.rowSel.length+1)) c.rowSel.length rs = true := by
  let E := elimPkR c.p slotW slotS (scale/c.p) (slotMask slotW slotS (c.rowSel.length+1))
  have suffix (f k : ℕ) (he : f+k = c.cps.length) : ∃ rs, source c k = some rs ∧
      E (c.rowSel.length - stepsBefore c.cps k) rs = true := by
    obtain ⟨rs,hr,hh⟩ := seg_result c k (hs k (by omega))
    refine ⟨rs,hr,?_⟩
    induction f generalizing k rs with
    | zero =>
      rw [ite_eq_right (by omega)] at hh; exact hh
    | succ f ih =>
      have hlt : k < c.cps.length := by omega
      obtain ⟨ts,ht,he'⟩ := seg_result c (k+1) (hs _ (by omega))
      have hback := ih (k+1) (by omega) ts ht he'
      change some (cpAt c.cps k).2 = some ts at ht
      rw [← Option.some.inj ht, stepsBefore_succ, ← Nat.sub_sub] at hback
      rw [ite_eq_left hlt] at hh
      apply steps_chain _ _ _ _ _ _ _ _ _ _ hh hback
      have hb := (stepsBefore_le c.cps (k+1)).trans hc.steps
      rw [stepsBefore_succ] at hb; omega
  simpa [source,stepsBefore_zero,E] using suffix c.cps.length 0 (by simp)

theorem elim_forces_zero {p N : ℕ} [Fact p.Prime] (hp : 32768 < p) (hp' : p < 65536)
    (n : ℕ) (hn : n ≤ N) (rs : List ℕ) (u : List (ZMod p)) (hu : u.length = n)
    (hr : ∀ R ∈ rs, Annihilates p (u++[0]) R)
    (h : elimPkR p slotW slotS (scale/p) (slotMask slotW slotS N) n rs = true) : ∀ v ∈ u, v = 0 := by
  induction n generalizing rs u with
  | zero =>
    obtain rfl : u = [] := by simpa using hu
    simp
  | succ n ih =>
    cases u with
    | nil => simp at hu
    | cons x u =>
      have hlen : u.length = n := by simpa using hu
      let step := stepPkR p slotW slotS (scale/p) (slotMask slotW slotS N) (n+1) rs
      change Option.rec false (fun out => elimPkR p slotW slotS (scale/p) (slotMask slotW slotS N) n out) step = true at h
      cases hs : step with
      | none => simp [hs] at h
      | some out =>
        have ⟨hr',hx⟩ := step_sound (N := N) hp hp' x (u++[0]) (by simpa [hlen] using hn) rs out
          (by simpa only [List.cons_append] using hr) (by simpa [hlen,step] using hs)
        have h0 := ih (by omega) out u hlen hr' (by simpa [hs] using h)
        exact List.forall_mem_cons.mpr ⟨hx (by simpa only [List.forall_mem_append, List.forall_mem_singleton] using And.intro h0 (rfl : (0 : ZMod p) = 0)),h0⟩

end QS.Cert.Packed
