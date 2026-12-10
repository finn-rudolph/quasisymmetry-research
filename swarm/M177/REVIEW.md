Last updated 2026-12-09 by the statement referee of M177 (Claude Opus 5.5, light tier, cores 8-11, 3 GB)

# M177 review: checkers and soundness statements for kinds 7 and 8 (light)

Scope: branch `M177` at d0e87dd, worktree `~/Code/mhd_wt/M177`: the rows `draft M177` of `lean/STATEMENTS.md`
(l. 168-187), `lean/statements/CertElimDet.md`, `lean/QS/Defs/Cert{ModArith,Elim,Minor}.lean`, the four soundness
statements and nine witnesses in `lean/QS/Statements/` with their files in `QS/Proofs/`, the data in
`lean/QS/Data/Cert{ElimC8,ElimX73,MinorC3,DetC6}.lean`, `lean/gen/cert_elim_det.py`; `swarm/M177/BRIEF.md`,
`result.md`, the probes. Sources read: inventory kinds 7, 8 (`rounds/R19/formalization_plan/certificates.md`),
`swarm/M173/result.md` §3, `swarm/M173/REVIEW.md`, M153 `modchain.py` and `scoping.tex` (route A), Mathlib's
`RingTheory/Polynomial/Resultant/Basic.lean` (`sylvester`, `resultant`, the lemmas the loop uses),
`Combinatorics/Nullstellensatz.lean`, `LinearAlgebra/Matrix/{AbsoluteValue,Rank}.lean`.

My files: `swarm/M177/review/` (scripts, Lean files, logs; listed at the end). Lean ran as
`SW_CORES=8-11 SW_MEM_GB=3 swarm/sw lean M177 lake lean ../swarm/M177/review/<f>.lean` (logs with `/usr/bin/time`
from `lake env lean`; `lake lean` gives the same results). 3 GB was enough for everything (peak 1.14 GB).

**Headline.** All four soundness statements are **FAITHFUL** to the English text, and I expect each to be true as
stated: I found no false accept in 98 adversarial kernel checks (wrong signs, perturbed eliminants, a polynomial that
vanishes on the whole grid, hidden variables, wrong checkpoints, non-coprime pairs, wrong determinants), and the
nine witnesses are FAITHFUL, their data equal to the sources (re-derived with my own parse and Mathlib's Sylvester
convention), their controls failing at the stated sub-check. No edit is needed for faithfulness. Three things matter
for users: (1) form 8a certifies the rank of the **stored** matrix only; its tie to the polynomials M173 asked the
kernel to build is not there (ambiguity 1); (2) form 7a's loop has a **completeness gap**: it cannot certify a
point where the divisor's head vanishes mod M (a zero formal leading coefficient, a degree drop in the remainder
sequence, a common factor of degree ≥ 2); a one-line branch closes it, tested (optional edit E1); (3) sympy 1.14's
`resultant` has the opposite sign to Mathlib's when deg f < deg g with both odd; generators must not take κ from it.

## The check

`lean/check.sh` (log `review/check.txt`): **PASS**. 153 rows, 133 frozen, all hashes match; 0 forbidden constructs;
`lake build` exit 0; the four new `X.proof`s are `sorry` (as the brief asks), the nine witnesses **proved**; axioms
standard. The four data files have the sha256 of their rows, and the five source hashes in their headers match the
files (`scratch/M173/minors/minor161_135.json` also matches `swarm/M173/pilot/gen_sha256.txt` l. 21).

## Verdicts

### `QS.CertResultantSound` (statement 1): FAITHFUL

- *Reading.* `∀ c, resHead c → (∀ w ∈ resPoints c, resAt c w) → ∀ A [CommRing A] (x : ℕ → A),
  resultant (upolyOver x c.f) (upolyOver x c.g) (|f| − 1) (|g| − 1) = κ · elimEval x c.elim`. Matches statement 1:
  formal degrees from the lengths (ℕ subtraction harmless: the head requires `f`, `g` nonempty), exact equality with
  the stored content, every ring and point. `A : Type` (universe 0) is enough for every use.
