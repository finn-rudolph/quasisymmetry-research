module

public import QS.Statements.PlaceCurve_witness
import QS.Lib.RationalCurvePlace
import QS.Lib.ScaledTermTable
import QS.Lib.PolynomialDerivationEval
import QS.Lib.EtaleDerivation
import QS.Lib.CertChart
import Mathlib.Algebra.Polynomial.Derivation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! The kernel of the scaling-orbit map to ℂ(λ) is prime. The chosen parameter is u = λ,
and its induced differential equation is Dλ = λ². -/

namespace QS
open TStar

private abbrev L := RatFunc ℂ
private noncomputable abbrev z : L := RatFunc.X

private def zeroParameters {A : Type*} [Zero A] : Constants A :=
  ⟨0,0,0,0,0,0,0,0,0,0,0,0,0,0⟩

private def amplitude : Coord → ℚ
  | .t => -1/4 | .c | .d => -1/2 | .a | .eta => 0 | .u | .v => 1

private def exponent : Coord → ℤ
  | .t => -2 | .eta => 2 | _ => 1

private def amplitudes : Fin 24 → ℚ :=
  symbols (amplitude .t) (amplitude .c) (amplitude .d) (amplitude .a) (amplitude .u)
    (amplitude .v) (amplitude .eta) (amplitude .t)⁻¹ (amplitude .c)⁻¹ (amplitude .d)⁻¹ id zeroParameters

private def exponents : Fin 24 → ℤ :=
  symbols (exponent .t) (exponent .c) (exponent .d) (exponent .a) (exponent .u)
    (exponent .v) (exponent .eta) (-(exponent .t)) (-(exponent .c)) (-(exponent .d)) id zeroParameters

private theorem orbit_table_weight (i : Coord) :
    ∀ l ∈ (fieldTable i).chunks, ∀ t ∈ l, (t.1 : ℚ) * ((factors t.2).map amplitudes).prod = 0 ∨
      ((factors t.2).map exponents).sum = exponent i + 1 := by
  cases i <;> decide +kernel

private theorem orbit_table_value (i : Coord) :
    (fieldTable i).eval amplitudes = amplitude i * (exponent i : ℚ) := by
  cases i <;> decide +kernel

private noncomputable def term (c : ℚ) (n : ℤ) : L := algebraMap ℚ L c * z ^ n

private noncomputable def orbitValue (i : Coord) : L := term (amplitude i) (exponent i)

private noncomputable def inverseValue (j : Fin 3) : L :=
  term (amplitude (position j))⁻¹ (-(exponent (position j)))

private theorem inverseValue_eq (j : Fin 3) : inverseValue j = (orbitValue (position j))⁻¹ := by
  simp [inverseValue,orbitValue,term,map_inv₀,zpow_neg,mul_comm]

private noncomputable def orbitPoly : Poly →ₐ[ℂ] L := MvPolynomial.aeval (Sum.elim orbitValue inverseValue)

private theorem orbitPoly_x (i : Coord) : orbitPoly (x i) = orbitValue i := by simp [orbitPoly,x]
private theorem orbitPoly_xi (j : Fin 3) : orbitPoly (xi j) = inverseValue j := by simp [orbitPoly,xi]

private noncomputable def orbit : ChartRing →ₐ[ℂ] L :=
  Ideal.Quotient.liftₐ relations orbitPoly (fun _ hg => by
    suffices relations ≤ RingHom.ker orbitPoly.toRingHom from this hg
    apply Ideal.span_le.mpr
    rintro _ ⟨j,rfl⟩
    have hc : amplitude (position j) ≠ 0 := by fin_cases j <;> norm_num [position,amplitude]
    have h : orbitValue (position j) ≠ 0 := mul_ne_zero (by simp [hc]) (zpow_ne_zero _ RatFunc.X_ne_zero)
    change orbitPoly (relation j) = 0
    simp [relation, orbitPoly_x, orbitPoly_xi, inverseValue_eq,h])

