module

public import QS.Lib.FrenetExpansion
public import QS.Proofs.RegularChart
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.IntervalCases

public section
namespace QS.TStar.Frenet.Expansion
open Cert Cert.Place Cert.ChartRowCert RegularChartPoint

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

@[expose] noncomputable def coords (p : RegularChartPoint k δ ν) : ℕ → F
  | 0 => p.t
  | 1 => p.z
  | 2 => p.x
  | 3 => p.l
  | 4 => (δ p.z / p.z)
  | 5 => (algebraMap ℂ F k.hF)
  | 6 => p.beta
  | 7 => (δ^[1] p.l)
  | 8 => (δ^[1] (δ p.z / p.z))
  | 9 => (δ^[2] p.l)
  | 10 => (δ^[2] (δ p.z / p.z))
  | 11 => (δ^[3] p.l)
  | 12 => (δ^[3] (δ p.z / p.z))
  | 13 => (δ^[4] p.l)
  | 14 => (δ^[4] (δ p.z / p.z))
  | 15 => (δ^[5] p.l)
  | 16 => (δ^[5] (δ p.z / p.z))
  | 17 => (δ^[6] p.l)
  | 18 => (δ^[6] (δ p.z / p.z))
  | 19 => (algebraMap ℂ F k.hFF)
  | 20 => (algebraMap ℂ F k.hFFF)
  | 21 => (algebraMap ℂ F k.hFFFF)
  | 22 => (algebraMap ℂ F k.omF)
  | 23 => (algebraMap ℂ F k.omG)
  | 24 => (algebraMap ℂ F k.lFF)
  | 25 => (algebraMap ℂ F k.lFG)
  | 26 => (algebraMap ℂ F k.lGG)
  | 27 => (algebraMap ℂ F k.mFFF)
  | 28 => (algebraMap ℂ F k.mFFG)
  | 29 => (algebraMap ℂ F k.mFGG)
  | 30 => (algebraMap ℂ F k.mGGG)
  | _ => 0

private theorem letterMon0 (x : ℕ → F) : mono x 0 = 1 := by
  rw [mono_eq_prod_of_lt x (N := 0) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit] <;> ring

private theorem letterMon1 (x : ℕ → F) : mono x 1 = x 0 := mono_unit x 0

private theorem letterMon256 (x : ℕ → F) : mono x 256 = x 1 := mono_unit x 1

private theorem letterMon65536 (x : ℕ → F) : mono x 65536 = x 2 := mono_unit x 2

private theorem letterMon131072 (x : ℕ → F) : mono x 131072 = x 2^2 := by
  rw [mono_eq_prod_of_lt x (N := 3) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit] <;> ring

private theorem letterMon16777216 (x : ℕ → F) : mono x 16777216 = x 3 := mono_unit x 3

private theorem letterMon16777217 (x : ℕ → F) : mono x 16777217 = x 0 * x 3 := by
  rw [mono_eq_prod_of_lt x (N := 4) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit] <;> ring

private theorem letterMon4294967552 (x : ℕ → F) : mono x 4294967552 = x 1 * x 4 := by
  rw [mono_eq_prod_of_lt x (N := 5) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit] <;> ring

private theorem letterMon1099511627776 (x : ℕ → F) : mono x 1099511627776 = x 5 := mono_unit x 5

private theorem letterMon281474976710657 (x : ℕ → F) : mono x 281474976710657 = x 0 * x 6 := by
  rw [mono_eq_prod_of_lt x (N := 7) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit] <;> ring

private theorem letterMon281474976710913 (x : ℕ → F) : mono x 281474976710913 = x 0 * x 1 * x 6 := by
  rw [mono_eq_prod_of_lt x (N := 7) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit] <;> ring

private theorem letterMon72057594037927936 (x : ℕ → F) : mono x 72057594037927936 = x 7 := mono_unit x 7

private theorem letterMon18446744073709551616 (x : ℕ → F) : mono x 18446744073709551616 = x 8 := mono_unit x 8

