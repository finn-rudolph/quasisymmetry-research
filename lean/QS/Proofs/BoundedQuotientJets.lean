module

public import QS.Proofs.BoundedCoefficients
import Mathlib.Tactic.FieldSimp

@[expose] public section
namespace QS.TStar.Bounded

structure Jet (R : Type) [CommRing R] extends State R where
  t : R

noncomputable def Jet.letters {R : Type} [CommRing R] (a : Jet R) (k : Constants ℂ) (i : ℕ) : R :=
  if i < 5 then ![a.t,a.x,a.beta k,a.const k.hF,a.const k.omG] ⟨i%5,Nat.mod_lt _ (by decide)⟩
  else if i < 13 then a.D^[i-5] a.s
  else if i < 21 then a.D^[i-13] a.y else 0

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}
    {p : RegularChartPoint k δ ν} {hc : 0 ≤ ν p.c} {hd : 0 ≤ ν p.d}
    {R : Type} [CommRing R] {c : Stage}

noncomputable def Model.view (m : Model p hc hd c) (q : O p →+* R) (D : Derivation ℤ R R) : Jet R :=
  ⟨⟨q.comp (C p),D,q (xO p hc hd),q m.s,q m.y⟩,q (T p)⟩

theorem Model.view_const (m : Model p hc hd c) (q : O p →+* R) (D : Derivation ℤ R R)
    (hq : ∀ a, D (q a) = q (DV p a)) (u : ℂ) : D ((m.view q D).const u) = 0 := by
  change D (q (C p u)) = 0
  rw [hq,show DV p (C p u) = 0 from Subtype.ext (δ.map_algebraMap _),map_zero]

theorem Model.view_dt (m : Model p hc hd c) (q : O p →+* R) (D : Derivation ℤ R R)
    (hq : ∀ a, D (q a) = q (DV p a)) :
    let a := m.view q D
    D a.t = 2*a.t*(a.t^c.i*a.s-a.x) := by
  change D (q (T p)) = _
  rw [hq,m.dt]
  simp only [map_mul,map_sub,map_pow,map_ofNat]
  rfl

theorem Model.view_dx (m : Model p hc hd c) (q : O p →+* R) (D : Derivation ℤ R R)
    (hq : ∀ a, D (q a) = q (DV p a)) :
    let a := m.view q D
    D a.x = a.const k.hF-a.x^2+2*a.beta k*a.t^(1+c.j)*a.y-(a.beta k)^2*a.t^2 := by
  change D (q (xO p hc hd)) = _
  rw [hq,m.dx]
  simp only [map_sub,map_add,map_mul,map_pow,map_ofNat]
  rfl

theorem Model.map_vals (m : Model p hc hd c) (q : O p →+* R) (D : Derivation ℤ R R)
    (hq : ∀ a, D (q a) = q (DV p a)) :
    (fun j => q (m.vals j)) = (m.view q D).letters k := by
  have iter (z : O p) (j : ℕ) : q ((DV p)^[j] z) = D^[j] (q z) := by
    induction j with
    | zero => rfl
    | succ j ih => rw [Function.iterate_succ_apply',Function.iterate_succ_apply',← hq,ih]
  funext j
  unfold vals Jet.letters
  by_cases h5 : j < 5
  · interval_cases j <;> rfl
  · simp only [h5,ite_false]
    split <;> (try split) <;> first | exact iter _ _ | exact map_zero q

theorem Face.project (f : Face) (m : Model p hc hd f.stage) (v : WithTop ℤ) (hv : 0 ≤ v)
    (ht : v ≤ ν p.t) (hw : ∀ i, f.small i = true → v ≤ ν (m.vals i : F))
    (D : Derivation ℤ _ _) (hD : ∀ a, D (cutMap ν (f.degree • v) a) = cutMap ν (f.degree • v) (DV p a)) :
    f.value ((m.view (cutMap ν (f.degree • v)) D).letters k) = 0 := by
  rw [← m.map_vals _ _ hD]
  exact f.equation m v hv ht hw

theorem Face.project_t (f : Face) (hsmall : ∀ i, f.small i = true → i = 0) (hone : f.degree = 1)
    (m : Model p hc hd f.stage) (D : Derivation ℤ _ _)
    (hD : ∀ a, D (cutMap ν (ν p.t) a) = cutMap ν (ν p.t) (DV p a)) :
    f.value ((m.view (cutMap ν (ν p.t)) D).letters k) = 0 := by
  rw [← m.map_vals _ _ hD]
  have h := f.equation m (ν p.t) p.positive.le le_rfl (fun i hi => by rw [hsmall i hi]; rfl)
  exact (congrArg (fun v => f.value (fun j => cutMap ν v (m.vals j)) = 0)
    (show f.degree • ν p.t = ν p.t by rw [hone,one_smul])).mp h

noncomputable def divide (p : RegularChartPoint k δ ν) (a : O p) (n : ℕ)
    (h : n • ν p.t ≤ ν (a : F)) : O p :=
  lift p ((a:F)/p.t^n) (val_div_nonneg_of_le (pow_ne_zero _ p.t_ne) ((ν.map_pow _ _).symm ▸ h))

theorem mul_divide (p : RegularChartPoint k δ ν) (a : O p) (n : ℕ) (h : n • ν p.t ≤ ν (a:F)) :
    a = T p^n * divide p a n h := by
  apply Subtype.ext
  change (a:F) = p.t^n*((a:F)/p.t^n)
  field_simp [p.t_ne]

noncomputable def initialModel (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d)
    (c : Stage) (hi : c.i = 1) (hj : c.j = 0) (hk : Profile k) (hfit : c.Fits k)
    (hs : ν p.t ≤ ν (p.c+p.d)) : Model p hc hd c where
  s := divide p (sO p hc hd) 1 (by rw [one_smul]; exact hs)
  y := yO p hc hd
  sum_eq := by rw [hi]; exact mul_divide p _ 1 _
  diff_eq := by rw [hj,pow_zero,one_mul]
  profile := hk
  fits := hfit

end QS.TStar.Bounded
