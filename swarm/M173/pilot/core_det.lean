-- M173 pilot P2/P3: kernel cores for integer determinants. Core Lean only, written with List.rec, Nat.rec,
-- Option.rec and the plain Nat/Int operations (the style of swarm/M167/pilot/core_rec2.lean and
-- lean/QS/Defs/CertCheck.lean). Noncomputable: kernel only (decide +kernel).
set_option autoImplicit false

namespace M173

noncomputable def intIsZero (z : Int) : Bool :=
  Int.rec (motive := fun _ => Bool) (fun n => Nat.beq n 0) (fun _ => false) z

/-- `a = b` for integers. -/
noncomputable def intBeq (a b : Int) : Bool := intIsZero (Int.sub a b)

noncomputable def isNilL {α : Type} (l : List α) : Bool :=
  List.rec (motive := fun _ => Bool) true (fun _ _ _ => false) l

/-- Strictness: `k` receives the value of `v` as a literal (`Int.rec` forces `v` and rebinds the literal), so
later terms never hold the formula that computed `v`. Without it the kernel keeps lazy formula DAGs whose
structurally equal copies (Sylvester rows are shifts of each other) make its cache comparisons explode
(measured: order 47, 272 s). -/
noncomputable def forceI {β : Type} (v : Int) (k : Int → β) : β :=
  Int.rec (motive := fun _ => β) (fun n => k (Int.ofNat n)) (fun n => k (Int.negSucc n)) v

/-- The same for `Nat` (`Nat.rec` on a literal passes the literal predecessor). -/
noncomputable def forceN {β : Type} (v : Nat) (k : Nat → β) : β :=
  Nat.rec (motive := fun _ => β) (k 0) (fun m _ => k (Nat.succ m)) v

/-! ## P2: nonsingularity mod p (dense elimination, pivot search, no inverses) -/

/-- The integer `z` reduced to `[0, p)` (`Int.negSucc n = -(n+1)`). -/
noncomputable def modP (p : Nat) (z : Int) : Nat :=
  Int.rec (motive := fun _ => Nat) (fun n => Nat.mod n p) (fun n => Nat.sub (Nat.sub p 1) (Nat.mod n p)) z

noncomputable def consN (x : Nat) (o : Option (List Nat)) : Option (List Nat) :=
  Option.rec (motive := fun _ => Option (List Nat)) none (fun l => some (x :: l)) o

/-- A sparse row (ascending columns, integer values) as a dense row of length `n` mod `p`, from column `j`;
`none` unless every stored entry is consumed (columns ascending and below `n`). -/
noncomputable def densifyAux (p : Nat) (n : Nat) : Nat → List (Nat × Int) → Option (List Nat) :=
  Nat.rec (motive := fun _ => Nat → List (Nat × Int) → Option (List Nat))
    (fun _ sp => Bool.rec (motive := fun _ => Option (List Nat)) none (some []) (isNilL sp))
    (fun _ r j sp => List.rec (motive := fun _ => Option (List Nat))
        (consN 0 (r (Nat.succ j) []))
        (fun e rest _ => bif Nat.beq e.1 j then forceN (modP p e.2) (fun v => consN v (r (Nat.succ j) rest))
          else consN 0 (r (Nat.succ j) (e :: rest))) sp) n

/-- `a * x + nh * y mod p` along the row `r` and the pivot row. -/
noncomputable def combP (p a nh : Nat) (r : List Nat) : List Nat → List Nat :=
  List.rec (motive := fun _ => List Nat → List Nat) (fun _ => [])
    (fun x _ k pr => List.rec (motive := fun _ => List Nat) []
      (fun y pr' _ => forceN (Nat.mod (Nat.add (Nat.mul a x) (Nat.mul nh y)) p) (fun v => v :: k pr')) pr) r

noncomputable def consO (x : List Nat) (o : Option (List (List Nat))) : Option (List (List Nat)) :=
  Option.rec (motive := fun _ => Option (List (List Nat))) none (fun l => some (x :: l)) o

