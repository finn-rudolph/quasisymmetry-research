module

public import FifthSourceJet
public import FifthPhases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Give concrete meanings to all the coordinates of the extended point.
The angular constants need to work simultaneously over the entire arc. -/

@[expose] public section

namespace QS.Fifth.SourceJet

open Polynomial Pressure Quartic Arithmetic Sparse QS.Fifth.Affine

noncomputable section

def extra (r : PressureProfiles) (p₂ q₂ p₄ q₄ : ℝ) : ℕ → ℝ
  | 0 => r.b 5 0
  | 1 => r.b 4 1
  | 2 => r.b 3 2
  | 3 => r.b 2 3
  | 4 => r.b 1 4
  | 5 => r.b 0 5
  | 6 => r.I₆
  | 7 => r.j₄
  | 8 => r.pp4
  | 9 => p₂
  | 10 => q₂
  | 11 => p₄
  | 12 => q₄
  | _ => 0

def chart (d : PressureData) (A ω U V p₂ q₂ p₄ q₄ : ℝ) : ℕ → ℝ :=
  extend d.profiles A ω U V (extra d.profiles p₂ q₂ p₄ q₄)

def powers (d : PressureData) (A ω : ℝ) : ℕ → (ℝ → ℝ) × (ℝ → ℝ)
  | 0 => (ξ d A, η d ω)
  | t+1 =>
    let w := powers d A ω t
    (reSq w.1 w.2, imSq w.1 w.2)

def Phase (d : PressureData) (S : Set ℝ) (A ω : ℝ) (j m t : ℕ) (p q : ℝ) :=
  Phases S (powers d A ω t).1 (powers d A ω t).2 (d.modes.a j m) (d.modes.b j m) p q

structure Info (d : PressureData) (S : Set ℝ) (a : ℕ) (A ω U V p₂ q₂ p₄ q₄ : ℝ) : Prop where
  frame : Frame d S a A ω (chart d A ω U V p₂ q₂ p₄ q₄)
  small : d.profiles.b 0 3 = 0
  off11 : d.modes.AbsentOn S 1 1
  off33 : d.modes.AbsentOn S 3 3
  mid : if a=1 then Phase d S A ω 2 2 0 U V ∧ d.modes.AbsentOn S 3 1
        else d.modes.AbsentOn S 2 2 ∧ Phase d S A ω 3 1 0 U V
  high2 : Phase d S A ω 4 2 (a-1) p₂ q₂
  high4 : Phase d S A ω 4 4 a p₄ q₄

variable {d : PressureData} {S : Set ℝ} {a i j m : ℕ} {A ω l₀ U V p₂ q₂ p₄ q₄ : ℝ}
    {y : ℕ → ℝ} {z : Wave} {u v : ℝ → ℝ}

theorem phase_of_mode (hz : Wave.Valid d S ω u v z)
    (h : Wave.Mode d S ω j m (z.rotate U V)) :
    Phases S u v (d.modes.a j m) (d.modes.b j m) U V := by
  intro l hl
  rw [h.1 l hl, h.2 l hl, hz.1 l hl, hz.2 l hl]
  simp only [Wave.rotate, Pair.minus, Pair.sum, Pair.scale, Pair.atK, eval_add, eval_mul,
    eval_C, eval_neg]
  constructor <;> ring

theorem info {r : ℝ} (hne : S.Nonempty) (hj : IsPreconnected S)
    (hr : d.RegularOn S) (hco : d.CompatibleOn S) (hc : d.HasConicOn S r A ω l₀)
    (hw : d.HasLowerWaveOn S r A ω U V) :
    ∃ p₂ q₂ p₄ q₄ : ℝ,
      (r = 1 → Info d S 1 A ω U V p₂ q₂ p₄ q₄) ∧
      (r = 2 → Info d S 2 A ω U V p₂ q₂ p₄ q₄) := by
  obtain ⟨p,q,t,s,h1,h2⟩ := Wave.quartics hne hj hr hc
  have hω := hc.2.2.1
  have hA := (zero_lt_one.trans hc.2.1).ne'
  have hz : Wave.Valid d S ω (ξ d A) (η d ω) (Wave.Z A) := Wave.base
  have hz₂ := hz.square hr (orbit hr hc)
  have hz₄ := hz₂.square hr (orbit hr hc)
  have frame {n : ℕ} (h : r = (n:ℝ)) : Frame d S n A ω (chart d A ω U V p q t s) :=
    ⟨clock hr hc, by rw [hc.2.2.2.1,h],mul_inv_cancel₀ hA,mul_inv_cancel₀ hω,
      rfl,rfl,rfl,rfl,rfl⟩
  refine ⟨p,q,t,s,?_,?_⟩
  · intro ha
    obtain ⟨h₂,h₄⟩ := h1 ha
    rcases hw.2 with ⟨_,h22,h31,h33⟩ | ⟨h,_⟩ | ⟨h,_⟩
    · refine ⟨frame (by simpa only [Nat.cast_one] using ha), hco.2.1, hw.1,h33,
          ?_,phase_of_mode hz h₂,phase_of_mode hz₂ h₄⟩
      rw [ite_eq_left rfl]
      exact ⟨h22,h31⟩
    · rw [ha] at h; norm_num at h
    · rw [ha] at h; norm_num at h
  · intro ha
    obtain ⟨h₂,h₄⟩ := h2 ha
    rcases hw.2 with ⟨h,_⟩ | ⟨_,h22,h31,h33⟩ | ⟨h,_⟩
    · rw [ha] at h; norm_num at h
    · refine ⟨frame (by simpa only [Nat.cast_ofNat] using ha), hco.2.1, hw.1,h33,
          ?_,phase_of_mode hz₂ h₂,phase_of_mode hz₄ h₄⟩
      rw [ite_eq_right (by decide)]
      exact ⟨h22,h31⟩
    · rw [ha] at h; norm_num at h