- *Objects.* Mathlib's `Polynomial.resultant`; the inputs through `QS.Cert.eval` (`upolyOver` is
  `Σ C (eval x fᵢ) Xⁱ`); the eliminant through `elimEval`, a transparent meaning function (sum of coefficient ×
  `∏ x_t^{e_t}`), needed because exponents exceed a code's digit 255. No checker function in the conclusion.
- *Plausibly true.* I checked the Sylvester convention in Mathlib's source (first `m` columns `g`, last `n`
  columns `f`), so `deg_{x_j} Res ≤ n·deg_j f + m·deg_j g = D_j` (the checker's `resBounds`, in this order); the
  loop's steps against the exact Mathlib lemmas (`resultant_zero_{left,right}_deg`, `resultant_comm`,
  `resultant_C_mul_left`, `resultant_add_mul_left`, `resultant_succ_left_deg` with `(-1)^n * g.coeff n`); the head
  (codes `< 256^r`, exponent lists no longer than `r`, each `≤ D_j`); the range check with `Matrix.det_le`; the
  vanishing lemma `MvPolynomial.eq_zero_of_eval_zero_at_prod_finset` exists (`[IsDomain R]`, `Finite σ`). The lane's
  proof sketch (result.md §3) is right; the delicate steps are as it says, the loop invariant with formal degrees
  (over `ZMod M`, `M` possibly composite: fine, the lemmas are for commutative rings) and the degree lemma.
- *Tests* (`review/indep_tests.py`, ground truth = the determinant of Mathlib's `sylvester` built entry by entry):
  17 shapes, `r ∈ {0,1,2}`, `m, n ≤ 3`, with the odd-odd pairs (1,1), (1,3), (3,1), (3,3) where the signs bite
  (sympy gets (1,3) wrong, the checker does not), and `m` or `n = 0`; random signs of κ. Every false claim (51) is
  rejected: κ negated (17 cases), one eliminant coefficient + 1 (17),
  `R + ∏_{t=1}^{D_0+1}(x₀ − t)` (equal on the whole grid, degree `D_0 + 1`: rejected by the head, 5), an eliminant
  term in `x₁` with `r = 1` (0 at every grid point: head, 2), `f₀ + x₁ − 1` with `r = 1` (1 at every grid point:
  head, 2), formal-degree claims with the wrong sign (5), `Res + 1` under a composite `M = 2^128 − 1`, `M` below the
  range bound. Log `review/indep_tests_lean.txt`.

### `QS.CertCoprimeSound` (statement 2): FAITHFUL

- *Reading.* `coprimeCheck c → P₁(X) = G₁S₁ ∧ P₂(X) = G₂S₂` in `ℤ[X]` (every variable set to `X`; the check allows
  only `x₀`) `∧ IsCoprime S₁ S₂` in `ℚ[X]`. Matches statement 2.
- *Plausibly true.* The lane's argument is complete: `p ∤` the stored last entry of `S₁` makes it the true leading
  coefficient; a primitive common factor `h ∈ ℤ[X]` has `lc h ∣ lc S₁`, so `h̄` keeps its degree and divides `S̄₁`,
  `S̄₂`. I read `gcdLoop`: `g` always has a nonzero head (initially `lc S₁`; after a swap the old `f`, whose head was
  just tested nonzero); the `m = 0` branch (`f = 0`) returns "`g` is a nonzero constant"; each reduction keeps the
  gcd up to a unit of `𝔽_p`; fuel `2(|S₁|+|S₂|)+2` is enough (no two swaps in a row). `isPrimeTD` is trial division
  up to `√p`. `lastZ` is the last entry. Over ℤ the statement would be false (the C8 witness itself: `gcd(S₁, S₂) =
  49` over ℤ, 1 over ℚ, `review/data_check.txt`): ℚ is the right ring.
- *Tests:* common factors over ℚ (4 random, one with `p ∣ lc S₂`), `S₂ = 0` with `S₁` linear, `p = 15`, `lc S₁ ≡ 0`,
  a stored zero last entry, a wrong product, a product stored with a zero top term: all rejected; coprime pairs and
  `S₂ = 0` or `[]` with `S₁` constant accepted.

### `QS.CertMinorSound` (statement 3): FAITHFUL (see ambiguity 1)

- *Reading.* `minorHead c → (∀ k ≤ |cps|, minorSeg c k) → det(minorMat c) ≠ 0 ∧ |rowSel| ≤ rank_ℚ(fullMat c)`.
  Matches statement 3. `minorMat`'s `getD` defaults are never reached under the head (`rowSel` below the row count,
  `keptCols` exactly `|rowSel|` long); `fullMat` ignores entries in columns `≥ ncols`, and the packing rejects such
  entries in selected rows, so the minor is a submatrix of `fullMat` (`Matrix.rank_submatrix_le` exists).
