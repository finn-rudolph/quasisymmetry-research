module

public import QS.Proofs.CurveNoPoleIActual
public import QS.Proofs.CurveNoPoleIFace
import QS.Proofs.CurveNoPoleIArgBounded
import QS.Proofs.CurveNoPoleIArgWall
import Mathlib.Tactic

/-! A checked leading coefficient vanishes in the two-coefficient algebra of
the actual germ. This applies simultaneously to its residue and its first
coefficient outside the prescribed additive semigroup. -/

@[expose] public section
namespace QS.CurveNoPoleIProof
open Cert TStar HahnSeries LaurentSeries
noncomputable section

private theorem formal_agrees (wall : Bool) (i : ℕ) (hi : i < 38) :
    Formal.agrees (Formal.expected wall (Formal.args wall) i) (Formal.args wall i) = true := by
  cases wall
  · exact Formal.Bounded.verified ⟨i,hi⟩
  · exact Formal.Wall.verified ⟨i,hi⟩

private theorem actual_rep {ch m k φ B} (h : Lifted ch m k φ B) (j : ℕ) :
    let v := Formal.args (isWall ch) j
    let x := jetPoint ch m k φ
    eval x v.num = actual k φ j * v.den * (x 0)^v.depth := by
  letI : CharZero Series := charZero_of_injective_ringHom (C : ℂ →+* Series).injective
  have hx : jetPoint ch m k φ 0 ≠ 0 := pow_ne_zero _ parameter_ne
  have H := Formal.all_args (v := Formal.args (isWall ch))
    (jet_motion ch h.positive k φ) (actual_letters h) hx (formal_agrees _) (Formal.args_tail _) j
  simpa only [Formal.mono_q] using H.2

private theorem sparse_face {S : AddSubmonoid ℕ} {d : ℕ} (hd : d ∉ S)
    (x y : ℕ → Series) (hx : ∀ i, x i ∈ sparseAlgebra S d) (hq : x 0 ≠ 0)
    (h0 : sample hd ⟨x 0,hx 0⟩ = 0) (v : ℕ → ChartCalc.Frac)
    (hv : ∀ j, eval x (v j).num = y j*(v j).den*(x 0)^(v j).depth)
    {b D r s : ℕ} {p f : CPoly} (hp : eval y p = 0)
    (hc : Face.check b D r v p f s = true) :
    eval (fun j => sample hd ⟨x j,hx j⟩) f = 0 := by
  let Z := sparseAlgebra S d
  let X : ℕ → Z := fun j => ⟨x j,hx j⟩
  let ι : Z →+* Series := Z.val.toRingHom
  have hi : Function.Injective ι := Subtype.val_injective
  have hq' : X 0 ≠ 0 := fun e => hq (congrArg ι e)
  have res := @Face.sound Z Series (DualNumber ℂ) inferInstance inferInstance inferInstance
    (charZero_of_injective_ringHom (C : ℂ →+* Series).injective) inferInstance inferInstance
    ι hi (sample hd) X y v b D r s p f hq' h0 hv hp hc
  exact res

theorem extract_face {ch m k φ B d} (h : Lifted ch m k φ B) (hd : d ∉ allowed ch m)
    (hs : ∀ j < d, j ∉ allowed ch m → ∀ i, (expanded ch m k φ i).coeff (j : ℤ) = 0)
    {b D r s : ℕ} {p f : CPoly} (hp : eval (actual k φ) p = 0)
    (hc : Face.check b D r (Formal.args (isWall ch)) p f s = true) :
    eval (fun j => (Response.jets ch j).dual (firstLetters ch m k φ d)) f = 0 := by
  letI : CharZero Series := charZero_of_injective_ringHom (C : ℂ →+* Series).injective
  let x := jetPoint ch m k φ
  have hx : ∀ j, x j ∈ sparseAlgebra (allowed ch m) d := jet_sparse h hs
  have h0 : sample hd ⟨x 0,hx 0⟩ = 0 := sample_parameter hd (tick_allowed ch m) (tick_pos ch h.positive)
  have H := sparse_face hd x (actual k φ) hx (pow_ne_zero _ parameter_ne) h0
    (Formal.args (isWall ch)) (actual_rep h) hp hc
  have he : (fun j => sample hd ⟨x j,hx j⟩) = fun j => (Response.jets ch j).dual (firstLetters ch m k φ d) :=
    funext (sample_jet h hd hs)
  exact (congrArg (fun z => eval z f) he).symm.trans H

end
end QS.CurveNoPoleIProof
