module

public import QS.Proofs.ParticularAlgShift
public import QS.Lib.ParticularAlgFastTop
import Mathlib.Tactic.Ring

/-! Apply both leading forms to the actual scaled axial jets. -/

@[expose] public section

namespace QS.ParticularAlg.Fast

open Cert RowLift Symbols TrivSqZeroExt

noncomputable section

variable {F : Type} [Field F] [Algebra ℂ F] {K : IntermediateField ℂ F}
  {d : PressureData} {s : ℝ} {w : Frame d s F} {r : ℤ}

def variation (w : Frame d s F) (r : ℤ) (i : ℕ) : DualNumber F :=
  let j := jetD w.L r (w.V.coeff r)
  let p := pair 1 (w.X.coeff r + w.V.coeff r)
  let t := pair 0 (w.U.coeff r)
  match i with
  | 0 => pair (algebraMap ℂ F w.κ) 0
  | 1 => 0
  | 2 => pair (algebraMap ℂ F (d.profiles.n : ℂ)) 0
  | 4 => pair 0 (w.X.coeff r)
  | 5 => p
  | 6 => j 1 p
  | 7 => j 2 (j 1 p)
  | 8 => j 3 (j 2 (j 1 p))
  | 12 => t
  | 13 => j 1 t
  | 14 => j 2 (j 1 t)
  | 15 => j 3 (j 2 (j 1 t))
  | i => pair (algebraMap ℂ F (constants d s i)) 0

theorem variation_base (w : Frame d s F) (r : ℤ) : Base (variation w r) := by
  constructor
  · change (algebraMap ℂ F w.κ)^2 = -4
    rw [← map_pow, w.sq, map_neg, map_ofNat]
  all_goals simp only [variation, jetD, factor, fst_mul, fst_pair, snd_pair]
  all_goals norm_num

theorem Earlier.variation (h : Earlier w K r) :
    ∀ i, Scaled w K r (weight i) (lift d s i) (variation w r i)
  | 0 => h.k
  | 1 => h.ik
  | 2 => Scaled.scalar h.pos _
  | 3 => Scaled.scalar h.pos _
  | 4 => h.x
  | 5 => h.p
  | 6 => h.D h.p
  | 7 => h.D (h.D h.p)
  | 8 => h.D (h.D (h.D h.p))
  | 9 => Scaled.scalar h.pos _
  | 10 => Scaled.scalar h.pos _
  | 11 => Scaled.scalar h.pos _
  | 12 => h.T
  | 13 => h.D h.T
  | 14 => h.D (h.D h.T)
  | 15 => h.D (h.D (h.D h.T))
  | i + 16 => Scaled.scalar h.pos (constants d s (i+16))

theorem jet_fst (L : Derivation ℂ F F) (r : ℤ) (v : F) (n : ℕ) (a : DualNumber F) :
    (jetD L r v n a).fst = (n:F)*a.fst := by
  rw [jetD, fst_mul, fst_pair, factor, fst_pair, one_mul]

theorem jet_snd (L : Derivation ℂ F F) (r : ℤ) (v : F) (n : ℕ) (a : DualNumber F) :
    (jetD L r v n a).snd = -shift L (r-n) a.snd + v*((n:F)*a.fst) := by
  rw [jetD, DualNumber.snd_mul, fst_pair, snd_pair, factor, fst_pair, snd_pair, one_mul]

private theorem q_shift (L : Derivation ℂ F F) (r : ℤ) (x v : F) :
    let p := pair 1 (x+v)
    let j := jetD L r v
    16*x - 16*p.snd - 8*(j 1 p).snd + 8*(j 2 (j 1 p)).snd =
      8*(shift L (r-1) (shift L (r-1) x) + shift L (r-1) (shift L (r-2) v)) := by
  simp only [jet_fst, jet_snd, snd_pair, fst_pair, shift, map_add, map_neg, L.leibniz,
    L.map_intCast, L.map_natCast, smul_eq_mul, mul_zero, add_zero]
  simp only [L.map_one_eq_zero, Int.cast_sub, Int.cast_ofNat, Int.cast_one, Int.cast_natCast]
  ring

private theorem c_shift (L : Derivation ℂ F F) (r : ℤ) (u v : F) :
    let t := pair 0 u
    let j := jetD L r v
    (-48)*(j 1 t).snd - 48*(j 2 (j 1 t)).snd - 24*(j 3 (j 2 (j 1 t))).snd =
      24*(shift L (r-1) (shift L (r-3) (shift L (r-4) u))) := by
  simp only [jet_fst, jet_snd, snd_pair, fst_pair, shift, map_add, map_neg, L.leibniz,
    L.map_intCast, smul_eq_mul, mul_zero, add_zero]
  simp only [Int.cast_sub, Int.cast_ofNat, Int.cast_one, Int.cast_natCast]
  ring

theorem Earlier.indicial {J : Set ℝ} (h : Earlier w K r) (hc : Chart d J s) :
    Indicial w.L K r (w.X.coeff r) (w.V.coeff r) (w.U.coeff r) := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  obtain ⟨hq,hc'⟩ := lift_rows hc.regular hc.center hc.particular hc.rows
  have hb := variation_base w r
  refine ⟨h.X_rate (taylor_x_rate hc.regular
    (PressureRowModel.ratesOn_of_riccatiOn hc.regular hc.rows.1) hc.center), ?_, ?_⟩
  · have e := (Scaled.row h.pos q_fits h.variation).vanishes hq
    rw [hb.radial] at e
    have he := q_shift w.L r (w.X.coeff r) (w.V.coeff r)
    dsimp only at he
    have e' := Eq.mp (congrArg (· ∈ K) he) e
    simpa only [mul_div_cancel_left₀ _ (by norm_num : (8:F) ≠ 0)] using
      div_mem e' (show (8:F) ∈ K from ofNat_mem K 8)
  · have e := (Scaled.row h.pos c_fits h.variation).vanishes hc'
    rw [hb.angular] at e
    have he := c_shift w.L r (w.U.coeff r) (w.V.coeff r)
    dsimp only at he
    have e' := Eq.mp (congrArg (· ∈ K) he) e
    simpa only [mul_div_cancel_left₀ _ (by norm_num : (24:F) ≠ 0)] using
      div_mem e' (show (24:F) ∈ K from ofNat_mem K 24)

end

end QS.ParticularAlg.Fast
