module

import QS.Defs.CertElim
import QS.Defs.CertMinor

open QS.Cert

noncomputable section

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

def cop0_p65521 : CoprimeCert where
  p := 65521
  P1 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 0), [nat_lit 1]), (Int.ofNat (nat_lit 2), [nat_lit 2]), (Int.negSucc (nat_lit 0), [nat_lit 3]), (Int.ofNat (nat_lit 6), [nat_lit 4]), (Int.ofNat (nat_lit 0), [nat_lit 5]), (Int.ofNat (nat_lit 4), [nat_lit 6])]
  P2 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 27), [nat_lit 1]), (Int.negSucc (nat_lit 11), [nat_lit 2]), (Int.ofNat (nat_lit 4), [nat_lit 3]), (Int.negSucc (nat_lit 21), [nat_lit 4]), (Int.ofNat (nat_lit 4), [nat_lit 5]), (Int.ofNat (nat_lit 1), [nat_lit 6])]
  G1 := [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 2), Int.ofNat (nat_lit 1)]
  S1 := [Int.ofNat (nat_lit 2), Int.negSucc (nat_lit 0), Int.ofNat (nat_lit 6), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 4)]
  S2 := [Int.negSucc (nat_lit 8), Int.ofNat (nat_lit 1), Int.negSucc (nat_lit 0), Int.ofNat (nat_lit 7), Int.ofNat (nat_lit 1)]

def common0_p65521 : CoprimeCert where
  p := 65521
  P1 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 0), [nat_lit 1]), (Int.ofNat (nat_lit 0), [nat_lit 2]), (Int.ofNat (nat_lit 9), [nat_lit 3]), (Int.ofNat (nat_lit 15), [nat_lit 4]), (Int.ofNat (nat_lit 12), [nat_lit 5]), (Int.ofNat (nat_lit 3), [nat_lit 6])]
  P2 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 0), [nat_lit 1]), (Int.ofNat (nat_lit 9), [nat_lit 2]), (Int.ofNat (nat_lit 15), [nat_lit 3]), (Int.ofNat (nat_lit 3), [nat_lit 4]), (Int.negSucc (nat_lit 2), [nat_lit 5])]
  G1 := [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 2), Int.ofNat (nat_lit 1)]
  S1 := [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 9), Int.ofNat (nat_lit 15), Int.ofNat (nat_lit 12), Int.ofNat (nat_lit 3)]
  S2 := [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 2), Int.negSucc (nat_lit 5), Int.negSucc (nat_lit 2)]

def cop1_p7 : CoprimeCert where
  p := 7
  P1 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 0), [nat_lit 1]), (Int.negSucc (nat_lit 2), [nat_lit 2]), (Int.ofNat (nat_lit 3), [nat_lit 3]), (Int.negSucc (nat_lit 7), [nat_lit 4]), (Int.negSucc (nat_lit 5), [nat_lit 5]), (Int.ofNat (nat_lit 4), [nat_lit 6])]
  P2 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 3), [nat_lit 1]), (Int.negSucc (nat_lit 3), [nat_lit 2]), (Int.ofNat (nat_lit 10), [nat_lit 3]), (Int.negSucc (nat_lit 23), [nat_lit 4]), (Int.ofNat (nat_lit 10), [nat_lit 5]), (Int.negSucc (nat_lit 0), [nat_lit 6])]
  G1 := [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 2), Int.ofNat (nat_lit 1)]
  S1 := [Int.negSucc (nat_lit 2), Int.ofNat (nat_lit 3), Int.negSucc (nat_lit 7), Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 4)]
  S2 := [Int.negSucc (nat_lit 0), Int.ofNat (nat_lit 1), Int.negSucc (nat_lit 2), Int.ofNat (nat_lit 7), Int.negSucc (nat_lit 0)]

def common1_p7 : CoprimeCert where
  p := 7
  P1 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 0), [nat_lit 1]), (Int.negSucc (nat_lit 5), [nat_lit 2]), (Int.ofNat (nat_lit 1), [nat_lit 3]), (Int.negSucc (nat_lit 10), [nat_lit 4]), (Int.negSucc (nat_lit 0), [nat_lit 5]), (Int.ofNat (nat_lit 1), [nat_lit 6])]
  P2 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.negSucc (nat_lit 17), [nat_lit 1]), (Int.negSucc (nat_lit 8), [nat_lit 2]), (Int.ofNat (nat_lit 47), [nat_lit 3]), (Int.ofNat (nat_lit 1), [nat_lit 4]), (Int.negSucc (nat_lit 4), [nat_lit 5])]
  G1 := [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 2), Int.ofNat (nat_lit 1)]
  S1 := [Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 1), Int.negSucc (nat_lit 10), Int.negSucc (nat_lit 0), Int.ofNat (nat_lit 1)]
  S2 := [Int.ofNat (nat_lit 6), Int.ofNat (nat_lit 5), Int.negSucc (nat_lit 13), Int.negSucc (nat_lit 4)]

def cop2_p3 : CoprimeCert where
  p := 3
  P1 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 0), [nat_lit 1]), (Int.negSucc (nat_lit 0), [nat_lit 2]), (Int.negSucc (nat_lit 6), [nat_lit 3]), (Int.ofNat (nat_lit 9), [nat_lit 4]), (Int.ofNat (nat_lit 6), [nat_lit 5]), (Int.ofNat (nat_lit 2), [nat_lit 6])]
  P2 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.negSucc (nat_lit 14), [nat_lit 1]), (Int.ofNat (nat_lit 20), [nat_lit 2]), (Int.negSucc (nat_lit 10), [nat_lit 3]), (Int.ofNat (nat_lit 17), [nat_lit 4]), (Int.negSucc (nat_lit 16), [nat_lit 5]), (Int.ofNat (nat_lit 4), [nat_lit 6])]
  G1 := [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 2), Int.ofNat (nat_lit 1)]
  S1 := [Int.negSucc (nat_lit 0), Int.negSucc (nat_lit 6), Int.ofNat (nat_lit 9), Int.ofNat (nat_lit 6), Int.ofNat (nat_lit 2)]
  S2 := [Int.ofNat (nat_lit 5), Int.negSucc (nat_lit 4), Int.ofNat (nat_lit 2), Int.negSucc (nat_lit 4), Int.ofNat (nat_lit 4)]

def cop3_p65521 : CoprimeCert where
  p := 65521
  P1 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 0), [nat_lit 1]), (Int.ofNat (nat_lit 3), [nat_lit 2]), (Int.ofNat (nat_lit 3), [nat_lit 3]), (Int.negSucc (nat_lit 3), [nat_lit 4]), (Int.ofNat (nat_lit 3), [nat_lit 5]), (Int.ofNat (nat_lit 4), [nat_lit 6])]
  P2 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.negSucc (nat_lit 26), [nat_lit 1]), (Int.negSucc (nat_lit 8), [nat_lit 2]), (Int.negSucc (nat_lit 17), [nat_lit 3]), (Int.ofNat (nat_lit 2), [nat_lit 4]), (Int.negSucc (nat_lit 9), [nat_lit 5]), (Int.ofNat (nat_lit 4), [nat_lit 6])]
  G1 := [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 2), Int.ofNat (nat_lit 1)]
  S1 := [Int.ofNat (nat_lit 3), Int.ofNat (nat_lit 3), Int.negSucc (nat_lit 3), Int.ofNat (nat_lit 3), Int.ofNat (nat_lit 4)]
  S2 := [Int.ofNat (nat_lit 9), Int.ofNat (nat_lit 6), Int.ofNat (nat_lit 8), Int.ofNat (nat_lit 2), Int.ofNat (nat_lit 4)]

def common3_p65521 : CoprimeCert where
  p := 65521
  P1 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 0), [nat_lit 1]), (Int.negSucc (nat_lit 4), [nat_lit 2]), (Int.negSucc (nat_lit 0), [nat_lit 3]), (Int.ofNat (nat_lit 5), [nat_lit 4]), (Int.ofNat (nat_lit 2), [nat_lit 5]), (Int.ofNat (nat_lit 1), [nat_lit 6])]
  P2 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 12), [nat_lit 1]), (Int.ofNat (nat_lit 20), [nat_lit 2]), (Int.ofNat (nat_lit 19), [nat_lit 3]), (Int.ofNat (nat_lit 6), [nat_lit 4]), (Int.negSucc (nat_lit 4), [nat_lit 5])]
  G1 := [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 2), Int.ofNat (nat_lit 1)]
  S1 := [Int.negSucc (nat_lit 4), Int.negSucc (nat_lit 0), Int.ofNat (nat_lit 5), Int.ofNat (nat_lit 2), Int.ofNat (nat_lit 1)]
  S2 := [Int.negSucc (nat_lit 3), Int.negSucc (nat_lit 7), Int.negSucc (nat_lit 8), Int.negSucc (nat_lit 4)]

def cop4_p5 : CoprimeCert where
  p := 5
  P1 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 0), [nat_lit 1]), (Int.negSucc (nat_lit 0), [nat_lit 2]), (Int.ofNat (nat_lit 7), [nat_lit 3]), (Int.ofNat (nat_lit 3), [nat_lit 4]), (Int.negSucc (nat_lit 5), [nat_lit 5]), (Int.ofNat (nat_lit 4), [nat_lit 6])]
  P2 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 9), [nat_lit 1]), (Int.negSucc (nat_lit 17), [nat_lit 2]), (Int.negSucc (nat_lit 0), [nat_lit 3]), (Int.ofNat (nat_lit 8), [nat_lit 4]), (Int.negSucc (nat_lit 22), [nat_lit 5]), (Int.ofNat (nat_lit 7), [nat_lit 6])]
  G1 := [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 2), Int.ofNat (nat_lit 1)]
  S1 := [Int.negSucc (nat_lit 0), Int.ofNat (nat_lit 7), Int.ofNat (nat_lit 3), Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 4)]
  S2 := [Int.negSucc (nat_lit 2), Int.ofNat (nat_lit 5), Int.ofNat (nat_lit 2), Int.negSucc (nat_lit 1), Int.ofNat (nat_lit 7)]

