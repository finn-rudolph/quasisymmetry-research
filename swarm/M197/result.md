# M197 result · the actual eight-row determinant of X155 at one jet

Use revision `7587e0c` to reproduce the calculations in this checkout. It includes the tested files from the local benchmark revisions cited below.

**No GAP.** Every statement below is proved in Lean with no `sorry`. The only axioms are `propext`,
`Quot.sound` and `Classical.choice`. All six kernels accept the proofs, through `lake comparator --paranoid` and
through replay from exports. The test is M191 §5 item 3, for companion 34 [776ed0e6]. It takes the actual
`8 × 8` determinant of X155 (16) at one jet of a nontrivial `check_det.py` case and checks it in Lean three ways:

* **directly**, as a full polynomial in `D`;
* **factored**: the top coefficient as `a^43 · fast · slow`, with M191's closed form for the fast factor;
* **truncated**: degree and top coefficient from the 34 weighted leading coefficients only, without the full
  determinant.

The rows are linked in Lean to the input `(C_0, M)` of (12)–(16) as meridional power series. Only their
truncated jets are assumed.

Code: `lean-pressure/QS/Lib/AngularEight{Poly,Minors,Jets,Input,Direct,Factors,Factored,Link,Weights,Truncated}.lean`,
`lean-pressure/QS/Tests/AngularEight{Negative,TruncatedNegative}.lean`,
`lean-pressure/QS/Data/AngularEight{Data,Minors,Jets,Lead}.lean`. The generator is
`lean-pressure/gen/angular_eight.py`. Lane files: `bench/`, `replay/`, `gen/`. Lean files as of `892fd7a`; the
measurements were taken at `ff7e4eb`, whose `lean-pressure/` is identical. Lean v4.36.0 with the pinned Mathlib
of `lean-pressure/lake-manifest.json`. `swarm/sw lean-pressure M197 check.sh` gives **PASS**.

## 1. Statements

| Lean declaration | Status | Content |
|---|---|---|
| `det_rowMatrix` (Direct) | proved | `det rowMatrix = C (∏ 1/d_i) · detNum(D)`: the full angular polynomial at the jet |
| `eightRowCheck : EightRowCheck` (Factored) | proved | `natDegree = 21`, `coeff 21 = a^43 · fastFactor · slowFactor`, `D²(D²+1)² ∣ det` |
| `eightRowCheck_fromInput : EightRowCheckFromInput` (Link) | proved | the same three facts for `angularPoly C0 M` and **every** input `(C0, M)` with `IsInputJet C0 M` |
| `isInputJet_exists` (Link) | proved | an input with these jets exists (the hypothesis is not vacuous) |
| `topCheck_truncated` (Truncated) | proved | `natDegree = 21` and `coeff 21 = a^43 · fast · slow`, without `det_rowMatrix` and without the minor table |
| `fastFactor_eq`, `slowFactor_eq`, `predictedTop_eq_factored` (Factors) | proved | the two factors as rationals, and X155's `predicted` value `= a^43 · fast · slow` |

The statement-facing definitions are in `QS/Lib/AngularEightInput.lean`: `rowMatrix`, `fastFactor` (M191's
`shiftedKrylov (fastBlock …) (firstRow …) 3`, i.e. `det [L_f M_f^3..6]`), `slowFactor`, `EightRowCheck`,
`IsInputJet`, `angularPoly` and `EightRowCheckFromInput`. `angularPoly C0 M` is the determinant of the rows
`C_0, …, C_7` of the recursion `C_{i+1} = ∂_θ C_i + C_i M` (`rowRec`) at `θ = 0`, over `ℚ[D]`. `IsInputJet` fixes
the θ-jets of `C_0` to order 7 and of `M` to order 6, as X155's `full_rows` gives them. It says nothing about
higher orders.

No frozen statement or paper import was touched. The register `lean-pressure/STATEMENTS.md` has four draft rows
for the generated data, with current hashes. **Proposed changes to frozen statements: none.**

## 2. The case and the routes

