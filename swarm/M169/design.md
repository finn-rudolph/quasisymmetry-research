# M169 design: the certificate format, its meaning, the checker, the bridge

Sources: M167 `result.md` §§1, 2, 7, 8 and `REVIEW.md` Errors 1 (the carry gap), Verdict 10; X91's frozen
`QS/Defs/TStarTerms.lean`, `TStarChart.lean`, `TStarSystem.lean`. Measurements quoted are M167's.

## For the user (choices that bind later lanes)

1. **One format, polynomial meaning.** A certificate polynomial is `List (ℤ × ℕ)`: integer coefficient, packed
   monomial code. The code's base-256 digits are the exponents: digit i is the exponent of variable i. It **means a
   polynomial with nonnegative exponents in the variables x₀, x₁, x₂, …** (infinitely many, so no code is out of
   range): `eval x p = Σ c · ∏ᵢ (x i)^(digit i of m)`, in any commutative ring, at any values `x : ℕ → A`.
   Rational data carry one integer scale outside the list (as in X91's `TermTable`).
2. **Laurent variables are not in the meaning; they are in the certificate theorem.** A Laurent polynomial f is
   stored as the polynomial β^k·f, with β a fixed monomial (for the chart: β = (tcd)^16, M167's "bias 16 per
   depth"). Every checked identity is an identity of polynomials; dividing by the unit β^k is one line of the
   certificate theorem. So the checker never needs inverse symbols, the sum and derivative checks never subtract
   codes (only the bridge's decoder does, after checking the digit), and its soundness holds in every commutative
   ring (no units assumed).
3. **The symbol set** (variable index ↦ symbol), for the chart: 0..6 = t, c, d, a, u, v, η; 7..20 = the fourteen
   constants in X91's order (dl, hF, hFF, hFFF, hFFFF, omF, omG, lFF, lFG, lGG, mFFF, mFFG, mFGG, mGGG). This is
   `laurent.ALL` of M146 and M167's field order. Other rings (source rows, M145's frame coefficients) pick their own
   list; the meaning does not change.
4. **Three certificate kinds**, each a Boolean checker with one soundness theorem (statements
   `lean/statements/CertSound.md`):
   - `checkSum cs`: Σ qᵢ·Xᵢ = 0 as polynomials (ideal membership with cofactors; equality of two polynomials is
     the case [(1, P), (−1, Q)]; a stored intermediate is any Xᵢ).
   - `checkDeriv B k comps P DP`: DP = β·δ(P) − k·P·δ(β), β = monomial of code B, for every derivation δ whose values
     on the variables are given by `comps` (the Laurent derivative at depth k; it is β^{k+1}·δ(β^{-k}P) when β is a
     unit).
   - `checkTable alph s c T P`: P = c·x^s·(numerator of X91's `TermTable` T), the bridge from X91's frozen data.
5. **The template of a certificate theorem**: data from a generator (raw literals, chunks of 256 terms), one
   `theorem … : checkX … = true := by decide +kernel` per check (each at most about 10^5 term products and 6 GB),
   then the soundness theorem applied at the ring of the statement (`ChartRing`, at `chartVal k`), then β^N divided
   out, which needs β a unit of the target ring: at the chart, a monomial in variables 0-2 only (t, c, d); a, u, v,
   η and the constants are not units. `QS/Proofs/CertA1.lean` is the worked example: the algebra after the checks
   is one lemma over any commutative ℚ-algebra (`a1_generic`), applied in `ChartRing` at the end (see the result,
   on instance paths).
6. **One format for all data (S5's question, `rounds/R19/formalization_plan/definitions.md`)**: two encodings, one
   proved bridge. Data that **statements** name (rows, the field; tomorrow's R4..R7 of `TStarRows8`) stay in X91's
   `TermTable` (base-24 words, one ℚ scale), so every row is `proj (specialize k T)` like X91's `row k j`; new
   tables should be written with raw literals (X91's ordinary numerals cost 56 s for `Data/TStar4`). Data that
   **checks** use are packed `CPoly`s, sorted, generated beside the table; one `checkTable` theorem per table
   (`decide +kernel`) proves the copy equal to the table's numerator times a monomial. Re-encoding frozen data is
   not needed. Intermediates, cofactors and anything no statement names are `CPoly` only.
7. **Every range condition is checked by the checker, in the kernel**: a product is formed only when no digit sum
   can reach 256 (checked on the bitwise OR of all codes of each factor, one `lor` per term); a derivative only
   subtracts a code unit where the digit is at least 1 (true by construction, see below). Nothing is assumed of
   the generator. M167's `ctl_carry` is rejected (witness, with its own codes).

## The format

- **Polynomial** `CPoly := List (ℤ × ℕ)`. The checker merges sorted lists; unsorted input or zero coefficients only
  make a check fail (`false`), never pass wrongly: the meaning is a plain sum over the list. Canonical form (strictly
  increasing codes, nonzero coefficients) is a property of the generator's output, not of the meaning.
- **Monomial codes**: M167's packed `Nat` with 8-bit digits. Product of monomials = one `Nat.add` (GMP in the
  kernel), comparison = one `Nat.blt`. Kept because M167 measured it at 0.2-0.45 ms and 35-45 KB per term product,
  several hundred times faster than exponent vectors (CompPoly). Digits are 8 bits: 21 variables fit in 168 bits.
- **Laurent bias.** M167 stores the exponent e of t, c, d as e + 16·depth. In this design that is the same data,
  read as: a depth-k polynomial is β^k·f with β = (tcd)^16, i.e. code `B = 16·(1 + 2^8 + 2^16)`. The generator may
  choose a smaller β per certificate (digits stay smaller; more headroom before 256).
- **Coefficients**: `ℤ` with one rational scale per polynomial, kept outside the checker (the generator puts each
  identity over a common denominator, as in M167; the certificate theorem multiplies back).
- **Raw literals** (`Int.ofNat (nat_lit n)`, `Int.negSucc (nat_lit n)`, `nat_lit m`) in chunks of 256 terms,
  `List.flatten` of the chunks: M167 measured 11-19 s of typeclass inference for 2.6k terms with ordinary numerals,
  2 ms with raw literals.
- **Stored intermediates** are first-class: a stored polynomial is just another `CPoly` (data), and a chain of
  checks passes through it. Kernel memory is freed between declarations (M167 §8), so each step is its own theorem.

## The meaning (`QS/Defs/CertPoly.lean`)

- `digit m i = m / 256^i % 256`; `mono x m = ∏_{i < m} (x i)^(digit m i)` (every nonzero digit has index below m,
  because 256^m > m); `eval x p = Σ_{(c,m) ∈ p} c · mono x m`.
- Equivalently (not needed by the checker): p denotes `Σ c·X^{digits(m)}` in `MvPolynomial ℕ ℤ` and `eval x` is
  its evaluation. A certificate's validity is a statement in every commutative ring at every point, which is the
  identity in `MvPolynomial ℕ ℤ` (take the ring `MvPolynomial ℕ ℤ` and `x = X`).
- **Specialization** to X91's chart: `chartVal k : ℕ → ChartRing`, 0..6 ↦ `coord`, 7..20 ↦ the constants of k
  (through `algebraMap ℂ ChartRing`), others ↦ 0. A Laurent f stored at depth k with β = (tcd)^16 is
  `eval (chartVal k) P = β^k · f`, β a unit of `ChartRing`.

## The certificates and their validity

- **Sum** (`checkSum`, data `cs : List (CPoly × CPoly)`): valid iff `Σ eval x q · eval x X = 0` for every ring and
  point. The checker: for each pair, no carry between `orAll q` and `orAll X` (digitwise sum < 256, which bounds
  every product of a term of q with a term of X), then the balanced sum of all products merges to `[]`.
- **Derivation step** (`checkDeriv B k comps P DP`): comps = list of (variable j, polynomial Fⱼ), j strictly
  increasing. Valid iff for every ring A, point x and derivation δ : Derivation ℤ A A with
  `eval x Fⱼ = mono x (B ∸ⱼ)·δ(x j)` for listed j (B ∸ⱼ = B − 256^j when digit j of B is ≥ 1: β/x_j; else B) and
  δ(x j) = 0 for unlisted j: `eval x DP = β·δ(eval x P) − k·eval x P·δ(β)`.
  The checker computes Σⱼ (∂ⱼ-part of P)·Fⱼ: for j with digit j of B = 0 the ordinary ∂ⱼ (a term with digit
  f ≥ 1 becomes f·c at code m − 256^j: never a borrow, since f = 0 terms are dropped); for j in the support of B
  the Euler part (θⱼ − k·bⱼ), a term becomes (f − k·bⱼ)·c at the **same** code (no subtraction at all). This is the
  Laurent derivative: for f = β^{-k}P, β^{k+1}·D f = Σ_{j∉B} ∂ⱼP·βDxⱼ + Σ_{j∈B} (θⱼ − k bⱼ)P·(β/xⱼ)Dxⱼ.
  Range: no carry between `orAll P` and `orAll Fⱼ` (the derivative's digits are at most P's).
  It changes M167's `derivP` only where M167 could borrow (a Laurent digit 0 with bias > 0).
- **Bridge** (`checkTable alph s c T P`): alph lists for each of X91's 24 letters its variable and whether it is
  an inverse. Valid iff for every ring and point with `z i = x j` (letter i = variable j) and `x j · z i = 1`
  (letter i = inverse of j): `eval x P = c · mono x s · T.numerator z`. The checker decodes each base-24 word into
  a code, starting from s, adding 256^j per letter and subtracting it per inverse letter (with the digit checked
  ≥ 1 before, < 255 before an addition), multiplies coefficients by c, merges, and compares with P. The sort costs
  about n·log₂n merge steps (1.2·10^5 for R3): one theorem per table, done once; the certificates then use P.

## The soundness statements (`QS/Statements/CertSumSound.lean`, `CertDerivSound.lean`, `CertTableSound.lean`; English text `lean/statements/CertSound.md`)

`CertSumSound`, `CertDerivSound`, `CertTableSound`: each "`check … = true` → validity", for all data. Every range
condition is a conjunct of the Boolean check. Witnesses (`decide +kernel`): `checkSum` accepts M167's A1L2
(Theorem A's A1 restricted, 89 terms), rejects it with one coefficient changed, and rejects the carry control.

## The bridge to X91

- Data: R0..R3 and D_t..D_e stay in X91's frozen `QS/Data/TStar4.lean`. A certificate uses my sorted copy P of a
  row, with the bridge `checkTable x91Alph B 1 Data.R1_W12 P` (one theorem per table).
- Derivation: X91's `D k = chartDerivation (field k)`. For the chart, `δ = σ • (D k).restrictScalars ℤ` (σ clears
  the field's denominators, 32): δ(chartVal k j) = 0 for the constants (j ≥ 7) and δ(coord i) = σ·(field k i), and
  Fⱼ is the bridge copy of D_j at shift `B ∸ⱼ` and factor σ·scale. So `checkDeriv` lands in X91's derivation.

## S5's inventory (`rounds/R19/formalization_plan/certificates.md`): what this covers

- Kind 1 (data): `TermTable` for statements, `CPoly` copies with `checkTable` bridges.
- Kind 2 (identities with stored cofactors, target 0, 1 or a stored polynomial): `checkSum` (a target t is the pair
  ([(−1, 0)], t)). Kind 6's closings Σ aᵢgᵢ = 1 with stored cofactors are kind 2; the inverse symbols of nonzero
  hypotheses (f·i_f − 1) are just more variables: the meaning has infinitely many, `noCarry` checks 256 digits.
- Kind 3 (D f from the stored field, charged derivatives Df + m(a−2c)f): `checkDeriv`, then `checkSum` for the
  charge term; D^k by stored D^{k−1}; chunks by linearity (Σ of `checkDeriv` steps on chunks, `checkSum` for the
  splits).
- Kind 4 (rows = jet rows with jets substituted, r_{j+1} = Dr_j + u r_j): stored jets, `checkDeriv` per step,
  `checkSum` for the recursion and for the assembly in products of two stored factors.
- Kinds 5-16: not here; see Extensions.

## Extensions (M167-b and later) without changing what is fixed

- New certificate kinds are new checkers with new soundness statements over the same `CPoly` and `eval`: substitution
  of polynomials for variables (`eval` at `x j = eval y Fⱼ`), evaluation at integer points (`eval` at `x : ℕ → ℤ`),
  reduction mod p (`eval` into `ZMod p`: the same theorem, A = ZMod p).
- Determinants, resultants, integer minors (M167-b): matrices of integers or of `CPoly`s; the soundness of an
  elimination checker targets `Matrix.det` over ℤ, ZMod p or `MvPolynomial ℕ ℤ`, and meets this format through
  `eval` (a polynomial entry is evaluated, then the determinant taken). Nothing here needs to change.
- A different number of variables or different meaning of the variables: only the valuation `x` changes.
