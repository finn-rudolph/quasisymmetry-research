module

public import QS.Lib.CollisionBandArithmetic
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Ring

@[expose] public section
namespace QS.TStar.Grading.CollisionHorner
open Cert Cert.Place RowProgram

noncomputable def Bands.value {A : Type} [CommRing A] [Algebra ℚ A] (b : Bands) (x : Fin 24 → A)
    (z h : A) : A := b.top.qeval (genericValues x z)+h*b.lower.qeval (genericValues x z)

private theorem tabRep {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (p : BoundaryPoly) (hp : 0<p.den) :
    polyRep x (some p) (p.qeval x) := by
  intro q h; cases Option.some.inj h; exact ⟨hp,rfl⟩

theorem Bands.represented {A : Type} [CommRing A] [Algebra ℚ A] (d : Bands) (hd : d.positive=true)
    (x : Fin 24 → A) (z h : A) (he : Admissible x) (h0 : h^2=0) :
    (genericRep x z h he h0).rel d.coeffs (d.value x z h) := by
  obtain ⟨h1,h2⟩ := Bool.and_eq_true_iff.mp hd
  exact ⟨_,_,tabRep _ _ (of_decide_eq_true h1),tabRep _ _ (of_decide_eq_true h2),rfl⟩

theorem coverage_value {A : Type} [CommRing A] [Algebra ℚ A] {f : Form} (hc : coverage f=true)
    (x : Fin 24 → A) (z h : A) (he : Admissible x) (h0 : h^2=0) :
    f.value (letters x z h) = f.bands.value x z h := by
  obtain ⟨hp,ht⟩ := Bool.and_eq_true_iff.mp hc
  exact pairTest_sound x z h he h0 (f.run_rep _ (generic_letters x z h he h0))
    (f.bands.represented hp x z h he h0) ht

private theorem direction_tail {A : Type} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (z h : A)
    (n : ℕ) (hn : 11 ≤ n) : genericValues (ringSlope x z h) 0 n = 0 := by
  simp only [genericValues,show n≠0 by omega,show ¬ n<4 by omega,show ¬ n<7 by omega,
    show ¬ n<11 by omega,ite_false,dite_false]
  split
  · simp [ringSlope,show ¬ n<7 by omega,show ¬ n<10 by omega]
  · rfl

private theorem packed_direction {A : Type} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (z h : A)
    (he : Admissible x) (h0 : h^2=0) (n : ℕ) (hn : n<11) :
    (genericRep x z h he h0).rel (genericSlope n) (genericValues (ringSlope x z h) 0 n) := by
  let R := genericRep x z h he h0
  obtain ⟨hX,hZ,hH⟩ := generic_inputs x z h he h0
  have hs (j : Fin 24) := trim_slope_rep R hX hZ hH h0 j
  have hr0 : R.rel (quickOps.jet.rat 0) 0 := by simpa only [map_zero] using R.rat 0
  interval_cases n
  · exact hr0
  · exact hs 0
  · exact hs 1
  · exact hs 2
  · exact hs 7
  · exact hs 8
  · exact hs 9
  · exact hs 3
  · exact hs 4
  · exact hs 5
  · exact hs 6

theorem Bands.tangent {A : Type} [CommRing A] [Algebra ℚ A] (d : Bands) (x : Fin 24 → A) (z h : A) :
    let f := (TrivSqZeroExt.inlAlgHom A A A).toRingHom
    let y j := tangentPair (x j) (ringSlope x z h j)
    (d.value y (f z) (f h)).snd =
      ((List.range 11).map fun j => (d.partial j).value x z h * genericValues (ringSlope x z h) 0 j).sum := by
  let f := (TrivSqZeroExt.inlAlgHom A A A).toRingHom
  let y j := tangentPair (x j) (ringSlope x z h j)
  let v := genericValues x z
  let w := genericValues (ringSlope x z h) 0
  have hy : genericValues y (f z) = fun j => tangentPair (v j) (w j) := by
    funext j
    simp only [genericValues,v,w]
    split_ifs <;> rfl
  have hT (p : BoundaryPoly) :
      (p.qeval (genericValues y (f z))).snd = ∑ j ∈ Finset.range 11,(partialBand p j).qeval v * w j := by
    rw [hy]
    exact qeval_tangent v w 11 (direction_tail x z h) p
  change (d.top.qeval (genericValues y (f z))).snd +
    (h*(d.lower.qeval (genericValues y (f z))).snd + 0*(d.lower.qeval (genericValues y (f z))).fst) = _
  rw [zero_mul,add_zero,hT,hT,Finset.mul_sum,← Finset.sum_add_distrib]
  rw [← List.sum_toFinset _ List.nodup_range,show (List.range 11).toFinset=Finset.range 11 by ext; simp]
  apply Finset.sum_congr rfl
  intro j _
  change _ = ((partialBand d.top j).qeval v+h*(partialBand d.lower j).qeval v)*w j
  ring

theorem models_of_step {p : RowProgram} (m : ℤ) {f g : Form} (hf : Models p f)
    (hF : coverage f = true) (hG : coverage g = true) (hs : stepTest m f.bands g.bands = true) :
    Models (.diff m p) g := by
  intro A _ _ x z h he h0
  let R := genericRep x z h he h0
  let w := genericValues (ringSlope x z h) 0
  let I := (TrivSqZeroExt.inlAlgHom A A A).toRingHom
  let y j := tangentPair (x j) (ringSlope x z h j)
  obtain ⟨hX,hZ,hH⟩ := generic_inputs x z h he h0
  have hFP := (Bool.and_eq_true_iff.mp hF).1
  have hGP := (Bool.and_eq_true_iff.mp hG).1
  have hd (j : ℕ) (hj : j ∈ List.range 11) :
      R.rel (quickOps.jet.mul (f.bands.partial j).coeffs (genericSlope j)) ((f.bands.partial j).value x z h*w j) :=
    R.mul ((f.bands.partial j).represented hFP x z h he h0) (packed_direction x z h he h0 j (List.mem_range.mp hj))
  have hsum := R.sum (List.range 11) _ _ hd
  have hc := R.mul (R.mul (by simpa only [map_intCast] using R.rat (m:ℚ))
    (R.add (hX 3) (R.mul (by simpa only [map_neg,map_ofNat] using R.rat (-2)) (R.mul hH (hX 1)))))
    (f.bands.represented hFP x z h he h0)
  have test := pairTest_sound x z h he h0 (R.add hsum hc) (g.bands.represented hGP x z h he h0) hs
  have hy := admissible_direction he z h
  have hI : (I h)^2=0 := by rw [← map_pow,h0,map_zero]
  have p0 := (coverage_value hF x z h he h0).symm.trans (hf x z h he h0)
  have p1 := (coverage_value hF y (I z) (I h) hy hI).symm.trans (hf y (I z) (I h) hy hI)
  rw [coverage_value hG x z h he h0,← test,← f.bands.tangent,p0,p1]
  rfl

end QS.TStar.Grading.CollisionHorner
