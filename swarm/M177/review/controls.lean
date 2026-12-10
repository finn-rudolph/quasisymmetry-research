module

import QS.Data.CertElimC8
import QS.Data.CertElimX73
import QS.Data.CertDetC6

/-! M177 referee: which sub-check makes each control of kinds 7a, 7b, 8b fail (not a certificate).
`rangeOK` is the first conjunct of `resAtVals` (the range check), copied; the other conjuncts are `gcd(F, M) = 1`
(F depends only on f, g, M, which the controls share with the accepted data) and `V ≡ κR(w) F`. -/

open QS.Cert QS.Cert.ModArith

noncomputable section

def rangeOK (c : ResCert) (w : List ℕ) : Bool :=
  let M := Nat.sub (Nat.pow 2 c.K) 1
  let fw := evalAllAt w c.f
  let gw := evalAllAt w c.g
  let Rw := Int.mul c.content (elimAt w c.elim)
  let m := Nat.sub (lenL fw) 1
  let n := Nat.sub (lenL gw) 1
  Nat.blt (Nat.add (Nat.mul (fact (Nat.add m n)) (Nat.pow (maxN (maxAbsL fw) (maxAbsL gw)) (Nat.add m n)))
      (absZ Rw)) M

def detRangeOK (c : DetCert) : Bool :=
  let N := lenL c.mat
  Nat.blt (Nat.add (Nat.mul (fact N)
      (Nat.pow (List.rec (motive := fun _ => ℕ) 0 (fun row _ r => maxN (maxAbsL row) r) c.mat) N))
      (absZ c.det)) (Nat.sub (Nat.pow 2 c.K) 1)

end

-- 7a, C8: the control passes the head and the range check at every point, and fails at every point.
example : resHead Data.C8.res135_control = true := by decide +kernel
example : (resPoints Data.C8.res135_control).all (rangeOK Data.C8.res135_control) = true := by decide +kernel
example : (resPoints Data.C8.res135_control).all (fun w => !(resAt Data.C8.res135_control w)) = true := by
  decide +kernel
example : (resPoints Data.C8.res135_control).length = 25 := by decide +kernel
-- 7a, X73 (r = 0): the same.
example : resHead Data.X73.resConst_control = true := by decide +kernel
example : resPoints Data.X73.resConst_control = [[]] := by decide +kernel
example : rangeOK Data.X73.resConst_control [] = true := by decide +kernel
example : resAt Data.X73.resConst_control [] = false := by decide +kernel
-- 7b, coefficient control: the product P2 = G2 S2 fails; the mod-p coprimality of S1, S2 alone passes.
example : elimEqList Data.C8.gcd_control_coef.P2
    (mulZL Data.C8.gcd_control_coef.G2 Data.C8.gcd_control_coef.S2) = false := by decide +kernel
example : elimEqList Data.C8.gcd_control_coef.P1
    (mulZL Data.C8.gcd_control_coef.G1 Data.C8.gcd_control_coef.S1) = true := by decide +kernel
example : (let c := Data.C8.gcd_control_coef
    gcdLoop c.p (Nat.add (Nat.mul 2 (Nat.add (lenL c.S1) (lenL c.S2))) 2) (lenL c.S2) (lenL c.S1)
      (revAcc [] (modL c.p c.S2)) (revAcc [] (modL c.p c.S1))) = true := by decide +kernel
-- 7b, pair control: products and guard pass; the mod-p coprimality fails.
example : (let c := Data.C8.gcd_control_pair
    isPrimeTD c.p && elimEqList c.P1 (mulZL c.G1 c.S1) && elimEqList c.P2 (mulZL c.G2 c.S2) &&
      !(isNilL c.S1) && !(Nat.beq (modZ c.p (lastZ c.S1)) 0)) = true := by decide +kernel
example : (let c := Data.C8.gcd_control_pair
    gcdLoop c.p (Nat.add (Nat.mul 2 (Nat.add (lenL c.S1) (lenL c.S2))) 2) (lenL c.S2) (lenL c.S1)
      (revAcc [] (modL c.p c.S2)) (revAcc [] (modL c.p c.S1))) = false := by decide +kernel
-- 8b: the control passes the shape and range checks; the congruence fails.
example : detRangeOK Data.C6.c6_control = true := by decide +kernel
example : rowsLen 3 Data.C6.c6_control.mat = true := by decide +kernel
