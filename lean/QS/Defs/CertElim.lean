module

public import QS.Defs.CertPoly
public import QS.Defs.CertModArith
public import Mathlib.Algebra.Polynomial.Basic

/-! Kind 7 of the certificate inventory: resultants with a stored eliminant, and coprimality mod p with stored
factors (`lean/statements/CertElimDet.md`, stored forms 7a and 7b; M173's forms, `swarm/M173/result.md` §3, with
its referee's additions, `swarm/M173/REVIEW.md` verdicts 6, 7 and E5).

The meaning of the data (`upolyOver`, `emono`, `elimEval`, `upoly`) is stated with `QS.Cert.eval` and Mathlib's
`Polynomial`; the checkers (`resHead`, `resPoints`, `resAt`, `coprimeCheck`) are Boolean functions for the kernel,
in the style of `QS/Defs/CertCheck.lean`. -/

@[expose] public section

namespace QS.Cert

open ModArith

noncomputable section

/-! ## The meaning -/

/-- A list of certificate polynomials `(f₀, …, f_m)`, the coefficients in a new variable `U` (ascending), as the
polynomial `Σᵢ eval x fᵢ · Uⁱ` over `A`. -/
def upolyOver {A : Type*} [CommRing A] (x : ℕ → A) (f : List CPoly) : Polynomial A :=
  f.foldr (fun q P => Polynomial.C (eval x q) + Polynomial.X * P) 0

/-- The monomial `x₀^e₀ ⋯ x_{s-1}^e_{s-1}` of the exponent list `(e₀, …, e_{s-1})` (exponents of any size). -/
def emono {A : Type*} [CommMonoid A] (x : ℕ → A) (e : List ℕ) : A :=
  (e.zipIdx.map fun t => x t.2 ^ t.1).prod

/-- An eliminant: terms (integer, exponent list). Its value at `x` is the sum of coefficient times monomial. -/
abbrev Elim := List (ℤ × List ℕ)

/-- The value of an eliminant at `x`. -/
def elimEval {A : Type*} [CommRing A] (x : ℕ → A) (R : Elim) : A :=
  (R.map fun t => (t.1 : A) * emono x t.2).sum

/-- The integer list `(a₀, …, a_k)` as the polynomial `a₀ + a₁ X + ⋯ + a_k X^k`. -/
def upoly (l : List ℤ) : Polynomial ℤ :=
  l.foldr (fun a P => Polynomial.C a + Polynomial.X * P) 0

/-! ## Stored form 7a: a resultant with a stored eliminant -/

/-- Stored form 7a. `f`, `g`: the coefficients in the eliminated variable `U` (ascending; formal degrees
`f.length - 1`, `g.length - 1`), certificate polynomials in the eliminant variables `x₀, …, x_{r-1}`; the claim is
`Res_U(f, g) = content · elim`; `K`: the modulus `M = 2^K - 1` of the checks at points. -/
structure ResCert where
  r : ℕ
  f : List CPoly
  g : List CPoly
  content : ℤ
  elim : Elim
  K : ℕ

/-- Elementwise maximum of `acc` with the first `acc.length` base-256 digits of `code`. -/
def maxDigits (acc : List ℕ) (code : ℕ) : List ℕ :=
  (List.rec (motive := fun _ => ℕ → List ℕ) (fun _ => [])
    (fun a _ r c => maxN a (Nat.mod c 256) :: r (Nat.div c 256)) acc) code

/-- `r` zeros. -/
def zerosN (r : ℕ) : List ℕ := Nat.rec (motive := fun _ => List ℕ) [] (fun _ t => 0 :: t) r

/-- The largest digit `j` (`j < r`) of a code of any term of any polynomial of `f`: a bound on the degree in
`x_j`. -/
def degsOf (r : ℕ) (f : List CPoly) : List ℕ :=
  List.rec (motive := fun _ => List ℕ) (zerosN r)
    (fun q _ acc => List.rec (motive := fun _ => List ℕ) acc (fun t _ acc' => maxDigits acc' t.2) q) f

/-- The degree bounds `D_j = n · deg_j f + m · deg_j g` (`m`, `n` the formal degrees). -/
def resBounds (c : ResCert) : List ℕ :=
  (List.rec (motive := fun _ => List ℕ → List ℕ) (fun _ => [])
    (fun a _ r bs => List.rec (motive := fun _ => List ℕ) []
      (fun b bs' _ => Nat.add (Nat.mul (Nat.sub (lenL c.g) 1) a) (Nat.mul (Nat.sub (lenL c.f) 1) b) :: r bs') bs)
    (degsOf c.r c.f)) (degsOf c.r c.g)

/-- Every code of every polynomial of `f` is below `B`. -/
def codesBelow (B : ℕ) (f : List CPoly) : Bool :=
  List.rec (motive := fun _ => Bool) true
    (fun q _ r => List.rec (motive := fun _ => Bool) r (fun t _ r' => Nat.blt t.2 B && r') q) f

/-- The exponent list has at most as many entries as `Ds`, each at most the matching bound. -/
def expsLe (e : List ℕ) : List ℕ → Bool :=
  List.rec (motive := fun _ => List ℕ → Bool) (fun _ => true)
    (fun x _ r Ds => List.rec (motive := fun _ => Bool) false (fun D Ds' _ => Nat.ble x D && r Ds') Ds) e

/-- **The head check of form 7a.** `f`, `g` are not empty; only the variables `x₀, …, x_{r-1}` occur in them (every
code below `256^r`); every term of the eliminant has at most `r` exponents, each at most its bound `D_j`. -/
def resHead (c : ResCert) : Bool :=
  !(isNilL c.f) && !(isNilL c.g) && codesBelow (Nat.pow 256 c.r) c.f && codesBelow (Nat.pow 256 c.r) c.g &&
    List.rec (motive := fun _ => Bool) true (fun t _ r => expsLe t.2 (resBounds c) && r) c.elim

/-- The grid `∏_j {1, …, D_j + 1}` of the bounds `Ds` (one empty point if `Ds` is empty). -/
def grid (Ds : List ℕ) : List (List ℕ) :=
  Ds.foldr (fun D G => (List.range' 1 (D + 1)).flatMap fun i => G.map fun w => i :: w) [[]]

/-- **The points of form 7a**: the grid of the degree bounds. -/
def resPoints (c : ResCert) : List (List ℕ) := grid (resBounds c)

/-- The monomial of `code` at the integer point `w` (digits `0, …, w.length - 1`). -/
def monoAt (w : List ℕ) (code : ℕ) : ℕ :=
  (List.rec (motive := fun _ => ℕ → ℕ) (fun _ => 1)
    (fun a _ r c => Nat.mul (Nat.pow a (Nat.mod c 256)) (r (Nat.div c 256))) w) code

/-- A certificate polynomial at the integer point `w`. -/
def evalAt (w : List ℕ) (q : CPoly) : ℤ :=
  List.rec (motive := fun _ => ℤ) 0 (fun t _ r => Int.add (Int.mul t.1 (Int.ofNat (monoAt w t.2))) r) q

/-- The monomial of an exponent list at `w` (a missing coordinate counts as `0`). -/
def emonoAt (w : List ℕ) (e : List ℕ) : ℕ :=
  (List.rec (motive := fun _ => List ℕ → ℕ) (fun _ => 1)
    (fun k _ r w => List.rec (motive := fun _ => ℕ) (Nat.mul (Nat.pow 0 k) (r []))
      (fun a w' _ => Nat.mul (Nat.pow a k) (r w')) w) e) w

/-- An eliminant at the integer point `w`. -/
def elimAt (w : List ℕ) (R : Elim) : ℤ :=
  List.rec (motive := fun _ => ℤ) 0 (fun t _ r => Int.add (Int.mul t.1 (Int.ofNat (emonoAt w t.2))) r) R

/-- Every polynomial of the list at `w`. -/
def evalAllAt (w : List ℕ) (f : List CPoly) : List ℤ :=
  List.rec (motive := fun _ => List ℤ) [] (fun q _ r => evalAt w q :: r) f

/-- M173's Euclidean loop for `Res_{m,n}(f, g)` mod `M` (`swarm/M173/pilot/core_det.lean`, `resLoop`): `f`, `g`
descending, of lengths `m + 1`, `n + 1`; returns `(F, V)` with `Res(f₀, g₀) · F ≡ V`. Each step is one of Mathlib's
lemmas: `n = 0`: `g₀^m` (`resultant_zero_right_deg`); `m = 0`: `f₀^n` (`resultant_zero_left_deg`); `m < n`: swap,
times `(-1)^(mn)` (`resultant_comm`); else `f ← b f - a U^(m-n) g` without its zero head, `F ← F b^n`,
`C ← C (-1)^n b` (`resultant_C_mul_left`, `resultant_add_mul_left`, `resultant_succ_left_deg`); a head `0` of `g`:
drop it, `C ← C a` (`Res_{m,n}(f, g) = f_m Res_{m,n−1}(f, g)` when `g_n = 0`: `resultant_comm`,
`resultant_succ_left_deg`, `resultant_comm`; the signs cancel, `(−1)^{2mn}`). -/
def resLoop (M : ℕ) (fuel : ℕ) :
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

/-- The check at one point, given the integer polynomials `fw`, `gw` in `U` (ascending) and the claimed value
`Rw`: the range check `N! c^N + |Rw| < M` (`c` the largest absolute value of a coefficient, `N = m + n`), then the
Euclidean loop mod `M` with `gcd(F, M) = 1` and `V ≡ Rw · F (mod M)`. -/
def resAtVals (M : ℕ) (fw gw : List ℤ) (Rw : ℤ) : Bool :=
  forceN (Nat.sub (lenL fw) 1) fun m => forceN (Nat.sub (lenL gw) 1) fun n =>
  Nat.blt (Nat.add (Nat.mul (fact (Nat.add m n)) (Nat.pow (maxN (maxAbsL fw) (maxAbsL gw)) (Nat.add m n)))
      (absZ Rw)) M &&
    Option.rec (motive := fun _ => Bool) false
      (fun FV => Nat.beq (Nat.gcd FV.1 M) 1 && Nat.beq FV.2 (Nat.mod (Nat.mul (modZ M Rw) FV.1) M))
      (resLoop M (Nat.add (Nat.mul 3 (Nat.add m n)) 3) m n
        (revAcc [] (modL M fw)) (revAcc [] (modL M gw)) 1 1)

/-- **The check of form 7a at the point `w`** (`w_j` the value of `x_j`), modulo `M = 2^K - 1`. -/
def resAt (c : ResCert) (w : List ℕ) : Bool :=
  resAtVals (Nat.sub (Nat.pow 2 c.K) 1) (evalAllAt w c.f) (evalAllAt w c.g) (Int.mul c.content (elimAt w c.elim))

/-! ## Stored form 7b: coprimality mod p with stored factors -/

/-- Stored form 7b: the polynomials `P₁ = G₁ S₁`, `P₂ = G₂ S₂` in one variable (`P₁`, `P₂` eliminants as in form
7a, so that an eliminant stored there is used here as it is; `G_i`, `S_i` integer lists, ascending), the claim that
`S₁`, `S₂` are coprime over ℚ, checked mod the prime `p`. -/
structure CoprimeCert where
  p : ℕ
  P1 : Elim
  P2 : Elim
  G1 : List ℤ
  G2 : List ℤ
  S1 : List ℤ
  S2 : List ℤ

/-- The sum of two integer lists, entry by entry (the shorter one padded with zeros). -/
def addZL : List ℤ → List ℤ → List ℤ :=
  fun xs => List.rec (motive := fun _ => List ℤ → List ℤ) (fun ys => ys)
    (fun x _ r ys => List.rec (motive := fun _ => List ℤ) (x :: r [])
      (fun y ys' _ => forceI (Int.add x y) (fun v => v :: r ys')) ys) xs

/-- `a` times every entry. -/
def scaleZL (a : ℤ) (l : List ℤ) : List ℤ :=
  List.rec (motive := fun _ => List ℤ) [] (fun x _ r => forceI (Int.mul a x) (fun v => v :: r)) l

/-- The product of two polynomials given as ascending integer lists (exact, over ℤ). -/
def mulZL (G S : List ℤ) : List ℤ :=
  List.rec (motive := fun _ => List ℤ) [] (fun a _ r => addZL (scaleZL a S) (0 :: r)) G

/-- `n` zeros in front of `l`. -/
def padZ (n : ℕ) (l : List ℤ) : List ℤ := Nat.rec (motive := fun _ => List ℤ) l (fun _ t => 0 :: t) n

/-- The single exponent of an exponent list (`0` for the empty list); `none` if it has more than one entry. -/
def oneExp (e : List ℕ) : Option ℕ :=
  List.rec (motive := fun _ => Option ℕ) (some 0) (fun k ks _ => bif isNilL ks then some k else none) e

/-- An eliminant in one variable as a dense ascending list: the exponents strictly ascending (checked), the gaps
filled with zeros; `none` otherwise. -/
def densifyE (R : Elim) : Option (List ℤ) :=
  (List.rec (motive := fun _ => ℕ → Option (List ℤ)) (fun _ => some [])
    (fun t _ r lo => Option.rec (motive := fun _ => Option (List ℤ)) none
      (fun k => bif Nat.ble lo k then
          Option.rec (motive := fun _ => Option (List ℤ)) none (fun l => some (padZ (Nat.sub k lo) (t.1 :: l)))
            (r (Nat.succ k))
        else none) (oneExp t.2)) R) 0

/-- `true` iff the eliminant `P`, as a dense list, equals the list `l`. -/
def elimEqList (P : Elim) (l : List ℤ) : Bool :=
  Option.rec (motive := fun _ => Bool) false (fun d => eqListZ d l) (densifyE P)

/-- The last entry of an integer list (`0` for the empty list). -/
def lastZ (l : List ℤ) : ℤ :=
  List.rec (motive := fun _ => ℤ) 0 (fun x t r => Bool.rec (motive := fun _ => ℤ) r x (isNilL t)) l

/-- M173's coprimality loop over `𝔽_p` (`gcdLoop`): `true` iff `f`, `g` (descending, reduced mod `p`, lengths
`m`, `n`, the head of `g` nonzero) are coprime; single-step reductions `f ← b f - a X^d g`, zero heads dropped. -/
def gcdLoop (p : ℕ) (fuel : ℕ) : ℕ → ℕ → List ℕ → List ℕ → Bool :=
  Nat.rec (motive := fun _ => ℕ → ℕ → List ℕ → List ℕ → Bool)
    (fun _ _ _ _ => false)
    (fun _ r m n f g =>
      bif Nat.beq m 0 then Nat.beq n 1
      else bif Nat.beq (headN f) 0 then r (Nat.sub m 1) n (tailN f) g
      else bif Nat.blt m n then r n m g f
      else r (Nat.sub m 1) n (combPad p (headN g) (Nat.sub p (headN f)) (tailN f) (tailN g)) g) fuel

/-- **The check of form 7b.** `p` is prime; `P₁ = G₁ S₁` and `P₂ = G₂ S₂` as dense lists (`P_i` with single,
strictly ascending exponents); `S₁` is not empty and `p` does not divide its last entry; `S₁`, `S₂` mod `p` are
coprime in `𝔽_p[X]`. -/
def coprimeCheck (c : CoprimeCert) : Bool :=
  isPrimeTD c.p && elimEqList c.P1 (mulZL c.G1 c.S1) && elimEqList c.P2 (mulZL c.G2 c.S2) && !(isNilL c.S1) &&
    !(Nat.beq (modZ c.p (lastZ c.S1)) 0) &&
    gcdLoop c.p (Nat.add (Nat.mul 2 (Nat.add (lenL c.S1) (lenL c.S2))) 2) (lenL c.S2) (lenL c.S1)
      (revAcc [] (modL c.p c.S2)) (revAcc [] (modL c.p c.S1))

end

end QS.Cert
