-- M173 pilot: the computable twin of core_det.lean (structural recursion), for native_decide only.
-- Same names and signatures; same algorithms.
set_option autoImplicit false

namespace M173

def intIsZero (z : Int) : Bool :=
  match z with
  | Int.ofNat n => n == 0
  | Int.negSucc _ => false

def intBeq (a b : Int) : Bool := intIsZero (a - b)

def isNilL {α : Type} : List α → Bool
  | [] => true
  | _ => false

def modP (p : Nat) (z : Int) : Nat :=
  match z with
  | Int.ofNat n => n % p
  | Int.negSucc n => p - 1 - n % p

def densifyAux (p : Nat) : Nat → Nat → List (Nat × Int) → Option (List Nat)
  | 0, _, sp => if isNilL sp then some [] else none
  | n + 1, j, [] => (densifyAux p n (j + 1) []).map (0 :: ·)
  | n + 1, j, e :: rest =>
    if e.1 == j then (densifyAux p n (j + 1) rest).map (modP p e.2 :: ·)
    else (densifyAux p n (j + 1) (e :: rest)).map (0 :: ·)

def combP (p a nh : Nat) : List Nat → List Nat → List Nat
  | x :: r, y :: pr => (a * x + nh * y) % p :: combP p a nh r pr
  | _, _ => []

def stepAux (p : Nat) : List (List Nat) → Option (Nat × List Nat) → Option (List (List Nat))
  | [], piv => piv.map (fun _ => [])
  | [] :: _, _ => none
  | (h :: r) :: rows, none =>
    if h == 0 then (stepAux p rows none).map (r :: ·) else stepAux p rows (some (h, r))
  | (h :: r) :: rows, some (a, pr) =>
    if h == 0 then (stepAux p rows (some (a, pr))).map (r :: ·)
    else (stepAux p rows (some (a, pr))).map (combP p a (p - h) r pr :: ·)

def stepP (p : Nat) (rows : List (List Nat)) : Option (List (List Nat)) := stepAux p rows none

def elimP (p : Nat) : Nat → List (List Nat) → Bool
  | 0, rows => isNilL rows
  | n + 1, rows => match stepP p rows with
    | none => false
    | some rows' => elimP p n rows'

def densifyAll (p n : Nat) : List (List (Nat × Int)) → Option (List (List Nat))
  | [] => some []
  | row :: m => match densifyAux p n 0 row with
    | none => none
    | some d => (densifyAll p n m).map (d :: ·)

def nonsingModP (p n : Nat) (m : List (List (Nat × Int))) : Bool :=
  match densifyAll p n m with
  | none => false
  | some rows => elimP p n rows

def combZ (a h d : Int) : List Int → List Int → List Int
  | x :: r, y :: pr => Int.ediv (a * x - h * y) d :: combZ a h d r pr
  | _, _ => []

def bareiss : Nat → Int → List (List Int) → Option Int
  | 0, d, rows => if isNilL rows then some d else none
  | _ + 1, _, [] => none
  | _ + 1, _, [] :: _ => none
  | n + 1, d, (a :: pr) :: rest =>
    if intIsZero a then none
    else bareiss n a (rest.filterMap fun row => match row with
      | [] => none
      | h :: rr => some (combZ a h d rr pr))

def horner (w : Int) : List Int → Int
  | [] => 0
  | c :: cs => c + w * horner w cs

def mapH (w : Int) (cs : List (List Int)) : List Int := cs.map (horner w)

def zeros (k : Nat) : List Int := List.replicate k 0

def shifted (v : List Int) (cnt : Nat) : List (List Int) :=
  (List.range cnt).map fun r => zeros r ++ v ++ zeros (cnt - 1 - r)

def sylv (w : Int) (m n : Nat) (fd gd : List (List Int)) : List (List Int) :=
  shifted (mapH w fd) n ++ shifted (mapH w gd) m

def sylvAt (m n : Nat) (fd gd : List (List Int)) (R : List Int) (w : Int) : Bool :=
  match bareiss (m + n) 1 (sylv w m n fd gd) with
  | none => false
  | some v => intBeq v (horner w R)

def sylvAll (m n : Nat) (fd gd : List (List Int)) (R : List Int) (ws : List Int) : Bool :=
  ws.all (sylvAt m n fd gd R)

def mapComb (M a : Nat) (pr : List Nat) (rest : List (List Nat)) : List (List Nat) :=
  rest.filterMap fun row => match row with
    | [] => none
    | h :: rr => some (combP M a (M - h) rr pr)

def elimM (M : Nat) : Nat → Nat → List (List Nat) → Option (Nat × Nat)
  | 0, F, [a :: _] => some (a, F)
  | 0, _, _ => none
  | _ + 1, _, [] => none
  | _ + 1, _, [] :: _ => none
  | k + 1, F, (a :: pr) :: rest =>
    if Nat.gcd a M == 1 then elimM M k (F * a ^ k % M) (mapComb M a pr rest) else none

def modRows (M : Nat) (rows : List (List Int)) : List (List Nat) := rows.map (·.map (modP M))

def maxAbs (rows : List (List Int)) : Nat := rows.foldl (fun r row => row.foldl (fun r z => max r z.natAbs) r) 0

def fact : Nat → Nat
  | 0 => 1
  | k + 1 => (k + 1) * fact k

def sylvAtM (M : Nat) (m n : Nat) (fd gd : List (List Int)) (R : List Int) (w : Int) : Bool :=
  if fact (m + n) * maxAbs (sylv w m n fd gd) ^ (m + n) + (horner w R).natAbs < M then
    match elimM M (m + n - 1) 1 (modRows M (sylv w m n fd gd)) with
    | none => false
    | some (v, f) => v == modP M (horner w R) * f % M
  else false