def common4_p5 : CoprimeCert where
  p := 5
  P1 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 0), [nat_lit 1]), (Int.ofNat (nat_lit 5), [nat_lit 2]), (Int.negSucc (nat_lit 7), [nat_lit 3]), (Int.negSucc (nat_lit 0), [nat_lit 4]), (Int.negSucc (nat_lit 6), [nat_lit 5]), (Int.ofNat (nat_lit 2), [nat_lit 6])]
  P2 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 12), [nat_lit 1]), (Int.negSucc (nat_lit 15), [nat_lit 2]), (Int.negSucc (nat_lit 22), [nat_lit 3]), (Int.ofNat (nat_lit 15), [nat_lit 4]), (Int.negSucc (nat_lit 1), [nat_lit 5])]
  G1 := [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 2), Int.ofNat (nat_lit 1)]
  S1 := [Int.ofNat (nat_lit 5), Int.negSucc (nat_lit 7), Int.negSucc (nat_lit 0), Int.negSucc (nat_lit 6), Int.ofNat (nat_lit 2)]
  S2 := [Int.negSucc (nat_lit 3), Int.ofNat (nat_lit 4), Int.ofNat (nat_lit 9), Int.negSucc (nat_lit 1)]

def common_lcS2_0modp : CoprimeCert where
  p := 7
  P1 := [(Int.ofNat (nat_lit 3), [nat_lit 0]), (Int.ofNat (nat_lit 6), [nat_lit 1]), (Int.ofNat (nat_lit 1), [nat_lit 2]), (Int.ofNat (nat_lit 2), [nat_lit 3])]
  P2 := [(Int.negSucc (nat_lit 1), [nat_lit 0]), (Int.negSucc (nat_lit 16), [nat_lit 1]), (Int.negSucc (nat_lit 18), [nat_lit 2]), (Int.ofNat (nat_lit 14), [nat_lit 3])]
  G1 := [Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 1)]
  S1 := [Int.ofNat (nat_lit 3), Int.ofNat (nat_lit 6), Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 2)]
  S2 := [Int.negSucc (nat_lit 1), Int.negSucc (nat_lit 16), Int.negSucc (nat_lit 18), Int.ofNat (nat_lit 14)]

def S2zero_S1const : CoprimeCert where
  p := 65521
  P1 := [(Int.ofNat (nat_lit 5), [nat_lit 0])]
  P2 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 0), [nat_lit 1]), (Int.ofNat (nat_lit 0), [nat_lit 2]), (Int.ofNat (nat_lit 0), [nat_lit 3])]
  G1 := [Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 1)]
  S1 := [Int.ofNat (nat_lit 5)]
  S2 := [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)]

def S2zero_S1lin : CoprimeCert where
  p := 65521
  P1 := [(Int.ofNat (nat_lit 5), [nat_lit 0]), (Int.ofNat (nat_lit 1), [nat_lit 1])]
  P2 := [(Int.ofNat (nat_lit 0), [nat_lit 0]), (Int.ofNat (nat_lit 0), [nat_lit 1])]
  G1 := [Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 1)]
  S1 := [Int.ofNat (nat_lit 5), Int.ofNat (nat_lit 1)]
  S2 := [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)]

def S2empty_S1const : CoprimeCert where
  p := 65521
  P1 := [(Int.negSucc (nat_lit 5), [nat_lit 0])]
  P2 := [(Int.ofNat (nat_lit 0), [nat_lit 0])]
  G1 := [Int.ofNat (nat_lit 2)]
  G2 := [Int.ofNat (nat_lit 7)]
  S1 := [Int.negSucc (nat_lit 2)]
  S2 := []

def S1trail0 : CoprimeCert where
  p := 65521
  P1 := [(Int.ofNat (nat_lit 1), [nat_lit 0]), (Int.ofNat (nat_lit 1), [nat_lit 1]), (Int.ofNat (nat_lit 0), [nat_lit 2])]
  P2 := [(Int.ofNat (nat_lit 2), [nat_lit 0]), (Int.ofNat (nat_lit 1), [nat_lit 1])]
  G1 := [Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 1)]
  S1 := [Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 0)]
  S2 := [Int.ofNat (nat_lit 2), Int.ofNat (nat_lit 1)]

def lcS1_0modp : CoprimeCert where
  p := 7
  P1 := [(Int.ofNat (nat_lit 1), [nat_lit 0]), (Int.ofNat (nat_lit 7), [nat_lit 1])]
  P2 := [(Int.ofNat (nat_lit 2), [nat_lit 0]), (Int.ofNat (nat_lit 1), [nat_lit 1])]
  G1 := [Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 1)]
  S1 := [Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 7)]
  S2 := [Int.ofNat (nat_lit 2), Int.ofNat (nat_lit 1)]

def p15 : CoprimeCert where
  p := 15
  P1 := [(Int.ofNat (nat_lit 1), [nat_lit 0]), (Int.ofNat (nat_lit 1), [nat_lit 1])]
  P2 := [(Int.ofNat (nat_lit 2), [nat_lit 0]), (Int.ofNat (nat_lit 1), [nat_lit 1])]
  G1 := [Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 1)]
  S1 := [Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 1)]
  S2 := [Int.ofNat (nat_lit 2), Int.ofNat (nat_lit 1)]

def prod_bad : CoprimeCert where
  p := 65521
  P1 := [(Int.ofNat (nat_lit 1), [nat_lit 0]), (Int.ofNat (nat_lit 0), [nat_lit 1]), (Int.ofNat (nat_lit 1), [nat_lit 2])]
  P2 := [(Int.ofNat (nat_lit 3), [nat_lit 0]), (Int.ofNat (nat_lit 1), [nat_lit 1])]
  G1 := [Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 1)]
  S1 := [Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1)]
  S2 := [Int.ofNat (nat_lit 2), Int.ofNat (nat_lit 1)]

def P1_zero_top : CoprimeCert where
  p := 65521
  P1 := [(Int.ofNat (nat_lit 1), [nat_lit 0]), (Int.ofNat (nat_lit 0), [nat_lit 1]), (Int.ofNat (nat_lit 1), [nat_lit 2]), (Int.ofNat (nat_lit 0), [nat_lit 3])]
  P2 := [(Int.ofNat (nat_lit 2), [nat_lit 0]), (Int.ofNat (nat_lit 1), [nat_lit 1])]
  G1 := [Int.ofNat (nat_lit 1)]
  G2 := [Int.ofNat (nat_lit 1)]
  S1 := [Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1)]
  S2 := [Int.ofNat (nat_lit 2), Int.ofNat (nat_lit 1)]

def minor0 : MinorCert where
  p := 65521
  ncols := 7
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 196563)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 22)), (nat_lit 6, Int.negSucc (nat_lit 131041))], [(nat_lit 0, Int.negSucc (nat_lit 8697816)), (nat_lit 1, Int.ofNat (nat_lit 65521)), (nat_lit 2, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.ofNat (nat_lit 65521)), (nat_lit 4, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 1321510)), (nat_lit 6, Int.negSucc (nat_lit 550910))], [(nat_lit 1, Int.ofNat (nat_lit 65521)), (nat_lit 5, Int.ofNat (nat_lit 28)), (nat_lit 6, Int.negSucc (nat_lit 9439738))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 4, Int.ofNat (nat_lit 65521)), (nat_lit 5, Int.negSucc (nat_lit 131041))], [(nat_lit 0, Int.ofNat (nat_lit 65521)), (nat_lit 1, Int.negSucc (nat_lit 9681532)), (nat_lit 2, Int.ofNat (nat_lit 65521)), (nat_lit 3, Int.negSucc (nat_lit 122911)), (nat_lit 4, Int.ofNat (nat_lit 3918913)), (nat_lit 5, Int.negSucc (nat_lit 131041)), (nat_lit 6, Int.ofNat (nat_lit 7611401))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.negSucc (nat_lit 4197256)), (nat_lit 4, Int.ofNat (nat_lit 65521))], [(nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 4, Int.negSucc (nat_lit 10)), (nat_lit 5, Int.negSucc (nat_lit 131041)), (nat_lit 6, Int.negSucc (nat_lit 131041))], [(nat_lit 1, Int.ofNat (nat_lit 21)), (nat_lit 2, Int.ofNat (nat_lit 65521)), (nat_lit 3, Int.ofNat (nat_lit 8347457)), (nat_lit 4, Int.negSucc (nat_lit 25)), (nat_lit 5, Int.negSucc (nat_lit 45))]]
  rowSel := [0, 1, 2, 6, 7]
  omitCols := [2, 3]
  cps := [(1, [nat_lit 1460654209013358754524306475421922381918705327671, nat_lit 624420865558857448250148327991525769031506612, nat_lit 6899008227207181300580609993557250021210817699689972278269912138414330, nat_lit 10443787964605519492160455753915390584891180531178170823525969839169215130333902427658048]), (2, [nat_lit 1460654209013358754524306475421922381918705327671, nat_lit 624420865558857448250148327991525769031506612])]

def minor0_badcp : MinorCert where
  p := 65521
  ncols := 7
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 196563)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 22)), (nat_lit 6, Int.negSucc (nat_lit 131041))], [(nat_lit 0, Int.negSucc (nat_lit 8697816)), (nat_lit 1, Int.ofNat (nat_lit 65521)), (nat_lit 2, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.ofNat (nat_lit 65521)), (nat_lit 4, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 1321510)), (nat_lit 6, Int.negSucc (nat_lit 550910))], [(nat_lit 1, Int.ofNat (nat_lit 65521)), (nat_lit 5, Int.ofNat (nat_lit 28)), (nat_lit 6, Int.negSucc (nat_lit 9439738))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 4, Int.ofNat (nat_lit 65521)), (nat_lit 5, Int.negSucc (nat_lit 131041))], [(nat_lit 0, Int.ofNat (nat_lit 65521)), (nat_lit 1, Int.negSucc (nat_lit 9681532)), (nat_lit 2, Int.ofNat (nat_lit 65521)), (nat_lit 3, Int.negSucc (nat_lit 122911)), (nat_lit 4, Int.ofNat (nat_lit 3918913)), (nat_lit 5, Int.negSucc (nat_lit 131041)), (nat_lit 6, Int.ofNat (nat_lit 7611401))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.negSucc (nat_lit 4197256)), (nat_lit 4, Int.ofNat (nat_lit 65521))], [(nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 4, Int.negSucc (nat_lit 10)), (nat_lit 5, Int.negSucc (nat_lit 131041)), (nat_lit 6, Int.negSucc (nat_lit 131041))], [(nat_lit 1, Int.ofNat (nat_lit 21)), (nat_lit 2, Int.ofNat (nat_lit 65521)), (nat_lit 3, Int.ofNat (nat_lit 8347457)), (nat_lit 4, Int.negSucc (nat_lit 25)), (nat_lit 5, Int.negSucc (nat_lit 45))]]
  rowSel := [0, 1, 2, 6, 7]
  omitCols := [2, 3]
  cps := [(1, [nat_lit 1460654209013358754524306475421922381918705327671, nat_lit 624420865558857448250148327991525769031506612, nat_lit 6899008227207181300580609993557250021210817699689972278269912138414330, nat_lit 10443787964605519492160455753915390584891180531178170823525969839169215130333902427658048]), (2, [nat_lit 1460654209013358754524306475421922381918705327672, nat_lit 624420865558857448250148327991525769031506612])]

