# M190 result · Pilot G: finite pressure identities and certificate performance

> **ORCH update, 14 December.** The [continuation](result.md) moves the generated tables to `QS/Data` and resolves the lean4lean issue below by replaying plain exports.

**No mathematical GAP found.** Every entry I checked holds as stated: X162/disk §3, X162/terminal.py, X152/REVIEW
"Equations and pilot", and X151's reduced rows C, M, N.

**Formal gap remaining (not mathematical).** The raw rows Q2, C32, Q3 and C43 enter the certificates as data
generated from `swarm/X162/cartesian.py`. Lean does not yet derive them from the physical map. The full
recurrence of `raw()` has not been ported; `swarm/M190/draft_DiskRecurrence.lean.txt` is an unbuilt draft.
The symbolic part (§1a) proves the increments and terminal projection of the same recurrence, but not the
complete rows. Replacing all row data by empty lists would therefore make `row_C/M/N` trivial; the plan's
input-link requirement is not met yet.

What is checked outside Lean: `swarm/M190/crosscheck.py` parses the committed Lean files, decodes the packed
codes and compares the seven rows exactly with the second, independent exporter `swarm/X152/transfer.py`.
All residuals are zero (`measure/crosscheck.txt`). This covers raw Q2, C32, Q3, C43 and reduced C, M, N.

Everything is in `lean-pressure/` at this lane's last commit. Nothing uses `sorry`, and the axioms are only
`propext`, `Classical.choice` and `Quot.sound`. `swarm/sw lean-pressure M190 check.sh` passes: 711
declarations audited, and the only `sorry`s are the seven pre-existing frozen `X.proof` stubs of other lanes.

## 1. What is proved

### 1a. Symbolic disk identities (`QS/Lib/DiskTerminal.lean`, `QS/Lib/DiskReducedIncrement.lean`)

The setting is `structure DiskRing A`: any commutative ring with `Derivation ℤ A A`s `D` (arclength) and
`dx`, `dy`, and coordinates `x`, `y` with `dx x = dy y = 1`, `dx y = dy x = 0` and `D x = D y = 0`. Profile
and frame quantities are killed by `dx` and `dy` (`IsAxial`). No coefficient is extracted; every result is an
explicit expansion `Σ eᵢ xᵐ⁻¹⁻ⁱ yⁱ`. Velocity follows terminal.py: `(D + nR)X + (k X_T − τ X_L, τ X_N, −k X_N)`.

| declaration (`QS.DiskTerminal.`) | content | source |
|---|---|---|
| `euler_projection` | `(m+1)E_θ − R E = q(∂_x P_y − ∂_y P_x)` for homogeneous `(P_x, P_y)` of degree `m` | disk.md (4) |
| `riccati_curl` | the curl for `X₁ = (x/k, k(σx+y), 0)` is `2τ + k²Dσ + n(k⁻² + k²(1+σ²))` | disk.md §3 |
| `riccati_forced` | Riccati ⇒ `Dk = k(p−x)`, `Dx = x² + n²(1−K⁻²) + 2nY/K` | disk.md (3) |
| `variation_curl` | **all** `m = j+2`: `varCurl = mk((Df + (2nσ−L)f)xᵐ⁻¹ − (m−1)nf xᵐ⁻²y) + Rh` | disk.md after (4); terminal.py |
| `terminal_projection` | `h` homogeneous of degree `m−1` ⇒ `(m+1)E_θ − RE = q·varCurl` for the actual covector | disk.md (4) |
| `solve_increment` | all `m`: `ΔQ_m = (m−1)nδ₀ + Dδ₁ − 2pδ₁` | disk.md §3 |
| `increments_two` … `_five` | the four table lines, all phases, cleared of `m+1` | disk.md §3 table |
| `reducedM_second_pair` | X151's `M` multipliers applied to the actual curl give X152 REVIEW's `δM` | row_lifts, X152 REVIEW |

### 1b. Reduced rows of X151 as kernel-checked guarded eliminations (new since 00:47)

