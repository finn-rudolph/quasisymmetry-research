module

import QS.Defs.CertElim

open QS.Cert QS.Cert.ModArith

noncomputable section

def resLoop2 (M : ℕ) (fuel : ℕ) :
    ℕ → ℕ → List ℕ → List ℕ → ℕ → ℕ → Option (ℕ × ℕ) :=
  Nat.rec (motive := fun _ => ℕ → ℕ → List ℕ → List ℕ → ℕ → ℕ → Option (ℕ × ℕ))
    (fun _ _ _ _ _ _ => none)
    (fun _ r m n f g F C =>
      bif Nat.beq n 0 then some (F, Nat.mod (Nat.mul C (Nat.mod (Nat.pow (headN g) m) M)) M)
      else bif Nat.beq m 0 then some (F, Nat.mod (Nat.mul C (Nat.mod (Nat.pow (headN f) n) M)) M)
      else bif Nat.blt m n then r n m g f F (Nat.mod (Nat.mul C (negPow M (Nat.mul m n))) M)
      else bif Nat.beq (headN g) 0 then r m (Nat.sub n 1) f (tailN g) F (Nat.mod (Nat.mul C (headN f)) M)
      else forceN (headN g) (fun b => forceN (headN f) (fun a =>
             forceN (Nat.mod (Nat.mul F (Nat.mod (Nat.pow b n) M)) M) (fun F' =>
             forceN (Nat.mod (Nat.mul (Nat.mul C b) (negPow M n)) M) (fun C' =>
               r (Nat.sub m 1) n (combPad M b (Nat.sub M a) (tailN f) (tailN g)) g F' C'))))) fuel

def resAtVals2 (M : ℕ) (fw gw : List ℤ) (Rw : ℤ) : Bool :=
  forceN (Nat.sub (lenL fw) 1) fun m => forceN (Nat.sub (lenL gw) 1) fun n =>
  Nat.blt (Nat.add (Nat.mul (fact (Nat.add m n)) (Nat.pow (maxN (maxAbsL fw) (maxAbsL gw)) (Nat.add m n)))
      (absZ Rw)) M &&
    Option.rec (motive := fun _ => Bool) false
      (fun FV => Nat.beq (Nat.gcd FV.1 M) 1 && Nat.beq FV.2 (Nat.mod (Nat.mul (modZ M Rw) FV.1) M))
      (resLoop2 M (Nat.add (Nat.mul 3 (Nat.add m n)) 3) m n
        (revAcc [] (modL M fw)) (revAcc [] (modL M gw)) 1 1)

def resAt2 (c : ResCert) (w : List ℕ) : Bool :=
  resAtVals2 (Nat.sub (Nat.pow 2 c.K) 1) (evalAllAt w c.f) (evalAllAt w c.g) (Int.mul c.content (elimAt w c.elim))

def r0m1n1_ok : ResCert where
  r := 0
  f := [[(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 0)]]
  content := Int.negSucc (nat_lit 45)
  elim := [(Int.negSucc (nat_lit 0), [])]
  K := 31

def r0m1n1_neg : ResCert where
  r := 0
  f := [[(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 0)]]
  content := Int.ofNat (nat_lit 46)
  elim := [(Int.negSucc (nat_lit 0), [])]
  K := 31

def r0m1n1_pert : ResCert where
  r := 0
  f := [[(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 0)]]
  content := Int.negSucc (nat_lit 45)
  elim := [(Int.ofNat (nat_lit 0), [])]
  K := 31

def r0m1n3_ok : ResCert where
  r := 0
  f := [[], [(Int.ofNat (nat_lit 2), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)]]
  content := Int.negSucc (nat_lit 39)
  elim := [(Int.negSucc (nat_lit 0), [])]
  K := 31

def r0m1n3_neg : ResCert where
  r := 0
  f := [[], [(Int.ofNat (nat_lit 2), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)]]
  content := Int.ofNat (nat_lit 40)
  elim := [(Int.negSucc (nat_lit 0), [])]
  K := 31

def r0m1n3_pert : ResCert where
  r := 0
  f := [[], [(Int.ofNat (nat_lit 2), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)]]
  content := Int.negSucc (nat_lit 39)
  elim := [(Int.ofNat (nat_lit 0), [])]
  K := 31

def r0m3n1_ok : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 0)]]
  content := Int.ofNat (nat_lit 842)
  elim := [(Int.negSucc (nat_lit 0), [])]
  K := 31

def r0m3n1_neg : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 0)]]
  content := Int.negSucc (nat_lit 841)
  elim := [(Int.negSucc (nat_lit 0), [])]
  K := 31

def r0m3n1_pert : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 0)]]
  content := Int.ofNat (nat_lit 842)
  elim := [(Int.ofNat (nat_lit 0), [])]
  K := 31

def r0m3n3_ok : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 0)]]
  content := Int.negSucc (nat_lit 62896)
  elim := [(Int.negSucc (nat_lit 0), [])]
  K := 31

def r0m3n3_neg : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 0)]]
  content := Int.ofNat (nat_lit 62897)
  elim := [(Int.negSucc (nat_lit 0), [])]
  K := 31

def r0m3n3_pert : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 0)]]
  content := Int.negSucc (nat_lit 62896)
  elim := [(Int.ofNat (nat_lit 0), [])]
  K := 31

def r0m2n3_ok : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 0)]]
  content := Int.negSucc (nat_lit 4050)
  elim := [(Int.negSucc (nat_lit 0), [])]
  K := 31

def r0m2n3_neg : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 0)]]
  content := Int.ofNat (nat_lit 4051)
  elim := [(Int.negSucc (nat_lit 0), [])]
  K := 31

def r0m2n3_pert : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 0)]]
  content := Int.negSucc (nat_lit 4050)
  elim := [(Int.ofNat (nat_lit 0), [])]
  K := 31

def r0m3n2_ok : ResCert where
  r := 0
  f := [[(Int.negSucc (nat_lit 1), nat_lit 0)], [], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)]]
  g := [[], [(Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)]]
  content := Int.ofNat (nat_lit 464)
  elim := [(Int.negSucc (nat_lit 0), [])]
  K := 31

def r0m3n2_neg : ResCert where
  r := 0
  f := [[(Int.negSucc (nat_lit 1), nat_lit 0)], [], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)]]
  g := [[], [(Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)]]
  content := Int.negSucc (nat_lit 463)
  elim := [(Int.negSucc (nat_lit 0), [])]
  K := 31

def r0m3n2_pert : ResCert where
  r := 0
  f := [[(Int.negSucc (nat_lit 1), nat_lit 0)], [], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)]]
  g := [[], [(Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)]]
  content := Int.ofNat (nat_lit 464)
  elim := [(Int.ofNat (nat_lit 0), [])]
  K := 31

def r0m0n3_ok : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 1), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 1), [])]
  K := 31

def r0m0n3_neg : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 1), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.ofNat (nat_lit 1), [])]
  K := 31

def r0m0n3_pert : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 1), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 2), [])]
  K := 31

def r0m3n0_ok : ResCert where
  r := 0
  f := [[(Int.negSucc (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)], [], [(Int.negSucc (nat_lit 1), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 5), nat_lit 0)]]
  content := Int.ofNat (nat_lit 216)
  elim := [(Int.negSucc (nat_lit 0), [])]
  K := 31

def r0m3n0_neg : ResCert where
  r := 0
  f := [[(Int.negSucc (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)], [], [(Int.negSucc (nat_lit 1), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 5), nat_lit 0)]]
  content := Int.negSucc (nat_lit 215)
  elim := [(Int.negSucc (nat_lit 0), [])]
  K := 31

def r0m3n0_pert : ResCert where
  r := 0
  f := [[(Int.negSucc (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)], [], [(Int.negSucc (nat_lit 1), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 5), nat_lit 0)]]
  content := Int.ofNat (nat_lit 216)
  elim := [(Int.ofNat (nat_lit 0), [])]
  K := 31