def minor0_badsteps : MinorCert where
  p := 65521
  ncols := 7
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 196563)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 22)), (nat_lit 6, Int.negSucc (nat_lit 131041))], [(nat_lit 0, Int.negSucc (nat_lit 8697816)), (nat_lit 1, Int.ofNat (nat_lit 65521)), (nat_lit 2, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.ofNat (nat_lit 65521)), (nat_lit 4, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 1321510)), (nat_lit 6, Int.negSucc (nat_lit 550910))], [(nat_lit 1, Int.ofNat (nat_lit 65521)), (nat_lit 5, Int.ofNat (nat_lit 28)), (nat_lit 6, Int.negSucc (nat_lit 9439738))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 4, Int.ofNat (nat_lit 65521)), (nat_lit 5, Int.negSucc (nat_lit 131041))], [(nat_lit 0, Int.ofNat (nat_lit 65521)), (nat_lit 1, Int.negSucc (nat_lit 9681532)), (nat_lit 2, Int.ofNat (nat_lit 65521)), (nat_lit 3, Int.negSucc (nat_lit 122911)), (nat_lit 4, Int.ofNat (nat_lit 3918913)), (nat_lit 5, Int.negSucc (nat_lit 131041)), (nat_lit 6, Int.ofNat (nat_lit 7611401))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.negSucc (nat_lit 4197256)), (nat_lit 4, Int.ofNat (nat_lit 65521))], [(nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 4, Int.negSucc (nat_lit 10)), (nat_lit 5, Int.negSucc (nat_lit 131041)), (nat_lit 6, Int.negSucc (nat_lit 131041))], [(nat_lit 1, Int.ofNat (nat_lit 21)), (nat_lit 2, Int.ofNat (nat_lit 65521)), (nat_lit 3, Int.ofNat (nat_lit 8347457)), (nat_lit 4, Int.negSucc (nat_lit 25)), (nat_lit 5, Int.negSucc (nat_lit 45))]]
  rowSel := [0, 1, 2, 6, 7]
  omitCols := [2, 3]
  cps := [(2, [nat_lit 1460654209013358754524306475421922381918705327671, nat_lit 624420865558857448250148327991525769031506612, nat_lit 6899008227207181300580609993557250021210817699689972278269912138414330, nat_lit 10443787964605519492160455753915390584891180531178170823525969839169215130333902427658048]), (1, [nat_lit 1460654209013358754524306475421922381918705327671, nat_lit 624420865558857448250148327991525769031506612])]

def minor0_sing : MinorCert where
  p := 65521
  ncols := 7
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 196563)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 22)), (nat_lit 6, Int.negSucc (nat_lit 131041))], [(nat_lit 0, Int.negSucc (nat_lit 8697816)), (nat_lit 1, Int.ofNat (nat_lit 65521)), (nat_lit 2, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.ofNat (nat_lit 65521)), (nat_lit 4, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 1321510)), (nat_lit 6, Int.negSucc (nat_lit 550910))], [(nat_lit 1, Int.ofNat (nat_lit 65521)), (nat_lit 5, Int.ofNat (nat_lit 28)), (nat_lit 6, Int.negSucc (nat_lit 9439738))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 4, Int.ofNat (nat_lit 65521)), (nat_lit 5, Int.negSucc (nat_lit 131041))], [(nat_lit 0, Int.ofNat (nat_lit 65521)), (nat_lit 1, Int.negSucc (nat_lit 9681532)), (nat_lit 2, Int.ofNat (nat_lit 65521)), (nat_lit 3, Int.negSucc (nat_lit 122911)), (nat_lit 4, Int.ofNat (nat_lit 3918913)), (nat_lit 5, Int.negSucc (nat_lit 131041)), (nat_lit 6, Int.ofNat (nat_lit 7611401))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.negSucc (nat_lit 4197256)), (nat_lit 4, Int.ofNat (nat_lit 65521))], [(nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 4, Int.negSucc (nat_lit 10)), (nat_lit 5, Int.negSucc (nat_lit 131041)), (nat_lit 6, Int.negSucc (nat_lit 131041))], [(nat_lit 0, Int.ofNat (nat_lit 262084)), (nat_lit 1, Int.negSucc (nat_lit 65520)), (nat_lit 4, Int.ofNat (nat_lit 131042)), (nat_lit 5, Int.ofNat (nat_lit 196540)), (nat_lit 6, Int.negSucc (nat_lit 327604))]]
  rowSel := [0, 1, 2, 6, 7]
  omitCols := [2, 3]
  cps := []

def minor1 : MinorCert where
  p := 32771
  ncols := 7
  rows := [[(nat_lit 0, Int.negSucc (nat_lit 65541)), (nat_lit 1, Int.ofNat (nat_lit 98313)), (nat_lit 2, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 4727467)), (nat_lit 5, Int.negSucc (nat_lit 65541)), (nat_lit 6, Int.ofNat (nat_lit 32771))], [(nat_lit 0, Int.ofNat (nat_lit 5782510)), (nat_lit 1, Int.negSucc (nat_lit 6190733)), (nat_lit 2, Int.ofNat (nat_lit 7111698)), (nat_lit 3, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.ofNat (nat_lit 32771)), (nat_lit 5, Int.negSucc (nat_lit 65541))], [(nat_lit 0, Int.ofNat (nat_lit 4952279)), (nat_lit 1, Int.negSucc (nat_lit 65541)), (nat_lit 2, Int.ofNat (nat_lit 32771)), (nat_lit 3, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 65541)), (nat_lit 5, Int.negSucc (nat_lit 3334673)), (nat_lit 6, Int.negSucc (nat_lit 1504647))], [(nat_lit 2, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 2423268)), (nat_lit 6, Int.ofNat (nat_lit 1030651))], [(nat_lit 1, Int.negSucc (nat_lit 65541)), (nat_lit 2, Int.ofNat (nat_lit 9744448)), (nat_lit 3, Int.ofNat (nat_lit 970875)), (nat_lit 5, Int.ofNat (nat_lit 4747189)), (nat_lit 6, Int.negSucc (nat_lit 65541))], [(nat_lit 2, Int.ofNat (nat_lit 32771)), (nat_lit 3, Int.ofNat (nat_lit 14)), (nat_lit 4, Int.ofNat (nat_lit 32771)), (nat_lit 6, Int.ofNat (nat_lit 32771))], [(nat_lit 0, Int.negSucc (nat_lit 65541)), (nat_lit 1, Int.negSucc (nat_lit 263423)), (nat_lit 2, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 65541))], [(nat_lit 0, Int.negSucc (nat_lit 65541)), (nat_lit 2, Int.negSucc (nat_lit 43)), (nat_lit 3, Int.ofNat (nat_lit 32771)), (nat_lit 4, Int.ofNat (nat_lit 32771)), (nat_lit 6, Int.ofNat (nat_lit 32771))]]
  rowSel := [0, 1, 4, 5, 7]
  omitCols := [0, 6]
  cps := [(1, [nat_lit 542510228444654469164139418418716690355985587764, nat_lit 5699821612492564705744996532986585767633622430544360372174612091082744112817162018443254428, nat_lit 1474372083359800613770852387571386052464531335607687557560353716432, nat_lit 16275897557983087437819194835101005633967628447144798748674064571782430858729179781070329601]), (2, [nat_lit 542510228444654469164139418418716690355985587764, nat_lit 65078932500426580689970634])]

def minor1_badcp : MinorCert where
  p := 32771
  ncols := 7
  rows := [[(nat_lit 0, Int.negSucc (nat_lit 65541)), (nat_lit 1, Int.ofNat (nat_lit 98313)), (nat_lit 2, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 4727467)), (nat_lit 5, Int.negSucc (nat_lit 65541)), (nat_lit 6, Int.ofNat (nat_lit 32771))], [(nat_lit 0, Int.ofNat (nat_lit 5782510)), (nat_lit 1, Int.negSucc (nat_lit 6190733)), (nat_lit 2, Int.ofNat (nat_lit 7111698)), (nat_lit 3, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.ofNat (nat_lit 32771)), (nat_lit 5, Int.negSucc (nat_lit 65541))], [(nat_lit 0, Int.ofNat (nat_lit 4952279)), (nat_lit 1, Int.negSucc (nat_lit 65541)), (nat_lit 2, Int.ofNat (nat_lit 32771)), (nat_lit 3, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 65541)), (nat_lit 5, Int.negSucc (nat_lit 3334673)), (nat_lit 6, Int.negSucc (nat_lit 1504647))], [(nat_lit 2, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 2423268)), (nat_lit 6, Int.ofNat (nat_lit 1030651))], [(nat_lit 1, Int.negSucc (nat_lit 65541)), (nat_lit 2, Int.ofNat (nat_lit 9744448)), (nat_lit 3, Int.ofNat (nat_lit 970875)), (nat_lit 5, Int.ofNat (nat_lit 4747189)), (nat_lit 6, Int.negSucc (nat_lit 65541))], [(nat_lit 2, Int.ofNat (nat_lit 32771)), (nat_lit 3, Int.ofNat (nat_lit 14)), (nat_lit 4, Int.ofNat (nat_lit 32771)), (nat_lit 6, Int.ofNat (nat_lit 32771))], [(nat_lit 0, Int.negSucc (nat_lit 65541)), (nat_lit 1, Int.negSucc (nat_lit 263423)), (nat_lit 2, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 65541))], [(nat_lit 0, Int.negSucc (nat_lit 65541)), (nat_lit 2, Int.negSucc (nat_lit 43)), (nat_lit 3, Int.ofNat (nat_lit 32771)), (nat_lit 4, Int.ofNat (nat_lit 32771)), (nat_lit 6, Int.ofNat (nat_lit 32771))]]
  rowSel := [0, 1, 4, 5, 7]
  omitCols := [0, 6]
  cps := [(1, [nat_lit 542510228444654469164139418418716690355985587764, nat_lit 5699821612492564705744996532986585767633622430544360372174612091082744112817162018443254428, nat_lit 1474372083359800613770852387571386052464531335607687557560353716432, nat_lit 16275897557983087437819194835101005633967628447144798748674064571782430858729179781070329601]), (2, [nat_lit 542510228444654469164139418418716690355985587765, nat_lit 65078932500426580689970634])]

