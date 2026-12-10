# M177 result: checkers for resultants, gcds and integer determinants (kinds 7 and 8)

Lane M177 (Lean statements, light), 9 Dec 19:24-. Branch `M177`. Paths are relative to the worktree.

**Headline.** Four stored forms with Boolean kernel checkers (M173's forms with its referee's additions), four
soundness statements in Mathlib's objects (`Polynomial.resultant`, `IsCoprime`, `Matrix.det`, `Matrix.rank`) and
`QS.Cert.eval`, left as `sorry` as the brief asks, and nine witnesses on real data, all **proved** by
`decide +kernel` (`#print axioms`: none for seven of them; `[propext, Quot.sound]` and `[propext]` for the two minor
witnesses, from `omega` and the `Bool` lemmas of their assembly). The English text was
committed first (b026c7e). `lean/check.sh` passes. A probe on the largest kind-7 instance (M152 alt. 2's route A)
shows the forms fit it: one point of a 534-point resultant in 0.5-0.6 s, the closing coprimality in 15.4 s at
2.66 GB, under the 3 GB cap (§4).

Memory: 3 GB was enough for everything (peaks: 1.31 GB for the heaviest witness file, 2.66 GB for the route-A probe, 1.77 GB for the order-560 packing).

## 1. Files

| file | holds |
|---|---|
| `lean/statements/CertElimDet.md` | the English text for both kinds (sources, objects, stored forms, statements 1-4, witnesses) |
| `lean/QS/Defs/CertModArith.lean` | kernel helpers (`QS.Cert.ModArith`): `forceN`, `modZ`, `combPad`, `isPrimeTD` (trial division), list equality, … |
| `lean/QS/Defs/CertElim.lean` | meaning: `upolyOver`, `emono`, `Elim`, `elimEval`, `upoly`; form 7a `ResCert` with `resHead`, `resPoints`, `resAt`; form 7b `CoprimeCert` with `coprimeCheck` |
| `lean/QS/Defs/CertMinor.lean` | meaning: `entryOf`, `fullMat`, `minorMat`, `detMat`; form 8a `MinorCert` with `minorHead`, `minorSeg`; form 8b `DetCert` with `detCheck` |
| `lean/QS/Statements/Cert{Resultant,Coprime,Minor,Det}Sound.lean` | the four soundness statements; proofs `sorry` in `QS/Proofs/` |
| `lean/QS/Statements/Cert*_witness_{accept,control,const}.lean` | nine witnesses; proofs in `QS/Proofs/`, all proved |
| `lean/gen/cert_elim_det.py` | the generator: reads the sources (sha256 in the output), emulates every kernel check in Python, writes the data |
| `lean/QS/Data/CertElimC8.lean`, `CertElimX73.lean`, `CertMinorC3.lean`, `CertDetC6.lean` | the witness data (22 KB, 2 KB, 382 KB, 1.5 KB) |
| `swarm/M177/probe/routeA_probe.py`, `routeA_lean.txt` | the route-A probe and its Lean log (not a certificate; the Lean file it writes is in `lean/scratch/`, not in git) |
| `swarm/M177/probe/paths_probe.py`, `paths_lean.txt` | the code-path probe (bivariate grid, formal degree, selections, pivot search) and its log |
| `swarm/M177/probe/pack560_probe.py`, `pack560_lean.txt` | the order-560 probe (head check and packing) and its log |

Register rows: all `draft M177`, review light (brief). Data rows give the command and the output sha256.

## 2. The stored forms (what the checker computes)

- **7a, resultant with a stored eliminant** (`ResCert`): `f`, `g` lists of certificate polynomials (coefficients in
  the eliminated `U`, ascending; formal degrees = length − 1, as in Mathlib's `resultant f g m n`), `r` eliminant
  variables `x₀ … x_{r-1}`, `content` κ and an eliminant `elim` (terms with exponent lists, any degree), `K` for
  `M = 2^K − 1`. Head: `f`, `g` nonempty, codes below `256^r`, every eliminant exponent at most the row-max bound
  `D_j = n·deg_j f + m·deg_j g` (the referee's `length R ≤ D + 1`, E5). Points: the grid `∏_j {1..D_j+1}`, which
  covers univariate (route A, C8), bivariate (the 12 earlier resultants of route A, verdict 6) and constant
  (`r = 0`: KIL, OS) eliminants. At each point: M173's Euclidean loop mod `M`, range check `N!·c^N + |κR(w)| < M`,
  `gcd(F, M) = 1`. One Boolean per point, so a certificate theorem can check one point per declaration.
- **7b, coprimality mod p with stored factors** (`CoprimeCert`): `P₁ = G₁S₁`, `P₂ = G₂S₂` checked exactly (`P_i`
  eliminants in one variable, so a 7a eliminant is reused as it is), `p` prime by trial division in the kernel,
  `p ∤ lc(S₁)`, `gcd(S̄₁, S̄₂) = 1` in `𝔽_p[X]`. `G_i = X^{L_i}` is M173's closing; `G₁ = G₂ = g²` is the
  referee's "gcd g²" (verdict 6).
- **8a, nonzero minor mod p** (`MinorCert`): the sparse rows of a matrix with `ncols` columns, the minor as M160
  stores it (row indices `rowSel`, omitted columns `omitCols`; the kept columns are `keptCols`), checkpoints. Head:
  `2^15 < p < 2^16`, `p` prime, both lists strictly ascending and in range, `rowSel.length = ncols −
  omitCols.length`, checkpoint steps ≤ N. Segment k: M173's salted packed elimination (`stepPkR`, Barrett in 72-bit
  slots, salt in slot 0 never pivoted), from the packed minor or from the checkpoint before, to the next checkpoint
  (compared exactly) or to the end. Packing is one walk through `rows` and `rowSel`, and per row one walk through
  its entries and `omitCols` (a right fold, as M173's: no partial sum is forced; forcing it doubled the literal
  memory).
- **8b, small exact determinant** (`DetCert`): dense matrix, claimed `det`, `K`. Fraction-free elimination mod
  `M = 2^K − 1` with pivot search (head prime to `M`; the index gives the sign), invariant `det(A₀)·F ≡ C·det(A)`,
  range check `N!·c^N + |d| < M`, `gcd(F, M) = 1`. Not exact Bareiss: no exact divisions to prove, and no hash
  pitfall.

## 3. Statements

### `QS.CertResultantSound` (`QS/Statements/CertResultantSound.lean`; English statement 1)

Source: inventory kind 7; M173 `result.md` §3 (kind 7); REVIEW verdicts 3, 6, 7, E5.
`∀ c, resHead c → (∀ w ∈ resPoints c, resAt c w) → ∀ A [CommRing A] x, resultant (Σ eval x fᵢ Uⁱ) (Σ eval x gᵢ Uⁱ)
(|f| − 1) (|g| − 1) = κ · elimEval x elim`.

Ambiguities and readings:
- **Formal degrees** (changes what the theorem says when a leading coefficient vanishes identically): the
  resultant is Mathlib's with formal degrees = array length − 1, as M173 stores it; with actual degrees it would
  differ. The use (a common root forces the resultant to 0) holds for formal degrees without a guard on leading
  coefficients.
- **Exact equality with a stored content**: the claim is `Res = κ·R`, not "up to a constant"; κ is stored so that
  `R` can be primitive (referee's optional addition; route A's R1 has content 2^913·(odd)).
- **In every ring at every point** (like `QS.CertSumSound`): equivalent to the identity over
  `ℤ[x₀ … x_{r-1}]`, and directly usable at a chart.
- Junk: `|f| − 1` is ℕ subtraction; `resHead` requires `f`, `g` nonempty. Variables `x_j`, `j ≥ r`, do not occur
  (head), so the values of `x` there do not matter.

Why I expect it true; the delicate steps: over `ℤ[x_<r]`, (i) each Sylvester column of `f`-coefficients has degree
≤ `deg_j f` in `x_j`, so `deg_j Res ≤ D_j` (Leibniz; a lemma Mathlib lacks for determinants over a multivariate
ring); (ii) at a grid point `Res(w) = Res(f(w), g(w))` (`resultant_map_map`); (iii) the Euclidean loop keeps
`Res(f₀, g₀)·F ≡ C·Res(f, g)` mod `M` (`resultant_comm`, `resultant_C_mul_left`, `resultant_add_mul_left`,
`resultant_succ_left_deg`, `resultant_zero_{left,right}_deg`; the new `f` has formal degree `m − 1` because its
top coefficient `b·a − a·b` is exactly 0); (iv) `gcd(F, M) = 1` and `V ≡ κR(w)F` give `Res(f(w), g(w)) ≡ κR(w)`, and
`Matrix.det_le` with the range check makes it an equality; (v) `Res − κR` has `deg_j ≤ D_j` and vanishes on the
grid, so it is 0 (`MvPolynomial.eq_zero_of_eval_zero_at_prod_finset`, `Mathlib/Combinatorics/Nullstellensatz.lean`);
(vi) the universal form by the evaluation homomorphism. Delicate: (iii), the loop invariant with formal degrees and
the swap sign, and (i).

### `QS.CertCoprimeSound` (`QS/Statements/CertCoprimeSound.lean`; statement 2)

Source: inventory kind 7 ("gcd mod p with leading and trailing coefficients as guards; exact degrees and orders
stored"); M173 §3 (closing, range check (iii)); REVIEW verdict 6. `coprimeCheck c → P₁(X) = G₁S₁ ∧ P₂(X) = G₂S₂ (in
ℤ[X]) ∧ IsCoprime S₁ S₂ (in ℚ[X])`.

Ambiguities and readings:
- **Coprime over ℚ, not ℤ** (flag: changes the statement): `IsCoprime` in `ℤ[X]` would be false for most coprime
  pairs (2 and X); over ℚ it is "gcd = 1", i.e. no common root in any field of characteristic 0, which is what
  M173's closing and X89's "gcd = g²" (a monic gcd over ℚ) mean.
- **"gcd = G" as factors plus coprime cofactors**: with `G₁ = G₂ = G` this says `G` is a gcd over ℚ; with
  `G₁ = X⁵`, `G₂ = X⁷` (route A) it says the common roots are at `X = 0` only, which is M173's reading.
- **The guards**: the leading-coefficient guard is on `S₁` as stored (its last entry; trailing zeros make the check
  fail). The orders `L` enter as the stored factor `X^L`, checked as `P = X^L·S` (the L dropped coefficients are
  exactly 0, M173's (iii)). The inventory's trailing-coefficient guard (`S(0) ≢ 0`, i.e. the order at 0 exactly L)
  is not checked: coprimality over ℚ does not need it. A node that needs the exact order needs one more check.
- The products are compared as exact lists (a `P_i` with a zero top term fails): conservative.

Why I expect it true: a nonconstant common factor over ℚ can be taken primitive in `ℤ[X]` (Gauss), it divides
`S₁`, `S₂` in `ℤ[X]`, its leading coefficient divides `lc(S₁)`, so mod `p` it keeps its degree and divides `S̄₁`,
`S̄₂`, against `gcd = 1` in `𝔽_p[X]` (the loop preserves the gcd up to units since `p` is prime and the head of `g`
stays nonzero). Delicate: the Gauss-lemma step (`Mathlib/RingTheory/Polynomial/GaussLemma.lean`) and the loop with
leading zeros.

### `QS.CertMinorSound` (`QS/Statements/CertMinorSound.lean`; statement 3)

Source: inventory kind 8 ("a nonzero minor mod one prime"); M173 §3 (kind 8); REVIEW verdicts 4, 7. `minorHead c →
(∀ k ≤ |cps|, minorSeg c k) → det(minor) ≠ 0 ∧ N ≤ rank_ℚ(matrix)`.

Ambiguities and readings:
- **What is stored** (flag for the users): the matrix itself, sparse, with the minor as M160 stores it (row
  indices and omitted columns; changed at 20:00 from a column selection, so that M160's records go in as they are).
  M173 suggested building the Macaulay rows from the stored polynomials in the kernel; that tie is not in this form. A
  node that needs "the coefficient matrix of these shifted polynomials has rank ≥ N" needs a separate check that the
  stored rows are that matrix. The C3 witness stores M173's exported minor itself (all rows, no omitted columns),
  because M173 exported only the minor.
- **Rank over ℚ**: the integer matrix's rank as a matrix over ℚ (`Matrix.rank` of `map Int.cast`).
- Entries: the sum of the values paired with a column (`entryOf`); the packing requires strictly ascending
  columns, so there is one.

Why I expect it true: each step has a pivot nonzero mod `p`, `p` prime, so the minor is nonsingular over `𝔽_p`
(row operations `a·row − h·pivot` multiply the determinant by a unit); hence `det ≢ 0 mod p` (`RingHom.map_det`),
`det ≠ 0`, and a nonsingular N×N submatrix over ℚ gives rank ≥ N. Delicate: the packed arithmetic (no carry between
72-bit slots: slot values `< 8p² < 2^35`, `vμ < 2^69`; Barrett leaves `[0, 2p)`), the salt as an extra column never
pivoted (referee), and the composition of segments through exactly compared checkpoints.

### `QS.CertDetSound` (`QS/Statements/CertDetSound.lean`; statement 4)

Source: inventory kind 8 ("small exact determinants"); M173 §3, "Also". `detCheck c → det(matrix) = d`.
Reading: elimination mod `M` instead of M173's suggested exact Bareiss or Leibniz (same meaning; easier soundness).
Why true: `det(A)·(−1)^k·a^s = a·det(B)` for one step (move the pivot row to the top, scale the other rows by `a`,
clear the first column), so `det(A₀)·F ≡ C` at the end; `gcd(F, M) = 1` and `C ≡ dF` give `det ≡ d`, and
`Matrix.det_le` with the range check gives equality. Delicate: the sign of the row move and the bookkeeping of `B`.

## 4. Witnesses (all proved, `decide +kernel`)

| statement | data | kernel | proved |
|---|---|---|---|
| `CertResultant_witness_accept` | N = 0 C8 (X89 `collision_certificate.txt`, position (1,3,5)): `Res_Y(P, Q)`, P of Y-degree 4, Q of 3, coefficients in ℤ[g]; eliminant = X89's printed primitive resultant (degree 12), content from sympy; 25 points; `K = 607` | file 0.8 s, 1.03 GB | yes |
| `CertResultant_witness_control` | the same, constant coefficient of the eliminant + 1 | | yes |
| `CertResultant_witness_const` | [90f798f4] (X73 `constant_curvature_certificate.py` l. 25-27): `Res_v(f, h) = (−24)³·398856092112`, `r = 0` (one empty point), `K = 89`; and the constant + 1 rejected | < 1 s | yes |
| `CertCoprime_witness_accept` | C8's closing: full guards (primitive resultant × P(0, g)) of (1,3,5) and (1,2,3), `G₁ = G₂ = g²`, `p = 65521` | 0.6 s, 1.01 GB | yes |
| `CertCoprime_witness_control` | `S₂`'s constant coefficient + 1; second pair = first pair | | yes |
| `CertMinor_witness_accept` | N = 0 C3 minor 161 (1,3,5) (M173's export, sha256 = M173's record), `p = 65521`, checkpoint after 80 steps; one theorem per segment | 2.9 s, 1.31 GB | yes |
| `CertMinor_witness_control` | one entry changed by −2514 so the minor is singular mod p (one segment); checkpoint's first row + 1 | | yes |
| `CertDet_witness_accept` | N = 0 C6, the 3 × 3 matrix of M165 `n0.tex` l. 258, det −90720; `K = 31` | < 1 s | yes |
| `CertDet_witness_control` | claimed −90721 | | yes |

The generator cross-checks its data independently where it can: the sympy resultant's primitive part equals X89's
printed one (up to sign), the gcd of the two full guards is g² (sympy), the minor's determinant mod p by Python
Gaussian elimination equals M173's/M160's residue 1036, the singular control's determinant mod p is 0, and
`det = −90720` (sympy). `K` is the smallest Mersenne-prime exponent whose `2^K − 1` exceeds every range bound.
Hash pitfall: `lint64.py` on `CertElimC8.lean`: 3 coefficients ≥ 2^64 in 3 classes, max 2-adic valuation 28. It does
not parse the (column, value) pairs and packed checkpoints of `CertMinorC3.lean`; there the entries are below 2^60
and the checkpoint rows carry the salt in their low 72 bits (distinct per row).

**Code-path probe** (`swarm/M177/probe/paths_probe.py`, log `paths_lean.txt`; synthetic data, fixed seed): the
paths the witnesses do not reach, each against ground truth computed independently of the checkers. Form 7a with
`r = 2` (81 grid points), generic and with the top `U`-coefficient identically zero (formal degree 2, actual 1),
against the determinant of Mathlib's Sylvester matrix built entry by entry from `Polynomial.sylvester` (sympy also
agrees with it in the generic case: the sign convention); form 8a with a proper row selection, omitted columns holding
entries, and a checkpoint, nonsingular and singular mod p (sympy's determinant of the submatrix); form 8b
with a zero top-left entry (pivot search and sign). All 10 kernel results equal the ground truth (accepts and
rejects), 2.1 s, 1.19 GB.

**Order-560 probe** (`swarm/M177/probe/pack560_probe.py`, log `pack560_lean.txt`; M173's export of N = 0 C3's
order-560 minor, (1,3,5), 50 485 nonzeros): form 8a's head check and the packing of all 560 rows, in one file:
5.4 s, peak 1.77 GB (M173's packing alone, measured the same way: 3.8 s, 1.94 GB). The head check alone is under
0.1 s. The first version (a column selection, a lookup of each selected row from the start of `rows`, a merge walk
forcing each partial sum with `forceN`) was killed above 3 GB; with omitted columns and one walk but still forcing
each partial sum, 6.4 s and 2.59 GB; the right fold fixes both. Not run: the elimination segments at order
560 (M173: segment 0 with packing peaks at 2.93-3.33 GB, so in 3 GB the first checkpoint must come early, after
about 25 steps as in M173's 5-segment run; its checkpoints, 6.9 MB, also exceed the 2 MB file rule and must be
split).

**Route-A probe** (`swarm/M177/probe/`, log `routeA_lean.txt`; M173's `inputs.json`, sha256 580393826a…): form 7a
for `Res_U(B_3P, B_34) = κ·R1'` (κ = 2^913·odd, 1327 bits; R1' primitive), `K = 12487`: head 0.36 s, the point
`w = 1` 0.49 s, `w = 531` 0.61 s (M173's dense `resAtE`: 0.25 s; the 534 points would take about 5 min). Form 7b for
the closing (`P₁ = R1'`, `P₂ = R2'`, `G₁ = W0⁵`, `G₂ = W0⁷`, `p = 65521`): 15.4 s, peak 2.66 GB, no axioms (M173's
`coprimeModP`: 11.9 s, 1.95 GB; the extra is the exact products `G·S`). So the forms carry the largest kind-7
instance on the workstation. Not done: all 534 + 667 points (M173 did them with its own checker).

## 5. What is not stated, and why

- **Rank upper bounds by stored kernel vectors** (inventory kind 8): left to kind 2, as M173 proposes. Note: the
  frozen `checkSum` can carry `A·v = 0` if row `i` is encoded by the code `i` (constant cofactors `v_j`, columns as
  certificate polynomials; no carry check bites since one factor has code 0); a glue lemma from the `eval` identity
  to `Matrix.mulVec` is then needed, and statement 3 for the independence of the vectors. A dedicated form would be
  simpler if a node needs many such bounds; no real instance was at hand to witness it.
- **gcds over ℚ(B)** (the surfaces): not a mod-p step (M173 §5); needs a specialization argument with degree guards
  or a stored Bézout identity over ℤ[B] (kind 2). Open.
- **The tie of a stored minor to the polynomials it comes from** (8a): not in the form (see statement 3).
- **Bivariate eliminants**: the form covers them (`r = 2`), but no instance was run; the grid has
  `(D_U+1)(D_W+1)` points, cost unknown (REVIEW open question 1).
- Witness data for the KIL/OS constant resultants and 58f63063 were not generated (the `r = 0` path is witnessed
  by [90f798f4]'s constant resultant).

## 6. For the orchestrator and the user

- `swarm/M173/review/lint64.py` recognizes `(coefficient, code)` pairs only; data in other layouts (pairs
  `(column, value)`, packed rows) pass it unexamined. A lint that reads every literal would be safer as shared
  tooling.
- The per-point design of 7a means a certificate theorem with many points assembles
  `∀ w ∈ resPoints c, resAt c w = true` from per-point (or per-chunk) theorems; a small lemma over `List.range'` will
  do it once the soundness proofs are written.
- No rule seemed wrong. No URGENT finding.
