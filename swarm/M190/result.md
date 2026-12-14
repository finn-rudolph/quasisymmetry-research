# M190 result · Pilot G: finite pressure identities and certificate performance

**No mathematical GAP found.** Every entry I checked in X162/disk §3, X162/terminal.py and X152/REVIEW
("Equations and pilot") holds as stated.

**BLOCKED: the certificate replay on actual row data was not done.** This sandboxed worktree has no project
Python: `.venv` and `swarm/.state/claude-python` are both missing, so `swarm/sw run` fails with
`.venv/bin/python: No such file or directory`. The permission mode also denied writing and running a
Lean-side generator (`gen/RowGen.lean`, `lake env lean --run`), and later denied edits to a computable
recurrence module in `QS/Lib`. So I produced **no packed certificate data**. The kernel replay of X151's
reduced rows C, M and N, the checker-versus-`ring` comparison on a large identity, the block-size study and
the low-64-bit inspection all remain undone. The exact follow-up is in §6.

Everything below is in `lean-pressure/` at the last commit of this lane. `swarm/sw lean-pressure M190 check.sh`
passes. The only `sorry`s are the seven pre-existing frozen `X.proof` stubs of other lanes; none comes from
this lane.

## 1. What is proved (all complete; axioms only `propext`, `Quot.sound`, `Classical.choice`)

The setting is `QS/Lib/DiskTerminal.lean`, `structure DiskRing A`. Here `A` is any commutative ring with three
`Derivation ℤ A A`: `D` (arclength) and `dx`, `dy` (disk coordinates). The coordinates `x`, `y` satisfy
`dx x = dy y = 1`, `dx y = dy x = 0` and `D x = D y = 0`. Profile and frame quantities are elements killed by
`dx` and `dy` (`IsAxial`). The model is free: polynomials over a differential ring of smooth functions of
arclength, Taylor coefficients, formal series. Coefficients are never extracted. Each result is an explicit
expansion `Σ eᵢ xᵐ⁻¹⁻ⁱ yⁱ`, which identifies the coefficients in any model with independent monomials.
Velocity follows terminal.py: `(D + nR)X + (k X_T − τ X_L, τ X_N, −k X_N)` on the plateau `ω = n`.

| declaration | content | source |
|---|---|---|
| `euler_projection` | for homogeneous `(P_x, P_y)` of degree `m`: `(m+1)E_θ − R E = q(∂_x P_y − ∂_y P_x)` | disk.md (4), left |
| `riccati_curl` | the curl of the pairing of `X₁ = (x/k, k(σx+y), 0)` is `2τ + k²Dσ + n(k⁻² + k²(1+σ²))` | disk.md §3; terminal.py `first` |
| `riccati_forced` | Riccati ⇒ `Dk = k(p−x)`, `Dx = x² + n²(1−K⁻²) + 2nY/K` | disk.md (3) |
| `variation_curl` | **all** `m = j+2 ≥ 2`: `varCurl = m k((Df + (2nσ − L)f)xᵐ⁻¹ − (m−1)n f xᵐ⁻² y) + R h` (free coefficient, pivot `−m(m−1)nk`) | disk.md display after (4); terminal.py `covariant_variation` |
| `terminal_projection` | for `h` homogeneous of degree `m−1`, the actual variation covector is homogeneous of degree `m`, so `(m+1)E_θ − R E = q · varCurl` | disk.md (4), both equalities |
| `solve_increment` | all `m`: if `f` solves the `xᵐ⁻²y` coefficient, then `(m−1)n e₀ = (m−1)nρ₀ + Dρ₁ − 2pρ₁`, i.e. `ΔQ_m = (m−1)nδ₀ + Dδ₁ − 2pδ₁` | disk.md §3 |
| `increments_two` … `increments_five` | the four table lines, all phases: transport `(D+nR)h = 0`, the curl expansion and the `Q` row (cleared of `m+1`); `C_{mi} = eᵢ/(m+1)` read off the expansion | disk.md §3 table; terminal.py `test` |
| `reducedM_second_pair` (`QS/Lib/DiskReducedIncrement.lean`) | with X151's multipliers `MC₀`, `MC₁` (`row_lifts.txt`), the second-pair change of the reduced row `M` computed from the actual curl equals X152 REVIEW's `δM = 2cP + 2dxp/n − 8dY/K + 7dn/K² − 2dI₂/K + 2dn` | X151 row_lifts, X152 REVIEW "Equations and pilot" |