/-- One elimination step mod `p`: the first row with a nonzero head `a` is the pivot row; every later row with
head `h ≠ 0` becomes `a * row - h * pivot` (mod p) without its head; every row with head 0 loses its head.
`none` if no row has a nonzero head (the matrix is singular mod p) or a row is empty. -/
noncomputable def stepP (p : Nat) (rows : List (List Nat)) : Option (List (List Nat)) :=
  (List.rec (motive := fun _ => Option (Nat × List Nat) → Option (List (List Nat)))
    (fun piv => Option.rec (motive := fun _ => Option (List (List Nat))) none (fun _ => some []) piv)
    (fun row _ k piv => List.rec (motive := fun _ => Option (List (List Nat))) none
       (fun h r _ => Option.rec (motive := fun _ => Option (List (List Nat)))
           (bif Nat.beq h 0 then consO r (k none) else k (some (h, r)))
           (fun ar => bif Nat.beq h 0 then consO r (k piv)
             else consO (combP p ar.1 (Nat.sub p h) r ar.2) (k piv)) piv) row)
    rows) none

/-- `n` elimination steps; `true` iff each finds a pivot and no row is left. -/
noncomputable def elimP (p : Nat) (n : Nat) (rows : List (List Nat)) : Bool :=
  Nat.rec (motive := fun _ => List (List Nat) → Bool) (fun rows => isNilL rows)
    (fun _ r rows => Option.rec (motive := fun _ => Bool) false (fun rows' => r rows') (stepP p rows)) n rows

noncomputable def densifyAll (p n : Nat) (m : List (List (Nat × Int))) : Option (List (List Nat)) :=
  List.rec (motive := fun _ => Option (List (List Nat))) (some [])
    (fun row _ r => Option.rec (motive := fun _ => Option (List (List Nat))) none
      (fun d => consO d r) (densifyAux p n 0 row)) m

/-- **P2 check.** The `n × n` integer matrix with sparse rows `m` is nonsingular mod the prime `p`, hence its
integer determinant is nonzero (with p prime; the pilot does not check primality). -/
noncomputable def nonsingModP (p n : Nat) (m : List (List (Nat × Int))) : Bool :=
  Option.rec (motive := fun _ => Bool) false (fun rows => elimP p n rows) (densifyAll p n m)

/-! ## P3: integer determinant by Bareiss's fraction-free elimination, no pivoting -/

/-- `(a * x - h * y) / d` along the row `r` and the pivot row (exact division in Bareiss's algorithm). -/
noncomputable def combZ (a h d : Int) (r : List Int) : List Int → List Int :=
  List.rec (motive := fun _ => List Int → List Int) (fun _ => [])
    (fun x _ k pr => List.rec (motive := fun _ => List Int) []
      (fun y pr' _ => forceI (Int.ediv (Int.sub (Int.mul a x) (Int.mul h y)) d) (fun v => v :: k pr')) pr) r

/-- Bareiss without pivoting on an `n × n` matrix (rows), previous pivot `d` (1 at the start): `some det`, or
`none` if a pivot is zero or the shape is wrong. -/
noncomputable def bareiss (n : Nat) : Int → List (List Int) → Option Int :=
  Nat.rec (motive := fun _ => Int → List (List Int) → Option Int)
    (fun d rows => Bool.rec (motive := fun _ => Option Int) none (some d) (isNilL rows))
    (fun _ r d rows => List.rec (motive := fun _ => Option Int) none
       (fun prow rest _ => List.rec (motive := fun _ => Option Int) none
          (fun a pr _ => Bool.rec (motive := fun _ => Option Int)
              (r a (List.rec (motive := fun _ => List (List Int)) []
                    (fun row _ acc => List.rec (motive := fun _ => List (List Int)) acc
                        (fun h rr _ => combZ a h d rr pr :: acc) row) rest))
              none (intIsZero a)) prow) rows) n

/-- Horner: `c0 + w * (c1 + w * (...))` for the ascending coefficient list. -/
noncomputable def horner (w : Int) (cs : List Int) : Int :=
  List.rec (motive := fun _ => Int) (Int.ofNat 0) (fun c _ r => Int.add c (Int.mul w r)) cs

noncomputable def mapH (w : Int) (cs : List (List Int)) : List Int :=
  List.rec (motive := fun _ => List Int) [] (fun c _ r => horner w c :: r) cs

noncomputable def zeros (k : Nat) : List Int :=
  Nat.rec (motive := fun _ => List Int) [] (fun _ r => Int.ofNat 0 :: r) k

noncomputable def app (xs ys : List Int) : List Int :=
  List.rec (motive := fun _ => List Int) ys (fun x _ r => x :: r) xs

