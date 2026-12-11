module
public import QS.Lib.CertSeriesScaling
public section
namespace QS.Cert.Place.SeriesReplay.LowDigits
noncomputable section
private theorem digits_cons {k : Context} (i : Image k) (xs : List (Image k)) (m : ℕ) (a : Option Window) :
    evalDigits (i::xs) m a =
      evalDigits xs (m / 256) (bif Nat.beq (m % 256) 0 then a else mulResult a (i.apply (m%256))) := by
  cases m with
  | zero => cases xs <;> rfl
  | succ m => rfl

private theorem digits_append {k : Context} (xs ys : List (Image k)) (m : ℕ) (a : Option Window) :
    evalDigits (xs++ys) m a = evalDigits ys (m / 256^xs.length) (evalDigits xs m a) := by
  induction xs generalizing m a with
  | nil => simp; rfl
  | cons i xs ih =>
    rw [List.cons_append,digits_cons,digits_cons,ih,List.length_cons,pow_succ',Nat.div_div_eq_div_mul]

private theorem digits_mod {k : Context} (xs : List (Image k)) (m : ℕ) (a : Option Window) :
    evalDigits xs (m % 256^xs.length) a = evalDigits xs m a := by
  induction xs generalizing m a with
  | nil => rfl
  | cons i xs ih =>
    rw [digits_cons,digits_cons,List.length_cons,pow_succ',Nat.mod_mul_right_div_self,Nat.mod_mul_right_mod,ih]

private theorem zero {k : Context} (xs : List (Image k)) (a : Option Window) :
    evalDigits xs 0 a = a := by cases xs <;> rfl

theorem short {k : Context} (xs ys : List (Image k)) (q : ℕ) (a : Option Window)
    (hq : q / 256^xs.length = 0) : evalDigits (xs++ys) q a = evalDigits xs q a := by
  rw [digits_append, hq, zero]

theorem extendLast {k : Context} (xs : List (Image k)) (i : Image k) (ys : List (Image k))
    (m q e : ℕ) (a : Option Window) (w z : Window)
    (hq : m % 256^xs.length = q) (he : m / 256^xs.length = e)
    (hs : q / 256^xs.length = 0) (hl : e < 256) (hn : Nat.beq e 0 = false)
    (hp : evalDigits (xs ++ i :: ys) q a = some w)
    (hz : mulResult (some w) (i.apply e) = some z) :
    evalDigits (xs ++ i :: ys) m a = some z := by
  rw [digits_append, he, digits_cons, Nat.div_eq_of_lt hl, Nat.mod_eq_of_lt hl, hn, zero]
  rw [short xs (i :: ys) q a hs] at hp
  rw [← digits_mod xs m a, hq, hp]
  exact hz
end
end QS.Cert.Place.SeriesReplay.LowDigits