`reducedM_second_pair` is the nontrivial reduced-row replay I could do without generated data. It ties three
independent sources together: the X162 curl computation, proved here from first principles; X151's
differential subtraction; and the X152 referee's formula. It is guarded by `k·ki = 1` and `n·ni = 1`.

Also ported, unchanged except imports, with source path and revision in each docstring:
`QS/Lib/Cert{Poly,Check,Sum,Unit,Deriv}.lean`. These are the sum and derivation checker of `lean/` with
`checkSum_sound` and `checkDeriv_sound`. `CertUnit` holds only the four unit-code lemmas from
`lean/QS/Lib/CertTable.lean` that `CertDeriv` needs; the vacuum-specific table check was not ported. The
closure is Mathlib only. No concrete certificate uses them yet.

## 2. Route compared with the source

- terminal.py checks each `m` separately with sympy. Here the free coefficient and the solve hold for all `m`
  in one lemma each, and the table follows by reuse.
- terminal.py omits the axis tangent `(0,0,1)` of the velocity. That is harmless because neither `X₁` nor the
  variation has a tangential component. I do the same, and the definitions show it.
- The rows are stated cleared of `m+1`, so the library works in any commutative ring, for example smooth
  functions, with no division. Only `reducedM_second_pair` uses a field of characteristic zero.

## 3. Measurements (standalone Lean elaboration and kernel checking, not independent replay)

Workstation i9-13900H. Runner `swarm/sw lean-pressure M190`: cores 12–15, cgroup cap 4096 MB, Mathlib oleans
warm. Each command was run twice; both values are given. Timing command:
`swarm/sw lean-pressure M190 lake env /usr/bin/time -f "elapsed %e s user %U s sys %S s maxrss %M KB" lean <file>`.

| input (final revisions) | elapsed | user | peak RSS |
|---|---|---|---|
| `QS/Lib/DiskTerminal.lean` (13 theorems, general `m`, table) | 5.45 / 5.55 s | 12.7 s | 1.29 GB |
| `QS/Lib/DiskReducedIncrement.lean` | 1.81 / 1.70 s | 1.3 s | 1.16 GB |
| `QS/Lib/CertPoly`, `CertCheck`, `CertSum`, `CertUnit`, `CertDeriv` | 0.9, 1.0, 1.4, 1.1, 2.0 s | ≤ 3.1 s | ≤ 1.19 GB |
| import-only control `measure/M190_base.lean` (imports `DiskTerminal`, `#print axioms`) | 1.27 / 1.14 / 1.20 s | 0.7 s | 1.12 GB |
| m=5 expansion **reusing** `variation_curl` (`measure/M190_reuse.lean`) | 2.03 / 1.98 s | 1.6 s | 1.15 GB |
| same identity **produced inline** from the definitions (`measure/M190_direct.lean`) | 3.14 / 3.06 s | 2.7 s | 1.15 GB |
| `swarm/sw lean-pressure M190 check.sh` (whole pressure tree, axiom audit included; 00:47 run) | 20.8 s | — | 3.27 GB |

- **Profile of the final `DiskTerminal`** (`lean -Dprofiler=true -Dprofiler.threshold=100`): import 0.85 s.
  The `simp` expansions take 0.71 s (`riccati_curl`), 1.21 s (`variation_curl`) and 0.81 s + 0.65 s (the
  homogeneity of `varPx` and `varPy` in `terminal_projection`). Table rows take at most 0.40 s per `simp`,
  and every `ring` call is at most 0.34 s. Theorems elaborate in parallel (user is about 2.3 × elapsed).
  The linter reports a few unused `simp` arguments; these are harmless and were left alone.
- **Producing versus reusing an intermediate:** above the import baseline, the m=5 row costs 0.85 s when it
  reuses the general lemma and 1.9 s when the variation is expanded inline. Producing the general lemma once
  costs about 1.2 s. Reuse pays from the second row on.