The generator `lean-pressure/gen/rowlift_cert.py` imports `swarm/X162/cartesian.py`, runs `raw()` and
`reduced(width=4)`, and parses X151's recipes the same way. For each reduced row R with base row B and lifts
`(mᵢ, lᵢ, jᵢ)` it builds an integer identity:

`sB·B + Σ mᵢ·J(lᵢ, jᵢ) − sR·R = g₁(k·ki − 1) + g₂(nu·ni − 1)`

- `J(l, j)` is the `j`-th derivative of `d_l · row l`, taken *without* reduction modulo the guards.
- `g₁` and `g₂` come from exact division, and Python asserts every identity.
- The output is `QS/Lib/RowLift*.lean`: 19 generated files, 3.6 MB, largest 1.47 MB.

Lean trusts nothing from Python:

| declaration (`QS.RowLift.`) | checked by `decide +kernel` |
|---|---|
| `deriv_<l>_<j>` (8 jets: Q2 1–4, C32 1, C 1–2, M 1) | `checkDeriv 0 0 rates J(l,j−1) J(l,j) = true` |
| `supp_<l>_<j>` | every variable of `J(l,j)` is a rate variable or a constant (`suppOk`) |
| `sum_C`, `sum_M`, `sum_N` | `checkSum cert_R = true` |

Proved meaning: `eval_jet_<l>_<j>`, which gives `eval x J(l,j) = δ^j (eval x J(l,0))`, and the row theorems
**`row_C`, `row_M`, `row_N`**. Their setting is every commutative ring `A`, every `x : ℕ → A` and every
`δ : Derivation ℤ A A` such that:

- `δ (x v) = eval x (rate v)` (cartesian.py's `D`: `k' = k(P0−x)`, `ki' = ki(x−P0)`, the `x` Riccati,
  `Pᵢ' = Pᵢ₊₁`, `Tᵢ' = Tᵢ₊₁`, the oscillators);
- `δ (x c) = 0` on the constants of the differentiated jets;
- `x k · x ki = 1` and `x nu · x ni = 1`.

The conclusion is `Σ eval mᵢ · δ^{jᵢ}(eval row lᵢ) = 0`, with the base row and the target row as
constant-multiplier terms.

The statement-facing versions are **`row_C_model`, `row_M_model`, `row_N_model`**. They take a single
hypothesis `Model x δ` (`QS/Lib/RowLiftRates.lean`, generated). It has one named field per variable, written
symbolically, for example `d_k : δ (x 0) = -x 0 * x 4 + x 0 * x 5`,
`d_x : δ (x 4) = -x 1 ^ 4 * x 2 ^ 2 + 2 * x 1 ^ 2 * x 2 * x 12 + x 2 ^ 2 + x 4 ^ 2`, `d_P0 : δ (x 5) = x 6`
and `d_b20 : δ (x 25) = 0`, plus `guard_k` and `guard_nu`. The docstring gives each field in cartesian's
notation and each index's variable name. `eval_rate_*` proves that each data rate equals its symbolic field
(using `mono_eq_prod_lt`), so the data-form hypotheses follow (`Model.rates_ok`, `Model.consts_ok`).

New general lemmas:

- `QS.Cert.checkDeriv_sound_supp` (added at the end of the ported `CertDeriv.lean`). It is the same soundness,
  but requires `δ (x j) = 0` only for variables occurring in `P`. Without it the top variable of each
  truncated jet chain (`T6`, `P6`) would have to be constant, which is false in the intended model.
- `QS.RowLift.{suppOk_spec, derivStep, eval_guard, eval_const}` (`QS/Lib/RowLiftSound.lean`).

