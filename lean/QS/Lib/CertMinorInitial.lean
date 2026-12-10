module

public import QS.Lib.CertMinorPack
public import QS.Lib.CertMinorRows
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv

public section
namespace QS.Cert.Packed
open ModArith

private noncomputable def chooseRows (c : MinorCert) (N : ℕ) (rows : List (List (ℕ × ℤ))) :
    ℕ → List ℕ → ℕ → Option (List ℕ) :=
  List.rec (fun _ sel _ => bif isNilL sel then some [] else none)
    (fun row _ r i sel k => List.rec (some [])
      (fun s sel' _ => forceN (i+1) fun i' => bif Nat.beq s i then
          Option.rec none (fun x => forceN (k+1) fun k' => consNat x (r i' sel' k'))
            (packOmit c.p slotW N c.ncols ((k+1)*40503 % c.p)
              (lenL row + (lenL c.omitCols + 1)) row c.omitCols 0 0)
        else r i' sel k) sel) rows

private theorem chooseRows_spec (c : MinorCert) (hc : MinorInfo c) (P : ℕ → Prop)
    (rs : List (List (ℕ × ℤ))) (i : ℕ) (sel : List ℕ) (k : ℕ) (out : List ℕ)
    (h : chooseRows c (c.ncols-c.omitCols.length) rs i sel k = some out)
    (hrow : ∀ j row, rs[j]? = some row → i+j ∈ sel → ∀ salt < c.p, P (word (rowDigits c row salt))) :
    ∀ R ∈ out, P R := by
  let N := c.ncols-c.omitCols.length
  induction rs generalizing i sel k out with
  | nil =>
    change (bif isNilL sel then some [] else none) = some out at h
    cases sel <;> simp_all [isNilL]
  | cons row rs ih =>
    cases sel with
    | nil => change some [] = some out at h; simp_all
    | cons s sel =>
      let salt := (k+1)*40503 % c.p
      let f := lenL row + (lenL c.omitCols + 1)
      change forceN (i+1) (fun i' => bif Nat.beq s i then Option.rec none (fun x =>
        forceN (k+1) fun k' => consNat x (chooseRows c N rs i' sel k'))
        (packOmit c.p slotW N c.ncols salt f row c.omitCols 0 0)
        else chooseRows c N rs i' (s::sel) k) = some out at h
      rw [forceN_eq] at h
      by_cases he : s = i
      · subst s
        simp only [Nat.beq_refl, Bool.cond_true, forceN_eq] at h
        cases hz : packOmit c.p slotW N c.ncols salt f row c.omitCols 0 0 with
        | none => simp [hz] at h
        | some z =>
          simp only [hz] at h
          cases ht : chooseRows c N rs (i+1) sel (k+1) with
          | none => simp [ht, consNat] at h
          | some t =>
            simp [ht, consNat] at h
            subst out
            have hp := hrow 0 row rfl (by simp) salt (Nat.mod_lt _ hc.prime.pos)
            rw [← packOmit_row hc _ _ _ _ hz] at hp
            refine List.forall_mem_cons.mpr ⟨hp, ih _ _ _ _ ht ?_⟩
            intro j row' hj hj' salt hs
            exact hrow (j+1) row' hj (List.mem_cons_of_mem _ (by simpa [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm] using hj')) salt hs
      · simp only [raw_beq_false he, Bool.cond_false] at h
        apply ih _ _ _ _ h
        intro j row' hj hj' salt hs
        exact hrow (j+1) row' hj (by simpa [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm] using hj') salt hs

private theorem dot_ofFn_salt {p n : ℕ} (d : Fin n → ℕ) (x : Fin n → ZMod p) (salt : ℕ) :
    dot (List.ofFn d ++ [salt]) (List.ofFn x ++ [0]) = ∑ j, (d j : ZMod p) * x j := by
  induction n with
  | zero => simp [dot]
  | succ n ih =>
    rw [List.ofFn_succ, List.ofFn_succ (f := x), Fin.sum_univ_succ]
    change (d 0 : ZMod p) * x 0 + dot _ _ = _
    exact congrArg ((d 0 : ZMod p) * x 0 + ·) (ih (fun i => d i.succ) (fun i => x i.succ))

theorem packMinor_model (c : MinorCert) (hc : MinorInfo c) (x : Fin c.rowSel.length → ZMod c.p)
    (hx : ((minorMat c).map (Int.cast : ℤ → ZMod c.p)).mulVec x = 0) (rs : List ℕ)
    (h : packMinor c = some rs) : ∀ R ∈ rs, Annihilates c.p (List.ofFn x ++ [0]) R := by
  change forceN _ (fun N => chooseRows c N c.rows 0 c.rowSel 0) = some rs at h
  simp only [forceN_eq, raw_sub, lenL_eq] at h
  refine chooseRows_spec c hc (Annihilates c.p (List.ofFn x ++ [0])) _ _ _ _ _ h ?_
  intro idx row hr hsel salt hs
  simp only [Nat.zero_add] at hsel
  obtain ⟨i,hi,hei⟩ := List.getElem_of_mem hsel
  let d (j : Fin c.rowSel.length) := modZ c.p (entryOf row ((keptCols c).getD j 0))
  have hd : (keptCols c).map (fun j => modZ c.p (entryOf row j)) = List.ofFn d := by
    apply List.ext_getElem
    · simp [kept_length c hc]
    · intro j hj hj'; have hk : j < (keptCols c).length := by simpa using hj
      simp [d,List.getD,hk]
  refine ⟨rowDigits c row salt, by simp [rowDigits, hd], ?_, rfl, ?_⟩
  · simp only [Bounded,rowDigits,List.mem_append,List.mem_map,List.mem_singleton]
    intro v hv
    rcases hv with ⟨j,_,rfl⟩ | rfl
    · exact (modZ_lt hc.prime.pos _).trans_le (by omega)
    · omega
  · rw [rowDigits,hd,dot_ofFn_salt]
    have he := congrFun hx (⟨i,hi⟩ : Fin c.rowSel.length)
    simpa [Matrix.mulVec, dotProduct, minorMat, List.getD, hei, hr, d, cast_modZ hc.prime.pos] using he

end QS.Cert.Packed
