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

end M173