**Case.** `('ordinary', 0, 3, 2, -1)` of `check_det.py` `test()`: ordinary geometry, pairing
`A = 3x + 2x²` (zero at the join, `A' = 3`), pressure parameter `-1`. The jet is at flux `x = 0` and meridian
`θ = 0`. For ordinary cases `check_det` uses depth 0, so its assertions (degree ≤ 21, `poly[21] == predicted`,
rigid factor) concern exactly this flux-order-0 determinant. Jet values: `β = -1/2`, `Aχ = 0`, `B = -25/676`,
`J = -1/2`, `f = -25/364`, `Ŝ = 73/364`, `m = 375/9464`, `a = 2`.

**Inputs preserved.** The generator imports `swarm/X155/check_det.py` unchanged. It copies `full_rows` verbatim up
to the point where `(C_0, M)` exist and asserts that the recursion reproduces `cd.full_rows` exactly. It keeps
check_det's coordinate convention (`∂_θ` in place of `P`, columns `y d u e s w h r`) and X155's normalisation
`a^43` (checks.md). Signs are exact: the Lean statements are equalities, not "up to sign".

**Direct route** (`Direct`). The rows `d_i C_i` are integer polynomials in `D`: 22 determinant coefficients,
the largest 425 bits, row denominators of 29–75 bits. The kernel checks a memo table of all 255 trailing minors:
one Laplace step per entry, sub-minors looked up in the previous level, 1,024 polynomial products
(`tableOkH`, `decide +kernel`). The general theorem `det_eq_of_tableOkH` turns a passing check into
`Matrix.det` over any commutative ring. Neither the table nor the position hints are trusted.

**Factored route and recombination** (`Factors`, `Factored`). `fastFactor` is evaluated by M191's
`firstFactor_firstRow` (`-256 B^6 Δ^5 (β B f² Ŝ² − J m²)²`), never by expanding `M_f^j`. `slowFactor` is computed
with one Laplace step and `det_fin_three`. `top_eq_factored` and `predictedTop_eq_factored` prove
`coeff 21 = a^43 · fast · slow` with `fast = −85515264919340610504150390625/215032755121823360287434853396866472918122496`
and `slow = −6548486113125/561100949472673792`. The rigid factor is checked by multiplying back the quotient
(`rigid_dvd`).

**Truncated route** (`Weights`, `Truncated`). It uses row weights `r = (1,0,0,0,0,1,1,2)` and column weights
`c = (4,3,3,3,0,0,2,1)`, which sum to 21. A kernel check of the 64 entry lengths gives
`deg C_i[j] ≤ r_i + c_j`. Two new general lemmas apply: `natDegree_det_le_of_weights` gives `deg 𝒟 ≤ 21`, and
`coeff_det_of_weights` gives `coeff 21 𝒟 = det L` with `L_ij = coeff_{r_i+c_j} C_i[j]`. `L` is a constant matrix
with 34 nonzero entries, and its determinant is checked by the same hinted memo table. This route never forms
the full polynomial. It does not give the rigid factor, which needs the low coefficients.

**Link to the input** (`Jets`, `Link`). `step_sound` is general: if the jets of `C_i` and `M` are known to
order `K + 1` and `K`, a checked integer step gives the jets of `C_{i+1}` to order `K`. This is the meridional
truncation, proved over `PowerSeries`. Seven kernel-checked steps (`jetStep_0..6`) carry the input jets
(`C_0` to order 7, `M` to order 6) to the constant terms of `C_0..C_7`. These equal `rowMatrix`
(`rows_of_input`, `angularPoly_eq`), so `eightRowCheck_fromInput` follows for every admissible input.

## 3. Exact controls and negative tests

* **Python (generator, independent of Lean).** The determinant from X155's own elimination (`flux_determinant`)
  equals a separate sympy `DomainMatrix` determinant over `ZZ[D]`. X155's `predicted` equals the top
  coefficient, equals `a^43 · fast · slow` as re-derived in the generator, and M191's closed form equals
  `fast`. The weighted leading determinant equals `det_int[21]`, and each θ-step identity is asserted in
  integers. lint64 over the 3,425 literals: 2,949 are ≥ 2^64, the worst low-64-bit collision count is 7 and the
  largest 2-adic valuation is 26. Hash of the integer coefficients: `bdb9453b…46b4aa`. A sympy Berkowitz control
  did not finish in 10 min (**censored**) and was replaced by DomainMatrix, which takes seconds.
