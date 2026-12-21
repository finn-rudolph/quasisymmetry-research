module

public import FifthResponse
public import QS.Lib.RankDiskReconstructCalculus
import Mathlib.Tactic.Ring

/-! Termwise grade calculus for the lower product tables. A table is indexed
by the actual u,v exponents. The shift is g-4i-2j in the orthonormal frame. -/

@[expose] public section

namespace QS.Fifth

open Pressure RankDisk DiskRows Quartic

noncomputable section

def offset (g : ℤ) (i j : ℕ) : ℤ := g - 4*i - 2*j

structure Layer (d : PressureData) (S : Set ℝ) (ω : ℝ) (g : ℤ) (P : Poly) where
  tab : ℕ → ℕ → Pair
  ok : ∀ i j, Rep d S ω (offset g i j) (coeff P i j) (tab i j)

variable {d : PressureData} {S : Set ℝ} {A ω : ℝ} {s t : ℤ} {P Q : Poly}

def Pair.unit : Pair := ⟨1,0⟩

theorem Rep.one : Rep d S ω 0 (fun _ => 1) Pair.unit := by
  intro l hl
  simp [Pair.unit, Pair.atK]

def Pair.total (g : ℕ → Pair) : ℕ → Pair
  | 0 => Pair.empty
  | n+1 => (total g n).sum (g n)

theorem Rep.total {f : ℕ → ℝ → ℝ} {g : ℕ → Pair} {n : ℕ}
    (h : ∀ i < n, Rep d S ω s (f i) (g i)) :
    Rep d S ω s (∑ i ∈ Finset.range n, f i) (Pair.total g n) := by
  induction n with
  | zero =>
    rw [Finset.sum_range_zero]
    exact Rep.zero
  | succ n ih =>
    rw [Finset.sum_range_succ, Pair.total]
    exact (ih (fun i hi => h i (by omega))).add (h n (by omega))

namespace Layer

def change (p : Layer d S ω s P) (hq : P=Q) : Layer d S ω s Q :=
  ⟨p.tab,by rw [← hq]; exact p.ok⟩

def shift (p : Layer d S ω s P) (h : s=t) : Layer d S ω t P :=
  ⟨p.tab,by rw [← h]; exact p.ok⟩

def lower (p : Layer d S ω s P) (hr : d.RegularOn S) : Layer d S ω (s-2) P :=
  ⟨fun i j => (p.tab i j).liftK, fun i j =>
    ((p.ok i j).lower hr).move (by unfold offset; omega)⟩

def add (p : Layer d S ω s P) (q : Layer d S ω s Q) : Layer d S ω s (P+Q) :=
  ⟨fun i j => (p.tab i j).sum (q.tab i j), by
    intro i j
    rw [cf_add]
    exact (p.ok i j).add (q.ok i j)⟩

def sub (p : Layer d S ω s P) (q : Layer d S ω s Q) : Layer d S ω s (P-Q) :=
  ⟨fun i j => (p.tab i j).minus (q.tab i j), by
    intro i j
    rw [cf_sub]
    exact (p.ok i j).minus (q.ok i j)⟩

def scale (p : Layer d S ω s P) (c : ℝ) : Layer d S ω s (scalar c * P) :=
  ⟨fun i j => (p.tab i j).scale c, by
    intro i j
    rw [cf_scalar_mul]
    exact (p.ok i j).scale c⟩

def mul (p : Layer d S ω s P) (q : Layer d S ω t Q) (hc : Clock d S A ω) :
    Layer d S ω (s+t) (P*Q) where
  tab i j := Pair.total (fun a =>
    Pair.total (fun b => (p.tab a b).prod A (q.tab (i-a) (j-b))) (j+1)) (i+1)
  ok := by
    intro i j
    rw [cf_mul]
    apply Rep.total
    intro a ha
    apply Rep.total
    intro b hb
    exact ((p.ok a b).mul (q.ok (i-a) (j-b)) hc.reg hc.orb).move (by unfold offset; omega)

def diffU (p : Layer d S ω s P) : Layer d S ω (s-4) (du P) where
  tab i j := (p.tab (i+1) j).scale (i+1)
  ok := by
    intro i j
    rw [cf_du]
    refine (((p.ok (i+1) j).scale (i+1)).move (by unfold offset; omega)).congr ?_
    intro l hl
    simp only [Pi.mul_apply, Pi.add_apply, Pi.natCast_apply, Pi.one_apply]

def diffV (p : Layer d S ω s P) : Layer d S ω (s-2) (dv P) where
  tab i j := (p.tab i (j+1)).scale (j+1)
  ok := by
    intro i j
    rw [cf_dv]
    refine (((p.ok i (j+1)).scale (j+1)).move (by unfold offset; omega)).congr ?_
    intro l hl
    simp only [Pi.mul_apply, Pi.add_apply, Pi.natCast_apply, Pi.one_apply]

