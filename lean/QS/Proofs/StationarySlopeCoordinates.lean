module

public import QS.Defs.Places
import QS.Proofs.Places
import QS.Proofs.SurfaceCoordinates
import QS.Proofs.PlaceInduced
import QS.Lib.CertChart
import Mathlib.Algebra.CharP.Algebra

namespace QS.TStar

/-- The two stationary charts use j=c,d and velocity u,v respectively. Their
coordinates satisfy tj=C and velocity=2A-4j for complex constants A and C≠0. -/
@[expose] public def StationaryCoordinates (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime] (barred : Bool) : Prop :=
  let slope := if barred then coord .a + algebraMap ℂ ChartRing k.dl * coord .t else coord .a
  let pos := if barred then coord .d else coord .c
  let vel := if barred then coord .v else coord .u
  ∃ A C : ℂ, C ≠ 0 ∧ toFF I slope = algebraMap ℂ (FunctionField I) A ∧
    toFF I (coord .t * pos) = algebraMap ℂ (FunctionField I) C ∧
    toFF I vel = 2 * algebraMap ℂ (FunctionField I) A - 4 * toFF I pos

private theorem product_derivatives (k : Constants ℂ) :
    D k (coord .t * coord .c) = (coord .t * coord .c) * (coord .u - 2 * coord .a + 4 * coord .c) ∧
    D k (coord .t * coord .d) = (coord .t * coord .d) *
      (coord .v - 2 * (coord .a + algebraMap ℂ ChartRing k.dl * coord .t) + 4 * coord .d) ∧
    D k (coord .a + algebraMap ℂ ChartRing k.dl * coord .t) =
      algebraMap ℂ ChartRing k.hF - (coord .a + algebraMap ℂ ChartRing k.dl * coord .t)^2 +
        2 * algebraMap ℂ ChartRing k.dl * (coord .t * coord .d) := by
  simp only [map_add, Derivation.leibniz, smul_eq_mul, Derivation.map_algebraMap, mul_zero, add_zero,
    D_coord_t, D_coord_c, D_coord_d, D_coord_a, sigma]
  constructor
  · ring
  constructor <;> ring

public theorem stationaryCoordinates_of_const (k : Constants ℂ) (hdl : k.dl ≠ 0) (I : Ideal ChartRing)
    [hI : I.IsPrime] (hD : IsDStable k I) (b : Bool)
    (h : ConstMod I (if b then coord .a + algebraMap ℂ ChartRing k.dl * coord .t else coord .a)) :
    StationaryCoordinates k I b := by
  let F := FunctionField I
  let π := toFF I
  let ι := algebraMap ℂ F
  let : CharZero F := charZero_of_injective_algebraMap ι.injective
  have hc (a : ℂ) : π (algebraMap ℂ ChartRing a) = ι a := rfl
  have unit (i : Fin 3) : π (coord (position i)) ≠ 0 := by
    have e := congrArg π (Cert.coord_mul_inv i)
    rw [map_mul, map_one] at e
    exact left_ne_zero_of_mul (e ▸ one_ne_zero)
  have nonzero (i : Fin 3) : π (coord .t * coord (position i)) ≠ 0 := by
    rw [map_mul]
    exact mul_ne_zero (unit 0) (unit i)
  have dn : ι (2 * k.dl) ≠ 0 := (map_ne_zero ι).mpr (mul_ne_zero (by norm_num) hdl)
  obtain ⟨δ, hδ, _⟩ := PlaceInduced.proof k I hI hD F
  have dz {f : ChartRing} {a : ℂ} (hf : π f = ι a) : π (D k f) = 0 := by
    have e : δ (π f) = π (D k f) := hδ _
    rw [hf, Derivation.map_algebraMap] at e
    exact e.symm
  have vel {s j v : ChartRing} {A C : ℂ} (ha : π s = ι A) (hc' : π (coord .t * j) = ι C)
      (hn : π (coord .t * j) ≠ 0)
      (eq : D k (coord .t * j) = (coord .t * j) * (v - 2*s + 4*j)) :
      π v = 2 * ι A - 4 * π j := by
    have hp := dz hc'
    rw [eq, map_mul, mul_eq_zero] at hp
    have hr := hp.resolve_left hn
    rw [map_add, map_sub, map_mul, map_mul, map_ofNat, map_ofNat, ha] at hr
    linear_combination hr
  obtain ⟨A, hA⟩ := h
  have e := (toExt_eq_zero_iff I F _).mpr hA
  rw [map_sub, toExt_const, sub_eq_zero] at e
  cases b with
  | false =>
    have ha : π (coord .a) = ι A := e
    have he := dz ha
    rw [D_coord_a, map_sub, map_sub, map_pow, map_mul, map_mul, map_mul, map_ofNat, hc, hc, ha] at he
    let C := (k.hF - A^2) / (2*k.dl)
    have hp : π (coord .t * coord .c) = ι C := by
      rw [map_mul, show ι C = _ from map_div₀ ι _ _]
      apply (eq_div_iff dn).mpr
      rw [map_sub, map_pow, map_mul ι (2 : ℂ) k.dl, map_ofNat]
      linear_combination -he
    have hn : π (coord .t * coord .c) ≠ 0 := nonzero 1
    exact ⟨A, C, fun hz => hn (hp.trans (hz ▸ map_zero ι)), ha, hp, vel ha hp hn (product_derivatives k).1⟩
  | true =>
    let slope := coord .a + algebraMap ℂ ChartRing k.dl * coord .t
    have ha : π slope = ι A := e
    have he := dz ha
    change π (D k (coord .a + algebraMap ℂ ChartRing k.dl * coord .t)) = 0 at he
    rw [(product_derivatives k).2.2, map_add, map_sub, map_pow, map_mul, map_mul, map_ofNat, hc, hc] at he
    change ι k.hF - π slope ^ 2 + 2 * ι k.dl * π (coord .t * coord .d) = 0 at he
    rw [ha] at he
    let C := (A^2 - k.hF) / (2*k.dl)
    have hp : π (coord .t * coord .d) = ι C := by
      rw [show ι C = _ from map_div₀ ι _ _]
      apply (eq_div_iff dn).mpr
      rw [map_sub, map_pow, map_mul ι (2 : ℂ) k.dl, map_ofNat]
      linear_combination he
    have hn : π (coord .t * coord .d) ≠ 0 := nonzero 2
    exact ⟨A, C, fun hz => hn (hp.trans (hz ▸ map_zero ι)), ha, hp, vel ha hp hn (product_derivatives k).2.1⟩

end QS.TStar