* **Lean, two independent proofs of the top coefficient.** `coeff_top` (from the full determinant) and
  `coeff_top_truncated` (from leading coefficients only) share only the input rows and the two factors.
* **Deliberately altered inputs** (`QS/Tests/AngularEightNegative.lean`, `…TruncatedNegative.lean`). Each is
  proved `= false` by `decide +kernel`, so a checker accepting it would fail the build:
  1. row 7, column `y`, constant term changed by one: the table is rejected;
  2. one coefficient of the claimed determinant changed by one: rejected;
  3. one sub-minor deleted: rejected;
  4. empty table: rejected;
  5. one position hint moved by one: rejected (fail-closed);
  6. truncated route, leading coefficient `coeff_6 C_7[y]` changed by one: rejected;
  7. truncated route, claimed `det L` changed by one: rejected;
  8. truncated route, row weight `r_7` lowered from 2 to 1: the degree check rejects.

  Change 1 lies below the leading coefficients and **does not** reach the truncated route. That is by design:
  `a_21` does not depend on it.
* **Comparator, wrong statement.** A challenge with the sign of `det_rowMatrix` flipped is rejected:
  `Challenge and solution theorem statement do not match: 'QS.AngularEight.det_rowMatrix'` (exit 1).

## 4. Costs

The cap was cores 8–11 and 4 GB (cgroup), with Mathlib warm. Times are wall unless marked; "peak" is max RSS
of the whole call (Lake and Lean). **Censored** means stopped at a limit; the true cost is larger.

**Generation.** `swarm/sw run M197 lean-pressure/gen/angular_eight.py --case "('ordinary',0,3,2,-1)" --emit`:
2.31 s wall, 1.99 s user, 80 MB. Data: `AngularEightData` 15,633 B, `AngularEightMinors` 246,602 B,
`AngularEightJets` 44,243 B, `AngularEightLead` 35,584 B (342,062 B in total, each under 2 MB).

**Builds** (`bench/modules.sh`, serial `LEAN_NUM_THREADS=1`, `bench/modules.txt`):

| Build | Wall | User | Sys | Peak |
|---|---|---|---|---|
| clean, truncated route alone (Truncated + dependencies) | 16.19 s | 12.31 s | 4.55 s | 1.31 GB |
| clean, direct route alone (Direct + dependencies) | 17.06 s | 15.48 s | 4.59 s | 2.16 GB |
| clean, all 16 AngularEight modules | 39.93 s | 34.27 s | 10.17 s | 2.17 GB |
| warm, no change | 1.05 s | 0.63 s | 0.42 s | 0.83 GB |
| comment in `Factored` (leaf proof) | 2.12 s | 1.39 s | 0.92 s | 1.09 GB |
| comment in `Data/AngularEightMinors` (data shard) | 2.76 s | 2.69 s | 0.82 s | 0.83 GB |
| comment in `Lib/AngularEightPoly` (shared library) | 2.12 s | 1.73 s | 0.86 s | 1.01 GB |

The module system rebuilds only the edited module when its interface is unchanged.

**Checker time** (`bench/profile.sh`, `lake lean -Dprofiler=true`, `bench/profile.txt`):

| Module | Kernel (largest declarations) | Whole call | Peak |
|---|---|---|---|
| `Direct` | `tableOk_rows` 7.6–7.8 s | 9.54 s | 2.16 GB |
| `Truncated` | `tableOk_lead` 1.3–1.6 s; everything else < 0.1 s | 3.40 s | 1.31 GB |
| `Link` | `jetStep_0..5`: 0.97, 0.72, 0.52, 0.35, 0.30, 0.14 s | 5.04 s | 1.24 GB |
| `Factors` | simp 0.23 s, norm_num ≈ 0.1 s, kernel < 0.1 s | 2.20 s | 1.08 GB |
| `Factored` | < 0.1 s | 2.01 s | 1.08 GB |
| `Negative` | 7.4 s (the bumped determinant: the whole table passes until the final comparison); the other four ≤ 1.5 s | 11.06 s | 2.14 GB |
| `TruncatedNegative` | 1.7 s | 4.18 s | 1.29 GB |
| data modules, `Poly`, `Minors`, `Jets`, `Input`, `Weights` | none over 0.1 s | 1.2–2.2 s each | ≤ 1.1 GB |