def minor1_badsteps : MinorCert where
  p := 32771
  ncols := 7
  rows := [[(nat_lit 0, Int.negSucc (nat_lit 65541)), (nat_lit 1, Int.ofNat (nat_lit 98313)), (nat_lit 2, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 4727467)), (nat_lit 5, Int.negSucc (nat_lit 65541)), (nat_lit 6, Int.ofNat (nat_lit 32771))], [(nat_lit 0, Int.ofNat (nat_lit 5782510)), (nat_lit 1, Int.negSucc (nat_lit 6190733)), (nat_lit 2, Int.ofNat (nat_lit 7111698)), (nat_lit 3, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.ofNat (nat_lit 32771)), (nat_lit 5, Int.negSucc (nat_lit 65541))], [(nat_lit 0, Int.ofNat (nat_lit 4952279)), (nat_lit 1, Int.negSucc (nat_lit 65541)), (nat_lit 2, Int.ofNat (nat_lit 32771)), (nat_lit 3, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 65541)), (nat_lit 5, Int.negSucc (nat_lit 3334673)), (nat_lit 6, Int.negSucc (nat_lit 1504647))], [(nat_lit 2, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 2423268)), (nat_lit 6, Int.ofNat (nat_lit 1030651))], [(nat_lit 1, Int.negSucc (nat_lit 65541)), (nat_lit 2, Int.ofNat (nat_lit 9744448)), (nat_lit 3, Int.ofNat (nat_lit 970875)), (nat_lit 5, Int.ofNat (nat_lit 4747189)), (nat_lit 6, Int.negSucc (nat_lit 65541))], [(nat_lit 2, Int.ofNat (nat_lit 32771)), (nat_lit 3, Int.ofNat (nat_lit 14)), (nat_lit 4, Int.ofNat (nat_lit 32771)), (nat_lit 6, Int.ofNat (nat_lit 32771))], [(nat_lit 0, Int.negSucc (nat_lit 65541)), (nat_lit 1, Int.negSucc (nat_lit 263423)), (nat_lit 2, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 65541))], [(nat_lit 0, Int.negSucc (nat_lit 65541)), (nat_lit 2, Int.negSucc (nat_lit 43)), (nat_lit 3, Int.ofNat (nat_lit 32771)), (nat_lit 4, Int.ofNat (nat_lit 32771)), (nat_lit 6, Int.ofNat (nat_lit 32771))]]
  rowSel := [0, 1, 4, 5, 7]
  omitCols := [0, 6]
  cps := [(2, [nat_lit 542510228444654469164139418418716690355985587764, nat_lit 5699821612492564705744996532986585767633622430544360372174612091082744112817162018443254428, nat_lit 1474372083359800613770852387571386052464531335607687557560353716432, nat_lit 16275897557983087437819194835101005633967628447144798748674064571782430858729179781070329601]), (1, [nat_lit 542510228444654469164139418418716690355985587764, nat_lit 65078932500426580689970634])]

def minor1_sing : MinorCert where
  p := 32771
  ncols := 7
  rows := [[(nat_lit 0, Int.negSucc (nat_lit 65541)), (nat_lit 1, Int.ofNat (nat_lit 98313)), (nat_lit 2, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 4727467)), (nat_lit 5, Int.negSucc (nat_lit 65541)), (nat_lit 6, Int.ofNat (nat_lit 32771))], [(nat_lit 0, Int.ofNat (nat_lit 5782510)), (nat_lit 1, Int.negSucc (nat_lit 6190733)), (nat_lit 2, Int.ofNat (nat_lit 7111698)), (nat_lit 3, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.ofNat (nat_lit 32771)), (nat_lit 5, Int.negSucc (nat_lit 65541))], [(nat_lit 0, Int.ofNat (nat_lit 4952279)), (nat_lit 1, Int.negSucc (nat_lit 65541)), (nat_lit 2, Int.ofNat (nat_lit 32771)), (nat_lit 3, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 65541)), (nat_lit 5, Int.negSucc (nat_lit 3334673)), (nat_lit 6, Int.negSucc (nat_lit 1504647))], [(nat_lit 2, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 2423268)), (nat_lit 6, Int.ofNat (nat_lit 1030651))], [(nat_lit 1, Int.negSucc (nat_lit 65541)), (nat_lit 2, Int.ofNat (nat_lit 9744448)), (nat_lit 3, Int.ofNat (nat_lit 970875)), (nat_lit 5, Int.ofNat (nat_lit 4747189)), (nat_lit 6, Int.negSucc (nat_lit 65541))], [(nat_lit 2, Int.ofNat (nat_lit 32771)), (nat_lit 3, Int.ofNat (nat_lit 14)), (nat_lit 4, Int.ofNat (nat_lit 32771)), (nat_lit 6, Int.ofNat (nat_lit 32771))], [(nat_lit 0, Int.negSucc (nat_lit 65541)), (nat_lit 1, Int.negSucc (nat_lit 263423)), (nat_lit 2, Int.negSucc (nat_lit 65541)), (nat_lit 4, Int.negSucc (nat_lit 65541))], [(nat_lit 0, Int.ofNat (nat_lit 32771)), (nat_lit 1, Int.ofNat (nat_lit 131084)), (nat_lit 2, Int.ofNat (nat_lit 32771)), (nat_lit 3, Int.negSucc (nat_lit 32770)), (nat_lit 4, Int.negSucc (nat_lit 4629154)), (nat_lit 6, Int.negSucc (nat_lit 65541))]]
  rowSel := [0, 1, 4, 5, 7]
  omitCols := [0, 6]
  cps := []

def minor2 : MinorCert where
  p := 65519
  ncols := 7
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 65519)), (nat_lit 1, Int.ofNat (nat_lit 65519)), (nat_lit 2, Int.negSucc (nat_lit 131037)), (nat_lit 3, Int.ofNat (nat_lit 65519)), (nat_lit 5, Int.ofNat (nat_lit 7831233))], [(nat_lit 0, Int.ofNat (nat_lit 196557)), (nat_lit 1, Int.ofNat (nat_lit 65519)), (nat_lit 2, Int.ofNat (nat_lit 30)), (nat_lit 3, Int.ofNat (nat_lit 65519)), (nat_lit 4, Int.negSucc (nat_lit 30)), (nat_lit 5, Int.ofNat (nat_lit 65519)), (nat_lit 6, Int.negSucc (nat_lit 131037))], [(nat_lit 1, Int.ofNat (nat_lit 44)), (nat_lit 2, Int.negSucc (nat_lit 131037)), (nat_lit 3, Int.ofNat (nat_lit 4979331)), (nat_lit 4, Int.ofNat (nat_lit 65519))], [(nat_lit 0, Int.negSucc (nat_lit 6408777)), (nat_lit 1, Int.ofNat (nat_lit 65519)), (nat_lit 5, Int.negSucc (nat_lit 131037))], [(nat_lit 0, Int.negSucc (nat_lit 3581570)), (nat_lit 2, Int.ofNat (nat_lit 9271904)), (nat_lit 3, Int.negSucc (nat_lit 131037)), (nat_lit 5, Int.negSucc (nat_lit 6243986)), (nat_lit 6, Int.negSucc (nat_lit 131037))], [(nat_lit 0, Int.ofNat (nat_lit 19)), (nat_lit 2, Int.ofNat (nat_lit 65519)), (nat_lit 3, Int.negSucc (nat_lit 3225461)), (nat_lit 4, Int.negSucc (nat_lit 131037))], [(nat_lit 0, Int.ofNat (nat_lit 5865529)), (nat_lit 1, Int.ofNat (nat_lit 4)), (nat_lit 2, Int.ofNat (nat_lit 5521885)), (nat_lit 4, Int.negSucc (nat_lit 131037)), (nat_lit 5, Int.negSucc (nat_lit 131037)), (nat_lit 6, Int.ofNat (nat_lit 65519))], [(nat_lit 0, Int.ofNat (nat_lit 3468907)), (nat_lit 1, Int.negSucc (nat_lit 3945018)), (nat_lit 3, Int.negSucc (nat_lit 845862)), (nat_lit 4, Int.negSucc (nat_lit 9779996)), (nat_lit 5, Int.negSucc (nat_lit 2046463))]]
  rowSel := [1, 2, 4, 5, 6]
  omitCols := [5, 6]
  cps := [(1, [nat_lit 3159368750056715600937540830510112969567162120352703504955083890231, nat_lit 21882222402030612254836818918460116964421529237623754661317610268488358707284128678558847, nat_lit 1518076684402251846251728379696128378646034752277747778224071276294021, nat_lit 11128602061141795691516647417461928190797933213691804220175485919994483170593598490370132582]), (2, [nat_lit 672255964009705634601848059249805583897661073577, nat_lit 1171837257947188654218480138155428977402357750084])]

def minor2_badcp : MinorCert where
  p := 65519
  ncols := 7
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 65519)), (nat_lit 1, Int.ofNat (nat_lit 65519)), (nat_lit 2, Int.negSucc (nat_lit 131037)), (nat_lit 3, Int.ofNat (nat_lit 65519)), (nat_lit 5, Int.ofNat (nat_lit 7831233))], [(nat_lit 0, Int.ofNat (nat_lit 196557)), (nat_lit 1, Int.ofNat (nat_lit 65519)), (nat_lit 2, Int.ofNat (nat_lit 30)), (nat_lit 3, Int.ofNat (nat_lit 65519)), (nat_lit 4, Int.negSucc (nat_lit 30)), (nat_lit 5, Int.ofNat (nat_lit 65519)), (nat_lit 6, Int.negSucc (nat_lit 131037))], [(nat_lit 1, Int.ofNat (nat_lit 44)), (nat_lit 2, Int.negSucc (nat_lit 131037)), (nat_lit 3, Int.ofNat (nat_lit 4979331)), (nat_lit 4, Int.ofNat (nat_lit 65519))], [(nat_lit 0, Int.negSucc (nat_lit 6408777)), (nat_lit 1, Int.ofNat (nat_lit 65519)), (nat_lit 5, Int.negSucc (nat_lit 131037))], [(nat_lit 0, Int.negSucc (nat_lit 3581570)), (nat_lit 2, Int.ofNat (nat_lit 9271904)), (nat_lit 3, Int.negSucc (nat_lit 131037)), (nat_lit 5, Int.negSucc (nat_lit 6243986)), (nat_lit 6, Int.negSucc (nat_lit 131037))], [(nat_lit 0, Int.ofNat (nat_lit 19)), (nat_lit 2, Int.ofNat (nat_lit 65519)), (nat_lit 3, Int.negSucc (nat_lit 3225461)), (nat_lit 4, Int.negSucc (nat_lit 131037))], [(nat_lit 0, Int.ofNat (nat_lit 5865529)), (nat_lit 1, Int.ofNat (nat_lit 4)), (nat_lit 2, Int.ofNat (nat_lit 5521885)), (nat_lit 4, Int.negSucc (nat_lit 131037)), (nat_lit 5, Int.negSucc (nat_lit 131037)), (nat_lit 6, Int.ofNat (nat_lit 65519))], [(nat_lit 0, Int.ofNat (nat_lit 3468907)), (nat_lit 1, Int.negSucc (nat_lit 3945018)), (nat_lit 3, Int.negSucc (nat_lit 845862)), (nat_lit 4, Int.negSucc (nat_lit 9779996)), (nat_lit 5, Int.negSucc (nat_lit 2046463))]]
  rowSel := [1, 2, 4, 5, 6]
  omitCols := [5, 6]
  cps := [(1, [nat_lit 3159368750056715600937540830510112969567162120352703504955083890231, nat_lit 21882222402030612254836818918460116964421529237623754661317610268488358707284128678558847, nat_lit 1518076684402251846251728379696128378646034752277747778224071276294021, nat_lit 11128602061141795691516647417461928190797933213691804220175485919994483170593598490370132582]), (2, [nat_lit 672255964009705634601848059249805583897661073578, nat_lit 1171837257947188654218480138155428977402357750084])]