def r1m1n1_ok : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 6), nat_lit 2), (Int.negSucc (nat_lit 3), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 5), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 3), [nat_lit 4]), (Int.negSucc (nat_lit 16), [nat_lit 3]), (Int.negSucc (nat_lit 8), [nat_lit 2]), (Int.negSucc (nat_lit 12), [nat_lit 1]), (Int.negSucc (nat_lit 23), [nat_lit 0])]
  K := 31

def r1m1n1_neg : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 6), nat_lit 2), (Int.negSucc (nat_lit 3), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 5), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 0)]]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.ofNat (nat_lit 3), [nat_lit 4]), (Int.negSucc (nat_lit 16), [nat_lit 3]), (Int.negSucc (nat_lit 8), [nat_lit 2]), (Int.negSucc (nat_lit 12), [nat_lit 1]), (Int.negSucc (nat_lit 23), [nat_lit 0])]
  K := 31

def r1m1n1_pert : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 6), nat_lit 2), (Int.negSucc (nat_lit 3), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 5), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 4), [nat_lit 4]), (Int.negSucc (nat_lit 16), [nat_lit 3]), (Int.negSucc (nat_lit 8), [nat_lit 2]), (Int.negSucc (nat_lit 12), [nat_lit 1]), (Int.negSucc (nat_lit 23), [nat_lit 0])]
  K := 31

def r1m1n1_grid : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 6), nat_lit 2), (Int.negSucc (nat_lit 3), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 5), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 1), [nat_lit 5]), (Int.negSucc (nat_lit 11), [nat_lit 4]), (Int.ofNat (nat_lit 68), [nat_lit 3]), (Int.negSucc (nat_lit 233), [nat_lit 2]), (Int.ofNat (nat_lit 261), [nat_lit 1]), (Int.negSucc (nat_lit 143), [nat_lit 0])]
  K := 31

def r1m3n1_ok : ResCert where
  r := 1
  f := [[(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.ofNat (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1)], [(Int.ofNat (nat_lit 3), nat_lit 2), (Int.negSucc (nat_lit 3), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.negSucc (nat_lit 552), [nat_lit 8]), (Int.ofNat (nat_lit 2846), [nat_lit 7]), (Int.negSucc (nat_lit 2588), [nat_lit 6]), (Int.negSucc (nat_lit 3670), [nat_lit 5]), (Int.ofNat (nat_lit 4562), [nat_lit 4]), (Int.ofNat (nat_lit 880), [nat_lit 3]), (Int.negSucc (nat_lit 341), [nat_lit 2]), (Int.ofNat (nat_lit 68), [nat_lit 1]), (Int.ofNat (nat_lit 149), [nat_lit 0])]
  K := 61

def r1m3n1_neg : ResCert where
  r := 1
  f := [[(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.ofNat (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1)], [(Int.ofNat (nat_lit 3), nat_lit 2), (Int.negSucc (nat_lit 3), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)]]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.negSucc (nat_lit 552), [nat_lit 8]), (Int.ofNat (nat_lit 2846), [nat_lit 7]), (Int.negSucc (nat_lit 2588), [nat_lit 6]), (Int.negSucc (nat_lit 3670), [nat_lit 5]), (Int.ofNat (nat_lit 4562), [nat_lit 4]), (Int.ofNat (nat_lit 880), [nat_lit 3]), (Int.negSucc (nat_lit 341), [nat_lit 2]), (Int.ofNat (nat_lit 68), [nat_lit 1]), (Int.ofNat (nat_lit 149), [nat_lit 0])]
  K := 61

def r1m3n1_pert : ResCert where
  r := 1
  f := [[(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.ofNat (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1)], [(Int.ofNat (nat_lit 3), nat_lit 2), (Int.negSucc (nat_lit 3), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.negSucc (nat_lit 551), [nat_lit 8]), (Int.ofNat (nat_lit 2846), [nat_lit 7]), (Int.negSucc (nat_lit 2588), [nat_lit 6]), (Int.negSucc (nat_lit 3670), [nat_lit 5]), (Int.ofNat (nat_lit 4562), [nat_lit 4]), (Int.ofNat (nat_lit 880), [nat_lit 3]), (Int.negSucc (nat_lit 341), [nat_lit 2]), (Int.ofNat (nat_lit 68), [nat_lit 1]), (Int.ofNat (nat_lit 149), [nat_lit 0])]
  K := 61

def r1m3n1_xvar : ResCert where
  r := 1
  f := [[(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.ofNat (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1)], [(Int.ofNat (nat_lit 3), nat_lit 2), (Int.negSucc (nat_lit 3), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.negSucc (nat_lit 552), [nat_lit 8]), (Int.ofNat (nat_lit 2846), [nat_lit 7]), (Int.negSucc (nat_lit 2588), [nat_lit 6]), (Int.negSucc (nat_lit 3670), [nat_lit 5]), (Int.ofNat (nat_lit 4562), [nat_lit 4]), (Int.ofNat (nat_lit 880), [nat_lit 3]), (Int.negSucc (nat_lit 341), [nat_lit 2]), (Int.ofNat (nat_lit 68), [nat_lit 1]), (Int.ofNat (nat_lit 149), [nat_lit 0]), (Int.ofNat (nat_lit 5), [nat_lit 0, nat_lit 1])]
  K := 61

def r1m3n1_fvar : ResCert where
  r := 1
  f := [[(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 0), (Int.ofNat (nat_lit 1), nat_lit 256), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.ofNat (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1)], [(Int.ofNat (nat_lit 3), nat_lit 2), (Int.negSucc (nat_lit 3), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.negSucc (nat_lit 552), [nat_lit 8]), (Int.ofNat (nat_lit 2846), [nat_lit 7]), (Int.negSucc (nat_lit 2588), [nat_lit 6]), (Int.negSucc (nat_lit 3670), [nat_lit 5]), (Int.ofNat (nat_lit 4562), [nat_lit 4]), (Int.ofNat (nat_lit 880), [nat_lit 3]), (Int.negSucc (nat_lit 341), [nat_lit 2]), (Int.ofNat (nat_lit 68), [nat_lit 1]), (Int.ofNat (nat_lit 149), [nat_lit 0])]
  K := 61

def r1m1n3_ok : ResCert where
  r := 1
  f := [[(Int.negSucc (nat_lit 3), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 2), (Int.ofNat (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 1), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)]]
  content := Int.ofNat (nat_lit 8)
  elim := [(Int.ofNat (nat_lit 186), [nat_lit 8]), (Int.negSucc (nat_lit 303), [nat_lit 7]), (Int.negSucc (nat_lit 48), [nat_lit 6]), (Int.ofNat (nat_lit 993), [nat_lit 5]), (Int.negSucc (nat_lit 114), [nat_lit 4]), (Int.negSucc (nat_lit 1050), [nat_lit 3]), (Int.negSucc (nat_lit 28), [nat_lit 2]), (Int.ofNat (nat_lit 513), [nat_lit 1]), (Int.ofNat (nat_lit 157), [nat_lit 0])]
  K := 61

def r1m1n3_neg : ResCert where
  r := 1
  f := [[(Int.negSucc (nat_lit 3), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 2), (Int.ofNat (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 1), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)]]
  content := Int.negSucc (nat_lit 7)
  elim := [(Int.ofNat (nat_lit 186), [nat_lit 8]), (Int.negSucc (nat_lit 303), [nat_lit 7]), (Int.negSucc (nat_lit 48), [nat_lit 6]), (Int.ofNat (nat_lit 993), [nat_lit 5]), (Int.negSucc (nat_lit 114), [nat_lit 4]), (Int.negSucc (nat_lit 1050), [nat_lit 3]), (Int.negSucc (nat_lit 28), [nat_lit 2]), (Int.ofNat (nat_lit 513), [nat_lit 1]), (Int.ofNat (nat_lit 157), [nat_lit 0])]
  K := 61

def r1m1n3_pert : ResCert where
  r := 1
  f := [[(Int.negSucc (nat_lit 3), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 2), (Int.ofNat (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 1), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)]]
  content := Int.ofNat (nat_lit 8)
  elim := [(Int.ofNat (nat_lit 187), [nat_lit 8]), (Int.negSucc (nat_lit 303), [nat_lit 7]), (Int.negSucc (nat_lit 48), [nat_lit 6]), (Int.ofNat (nat_lit 993), [nat_lit 5]), (Int.negSucc (nat_lit 114), [nat_lit 4]), (Int.negSucc (nat_lit 1050), [nat_lit 3]), (Int.negSucc (nat_lit 28), [nat_lit 2]), (Int.ofNat (nat_lit 513), [nat_lit 1]), (Int.ofNat (nat_lit 157), [nat_lit 0])]
  K := 61

def r1m1n3_grid : ResCert where
  r := 1
  f := [[(Int.negSucc (nat_lit 3), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 2), (Int.ofNat (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 1), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)]]
  content := Int.ofNat (nat_lit 8)
  elim := [(Int.ofNat (nat_lit 1), [nat_lit 9]), (Int.ofNat (nat_lit 141), [nat_lit 8]), (Int.ofNat (nat_lit 566), [nat_lit 7]), (Int.negSucc (nat_lit 9498), [nat_lit 6]), (Int.ofNat (nat_lit 64266), [nat_lit 5]), (Int.negSucc (nat_lit 269439), [nat_lit 4]), (Int.ofNat (nat_lit 722629), [nat_lit 3]), (Int.negSucc (nat_lit 1172728), [nat_lit 2]), (Int.ofNat (nat_lit 1027089), [nat_lit 1]), (Int.negSucc (nat_lit 362722), [nat_lit 0])]
  K := 61

def r1m3n3_ok : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1), (Int.negSucc (nat_lit 5), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 4), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 1), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 21400), [nat_lit 12]), (Int.ofNat (nat_lit 9400), [nat_lit 11]), (Int.ofNat (nat_lit 46656), [nat_lit 10]), (Int.ofNat (nat_lit 17921), [nat_lit 9]), (Int.negSucc (nat_lit 3688), [nat_lit 8]), (Int.negSucc (nat_lit 39327), [nat_lit 7]), (Int.negSucc (nat_lit 134382), [nat_lit 6]), (Int.ofNat (nat_lit 39759), [nat_lit 5]), (Int.negSucc (nat_lit 102214), [nat_lit 4]), (Int.ofNat (nat_lit 109803), [nat_lit 3]), (Int.ofNat (nat_lit 19391), [nat_lit 2]), (Int.ofNat (nat_lit 17155), [nat_lit 1]), (Int.negSucc (nat_lit 1373), [nat_lit 0])]
  K := 89

def r1m3n3_neg : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1), (Int.negSucc (nat_lit 5), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 4), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 1), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)]]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.ofNat (nat_lit 21400), [nat_lit 12]), (Int.ofNat (nat_lit 9400), [nat_lit 11]), (Int.ofNat (nat_lit 46656), [nat_lit 10]), (Int.ofNat (nat_lit 17921), [nat_lit 9]), (Int.negSucc (nat_lit 3688), [nat_lit 8]), (Int.negSucc (nat_lit 39327), [nat_lit 7]), (Int.negSucc (nat_lit 134382), [nat_lit 6]), (Int.ofNat (nat_lit 39759), [nat_lit 5]), (Int.negSucc (nat_lit 102214), [nat_lit 4]), (Int.ofNat (nat_lit 109803), [nat_lit 3]), (Int.ofNat (nat_lit 19391), [nat_lit 2]), (Int.ofNat (nat_lit 17155), [nat_lit 1]), (Int.negSucc (nat_lit 1373), [nat_lit 0])]
  K := 89