`check.sh` (whole project): PASS in 18.3 s wall, 3.38 GB peak.

**Independent replay.** Comparator runs are in `replay/comparator.txt`:

| Run | Result | Wall | User | Peak |
|---|---|---|---|---|
| comparator `--paranoid`, direct (4 theorems, solution `Link`, 12,589 declarations) | all six kernels accept | 147.9 s | 147.7 s | 2.37 GB |
| comparator `--paranoid`, truncated (`topCheck_truncated`, 10,904 declarations) | all six kernels accept | 62.0 s | 67.2 s | 2.47 GB |
| comparator, wrong-sign challenge | rejected (exit 1) | 16.1 s | 10.0 s | 2.47 GB |
| exports for the direct challenge (`replay/export.sh`): challenge / solution | 46,341,155 B / 65,571,147 B | 3.4 s / 4.7 s | | 2.44 / 2.47 GB |
| replay from exports, `--paranoid`, direct | all six kernels accept | 112.8 s | 138.0 s | 2.18 GB |

In the direct run, lean4lean reports `tableOk_rows` 8.5 s and `jetStep_0` 1.2 s; in the truncated run,
`tableOk_lead` 1.5 s.

**Replay cost by part.** Each part is a single declaration exported with its closure and checked by each kernel
as a separate process (`replay/decl_exports.sh`, `replay/kernels_solution.sh`, `swarm/M191/replay/kernels.py`).
Entries are wall s / peak MB; nanoda also shows CPU time. Every kernel accepts every part.

| Part (root) | Export | Declarations | Lean paranoid | lean4lean | nanoda | con-leche | con-ron | Lean default |
|---|---|---|---|---|---|---|---|---|
| baseline: `det_eq_of_tableOkH` (Mathlib `det` + checker) | 33,314,992 B | 7,753 | 3.76 / 77 | 3.79 / 78 | 0.74 (cpu 1.91) / 53 | 7.64 / 92 | 9.92 / 181 | 3.13 / 151 |
| direct: `det_rowMatrix` | 39,158,235 B | 8,843 | 14.61 / 1370 | 12.93 / 1128 | 5.85 (7.30) / 713 | 21.36 / 1345 | 22.50 / 2050 | 12.02 / 1203 |
| factors: `fastFactor_eq`, `slowFactor_eq` | 39,608,123 B | 8,590 | 4.32 / 89 | 4.54 / 95 | 0.82 (2.34) / 58 | 8.27 / 101 | 10.57 / 204 | 3.57 / 168 |
| link: `rows_of_input` | 47,447,630 B | 9,916 | 8.83 / 244 | 9.17 / 211 | 1.98 (5.84) / 280 | 14.45 / 259 | 16.87 / 436 | 7.22 / 287 |
| truncated: `topCheck_truncated` (whole route) | 52,970,305 B | 10,904 | 7.27 / 349 | 7.67 / 298 | 1.91 (4.10) / 219 | 11.82 / 350 | 14.51 / 577 | 5.89 / 375 |
| full direct solution (4 theorems) | 65,571,147 B | 12,589 | 19.52 / 1397 | 20.76 / 1150 | 6.15 (12.24) / 836 | 30.91 / 1378 | 33.20 / 2116 | 17.40 / 1145 |

Generating each export took 2.2–2.8 s of user time. Wall time was 4.2–14.7 s, depending on waits.

**The direct table costs about 11 s per kernel; the truncated route about 3.5 s** above the baseline in
Lean paranoid. With the find?-based checker, the same full solution took 23.85 s / 1962 MB in Lean paranoid,
22.80 / 1603 in lean4lean, 33.07 / 1888 in con-leche and 35.80 / 2843 in con-ron.

**Censored results.**
* Plain Laplace `detI` of the same rows in the kernel: 6 × 6 trailing block 3.23 s, 1.61 GB; 7 × 7 killed at
  4 GB after 26.7 s; full 8 × 8 killed at 4 GB after 29 s (`bench/M197_plain{6,7,8}.lean`).
