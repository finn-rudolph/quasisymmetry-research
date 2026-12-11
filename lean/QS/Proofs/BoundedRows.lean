module

public import QS.Lib.PolynomialCutoff
public import QS.Proofs.FrenetMixedLayer
public import QS.Proofs.FrenetW31Check
public import QS.Proofs.FrenetH03Check
public import QS.Proofs.FrenetH04Check
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.Ring

/-! Exact row normalization on the bounded chart. Specialization in the quotient
by (tⁿ) retains all terms of relative order less than n, including at ramified places. -/

@[expose] public section
namespace QS.TStar.Bounded
open Cert Frenet Frenet.Expansion

inductive Row | radial | trace | mixed | difference | cubic | quartic
  deriving DecidableEq

def Row.expanded : Row → CPoly
  | .radial => expandedC3
  | .trace => expandedW11
  | .mixed => expandedW30
  | .difference => expandedW31
  | .cubic => expandedH03
  | .quartic => expandedH04

def Row.shift : Row → ℕ
  | .radial => 14
  | .trace | .mixed | .difference => 15
  | .cubic | .quartic => 16

def Row.normal (r : Row) := Cutoff.remove r.shift r.expanded

private theorem shift_ok (r : Row) : r.expanded.all (fun u => r.shift ≤ u.2%256) = true := by
  cases r <;> decide +kernel

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

private theorem normal_zero (p : RegularChartPoint k δ ν) (r : Row) :
    eval (coords p) r.normal = 0 := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  have hz : eval (coords p) r.expanded = 0 := by
    cases r
    · exact expanded_zero _ _ (image_eq_all p) _ _ _ _ _ C3Division C3Bound
        (raw_field k p.point one_ne_zero 1 false)
    · exact expanded_zero _ _ (image_eq_all p) _ _ _ _ _ W11Division W11Bound
        (raw_field k p.point one_ne_zero 1 true)
    · exact expanded_zero _ _ (image_eq_all p) _ _ _ _ _ W30Division W30Bound (mixed_at_zero p false)
    · exact expanded_zero _ _ (image_eq_all p) _ _ _ _ _ W31Division W31Bound (mixed_at_zero p true)
    · exact expanded_zero _ _ (image_eq_all p) _ _ _ _ _ H03Division H03Bound (raw_at_zero p 0)
    · exact expanded_zero _ _ (image_eq_all p) _ _ _ _ _ H04Division H04Bound (raw_at_zero p 3)
  rw [Cutoff.remove_spec _ _ _ (shift_ok r)] at hz
  exact (mul_eq_zero.mp hz).resolve_left (pow_ne_zero _ p.t_ne)

noncomputable abbrev O (p : RegularChartPoint k δ ν) := valRing ν

noncomputable def lift (p : RegularChartPoint k δ ν) (a : F) (ha : 0 ≤ ν a) : O p :=
  ⟨a,(mem_valRing _ _).mpr ha⟩

noncomputable abbrev T (p : RegularChartPoint k δ ν) : O p := lift p p.t p.positive.le

noncomputable def boundedCoords (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c)
    (hd : 0 ≤ ν p.d) (i : ℕ) : O p := lift p (coords p i) (by
  match i with
  | 0 => exact p.positive.le
  | 1 =>
    change 0 ≤ ν p.z
    rw [p.z_eq_diff]
    apply ν.map_le_sub
    · rw [ν.map_mul]
      exact add_nonneg (val_natCast_at_place p.place 2 (by decide)).ge (ν.map_le_sub hc hd)
    · rw [ν.map_mul]
      exact add_nonneg (place_const_nonneg p.place _) p.positive.le
  | j+2 => exact higher_integral p (p.x_bounded_of_quadrupoles hc hd) j)

noncomputable abbrev quotientMap (p : RegularChartPoint k δ ν) (n : ℕ) :=
  Ideal.Quotient.mk (Ideal.span ({T p ^ n} : Set (O p)))

theorem parameter_zero (p : RegularChartPoint k δ ν) (n : ℕ) :
    (quotientMap p n (T p))^n = 0 := by
  rw [← map_pow]
  exact Ideal.Quotient.eq_zero_iff_mem.mpr (Ideal.mem_span_singleton_self _)

theorem eval_low_zero (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d)
    (n : ℕ) (r : Row) :
    eval (fun j => quotientMap p n (boundedCoords p hc hd j)) (Cutoff.low n r.normal) = 0 := by
  let a := boundedCoords p hc hd
  have h : eval a r.normal = 0 := by
    apply Subtype.ext
    change (O p).subtype (eval a r.normal) = 0
    rw [ChartRowCert.map_eval]
    exact normal_zero p r
  rw [Cutoff.low_spec _ (parameter_zero p n),← ChartRowCert.map_eval,h,map_zero]

theorem quotient_zero_iff (p : RegularChartPoint k δ ν) (n : ℕ) (a : O p) :
    quotientMap p n a = 0 ↔ n • ν p.t ≤ ν (a : F) := by
  rw [Ideal.Quotient.eq_zero_iff_mem, Ideal.mem_span_singleton]
  constructor
  · rintro ⟨w,hw⟩
    rw [hw]
    change _ ≤ ν (p.t^n*(w : F))
    rw [ν.map_mul,ν.map_pow]
    exact le_add_of_nonneg_right ((mem_valRing _ _).mp w.2)
  · intro h
    have hn := pow_ne_zero n p.t_ne
    let w := lift p ((a : F)/p.t^n) (val_div_nonneg_of_le hn ((ν.map_pow _ _).symm ▸ h))
    exact ⟨w,Subtype.ext (by change (a : F) = p.t^n*((a : F)/p.t^n); field_simp)⟩

end QS.TStar.Bounded