def r1m3n3_pert : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1), (Int.negSucc (nat_lit 5), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 4), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 1), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 21401), [nat_lit 12]), (Int.ofNat (nat_lit 9400), [nat_lit 11]), (Int.ofNat (nat_lit 46656), [nat_lit 10]), (Int.ofNat (nat_lit 17921), [nat_lit 9]), (Int.negSucc (nat_lit 3688), [nat_lit 8]), (Int.negSucc (nat_lit 39327), [nat_lit 7]), (Int.negSucc (nat_lit 134382), [nat_lit 6]), (Int.ofNat (nat_lit 39759), [nat_lit 5]), (Int.negSucc (nat_lit 102214), [nat_lit 4]), (Int.ofNat (nat_lit 109803), [nat_lit 3]), (Int.ofNat (nat_lit 19391), [nat_lit 2]), (Int.ofNat (nat_lit 17155), [nat_lit 1]), (Int.negSucc (nat_lit 1373), [nat_lit 0])]
  K := 89

def r1m2n3_ok : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 2), (Int.negSucc (nat_lit 4), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 5), nat_lit 1)], [(Int.negSucc (nat_lit 1), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1)], [(Int.negSucc (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)]]
  content := Int.ofNat (nat_lit 2)
  elim := [(Int.ofNat (nat_lit 56), [nat_lit 10]), (Int.negSucc (nat_lit 799), [nat_lit 9]), (Int.ofNat (nat_lit 2538), [nat_lit 8]), (Int.ofNat (nat_lit 56), [nat_lit 7]), (Int.negSucc (nat_lit 6274), [nat_lit 6]), (Int.negSucc (nat_lit 851), [nat_lit 5]), (Int.ofNat (nat_lit 8824), [nat_lit 4]), (Int.ofNat (nat_lit 356), [nat_lit 3]), (Int.negSucc (nat_lit 4730), [nat_lit 2]), (Int.ofNat (nat_lit 16), [nat_lit 1]), (Int.ofNat (nat_lit 812), [nat_lit 0])]
  K := 61

def r1m2n3_neg : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 2), (Int.negSucc (nat_lit 4), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 5), nat_lit 1)], [(Int.negSucc (nat_lit 1), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1)], [(Int.negSucc (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)]]
  content := Int.negSucc (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 56), [nat_lit 10]), (Int.negSucc (nat_lit 799), [nat_lit 9]), (Int.ofNat (nat_lit 2538), [nat_lit 8]), (Int.ofNat (nat_lit 56), [nat_lit 7]), (Int.negSucc (nat_lit 6274), [nat_lit 6]), (Int.negSucc (nat_lit 851), [nat_lit 5]), (Int.ofNat (nat_lit 8824), [nat_lit 4]), (Int.ofNat (nat_lit 356), [nat_lit 3]), (Int.negSucc (nat_lit 4730), [nat_lit 2]), (Int.ofNat (nat_lit 16), [nat_lit 1]), (Int.ofNat (nat_lit 812), [nat_lit 0])]
  K := 61

def r1m2n3_pert : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 2), (Int.negSucc (nat_lit 4), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 5), nat_lit 1)], [(Int.negSucc (nat_lit 1), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1)], [(Int.negSucc (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)]]
  content := Int.ofNat (nat_lit 2)
  elim := [(Int.ofNat (nat_lit 57), [nat_lit 10]), (Int.negSucc (nat_lit 799), [nat_lit 9]), (Int.ofNat (nat_lit 2538), [nat_lit 8]), (Int.ofNat (nat_lit 56), [nat_lit 7]), (Int.negSucc (nat_lit 6274), [nat_lit 6]), (Int.negSucc (nat_lit 851), [nat_lit 5]), (Int.ofNat (nat_lit 8824), [nat_lit 4]), (Int.ofNat (nat_lit 356), [nat_lit 3]), (Int.negSucc (nat_lit 4730), [nat_lit 2]), (Int.ofNat (nat_lit 16), [nat_lit 1]), (Int.ofNat (nat_lit 812), [nat_lit 0])]
  K := 61

