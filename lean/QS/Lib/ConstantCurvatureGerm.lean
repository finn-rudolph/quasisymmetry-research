module

public import QS.Lib.ConstantCurvaturePoleTests
public import QS.Lib.LaurentPrimitive
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The Bishop and Euler alphabets in a Laurent-series solution. -/

@[expose] public section
namespace QS.TStar.FixedCurvature.Pole
open ChartCalc LaurentSeries HahnSeries LaurentBoundary
noncomputable section

abbrev Series := LaurentSeries ℂ
local instance : CharZero Series := charZero_of_injective_ringHom (C : ℂ →+* Series).injective

structure Germ where
  tau : ℂ
  dl : ℂ
  profile : ℕ → ℂ
  speed : Series
  x : Series
  c : Series
  d : Series

namespace Germ
variable (g : Germ)
def time := scaledDerivative g.speed
def theta := scaledDerivative (g.x / derivative ℂ g.x)
def a : Series := g.x - C g.dl * C g.tau / 2
def sig : Series := C g.dl * C g.tau + 2*(g.c-g.d)
def dx : Series := C (g.profile 0) - g.a^2 - 2*C g.dl*C g.tau*g.c
def primary (left : Bool) := if left then g.c else g.d

def jet (bar : Bool) : ℕ → Series
  | 0 => if bar then (C g.tau)⁻¹ * g.d else C g.tau * g.c
  | j+1 =>
    let q := jet bar j
    if bar then g.time q + g.sig*q else g.time q - g.sig*q

def raw : ℕ → Series
  | 0 => C Complex.I | 1 => 1 | 2 => (C g.tau)⁻¹ | 3 => 1
  | 4 => C g.tau | 5 => g.a | 6 => g.a * (C g.tau)⁻¹ + C g.dl
  | n+7 => if n<13 then C (g.profile n) else g.jet ((n-13)%2 != 0) ((n-13)/2)

structure Solves : Prop where
  dt : g.tau ≠ 0
  dc : g.c ≠ 0
  dd : g.d ≠ 0
  sum : g.c + g.d = g.x
  flow : g.time g.x = g.dx
  rows : ∀ r, Cert.eval g.raw (table r) = 0

def vars (left : Bool) (i : ℕ) : Series :=
  if i = 0 then g.x else if i=1 then C g.tau else if i=2 then C g.dl else if i=3 then C Complex.I
  else if i<17 then C (g.profile (i-4)) else g.theta^[i-17] (g.primary left)

def testVars (s : Test) (left : Bool) (i : ℕ) : Series :=
  if s.partialJets && 24 ≤ i then g.jet ((i-24)%2 != 0) ((i-24)/2) else g.vars left i

theorem theta_apply (f : Series) : g.theta f = g.x / derivative ℂ g.x * derivative ℂ f := rfl
theorem time_apply (f : Series) : g.time f = g.speed * derivative ℂ f := rfl

theorem derivative_const (b : ℂ) : derivative ℂ (C b) = 0 := by
  ext i
  simp only [derivative_coeff, HahnSeries.coeff_zero, C_apply, coeff_single]
  split_ifs <;> simp_all

