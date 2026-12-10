module

public import QS.Defs.CertModArith
public import Mathlib.Data.Matrix.Basic

/-! Kind 8 of the certificate inventory: nonzero minors mod a prime, and small exact determinants
(`lean/statements/CertElimDet.md`, stored forms 8a and 8b; M173's forms, `swarm/M173/result.md` §3, with its
referee's additions, `swarm/M173/REVIEW.md` verdicts 4, 7).

The meaning of the data (`entryOf`, `fullMat`, `keptCols`, `minorMat`, `detMat`) is stated with Mathlib's `Matrix`; the
checkers (`minorHead`, `minorSeg`, `detCheck`) are Boolean functions for the kernel, in the style of
`QS/Defs/CertCheck.lean`. -/

@[expose] public section

namespace QS.Cert

open ModArith

noncomputable section

/-! ## The meaning -/

/-- The entry in column `j` of a sparse row (pairs column, value): the sum of the values paired with `j`. -/
def entryOf (row : List (ℕ × ℤ)) (j : ℕ) : ℤ :=
  ((row.filter fun t => t.1 == j).map Prod.snd).sum

/-! ## Stored form 8a: a nonzero minor mod p -/

/-- Stored form 8a. `rows`: the sparse rows of an integer matrix with `ncols` columns; `rowSel`: the rows of a minor;
`omitCols`: the columns left out of it (M160's format: row indices and omitted columns); `cps`: checkpoints (steps
of the segment, packed rows after it); `p`: the prime. -/
structure MinorCert where
  p : ℕ
  ncols : ℕ
  rows : List (List (ℕ × ℤ))
  rowSel : List ℕ
  omitCols : List ℕ
  cps : List (ℕ × List ℕ)

/-- The matrix of form 8a, `rows.length × ncols`. -/
def fullMat (c : MinorCert) : Matrix (Fin c.rows.length) (Fin c.ncols) ℤ :=
  Matrix.of fun i j => entryOf c.rows[i] j

/-- The columns of the minor: those below `ncols` that are not in `omitCols`, ascending. -/
def keptCols (c : MinorCert) : List ℕ :=
  (List.range c.ncols).filter fun j => !(c.omitCols.contains j)

/-- The minor of form 8a: rows `rowSel` in the listed order, columns `keptCols` (indexed by `Fin rowSel.length`;
the head check makes `keptCols` as long). -/
def minorMat (c : MinorCert) : Matrix (Fin c.rowSel.length) (Fin c.rowSel.length) ℤ :=
  Matrix.of fun i j => entryOf (c.rows.getD c.rowSel[i] []) ((keptCols c).getD j 0)

/-- The slot width and the Barrett shift of the packed rows (M173: `W = 72`, `s = 49`, for `2^15 < p < 2^16`). -/
def slotW : ℕ := 72

/-- The Barrett shift. -/
def slotS : ℕ := 49

/-- One row operation on packed rows: `V = a T + (2p - h) P`, then slot by slot `Q = ((V μ) >>> s) &&& MQ`,
`V - Q p` (M173's `combPk`). -/
def combPk (p s mu MQ a h T PT : ℕ) : ℕ :=
  forceN (Nat.add (Nat.mul a T) (Nat.mul (Nat.sub (Nat.mul 2 p) h) PT)) (fun V =>
    forceN (Nat.land (Nat.shiftRight (Nat.mul V mu) s) MQ) (fun Q => Nat.sub V (Nat.mul Q p)))

/-- `x :: l` inside `Option`. -/
def consNat (x : ℕ) (o : Option (List ℕ)) : Option (List ℕ) :=
  Option.rec (motive := fun _ => Option (List ℕ)) none (fun l => some (x :: l)) o

/-- One elimination step on salted packed rows with `len` real columns left (M173's `stepPkR`): the head of a row
is its top slot `len`; the pivot row is the first whose head is nonzero mod `p`; every later row with a nonzero
head `h` becomes `a T - h P` (mod p, slot by slot) without its head, every row with head `0` loses its head; the
pivot row is dropped. `none` if no row has a nonzero head. The salt in slot 0 is combined like a column and never
pivoted. -/
def stepPkR (p W s mu MQ len : ℕ) (rows : List ℕ) : Option (List ℕ) :=
  (List.rec (motive := fun _ => Option (ℕ × ℕ) → Option (List ℕ))
    (fun piv => Option.rec (motive := fun _ => Option (List ℕ)) none (fun _ => some []) piv)
    (fun R _ k piv =>
      forceN (Nat.shiftRight R (Nat.mul len W)) (fun h =>
        forceN (Nat.land R (Nat.sub (Nat.shiftLeft 1 (Nat.mul len W)) 1)) (fun T =>
        Option.rec (motive := fun _ => Option (List ℕ))
          (bif Nat.beq (Nat.mod h p) 0 then consNat T (k none) else k (some (h, T)))
          (fun aP => bif Nat.beq (Nat.mod h p) 0 then consNat T (k piv)
            else forceN (combPk p s mu MQ aP.1 h T aP.2) (fun R' => consNat R' (k piv))) piv)))
    rows) none

/-- `k` steps from `len` real columns; `none` if a step finds no pivot. -/
def stepsPkR (p W s mu MQ : ℕ) (k len : ℕ) (rows : List ℕ) : Option (List ℕ) :=
  (Nat.rec (motive := fun _ => ℕ → List ℕ → Option (List ℕ)) (fun _ rows => some rows)
    (fun _ r len rows => Option.rec (motive := fun _ => Option (List ℕ)) none (fun rows' => r (Nat.sub len 1) rows')
      (stepPkR p W s mu MQ len rows)) k) len rows

/-- All `n` remaining steps succeed and no row is left (M173's `elimPkR`). -/
def elimPkR (p W s mu MQ : ℕ) (n : ℕ) (rows : List ℕ) : Bool :=
  Nat.rec (motive := fun _ => List ℕ → Bool) (fun rows => isNilL rows)
    (fun k r rows => Option.rec (motive := fun _ => Bool) false (fun rows' => r rows')
      (stepPkR p W s mu MQ (Nat.succ k) rows)) n rows

/-- The Barrett slot mask for `n` slots: `Σ_{j<n} (2^(W-s) - 1) 2^(jW)`. -/
def slotMask (W s n : ℕ) : ℕ :=
  Nat.mul (Nat.sub (Nat.shiftLeft 1 (Nat.sub W s)) 1)
    (Nat.div (Nat.sub (Nat.shiftLeft 1 (Nat.mul n W)) 1) (Nat.sub (Nat.shiftLeft 1 W) 1))

/-- `t` plus the entry `v` (mod `p`) in slot `slot` (width `W`). -/
def addSlot (p W slot : ℕ) (v : ℤ) (t : Option ℕ) : Option ℕ :=
  Option.rec (motive := fun _ => Option ℕ) none (fun t => some (Nat.add (Nat.shiftLeft (modZ p v) (Nat.mul slot W)) t)) t

/-- Pack one row of the minor: walking the row (columns strictly ascending from `lo` and below `ncols`, checked)
and the omitted columns `om` (ascending; `cnt` of them passed) together, the entry in column `col` goes to slot
`N - (col - cnt)`, mod `p`; entries in omitted columns are skipped; the salt is in slot 0. A right fold, as M173's
packing: no partial sum is forced. -/
def packOmit (p W N ncols salt : ℕ) (fuel : ℕ) : List (ℕ × ℤ) → List ℕ → ℕ → ℕ → Option ℕ :=
  Nat.rec (motive := fun _ => List (ℕ × ℤ) → List ℕ → ℕ → ℕ → Option ℕ)
    (fun _ _ _ _ => none)
    (fun _ r es om cnt lo =>
      List.rec (motive := fun _ => Option ℕ) (some salt)
        (fun e es' _ => bif Nat.ble lo e.1 && Nat.blt e.1 ncols then
            forceN (Nat.succ e.1) fun lo' =>
            List.rec (motive := fun _ => Option ℕ)
              (addSlot p W (Nat.sub N (Nat.sub e.1 cnt)) e.2 (r es' [] cnt lo'))
              (fun o om' _ => bif Nat.blt o e.1 then forceN (Nat.succ cnt) (fun cnt' => r es om' cnt' lo)
                else bif Nat.beq o e.1 then r es' om cnt lo'
                else addSlot p W (Nat.sub N (Nat.sub e.1 cnt)) e.2 (r es' om cnt lo')) om
          else none) es) fuel

/-- The rows of the minor packed (salted: row `k` of the minor gets the salt `(k+1)·40503 mod p` in slot 0), by one
walk through `rows` and `rowSel` together. -/
def packMinor (c : MinorCert) : Option (List ℕ) :=
  forceN (Nat.sub c.ncols (lenL c.omitCols)) fun N =>
  (List.rec (motive := fun _ => ℕ → List ℕ → ℕ → Option (List ℕ))
    (fun _ sel _ => bif isNilL sel then some [] else none)
    (fun row _ r i sel k => List.rec (motive := fun _ => Option (List ℕ)) (some [])
      (fun s sel' _ => forceN (Nat.succ i) fun i' => bif Nat.beq s i then
          Option.rec (motive := fun _ => Option (List ℕ)) none (fun x => forceN (Nat.succ k) fun k' => consNat x (r i' sel' k'))
            (packOmit c.p slotW N c.ncols (Nat.mod (Nat.mul (Nat.succ k) 40503) c.p)
              (Nat.add (lenL row) (Nat.add (lenL c.omitCols) 1)) row c.omitCols 0 0)
        else r i' sel k) sel)
    c.rows) 0 c.rowSel 0

/-- **The head check of form 8a.** `2^15 < p < 2^16` and `p` prime; `rowSel` strictly ascending below the number
of rows; `omitCols` strictly ascending below `ncols`; the minor square (`rowSel.length = ncols - omitCols.length`);
the steps of the checkpoints sum to at most its order. -/
def minorHead (c : MinorCert) : Bool :=
  Nat.blt 32768 c.p && Nat.blt c.p 65536 && isPrimeTD c.p && ascBelow c.rowSel (lenL c.rows) &&
    ascBelow c.omitCols c.ncols && Nat.beq (lenL c.rowSel) (Nat.sub c.ncols (lenL c.omitCols)) &&
    Nat.ble (sumN (List.rec (motive := fun _ => List ℕ) [] (fun cp _ r => cp.1 :: r) c.cps)) (lenL c.rowSel)

/-- Checkpoint `k` (counted from 0; `(0, [])` if there is none). -/
def cpAt (cps : List (ℕ × List ℕ)) (k : ℕ) : ℕ × List ℕ :=
  (List.rec (motive := fun _ => ℕ → ℕ × List ℕ) (fun _ => (0, []))
    (fun cp _ r k => bif Nat.beq k 0 then cp else r (Nat.sub k 1)) cps) k

/-- The steps of the checkpoints before checkpoint `k`. -/
def stepsBefore (cps : List (ℕ × List ℕ)) (k : ℕ) : ℕ :=
  (List.rec (motive := fun _ => ℕ → ℕ) (fun _ => 0)
    (fun cp _ r k => bif Nat.beq k 0 then 0 else Nat.add cp.1 (r (Nat.sub k 1))) cps) k

/-- **Segment `k` of form 8a** (`0 ≤ k ≤ cps.length`). It starts from the packed minor (`k = 0`) or from the rows of
checkpoint `k - 1`, with `N -` (the steps before) real columns left. If `k < cps.length`, it runs the steps of
checkpoint `k` and must give exactly its rows; otherwise it must eliminate every remaining column. -/
def minorSeg (c : MinorCert) (k : ℕ) : Bool :=
  forceN (lenL c.rowSel) fun N =>
  forceN (Nat.div (Nat.shiftLeft 1 slotS) c.p) fun mu =>
  forceN (slotMask slotW slotS (Nat.succ N)) fun MQ =>
  forceN (Nat.sub N (stepsBefore c.cps k)) fun len =>
    Option.rec (motive := fun _ => Bool) false
      (fun rows => bif Nat.blt k (lenL c.cps) then
          Option.rec (motive := fun _ => Bool) false (fun rs => eqListN rs (cpAt c.cps k).2)
            (stepsPkR c.p slotW slotS mu MQ (cpAt c.cps k).1 len rows)
        else elimPkR c.p slotW slotS mu MQ len rows)
      (bif Nat.beq k 0 then packMinor c else some (cpAt c.cps (Nat.sub k 1)).2)

/-! ## Stored form 8b: a small exact determinant -/

/-- Stored form 8b: a dense square integer matrix (rows), the claimed determinant `det`, and `K`, the modulus
`M = 2^K - 1` of the check. -/
structure DetCert where
  K : ℕ
  mat : List (List ℤ)
  det : ℤ

/-- The matrix of form 8b, `mat.length × mat.length` (a missing entry counts as `0`). -/
def detMat (c : DetCert) : Matrix (Fin c.mat.length) (Fin c.mat.length) ℤ :=
  Matrix.of fun i j => c.mat[i].getD j 0

/-- `a x + nh y mod M` along two rows of equal length. -/
def combP (M a nh : ℕ) (r : List ℕ) : List ℕ → List ℕ :=
  List.rec (motive := fun _ => List ℕ → List ℕ) (fun _ => [])
    (fun x _ k pr => List.rec (motive := fun _ => List ℕ) []
      (fun y pr' _ => forceN (Nat.mod (Nat.add (Nat.mul a x) (Nat.mul nh y)) M) (fun v => v :: k pr')) pr) r

/-- The pivot: the first row whose head is prime to `M`, as (index, head, tail). -/
def findPiv (M : ℕ) (rows : List (List ℕ)) : Option (ℕ × ℕ × List ℕ) :=
  (List.rec (motive := fun _ => ℕ → Option (ℕ × ℕ × List ℕ)) (fun _ => none)
    (fun row _ r i => List.rec (motive := fun _ => Option (ℕ × ℕ × List ℕ)) (r (Nat.succ i))
      (fun h t _ => bif Nat.beq (Nat.gcd h M) 1 then some (i, h, t) else r (Nat.succ i)) row) rows) 0

/-- Every row but the pivot row `k` becomes `a · tail - h · (pivot tail)` mod `M` (`h` its head). -/
def reduceRows (M a k : ℕ) (pt : List ℕ) (rows : List (List ℕ)) : List (List ℕ) :=
  (List.rec (motive := fun _ => ℕ → List (List ℕ)) (fun _ => [])
    (fun row _ r i => bif Nat.beq i k then r (Nat.succ i)
      else List.rec (motive := fun _ => List ℕ) [] (fun h t _ => combP M a (Nat.sub M h) t pt) row :: r (Nat.succ i))
    rows) 0

/-- Fraction-free elimination mod `M` of a matrix of order `s`, with `det(A₀) F ≡ C det(A)` as invariant: a step
with pivot head `a` at index `k` and `s` other rows gives `F ← F a^s (-1)^k`, `C ← C a`. Returns the final `(F, C)`
(`det(A₀) F ≡ C`), or `none` if some step finds no pivot or the shape is wrong. -/
def detLoop (M : ℕ) : ℕ → ℕ → ℕ → List (List ℕ) → Option (ℕ × ℕ) :=
  Nat.rec (motive := fun _ => ℕ → ℕ → List (List ℕ) → Option (ℕ × ℕ))
    (fun F C rows => bif isNilL rows then some (F, C) else none)
    (fun s r F C rows => Option.rec (motive := fun _ => Option (ℕ × ℕ)) none
      (fun piv => forceN (Nat.mod (Nat.mul (Nat.mul F (Nat.mod (Nat.pow piv.2.1 s) M)) (negPow M piv.1)) M)
        (fun F' => forceN (Nat.mod (Nat.mul C piv.2.1) M)
          (fun C' => r F' C' (reduceRows M piv.2.1 piv.1 piv.2.2 rows))))
      (findPiv M rows))

/-- Every row has length `n`. -/
def rowsLen (n : ℕ) (rows : List (List ℤ)) : Bool :=
  List.rec (motive := fun _ => Bool) true (fun row _ r => Nat.beq (lenL row) n && r) rows

/-- **The check of form 8b.** The matrix is square of order `N`; `N! c^N + |det| < M` (`c` the largest absolute
value of an entry, `M = 2^K - 1`); the elimination mod `M` gives `(F, C)` with `gcd(F, M) = 1` and
`C ≡ det · F (mod M)`. -/
def detCheck (c : DetCert) : Bool :=
  forceN (lenL c.mat) fun N => forceN (Nat.sub (Nat.pow 2 c.K) 1) fun M =>
  rowsLen N c.mat &&
    Nat.blt (Nat.add (Nat.mul (fact N)
      (Nat.pow (List.rec (motive := fun _ => ℕ) 0 (fun row _ r => maxN (maxAbsL row) r) c.mat) N))
      (absZ c.det)) M &&
    Option.rec (motive := fun _ => Bool) false
      (fun FC => Nat.beq (Nat.gcd FC.1 M) 1 && Nat.beq FC.2 (Nat.mod (Nat.mul (modZ M c.det) FC.1) M))
      (detLoop M N 1 1 (List.rec (motive := fun _ => List (List ℕ)) [] (fun row _ r => modL M row :: r) c.mat))

end

end QS.Cert