* sympy Berkowitz control: killed at the 10 min limit.
* `kernels.py` under `swarm/sw run` with `SW_MEM_GB=4`: Lean paranoid and con-leche aborted with
  `INTERNAL PANIC: out of memory` at a peak RSS of 1.9 GB. The limit there is `ulimit -v`, which caps address
  space, not RSS. With `SW_MEM_GB=8` all six accept. This is a limit of the harness, not of the proof.

## 5. Bottlenecks and the faster proofs

1. **Plain Laplace → memo table.** `detI` repeats sub-determinants: about `e · 8!` ≈ 110,000 products. It was
   killed at 4 GB. The extrapolation from the 6 × 6 block is about 56 × 3.2 s ≈ 180 s. The memo table needs
   `n · 2^(n−1)` = 1,024 products and checks in 10.8 s at 2.7 GB.
2. **Scan → position hints.** Profiling showed that looking up sub-minors by `List.find?` with list keys took
   3.8–3.9 s of kernel time, while 1,024 row accesses took 0.2–0.3 s. A hand-written `Nat.beq` list equality
   was slower (6.7 s). Untrusted hinted positions with one key comparison each took 0.16–0.28 s.
   `tableOkH` / `det_eq_of_tableOkH` reduce `tableOk_rows` from 10.8 s to **7.6 s** (2.68 → 2.16 GB) and the
   truncated table from 3.7 s to **1.3 s**. In lean4lean `tableOk_rows` dropped from 12.8 s to 8.5 s, and the
   comparator peak from 2.93 to 2.37 GB.
3. **Full determinant → truncated.** For the X155 claim itself (degree 21 and `a_21`), the truncated route
   checks 34 constants instead of 22-coefficient polynomials. Kernel time is 1.3 s against 7.6 s, the comparator
   62 s against 148 s, and the clean build of the route alone needs 1.31 GB against 2.16 GB. The rigid factor
   still needs the direct route.
4. **A pitfall, now avoided.** The general weight lemmas are stated over `R[X]` with `[CommRing R]`. Applied
   directly to `rowMatrix : Matrix (Fin 8) (Fin 8) ℚ[X]`, they made the elaborator hit max recursion and the
   kernel hit deep recursion. The cause: `ℚ[X]` carries `Rat.semiring` in `rowMatrix` but
   `CommSemiring.toSemiring (CommRing.toCommSemiring Rat.commRing)` in the lemma, and unifying the two made
   both unfold `Matrix.det` over the 8! permutations. At `Fin 2` it went through. The fix is to specialise
   first to `ℚ[X]` at a generic `Fin m` (`*_rat` in `Truncated`), where `det` cannot be unfolded, and then apply
   the result at `Fin 8`.

**Lemma count.** The library has 79 theorems and 52 definitions. The generated data adds 54 definitions, and
the tests 8 negative examples.

**35 theorems are case-free and reusable:**
* `Poly`: 9 (dense-polynomial arithmetic and `evalI_detI`).
* `Minors`: 11 (`det_eq_of_tableOk`, `det_eq_of_tableOkH` and their steps).
* `Jets`: 6 (`step_sound`, the truncated recursion step over `PowerSeries`).
* `Weights`: 3 (`coeff_det_of_weights`, `natDegree_det_le_of_weights` and their product lemma).
* 6 helpers: `coeff_evalI_X`, `natDegree_evalI_X_le`, the two `_rat` specialisations, `natCast_mul_C_inv` and
  `intCast_mul_C_inv`.

**44 theorems are case-specific.** Their statements mention the generated data:
* kernel checks: `tableOk_rows`, `tableOk_lead`, `degOk_eq`, `jetStep_0..6`, `jetLink_ok`, and the quotient
  inside `rigid_dvd`;
* constant evaluations: `prod_den`, `detNum_top`, `fastFactor_eq`, `slowFactor_eq`;
* the link: `jets_of_input`, `rows_of_input`, `angularPoly_eq`;
* the glue for the weights and the determinant.