def diffD (p : Layer d S ω s P) (hc : Clock d S A ω) : Layer d S ω (s-2) (D P) where
  tab i j := (p.tab i j).dc A ω (offset s i j)
  ok := by
    intro i j
    rw [cf_D]
    exact ((p.ok i j).deriv hc.reg hc.orb).move (by unfold offset; omega)

def mono {f : ℝ → ℝ} {F : Pair} (i j : ℕ)
    (h : Rep d S ω (offset s i j) f F)
    (hp : ∀ a b, coeff P a b = if a=i ∧ b=j then f else 0) : Layer d S ω s P where
  tab a b := if a=i ∧ b=j then F else Pair.empty
  ok := by
    intro a b
    rw [hp]
    split_ifs with hab
    · obtain ⟨rfl,rfl⟩ := hab
      exact h
    · exact Rep.zero

def diskU (d : PressureData) (S : Set ℝ) (ω : ℝ) : Layer d S ω 4 u :=
  mono 1 0 (F := Pair.unit) (f := 1) Rep.one cf_u

def diskV (d : PressureData) (S : Set ℝ) (ω : ℝ) : Layer d S ω 2 v :=
  mono 0 1 (F := Pair.unit) (f := 1) Rep.one cf_v

def one (d : PressureData) (S : Set ℝ) (ω : ℝ) : Layer d S ω 0 1 :=
  mono 0 0 (F := Pair.unit) (f := 1) Rep.one cf_one

def const (d : PressureData) (S : Set ℝ) (ω c : ℝ) : Layer d S ω 0 (scalar c) :=
  mono 0 0 (F := Pair.unit.scale c) (f := fun _ => c)
    ((Rep.one.scale c).congr (by intros; simp)) (cf_scalar c)

def axialOf {f : ℝ → ℝ} {F : Pair} (h : Rep d S ω s f F) : Layer d S ω s (axial f) :=
  mono 0 0 (h.move (by unfold offset; omega)) (cf_axial f)

def curvature (d : PressureData) (S : Set ℝ) (ω : ℝ) : Layer d S ω 1 (axial d.k) :=
  axialOf (F := Pair.unit) (by intro l hl; simp [Pair.unit, Pair.atK])

def torsion (hc : Clock d S A ω) : Layer d S ω (-2) (axial d.τ) :=
  axialOf ((Rep.one.tau hc).congr (by intros; simp))

def rotate (p : Layer d S ω s P) (hc : Clock d S A ω) : Layer d S ω (s-2) (R P) :=
  ((((diskU d S ω).mul p.diffV hc).lower hc.reg).lower hc.reg).shift
    (by omega : 4+(s-2)-2-2=s-2) |>.sub
      (((diskV d S ω).mul p.diffU hc).shift (by omega : 2+(s-4)=s-2))

def radialSq (hc : Clock d S A ω) : Layer d S ω 0 q := by
  let U := diskU d S ω
  let V := diskV d S ω
  let U₂ := ((U.mul U hc).lower hc.reg).lower hc.reg
  let V₂ := V.mul V hc
  exact (((U₂.add V₂).lower hc.reg).lower hc.reg).change (by rw [q, sq, sq])

def speedTable (hc : Clock d S A ω) : Layer d S ω 0 (speed d.profiles) := by
  let B := radialSq hc
  exact (((const d S ω d.profiles.n).add (B.scale d.profiles.j₂)).add
    ((B.mul B hc).scale d.profiles.j₄)).change (by rw [speed, sq])

end Layer

/-- Only three components of shape d 4 and four scalar sources are
needed. The longitudinal source is centered to gain two powers of k. -/
structure Lower (d : PressureData) (S : Set ℝ) (ω : ℝ) (X : Triple) where
  N : Layer d S ω 3 X.N
  L : Layer d S ω 3 X.L
  T : Layer d S ω 4 X.T
  den : Layer d S ω 0 (density d.profiles)
  SB : Layer d S ω 0 (density d.profiles * radial d)
  SJ : Layer d S ω 0 (density d.profiles * angular d.profiles)
  SG : Layer d S ω 2 (density d.profiles * longitudinal d.profiles - 1)

/-- The tangent slot has its constant 1 removed. -/
structure Vel (d : PressureData) (S : Set ℝ) (ω : ℝ) (X : Triple) where
  N : Layer d S ω 1 X.N
  L : Layer d S ω 1 X.L
  T : Layer d S ω 2 (X.T-1)

variable {X Y : Triple}

def Vel.tangent (f : Vel d S ω X) (hr : d.RegularOn S) : Layer d S ω 0 X.T :=
  ((f.T.lower hr).add (Layer.one d S ω)).change (sub_add_cancel _ _)

namespace Lower