def minor2_badsteps : MinorCert where
  p := 65519
  ncols := 7
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 65519)), (nat_lit 1, Int.ofNat (nat_lit 65519)), (nat_lit 2, Int.negSucc (nat_lit 131037)), (nat_lit 3, Int.ofNat (nat_lit 65519)), (nat_lit 5, Int.ofNat (nat_lit 7831233))], [(nat_lit 0, Int.ofNat (nat_lit 196557)), (nat_lit 1, Int.ofNat (nat_lit 65519)), (nat_lit 2, Int.ofNat (nat_lit 30)), (nat_lit 3, Int.ofNat (nat_lit 65519)), (nat_lit 4, Int.negSucc (nat_lit 30)), (nat_lit 5, Int.ofNat (nat_lit 65519)), (nat_lit 6, Int.negSucc (nat_lit 131037))], [(nat_lit 1, Int.ofNat (nat_lit 44)), (nat_lit 2, Int.negSucc (nat_lit 131037)), (nat_lit 3, Int.ofNat (nat_lit 4979331)), (nat_lit 4, Int.ofNat (nat_lit 65519))], [(nat_lit 0, Int.negSucc (nat_lit 6408777)), (nat_lit 1, Int.ofNat (nat_lit 65519)), (nat_lit 5, Int.negSucc (nat_lit 131037))], [(nat_lit 0, Int.negSucc (nat_lit 3581570)), (nat_lit 2, Int.ofNat (nat_lit 9271904)), (nat_lit 3, Int.negSucc (nat_lit 131037)), (nat_lit 5, Int.negSucc (nat_lit 6243986)), (nat_lit 6, Int.negSucc (nat_lit 131037))], [(nat_lit 0, Int.ofNat (nat_lit 19)), (nat_lit 2, Int.ofNat (nat_lit 65519)), (nat_lit 3, Int.negSucc (nat_lit 3225461)), (nat_lit 4, Int.negSucc (nat_lit 131037))], [(nat_lit 0, Int.ofNat (nat_lit 5865529)), (nat_lit 1, Int.ofNat (nat_lit 4)), (nat_lit 2, Int.ofNat (nat_lit 5521885)), (nat_lit 4, Int.negSucc (nat_lit 131037)), (nat_lit 5, Int.negSucc (nat_lit 131037)), (nat_lit 6, Int.ofNat (nat_lit 65519))], [(nat_lit 0, Int.ofNat (nat_lit 3468907)), (nat_lit 1, Int.negSucc (nat_lit 3945018)), (nat_lit 3, Int.negSucc (nat_lit 845862)), (nat_lit 4, Int.negSucc (nat_lit 9779996)), (nat_lit 5, Int.negSucc (nat_lit 2046463))]]
  rowSel := [1, 2, 4, 5, 6]
  omitCols := [5, 6]
  cps := [(2, [nat_lit 3159368750056715600937540830510112969567162120352703504955083890231, nat_lit 21882222402030612254836818918460116964421529237623754661317610268488358707284128678558847, nat_lit 1518076684402251846251728379696128378646034752277747778224071276294021, nat_lit 11128602061141795691516647417461928190797933213691804220175485919994483170593598490370132582]), (1, [nat_lit 672255964009705634601848059249805583897661073577, nat_lit 1171837257947188654218480138155428977402357750084])]

def minor2_sing : MinorCert where
  p := 65519
  ncols := 7
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 65519)), (nat_lit 1, Int.ofNat (nat_lit 65519)), (nat_lit 2, Int.negSucc (nat_lit 131037)), (nat_lit 3, Int.ofNat (nat_lit 65519)), (nat_lit 5, Int.ofNat (nat_lit 7831233))], [(nat_lit 0, Int.ofNat (nat_lit 196557)), (nat_lit 1, Int.ofNat (nat_lit 65519)), (nat_lit 2, Int.ofNat (nat_lit 30)), (nat_lit 3, Int.ofNat (nat_lit 65519)), (nat_lit 4, Int.negSucc (nat_lit 30)), (nat_lit 5, Int.ofNat (nat_lit 65519)), (nat_lit 6, Int.negSucc (nat_lit 131037))], [(nat_lit 1, Int.ofNat (nat_lit 44)), (nat_lit 2, Int.negSucc (nat_lit 131037)), (nat_lit 3, Int.ofNat (nat_lit 4979331)), (nat_lit 4, Int.ofNat (nat_lit 65519))], [(nat_lit 0, Int.negSucc (nat_lit 6408777)), (nat_lit 1, Int.ofNat (nat_lit 65519)), (nat_lit 5, Int.negSucc (nat_lit 131037))], [(nat_lit 0, Int.negSucc (nat_lit 3581570)), (nat_lit 2, Int.ofNat (nat_lit 9271904)), (nat_lit 3, Int.negSucc (nat_lit 131037)), (nat_lit 5, Int.negSucc (nat_lit 6243986)), (nat_lit 6, Int.negSucc (nat_lit 131037))], [(nat_lit 0, Int.ofNat (nat_lit 19)), (nat_lit 2, Int.ofNat (nat_lit 65519)), (nat_lit 3, Int.negSucc (nat_lit 3225461)), (nat_lit 4, Int.negSucc (nat_lit 131037))], [(nat_lit 0, Int.ofNat (nat_lit 327595)), (nat_lit 2, Int.ofNat (nat_lit 196587)), (nat_lit 3, Int.ofNat (nat_lit 262076)), (nat_lit 4, Int.negSucc (nat_lit 131068)), (nat_lit 5, Int.negSucc (nat_lit 131037))], [(nat_lit 0, Int.ofNat (nat_lit 3468907)), (nat_lit 1, Int.negSucc (nat_lit 3945018)), (nat_lit 3, Int.negSucc (nat_lit 845862)), (nat_lit 4, Int.negSucc (nat_lit 9779996)), (nat_lit 5, Int.negSucc (nat_lit 2046463))]]
  rowSel := [1, 2, 4, 5, 6]
  omitCols := [5, 6]
  cps := []

def minor3 : MinorCert where
  p := 65521
  ncols := 7
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 196563)), (nat_lit 1, Int.negSucc (nat_lit 38)), (nat_lit 3, Int.ofNat (nat_lit 65521)), (nat_lit 4, Int.negSucc (nat_lit 43))], [(nat_lit 0, Int.ofNat (nat_lit 65521)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 4, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.ofNat (nat_lit 7033147)), (nat_lit 6, Int.ofNat (nat_lit 65521))], [(nat_lit 1, Int.negSucc (nat_lit 11)), (nat_lit 2, Int.ofNat (nat_lit 65521)), (nat_lit 4, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 131041))], [(nat_lit 1, Int.ofNat (nat_lit 65521)), (nat_lit 6, Int.negSucc (nat_lit 131041))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.ofNat (nat_lit 26))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 46)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 131041)), (nat_lit 6, Int.ofNat (nat_lit 65521))], [(nat_lit 0, Int.negSucc (nat_lit 8863178)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 20)), (nat_lit 4, Int.negSucc (nat_lit 9008807))], [(nat_lit 0, Int.ofNat (nat_lit 65521)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 3910842))]]
  rowSel := [0, 2, 4, 5, 6]
  omitCols := [3, 6]
  cps := [(1, [nat_lit 32565720166585648901618740373150122251458071126697816597626073573252095521571476823735311927, nat_lit 32579147893968713140956935693850086414140781982583451621807354662293985489794048897794980989, nat_lit 122781528554610775612084, nat_lit 6895216984707113241859484944560637885647337476255552510264756943223034]), (2, [nat_lit 1449392332688100789837830937694234959358185190251, nat_lit 122781528554610775612084])]

def minor3_badcp : MinorCert where
  p := 65521
  ncols := 7
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 196563)), (nat_lit 1, Int.negSucc (nat_lit 38)), (nat_lit 3, Int.ofNat (nat_lit 65521)), (nat_lit 4, Int.negSucc (nat_lit 43))], [(nat_lit 0, Int.ofNat (nat_lit 65521)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 4, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.ofNat (nat_lit 7033147)), (nat_lit 6, Int.ofNat (nat_lit 65521))], [(nat_lit 1, Int.negSucc (nat_lit 11)), (nat_lit 2, Int.ofNat (nat_lit 65521)), (nat_lit 4, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 131041))], [(nat_lit 1, Int.ofNat (nat_lit 65521)), (nat_lit 6, Int.negSucc (nat_lit 131041))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.ofNat (nat_lit 26))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 46)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 131041)), (nat_lit 6, Int.ofNat (nat_lit 65521))], [(nat_lit 0, Int.negSucc (nat_lit 8863178)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 20)), (nat_lit 4, Int.negSucc (nat_lit 9008807))], [(nat_lit 0, Int.ofNat (nat_lit 65521)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 3910842))]]
  rowSel := [0, 2, 4, 5, 6]
  omitCols := [3, 6]
  cps := [(1, [nat_lit 32565720166585648901618740373150122251458071126697816597626073573252095521571476823735311927, nat_lit 32579147893968713140956935693850086414140781982583451621807354662293985489794048897794980989, nat_lit 122781528554610775612084, nat_lit 6895216984707113241859484944560637885647337476255552510264756943223034]), (2, [nat_lit 1449392332688100789837830937694234959358185190252, nat_lit 122781528554610775612084])]