/-- Axis-valued rules for the two quarter-turn components. -/
def Axis {d : PressureData} {S : Set ℝ} {a : ℕ} {A ω : ℝ} {y : ℕ → ℝ}
    (ctx : Frame d S a A ω y) (t : Tab) (f : ℝ → ℝ) := Valid ctx t (axial f)

variable {ctx : Frame d S a A ω y} {s t o : Tab}

theorem Axis.add (hu : Axis ctx s u) (hv : Axis ctx t v)
    (h : testEq o (plus s t 1) = true) : Axis ctx o (fun l => u l + v l) := by
  apply (Valid.add hu hv h).of_eq
  rw [axial, axial, axial, ← map_add]
  rfl

theorem Axis.sub (hu : Axis ctx s u) (hv : Axis ctx t v)
    (h : testEq o (plus s t (-1)) = true) : Axis ctx o (fun l => u l - v l) := by
  apply (Valid.sub hu hv h).of_eq
  rw [axial, axial, axial, ← map_sub]
  rfl

theorem Axis.mul (hu : Axis ctx s u) (hv : Axis ctx t v)
    (h : testEq o (times s t) = true) : Axis ctx o (fun l => u l * v l) := by
  apply (Valid.mul hu hv h).of_eq
  rw [axial, axial, axial, ← map_mul]
  rfl

theorem Axis.rename (hu : Axis ctx s u) (h : ∀ l ∈ S, u l = v l) :
    Valid ctx s (axial v) := by
  intro m hm l hl
  rw [hu m hm l hl]
  ext i
  by_cases hi : i ≤ m
  · rw [part_at _ _ _ hi, part_at _ _ _ hi, RankDisk.cf_axial, RankDisk.cf_axial]
    split <;> simp [h l hl]
  · simp [part_coeff, hi]

theorem absent (ctx : Frame d S a A ω y) {f : ℝ → ℝ} (h : ∀ l ∈ S, f l = 0) :
    Valid ctx noTerms (axial f) := by
  have ha : Axis ctx noTerms (fun _ => 0) := by
    unfold Axis
    simpa [axial] using zero ctx
  exact ha.rename (fun l hl => (h l hl).symm)

theorem K (ctx : Frame d S a A ω y) : Axis ctx (val0 2 0 1 1 0) d.kSq := by
  apply Valid.ax
  intro l hl
  simpa [val0, single, Cert.mono_zero, PressureData.kSq] using
    eval_val0 2 0 1 1 0 (d.k l) (-η d ω l) y

theorem eta (ctx : Frame d S a A ω y) : Axis ctx (val0 0 1 1 (-1) 0) (η d ω) := by
  apply Valid.ax
  intro l hl
  simpa [val0, single, Cert.mono_zero] using eval_val0 0 1 1 (-1) 0 (d.k l) (-η d ω l) y

theorem speed_const (ctx : Frame d S a A ω y) :
    Valid ctx (val0 0 0 1 a (256^2)) (scalar d.profiles.n) := by
  apply Valid.ax
  intro l hl
  simpa [val0, single, Cert.mono_unit, ctx.hw, ctx.ratio] using
    eval_val0 0 0 1 (a:ℤ) (256^2) (d.k l) (-η d ω l) y

theorem speed_inv (ctx : Frame d S a A ω y) (hi : y 3 = ω⁻¹) :
    Valid ctx (val0 0 0 a 1 (256^3)) (scalar d.profiles.n⁻¹) := by
  apply Valid.ax
  intro l hl
  have he := eval_val0 0 0 a 1 (256^3) (d.k l) (-η d ω l) y
  simpa [val0, single, Cert.mono_unit, hi, ctx.ratio, div_eq_mul_inv, mul_comm] using he

theorem shear_inv (ctx : Frame d S a A ω y) (hi : y 3 = ω⁻¹) :
    Valid ctx (val0 0 0 (a^2) 1 (256^3+256^3+256^10))
      (scalar (d.profiles.j₂ / d.profiles.n^2)) := by
  apply Valid.ax
  intro l hl
  have he := eval_val0 0 0 (a^2) 1 (256^3+256^3+256^10) (d.k l) (-η d ω l) y
  rw [Cert.mono_add_unit _ (256^3+256^3) 10 (by decide),
    Cert.mono_add_unit _ (256^3) 3 (by decide), Cert.mono_unit, hi, ctx.hj] at he
  simpa [val0, single, ctx.ratio, div_eq_mul_inv, mul_pow, inv_pow, pow_two, mul_assoc,
    mul_left_comm, mul_comm] using he

end

end QS.Fifth.SourceJet

#print axioms QS.Fifth.SourceJet.info
#print axioms QS.Fifth.SourceJet.shear_inv