private theorem orbit_field (i : Coord) :
    orbitPoly (field zeroParameters i) = term (amplitude i * (exponent i : ℚ)) (exponent i+1) := by
  have h (T : TermTable) : orbitPoly (specialize zeroParameters T) =
      T.eval (fun l => term (amplitudes l) (exponents l)) := by
    change orbitPoly.toRingHom (_ * _) = _ * _
    rw [map_mul,RingHom.map_rat_algebraMap,Cert.numerator_map]
    congr 2
    funext l
    fin_cases l <;> simp [symbols,amplitudes,exponents,Function.comp_apply,
      term,orbitValue,inverseValue,position,zeroParameters,orbitPoly,x,xi]
  rw [field,h]
  change (fieldTable i).eval (fun l => algebraMap ℚ L (amplitudes l) * z ^ exponents l) = _
  rw [TermTable.eval_scaled_symbols _ _ _ RatFunc.X_ne_zero _ (orbit_table_weight i),orbit_table_value]
  rfl

private theorem exists_parameter_derivation : ∃ d : Derivation ℂ L L, d z = z^2 := by
  let : Algebra.FormallyEtale (Polynomial ℂ) L :=
    Algebra.FormallyEtale.of_isLocalization (nonZeroDivisors (Polynomial ℂ))
  let d := Polynomial.mkDerivation ℂ (z^2)
  obtain ⟨D,hD,_⟩ := d.existsUnique_extend_of_formallyEtale
  exact ⟨D,(hD Polynomial.X).trans (Polynomial.mkDerivation_X ..)⟩

private theorem deriv_term (d : Derivation ℂ L L) (hz : d z = z^2) (c : ℚ) (n : ℤ) :
    d (term c n) = term (c * (n : ℚ)) (n+1) := by
  have hc : d (algebraMap ℚ L c) = 0 := by
    rw [← (algebraMap ℂ L).map_rat_algebraMap]
    exact d.map_algebraMap _
  rw [term,term,d.leibniz,smul_eq_mul,smul_eq_mul,d.leibniz_zpow,hz,hc,mul_zero,add_zero,
    zsmul_eq_mul,smul_eq_mul,map_mul,map_intCast]
  have H : z^(n-1) * z^2 = z^(n+1) := by
    rw [← zpow_natCast, ← zpow_add₀ RatFunc.X_ne_zero]; congr 1; omega
  rw [← H]
  ring

private theorem orbit_commutes (d : Derivation ℂ L L) (hz : d z = z^2) (g : ChartRing) :
    orbit (D zeroParameters g) = d (orbit g) := by
  have hfield (i : Coord) : d (orbitValue i) = orbitPoly (field zeroParameters i) :=
    (deriv_term d hz _ _).trans (orbit_field i).symm
  obtain ⟨P,rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations g
  change orbit (D _ (proj P)) = _
  rw [D,chartDerivation_proj]
  change orbitPoly (polyDerivation (field zeroParameters) P) = d (orbitPoly P)
  apply MvPolynomial.eval₂_mkDerivation (algebraMap ℂ L) (Sum.elim orbitValue inverseValue) _
    d d.map_algebraMap _ P
  intro j
  cases j with
  | inl i => exact hfield i
  | inr j =>
    change d (inverseValue j) = orbitPoly (-(xi j)^2 * field zeroParameters (position j))
    rw [map_mul,map_neg,map_pow,orbitPoly_xi,inverseValue_eq,d.leibniz_inv,smul_eq_mul,hfield]

public theorem PlaceCurve_witness.proof : PlaceCurve_witness := by
  obtain ⟨d,hd⟩ := exists_parameter_derivation
  let I := RingHom.ker orbit.toRingHom
  have hu : orbit (coord .u) = RatFunc.X := by
    change orbitPoly (x .u) = _
    rw [orbitPoly_x]
    simp [orbitValue,amplitude,exponent,term]
  obtain ⟨htr,hplace⟩ := curve_place_of_rational_map orbit (coord .u) hu
  refine ⟨zeroParameters,I,RingHom.ker_isPrime _,?_,?_,htr,hplace⟩
  · intro f hf
    change orbit _ = 0
    change orbit f = 0 at hf
    rw [orbit_commutes d hd,hf,map_zero]
  · refine ⟨.u,?_⟩
    change orbit _ ≠ 0
    rw [orbit_commutes d hd,hu]
    exact hd ▸ pow_ne_zero _ RatFunc.X_ne_zero

end QS
