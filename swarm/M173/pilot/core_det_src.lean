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

end M173