def minor3_badsteps : MinorCert where
  p := 65521
  ncols := 7
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 196563)), (nat_lit 1, Int.negSucc (nat_lit 38)), (nat_lit 3, Int.ofNat (nat_lit 65521)), (nat_lit 4, Int.negSucc (nat_lit 43))], [(nat_lit 0, Int.ofNat (nat_lit 65521)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 4, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.ofNat (nat_lit 7033147)), (nat_lit 6, Int.ofNat (nat_lit 65521))], [(nat_lit 1, Int.negSucc (nat_lit 11)), (nat_lit 2, Int.ofNat (nat_lit 65521)), (nat_lit 4, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 131041))], [(nat_lit 1, Int.ofNat (nat_lit 65521)), (nat_lit 6, Int.negSucc (nat_lit 131041))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.ofNat (nat_lit 26))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 46)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 131041)), (nat_lit 6, Int.ofNat (nat_lit 65521))], [(nat_lit 0, Int.negSucc (nat_lit 8863178)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 20)), (nat_lit 4, Int.negSucc (nat_lit 9008807))], [(nat_lit 0, Int.ofNat (nat_lit 65521)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 3910842))]]
  rowSel := [0, 2, 4, 5, 6]
  omitCols := [3, 6]
  cps := [(2, [nat_lit 32565720166585648901618740373150122251458071126697816597626073573252095521571476823735311927, nat_lit 32579147893968713140956935693850086414140781982583451621807354662293985489794048897794980989, nat_lit 122781528554610775612084, nat_lit 6895216984707113241859484944560637885647337476255552510264756943223034]), (1, [nat_lit 1449392332688100789837830937694234959358185190251, nat_lit 122781528554610775612084])]

def minor3_sing : MinorCert where
  p := 65521
  ncols := 7
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 196563)), (nat_lit 1, Int.negSucc (nat_lit 38)), (nat_lit 3, Int.ofNat (nat_lit 65521)), (nat_lit 4, Int.negSucc (nat_lit 43))], [(nat_lit 0, Int.ofNat (nat_lit 65521)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 4, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.ofNat (nat_lit 7033147)), (nat_lit 6, Int.ofNat (nat_lit 65521))], [(nat_lit 1, Int.negSucc (nat_lit 11)), (nat_lit 2, Int.ofNat (nat_lit 65521)), (nat_lit 4, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 131041))], [(nat_lit 1, Int.ofNat (nat_lit 65521)), (nat_lit 6, Int.negSucc (nat_lit 131041))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.ofNat (nat_lit 26))], [(nat_lit 0, Int.negSucc (nat_lit 131041)), (nat_lit 2, Int.negSucc (nat_lit 46)), (nat_lit 3, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 131041)), (nat_lit 6, Int.ofNat (nat_lit 65521))], [(nat_lit 1, Int.ofNat (nat_lit 196524)), (nat_lit 4, Int.ofNat (nat_lit 130998)), (nat_lit 6, Int.ofNat (nat_lit 131042))], [(nat_lit 0, Int.ofNat (nat_lit 65521)), (nat_lit 1, Int.negSucc (nat_lit 131041)), (nat_lit 5, Int.negSucc (nat_lit 3910842))]]
  rowSel := [0, 2, 4, 5, 6]
  omitCols := [3, 6]
  cps := []

def intsing : MinorCert where
  p := 65521
  ncols := 4
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 1)), (nat_lit 1, Int.ofNat (nat_lit 2)), (nat_lit 2, Int.ofNat (nat_lit 3)), (nat_lit 3, Int.ofNat (nat_lit 4))], [(nat_lit 0, Int.ofNat (nat_lit 2)), (nat_lit 1, Int.ofNat (nat_lit 4)), (nat_lit 2, Int.ofNat (nat_lit 6)), (nat_lit 3, Int.ofNat (nat_lit 9))], [(nat_lit 1, Int.ofNat (nat_lit 1)), (nat_lit 3, Int.ofNat (nat_lit 5))]]
  rowSel := [0, 1, 2]
  omitCols := [3]
  cps := []

def intsing_omit0 : MinorCert where
  p := 65521
  ncols := 4
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 1)), (nat_lit 1, Int.ofNat (nat_lit 2)), (nat_lit 2, Int.ofNat (nat_lit 3)), (nat_lit 3, Int.ofNat (nat_lit 4))], [(nat_lit 0, Int.ofNat (nat_lit 2)), (nat_lit 1, Int.ofNat (nat_lit 4)), (nat_lit 2, Int.ofNat (nat_lit 6)), (nat_lit 3, Int.ofNat (nat_lit 9))], [(nat_lit 1, Int.ofNat (nat_lit 1)), (nat_lit 3, Int.ofNat (nat_lit 5))]]
  rowSel := [0, 1, 2]
  omitCols := [0]
  cps := []

def dupcol : MinorCert where
  p := 65521
  ncols := 2
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 1)), (nat_lit 0, Int.ofNat (nat_lit 1)), (nat_lit 1, Int.ofNat (nat_lit 1))], [(nat_lit 0, Int.ofNat (nat_lit 1)), (nat_lit 1, Int.ofNat (nat_lit 3))]]
  rowSel := [0, 1]
  omitCols := []
  cps := []

def garbage_unsel : MinorCert where
  p := 65521
  ncols := 2
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 1)), (nat_lit 1, Int.ofNat (nat_lit 1))], [(nat_lit 5, Int.ofNat (nat_lit 7)), (nat_lit 0, Int.ofNat (nat_lit 2)), (nat_lit 0, Int.ofNat (nat_lit 9))], [(nat_lit 0, Int.ofNat (nat_lit 1)), (nat_lit 1, Int.ofNat (nat_lit 3))]]
  rowSel := [0, 2]
  omitCols := []
  cps := []

def colout : MinorCert where
  p := 65521
  ncols := 2
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 1)), (nat_lit 1, Int.ofNat (nat_lit 1)), (nat_lit 2, Int.ofNat (nat_lit 5))], [(nat_lit 0, Int.ofNat (nat_lit 1)), (nat_lit 1, Int.ofNat (nat_lit 3))]]
  rowSel := [0, 1]
  omitCols := []
  cps := []

def rowsel_desc : MinorCert where
  p := 65521
  ncols := 2
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 1)), (nat_lit 1, Int.ofNat (nat_lit 1))], [(nat_lit 0, Int.ofNat (nat_lit 1)), (nat_lit 1, Int.ofNat (nat_lit 3))]]
  rowSel := [1, 0]
  omitCols := []
  cps := []

def p_small : MinorCert where
  p := 30011
  ncols := 2
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 1))], [(nat_lit 1, Int.ofNat (nat_lit 1))]]
  rowSel := [0, 1]
  omitCols := []
  cps := []

def p_comp : MinorCert where
  p := 65535
  ncols := 2
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 1))], [(nat_lit 1, Int.ofNat (nat_lit 1))]]
  rowSel := [0, 1]
  omitCols := []
  cps := []

def empty : MinorCert where
  p := 65521
  ncols := 2
  rows := [[(nat_lit 0, Int.ofNat (nat_lit 1))]]
  rowSel := []
  omitCols := [0, 1]
  cps := []

def det0_N1_K31 : DetCert where
  K := 31
  mat := [[Int.ofNat (nat_lit 0)]]
  det := Int.ofNat (nat_lit 0)

def det0_N1_K31_p1 : DetCert where
  K := 31
  mat := [[Int.ofNat (nat_lit 0)]]
  det := Int.ofNat (nat_lit 1)

def det1_N2_K31 : DetCert where
  K := 31
  mat := [[Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 7)], [Int.negSucc (nat_lit 8), Int.ofNat (nat_lit 0)]]
  det := Int.ofNat (nat_lit 63)

def det1_N2_K31_p1 : DetCert where
  K := 31
  mat := [[Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 7)], [Int.negSucc (nat_lit 8), Int.ofNat (nat_lit 0)]]
  det := Int.ofNat (nat_lit 64)

def det1_N2_K31_neg : DetCert where
  K := 31
  mat := [[Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 7)], [Int.negSucc (nat_lit 8), Int.ofNat (nat_lit 0)]]
  det := Int.negSucc (nat_lit 62)

def det2_N3_K61 : DetCert where
  K := 61
  mat := [[Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 8)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 4)]]
  det := Int.ofNat (nat_lit 0)

def det2_N3_K61_p1 : DetCert where
  K := 61
  mat := [[Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 8)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 4)]]
  det := Int.ofNat (nat_lit 1)

def det3_N4_K61 : DetCert where
  K := 61
  mat := [[Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 4), Int.ofNat (nat_lit 3)], [Int.ofNat (nat_lit 6), Int.ofNat (nat_lit 6), Int.ofNat (nat_lit 2), Int.negSucc (nat_lit 5)], [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)], [Int.negSucc (nat_lit 6), Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)]]
  det := Int.negSucc (nat_lit 1007)

def det3_N4_K61_p1 : DetCert where
  K := 61
  mat := [[Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 4), Int.ofNat (nat_lit 3)], [Int.ofNat (nat_lit 6), Int.ofNat (nat_lit 6), Int.ofNat (nat_lit 2), Int.negSucc (nat_lit 5)], [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)], [Int.negSucc (nat_lit 6), Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)]]
  det := Int.negSucc (nat_lit 1006)

def det3_N4_K61_neg : DetCert where
  K := 61
  mat := [[Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 4), Int.ofNat (nat_lit 3)], [Int.ofNat (nat_lit 6), Int.ofNat (nat_lit 6), Int.ofNat (nat_lit 2), Int.negSucc (nat_lit 5)], [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)], [Int.negSucc (nat_lit 6), Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)]]
  det := Int.ofNat (nat_lit 1008)

def det4_N5_K89 : DetCert where
  K := 89
  mat := [[Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 3), Int.ofNat (nat_lit 1)], [Int.ofNat (nat_lit 8), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 8), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 5), Int.negSucc (nat_lit 0), Int.negSucc (nat_lit 6), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 7), Int.ofNat (nat_lit 5), Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 9)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 3), Int.negSucc (nat_lit 4)]]
  det := Int.ofNat (nat_lit 416)

def det4_N5_K89_p1 : DetCert where
  K := 89
  mat := [[Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 3), Int.ofNat (nat_lit 1)], [Int.ofNat (nat_lit 8), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 8), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 5), Int.negSucc (nat_lit 0), Int.negSucc (nat_lit 6), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 7), Int.ofNat (nat_lit 5), Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 9)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 3), Int.negSucc (nat_lit 4)]]
  det := Int.ofNat (nat_lit 417)

def det4_N5_K89_neg : DetCert where
  K := 89
  mat := [[Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 3), Int.ofNat (nat_lit 1)], [Int.ofNat (nat_lit 8), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 8), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 5), Int.negSucc (nat_lit 0), Int.negSucc (nat_lit 6), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 7), Int.ofNat (nat_lit 5), Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 9)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 3), Int.negSucc (nat_lit 4)]]
  det := Int.negSucc (nat_lit 415)