private theorem letterMon4722366482869645213696 (x : ℕ → F) : mono x 4722366482869645213696 = x 9 := mono_unit x 9

private theorem letterMon1208925819614629174706176 (x : ℕ → F) : mono x 1208925819614629174706176 = x 10 := mono_unit x 10

private theorem letterMon309485009821345068724781056 (x : ℕ → F) : mono x 309485009821345068724781056 = x 11 := mono_unit x 11

private theorem letterMon79228162514264337593543950336 (x : ℕ → F) : mono x 79228162514264337593543950336 = x 12 := mono_unit x 12

private theorem letterMon20282409603651670423947251286016 (x : ℕ → F) : mono x 20282409603651670423947251286016 = x 13 := mono_unit x 13

private theorem letterMon5192296858534827628530496329220096 (x : ℕ → F) : mono x 5192296858534827628530496329220096 = x 14 := mono_unit x 14

private theorem letterMon1329227995784915872903807060280344576 (x : ℕ → F) : mono x 1329227995784915872903807060280344576 = x 15 := mono_unit x 15

private theorem letterMon340282366920938463463374607431768211456 (x : ℕ → F) : mono x 340282366920938463463374607431768211456 = x 16 := mono_unit x 16

private theorem letterMon87112285931760246646623899502532662132736 (x : ℕ → F) : mono x 87112285931760246646623899502532662132736 = x 17 := mono_unit x 17

private theorem letterMon22300745198530623141535718272648361505980416 (x : ℕ → F) : mono x 22300745198530623141535718272648361505980416 = x 18 := mono_unit x 18

private theorem cast_minus_one : ((Int.negSucc 0 : ℤ) : F) = -1 := by change ((-1 : ℤ) : F) = -1; simp
private theorem cast_plus_one : ((Int.ofNat 1 : ℤ) : F) = 1 := Int.cast_one
private theorem cast_two : ((Int.ofNat 2 : ℤ) : F) = 2 := Int.cast_ofNat 2

theorem dt (p : RegularChartPoint k δ ν) : δ p.t = -p.l*p.t := by
  rw [p.l_eq_log]; field_simp [p.t_ne]