Inventory (cartesian's variable order restricted to the 39 variables used, 8 bits each, codes up to 305 bits):

| row | base | pairs | multiplier terms | jet terms | g₁ / g₂ terms | product terms | largest coefficient |
|---|---|---|---|---|---|---|---|
| C (scale 24) | C32 | 5 | 6 | 1,095 | 348 / 206 | 2,251 | 10 bits |
| M (scale 12) | Q3 | 7 | 43 | 4,110 | 2,202 / 1,150 | 15,470 | 15 bits |
| N (scale 360) | C43 | 29 | 84 | 18,044 | 10,308 / 3,311 | 52,499 | 20 bits |

Jets of Q2 are shared by all three rows, and the reduced rows C and M are again the inputs of N.

## 2. Route compared with the plan and the sources

- Symbolic: general-`m` lemmas (`variation_curl`, `solve_increment`) replace terminal.py's per-`m` sympy checks,
  and the table follows by reuse. Rows are cleared of `m+1`, so any commutative ring works.
- Certificates: the jets are *unreduced*. The guard ideal `(k·ki − 1, nu·ni − 1)` is `D`-stable, so a single
  guard pair per row suffices and no step-wise reduction certificate is needed. Cost: the `g₁` of N has
  10,308 terms. Reduced jets with per-step guard multipliers were sized but not written in Lean
  (`--reduced`, `measure/rowlift_reduced_sizing.txt`). They would cut N's product terms by only 12%
  (52,499 → 46,069) and its `g₁` by 20%, at the cost of 8 step certificates; most of `g₁` comes from the
  multipliers themselves.
- The certificate data sit in `QS/Lib`, not `QS/Data`, because the brief limits this lane to `QS/Lib` and
  `QS/Tests` and `QS/Data` needs register rows. Moving them to `QS/Data` needs register rows from ORCH.

## 3. Measurements

Workstation i9-13900H. Runner `swarm/sw lean-pressure M190`: cores 12–15, cgroup cap 4096 MB, Mathlib
oleans warm. Standalone values are from `lake env /usr/bin/time lean <file>` after a Lake build of the imports,
each run twice. Raw logs are in `swarm/M190/measure/`.

**Generation** (`rowlift_gen.txt`): cartesian `raw()` 1.7 s; jets, division and encoding about 1.1 s; emission
0.6 s.

**Certificates, standalone** (`rowlift_natural.txt`, elapsed / peak RSS):

| file | content | elapsed | peak |
|---|---|---|---|
| `RowLiftJet{Q2,C32,Q3,C,M,C43,N}` | data | 1.9–3.1 s | ≤ 1.01 GB |
| `RowLiftCertC/M/N` | multipliers and guards | 1.2 / 2.9 / 9.5 s | 0.91 / 1.00 / 1.33 GB |
| `RowLiftStepsQ2` | 4 `checkDeriv`, 4 `suppOk` | 4.1 s | 1.37 GB |
| `RowLiftStepsC32` / `StepsC` / `StepsM` | 1 / 2 / 1 jets | 2.3 / 4.0 / 4.2 s | ≤ 1.44 GB |
| `RowLiftRowC` | `sum_C` and `row_C` | 1.8 s | 1.22 GB |
| `RowLiftRowM` | `sum_M` and `row_M` | 6.5 s | 1.70 GB |
| `RowLiftRowN` | `sum_N` and `row_N` | 22.9 / 23.9 s | 2.85 / 2.88 GB |

- **Profile of `RowLiftRowN`:** kernel type checking (the `decide`) takes 22.1 s. The semantic bridge
  (`simp`, `ring`, `linear_combination`) takes about 0.3 s, and the import 1.3 s.
- **Profile of `StepsQ2`:** the four derivation checks take 0.09, 0.24–0.38, 0.92–1.05 and 1.94–2.26 s
  (two runs) for jets of 104, 272, 566 and 1,189 terms, roughly proportional to output size times the number
  of rates.
- Importing all three row modules costs 5.7 s and 2.1 GB.
- **Kernel cost against size** (`rowlift_kernel.txt`):

  | check | size | kernel time | per term |
  |---|---|---|---|
  | `sum_C` | 2,251 product terms | 0.55 s | 0.24 ms |
  | `sum_M` | 15,470 product terms | 5.4 s | 0.35 ms |
  | `sum_N` | 52,499 product terms | 20 s | 0.38 ms |
  | `deriv_*` (19 rate components) | 104–2,231 output terms | 0.09–3.3 s | about 1.5–2 ms |
  | `supp_*` | — | 19–48 ms | — |

  Growth is mildly superlinear. For forecasting I would use about 0.4 ms per product term for sums and 2 ms
  per output term for derivations, then measure again for codes much longer than 305 bits.

**Independent replay** (`replay.txt`; separate processes, not Lake). The table check `sum_N` alone takes
12.2 s in nanoda and 37.2 s in con-leche. The generic soundness closure (`checkSum_sound`,
`checkDeriv_sound_supp`, `derivStep`) takes 1.8 s and 5.7 s.

| closure | nanoda 0.4.17 | con-leche (verified, 4 jobs) | con-ron (verified, 4 jobs) | leanchecker | leanchecker-paranoid |
|---|---|---|---|---|---|
| `sum_C` (1.5 MB export) | 0.34 s, 0.05 GB | 2.9 s, 0.14 GB | — | — | — |
| `row_C` (26 MB, 6,383 decls) | 2.5 s, 0.07 GB | 6.5 s, 0.18 GB | 9.0 s, 0.29 GB | 7.6 s, 1.9 GB (module) | — |
| `row_M` (28 MB, 6,417 decls) | 5.9 s, 0.40 GB | 15.2 s, 0.73 GB | 18.0 s, 1.09 GB | 13.1 s, 2.3 GB (module) | — |
| `row_N` (33 MB export, 6,544 decls) | 19.9 s, 1.28 GB | 40.0 s, 2.35 GB | 42.2 s, **3.77 GB** | 26.4 s, 3.55 GB (module) | 38.1 s, 3.50 GB (module) |
| symbolic (15 MB, 3,199 decls) | 0.9 s, 0.03 GB | 3.0 s, 0.09 GB | 4.5 s, 0.16 GB | 5.6 / 5.0 s, 1.8 GB (2 modules) | — |

The symbolic export holds `variation_curl`, `terminal_projection`, `riccati_forced`, `increments_two`–`_five`
and `reducedM_second_pair` (`measure/replay2.txt`).

- All accept. `lean4lean` could not run: "incompatible header" on this toolchain's `.olean`.
- con-ron is the memory-critical replay (3.77 GB at a 4 GB cap). leanchecker comes next.
- **Doubling probe** (`replay_double.txt`): a temporary theorem `checkSum (cert_N ++ cert_N) = true`, built,
  exported, replayed, then deleted.
  - Lean kernel: 29.5 s, 3.4 GB (×1.5 time; identical products merge early).
  - nanoda: 19.0 s, 2.16 GB (×1.6 time, ×1.7 memory against `sum_N`).
  - con-leche: 48.2 s, 3.17 GB (×1.3, ×1.4).
  - con-ron: **killed by the 4 GB cgroup** after 41 s at 3.82 GB. This run is censored, not a pass.

  **ORCH correction.** In the [doubling experiment](measure/replay_double.txt)
  con-ron exhausted the 4 GiB budget with twice the products and shared
  input data. The experiment does not establish a failure threshold at
  1.5 times the size of N or a general scaling law.

**Deliberately wrong certificates:**

- In the build (`QS/Tests/RowLiftControls.lean`): one coefficient changed in Q2's second jet makes
  `checkDeriv` false, and the same change inside certificate C, or one coefficient of C's guard multiplier,
  makes `checkSum` false. `#guard_msgs` requires each failure, so the build fails if one is accepted.
- In replay: a code literal of `guard1_C` changed by +1 in the export is rejected by con-leche ("application
  type mismatch at `sum_C._proof_1_1`") and by nanoda (`def_eq` assertion).
- A first tampering attempt was *accepted* by both, and correctly so. The changed literal was a hash-consed
  term shared by base row C32 and target row C, which enter with equal scale and opposite sign, so the
  tampered identity was still true. Lesson: perturb a literal that occurs once in the export closure.

**Low 64 bits (M173)** (`rowlift_order.txt`):

- In cartesian's order, digits 0–7 are `k ki nu ni x P0 P1 P2`: 23,513 distinct codes have only 3,998 distinct
  low-64-bit values.
- With the most varied variables in the low digits, 6,964 distinct values.
- Measured effect: none. Row N's user time is 17.4 s against 17.1 s; row M 5.4 s against 5.3 s; the jet steps
  are equal. The M173 pathology does not appear at this size and encoding. I would keep the lint and not change
  the encoding here.

**Block sizes 64 / 256 / 1,024 on row N** (`rowlift_blocks.txt`; experiment files built, measured, then
deleted; regenerate with `--blocks=64,256,1024`). Each pair's second factor is split into chunks
(`List.take b (List.drop o X)`); the block theorem checks `m·chunk = part`, and a final theorem checks
`Σ parts = 0` (38.4k partial terms, about 4.1 MB in 3 data files per size).

| b | blocks | block-check files (3) | final `Σ parts` | data files (3) |
|---|---|---|---|---|
| 1,024 | 53 | 6.7 / 9.1 / 12.5 s, ≤ 1.13 GB | 21.2 s, 2.59 GB | about 11 s each, 1.29 GB |
| 256 | 145 | 8.9 / 13.4 / 24.9 s, ≤ 1.11 GB | 21.5 s, 2.58 GB | the same |
| 64 | 509 | 18.2 / 38.2 / 74.1 s, ≤ 1.33 GB | 22.3 s, 2.80 GB | the same |

Splitting the summands **does not shorten the critical path**: the final merge is the whole sum again (21–22 s
against 22.1 s unsplit), and total CPU only grows. Small blocks are worse still because `List.drop` makes
addressing quadratic. A useful split for this row must cancel inside blocks, for example by output-monomial
windows, or by smaller guard multipliers from reduced jets.

**Direct expansion against the certificate, same identity** (`ring_probe.txt`). Certificate C's sum was
written as one explicit polynomial identity: 7 pairs, 1,649 terms in the second factors, 2,251 product
terms, 39 variables.

- `ring` with default heartbeats fails after 28 s (1.9 GB).
- With no heartbeat limit it **did not finish within a 900 s wall-clock cap**; that run is censored.
- `sum_C` decides the same identity in 0.55 s of kernel time.

So `ring` is unusable even at the smallest of the three rows.

**Producing versus reusing an intermediate:**

- Symbolic: the m=5 row costs 0.85 s when it reuses `variation_curl` and 1.9 s when expanded inline.
- Certificates: Q2's jets are produced once (`StepsQ2`, 4.1 s) and reused by three rows. The reduced rows C and
  M are produced by `row_C`/`row_M` and consumed as jets by `row_N`.

**Lake build loop of the whole pressure tree** (`build_loop.txt`):

- Project-cold (`.lake/build` removed, Mathlib cached; 5,240 jobs): 84 s elapsed, 159 s user, largest process
  2.76 GB.
- No change: 2.5 s. `check.sh` on the warm tree: 49 s.
- A comment added to the shared Q2 data rebuilds only that module (4.9 s): its olean is unchanged, so this is
  not a realistic data edit.
- A real content change there (one new definition) rebuilds every dependent certificate in 42.8 s, with
  critical path `JetQ2` → `CertN` (15 s) → `RowN` (20 s).
- Symbolic modules: `DiskTerminal` 5.5 s, 1.29 GB; `DiskReducedIncrement` 1.7 s. Incremental rebuilds take
  1.2–1.9 s with no change, 3.0 s for a leaf edit and 8.7 s for a shared-file edit.

## 4. For ORCH: isolated export and replay (inbox 00:31)

Declarations of the real pilot, from smallest to largest:

| declaration | module (import) | replay measured here | suggested budget per kernel |
|---|---|---|---|
| `QS.RowLift.sum_C` | `QS.Lib.RowLiftRowC` | 0.3–3 s, ≤ 0.14 GB | 2 min, 2 GB |
| `QS.RowLift.row_C` | `QS.Lib.RowLiftRowC` | 2.5–9 s, ≤ 0.29 GB | 2 min, 2 GB |
| `QS.RowLift.row_M` | `QS.Lib.RowLiftRowM` | 6–18 s, ≤ 1.1 GB | 5 min, 4 GB |
| `QS.RowLift.sum_N` | `QS.Lib.RowLiftRowN` | 12–37 s, ≤ 2.3 GB | 5 min, 6 GB |
| `QS.RowLift.row_N` | `QS.Lib.RowLiftRowN` | 20–42 s, ≤ 3.8 GB | 10 min, 8 GB |
| `QS.Cert.checkSum_sound`, `QS.Cert.checkDeriv_sound_supp`, `QS.RowLift.derivStep` | `QS.Lib.RowLiftSound` | 2–6 s, ≤ 0.08 GB | 2 min, 2 GB |
| `QS.DiskTerminal.{variation_curl, terminal_projection, riccati_forced, increments_two … _five}`, `QS.DiskTerminal.reducedM_second_pair` | `QS.Lib.DiskReducedIncrement` (imports `DiskTerminal`) | 1–5 s, ≤ 0.16 GB | 2 min, 2 GB |

- The budgets are about five times the slowest measurement, plus headroom for the observed spread between
  nodes. They are not measured limits.
- Export with `lake env leanexport <module> -- <decl>`. The runner's `[sw]` note goes to stdout and must be
  filtered out of the `.ndjson`.

## 5. Advice for scaling

1. Keep certificate data behind named kernel theorems (`sum_N`) and state the meaning in a separate theorem.
   For row N the bridge costs 0.3 s against 22 s for the table, both in Lean and in replay.
2. Before splitting a sum, look at cancellation. Splitting summands without it only moves the full merge to the
   final theorem.
3. Use a support-restricted derivation soundness (`checkDeriv_sound_supp`) for truncated jet chains. The global
   hypothesis `δ (x j) = 0` of the ported version cannot hold at a chain's top variable.
4. Low-bit linting is cheap, but here it showed no runtime effect. Measure before changing an encoding.
5. Memory of independent replay is the binding constraint here: con-ron reaches 3.77 GB on a 23 s row. Budget
   replay per kernel, not per Lake build.
6. State symbolic row lemmas once for general degree and clear denominators. Put numeral derivatives in a
   `no_index` simp lemma (`deriv_ofNat`). Library definitions need `@[expose]`.

## 6. Proposals and observations

- No frozen statement was assigned, so I propose no changes. `DiskRing` (derivations `D`, `dx`, `dy`) is a
  candidate for the plan's "commutative differential-algebra interpretation".
- Next step toward the input link: port `cartesian.raw()` as a Lean recurrence over `DiskRing`-valued
  polynomials, whose Cartesian coefficients produce the raw rows symbolically. Then make the generator emit
  a decomposition, proved in Lean, of each raw row into that output. The draft in
  `swarm/M190/draft_DiskRecurrence.lean.txt` is a starting point only.
- `Model` is the place where the input link should attach. A Lean producer of the raw rows would prove that
  its Taylor or jet model satisfies `Model`, and that `jet_Q2_0`, `jet_C32_0`, `jet_Q3_0` and `jet_C43_0` are
  its rows.
- **Environment:** until 00:47 this lane had no project Python, and the permission mode refused a Lean-side
  generator. After ORCH's fix everything ran. `lean4lean` does not match the toolchain's olean header.

## Files

- `lean-pressure/gen/rowlift_cert.py`
- `lean-pressure/QS/Lib/{DiskTerminal, DiskReducedIncrement, CertPoly, CertCheck, CertSum, CertUnit,
  CertDeriv, RowLiftSound}.lean`
- generated `lean-pressure/QS/Lib/RowLift{Base, Rates, Jet*, Cert*, Steps*, Row*}.lean`
- `lean-pressure/QS/Tests/RowLiftControls.lean`
- lane scripts `swarm/M190/crosscheck.py` (Lean data against X152 transfer.py) and `swarm/M190/ring_probe.py`
  (the `ring` baseline)

Measurement inputs and logs are in `swarm/M190/measure/`. The scratch `.lean` files there run from
`lean-pressure/scratch/`.