def r1m2n3_grid : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 2), (Int.negSucc (nat_lit 4), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 5), nat_lit 1)], [(Int.negSucc (nat_lit 1), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1)], [(Int.negSucc (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)]]
  content := Int.ofNat (nat_lit 2)
  elim := [(Int.ofNat (nat_lit 1), [nat_lit 11]), (Int.negSucc (nat_lit 9), [nat_lit 10]), (Int.ofNat (nat_lit 1125), [nat_lit 9]), (Int.negSucc (nat_lit 30131), [nat_lit 8]), (Int.ofNat (nat_lit 357479), [nat_lit 7]), (Int.negSucc (nat_lit 2643832), [nat_lit 6]), (Int.ofNat (nat_lit 13338683), [nat_lit 5]), (Int.negSucc (nat_lit 45986905), [nat_lit 4]), (Int.ofNat (nat_lit 105258432), [nat_lit 3]), (Int.negSucc (nat_lit 150922706), [nat_lit 2]), (Int.ofNat (nat_lit 120543856), [nat_lit 1]), (Int.negSucc (nat_lit 39915987), [nat_lit 0])]
  K := 61

def r1m2n3_xvar : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 2), (Int.negSucc (nat_lit 4), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 5), nat_lit 1)], [(Int.negSucc (nat_lit 1), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1)], [(Int.negSucc (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)]]
  content := Int.ofNat (nat_lit 2)
  elim := [(Int.ofNat (nat_lit 56), [nat_lit 10]), (Int.negSucc (nat_lit 799), [nat_lit 9]), (Int.ofNat (nat_lit 2538), [nat_lit 8]), (Int.ofNat (nat_lit 56), [nat_lit 7]), (Int.negSucc (nat_lit 6274), [nat_lit 6]), (Int.negSucc (nat_lit 851), [nat_lit 5]), (Int.ofNat (nat_lit 8824), [nat_lit 4]), (Int.ofNat (nat_lit 356), [nat_lit 3]), (Int.negSucc (nat_lit 4730), [nat_lit 2]), (Int.ofNat (nat_lit 16), [nat_lit 1]), (Int.ofNat (nat_lit 812), [nat_lit 0]), (Int.ofNat (nat_lit 5), [nat_lit 0, nat_lit 1])]
  K := 61

def r1m2n3_fvar : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 4), nat_lit 0), (Int.ofNat (nat_lit 1), nat_lit 256), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 2), (Int.negSucc (nat_lit 4), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 5), nat_lit 1)], [(Int.negSucc (nat_lit 1), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1)], [(Int.negSucc (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)]]
  content := Int.ofNat (nat_lit 2)
  elim := [(Int.ofNat (nat_lit 56), [nat_lit 10]), (Int.negSucc (nat_lit 799), [nat_lit 9]), (Int.ofNat (nat_lit 2538), [nat_lit 8]), (Int.ofNat (nat_lit 56), [nat_lit 7]), (Int.negSucc (nat_lit 6274), [nat_lit 6]), (Int.negSucc (nat_lit 851), [nat_lit 5]), (Int.ofNat (nat_lit 8824), [nat_lit 4]), (Int.ofNat (nat_lit 356), [nat_lit 3]), (Int.negSucc (nat_lit 4730), [nat_lit 2]), (Int.ofNat (nat_lit 16), [nat_lit 1]), (Int.ofNat (nat_lit 812), [nat_lit 0])]
  K := 61

def r1m3n2_ok : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 2), (Int.ofNat (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 4), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1)], [(Int.ofNat (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 5717), [nat_lit 10]), (Int.ofNat (nat_lit 8270), [nat_lit 9]), (Int.negSucc (nat_lit 11528), [nat_lit 8]), (Int.negSucc (nat_lit 34149), [nat_lit 7]), (Int.negSucc (nat_lit 39383), [nat_lit 6]), (Int.negSucc (nat_lit 38615), [nat_lit 5]), (Int.negSucc (nat_lit 32387), [nat_lit 4]), (Int.negSucc (nat_lit 18095), [nat_lit 3]), (Int.negSucc (nat_lit 6031), [nat_lit 2]), (Int.negSucc (nat_lit 1119), [nat_lit 1]), (Int.negSucc (nat_lit 95), [nat_lit 0])]
  K := 61

def r1m3n2_neg : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 2), (Int.ofNat (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 4), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1)], [(Int.ofNat (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1)]]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.ofNat (nat_lit 5717), [nat_lit 10]), (Int.ofNat (nat_lit 8270), [nat_lit 9]), (Int.negSucc (nat_lit 11528), [nat_lit 8]), (Int.negSucc (nat_lit 34149), [nat_lit 7]), (Int.negSucc (nat_lit 39383), [nat_lit 6]), (Int.negSucc (nat_lit 38615), [nat_lit 5]), (Int.negSucc (nat_lit 32387), [nat_lit 4]), (Int.negSucc (nat_lit 18095), [nat_lit 3]), (Int.negSucc (nat_lit 6031), [nat_lit 2]), (Int.negSucc (nat_lit 1119), [nat_lit 1]), (Int.negSucc (nat_lit 95), [nat_lit 0])]
  K := 61

def r1m3n2_pert : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 3), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 2), (Int.ofNat (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 4), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1)], [(Int.ofNat (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 5718), [nat_lit 10]), (Int.ofNat (nat_lit 8270), [nat_lit 9]), (Int.negSucc (nat_lit 11528), [nat_lit 8]), (Int.negSucc (nat_lit 34149), [nat_lit 7]), (Int.negSucc (nat_lit 39383), [nat_lit 6]), (Int.negSucc (nat_lit 38615), [nat_lit 5]), (Int.negSucc (nat_lit 32387), [nat_lit 4]), (Int.negSucc (nat_lit 18095), [nat_lit 3]), (Int.negSucc (nat_lit 6031), [nat_lit 2]), (Int.negSucc (nat_lit 1119), [nat_lit 1]), (Int.negSucc (nat_lit 95), [nat_lit 0])]
  K := 61

def r2m1n1_ok : ResCert where
  r := 2
  f := [[(Int.negSucc (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 4), nat_lit 256), (Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 4), nat_lit 256), (Int.negSucc (nat_lit 4), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 256), (Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 256), (Int.ofNat (nat_lit 2), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.negSucc (nat_lit 26), [nat_lit 2, nat_lit 0]), (Int.negSucc (nat_lit 48), [nat_lit 1, nat_lit 1]), (Int.negSucc (nat_lit 5), [nat_lit 1, nat_lit 0]), (Int.negSucc (nat_lit 19), [nat_lit 0, nat_lit 2]), (Int.ofNat (nat_lit 24), [nat_lit 0, nat_lit 1]), (Int.ofNat (nat_lit 16), [nat_lit 0, nat_lit 0])]
  K := 31

def r2m1n1_neg : ResCert where
  r := 2
  f := [[(Int.negSucc (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 4), nat_lit 256), (Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 4), nat_lit 256), (Int.negSucc (nat_lit 4), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 256), (Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 256), (Int.ofNat (nat_lit 2), nat_lit 0)]]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.negSucc (nat_lit 26), [nat_lit 2, nat_lit 0]), (Int.negSucc (nat_lit 48), [nat_lit 1, nat_lit 1]), (Int.negSucc (nat_lit 5), [nat_lit 1, nat_lit 0]), (Int.negSucc (nat_lit 19), [nat_lit 0, nat_lit 2]), (Int.ofNat (nat_lit 24), [nat_lit 0, nat_lit 1]), (Int.ofNat (nat_lit 16), [nat_lit 0, nat_lit 0])]
  K := 31

def r2m1n1_pert : ResCert where
  r := 2
  f := [[(Int.negSucc (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 4), nat_lit 256), (Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 4), nat_lit 256), (Int.negSucc (nat_lit 4), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 256), (Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 256), (Int.ofNat (nat_lit 2), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.negSucc (nat_lit 25), [nat_lit 2, nat_lit 0]), (Int.negSucc (nat_lit 48), [nat_lit 1, nat_lit 1]), (Int.negSucc (nat_lit 5), [nat_lit 1, nat_lit 0]), (Int.negSucc (nat_lit 19), [nat_lit 0, nat_lit 2]), (Int.ofNat (nat_lit 24), [nat_lit 0, nat_lit 1]), (Int.ofNat (nat_lit 16), [nat_lit 0, nat_lit 0])]
  K := 31