variable (x : Lower d S ω X) (hc : Clock d S A ω)

def frame : Vel d S ω (Xl d X) := by
  let k := Layer.curvature d S ω
  let tau := Layer.torsion hc
  let kt := k.mul x.T hc
  let kn := k.mul x.N hc
  refine ⟨?_,?_,?_⟩
  · exact ((x.N.diffD hc).add ((kt.lower hc.reg).lower hc.reg)).sub (tau.mul x.L hc)
  · exact (x.L.diffD hc).add (tau.mul x.N hc)
  · exact ((x.T.diffD hc).sub (kn.lower hc.reg)).change (by simp only [Xl]; ring)

def velocity : Vel d S ω (W d X) := by
  let s := Layer.speedTable hc
  let f := x.frame hc
  refine ⟨?_,?_,?_⟩
  · exact f.N.add (s.mul (x.N.rotate hc) hc)
  · exact f.L.add (s.mul (x.L.rotate hc) hc)
  · exact (f.T.add (s.mul (x.T.rotate hc) hc)).change (by simp only [W]; ring)

def pairU : Layer d S ω 0 (Pu d X) := by
  let w := x.velocity hc
  let a := (w.N.mul x.N.diffU hc).add (w.L.mul x.L.diffU hc)
  let t := (w.tangent hc.reg).mul x.T.diffU hc
  let U := Layer.diskU d S ω
  let V := Layer.diskV d S ω
  let s := (((U.mul x.SB hc).lower hc.reg).lower hc.reg).sub ((V.mul x.SJ hc).lower hc.reg)
  exact ((a.add t).sub s).change (by simp only [Pu, dot, Xu]; ring)

def pairV : Layer d S ω 2 (Pv d X) := by
  let w := x.velocity hc
  let a := (w.N.mul x.N.diffV hc).add (w.L.mul x.L.diffV hc)
  let t := (w.tangent hc.reg).mul x.T.diffV hc
  let U := Layer.diskU d S ω
  let V := Layer.diskV d S ω
  let s := (V.mul x.SB hc).add ((U.mul x.SJ hc).lower hc.reg)
  exact ((a.add t).sub s).change (by simp only [Pv, dot, Xv]; ring)

def eulerTable : Layer d S ω 4 (Pressure.euler d X) :=
  ((Layer.diskU d S ω).mul (x.pairU hc) hc).add
    ((Layer.diskV d S ω).mul (x.pairV hc) hc)

def curlTable : Layer d S ω (-2) (curl d X) :=
  (x.pairV hc).diffU.sub (x.pairU hc).diffV

def longTable : Layer d S ω 2 (longResidual d X) := by
  let w := x.velocity hc
  let f := x.frame hc
  let a := (w.N.mul f.N hc).add (w.L.mul f.L hc)
  let t := (((w.T.mul f.T hc).lower hc.reg).add w.T).add f.T
  exact ((a.add t).sub x.SG).change (by simp only [longResidual, dot]; ring)

def jacTable : Layer d S ω 0 (jacResidual d X) := by
  let f := x.frame hc
  let n := (x.L.diffU.mul x.T.diffV hc).sub (x.T.diffU.mul x.L.diffV hc)
  let b := (x.T.diffU.mul x.N.diffV hc).sub (x.N.diffU.mul x.T.diffV hc)
  let t := (x.N.diffU.mul x.L.diffV hc).sub (x.L.diffU.mul x.N.diffV hc)
  let a := ((n.mul f.N hc).lower hc.reg).add ((b.mul f.L hc).lower hc.reg)
  exact (a.add (t.mul (f.tangent hc.reg) hc)).sub x.den

def forces : Forces where
  E i := (x.eulerTable hc).tab (5-i) i
  G i := (x.longTable hc).tab (5-i) i
  J i := (x.jacTable hc).tab (4-i) i
  C i := ((x.curlTable hc).tab (4-i) i).scale (1/6)

theorem force_rep : Represents d S ω X (x.forces hc) := by
  constructor
  · intro i hi
    exact ((x.eulerTable hc).ok (5-i) i).move (by unfold offset sh; omega)
  · intro i hi
    exact ((x.longTable hc).ok (5-i) i).move (by unfold offset sh; omega)
  · intro i hi
    exact ((x.jacTable hc).ok (4-i) i).move (by unfold offset sh; omega)
  · intro i hi
    have he := ((x.curlTable hc).ok (4-i) i).move
      (show offset (-2) (4-i) i = sh (-18) i by unfold offset sh; omega)
    refine (he.scale (1/6)).congr ?_
    intro l hl
    rw [cf_column _ _ hi, Pi.mul_apply]
    push_cast
    change 1 / (5+1:ℝ) * coeff (curl d X) (4-i) i l = _
    ring

end Lower

end

end QS.Fifth

#print axioms QS.Fifth.Lower.force_rep