def sylvAllM (M : Nat) (m n : Nat) (fd gd : List (List Int)) (R : List Int) (ws : List Int) : Bool :=
  ws.all (sylvAtM M m n fd gd R)

def combPk (p s mu MQ a h T PT : Nat) : Nat :=
  let V := a * T + (2 * p - h) * PT
  let Q := ((V * mu) >>> s) &&& MQ
  V - Q * p

def stepPkAux (p W s mu MQ : Nat) : List Nat → Option (Nat × Nat) → Option (List Nat)
  | [], piv => piv.map (fun _ => [])
  | R :: rows, piv =>
    let h := R &&& ((1 <<< W) - 1)
    let T := R >>> W
    match piv with
    | none => if h % p == 0 then (stepPkAux p W s mu MQ rows none).map (T :: ·)
              else stepPkAux p W s mu MQ rows (some (h, T))
    | some (a, P) => if h % p == 0 then (stepPkAux p W s mu MQ rows piv).map (T :: ·)
              else (stepPkAux p W s mu MQ rows piv).map (combPk p s mu MQ a h T P :: ·)

def elimPk (p W s mu MQ : Nat) : Nat → List Nat → Bool
  | 0, rows => isNilL rows
  | n + 1, rows => match stepPkAux p W s mu MQ rows none with
    | none => false
    | some rows' => elimPk p W s mu MQ n rows'

def packRow (p W n : Nat) : Nat → List (Nat × Int) → Option Nat
  | _, [] => some 0
  | lo, e :: rest => if lo ≤ e.1 && e.1 < n then
      (packRow p W n (e.1 + 1) rest).map (fun acc => (modP p e.2 <<< (e.1 * W)) + acc) else none

def packAll (p W n : Nat) : List (List (Nat × Int)) → Option (List Nat)
  | [] => some []
  | row :: m => match packRow p W n 0 row with
    | none => none
    | some x => (packAll p W n m).map (x :: ·)

def slotMask (W s n : Nat) : Nat := ((1 <<< (W - s)) - 1) * (((1 <<< (n * W)) - 1) / ((1 <<< W) - 1))

def nonsingModPk (p n : Nat) (m : List (List (Nat × Int))) : Bool :=
  if 32768 < p && p < 65536 then
    match packAll p 72 n m with
    | none => false
    | some rows => elimPk p 72 49 ((1 <<< 49) / p) (slotMask 72 49 n) n rows
  else false

def combPad (M a nh : Nat) : List Nat → List Nat → List Nat
  | [], _ => []
  | x :: r, [] => (a * x) % M :: combPad M a nh r []
  | x :: r, y :: pr => (a * x + nh * y) % M :: combPad M a nh r pr

def negPow (M e : Nat) : Nat := if e % 2 == 0 then 1 else M - 1

def resLoop (M : Nat) : Nat → Nat → Nat → List Nat → List Nat → Nat → Nat → Option (Nat × Nat)
  | 0, _, _, _, _, _, _ => none
  | fuel + 1, m, n, f, g, F, C =>
    if n == 0 then some (F, C * (g.headD 0 ^ m % M) % M)
    else if m == 0 then some (F, C * (f.headD 0 ^ n % M) % M)
    else if m < n then resLoop M fuel n m g f F (C * negPow M (m * n) % M)
    else
      let b := g.headD 0
      let a := f.headD 0
      resLoop M fuel (m - 1) n (combPad M b (M - a) f.tail g.tail) g (F * (b ^ n % M) % M) (C * b * negPow M n % M)

def modL (M : Nat) (l : List Int) : List Nat := l.map (modP M)

def resAtE (M : Nat) (m n : Nat) (fd gd : List (List Int)) (R : List Int) (w : Int) : Bool :=
  if fact (m + n) * maxAbs [mapH w fd, mapH w gd] ^ (m + n) + (horner w R).natAbs < M then
    match resLoop M (3 * (m + n) + 3) m n (modL M (mapH w fd)) (modL M (mapH w gd)) 1 1 with
    | none => false
    | some (F, V) => Nat.gcd F M == 1 && V == modP M (horner w R) * F % M
  else false

def resAllE (M : Nat) (m n : Nat) (fd gd : List (List Int)) (R : List Int) (ws : List Int) : Bool :=
  ws.all (resAtE M m n fd gd R)

def gcdLoop (p : Nat) : Nat → Nat → Nat → List Nat → List Nat → Bool
  | 0, _, _, _, _ => false
  | fuel + 1, m, n, f, g =>
    if m == 0 then n == 1
    else if f.headD 0 == 0 then gcdLoop p fuel (m - 1) n f.tail g
    else if m < n then gcdLoop p fuel n m g f
    else gcdLoop p fuel (m - 1) n (combPad p (g.headD 0) (p - f.headD 0) f.tail g.tail) g

def dropZeros : Nat → List Int → Option (List Int)
  | 0, l => some l
  | _ + 1, [] => none
  | L + 1, z :: t => if intIsZero z then dropZeros L t else none

def coprimeModP (p L1 L2 : Nat) (R1 R2 : List Int) : Bool :=
  match dropZeros L1 R1, dropZeros L2 R2 with
  | some S1, some S2 =>
    let a := (modL p S1).reverse
    let b := (modL p S2).reverse
    if a.headD 0 == 0 then false else gcdLoop p (2 * (a.length + b.length) + 2) b.length a.length b a
  | _, _ => false

end M173
