module

public import QS.Lib.DerivationTaylor
public import QS.Lib.DiscretePlace
import Mathlib.Algebra.CharP.Algebra

public section
namespace QS.TStar

open PowerSeries

/-- Taylor expansion on a valuation ring needs only preservation of the ring. The derivation
may send its uniformizer to a unit. -/
theorem integral_taylor (F : Type) [Field F] [Algebra ℂ F] (D : Derivation ℂ F F)
    {ν : AddValuation F (WithTop ℤ)} (hp : IsPlace ν)
    (hr : ∀ x : F, 0 ≤ ν x → 0 ≤ ν (D x)) :
    ∃ T : valRing ν →+* PowerSeries (valRing ν), Function.Injective T ∧
      (∀ (f : valRing ν) (j : ℕ),
        (j.factorial : F) * ((coeff j (T f) : valRing ν) : F) = (⇑D)^[j] (f : F)) ∧
      ∀ f g : valRing ν, (g : F) = D (f : F) → T g = derivative (T f) := by
  let : CharZero F := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  have integral (f : valRing ν) (n : ℕ) :
      (⇑D)^[n] (f : F) / (n.factorial : F) ∈ valRing ν := by
    have hD : 0 ≤ ν ((⇑D)^[n] (f : F)) := by
      induction n with
      | zero => exact (mem_valRing _ _).mp f.2
      | succ j ih => simpa only [Function.iterate_succ_apply'] using hr _ ih
    have hc := hp.trivial_on_const (n.factorial : ℂ) (by exact_mod_cast n.factorial_ne_zero)
    rw [map_natCast] at hc
    apply (mem_valRing _ _).mpr
    simpa [ν.map_div, hc] using hD
  let T (f : valRing ν) : PowerSeries (valRing ν) := mk fun n => ⟨_, integral f n⟩
  let incl := PowerSeries.map (valRing ν).subtype
  have hinj := PowerSeries.map_injective (valRing ν).subtype (valRing ν).subtype_injective
  have hT (f : valRing ν) : incl (T f) = D.taylorRingHom (f : F) := by
    ext j
    simp [incl, T]
  let H : valRing ν →+* PowerSeries (valRing ν) :=
    { toFun := T
      map_zero' := hinj (by rw [hT, map_zero]; exact map_zero _)
      map_one' := hinj (by rw [hT, map_one]; exact map_one _)
      map_add' := fun a b => hinj (by rw [map_add incl, hT, hT, hT]; exact map_add _ _ _)
      map_mul' := fun a b => hinj (by rw [map_mul incl, hT, hT, hT]; exact map_mul _ _ _) }
  refine ⟨H, ?_, ?_, ?_⟩
  · intro f g h
    apply Subtype.ext
    have h' := congrArg (fun p : PowerSeries (valRing ν) => ((coeff 0 p : valRing ν) : F)) h
    simpa [H, T] using h'
  · intro f j
    change (j.factorial : F) * ((coeff j (T f) : valRing ν) : F) = _
    simp only [T, coeff_mk]
    field_simp [Nat.factorial_ne_zero]
  · intro f g hg
    ext n
    change ((coeff n (T g) : valRing ν) : F) = ((coeff n (derivative (T f)) : valRing ν) : F)
    simp only [coeff_derivative, T, coeff_mk, hg]
    change _ = ((⇑D)^[n+1] (f : F) / ((n+1).factorial : F)) * ((n : F) + 1)
    rw [Function.iterate_succ_apply, Nat.factorial_succ, Nat.cast_mul, Nat.cast_add_one]
    field_simp [Nat.factorial_ne_zero]

end QS.TStar