The **recombination** is `predictedTop_eq_factored` (X155's `predicted` `= a^43 · fast · slow`), with
`top_eq_factored` on the direct route and `coeff_top_truncated` and `topCheck_truncated` on the truncated route.
These are assembled in `eightRowCheck` and `eightRowCheck_fromInput`.

## 6. Comparator challenge (reproducible)

Run from the checkout root at `ff7e4eb` (Lean files as of `892fd7a`). Each command copies the challenge into
`lean-pressure/QS/Tests/` for the run and removes it afterwards:

```
bash swarm/M197/replay/comparator.sh <ID> direct     # 4 theorems vs QS.Lib.AngularEightLink
bash swarm/M197/replay/comparator.sh <ID> truncated  # topCheck_truncated vs QS.Lib.AngularEightTruncated
bash swarm/M197/replay/comparator.sh <ID> wrong      # sign-flipped det_rowMatrix: must fail
bash swarm/M197/replay/export.sh <ID>                # exports + replay from exports
bash swarm/M197/replay/decl_exports.sh <ID>          # per-part exports, six kernels each
```

* The challenges are `replay/AngularEightChallenge.lean` (sha256 `ea9da2be…cf07aed2`) and
  `replay/AngularEightChallengeTruncated.lean`, with configs `replay/comparator.json` (`454d0f12…867461c3`) and
  `replay/comparator_truncated.json`.
* The challenges state only the input (`rowMatrix` from the generated rows, `IsInputJet`) and the conclusion
  (`EightRowCheck`, `EightRowCheckFromInput`, the factors). They do not mention the checker or the tables.
* Permitted axioms: `propext`, `Quot.sound`, `Classical.choice`.
* Export hashes: challenge.export `fbfc838cebd95b64fa0e2b499fb2c2bd30b1a30b816bba33b2db44c2b04d1532`, the same as
  before the hint change, since the statements did not move. solution.export
  `542d5a55145ca206d9d479cd10dee62020b386fb9e5f6c30e509c04fef98f718`.
* Input data hashes are in `STATEMENTS.md`: `AngularEightData` `ff6b3170…`, `Minors` `b557f894…`, `Jets`
  `baf6252a…`, `Lead` `09c3ccda…`. The generator is `lean-pressure/gen/angular_eight.py`, and
  `swarm/X155/check_det.py` has sha256 `af443faa…31ebb`.
* The runs here used `--inadvisably-no-sandbox`, because bubblewrap cannot start inside the swarm sandbox.
  Results are in §4 and `replay/comparator.txt`.

## 7. What the single case checks, and what the general proof still needs

**What it checks.** For one nontrivial case and one jet, X155's recursion from `(C_0, M)` produces the eight
rows; their determinant has degree exactly 21, top coefficient exactly `a^43 · fast · slow` with X155's
normalisation and sign, and the rigid factor `D²(D²+1)²`. The rows depend only on the jets of `C_0` to order 7
and of `M` to order 6 (proved truncation). The single case therefore tests three things together: the
normalisation `a^43`, the identification of the two `4 × 4` factors (M191's closed form for the fast one), and
the recursion convention. It does **not** test other flux orders: here `x = 0`, and shear and ratio cases need
depth 4 and 2. It does not test other jets or nonvanishing in general.

**What applies generally.** The theorems below hold for any input that passes the checks. The checkers are
also generic: any `n × n` integer polynomial matrix, any jets.
* `det_eq_of_tableOkH`, `det_eq_of_tableOk`, `evalI_detI`: exact determinants by kernel checks with untrusted
  certificates.
* `step_sound`: the truncated θ-recursion over `PowerSeries`.
* `coeff_det_of_weights`, `natDegree_det_le_of_weights`: the weighted leading coefficient of a determinant.
  This is the algebra behind X155 §2's "leading terms in a formal parameter".
* `eightRowCheck_fromInput`'s pattern: a statement about every input with the given jets.

**What the general proof still needs.**
1. **The degree count for all jets.** At this jet the entry degrees have tropical determinant 21 (40 optimal
   assignments), and the weights above certify `deg ≤ 21`. Propagating degrees from `(C_0, M)` alone gives only
   23 (`x = 0`, `A = 0`) or 37 (`A ≠ 0`, or general flux order) (`gen/degree_pattern.py`, `gen/tropical.py`).
   So the bound 21 is **not structural**: it needs X155 §2's cancellation, from the block structure of `M`.
   **No optimal dual makes `L` block-triangular** in check_det's coordinates. An integer LP over all 70 splits
   of the rows into 4 + 4, with either off-diagonal block required to vanish (`gen/block_weights.py`), finds
   none. With the weights used here, `C_0, C_1, C_2` lead only in the slow columns, but `C_3` and `C_4` lead in
   both (`gen/lead_blocks.py`). So at this jet, `a^43 · fast · slow` is not a block determinant of any weighted
   leading matrix in check_det's columns. X155 gets the factorisation only after its triangular change of
   variables, as noted in check_det's `predicted`: `e_old = e_t/a + ω D d`, triangular shifts in `s, w`, and
   `C_old = a^(-2) C_new`.

   A general proof therefore needs (i) that change of variables, as a triangular operation over `ℚ[D]` with
   known determinant, then (ii) `deg ≤ r_i + c_j` in the new coordinates, from (12)–(15) symbolically, and
   (iii) block-triangularity of the new leading matrix. `coeff_det_of_weights` would then give
   `a_21 = a^43 · fast · slow` structurally.
2. **Symbolic rows.** The rows (12)–(15) as Lean terms in the jet variables. Here they are generated numbers.
3. **Flux orders.** The `x`-expansion with depths 4 (shear) and 2 (ratio), and the vanishing of the lower flux
   orders of `a_21` (check_det's `poly[21] == 0` for `polys[:-1]`).
4. **Nonvanishing.** M191's `det_shiftedKrylov_ne_zero` and `firstFactor_order` cover the fast factor. The slow
   factor needs (21) in general.
5. **The rigid factor in general**, from translations and rotations, rather than by a quotient check.

## 8. Where the route departs from the source

* One case and one jet (`x = 0`, `θ = 0`), as the brief asks; the conventions are check_det's (`∂_θ`, column
  order, `a^43`), not the abstract `P`. X155 §2 states the top coefficient "up to sign". Here it is an exact
  equality, with check_det's sign.
* The truncated route is not in X155. It uses weights found by linear programming at this jet (`gen/tropical.py`),
  not a symbolic degree argument.
* The input hypothesis concerns jets only, as X155 uses it. `isInputJet_exists` shows that it can be satisfied.

## 9. Observations

* **Hypothesis not needed:** `IsInputJet` constrains only `C_0` to order 7 and `M` to order 6. Nothing beyond the
  truncation enters the determinant, which `step_sound` makes precise.
* **Stronger conclusions:** an exact sign, the rigid factor, and the statement for every input with the jets.
* **`a_21` uses 34 numbers:** it depends only on the 34 nonzero weighted leading coefficients of the rows. Lower
  coefficients cannot change it (negative test 1 versus 6).
* **Reusable lemmas:** `coeff_det_of_weights`, `natDegree_det_le_of_weights`, `det_eq_of_tableOkH`, `step_sound`.
* **Lessons for later Lean lanes:**
  * In kernel checks, keyed lookups by `List.find?` dominate; untrusted position hints remove the cost.
  * Generic `[CommRing R]` polynomial lemmas should be applied to concrete `ℚ[X]` matrices through a
    specialisation at a generic size.

## 10. Resource limits and requested runs

Nothing here needs a larger run: every proof and every replay finished inside 4 GB, peaking at 2.47 GB. Optional
runs:
1. The uncensored plain Laplace 7 × 7 and 8 × 8 (`bench/M197_plain{7,8}.lean`) with
   `SW_MEM_GB=12 SW_TIMEOUT=3600`, for the slope of the naive cost (an estimated 180 s or more).
2. The comparator **with** the bubblewrap sandbox, on a host where bwrap can start (drop
   `--inadvisably-no-sandbox` in `replay/comparator.sh`).
3. `kernels.py` under `swarm/sw run` needs `SW_MEM_GB=8`, because the `ulimit -v` cap counts address space.

**Housekeeping.** The earlier status sync `9c07ff8` committed `replay/decl_exports.txt` with four lines that
contain the absolute local checkout path, which `kernels.py` prints. The current files hold relative paths only,
and both replay scripts now strip the prefix. Published history has not been rewritten.