def r2m1n1_grid : ResCert where
  r := 2
  f := [[(Int.negSucc (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 4), nat_lit 256), (Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 4), nat_lit 256), (Int.negSucc (nat_lit 4), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 256), (Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 256), (Int.ofNat (nat_lit 2), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 1), [nat_lit 3, nat_lit 0]), (Int.negSucc (nat_lit 32), [nat_lit 2, nat_lit 0]), (Int.negSucc (nat_lit 48), [nat_lit 1, nat_lit 1]), (Int.ofNat (nat_lit 5), [nat_lit 1, nat_lit 0]), (Int.negSucc (nat_lit 19), [nat_lit 0, nat_lit 2]), (Int.ofNat (nat_lit 24), [nat_lit 0, nat_lit 1]), (Int.ofNat (nat_lit 10), [nat_lit 0, nat_lit 0])]
  K := 31

def r2m1n2_ok : ResCert where
  r := 2
  f := [[(Int.ofNat (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 256), (Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 256), (Int.ofNat (nat_lit 2), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 256), (Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 1), (Int.negSucc (nat_lit 4), nat_lit 256), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 256), (Int.negSucc (nat_lit 5), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 130), [nat_lit 3, nat_lit 0]), (Int.ofNat (nat_lit 365), [nat_lit 2, nat_lit 1]), (Int.negSucc (nat_lit 35), [nat_lit 2, nat_lit 0]), (Int.ofNat (nat_lit 60), [nat_lit 1, nat_lit 2]), (Int.ofNat (nat_lit 444), [nat_lit 1, nat_lit 1]), (Int.negSucc (nat_lit 345), [nat_lit 1, nat_lit 0]), (Int.negSucc (nat_lit 8), [nat_lit 0, nat_lit 3]), (Int.negSucc (nat_lit 89), [nat_lit 0, nat_lit 2]), (Int.ofNat (nat_lit 27), [nat_lit 0, nat_lit 1]), (Int.negSucc (nat_lit 203), [nat_lit 0, nat_lit 0])]
  K := 31

def r2m1n2_neg : ResCert where
  r := 2
  f := [[(Int.ofNat (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 256), (Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 256), (Int.ofNat (nat_lit 2), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 256), (Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 1), (Int.negSucc (nat_lit 4), nat_lit 256), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 256), (Int.negSucc (nat_lit 5), nat_lit 0)]]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.ofNat (nat_lit 130), [nat_lit 3, nat_lit 0]), (Int.ofNat (nat_lit 365), [nat_lit 2, nat_lit 1]), (Int.negSucc (nat_lit 35), [nat_lit 2, nat_lit 0]), (Int.ofNat (nat_lit 60), [nat_lit 1, nat_lit 2]), (Int.ofNat (nat_lit 444), [nat_lit 1, nat_lit 1]), (Int.negSucc (nat_lit 345), [nat_lit 1, nat_lit 0]), (Int.negSucc (nat_lit 8), [nat_lit 0, nat_lit 3]), (Int.negSucc (nat_lit 89), [nat_lit 0, nat_lit 2]), (Int.ofNat (nat_lit 27), [nat_lit 0, nat_lit 1]), (Int.negSucc (nat_lit 203), [nat_lit 0, nat_lit 0])]
  K := 31

def r2m1n2_pert : ResCert where
  r := 2
  f := [[(Int.ofNat (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 256), (Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 1), (Int.negSucc (nat_lit 2), nat_lit 256), (Int.ofNat (nat_lit 2), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 256), (Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 1), (Int.negSucc (nat_lit 4), nat_lit 256), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 1), (Int.ofNat (nat_lit 2), nat_lit 256), (Int.negSucc (nat_lit 5), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 131), [nat_lit 3, nat_lit 0]), (Int.ofNat (nat_lit 365), [nat_lit 2, nat_lit 1]), (Int.negSucc (nat_lit 35), [nat_lit 2, nat_lit 0]), (Int.ofNat (nat_lit 60), [nat_lit 1, nat_lit 2]), (Int.ofNat (nat_lit 444), [nat_lit 1, nat_lit 1]), (Int.negSucc (nat_lit 345), [nat_lit 1, nat_lit 0]), (Int.negSucc (nat_lit 8), [nat_lit 0, nat_lit 3]), (Int.negSucc (nat_lit 89), [nat_lit 0, nat_lit 2]), (Int.ofNat (nat_lit 27), [nat_lit 0, nat_lit 1]), (Int.negSucc (nat_lit 203), [nat_lit 0, nat_lit 0])]
  K := 31

def r2m3n1_ok : ResCert where
  r := 2
  f := [[(Int.negSucc (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 4), nat_lit 256), (Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 256), (Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 256), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 256), (Int.negSucc (nat_lit 1), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 256), (Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 256), (Int.negSucc (nat_lit 0), nat_lit 0)]]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.ofNat (nat_lit 1176), [nat_lit 4, nat_lit 0]), (Int.negSucc (nat_lit 311), [nat_lit 3, nat_lit 1]), (Int.ofNat (nat_lit 1984), [nat_lit 3, nat_lit 0]), (Int.negSucc (nat_lit 1677), [nat_lit 2, nat_lit 2]), (Int.negSucc (nat_lit 379), [nat_lit 2, nat_lit 1]), (Int.ofNat (nat_lit 818), [nat_lit 2, nat_lit 0]), (Int.negSucc (nat_lit 2084), [nat_lit 1, nat_lit 3]), (Int.negSucc (nat_lit 1838), [nat_lit 1, nat_lit 2]), (Int.ofNat (nat_lit 453), [nat_lit 1, nat_lit 1]), (Int.ofNat (nat_lit 519), [nat_lit 1, nat_lit 0]), (Int.negSucc (nat_lit 1485), [nat_lit 0, nat_lit 4]), (Int.negSucc (nat_lit 2571), [nat_lit 0, nat_lit 3]), (Int.negSucc (nat_lit 1123), [nat_lit 0, nat_lit 2]), (Int.ofNat (nat_lit 172), [nat_lit 0, nat_lit 1]), (Int.ofNat (nat_lit 146), [nat_lit 0, nat_lit 0])]
  K := 31

def r2m3n1_neg : ResCert where
  r := 2
  f := [[(Int.negSucc (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 4), nat_lit 256), (Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 256), (Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 256), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 256), (Int.negSucc (nat_lit 1), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 256), (Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 256), (Int.negSucc (nat_lit 0), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 1176), [nat_lit 4, nat_lit 0]), (Int.negSucc (nat_lit 311), [nat_lit 3, nat_lit 1]), (Int.ofNat (nat_lit 1984), [nat_lit 3, nat_lit 0]), (Int.negSucc (nat_lit 1677), [nat_lit 2, nat_lit 2]), (Int.negSucc (nat_lit 379), [nat_lit 2, nat_lit 1]), (Int.ofNat (nat_lit 818), [nat_lit 2, nat_lit 0]), (Int.negSucc (nat_lit 2084), [nat_lit 1, nat_lit 3]), (Int.negSucc (nat_lit 1838), [nat_lit 1, nat_lit 2]), (Int.ofNat (nat_lit 453), [nat_lit 1, nat_lit 1]), (Int.ofNat (nat_lit 519), [nat_lit 1, nat_lit 0]), (Int.negSucc (nat_lit 1485), [nat_lit 0, nat_lit 4]), (Int.negSucc (nat_lit 2571), [nat_lit 0, nat_lit 3]), (Int.negSucc (nat_lit 1123), [nat_lit 0, nat_lit 2]), (Int.ofNat (nat_lit 172), [nat_lit 0, nat_lit 1]), (Int.ofNat (nat_lit 146), [nat_lit 0, nat_lit 0])]
  K := 31

