module

public import QS.Defs.CertMinor
public import QS.Defs.CertCheck

/-! Macaulay matrices of the C3 closed fibres in M160 `n0/state_ranks9.py`.
The columns are all monomials of the requested weighted degree in lexicographic exponent
order. Each row is the coefficient vector of a monomial times a primitive generator.
The same rows go to the matrix of form 8a, before its selection of a square minor. -/

@[expose] public section

namespace QS.Cert.Macaulay

open ModArith

noncomputable section

/-- Codes, in exponent-tuple lexicographic order, of the monomials of exact weight `n`.
C3 uses positive weights and degree at most 11, so every exponent fits in a base-256 digit. -/
def columns : List ℕ → ℕ → List ℕ
  | [], n => if n = 0 then [0] else []
  | w :: ws, n =>
    (List.range (n / w + 1)).flatMap fun j =>
      (columns ws (n - j * w)).map fun m => j + 256 * m

/-- Index of a code in the column list. An absent code receives the out-of-range
index `cols.length`. -/
def columnIndex (cols : List ℕ) (m : ℕ) : ℕ :=
  cols.idxOf m

/-- Column indices of the generator's terms after each permitted monomial shift. -/
def indices (ws : List ℕ) (n d : ℕ) (p : CPoly) : List (List ℕ) :=
  if n < d then [] else
    (columns ws (n - d)).map fun s =>
      p.map fun t => forceN (Nat.add s t.2) (columnIndex (columns ws n))

/-- Supply each shifted term with its generator's integer coefficient. -/
def withCoefficients (p : CPoly) (js : List (List ℕ)) : List (List (ℕ × ℤ)) :=
  js.map fun row => row.zip (p.map Prod.fst)

/-- Rows grouped by generator, as in M160. Each source polynomial is paired with its degree. -/
def rows (ws : List ℕ) (n : ℕ) (fs : List (ℕ × CPoly)) : List (List (ℕ × ℤ)) :=
  fs.flatMap fun dp => withCoefficients dp.2 (indices ws n dp.1 dp.2)

/-- Every generator is homogeneous of its declared degree, and has no out-of-scope
monomial digits. Together with positive weights and degree < 256 this excludes digit carry. -/
def homogeneous (ws : List ℕ) (fs : List (ℕ × CPoly)) : Bool :=
  fs.all fun dp => dp.2.all fun t => (columns ws dp.1).contains t.2

/-- Restore the 72-bit slots of a form-8a checkpoint stored with 18 bits per slot.
At each stage groups of `b` adjacent slots are moved apart; the mask keeps only
the low `18*b` bits of each new `72*b`-bit group. The frozen checker compares the
entire expanded list to its own output. -/
def expandCheckpoint (blocks : List ℕ) (width x : ℕ) : ℕ :=
  blocks.foldl (fun y b =>
    let mask := ((2 ^ (72 * width) - 1) / (2 ^ (72 * b) - 1)) * (2 ^ (18 * b) - 1)
    forceN (Nat.land (Nat.lor y (Nat.shiftLeft y (54 * b))) mask) id) x

end

end QS.Cert.Macaulay