- *Plausibly true.* I read the packing (slot `N − (col − cnt)`, `cnt` the omitted columns below `col`), `stepPkR`
  (pivot = first head `≢ 0`; rows with head `≡ 0`, including `h = p`, keep their tail; the pivot row is dropped) and
  the segment chain (start at checkpoint `k − 1`, `len = N −` steps before, exact comparison). M173's referee's
  slot analysis (verdict 4) holds for these definitions: slot values `< 2p`, `V < 8p² < 2^35`, `Vμ < 2^69`, the mask
  keeps 23 bits per slot, no carry or borrow; the salt is slot 0, never a head since `len ≥ 1`. A checkpoint row is
  any stored number, but it is used only after being compared with a computed one, so the invariants carry over.
- *Tests:* 4 random 8×7 matrices (rows with entries `p`, `−2p` and up to `10^7`, a first head `3p`, two omitted
  columns, a proper row selection, three segments); singular mod p; a checkpoint row + 1; swapped step counts; a
  minor singular over ℤ; a duplicated column in a selected row (where `entryOf` would sum); a column `≥ ncols`;
  `rowSel` descending; `p < 2^15`; `p = 65535`. All false claims rejected; nonsingular minors, garbage in an
  unselected row, and the 0 × 0 minor accepted.

### `QS.CertDetSound` (statement 4): FAITHFUL

- *Reading.* `detCheck c → (detMat c).det = c.det`. Matches statement 4 (`detCheck` requires every row of length
  `N`, so `getD` is never used).
- *Plausibly true.* One step: pivot row `k` to the top (`(−1)^k`), the `s` other rows times `a`, minus multiples of
  the pivot (rows *before* the pivot too, whatever their head): `(−1)^k a^s det A = a det B`, which is the code's
  `F ← F a^s (−1)^k`, `C ← C a`. Range check with `Matrix.det_le`.
- *Tests:* N = 1..5, `M` prime and composite (`2^11−1`, `2^23−1`, `2^29−1`, a head sharing a factor with `M`), an
  anti-diagonal and a cyclic permutation matrix (signs), `det ± 1`, `−det`, a ragged row, `N = 0` with `det = 0`
  claimed: all false claims rejected.

### Definitions and witnesses

- `CertModArith`, `CertElim`, `CertMinor`: faithful to "Objects" and "Stored forms" of the English. One wording
  difference, not of meaning: the English numbers checkpoints from 1 ("segment k > 0 from checkpoint k"), the Lean
  docstring of `minorSeg` from 0 (edit E4).