theorem theta_vars (left : Bool) (hd : derivative ℂ g.x ≠ 0) (i : ℕ) :
    (thetaLetter i).value (g.vars left) = g.theta (g.vars left i) := by
  by_cases hz : i=0
  · subst i
    simpa [thetaLetter,X,Expr.value,vars,theta_apply] using (div_mul_cancel₀ g.x hd).symm
  by_cases hi : 17 ≤ i
  · simp only [thetaLetter,if_neg hz,if_pos hi,Expr.value,vars,
      if_neg (by omega : i+1 ≠ 0),if_neg (by omega : i+1 ≠ 1),if_neg (by omega : i+1 ≠ 2),
      if_neg (by omega : i+1 ≠ 3),if_neg (by omega : ¬i+1 < 17),
      if_neg (by omega : i ≠ 1),if_neg (by omega : i ≠ 2),if_neg (by omega : i ≠ 3),if_neg (by omega : ¬i<17)]
    rw [show i+1-17=i-17+1 by omega, Function.iterate_succ_apply']
  · have hc : ∃ b, g.vars left i = C b := by
      simp [vars,hz,show i<17 by omega]
      split_ifs <;> exact ⟨_,rfl⟩
    obtain ⟨b,hb⟩ := hc
    simp [thetaLetter,hz,hi,hb,Expr.value,theta_apply,derivative_const]

theorem base_values (h : g.Solves) (left : Bool) :
    (Pole.c left).value (g.vars left) = g.c ∧ (Pole.d left).value (g.vars left) = g.d ∧
    Pole.a.value (g.vars left) = g.a ∧ (Pole.sig left).value (g.vars left) = g.sig ∧
    (Pole.dx left).value (g.vars left) = g.dx := by
  have hc : (Pole.c left).value (g.vars left) = g.c := by
    cases left <;> simp [Pole.c,Y,X,sub,Expr.value,vars,primary,← h.sum]
  have hd : (Pole.d left).value (g.vars left) = g.d := by
    cases left <;> simp [Pole.d,Y,X,sub,Expr.value,vars,primary,← h.sum]
  have ha : Pole.a.value (g.vars left) = g.a := by
    simp [Pole.a,a,sub,times,X,T,Pole.dl,Expr.value,vars]; ring
  refine ⟨hc,hd,ha,?_,?_⟩
  · simp only [Pole.sig,sig,sub,times,Expr.value,hc,hd]; norm_num [T,Pole.dl,Expr.value,vars,sub_eq_add_neg]
  · simp only [Pole.dx,dx,sub,times,Expr.value,hc,ha]; change C (g.profile 0) + -g.a^2 + -((↑(2 : ℚ) : Series) * (C g.dl * C g.tau * g.c)) = _
    norm_num only [Rat.cast_ofNat]; ring

theorem delta_value (h : g.Solves) (left : Bool) (hx : g.x ≠ 0)
    (hd : derivative ℂ g.x ≠ 0) (e : Expr) :
    (delta left e).value (g.vars left) = g.time (e.value (g.vars left)) := by
  simp only [delta,Expr.value,(g.base_values h left).2.2.2.2,Expr.diff_value _ _ _ (g.theta_vars left hd)]
  rw [← h.flow]
  change (g.speed * derivative ℂ g.x * g.x⁻¹) * (g.x / derivative ℂ g.x * _) = _
  rw [time_apply]
  field_simp
  rfl

theorem bishop_value (h : g.Solves) (left bar : Bool) (hx : g.x ≠ 0) (hd : derivative ℂ g.x ≠ 0)
    (j : ℕ) : (bishop left bar j).value (g.vars left) = g.jet bar j := by
  obtain ⟨hc,hd',_,hs,_⟩ := g.base_values h left
  induction j with
  | zero => cases bar <;> simp [bishop,jet,Expr.value,hc,hd',T,vars]
  | succ j ih => cases bar <;> simp [bishop,jet,sub,Expr.value,g.delta_value h left hx hd,ih,hs,sub_eq_add_neg]

theorem letter_value (h : g.Solves) (left : Bool) (hx : g.x ≠ 0) (hd : derivative ℂ g.x ≠ 0)
    (i : ℕ) : (letter left i).value (g.vars left) = g.raw i := by
  obtain ⟨_,_,ha,_,_⟩ := g.base_values h left
  match i with
  | 0 | 1 | 2 | 3 | 4 | 5 | 6 => simp [letter,raw,T,Pole.dl,Expr.value,vars,ha]
  | n+7 =>
    by_cases hn : n < 13
    · simp [letter,raw,hn,Expr.value,vars,show n+4 < 17 by omega]
    · simp [letter,raw,hn,g.bishop_value h left _ hx hd]

theorem test_zero (h : g.Solves) (s : Test) (left : Bool) (hx : g.x ≠ 0)
    (hd : derivative ℂ g.x ≠ 0) : (s.expr left).value (g.testVars s left) = 0 := by
  have bound (r : Row) : (table r).all (fun t => t.2 < 256^32) = true := by
    cases r <;> decide +kernel
  by_cases hp : s.partialJets = true
  · have base (i : ℕ) (hi : i < 22) :
        (partialLetter left i).value (g.testVars s left) = g.raw i := by
      rw [← g.letter_value h left hx hd]
      cases left <;> interval_cases i <;> simp [partialLetter,letter,bishop,sub,Pole.c,Pole.d,Y,X,T,Pole.a,times,Pole.dl,
        Expr.value,testVars]
    have he (i : ℕ) : (partialLetter left i).value (g.testVars s left) = g.raw i := by
      by_cases hi : i < 22
      · exact base i hi
      · obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le (by omega : 22 ≤ i)
        rw [show 22+j= (15+j)+7 by omega]
        simp [partialLetter,Expr.value,testVars,hp,raw,show ¬15+j<13 by omega,
          show 22 ≤ 15+j+7 by omega,show 24 ≤ 15+j+7+4 by omega,
          show 15+j+7+4-24=15+j-13 by omega]
    simp [Test.expr,hp,Expr.raw_value _ _ _ _ _ (bound _),he,h.rows]
  · have hv : g.testVars s left = g.vars left := by funext i; simp [testVars,hp]
    simp [Test.expr,hp,equation,hv,Expr.raw_value _ _ _ _ _ (bound _),g.letter_value h left hx hd,h.rows]

end Germ
end
end QS.TStar.FixedCurvature.Pole