theorem motion_all (p : RegularChartPoint k δ ν) : Motion δ (coords p) := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  constructor
  · intro j hj
    change 31 ≤ j at hj
    obtain ⟨n,rfl⟩ := Nat.exists_eq_add_of_le hj
    rw [show coords p (31+n) = 0 from by rw [Nat.add_comm]; rfl,map_zero]
  · intro j u hj
    have hj' : j < 31 := (List.getElem?_eq_some_iff.mp hj).choose
    interval_cases j
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ p.t = (⟨[(Int.negSucc (nat_lit 0), nat_lit 16777217)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon16777217,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      rw [dt]; ring
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ p.z = (⟨[(Int.ofNat (nat_lit 1), nat_lit 4294967552)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon4294967552,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      by_cases hz : p.z = 0
      · rw [hz,map_zero]; simp
      · field_simp [hz]
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ p.x = (⟨[(Int.negSucc (nat_lit 0), nat_lit 131072),
    (Int.ofNat (nat_lit 1), nat_lit 1099511627776),
    (Int.ofNat (nat_lit 1), nat_lit 281474976710913)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon281474976710913,letterMon131072,letterMon1099511627776,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      rw [p.dx]; ring
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ p.l = (⟨[(Int.ofNat (nat_lit 1), nat_lit 72057594037927936)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon72057594037927936,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      simp [Function.iterate_succ_apply']
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (δ p.z / p.z) = (⟨[(Int.ofNat (nat_lit 1), nat_lit 18446744073709551616)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon18446744073709551616,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      simp [Function.iterate_succ_apply']
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (algebraMap ℂ F k.hF) = (⟨[],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,eval_nil,zero_div]; exact δ.map_algebraMap _
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ p.beta = (⟨[],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,eval_nil,zero_div]; exact δ.map_algebraMap _
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (δ^[1] p.l) = (⟨[(Int.ofNat (nat_lit 1), nat_lit 4722366482869645213696)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon4722366482869645213696,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      simp [Function.iterate_succ_apply']
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (δ^[1] (δ p.z / p.z)) = (⟨[(Int.ofNat (nat_lit 1), nat_lit 1208925819614629174706176)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon1208925819614629174706176,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      simp [Function.iterate_succ_apply']
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (δ^[2] p.l) = (⟨[(Int.ofNat (nat_lit 1), nat_lit 309485009821345068724781056)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon309485009821345068724781056,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      simp [Function.iterate_succ_apply']
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (δ^[2] (δ p.z / p.z)) = (⟨[(Int.ofNat (nat_lit 1), nat_lit 79228162514264337593543950336)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon79228162514264337593543950336,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      simp [Function.iterate_succ_apply']
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (δ^[3] p.l) = (⟨[(Int.ofNat (nat_lit 1), nat_lit 20282409603651670423947251286016)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon20282409603651670423947251286016,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      simp [Function.iterate_succ_apply']
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (δ^[3] (δ p.z / p.z)) = (⟨[(Int.ofNat (nat_lit 1), nat_lit 5192296858534827628530496329220096)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon5192296858534827628530496329220096,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      simp [Function.iterate_succ_apply']
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (δ^[4] p.l) = (⟨[(Int.ofNat (nat_lit 1), nat_lit 1329227995784915872903807060280344576)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon1329227995784915872903807060280344576,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      simp [Function.iterate_succ_apply']
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (δ^[4] (δ p.z / p.z)) = (⟨[(Int.ofNat (nat_lit 1), nat_lit 340282366920938463463374607431768211456)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon340282366920938463463374607431768211456,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      simp [Function.iterate_succ_apply']
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (δ^[5] p.l) = (⟨[(Int.ofNat (nat_lit 1), nat_lit 87112285931760246646623899502532662132736)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon87112285931760246646623899502532662132736,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      simp [Function.iterate_succ_apply']
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (δ^[5] (δ p.z / p.z)) = (⟨[(Int.ofNat (nat_lit 1), nat_lit 22300745198530623141535718272648361505980416)],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,Nat.cast_one,div_one,eval_cons,eval_nil,letterMon22300745198530623141535718272648361505980416,coords,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,Int.cast_natCast,Int.cast_ofNat,one_mul,neg_one_mul,add_zero]
      simp [Function.iterate_succ_apply']
    · change some none = some (some u) at hj
      cases Option.some.inj hj
    · change some none = some (some u) at hj
      cases Option.some.inj hj
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (algebraMap ℂ F k.hFF) = (⟨[],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,eval_nil,zero_div]; exact δ.map_algebraMap _
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (algebraMap ℂ F k.hFFF) = (⟨[],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,eval_nil,zero_div]; exact δ.map_algebraMap _
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (algebraMap ℂ F k.hFFFF) = (⟨[],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,eval_nil,zero_div]; exact δ.map_algebraMap _
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (algebraMap ℂ F k.omF) = (⟨[],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,eval_nil,zero_div]; exact δ.map_algebraMap _
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (algebraMap ℂ F k.omG) = (⟨[],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,eval_nil,zero_div]; exact δ.map_algebraMap _
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (algebraMap ℂ F k.lFF) = (⟨[],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,eval_nil,zero_div]; exact δ.map_algebraMap _
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (algebraMap ℂ F k.lFG) = (⟨[],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,eval_nil,zero_div]; exact δ.map_algebraMap _
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (algebraMap ℂ F k.lGG) = (⟨[],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,eval_nil,zero_div]; exact δ.map_algebraMap _
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (algebraMap ℂ F k.mFFF) = (⟨[],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,eval_nil,zero_div]; exact δ.map_algebraMap _
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (algebraMap ℂ F k.mFFG) = (⟨[],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,eval_nil,zero_div]; exact δ.map_algebraMap _
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (algebraMap ℂ F k.mFGG) = (⟨[],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,eval_nil,zero_div]; exact δ.map_algebraMap _
    · obtain rfl : u = _ := (Option.some.inj (Option.some.inj hj)).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      change δ (algebraMap ℂ F k.mGGG) = (⟨[],1⟩ : Cert.Place.Poly).value (coords p)
      simp only [Cert.Place.Poly.value,eval_nil,zero_div]; exact δ.map_algebraMap _

private theorem sigma_value (p : RegularChartPoint k δ ν) :
    eval (coords p) spinShift = p.point (sigma k) := by
  simp only [spinShift,eval_cons,eval_nil,letterMon256,letterMon281474976710657,coords,
    cast_minus_one,cast_plus_one,cast_two,Int.cast_one,Int.cast_neg,one_mul,neg_one_mul,add_zero]
  rw [z,spin_eq,map_sub,map_mul,AlgHom.commutes]
  simp only [beta,map_neg,t]
  ring

theorem true_jet_all (p : RegularChartPoint k δ ν) (b : Bool) (n : ℕ) (hn : n ≤ 6) :
    eval (coords p) (jet b n) = 4*p.point (if b then twistD k n else twistC k n) := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  induction n with
  | zero =>
    cases b <;> simp only [jet,cJet,dJet,c0,d0,c0_0,d0_0,List.flatten_cons,List.flatten_nil,
      List.append_nil,eval_cons,eval_nil,letterMon131072,letterMon65536,letterMon256,letterMon16777216,
      letterMon281474976710657,coords,ite_true,ite_false,Bool.false_eq_true,twistC,twistD,
      Int.cast_ofNat,Int.cast_neg,cast_minus_one,cast_plus_one,cast_two,Int.cast_one,one_mul,neg_one_mul,add_zero] <;>
      rw [p.l_eq_sum,p.z_eq_diff] <;> change _ = 4*_ <;> dsimp only [c,d] <;> ring
  | succ n ih =>
    rw [jet_step δ _ (motion_all p) b n (by omega),ih (by omega),sigma_value]
    have h4 : δ (4:F) = 0 := by simpa only [Nat.cast_ofNat] using δ.map_natCast 4
    cases b <;>
      simp [twistC,twistD,δ.leibniz,h4,p.deriv,smul_eq_mul] <;> ring


private theorem c_shift (x : ℕ → F) (j : ℕ) (hj : j < 7) :
    eval x (shiftP 1 1 (cJet j)) = x 0 * eval x (cJet j) := by
  have hc : noCarry (orAll ([(1,1)] : CPoly)) (orAll (cJet j)) = true := by
    interval_cases j <;> decide +kernel
  rw [eval_shift_checked _ _ _ hc,show mono x 1 = x 0 from mono_unit x 0]

theorem image_eq_all (p : RegularChartPoint k δ ν) (i : ℕ) (hi : i < 34) :
    eval (coords p) (image i) = (den i : F)*p.t^(off i)*letters k p.point 1 1 i := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  by_cases h : i < 20
  · interval_cases i
    · simp [image,den,off,letters,eval_addP,coords,Branch.one,eval_cons,mono_zero,letterMon281474976710657,eval_nil]
    · simp [image,den,off,letters,eval_addP,coords,Branch.one,eval_cons,mono_zero,letterMon281474976710657,eval_nil]
    · change eval _ Branch.one = ((1:ℕ):F)*p.t^1*(p.t*1)⁻¹
      simp [Branch.one,eval_cons,mono_zero,p.t_ne]
    · simp [image,den,off,letters,eval_addP,coords,Branch.one,eval_cons,mono_zero,letterMon281474976710657,eval_nil]
    · simp [image,den,off,letters,eval_addP,coords,Branch.one,eval_cons,mono_zero,letterMon281474976710657,eval_nil]
    · change eval _ (addP (Branch.coord 2) [(1,281474976710657)]) = ((1:ℕ):F)*p.t^0*(p.point (coord .a)*1)
      simp [eval_addP,eval_cons,letterMon281474976710657,coords,RegularChartPoint.x,xMean,beta,RegularChartPoint.t,AlgHom.commutes]; ring
    · change eval _ (addP (Branch.coord 2) [(-1,281474976710657)]) = ((1:ℕ):F)*p.t^1*((p.point (coord .a)/p.t+algebraMap ℂ F k.dl)/1)
      simp [eval_addP,eval_cons,letterMon281474976710657,coords,RegularChartPoint.x,xMean,beta,map_div₀]
      field_simp [p.t_ne] <;> (try dsimp only [t]) <;> simp only [map_ofNat] <;> ring
    all_goals
      change eval _ (Branch.coord _) = ((1:ℕ):F)*p.t^0*p.point (algebraMap ℂ ChartRing _)
      rw [Branch.eval_coord,AlgHom.commutes,Nat.cast_one,pow_zero,mul_one,one_mul]
      rfl
  · obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le (by omega : 20 ≤ i)
    have hj : j/2 < 7 := by omega
    rw [Nat.add_comm 20 j]
    by_cases parity : j%2 = 0
    · have hjt : (j+20)%2 = 0 := by omega
      have hJ := true_jet_all p false (j/2) (by omega)
      change eval _ (cJet (j/2)) = 4*p.point (twistC k (j/2)) at hJ
      have him : image (j+20) = shiftP 1 1 (cJet (j/2)) := by
        change (if j+12 < 12 then _ else _) = _
        simp [parity]
      rw [him,c_shift _ _ hj,hJ]
      simp [den,off,letters,parity,hjt,coords,t] <;> ring
    · have hjt : (j+20)%2 = 1 := by omega
      have hJ := true_jet_all p true (j/2) (by omega)
      change eval _ (dJet (j/2)) = 4*p.point (twistD k (j/2)) at hJ
      have him : image (j+20) = dJet (j/2) := by
        change (if j+12 < 12 then _ else _) = _
        simp [parity]
      rw [him,hJ]
      simp [den,off,letters,parity,hjt,t]
      field_simp [p.t_ne]

theorem motion (p : RegularChartPoint k δ ν) (_hz : p.z ≠ 0) : Motion δ (coords p) :=
  motion_all p

theorem true_jet (p : RegularChartPoint k δ ν) (_hz : p.z ≠ 0) (b : Bool) (n : ℕ) (hn : n ≤ 6) :
    eval (coords p) (jet b n) = 4*p.point (if b then twistD k n else twistC k n) :=
  true_jet_all p b n hn

theorem image_eq (p : RegularChartPoint k δ ν) (_hz : p.z ≠ 0) (i : ℕ) (hi : i < 34) :
    eval (coords p) (image i) = (den i : F)*p.t^(off i)*letters k p.point 1 1 i :=
  image_eq_all p i hi

theorem higher_integral (p : RegularChartPoint k δ ν) (hx : 0 ≤ ν p.x) (i : ℕ) :
    0 ≤ ν (coords p (i+2)) := by
  have iter (f : F) (hf : 0 ≤ ν f) (j : ℕ) : 0 ≤ ν (δ^[j] f) := by
    induction j with
    | zero => exact hf
    | succ j ih => rw [Function.iterate_succ_apply']; exact p.regular.1 _ ih
  have hP := regular_log_derivative p.place δ p.regular p.z
  by_cases hi : i < 29
  · interval_cases i <;> first
      | exact hx
      | exact p.l_bounded
      | exact hP
      | exact place_const_nonneg p.place _
      | exact iter _ p.l_bounded _
      | exact iter _ hP _
  · obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le (by omega : 29 ≤ i)
    rw [Nat.add_comm 29 j]
    change 0 ≤ ν 0
    simp

end QS.TStar.Frenet.Expansion