def r2m3n1_pert : ResCert where
  r := 2
  f := [[(Int.negSucc (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 4), nat_lit 256), (Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 256), (Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 256), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 256), (Int.negSucc (nat_lit 1), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 256), (Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 256), (Int.negSucc (nat_lit 0), nat_lit 0)]]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.ofNat (nat_lit 1177), [nat_lit 4, nat_lit 0]), (Int.negSucc (nat_lit 311), [nat_lit 3, nat_lit 1]), (Int.ofNat (nat_lit 1984), [nat_lit 3, nat_lit 0]), (Int.negSucc (nat_lit 1677), [nat_lit 2, nat_lit 2]), (Int.negSucc (nat_lit 379), [nat_lit 2, nat_lit 1]), (Int.ofNat (nat_lit 818), [nat_lit 2, nat_lit 0]), (Int.negSucc (nat_lit 2084), [nat_lit 1, nat_lit 3]), (Int.negSucc (nat_lit 1838), [nat_lit 1, nat_lit 2]), (Int.ofNat (nat_lit 453), [nat_lit 1, nat_lit 1]), (Int.ofNat (nat_lit 519), [nat_lit 1, nat_lit 0]), (Int.negSucc (nat_lit 1485), [nat_lit 0, nat_lit 4]), (Int.negSucc (nat_lit 2571), [nat_lit 0, nat_lit 3]), (Int.negSucc (nat_lit 1123), [nat_lit 0, nat_lit 2]), (Int.ofNat (nat_lit 172), [nat_lit 0, nat_lit 1]), (Int.ofNat (nat_lit 146), [nat_lit 0, nat_lit 0])]
  K := 31

def r2m3n1_grid : ResCert where
  r := 2
  f := [[(Int.negSucc (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 4), nat_lit 256), (Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 256), (Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 1), (Int.ofNat (nat_lit 5), nat_lit 256), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 256), (Int.negSucc (nat_lit 1), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 256), (Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 256), (Int.negSucc (nat_lit 0), nat_lit 0)]]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.ofNat (nat_lit 1), [nat_lit 5, nat_lit 0]), (Int.ofNat (nat_lit 1161), [nat_lit 4, nat_lit 0]), (Int.negSucc (nat_lit 311), [nat_lit 3, nat_lit 1]), (Int.ofNat (nat_lit 2069), [nat_lit 3, nat_lit 0]), (Int.negSucc (nat_lit 1677), [nat_lit 2, nat_lit 2]), (Int.negSucc (nat_lit 379), [nat_lit 2, nat_lit 1]), (Int.ofNat (nat_lit 593), [nat_lit 2, nat_lit 0]), (Int.negSucc (nat_lit 2084), [nat_lit 1, nat_lit 3]), (Int.negSucc (nat_lit 1838), [nat_lit 1, nat_lit 2]), (Int.ofNat (nat_lit 453), [nat_lit 1, nat_lit 1]), (Int.ofNat (nat_lit 793), [nat_lit 1, nat_lit 0]), (Int.negSucc (nat_lit 1485), [nat_lit 0, nat_lit 4]), (Int.negSucc (nat_lit 2571), [nat_lit 0, nat_lit 3]), (Int.negSucc (nat_lit 1123), [nat_lit 0, nat_lit 2]), (Int.ofNat (nat_lit 172), [nat_lit 0, nat_lit 1]), (Int.ofNat (nat_lit 26), [nat_lit 0, nat_lit 0])]
  K := 31

def formal_f_r1m3n2 : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 2), (Int.negSucc (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1), (Int.negSucc (nat_lit 4), nat_lit 0)], []]
  g := [[(Int.ofNat (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 3), nat_lit 1)], [(Int.ofNat (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 6750), [nat_lit 8]), (Int.ofNat (nat_lit 6840), [nat_lit 7]), (Int.negSucc (nat_lit 6170), [nat_lit 6]), (Int.negSucc (nat_lit 9113), [nat_lit 5]), (Int.ofNat (nat_lit 1506), [nat_lit 4]), (Int.ofNat (nat_lit 8811), [nat_lit 3]), (Int.ofNat (nat_lit 8475), [nat_lit 2]), (Int.ofNat (nat_lit 2748), [nat_lit 1]), (Int.ofNat (nat_lit 228), [nat_lit 0])]
  K := 61

def formal_f_r1m3n2_neg : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 3), nat_lit 2), (Int.negSucc (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1), (Int.negSucc (nat_lit 4), nat_lit 0)], []]
  g := [[(Int.ofNat (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 3), nat_lit 1)], [(Int.ofNat (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.ofNat (nat_lit 6750), [nat_lit 8]), (Int.ofNat (nat_lit 6840), [nat_lit 7]), (Int.negSucc (nat_lit 6170), [nat_lit 6]), (Int.negSucc (nat_lit 9113), [nat_lit 5]), (Int.ofNat (nat_lit 1506), [nat_lit 4]), (Int.ofNat (nat_lit 8811), [nat_lit 3]), (Int.ofNat (nat_lit 8475), [nat_lit 2]), (Int.ofNat (nat_lit 2748), [nat_lit 1]), (Int.ofNat (nat_lit 228), [nat_lit 0])]
  K := 61

def formal_f_r1m2n3 : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 0)], []]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 1), (Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 936), [nat_lit 8]), (Int.ofNat (nat_lit 3816), [nat_lit 7]), (Int.negSucc (nat_lit 3173), [nat_lit 6]), (Int.ofNat (nat_lit 456), [nat_lit 5]), (Int.negSucc (nat_lit 8399), [nat_lit 4]), (Int.ofNat (nat_lit 3411), [nat_lit 3]), (Int.ofNat (nat_lit 5682), [nat_lit 2]), (Int.negSucc (nat_lit 2531), [nat_lit 1]), (Int.ofNat (nat_lit 1872), [nat_lit 0])]
  K := 61

def formal_f_r1m2n3_neg : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 0), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 2), nat_lit 0)], []]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.ofNat (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 1), (Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.negSucc (nat_lit 4), nat_lit 2), (Int.ofNat (nat_lit 6), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.ofNat (nat_lit 936), [nat_lit 8]), (Int.ofNat (nat_lit 3816), [nat_lit 7]), (Int.negSucc (nat_lit 3173), [nat_lit 6]), (Int.ofNat (nat_lit 456), [nat_lit 5]), (Int.negSucc (nat_lit 8399), [nat_lit 4]), (Int.ofNat (nat_lit 3411), [nat_lit 3]), (Int.ofNat (nat_lit 5682), [nat_lit 2]), (Int.negSucc (nat_lit 2531), [nat_lit 1]), (Int.ofNat (nat_lit 1872), [nat_lit 0])]
  K := 61

def formal_f_r0m3n3 : ResCert where
  r := 0
  f := [[(Int.negSucc (nat_lit 2), nat_lit 0)], [], [(Int.negSucc (nat_lit 2), nat_lit 0)], []]
  g := [[(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 8829), [])]
  K := 31

def formal_f_r0m3n3_neg : ResCert where
  r := 0
  f := [[(Int.negSucc (nat_lit 2), nat_lit 0)], [], [(Int.negSucc (nat_lit 2), nat_lit 0)], []]
  g := [[(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.ofNat (nat_lit 8829), [])]
  K := 31

def formal_g_r1m3n2 : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 1), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1)], [(Int.ofNat (nat_lit 1), nat_lit 2), (Int.ofNat (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 2), (Int.negSucc (nat_lit 4), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 0)], []]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.negSucc (nat_lit 524), [nat_lit 8]), (Int.ofNat (nat_lit 2325), [nat_lit 7]), (Int.negSucc (nat_lit 4643), [nat_lit 6]), (Int.ofNat (nat_lit 4821), [nat_lit 5]), (Int.ofNat (nat_lit 4782), [nat_lit 4]), (Int.negSucc (nat_lit 10226), [nat_lit 3]), (Int.ofNat (nat_lit 10107), [nat_lit 2]), (Int.negSucc (nat_lit 5351), [nat_lit 1]), (Int.ofNat (nat_lit 1746), [nat_lit 0])]
  K := 61

