module

public import QS.Proofs.CurveNoPoleIExtraction
import QS.Proofs.CurveNoPoleIFaceChecks
import Mathlib.Tactic

public section
namespace QS.CurveNoPoleIProof
open Cert TStar HahnSeries

/-- On both charts the occupied leading faces and their first variations vanish. -/
theorem actual_faces {ch m k φ B d} (h : Lifted ch m k φ B) (hd : d ∉ allowed ch m)
    (hs : ∀ j < d, j ∉ allowed ch m → ∀ i, (expanded ch m k φ i).coeff (j : ℤ) = 0)
    (i : Fin 12) :
    eval (fun j => (Response.jets ch j).dual (firstLetters ch m k φ d))
      (Formal.face (isWall ch) i) = 0 := by
  letI : CharZero Series := charZero_of_injective_ringHom (C : ℂ →+* Series).injective
  have root (j : Fin 12) : eval (actual k φ) (clearings[j.val]'j.isLt).result.num = 0 :=
    actual_zero h.germ (List.getElem_mem (l := clearings) (n := j.val) j.isLt)
  have fromRow {b D r s : ℕ} (j : Fin 12) {f : CPoly}
      (hc : Face.check b D r (Formal.args (isWall ch)) (clearings[j.val]'j.isLt).result.num f s = true) :=
    extract_face h hd hs (root j) hc
  cases hw : isWall ch
  · fin_cases i
    · exact fromRow 0 (by rw [hw]; exact Formal.Bounded.checked0)
    · exact fromRow 1 (by rw [hw]; exact Formal.Bounded.checked1)
    · exact fromRow 2 (by rw [hw]; exact Formal.Bounded.checked2)
    · exact fromRow 3 (by rw [hw]; exact Formal.Bounded.checked3)
    · rfl
    · rfl
    · rfl
    · rfl
    · exact fromRow 8 (by rw [hw]; exact Formal.Bounded.checked8)
    · exact fromRow 9 (by rw [hw]; exact Formal.Bounded.checked9)
    · rfl
    · exact fromRow 11 (by rw [hw]; exact Formal.Bounded.checked11)
  · fin_cases i
    · exact fromRow 0 (by rw [hw]; exact Formal.Wall.checked0)
    · exact fromRow 1 (by rw [hw]; exact Formal.Wall.checked1)
    · exact fromRow 2 (by rw [hw]; exact Formal.Wall.checked2)
    · exact fromRow 3 (by rw [hw]; exact Formal.Wall.checked3)
    · rfl
    · rfl
    · rfl
    · rfl
    · exact fromRow 8 (by rw [hw]; exact Formal.Wall.checked8)
    · rfl
    · exact fromRow 10 (by rw [hw]; exact Formal.Wall.checked10)
    · exact fromRow 11 (by rw [hw]; exact Formal.Wall.checked11)

end QS.CurveNoPoleIProof