def det5_N3_K11 : DetCert where
  K := 11
  mat := [[Int.ofNat (nat_lit 3), Int.ofNat (nat_lit 2), Int.negSucc (nat_lit 2)], [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 2), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)]]
  det := Int.ofNat (nat_lit 0)

def det5_N3_K11_p1 : DetCert where
  K := 11
  mat := [[Int.ofNat (nat_lit 3), Int.ofNat (nat_lit 2), Int.negSucc (nat_lit 2)], [Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 2), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)]]
  det := Int.ofNat (nat_lit 1)

def det6_N3_K23 : DetCert where
  K := 23
  mat := [[Int.ofNat (nat_lit 47), Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 7)], [Int.ofNat (nat_lit 3), Int.negSucc (nat_lit 0), Int.negSucc (nat_lit 1)], [Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)]]
  det := Int.ofNat (nat_lit 48)

def det6_N3_K23_p1 : DetCert where
  K := 23
  mat := [[Int.ofNat (nat_lit 47), Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 7)], [Int.ofNat (nat_lit 3), Int.negSucc (nat_lit 0), Int.negSucc (nat_lit 1)], [Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)]]
  det := Int.ofNat (nat_lit 49)

def det6_N3_K23_neg : DetCert where
  K := 23
  mat := [[Int.ofNat (nat_lit 47), Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 7)], [Int.ofNat (nat_lit 3), Int.negSucc (nat_lit 0), Int.negSucc (nat_lit 1)], [Int.negSucc (nat_lit 5), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)]]
  det := Int.negSucc (nat_lit 47)

def det7_N3_K29 : DetCert where
  K := 29
  mat := [[Int.ofNat (nat_lit 233), Int.ofNat (nat_lit 2), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 4), Int.ofNat (nat_lit 6), Int.ofNat (nat_lit 8)], [Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 8)]]
  det := Int.negSucc (nat_lit 12493)

def det7_N3_K29_p1 : DetCert where
  K := 29
  mat := [[Int.ofNat (nat_lit 233), Int.ofNat (nat_lit 2), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 4), Int.ofNat (nat_lit 6), Int.ofNat (nat_lit 8)], [Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 8)]]
  det := Int.negSucc (nat_lit 12492)

def det7_N3_K29_neg : DetCert where
  K := 29
  mat := [[Int.ofNat (nat_lit 233), Int.ofNat (nat_lit 2), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 4), Int.ofNat (nat_lit 6), Int.ofNat (nat_lit 8)], [Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 0), Int.negSucc (nat_lit 8)]]
  det := Int.ofNat (nat_lit 12494)

def perm3 : DetCert where
  K := 31
  mat := [[Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 2)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 3), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 5), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)]]
  det := Int.negSucc (nat_lit 29)

def perm3_neg : DetCert where
  K := 31
  mat := [[Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 2)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 3), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 5), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)]]
  det := Int.ofNat (nat_lit 30)

def perm4 : DetCert where
  K := 31
  mat := [[Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1)], [Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)]]
  det := Int.negSucc (nat_lit 0)

def perm4_neg : DetCert where
  K := 31
  mat := [[Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 0)], [Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 1)], [Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0), Int.ofNat (nat_lit 0)]]
  det := Int.ofNat (nat_lit 1)

def detEmpty : DetCert where
  K := 31
  mat := []
  det := Int.ofNat (nat_lit 1)

def detEmpty0 : DetCert where
  K := 31
  mat := []
  det := Int.ofNat (nat_lit 0)

def ragged : DetCert where
  K := 31
  mat := [[Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 2)], [Int.ofNat (nat_lit 3)]]
  det := Int.negSucc (nat_lit 1)

def singular : DetCert where
  K := 31
  mat := [[Int.ofNat (nat_lit 1), Int.ofNat (nat_lit 2)], [Int.ofNat (nat_lit 2), Int.ofNat (nat_lit 4)]]
  det := Int.ofNat (nat_lit 0)

end