def formal_g_r1m3n2_neg : ResCert where
  r := 1
  f := [[(Int.ofNat (nat_lit 1), nat_lit 2), (Int.negSucc (nat_lit 1), nat_lit 1)], [(Int.ofNat (nat_lit 1), nat_lit 2), (Int.ofNat (nat_lit 4), nat_lit 1), (Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 2), (Int.negSucc (nat_lit 4), nat_lit 1), (Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 2), nat_lit 2), (Int.negSucc (nat_lit 5), nat_lit 1), (Int.ofNat (nat_lit 6), nat_lit 0)], [(Int.ofNat (nat_lit 5), nat_lit 2), (Int.ofNat (nat_lit 3), nat_lit 1), (Int.negSucc (nat_lit 0), nat_lit 0)], []]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.negSucc (nat_lit 524), [nat_lit 8]), (Int.ofNat (nat_lit 2325), [nat_lit 7]), (Int.negSucc (nat_lit 4643), [nat_lit 6]), (Int.ofNat (nat_lit 4821), [nat_lit 5]), (Int.ofNat (nat_lit 4782), [nat_lit 4]), (Int.negSucc (nat_lit 10226), [nat_lit 3]), (Int.ofNat (nat_lit 10107), [nat_lit 2]), (Int.negSucc (nat_lit 5351), [nat_lit 1]), (Int.ofNat (nat_lit 1746), [nat_lit 0])]
  K := 61

def formal_g_r0m2n3 : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 0)], []]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.ofNat (nat_lit 2325), [])]
  K := 31

def formal_g_r0m2n3_neg : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.negSucc (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 4), nat_lit 0)], [(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 0)], []]
  content := Int.negSucc (nat_lit 0)
  elim := [(Int.ofNat (nat_lit 2325), [])]
  K := 31

def formal_both_r0m2n2 : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 4), nat_lit 0)], [(Int.ofNat (nat_lit 6), nat_lit 0)], []]
  g := [[(Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)], []]
  content := Int.ofNat (nat_lit 1)
  elim := []
  K := 31

def compositeM_ok : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 7), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.negSucc (nat_lit 3124), [])]
  K := 128

def compositeM_pert : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 7), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.negSucc (nat_lit 3123), [])]
  K := 128

def compositeM_lc3 : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 7), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.negSucc (nat_lit 2141), [])]
  K := 128

def smallK : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 7), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)]]
  g := [[(Int.ofNat (nat_lit 5), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 4), nat_lit 0)]]
  content := Int.ofNat (nat_lit 1)
  elim := [(Int.negSucc (nat_lit 3124), [])]
  K := 5

def cf2_zero : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)]]
  content := 1
  elim := []
  K := 61

def cf2_one : ResCert where
  r := 0
  f := [[(Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)]]
  content := 1
  elim := [(1, [])]
  K := 61

def cf1_zero : ResCert where
  r := 0
  f := [[(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)]]
  content := 1
  elim := []
  K := 61