/-- The `cnt` shifted copies `0^r v 0^(cnt-1-r)`, r = 0 .. cnt-1. -/
noncomputable def shifted (v : List Int) (cnt : Nat) : List (List Int) :=
  (Nat.rec (motive := fun _ => Nat → List (List Int)) (fun _ => [])
    (fun _ rec r => app (zeros r) (app v (zeros (Nat.sub (Nat.sub cnt 1) r))) :: rec (Nat.succ r)) cnt) 0

/-- The Sylvester matrix in U of f, g at W0 = w: `fd`, `gd` are the coefficients in U, **descending**, each an
ascending coefficient list in W0; m = deg_U f, n = deg_U g. -/
noncomputable def sylv (w : Int) (m n : Nat) (fd gd : List (List Int)) : List (List Int) :=
  List.rec (motive := fun _ => List (List Int)) (shifted (mapH w gd) m) (fun r _ acc => r :: acc)
    (shifted (mapH w fd) n)

/-- **P3 check at one point.** `det Syl_U(f, g)(w) = R(w)` with `R` the stored eliminant (ascending in W0). -/
noncomputable def sylvAt (m n : Nat) (fd gd : List (List Int)) (R : List Int) (w : Int) : Bool :=
  Option.rec (motive := fun _ => Bool) false (fun v => intBeq v (horner w R))
    (bareiss (Nat.add m n) (Int.ofNat 1) (sylv w m n fd gd))

/-- The check at every point of the list. -/
noncomputable def sylvAll (m n : Nat) (fd gd : List (List Int)) (R : List Int) (ws : List Int) : Bool :=
  List.rec (motive := fun _ => Bool) true (fun w _ r => sylvAt m n fd gd R w && r) ws

/-! ## P3, collision-free: fraction-free elimination modulo an odd `M` (values stay below `M`)

For an `n × n` integer matrix A, the rows `r_i ← a r_i - h_i p` (a, p the pivot and pivot row, h_i the heads)
give a matrix of order k from one of order k+1 with det(new) = a^(k-1) det(old). So the last 1 × 1 entry V
satisfies V = det(A) * F with F = prod a_k^(k-1), all mod M. If gcd(F, M) = 1 (checked per pivot) and
V = R(w) F mod M, then det(A) = R(w) mod M, hence det(A) = R(w) once |det(A) - R(w)| < M (Hadamard). -/

noncomputable def mapComb (M a : Nat) (pr : List Nat) (rest : List (List Nat)) : List (List Nat) :=
  List.rec (motive := fun _ => List (List Nat)) []
    (fun row _ acc => List.rec (motive := fun _ => List (List Nat)) acc
      (fun h rr _ => combP M a (Nat.sub M h) rr pr :: acc) row) rest

/-- `some (V, F)` after the elimination of an `(n+1) × (n+1)` matrix, `none` if a pivot is not a unit mod M. -/
noncomputable def elimM (M : Nat) (n : Nat) : Nat → List (List Nat) → Option (Nat × Nat) :=
  Nat.rec (motive := fun _ => Nat → List (List Nat) → Option (Nat × Nat))
    (fun F rows => List.rec (motive := fun _ => Option (Nat × Nat)) none
       (fun prow rest _ => List.rec (motive := fun _ => Option (Nat × Nat)) none
          (fun a _ _ => Bool.rec (motive := fun _ => Option (Nat × Nat)) none (some (a, F)) (isNilL rest)) prow) rows)
    (fun k r F rows => List.rec (motive := fun _ => Option (Nat × Nat)) none
       (fun prow rest _ => List.rec (motive := fun _ => Option (Nat × Nat)) none
          (fun a pr _ => Bool.rec (motive := fun _ => Option (Nat × Nat)) none
             (forceN (Nat.mod (Nat.mul F (Nat.pow a k)) M) (fun F' => r F' (mapComb M a pr rest)))
             (Nat.beq (Nat.gcd a M) 1)) prow) rows) n

noncomputable def modRows (M : Nat) (rows : List (List Int)) : List (List Nat) :=
  List.rec (motive := fun _ => List (List Nat)) []
    (fun row _ acc => List.rec (motive := fun _ => List Nat) [] (fun z _ r => modP M z :: r) row :: acc) rows

noncomputable def natAbs' (z : Int) : Nat :=
  Int.rec (motive := fun _ => Nat) (fun n => n) (fun n => Nat.succ n) z