- The nine witnesses: FAITHFUL. Each states exactly the hypotheses of its soundness statement (or their negation).
  *Data* (`review/data_check.py`, my own parse of the Lean data): C8's `f`, `g` are X89's `P`, `Q` at (1,3,5), and
  `κR = det(sylvester P Q 4 3)` (Mathlib's convention), `R` = X89's printed resultant (same sign); the gcd data:
  `G₁ = G₂ = g²`, `P₁ = g²S₁`, `P₂ = g²S₂`, `P_i` = ± X89's resultant × `P(0, g)` at (1,3,5), (1,2,3); X73's `f`, `h`
  as printed, `det(sylvester f h 3 4) = −5513786617356288 = (−24)³·398856092112` and
  `det(sylvester f (gk²) 3 4) = 398856092112` as X73 prints; C3: `det ≡ 1036 (mod 65521)` (M160's residue) by my
  own elimination, the singular control differs in one entry (row 0, column 0, −2514) and has `det ≡ 0`; C6:
  `det = −90720`, the matrix of `n0.tex` l. 258.
- *Controls fail for the stated reason* (`review/controls.lean`, `controls_minor.lean`, both exit 0):
  - 7a (C8 and X73): the head passes and the range check passes at every point (25 and 1), and every point fails.
    `F` is the accepted data's, so the failing conjunct is `V ≡ κR(w)F`.
  - 7b coefficient control: it fails at the exact product `P₂ = G₂S₂`; the mod-p coprimality of `S₁` and the
    changed `S₂` alone passes. So this control tests the product, not the gcd. The pair control (second pair =
    first) passes the products and the guard and fails at the gcd. Both reasons are legitimate; edit E3 makes the
    English say which is which.
  - 8a: the singular control passes the head and the packing, so segment 0 fails in the elimination; the bad
    checkpoint has the accepted rows, selection and step count, so segment 0 fails at the comparison.
  - 8b: the control passes the shape and range checks; the congruence fails.

## The lane's flags for users

- **Formal degrees (7a).** Right, and what M173 and M153 asked: "common root ⇒ Res = 0" holds with formal degrees
  in every commutative ring (`exists_mul_add_mul_eq_C_resultant`, needs `m ≠ 0 ∨ n ≠ 0`), with no guard. The
  converse use ("R(x) = 0 ⇒ a common root") needs a nonvanishing leading coefficient at x; no node in the inventory
  uses it that way that I know of. If both formal tops vanish identically the statement is `Res = 0`, true and
  useless; harmless.
- **Coprimality over ℚ without the trailing guard (7b).** Right for every listed use. M153's closing needs "no
  common root with W₀ ≠ 0" (`modchain.py` docstring), which `P_i = W₀^{L_i} S_i` with coprime `S_i` gives; C8 needs
  "gcd = g²", which `G₁ = G₂ = g²` gives. The trailing guard served the binary-form argument at *formal* orders
  (M153, unsound without attained bounds); with stored factors it is not needed. A node that needs the exact order
  `ord₀ P_i = L_i` would need one more Boolean (`p ∤ S_i(0)`) and conclusion; I found none (ambiguity 2).
- **The stored minor not tied to its polynomials (8a).** A real gap for the node, not for the statement. M160's
  matrices are Macaulay matrices (`state_ranks9.py`: shifted generators at weighted degree 10, columns the 581
  monomials); the node [fa81b4a3] needs "this Macaulay matrix has rank ≥ N". M173 §3 recommended building the rows
  from stored polynomials in the kernel "so that the matrix is tied to the statement"; the lane built the minor from
  stored rows (the half M173's referee listed in verdict 4). The C3 witness stores M173's exported minor itself
  (`rowSel = range 161`, no omitted columns), so `fullMat` there *is* the minor. See ambiguity 1.

## Completeness (does not affect faithfulness)

`review/indep_tests_lean.txt`: of 49 correct claims, 40 are accepted and 9 rejected:
- **7a, a zero head of the divisor** (5): the loop always divides by `g` after possibly one swap, and multiplies `F`
  by `b^n`, `b` the head of `g`. If `b ≡ 0 (mod M)` then `F ≡ 0` and `gcd(F, M) ≠ 1`: the point fails. This happens
  (a) when the formal leading coefficient of the polynomial of smaller formal degree (of `g` if equal) vanishes at a
  grid point: two random cases with `lc = (4x+3)(x−1)` and `4x₀ − 3x₁ + 2` failed at `w = 1` and `(1, 2)`;
  (b) when a top coefficient vanishes identically and that polynomial is the divisor (3 of the 6 formal-degree
  cases; the lane's probe tried only a case that passes, `f`'s top zero with `m ≥ n`); (c) when a remainder drops
  degree by more than one, in particular when `f(w)`, `g(w)` have a common factor of degree ≥ 2 (then `Res(w) = 0`
  cannot be certified; `review/zero_head_branch.lean`, `cf2_zero`). The grid is fixed at `{1, …, D_j + 1}`, so the
  data cannot avoid such points. Route A and C8 never meet one (they pass), but the 12 bivariate resultants of M152
  alt. 2 and the surfaces might. Edit E1 closes it with one branch, tested on all 7a cases: every correct claim now
  passes (except under the composite `M = 2^128 − 1` with `3 | lc`), every false one still fails
  (`review/zero_head_branch_lean.txt`, 83 checks, exit 0).
- **7a, composite M** (1): `lc = 3` with `M = 2^128 − 1`. The lane's generator takes `2^K − 1` prime; route A's
  `K = 12487`, `17807` (M173) are not Mersenne-prime exponents, but for a prime `K` every factor of `2^K − 1` is
  `≥ 2K + 1`, so a head sharing one is rare. Not an issue.
- **8b, det = 0** (3): no pivot, so a zero determinant cannot be certified. Only matters if a node needs `det = 0`.

## Proposed edits (all optional; none changes a statement)

- **E1** (completeness of 7a; recommended before any structured or bivariate instance). `lean/QS/Defs/CertElim.lean`,
  `resLoop`: after the line
  `      else bif Nat.blt m n then r n m g f F (Nat.mod (Nat.mul C (negPow M (Nat.mul m n))) M)`
  insert
  `      else bif Nat.beq (headN g) 0 then r m (Nat.sub n 1) f (tailN g) F (Nat.mod (Nat.mul C (headN f)) M)`
  and add to its docstring: "a head `0` of `g`: drop it, `C ← C a` (`Res_{m,n}(f, g) = f_m Res_{m,n−1}(f, g)` when
  `g_n = 0`: `resultant_comm`, `resultant_succ_left_deg`, `resultant_comm`; the signs cancel, `(−1)^{2mn}`)". In
  `CertElimDet.md`, 7a, after "each step one of Mathlib's resultant lemmas)" add "; a head of `g(w)` that is 0 mod M
  is dropped and `C` multiplied by the head of `f`". The identity is checked on 300 random cases against Mathlib's
  Sylvester determinant (`review/zero_head_identity.txt`), the branch on the 7a test set
  (`review/zero_head_branch.py`). Fuel `3(m+n)+3` still suffices (each step lowers `m + n` or swaps, never two swaps
  in a row). The witnesses never reach the branch (a zero head made the old loop fail), so they stay proved; rerun
  `lean/check.sh`.
- **E2** (only if a node needs `det = 0`). `detLoop`: when `findPiv` finds no pivot and every head is `0` (mod M),
  return `(F, 0)` instead of `none` (the first column is `0` mod M, so `det ≡ 0`). Not written or tested here.
- **E3** (wording). `CertElimDet.md`, Witnesses, `QS.CertCoprime_witness_control`: "It fails with one coefficient
  of $S_2$ changed (at the exact product $P_2=G_2S_2$; the coprimality mod $p$ alone would pass), and with the second
  pair replaced by the first (at the coprimality mod $p$: not coprime)."
- **E4** (wording). `CertElimDet.md`, 8a, segment: "checkpoint $k$" → "checkpoint $k$ (counted from 1)", or the
  `minorSeg` docstring "(counted from 0)"; the two count differently now.
- **E5** (wording, for users). `CertElimDet.md`, statement 3, add: "$A$ is the stored matrix; that it is the
  Macaulay matrix of given polynomials is not part of this statement." Statement 2, add: "The orders of $P_i$ at 0
  are not claimed (no guard on $S_i(0)$)."

## Ambiguities for the user

1. **8a's tie to the polynomials.** (a) 8a as is, about stored matrices, plus a separate tie (rows = coefficient
   vectors of `monomial · q` over listed column monomials, in `QS.Cert.eval` terms), checked once per matrix;
   (b) 8a rebuilt to make the Macaulay rows in the kernel (M173 §3). Recommend (a): the tie is also needed by X88's
   minors and the surfaces' 9×9 minor, whose matrices are not all Macaulay matrices; it must exist before
   [fa81b4a3]'s certificate is used.
2. **7b's trailing guard.** (a) coprime over ℚ only (the lane); (b) also `p ∤ S_i(0)`, concluding
   `ord₀ P_i = L_i`. Recommend (a); add (b) only for a node that needs the exact order.
3. **7a's zero-head completeness gap.** (a) leave it (such points fail, and the fixed grid cannot avoid them);
   (b) edit E1. Recommend (b), now, while the files are drafts.
4. **8b and `det = 0`.** (a) leave it; (b) edit E2. Recommend (a) unless a node needs it.
5. **Rank upper bounds** (inventory kind 8, third item) have no form: kind 2's frozen `checkSum` plus a glue lemma
   to `Matrix.mulVec`, as M173 proposed. Recommend keep; write the glue when C4's local ranks are formalized.

## For other lanes and the orchestrator

- **sympy's resultant sign.** sympy 1.14's `resultant(f, g)` equals Mathlib's (and the root formula
  `lc(f)^n ∏ g(αᵢ)`, Mathlib's `resultant_eq_prod_roots_sub`) except when `deg f < deg g` with both odd, where it
  returns the negative (all 50 random cases of shapes (1,3), (1,5), (3,5); none of the other 350;
  `review/sympy_sign_survey.txt`): it seems to return `Res(g, f)` then. A generator that takes κ or R from sympy
  there writes data the Lean checker rejects. M177's C8 (4,3) and X73's (3,4) are not affected. Compute resultants
  for certificates from the Sylvester determinant (or flint, whose convention M173 checked) and say so in
  `lean/README.md`'s Data section, or in `qslib`.
- **Kind-7 generators** (M152 alt. 2's bivariate resultants, the surfaces): without E1, a point where `lc_U` of the
  lower-degree input vanishes, or where the inputs share a factor of degree ≥ 2, makes the certificate impossible.
- **[fa81b4a3] (N = 0 C3)**: form 8a alone does not certify the rank of M160's Macaulay matrices (ambiguity 1).
- Nothing changes the knowledge graph. No rule seemed wrong.

## Files (`swarm/M177/review/`)

| file | what |
|---|---|
| `check.txt` | `lean/check.sh`, PASS |
| `indep_tests.py`, `indep_tests.lean`, `indep_cases.txt`, `indep_tests_lean.txt` | 147 kernel checks against my own ground truth; the 9 errors in the log are the 9 completeness cases above, no soundness failure |
| `zero_head_branch.py`, `.lean`, `_lean.txt` | edit E1's loop on every 7a case and on common factors of degree 1 and 2; exit 0 |
| `controls.lean`, `controls_minor.lean`, `*_lean.txt` | at which sub-check each witness control fails; exit 0 |
| `data_check.py`, `data_check.txt` | the witness data against X89, X73, M160's residue, `n0.tex` |
| `sympy_sign_survey.py`, `.txt` | sympy's `resultant` against Mathlib's Sylvester determinant, 400 random pairs |
| `zero_head_identity.py`, `.txt` | the identity behind E1, 300 random cases |

## Addendum, 2026-12-09: re-check of the applied edits (commit 525a224)

**FAITHFUL.** `git show 525a224 -- lean/` changes only `lean/QS/Defs/CertElim.lean` and
`lean/statements/CertElimDet.md`, and the changes are my edits exactly:
- **E1:** the one inserted line of `resLoop` and its docstring sentence, as proposed. The new `resLoop` is identical
  to the `resLoop2` I tested (`diff` of the two definitions, names aside: none). The 7a sentence of the English is
  added too.
- **E3, E4** (the "counted from 1" variant in the English), **E5:** the proposed wording, verbatim. E2 is not applied.

Rerun under `SW_CORES=8-11 SW_MEM_GB=3` against the edited checker (`review/indep_tests_lean_after_E1.txt`). All 98
false claims are still rejected. The five 7a zero-head cases now pass. The 4 remaining rejections of correct claims
are the composite-`M` case (`3 | lc` with `M = 2^128 − 1`) and the three `det = 0` cases (E2 not applied), as
expected. `review/controls.lean` still passes, exit 0. The statement files are unchanged, so the verdicts stand.