def cf1_one : ResCert where
  r := 0
  f := [[(Int.negSucc (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)]]
  g := [[(Int.negSucc (nat_lit 2), nat_lit 0)], [(Int.ofNat (nat_lit 3), nat_lit 0)], [(Int.negSucc (nat_lit 0), nat_lit 0)], [(Int.ofNat (nat_lit 1), nat_lit 0)]]
  content := 1
  elim := [(1, [])]
  K := 61

end

example : (resHead cf2_zero && (resPoints cf2_zero).all (resAt cf2_zero)) = false := by decide +kernel
example : (resHead cf2_zero && (resPoints cf2_zero).all (resAt2 cf2_zero)) = true := by decide +kernel
example : (resHead cf2_one && (resPoints cf2_one).all (resAt cf2_one)) = false := by decide +kernel
example : (resHead cf2_one && (resPoints cf2_one).all (resAt2 cf2_one)) = false := by decide +kernel
example : (resHead cf1_zero && (resPoints cf1_zero).all (resAt cf1_zero)) = true := by decide +kernel
example : (resHead cf1_zero && (resPoints cf1_zero).all (resAt2 cf1_zero)) = true := by decide +kernel
example : (resHead cf1_one && (resPoints cf1_one).all (resAt cf1_one)) = false := by decide +kernel
example : (resHead cf1_one && (resPoints cf1_one).all (resAt2 cf1_one)) = false := by decide +kernel
example : (resHead r0m1n1_ok && (resPoints r0m1n1_ok).all (resAt2 r0m1n1_ok)) = true := by decide +kernel
example : (resHead r0m1n1_neg && (resPoints r0m1n1_neg).all (resAt2 r0m1n1_neg)) = false := by decide +kernel
example : (resHead r0m1n1_pert && (resPoints r0m1n1_pert).all (resAt2 r0m1n1_pert)) = false := by decide +kernel
example : (resHead r0m1n3_ok && (resPoints r0m1n3_ok).all (resAt2 r0m1n3_ok)) = true := by decide +kernel
example : (resHead r0m1n3_neg && (resPoints r0m1n3_neg).all (resAt2 r0m1n3_neg)) = false := by decide +kernel
example : (resHead r0m1n3_pert && (resPoints r0m1n3_pert).all (resAt2 r0m1n3_pert)) = false := by decide +kernel
example : (resHead r0m3n1_ok && (resPoints r0m3n1_ok).all (resAt2 r0m3n1_ok)) = true := by decide +kernel
example : (resHead r0m3n1_neg && (resPoints r0m3n1_neg).all (resAt2 r0m3n1_neg)) = false := by decide +kernel
example : (resHead r0m3n1_pert && (resPoints r0m3n1_pert).all (resAt2 r0m3n1_pert)) = false := by decide +kernel
example : (resHead r0m3n3_ok && (resPoints r0m3n3_ok).all (resAt2 r0m3n3_ok)) = true := by decide +kernel
example : (resHead r0m3n3_neg && (resPoints r0m3n3_neg).all (resAt2 r0m3n3_neg)) = false := by decide +kernel
example : (resHead r0m3n3_pert && (resPoints r0m3n3_pert).all (resAt2 r0m3n3_pert)) = false := by decide +kernel
example : (resHead r0m2n3_ok && (resPoints r0m2n3_ok).all (resAt2 r0m2n3_ok)) = true := by decide +kernel
example : (resHead r0m2n3_neg && (resPoints r0m2n3_neg).all (resAt2 r0m2n3_neg)) = false := by decide +kernel
example : (resHead r0m2n3_pert && (resPoints r0m2n3_pert).all (resAt2 r0m2n3_pert)) = false := by decide +kernel
example : (resHead r0m3n2_ok && (resPoints r0m3n2_ok).all (resAt2 r0m3n2_ok)) = true := by decide +kernel
example : (resHead r0m3n2_neg && (resPoints r0m3n2_neg).all (resAt2 r0m3n2_neg)) = false := by decide +kernel
example : (resHead r0m3n2_pert && (resPoints r0m3n2_pert).all (resAt2 r0m3n2_pert)) = false := by decide +kernel
example : (resHead r0m0n3_ok && (resPoints r0m0n3_ok).all (resAt2 r0m0n3_ok)) = true := by decide +kernel
example : (resHead r0m0n3_neg && (resPoints r0m0n3_neg).all (resAt2 r0m0n3_neg)) = false := by decide +kernel
example : (resHead r0m0n3_pert && (resPoints r0m0n3_pert).all (resAt2 r0m0n3_pert)) = false := by decide +kernel
example : (resHead r0m3n0_ok && (resPoints r0m3n0_ok).all (resAt2 r0m3n0_ok)) = true := by decide +kernel
example : (resHead r0m3n0_neg && (resPoints r0m3n0_neg).all (resAt2 r0m3n0_neg)) = false := by decide +kernel
example : (resHead r0m3n0_pert && (resPoints r0m3n0_pert).all (resAt2 r0m3n0_pert)) = false := by decide +kernel
example : (resHead r1m1n1_ok && (resPoints r1m1n1_ok).all (resAt2 r1m1n1_ok)) = true := by decide +kernel
example : (resHead r1m1n1_neg && (resPoints r1m1n1_neg).all (resAt2 r1m1n1_neg)) = false := by decide +kernel
example : (resHead r1m1n1_pert && (resPoints r1m1n1_pert).all (resAt2 r1m1n1_pert)) = false := by decide +kernel
example : (resHead r1m1n1_grid && (resPoints r1m1n1_grid).all (resAt2 r1m1n1_grid)) = false := by decide +kernel
example : (resHead r1m3n1_ok && (resPoints r1m3n1_ok).all (resAt2 r1m3n1_ok)) = true := by decide +kernel
example : (resHead r1m3n1_neg && (resPoints r1m3n1_neg).all (resAt2 r1m3n1_neg)) = false := by decide +kernel
example : (resHead r1m3n1_pert && (resPoints r1m3n1_pert).all (resAt2 r1m3n1_pert)) = false := by decide +kernel
example : (resHead r1m3n1_xvar && (resPoints r1m3n1_xvar).all (resAt2 r1m3n1_xvar)) = false := by decide +kernel
example : (resHead r1m3n1_fvar && (resPoints r1m3n1_fvar).all (resAt2 r1m3n1_fvar)) = false := by decide +kernel
example : (resHead r1m1n3_ok && (resPoints r1m1n3_ok).all (resAt2 r1m1n3_ok)) = true := by decide +kernel
example : (resHead r1m1n3_neg && (resPoints r1m1n3_neg).all (resAt2 r1m1n3_neg)) = false := by decide +kernel
example : (resHead r1m1n3_pert && (resPoints r1m1n3_pert).all (resAt2 r1m1n3_pert)) = false := by decide +kernel
example : (resHead r1m1n3_grid && (resPoints r1m1n3_grid).all (resAt2 r1m1n3_grid)) = false := by decide +kernel
example : (resHead r1m3n3_ok && (resPoints r1m3n3_ok).all (resAt2 r1m3n3_ok)) = true := by decide +kernel
example : (resHead r1m3n3_neg && (resPoints r1m3n3_neg).all (resAt2 r1m3n3_neg)) = false := by decide +kernel
example : (resHead r1m3n3_pert && (resPoints r1m3n3_pert).all (resAt2 r1m3n3_pert)) = false := by decide +kernel
example : (resHead r1m2n3_ok && (resPoints r1m2n3_ok).all (resAt2 r1m2n3_ok)) = true := by decide +kernel
example : (resHead r1m2n3_neg && (resPoints r1m2n3_neg).all (resAt2 r1m2n3_neg)) = false := by decide +kernel
example : (resHead r1m2n3_pert && (resPoints r1m2n3_pert).all (resAt2 r1m2n3_pert)) = false := by decide +kernel
example : (resHead r1m2n3_grid && (resPoints r1m2n3_grid).all (resAt2 r1m2n3_grid)) = false := by decide +kernel
example : (resHead r1m2n3_xvar && (resPoints r1m2n3_xvar).all (resAt2 r1m2n3_xvar)) = false := by decide +kernel
example : (resHead r1m2n3_fvar && (resPoints r1m2n3_fvar).all (resAt2 r1m2n3_fvar)) = false := by decide +kernel
example : (resHead r1m3n2_ok && (resPoints r1m3n2_ok).all (resAt2 r1m3n2_ok)) = true := by decide +kernel
example : (resHead r1m3n2_neg && (resPoints r1m3n2_neg).all (resAt2 r1m3n2_neg)) = false := by decide +kernel
example : (resHead r1m3n2_pert && (resPoints r1m3n2_pert).all (resAt2 r1m3n2_pert)) = false := by decide +kernel
example : (resHead r2m1n1_ok && (resPoints r2m1n1_ok).all (resAt2 r2m1n1_ok)) = true := by decide +kernel
example : (resHead r2m1n1_neg && (resPoints r2m1n1_neg).all (resAt2 r2m1n1_neg)) = false := by decide +kernel
example : (resHead r2m1n1_pert && (resPoints r2m1n1_pert).all (resAt2 r2m1n1_pert)) = false := by decide +kernel
example : (resHead r2m1n1_grid && (resPoints r2m1n1_grid).all (resAt2 r2m1n1_grid)) = false := by decide +kernel
example : (resHead r2m1n2_ok && (resPoints r2m1n2_ok).all (resAt2 r2m1n2_ok)) = true := by decide +kernel
example : (resHead r2m1n2_neg && (resPoints r2m1n2_neg).all (resAt2 r2m1n2_neg)) = false := by decide +kernel
example : (resHead r2m1n2_pert && (resPoints r2m1n2_pert).all (resAt2 r2m1n2_pert)) = false := by decide +kernel
example : (resHead r2m3n1_ok && (resPoints r2m3n1_ok).all (resAt2 r2m3n1_ok)) = true := by decide +kernel
example : (resHead r2m3n1_neg && (resPoints r2m3n1_neg).all (resAt2 r2m3n1_neg)) = false := by decide +kernel
example : (resHead r2m3n1_pert && (resPoints r2m3n1_pert).all (resAt2 r2m3n1_pert)) = false := by decide +kernel
example : (resHead r2m3n1_grid && (resPoints r2m3n1_grid).all (resAt2 r2m3n1_grid)) = false := by decide +kernel
example : (resHead formal_f_r1m3n2 && (resPoints formal_f_r1m3n2).all (resAt2 formal_f_r1m3n2)) = true := by decide +kernel
example : (resHead formal_f_r1m3n2_neg && (resPoints formal_f_r1m3n2_neg).all (resAt2 formal_f_r1m3n2_neg)) = false := by decide +kernel
example : (resHead formal_f_r1m2n3 && (resPoints formal_f_r1m2n3).all (resAt2 formal_f_r1m2n3)) = true := by decide +kernel
example : (resHead formal_f_r1m2n3_neg && (resPoints formal_f_r1m2n3_neg).all (resAt2 formal_f_r1m2n3_neg)) = false := by decide +kernel
example : (resHead formal_f_r0m3n3 && (resPoints formal_f_r0m3n3).all (resAt2 formal_f_r0m3n3)) = true := by decide +kernel
example : (resHead formal_f_r0m3n3_neg && (resPoints formal_f_r0m3n3_neg).all (resAt2 formal_f_r0m3n3_neg)) = false := by decide +kernel
example : (resHead formal_g_r1m3n2 && (resPoints formal_g_r1m3n2).all (resAt2 formal_g_r1m3n2)) = true := by decide +kernel
example : (resHead formal_g_r1m3n2_neg && (resPoints formal_g_r1m3n2_neg).all (resAt2 formal_g_r1m3n2_neg)) = false := by decide +kernel
example : (resHead formal_g_r0m2n3 && (resPoints formal_g_r0m2n3).all (resAt2 formal_g_r0m2n3)) = true := by decide +kernel
example : (resHead formal_g_r0m2n3_neg && (resPoints formal_g_r0m2n3_neg).all (resAt2 formal_g_r0m2n3_neg)) = false := by decide +kernel
example : (resHead formal_both_r0m2n2 && (resPoints formal_both_r0m2n2).all (resAt2 formal_both_r0m2n2)) = true := by decide +kernel
example : (resHead compositeM_ok && (resPoints compositeM_ok).all (resAt2 compositeM_ok)) = false := by decide +kernel
example : (resHead compositeM_pert && (resPoints compositeM_pert).all (resAt2 compositeM_pert)) = false := by decide +kernel
example : (resHead compositeM_lc3 && (resPoints compositeM_lc3).all (resAt2 compositeM_lc3)) = false := by decide +kernel
example : (resHead smallK && (resPoints smallK).all (resAt2 smallK)) = false := by decide +kernel