noncomputable def maxAbs (rows : List (List Int)) : Nat :=
  List.rec (motive := fun _ => Nat) 0
    (fun row _ r => List.rec (motive := fun _ => Nat) r
      (fun z _ r' => bif Nat.blt r' (natAbs' z) then natAbs' z else r') row) rows

noncomputable def fact (n : Nat) : Nat := Nat.rec (motive := fun _ => Nat) 1 (fun k r => Nat.mul (Nat.succ k) r) n

/-- **P3 check at one point, mod M**, with its range check: `N! c^N + |R(w)| < M` (c = the largest |entry|,
`Matrix.det_le` gives |det| ≤ N! c^N), so the congruence decides the equality. -/
noncomputable def sylvAtM (M : Nat) (m n : Nat) (fd gd : List (List Int)) (R : List Int) (w : Int) : Bool :=
  Bool.rec (motive := fun _ => Bool) false
    (Option.rec (motive := fun _ => Bool) false
      (fun vf => Nat.beq vf.1 (Nat.mod (Nat.mul (modP M (horner w R)) vf.2) M))
      (elimM M (Nat.sub (Nat.add m n) 1) 1 (modRows M (sylv w m n fd gd))))
    (Nat.blt (Nat.add (Nat.mul (fact (Nat.add m n)) (Nat.pow (maxAbs (sylv w m n fd gd)) (Nat.add m n)))
      (natAbs' (horner w R))) M)

noncomputable def sylvAllM (M : Nat) (m n : Nat) (fd gd : List (List Int)) (R : List Int) (ws : List Int) : Bool :=
  List.rec (motive := fun _ => Bool) true (fun w _ r => sylvAtM M m n fd gd R w && r) ws

/-! ## P2, packed: each row is one `Nat` with `W`-bit slots (SIMD within a GMP number)

A row `(x_0, …, x_{k-1})` with `x_j < 2p` is `Σ x_j 2^(jW)`. A row operation is a few GMP operations on whole
rows: `V = a T + (2p - h) P` (slot values < 8p² < 2^35), then Barrett slot by slot,
`Q = ((V μ) >>> s) &&& MQ`, `R = V - Q p`, with μ = ⌊2^s / p⌋, s = 49, so every slot of `R` is in `[0, 2p)` and
congruent to `a x + (2p - h) y` mod p. No slot carries: `v μ < 2^35 · 2^34 ≤ 2^W` for `W = 72` and `p < 2^16`. -/

/-- One row operation on packed rows. -/
noncomputable def combPk (p s mu MQ a h T PT : Nat) : Nat :=
  forceN (Nat.add (Nat.mul a T) (Nat.mul (Nat.sub (Nat.mul 2 p) h) PT)) (fun V =>
    forceN (Nat.land (Nat.shiftRight (Nat.mul V mu) s) MQ) (fun Q => Nat.sub V (Nat.mul Q p)))

noncomputable def consNat (x : Nat) (o : Option (List Nat)) : Option (List Nat) :=
  Option.rec (motive := fun _ => Option (List Nat)) none (fun l => some (x :: l)) o

/-- One elimination step on packed rows (as `stepP`): pivot = first row whose head is nonzero mod p. -/
noncomputable def stepPk (p W s mu MQ : Nat) (rows : List Nat) : Option (List Nat) :=
  (List.rec (motive := fun _ => Option (Nat × Nat) → Option (List Nat))
    (fun piv => Option.rec (motive := fun _ => Option (List Nat)) none (fun _ => some []) piv)
    (fun R _ k piv =>
      forceN (Nat.land R (Nat.sub (Nat.shiftLeft 1 W) 1)) (fun h => forceN (Nat.shiftRight R W) (fun T =>
        Option.rec (motive := fun _ => Option (List Nat))
          (bif Nat.beq (Nat.mod h p) 0 then consNat T (k none) else k (some (h, T)))
          (fun aP => bif Nat.beq (Nat.mod h p) 0 then consNat T (k piv)
            else forceN (combPk p s mu MQ aP.1 h T aP.2) (fun R' => consNat R' (k piv))) piv)))
    rows) none

noncomputable def elimPk (p W s mu MQ : Nat) (n : Nat) (rows : List Nat) : Bool :=
  Nat.rec (motive := fun _ => List Nat → Bool) (fun rows => isNilL rows)
    (fun _ r rows => Option.rec (motive := fun _ => Bool) false (fun rows' => r rows') (stepPk p W s mu MQ rows)) n rows

/-- Pack a sparse integer row (strictly ascending columns below `n`, checked) into slots of `W` bits, mod p. -/
noncomputable def packRow (p W n : Nat) (row : List (Nat × Int)) : Option Nat :=
  (List.rec (motive := fun _ => Nat → Option Nat)
    (fun _ => some 0)
    (fun e _ r lo => bif Nat.ble lo e.1 && Nat.blt e.1 n then
        Option.rec (motive := fun _ => Option Nat) none
          (fun acc => forceN (Nat.add (Nat.shiftLeft (modP p e.2) (Nat.mul e.1 W)) acc) some) (r (Nat.succ e.1))
      else none) row) 0

noncomputable def packAll (p W n : Nat) (m : List (List (Nat × Int))) : Option (List Nat) :=
  List.rec (motive := fun _ => Option (List Nat)) (some [])
    (fun row _ r => Option.rec (motive := fun _ => Option (List Nat)) none (fun x => consNat x r) (packRow p W n row)) m

/-- The Barrett slot mask for `n` slots: `Σ_{j<n} (2^(W-s) - 1) 2^(jW)`. -/
noncomputable def slotMask (W s n : Nat) : Nat :=
  Nat.mul (Nat.sub (Nat.shiftLeft 1 (Nat.sub W s)) 1)
    (Nat.div (Nat.sub (Nat.shiftLeft 1 (Nat.mul n W)) 1) (Nat.sub (Nat.shiftLeft 1 W) 1))

/-- **P2 check, packed.** p prime with 2^15 < p < 2^16; W = 72, s = 49, μ = ⌊2^49 / p⌋ (checked here). -/
noncomputable def nonsingModPk (p n : Nat) (m : List (List (Nat × Int))) : Bool :=
  bif Nat.blt 32768 p && Nat.blt p 65536 then
    Option.rec (motive := fun _ => Bool) false
      (fun rows => elimPk p 72 49 (Nat.div (Nat.shiftLeft 1 49) p) (slotMask 72 49 n) n rows) (packAll p 72 n m)
  else false

/-! ## P3, Euclid: the resultant at a point by pseudo-remainders mod M (Mathlib's resultant lemmas)

`Res_{m,n}(f, g)` (Mathlib's `Polynomial.resultant f g m n`, formal degrees) by
- `n = 0`: `g_0^m`; `m = 0`: `f_0^n` (`resultant_C_zero_right`, `resultant_C_zero_left`);
- `m < n`: `(-1)^(mn) Res_{n,m}(g, f)` (`resultant_comm`);
- else, with `a = f_m`, `b = g_n`: `b^n Res(f, g) = Res(b f - a x^(m-n) g, g)` (`resultant_C_mul_left`,
  `resultant_add_mul_left`) `= (-1)^n b Res_{m-1,n}(f', g)` (`resultant_succ_left_deg`), f' the reduced f
  without its zero head.
Invariant `Res(f₀, g₀) F = C Res(f, g)` mod M; about m·n coefficient updates instead of (m+n)³/3. -/

/-- `a x + nh y mod M` from the top, `y = 0` once the second list ends. -/
noncomputable def combPad (M a nh : Nat) (r : List Nat) : List Nat → List Nat :=
  List.rec (motive := fun _ => List Nat → List Nat) (fun _ => [])
    (fun x _ k pr => List.rec (motive := fun _ => List Nat)
       (forceN (Nat.mod (Nat.mul a x) M) (fun v => v :: k []))
       (fun y pr' _ => forceN (Nat.mod (Nat.add (Nat.mul a x) (Nat.mul nh y)) M) (fun v => v :: k pr')) pr) r

noncomputable def negPow (M e : Nat) : Nat := bif Nat.beq (Nat.mod e 2) 0 then 1 else Nat.sub M 1

noncomputable def headN (l : List Nat) : Nat := List.rec (motive := fun _ => Nat) 0 (fun x _ _ => x) l

noncomputable def tailN (l : List Nat) : List Nat := List.rec (motive := fun _ => List Nat) [] (fun _ t _ => t) l

noncomputable def resLoop (M : Nat) (fuel : Nat) :
    Nat → Nat → List Nat → List Nat → Nat → Nat → Option (Nat × Nat) :=
  Nat.rec (motive := fun _ => Nat → Nat → List Nat → List Nat → Nat → Nat → Option (Nat × Nat))
    (fun _ _ _ _ _ _ => none)
    (fun _ r m n f g F C =>
      bif Nat.beq n 0 then some (F, Nat.mod (Nat.mul C (Nat.mod (Nat.pow (headN g) m) M)) M)
      else bif Nat.beq m 0 then some (F, Nat.mod (Nat.mul C (Nat.mod (Nat.pow (headN f) n) M)) M)
      else bif Nat.blt m n then r n m g f F (Nat.mod (Nat.mul C (negPow M (Nat.mul m n))) M)
      else forceN (headN g) (fun b => forceN (headN f) (fun a =>
             forceN (Nat.mod (Nat.mul F (Nat.mod (Nat.pow b n) M)) M) (fun F' =>
             forceN (Nat.mod (Nat.mul (Nat.mul C b) (negPow M n)) M) (fun C' =>
               r (Nat.sub m 1) n (combPad M b (Nat.sub M a) (tailN f) (tailN g)) g F' C'))))) fuel

noncomputable def modL (M : Nat) (l : List Int) : List Nat :=
  List.rec (motive := fun _ => List Nat) [] (fun z _ r => modP M z :: r) l

/-- **P3 check at one point, Euclid mod M**, with the range check `N! c^N + |R(w)| < M` (c = the largest
|coefficient| of f(w), g(w), the entries of the Sylvester matrix). -/
noncomputable def resAtE (M : Nat) (m n : Nat) (fd gd : List (List Int)) (R : List Int) (w : Int) : Bool :=
  Bool.rec (motive := fun _ => Bool) false
    (Option.rec (motive := fun _ => Bool) false
      (fun FV => Nat.beq (Nat.gcd FV.1 M) 1 && Nat.beq FV.2 (Nat.mod (Nat.mul (modP M (horner w R)) FV.1) M))
      (resLoop M (Nat.add (Nat.mul 3 (Nat.add m n)) 3) m n (modL M (mapH w fd)) (modL M (mapH w gd)) 1 1))
    (Nat.blt (Nat.add (Nat.mul (fact (Nat.add m n)) (Nat.pow (maxAbs [mapH w fd, mapH w gd]) (Nat.add m n)))
      (natAbs' (horner w R))) M)

noncomputable def resAllE (M : Nat) (m n : Nat) (fd gd : List (List Int)) (R : List Int) (ws : List Int) : Bool :=
  List.rec (motive := fun _ => Bool) true (fun w _ r => resAtE M m n fd gd R w && r) ws

/-! ## Kind 7, last step: coprimality mod p of S_i = R_i / W0^(L_i) (stored R_i, ascending)

`gcd(S̄1, S̄2) = 1` in `𝔽_p[x]` and `p ∤ lc(S1)` imply that S1, S2 are coprime over ℚ (a primitive common factor h
over ℤ has lc(h) | lc(S1), so h̄ has the degree of h and divides both). Euclid by single-step reductions
`f ← b f - a x^d g` (b = lc g ≠ 0, a = lc f), leading zeros dropped. -/

noncomputable def revAcc (acc : List Nat) (l : List Nat) : List Nat :=
  (List.rec (motive := fun _ => List Nat → List Nat) (fun acc => acc) (fun x _ r acc => r (x :: acc)) l) acc

noncomputable def lenN (l : List Nat) : Nat := List.rec (motive := fun _ => Nat) 0 (fun _ _ r => Nat.succ r) l

/-- `true` iff f, g (descending, lengths m, n, head of g nonzero mod p) are coprime over 𝔽_p. -/
noncomputable def gcdLoop (p : Nat) (fuel : Nat) : Nat → Nat → List Nat → List Nat → Bool :=
  Nat.rec (motive := fun _ => Nat → Nat → List Nat → List Nat → Bool)
    (fun _ _ _ _ => false)
    (fun _ r m n f g =>
      bif Nat.beq m 0 then Nat.beq n 1
      else bif Nat.beq (headN f) 0 then r (Nat.sub m 1) n (tailN f) g
      else bif Nat.blt m n then r n m g f
      else r (Nat.sub m 1) n (combPad p (headN g) (Nat.sub p (headN f)) (tailN f) (tailN g)) g) fuel

/-- The first `L` entries are exactly zero; returns the rest. -/
noncomputable def dropZeros (L : Nat) (l : List Int) : Option (List Int) :=
  (Nat.rec (motive := fun _ => List Int → Option (List Int)) (fun l => some l)
    (fun _ r l => List.rec (motive := fun _ => Option (List Int)) none
      (fun z t _ => Bool.rec (motive := fun _ => Option (List Int)) none (r t) (intIsZero z)) l) L) l

/-- **Kind 7 closing.** R1, R2 ascending in W0; S_i = R_i / W0^(L_i) (the dropped coefficients checked zero);
`p ∤ lc(S1)` and `gcd(S̄1, S̄2) = 1` mod p (p prime, not checked here). -/
noncomputable def coprimeModP (p L1 L2 : Nat) (R1 R2 : List Int) : Bool :=
  Option.rec (motive := fun _ => Bool) false (fun S1 =>
    Option.rec (motive := fun _ => Bool) false (fun S2 =>
      forceN 0 (fun _ =>
        Bool.rec (motive := fun _ => Bool)
          (gcdLoop p (Nat.add (Nat.mul 2 (Nat.add (lenN (modL p S1)) (lenN (modL p S2)))) 2) (lenN (modL p S2)) (lenN (modL p S1))
            (revAcc [] (modL p S2)) (revAcc [] (modL p S1)))
          false (Nat.beq (headN (revAcc [] (modL p S1))) 0)))
      (dropZeros L2 R2)) (dropZeros L1 R1)

/-! ## P2, packed, in segments: stored checkpoints (the packed rows after k steps) bound each theorem's memory -/

noncomputable def stepsPk (p W s mu MQ : Nat) (k : Nat) (rows : List Nat) : Option (List Nat) :=
  Nat.rec (motive := fun _ => List Nat → Option (List Nat)) (fun rows => some rows)
    (fun _ r rows => Option.rec (motive := fun _ => Option (List Nat)) none (fun rows' => r rows')
      (stepPk p W s mu MQ rows)) k rows

noncomputable def natListBeq : List Nat → List Nat → Bool :=
  fun xs => List.rec (motive := fun _ => List Nat → Bool) (fun ys => isNilL ys)
    (fun x _ r ys => List.rec (motive := fun _ => Bool) false (fun y ys' _ => Nat.beq x y && r ys') ys) xs

/-- `k` packed steps from `rows` give exactly the stored checkpoint `cp` (constants of `nonsingModPk`). -/
noncomputable def segPk (p n k : Nat) (rows cp : List Nat) : Bool :=
  Option.rec (motive := fun _ => Bool) false (fun r => natListBeq r cp)
    (stepsPk p 72 49 (Nat.div (Nat.shiftLeft 1 49) p) (slotMask 72 49 n) k rows)

/-- The first segment starts from the stored sparse matrix. -/
noncomputable def segPk0 (p n k : Nat) (m : List (List (Nat × Int))) (cp : List Nat) : Bool :=
  bif Nat.blt 32768 p && Nat.blt p 65536 then
    Option.rec (motive := fun _ => Bool) false (fun rows => segPk p n k rows cp) (packAll p 72 n m)
  else false

/-- The last segment: the remaining `k` steps succeed. -/
noncomputable def segPkLast (p n k : Nat) (rows : List Nat) : Bool :=
  elimPk p 72 49 (Nat.div (Nat.shiftLeft 1 49) p) (slotMask 72 49 n) k rows

/-! ## P2, packed and salted: the head at the top slot, a never-pivoted salt column in slot 0

The kernel hashes a literal by its low 64 bits. With the head in slot 0, the low 64 bits of a packed row are its
next entry, mostly zero early in a sparse elimination, so most row literals collide (measured: the 203 minor's
first 60 steps take 12.9 s, the next 70 steps 1.5 s). Here column j of the n real columns sits in slot n - j,
and slot 0 carries a salt (row i: (i+1)·40503 mod p), combined by the row operations like any column and never
pivoted, so the low bits of the row literals stay spread. -/

noncomputable def stepPkR (p W s mu MQ len : Nat) (rows : List Nat) : Option (List Nat) :=
  (List.rec (motive := fun _ => Option (Nat × Nat) → Option (List Nat))
    (fun piv => Option.rec (motive := fun _ => Option (List Nat)) none (fun _ => some []) piv)
    (fun R _ k piv =>
      forceN (Nat.shiftRight R (Nat.mul len W)) (fun h =>
        forceN (Nat.land R (Nat.sub (Nat.shiftLeft 1 (Nat.mul len W)) 1)) (fun T =>
        Option.rec (motive := fun _ => Option (List Nat))
          (bif Nat.beq (Nat.mod h p) 0 then consNat T (k none) else k (some (h, T)))
          (fun aP => bif Nat.beq (Nat.mod h p) 0 then consNat T (k piv)
            else forceN (combPk p s mu MQ aP.1 h T aP.2) (fun R' => consNat R' (k piv))) piv)))
    rows) none

/-- `n` steps; at the step with `len` real columns left the head is slot `len`. -/
noncomputable def elimPkR (p W s mu MQ : Nat) (n : Nat) (rows : List Nat) : Bool :=
  Nat.rec (motive := fun _ => List Nat → Bool) (fun rows => isNilL rows)
    (fun k r rows => Option.rec (motive := fun _ => Bool) false (fun rows' => r rows')
      (stepPkR p W s mu MQ (Nat.succ k) rows)) n rows

noncomputable def packRowR (p W n salt : Nat) (row : List (Nat × Int)) : Option Nat :=
  (List.rec (motive := fun _ => Nat → Option Nat)
    (fun _ => some salt)
    (fun e _ r lo => bif Nat.ble lo e.1 && Nat.blt e.1 n then
        Option.rec (motive := fun _ => Option Nat) none
          (fun acc => forceN (Nat.add (Nat.shiftLeft (modP p e.2) (Nat.mul (Nat.sub n e.1) W)) acc) some)
          (r (Nat.succ e.1))
      else none) row) 0

noncomputable def packAllR (p W n : Nat) (m : List (List (Nat × Int))) : Option (List Nat) :=
  (List.rec (motive := fun _ => Nat → Option (List Nat)) (fun _ => some [])
    (fun row _ r i => Option.rec (motive := fun _ => Option (List Nat)) none (fun x => consNat x (r (Nat.succ i)))
      (packRowR p W n (Nat.mod (Nat.mul (Nat.succ i) 40503) p) row)) m) 0

/-- **P2 check, packed and salted** (the same constants as `nonsingModPk`; n + 1 slots). -/
noncomputable def nonsingModPkR (p n : Nat) (m : List (List (Nat × Int))) : Bool :=
  bif Nat.blt 32768 p && Nat.blt p 65536 then
    Option.rec (motive := fun _ => Bool) false
      (fun rows => elimPkR p 72 49 (Nat.div (Nat.shiftLeft 1 49) p) (slotMask 72 49 (Nat.succ n)) n rows)
      (packAllR p 72 n m)
  else false

/-! Segments for the salted packed elimination. `len` = real columns left at the start of the segment. -/

noncomputable def stepsPkR (p W s mu MQ : Nat) (k len : Nat) (rows : List Nat) : Option (List Nat) :=
  (Nat.rec (motive := fun _ => Nat → List Nat → Option (List Nat)) (fun _ rows => some rows)
    (fun _ r len rows => Option.rec (motive := fun _ => Option (List Nat)) none (fun rows' => r (Nat.sub len 1) rows')
      (stepPkR p W s mu MQ len rows)) k) len rows

noncomputable def segPkR (p n k len : Nat) (rows cp : List Nat) : Bool :=
  Option.rec (motive := fun _ => Bool) false (fun r => natListBeq r cp)
    (stepsPkR p 72 49 (Nat.div (Nat.shiftLeft 1 49) p) (slotMask 72 49 (Nat.succ n)) k len rows)

noncomputable def segPkR0 (p n k : Nat) (m : List (List (Nat × Int))) (cp : List Nat) : Bool :=
  bif Nat.blt 32768 p && Nat.blt p 65536 then
    Option.rec (motive := fun _ => Bool) false (fun rows => segPkR p n k n rows cp) (packAllR p 72 n m)
  else false

noncomputable def segPkRLast (p n k : Nat) (rows : List Nat) : Bool :=
  elimPkR p 72 49 (Nat.div (Nat.shiftLeft 1 49) p) (slotMask 72 49 (Nat.succ n)) k rows

end M173