example : (resHead r0m1n1_ok && (resPoints r0m1n1_ok).all (resAt r0m1n1_ok)) = true := by decide +kernel
example : (resHead r0m1n1_neg && (resPoints r0m1n1_neg).all (resAt r0m1n1_neg)) = false := by decide +kernel
example : (resHead r0m1n1_pert && (resPoints r0m1n1_pert).all (resAt r0m1n1_pert)) = false := by decide +kernel
example : (resHead r0m1n3_ok && (resPoints r0m1n3_ok).all (resAt r0m1n3_ok)) = true := by decide +kernel
example : (resHead r0m1n3_neg && (resPoints r0m1n3_neg).all (resAt r0m1n3_neg)) = false := by decide +kernel
example : (resHead r0m1n3_pert && (resPoints r0m1n3_pert).all (resAt r0m1n3_pert)) = false := by decide +kernel
example : (resHead r0m3n1_ok && (resPoints r0m3n1_ok).all (resAt r0m3n1_ok)) = true := by decide +kernel
example : (resHead r0m3n1_neg && (resPoints r0m3n1_neg).all (resAt r0m3n1_neg)) = false := by decide +kernel
example : (resHead r0m3n1_pert && (resPoints r0m3n1_pert).all (resAt r0m3n1_pert)) = false := by decide +kernel
example : (resHead r0m3n3_ok && (resPoints r0m3n3_ok).all (resAt r0m3n3_ok)) = true := by decide +kernel
example : (resHead r0m3n3_neg && (resPoints r0m3n3_neg).all (resAt r0m3n3_neg)) = false := by decide +kernel
example : (resHead r0m3n3_pert && (resPoints r0m3n3_pert).all (resAt r0m3n3_pert)) = false := by decide +kernel
example : (resHead r0m2n3_ok && (resPoints r0m2n3_ok).all (resAt r0m2n3_ok)) = true := by decide +kernel
example : (resHead r0m2n3_neg && (resPoints r0m2n3_neg).all (resAt r0m2n3_neg)) = false := by decide +kernel
example : (resHead r0m2n3_pert && (resPoints r0m2n3_pert).all (resAt r0m2n3_pert)) = false := by decide +kernel
example : (resHead r0m3n2_ok && (resPoints r0m3n2_ok).all (resAt r0m3n2_ok)) = true := by decide +kernel
example : (resHead r0m3n2_neg && (resPoints r0m3n2_neg).all (resAt r0m3n2_neg)) = false := by decide +kernel
example : (resHead r0m3n2_pert && (resPoints r0m3n2_pert).all (resAt r0m3n2_pert)) = false := by decide +kernel
example : (resHead r0m0n3_ok && (resPoints r0m0n3_ok).all (resAt r0m0n3_ok)) = true := by decide +kernel
example : (resHead r0m0n3_neg && (resPoints r0m0n3_neg).all (resAt r0m0n3_neg)) = false := by decide +kernel
example : (resHead r0m0n3_pert && (resPoints r0m0n3_pert).all (resAt r0m0n3_pert)) = false := by decide +kernel
example : (resHead r0m3n0_ok && (resPoints r0m3n0_ok).all (resAt r0m3n0_ok)) = true := by decide +kernel
example : (resHead r0m3n0_neg && (resPoints r0m3n0_neg).all (resAt r0m3n0_neg)) = false := by decide +kernel
example : (resHead r0m3n0_pert && (resPoints r0m3n0_pert).all (resAt r0m3n0_pert)) = false := by decide +kernel
example : (resHead r1m1n1_ok && (resPoints r1m1n1_ok).all (resAt r1m1n1_ok)) = true := by decide +kernel
example : (resHead r1m1n1_neg && (resPoints r1m1n1_neg).all (resAt r1m1n1_neg)) = false := by decide +kernel
example : (resHead r1m1n1_pert && (resPoints r1m1n1_pert).all (resAt r1m1n1_pert)) = false := by decide +kernel
example : (resHead r1m1n1_grid && (resPoints r1m1n1_grid).all (resAt r1m1n1_grid)) = false := by decide +kernel
example : (resHead r1m3n1_ok && (resPoints r1m3n1_ok).all (resAt r1m3n1_ok)) = true := by decide +kernel
example : (resHead r1m3n1_neg && (resPoints r1m3n1_neg).all (resAt r1m3n1_neg)) = false := by decide +kernel
example : (resHead r1m3n1_pert && (resPoints r1m3n1_pert).all (resAt r1m3n1_pert)) = false := by decide +kernel
example : (resHead r1m3n1_xvar && (resPoints r1m3n1_xvar).all (resAt r1m3n1_xvar)) = false := by decide +kernel
example : (resHead r1m3n1_fvar && (resPoints r1m3n1_fvar).all (resAt r1m3n1_fvar)) = false := by decide +kernel
example : (resHead r1m1n3_ok && (resPoints r1m1n3_ok).all (resAt r1m1n3_ok)) = true := by decide +kernel
example : (resHead r1m1n3_neg && (resPoints r1m1n3_neg).all (resAt r1m1n3_neg)) = false := by decide +kernel
example : (resHead r1m1n3_pert && (resPoints r1m1n3_pert).all (resAt r1m1n3_pert)) = false := by decide +kernel
example : (resHead r1m1n3_grid && (resPoints r1m1n3_grid).all (resAt r1m1n3_grid)) = false := by decide +kernel
example : (resHead r1m3n3_ok && (resPoints r1m3n3_ok).all (resAt r1m3n3_ok)) = true := by decide +kernel
example : (resHead r1m3n3_neg && (resPoints r1m3n3_neg).all (resAt r1m3n3_neg)) = false := by decide +kernel
example : (resHead r1m3n3_pert && (resPoints r1m3n3_pert).all (resAt r1m3n3_pert)) = false := by decide +kernel
example : (resHead r1m2n3_ok && (resPoints r1m2n3_ok).all (resAt r1m2n3_ok)) = true := by decide +kernel
example : (resHead r1m2n3_neg && (resPoints r1m2n3_neg).all (resAt r1m2n3_neg)) = false := by decide +kernel
example : (resHead r1m2n3_pert && (resPoints r1m2n3_pert).all (resAt r1m2n3_pert)) = false := by decide +kernel
example : (resHead r1m2n3_grid && (resPoints r1m2n3_grid).all (resAt r1m2n3_grid)) = false := by decide +kernel
example : (resHead r1m2n3_xvar && (resPoints r1m2n3_xvar).all (resAt r1m2n3_xvar)) = false := by decide +kernel
example : (resHead r1m2n3_fvar && (resPoints r1m2n3_fvar).all (resAt r1m2n3_fvar)) = false := by decide +kernel
example : (resHead r1m3n2_ok && (resPoints r1m3n2_ok).all (resAt r1m3n2_ok)) = true := by decide +kernel
example : (resHead r1m3n2_neg && (resPoints r1m3n2_neg).all (resAt r1m3n2_neg)) = false := by decide +kernel
example : (resHead r1m3n2_pert && (resPoints r1m3n2_pert).all (resAt r1m3n2_pert)) = false := by decide +kernel
example : (resHead r2m1n1_ok && (resPoints r2m1n1_ok).all (resAt r2m1n1_ok)) = true := by decide +kernel
example : (resHead r2m1n1_neg && (resPoints r2m1n1_neg).all (resAt r2m1n1_neg)) = false := by decide +kernel
example : (resHead r2m1n1_pert && (resPoints r2m1n1_pert).all (resAt r2m1n1_pert)) = false := by decide +kernel
example : (resHead r2m1n1_grid && (resPoints r2m1n1_grid).all (resAt r2m1n1_grid)) = false := by decide +kernel
example : (resHead r2m1n2_ok && (resPoints r2m1n2_ok).all (resAt r2m1n2_ok)) = true := by decide +kernel
example : (resHead r2m1n2_neg && (resPoints r2m1n2_neg).all (resAt r2m1n2_neg)) = false := by decide +kernel
example : (resHead r2m1n2_pert && (resPoints r2m1n2_pert).all (resAt r2m1n2_pert)) = false := by decide +kernel
example : (resHead r2m3n1_ok && (resPoints r2m3n1_ok).all (resAt r2m3n1_ok)) = true := by decide +kernel
example : (resHead r2m3n1_neg && (resPoints r2m3n1_neg).all (resAt r2m3n1_neg)) = false := by decide +kernel
example : (resHead r2m3n1_pert && (resPoints r2m3n1_pert).all (resAt r2m3n1_pert)) = false := by decide +kernel
example : (resHead r2m3n1_grid && (resPoints r2m3n1_grid).all (resAt r2m3n1_grid)) = false := by decide +kernel
example : (resHead formal_f_r1m3n2 && (resPoints formal_f_r1m3n2).all (resAt formal_f_r1m3n2)) = true := by decide +kernel
example : (resHead formal_f_r1m3n2_neg && (resPoints formal_f_r1m3n2_neg).all (resAt formal_f_r1m3n2_neg)) = false := by decide +kernel
example : (resHead formal_f_r1m2n3 && (resPoints formal_f_r1m2n3).all (resAt formal_f_r1m2n3)) = true := by decide +kernel
example : (resHead formal_f_r1m2n3_neg && (resPoints formal_f_r1m2n3_neg).all (resAt formal_f_r1m2n3_neg)) = false := by decide +kernel
example : (resHead formal_f_r0m3n3 && (resPoints formal_f_r0m3n3).all (resAt formal_f_r0m3n3)) = true := by decide +kernel
example : (resHead formal_f_r0m3n3_neg && (resPoints formal_f_r0m3n3_neg).all (resAt formal_f_r0m3n3_neg)) = false := by decide +kernel
example : (resHead formal_g_r1m3n2 && (resPoints formal_g_r1m3n2).all (resAt formal_g_r1m3n2)) = true := by decide +kernel
example : (resHead formal_g_r1m3n2_neg && (resPoints formal_g_r1m3n2_neg).all (resAt formal_g_r1m3n2_neg)) = false := by decide +kernel
example : (resHead formal_g_r0m2n3 && (resPoints formal_g_r0m2n3).all (resAt formal_g_r0m2n3)) = true := by decide +kernel
example : (resHead formal_g_r0m2n3_neg && (resPoints formal_g_r0m2n3_neg).all (resAt formal_g_r0m2n3_neg)) = false := by decide +kernel
example : (resHead formal_both_r0m2n2 && (resPoints formal_both_r0m2n2).all (resAt formal_both_r0m2n2)) = true := by decide +kernel
example : (resHead compositeM_ok && (resPoints compositeM_ok).all (resAt compositeM_ok)) = true := by decide +kernel
example : (resHead compositeM_pert && (resPoints compositeM_pert).all (resAt compositeM_pert)) = false := by decide +kernel
example : (resHead compositeM_lc3 && (resPoints compositeM_lc3).all (resAt compositeM_lc3)) = false := by decide +kernel
example : (resHead smallK && (resPoints smallK).all (resAt smallK)) = false := by decide +kernel
example : coprimeCheck cop0_p65521 = true := by decide +kernel
example : coprimeCheck common0_p65521 = false := by decide +kernel
example : coprimeCheck cop1_p7 = true := by decide +kernel
example : coprimeCheck common1_p7 = false := by decide +kernel
example : coprimeCheck cop2_p3 = true := by decide +kernel
example : coprimeCheck cop3_p65521 = true := by decide +kernel
example : coprimeCheck common3_p65521 = false := by decide +kernel
example : coprimeCheck cop4_p5 = true := by decide +kernel
example : coprimeCheck common4_p5 = false := by decide +kernel
example : coprimeCheck common_lcS2_0modp = false := by decide +kernel
example : coprimeCheck S2zero_S1const = true := by decide +kernel
example : coprimeCheck S2zero_S1lin = false := by decide +kernel
example : coprimeCheck S2empty_S1const = true := by decide +kernel
example : coprimeCheck S1trail0 = false := by decide +kernel
example : coprimeCheck lcS1_0modp = false := by decide +kernel
example : coprimeCheck p15 = false := by decide +kernel
example : coprimeCheck prod_bad = false := by decide +kernel
example : coprimeCheck P1_zero_top = false := by decide +kernel
example : (minorHead minor0 && minorSeg minor0 0 && minorSeg minor0 1 && minorSeg minor0 2) = true := by decide +kernel
example : (minorHead minor0_badcp && minorSeg minor0_badcp 0 && minorSeg minor0_badcp 1 && minorSeg minor0_badcp 2) = false := by decide +kernel
example : (minorHead minor0_badsteps && minorSeg minor0_badsteps 0 && minorSeg minor0_badsteps 1 && minorSeg minor0_badsteps 2) = false := by decide +kernel
example : (minorHead minor0_sing && minorSeg minor0_sing 0) = false := by decide +kernel
example : (minorHead minor1 && minorSeg minor1 0 && minorSeg minor1 1 && minorSeg minor1 2) = true := by decide +kernel
example : (minorHead minor1_badcp && minorSeg minor1_badcp 0 && minorSeg minor1_badcp 1 && minorSeg minor1_badcp 2) = false := by decide +kernel
example : (minorHead minor1_badsteps && minorSeg minor1_badsteps 0 && minorSeg minor1_badsteps 1 && minorSeg minor1_badsteps 2) = false := by decide +kernel
example : (minorHead minor1_sing && minorSeg minor1_sing 0) = false := by decide +kernel
example : (minorHead minor2 && minorSeg minor2 0 && minorSeg minor2 1 && minorSeg minor2 2) = true := by decide +kernel
example : (minorHead minor2_badcp && minorSeg minor2_badcp 0 && minorSeg minor2_badcp 1 && minorSeg minor2_badcp 2) = false := by decide +kernel
example : (minorHead minor2_badsteps && minorSeg minor2_badsteps 0 && minorSeg minor2_badsteps 1 && minorSeg minor2_badsteps 2) = false := by decide +kernel
example : (minorHead minor2_sing && minorSeg minor2_sing 0) = false := by decide +kernel
example : (minorHead minor3 && minorSeg minor3 0 && minorSeg minor3 1 && minorSeg minor3 2) = true := by decide +kernel
example : (minorHead minor3_badcp && minorSeg minor3_badcp 0 && minorSeg minor3_badcp 1 && minorSeg minor3_badcp 2) = false := by decide +kernel
example : (minorHead minor3_badsteps && minorSeg minor3_badsteps 0 && minorSeg minor3_badsteps 1 && minorSeg minor3_badsteps 2) = false := by decide +kernel
example : (minorHead minor3_sing && minorSeg minor3_sing 0) = false := by decide +kernel
example : (minorHead intsing && minorSeg intsing 0) = false := by decide +kernel
example : (minorHead intsing_omit0 && minorSeg intsing_omit0 0) = true := by decide +kernel
example : (minorHead dupcol && minorSeg dupcol 0) = false := by decide +kernel
example : (minorHead garbage_unsel && minorSeg garbage_unsel 0) = true := by decide +kernel
example : (minorHead colout && minorSeg colout 0) = false := by decide +kernel
example : (minorHead rowsel_desc && minorSeg rowsel_desc 0) = false := by decide +kernel
example : (minorHead p_small && minorSeg p_small 0) = false := by decide +kernel
example : (minorHead p_comp && minorSeg p_comp 0) = false := by decide +kernel
example : (minorHead empty && minorSeg empty 0) = true := by decide +kernel
example : detCheck det0_N1_K31 = true := by decide +kernel
example : detCheck det0_N1_K31_p1 = false := by decide +kernel
example : detCheck det1_N2_K31 = true := by decide +kernel
example : detCheck det1_N2_K31_p1 = false := by decide +kernel
example : detCheck det1_N2_K31_neg = false := by decide +kernel
example : detCheck det2_N3_K61 = true := by decide +kernel
example : detCheck det2_N3_K61_p1 = false := by decide +kernel
example : detCheck det3_N4_K61 = true := by decide +kernel
example : detCheck det3_N4_K61_p1 = false := by decide +kernel
example : detCheck det3_N4_K61_neg = false := by decide +kernel
example : detCheck det4_N5_K89 = true := by decide +kernel
example : detCheck det4_N5_K89_p1 = false := by decide +kernel
example : detCheck det4_N5_K89_neg = false := by decide +kernel
example : detCheck det5_N3_K11 = true := by decide +kernel
example : detCheck det5_N3_K11_p1 = false := by decide +kernel
example : detCheck det6_N3_K23 = true := by decide +kernel
example : detCheck det6_N3_K23_p1 = false := by decide +kernel
example : detCheck det6_N3_K23_neg = false := by decide +kernel
example : detCheck det7_N3_K29 = true := by decide +kernel
example : detCheck det7_N3_K29_p1 = false := by decide +kernel
example : detCheck det7_N3_K29_neg = false := by decide +kernel
example : detCheck perm3 = true := by decide +kernel
example : detCheck perm3_neg = false := by decide +kernel
example : detCheck perm4 = true := by decide +kernel
example : detCheck perm4_neg = false := by decide +kernel
example : detCheck detEmpty = true := by decide +kernel
example : detCheck detEmpty0 = false := by decide +kernel
example : detCheck ragged = false := by decide +kernel
example : detCheck singular = false := by decide +kernel