- **Incremental Lake rebuilds** (`swarm/sw lean-pressure M190 lake build QS.Lib.DiskReducedIncrement`): no
  change 1.2–1.9 s; one comment line in the leaf module 3.0 s; one comment line in the shared
  `DiskTerminal` 8.7 s (rebuilds both). Both probe lines were reverted.
- **Deliberately wrong certificate:** `measure/M190_wrong.lean` flips the sign of `9d` in `ΔQ₄`. It fails with
  `ring failed` in 1.3 s. The positive control `measure/M190_right.lean`, identical except for the sign,
  compiles in 1.3 s. The first version of the wrong file failed for a missing import. I fixed that, so the
  failure is now due to the flipped sign.
- **Largest unsplit check:** `DiskTerminal.lean` as a whole (5.5 s, 1.29 GB). Nothing here comes near the
  profiling triggers of the plan (5–10 min, 8–12 GiB).
- **Not measured:** kernel `decide +kernel` cost on real certificate data, certificate sizes, block sizes
  64/256/1024, and independent replay. No data and no replay tools were available. `lean4checker`,
  comparator and `comparator.json` are absent from the pressure project and the path.

## 4. For ORCH (inbox 00:31): declarations for isolated export and replay

Real pilot declarations, smallest first:
`QS.DiskTerminal.solve_increment`, `QS.DiskTerminal.euler_projection`, `QS.DiskTerminal.riccati_forced`,
`QS.DiskTerminal.variation_curl`, `QS.DiskTerminal.terminal_projection`, `QS.DiskTerminal.increments_five`
(the largest table row), `QS.DiskTerminal.reducedM_second_pair` (the interface with X151's multipliers).
Generic checker soundness, with no data yet: `QS.Cert.checkSum_sound`, `QS.Cert.checkDeriv_sound`.

- Imports: `QS.Lib.DiskTerminal` (public `Mathlib.RingTheory.Derivation.Basic`; private `Mathlib.Tactic.Ring`,
  `LinearCombination`, `FieldSimp`). `QS.Lib.DiskReducedIncrement` (adds `Mathlib.Algebra.Field.Basic`).
  `QS.Lib.CertDeriv` (Derivation, BigOperators).
- Suggested replay budget per kernel: 10 min and 4 GB per declaration. This is heuristic: ordinary
  elaboration of each whole module stays below 6 s and 1.3 GB, and the proof terms come from `simp`, `ring`
  and `linear_combination` on at most about 60 monomials.
- Keep these separate from Lake builds. None of them has been replayed.

## 5. Practical advice for scaling (from these runs)

1. State symbolic row lemmas once for general degree (`variation_curl`, `solve_increment`) and derive each row
   from them. This roughly halved the per-row cost here, and it keeps every table line a short consequence
   rather than a fresh expansion.
2. Use explicit derivations (`DiskRing`) rather than coordinates in `Fin n → ℝ`. `simp` with `Derivation.leibniz`
   plus `ring` handles the Cartesian algebra through degree five in under a second per lemma.
3. Clear denominators in statements, writing `(m+1)·row`, so the library applies to rings of smooth
   functions. Put numeral derivatives in a `no_index` simp lemma (`deriv_ofNat`); without it `D 2` survives `simp`.
4. Library definitions need `@[expose]`, or consumers cannot unfold `IsAxial` and `varCurl`.
5. Packed data: see §6 for the low-bit prediction before encoding.

## 6. Exact follow-up experiment (needs a lane with project Python, or ORCH)

Write a generator `lean-pressure/gen/rowlift_cert.py` and run it from the repository root with `swarm/sw run`:

1. Import `swarm/X162/cartesian.py`. Take `src = raw()` (top 4, plateau) and the recipes of `reduced(width=4)`
   from `swarm/X151/row_lifts.txt` and `drop43.txt`.
2. For R in {C, M, N}: base row `B` (C32, Q3, C43); lifts `(mᵢ, ℓᵢ, jᵢ, ±)`; target `T` = cartesian's
   reduced row. Expected counts: 269, 881, 2392 (`swarm/X162/cartesian.txt`).
3. Jets without reduction: `U_{ℓ,0}` is the row, `U_{ℓ,j} = Σ_s ∂_s U_{ℓ,j−1} · rate_s`, with the rates of
   cartesian.py as CPoly components. Guard multipliers `g₁, g₂` come from
   `B ± Σ mᵢ U_{ℓᵢ,jᵢ} − T = g₁(k·ki − 1) + g₂(nu·ni − 1)`. Assert `red(·) = 0` first.
4. Scale to integers. Emit CPoly literals (`Int.ofNat (nat_lit …)`, chunks of 256) into
   `QS/Data/RowLift{C,M,N}.lean` with register rows `draft <ID>` and sha256.
5. In Lean, prove one theorem per jet, `checkDeriv 0 0 rates U_{ℓ,j−1} U_{ℓ,j} = true := by decide +kernel`,
   and one per row, `checkSum cert_R = true := by decide +kernel`. Then derive a semantic corollary: in any
   commutative ring with a derivation `δ`, where `δ(x_s)` is the rate, `δ` vanishes on the other variables
   and the two guards hold, the scaled identity `S·T = S·B ± Σ S·mᵢ·δ^{jᵢ}(row ℓᵢ)` holds. Use
   `checkSum_sound` and `checkDeriv_sound` with `B = 0`, since `mono x 0 = 1` and `dropVar 0 j = 0`.
6. Measure each theorem in its own file (elapsed, user, peak): stored jets checked by `checkDeriv` versus jets
   recomputed inside the sum check; sum blocks of 64, 256 and 1024 terms; and one sum entry perturbed by ±1,
   which must fail.
7. **Low 64 bits.** In cartesian.py's variable order, digits 0–1 are `u, v`, which are zero in every row
   monomial. Digits 2–7 are `k, ki, nu, ni, x, P0`, and after `red` no monomial contains both `k, ki` or both
   `nu, ni`. **Prediction (heuristic, unmeasured):** the low 64 bits of the codes of `N`'s jets take only a few
   hundred values for thousands of codes, which is the M173 pattern. Compare that order against a permutation
   placing `T0…T5, P1…P5` in digits 0–7, with the same target, and record time and peak for both.
8. Resources (heuristic): rows C and M fit the local 4 GB per process. For N and its order-4 jets of `Q`,
   request 1 node, 16 GB and 1 h for the Lake check, and the same again per independent kernel, at the checked
   revision.

`swarm/M190/draft_DiskRecurrence.lean.txt` is an **unbuilt, non-compiling** draft port of cartesian.py
(`data`, `raw`, `reduced`, and a `lowBits` statistic). It needs fixes for the `String` API of this toolchain,
and it is not evidence. It shows the structure a Lean producer of the rows would have, which the plan asks
for under "Mathematical producer and consumers". Whether such a producer may run inside `QS/Tests` is for
ORCH and the user to decide.

## 7. Noticed; proposals

- No frozen statement was assigned, so I propose no changes. For the later careful statement of 19, the
  `DiskRing` structure (derivations `D`, `dx`, `dy`; coordinates `x`, `y`) is a candidate for the plan's
  "commutative differential-algebra interpretation". A smooth-function model and the Taylor specialization
  still have to be built and proved, and are not part of this lane.
- The table's `C` entries need no solve. Only `Q_m` sees `Dδ₁` and `p`, by `solve_increment`.
- **Rules and environment:** proof lanes in this sandbox cannot run `swarm/sw run`, because no interpreter is
  visible. The brief's "generators in `gen/`" step is therefore impossible here. Either provide
  `swarm/.state/claude-python/venv` to the sandbox, or say in the brief that generation runs elsewhere.
  Permission denials in this session were inconsistent: the same Edit forms were allowed and then refused.

## Files

`lean-pressure/QS/Lib/DiskTerminal.lean`, `DiskReducedIncrement.lean`, `CertPoly.lean`, `CertCheck.lean`,
`CertSum.lean`, `CertUnit.lean`, `CertDeriv.lean`. The measurement inputs are copied in `swarm/M190/measure/`;
to rerun them, place them in `lean-pressure/scratch/`. `swarm/M190/draft_DiskRecurrence.lean.txt` is the
draft, not evidence.
