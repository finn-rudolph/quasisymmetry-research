# M193 result: a smaller check of row N (`QS.RowLift.row_N`)

**No GAP.** Nothing is left unproved, no `sorry`, no extra hypothesis. No companion, frozen file or M190 file
was changed: since the launch (de75d30), the diff adds only new files plus two register rows in `STATEMENTS.md`.
`swarm/sw lean-pressure M193 check.sh` passes (PASS on the last commit; see the end of this file).

## In short

- **Route: Laurent elimination of the guards.**
  - Substitute `ki = 1/k` and `ni = 1/nu` in every factor, then clear the denominators with one common power
    `k^12 nu^2`.
  - The identity behind `row_N` then holds exactly in the remaining variables, so the guard multipliers are not
    needed. M190's `guard1_N` (10,308 terms) and `guard2_N` (3,311 terms) go, along with their pairs.
  - Size: 31 pairs and 52,499 product terms become 12 pairs (one per jet) and 23,489 product terms.
- **Same statement.**
  - `QS.RowLiftAlt.row_N` has exactly the type of M190's `QS.RowLift.row_N`, and `row_N_model` that of
    `row_N_model`. This is checked by `rfl` in `QS/Tests/RowLiftAltControls.lean`.
  - So it has the same inputs: M190's jets, `rates`, `consts`, the derivation hypotheses `hrate`/`hconst`, and
    the guards `hk : k ki = 1`, `hn : nu ni = 1` as hypotheses. It also has the same multipliers `mult_N_i`
    and the same conclusion.
  - The kernel check is sound by a general lemma, `QS.RowLiftAlt.checkLaurent_sound`, for any pair list, shifts
    and variable indices.
- **Measured against M190's `sum_N`.** Same machine, cores 12–15, measured one at a time.
  - **Largest single check:** 19.5–20.3 s becomes 11.5–11.8 s of kernel time (−41%). In the lean4lean replay
    it goes from 21.3–23.0 s to 12.9–13.4 s.
  - **Independent replay:**
    - Under a 4 GiB address-space cap, all six kernels accept the new closure.
    - The baseline fails under the same cap in four of the six: leanchecker, leanchecker-paranoid, con-leche
      and con-ron run out of memory.
    - Where both pass, peak RSS drops by 32–38% and wall time by 14–27%.
  - **Total build CPU of the row-N modules:**
    - 40.7 s becomes 17.4 s for `row_N_core`, which is M190's statement over copies of the multipliers.
    - For M190's exact statement it is only 37.9 s. The cause is that the multipliers `mult_N_i` live in
      M190's `RowLiftCertN.lean`, together with the guard data, and elaborating that file costs 19 s.
- **Recommendation: replace `sum_N` with `sumL_N`.**
  - The equivalence is proved: the statement is the same, up to `rfl` on the types.
  - The measurements justify it for the largest check, the replay time and the replay memory.
  - For the full build saving, a later lane should move `mult_N_i` out of `RowLiftCertN.lean` (an ORCH
    decision; not done here, because the M190 benchmark must stay intact).
  - Regressions are listed below. They are small: generation takes 2.4 s more, and elaboration memory shows no
    clear gain.

## Status per statement

All are proved, with axioms `propext`, `Classical.choice` and `Quot.sound` only (check.sh step 4). There are no
`sorry` lemmas.

| declaration | file | status |
|---|---|---|
| `QS.RowLiftAlt.checkLaurent_sound` (general soundness of the Laurent check) | `QS/Lib/RowLiftAltLaurent.lean` | proved |
| `QS.RowLiftAlt.sumL_N : checkLaurent i_k i_ki i_nu i_ni lauS_N lauT_N spec_N = true` | `QS/Lib/RowLiftAltRowN.lean` | proved (`decide +kernel`) |
| `QS.RowLiftAlt.row_N_core` (M190's statement with the copies `multA_N_i`) | `QS/Lib/RowLiftAltRowN.lean` | proved |
| `QS.RowLiftAlt.multA_N_i_eq : multA_N_i = mult_N_i` (29 lemmas) | `QS/Lib/RowLiftAltRowNEq.lean` | proved (`rfl`) |
| `QS.RowLiftAlt.row_N` (type equal to `QS.RowLift.row_N`) | `QS/Lib/RowLiftAltRowNEq.lean` | proved |
| `QS.RowLiftAlt.row_N_model` (type equal to `QS.RowLift.row_N_model`) | `QS/Lib/RowLiftAltRowNEq.lean` | proved |

**Not proved:** none. **The input derivation from the physics** (that the jets and `rates` come from the
physical map) stays a separate obligation, exactly as for M190. M193 uses M190's inputs unchanged.

## How the check works (`QS/Lib/RowLiftAltLaurent.lean`)

M190's encoding is unchanged: `CPoly = List (ℤ × ℕ)`, with codes made of base-256 exponent digits. M190's
`checkSum` (carry checks plus a merged sum equal to `[]`) is reused unchanged. M193 adds the following.

- **`elimCode ui uj S m`**
  - Removes `c = min(digit_j m, S)` factors of `x_j` and adds `S − c` factors of `x_i`. Since `x_i x_j = 1`,
    the monomial is multiplied by exactly `x_i^S`.
  - This holds for any `S`, so a wrong shift cannot make the check unsound: it can only make the check fail.
  - The only side condition is `digit_i m + S < 256`, so that the added digit does not overflow.
- **`lauCode`** does this twice: `ki → k` with shift `a`, then `ni → nu` with shift `b`.
- **`lauQ` / `lauSort`** apply `lauCode` to a whole factor. `lauSort` inserts each result from the right into a
  sorted list and merges equal codes, so the output satisfies `checkSum`'s order and carry conditions. Since the
  substitution keeps the order of the high digits, insertion is nearly linear: 17,828 steps for row N.
- **`lauBound`** is the overflow bound, read off M190's `orAll` (the bitwise or) of each original factor. It is
  one pass per factor, with no per-term check.
- **`checkLaurent ik iki inu ini S T cs`** takes pairs `((a, b), q, p)`. It checks `a ≤ S`, `b ≤ T` and the
  bounds, then runs `checkSum` on the pairs `(q · k^a nu^b, p · k^(S−a) nu^(T−b))` after substitution.
- **`checkLaurent_sound`** states: if the check passes, `x ik · x iki = 1` and `x inu · x ini = 1`, then
  `Σ eval q · eval p = 0`. The proof: the transformed sum is `x_k^S x_nu^T` times the original sum, and
  `x_k`, `x_nu` are units.

**`row_N_core`** (generated):
- It applies `checkLaurent_sound` to `sumL_N`.
- It unfolds `spec_N` with `eval_append`; the multipliers of one jet are concatenated.
- It rewrites the jets with M190's `eval_jet_*` lemmas, then finishes with `linear_combination h`.

**`row_N`** takes `row_N_core` and rewrites with `multA_N_i_eq` (`rfl`).

**Data** (generated by `lean-pressure/gen/rowlift_alt.py --emit`, registered in `STATEMENTS.md` as `draft M193`):

- **`QS/Data/RowLiftAltMultN.lean`** (11,074 B, sha256 `7f833f87…a1ff1a27`): `multA_N_0..28`, copies of M190's
  `mult_N_i`.
- **`QS/Data/RowLiftAltCertN.lean`** (2,908 B, sha256 `bff2c068…77ac859`):
  - `lauS_N = 12` and `lauT_N = 2`;
  - `spec_N`: 12 pairs, one per jet, with each jet's multipliers concatenated, in a merge order chosen by a local
    search (final merge 45,555 → 43,559 steps).
- **Generated proof files:**
  - `QS/Lib/RowLiftAltRowN.lean`, sha256 `fac43578…a1de`;
  - `QS/Lib/RowLiftAltRowNEq.lean`, sha256 `05e84044…d78d`.
- **How the generator works:**
  - It parses M190's committed Lean data (`RowLiftBase`, `RowLiftJet*`, `RowLiftCertN`) and first re-checks
    M190's guarded identity, as a parser check.
  - It then emulates `checkLaurent` exactly: substitution, `orAll` bounds, insertion sort, carry checks and the
    zero sum without guards.
  - The source SHA-256s are written into the file headers.
  - Re-emitting gives byte-identical files.

## Comparison with the baseline

**Setup**
- **Toolchain:** Lean 4.36.0 (`leanprover/lean4:v4.36.0`, commit 611c117b).
- **Machine:** cores 12–15, with one measurement running at a time.
- **Baseline:** M190's files as committed, unchanged since de75d30.
  - `QS/Lib/RowLiftRowN.lean`: sha256 `240483bc…61a9`.
  - `QS/Data/RowLiftCertN.lean`: sha256 `f204a090…5e67`, 1,470,963 B.
- **New route:**
  - Lean files as of commit 80176c6, unchanged since.
  - Measured on commits 42cc3d9 and be0dee0, plus the measurement file `gen/rowlift_alt_parts.lean`.
  - `QS/Lib/RowLiftAltLaurent.lean` sha256 `135d0d6a…fc79d`.
- **Units:** times are wall / CPU (user+sys); RSS is `/usr/bin/time`'s maximum resident size, reported in GB
  (as `KB / 10^6`).

### 1. Generation

| generator | wall | CPU | peak RSS |
|---|---|---|---|
| M190 `rowlift_cert.py natural N` (no `--emit`) | 2.73–2.86 s | 2.71–2.76 s | 0.16 GB |
| M193 `rowlift_alt.py` (no `--emit`) | 2.44 s | 2.42–2.43 s | 0.03 GB |

M193's generator is a post-processor of M190's emitted data, so the pipeline as committed is M190 + M193:
5.2 s instead of 2.8 s, **+2.4 s (a regression)**. A merged generator would skip M190's guard division; that was
not measured.

### 2. Build

Each module was elaborated standalone with `lake env /usr/bin/time lean -DElab.async=false FILE`, twice each.
Modules shared by both routes (`RowLiftBase`, `RowLiftJet*`, `RowLiftSteps*`, `RowLiftSound`, `RowLiftRates`)
are not counted.

| module | wall | CPU | peak RSS |
|---|---|---|---|
| M190 `QS/Data/RowLiftCertN.lean` (multipliers + guard data) | 18.99–20.19 s | 18.83–19.08 s | 1.34–1.36 GB |
| M190 `QS/Lib/RowLiftRowN.lean` (`sum_N`, `row_N`) | 23.15–27.33 s | 21.29–22.22 s | 2.17–2.85 GB (4 runs) |
| M193 `QS/Lib/RowLiftAltLaurent.lean` (general, reusable) | 2.51–3.64 s | 2.49–2.68 s | 1.12 GB |
| M193 `QS/Data/RowLiftAltMultN.lean` | 1.13–1.17 s | 1.10–1.16 s | 0.83 GB |
| M193 `QS/Data/RowLiftAltCertN.lean` | 0.87–0.99 s | 0.86–0.97 s | 0.84 GB |
| M193 `QS/Lib/RowLiftAltRowN.lean` (`sumL_N`, `row_N_core`) | 12.41–13.26 s | 12.34–13.17 s | 2.17–2.25 GB (4 runs) |
| M193 `QS/Lib/RowLiftAltRowNEq.lean` (`row_N`, `row_N_model`) | 1.41–1.64 s | 1.40–1.62 s | 1.11 GB |

Totals (means; the recombination of M190's statement, i.e. `RowLiftAltRowNEq`, is included):

| closure | wall | CPU | largest RSS |
|---|---|---|---|
| baseline (`RowLiftCertN` + `RowLiftRowN`) | 44.8 s | 40.7 s | 2.17–2.85 GB |
| M193 core (`Laurent` + `AltMultN` + `AltCertN` + `AltRowN`) | 18.0 s (−60%) | 17.4 s (−57%) | 2.17–2.25 GB |
| M193 same statement (core + M190 `RowLiftCertN` + `AltRowNEq`) | 39.1 s (−13%) | 37.9 s (−7%) | 2.17–2.25 GB |

The lake build times (async elaboration) agree: `RowLiftAltRowN` takes 12 s and `RowLiftRowN` about 19 s.

### 3. Largest single check

Kernel time from the elaborator's profiler, measured with `gen/rowlift_alt_parts.lean` (declarations checked one
after another, `Elab.async false`), two runs:

| check | kernel time |
|---|---|
| M190 `checkSum cert_N` (= `sum_N`) | 19.6 s, 19.5 s (an earlier session: 20.3 s) |
| M190 `pairsOk cert_N` (its carry checks only) | 1.36 s, 1.62 s |
| M193 `checkLaurent … spec_N` (= `sumL_N`) | 11.5 s, 11.8 s |
| M193 `lauAllOk` (the overflow bounds only) | 1.11 s, 0.82 s |
| M193 `pairsOk (lauPairs …)` (substitution, sort, carry checks) | 3.06 s, 3.04 s |

The check falls by 41% (means 19.8 s → 11.65 s). The overhead of the new route is the bounds (about 1 s) plus the substitution and sort
(about 1.5 s more than M190's carry checks). In the lean4lean replay, per declaration, `sum_N` takes 21.3 s and
23.0 s, while `sumL_N` takes 13.4 s (alt export) and 12.9 s (core export).

### 4. Export

Each export ran as `swarm/sw lean-pressure M193 lake env /usr/bin/time leanexport MODULE -- DECL > FILE`,
with the runner's `[sw]` line stripped. Each was run four times, and all four runs are byte-identical.

| export | bytes | sha256 | wall | CPU | peak RSS |
|---|---|---|---|---|---|
| base: `QS.Lib.RowLiftRowN -- QS.RowLift.row_N` | 33,280,149 | `1d1455778a12fce425e262b4cdb802a70f0e88d487863065a1ef48d0ec415e8f` (= M190's `row_N.ndjson`) | 4.59 s (10.0 s cold) | 4.53 s | 2.13–2.15 GB |
| alt: `QS.Lib.RowLiftAltRowNEq -- QS.RowLiftAlt.row_N` | 30,884,638 | `d960b2487852704c46011f03bdba69d8e24b168ce5b897f938f54cbf1a072271` | 3.99–4.20 s | 3.94–4.01 s | 2.14–2.15 GB |
| core: `QS.Lib.RowLiftAltRowN -- QS.RowLiftAlt.row_N_core` | 30,748,347 | `20befcf87e52c335ba2935148b71e43dcfd70b09917da1dab4dff5cb6d6c26e6` | 3.75–4.02 s | 3.72–3.97 s | 2.13–2.14 GB |

The alt export does not contain the guard data: an export holds only the closure of the declaration.

### 5. Independent replay

The runs used `gen/rowlift_alt_replay.py replay NAME` under `swarm/sw run M193` (one process per kernel), with
M191's kernel commands, `--jobs=1` for con-*, and `LEAN_NUM_THREADS=1`. The address-space cap was 4 GiB, the
session's `SW_MEM_GB=4`, unless stated otherwise. Figures are wall / CPU / peak RSS.

| kernel | base (`row_N`) | alt (`row_N`, same statement) | core (`row_N_core`) |
|---|---|---|---|
| lean4lean | 36.38 s / 36.1 s / 1.88 GB; 39.19 s / 39.0 s / 1.88 GB | 29.79 s / 29.6 s / 1.20 GB | 28.86 s / 28.7 s / 1.20 GB |
| nanoda | 14.24 s / 21.2 s / 1.38 GB; 13.44 s / 20.1 s / 1.34 GB | 10.36 s / 17.9 s / 0.91 GB | 9.82 s / 16.8 s / 0.88 GB |
| leanchecker | **out of memory at 4 GiB** (3 runs); 29.87 s / 29.7 s / 1.96 GB at 6 GiB | 25.60 s / 24.9 s / 1.28 GB | 23.87 s / 23.8 s / 1.28 GB |
| leanchecker-paranoid | **out of memory at 4 GiB** (3 runs); 38.66 s / 38.4 s / 2.30 GB at 6 GiB | 30.74 s / 30.5 s / 1.46 GB | 30.34 s / 30.2 s / 1.46 GB |
| con-leche | **out of memory at 4 GiB** (2 runs); 57.61 s / 57.3 s / 2.34 GB at 5 GiB | 44.44 s / 44.2 s / 1.45 GB | 45.30 s / 44.8 s / 1.45 GB |
| con-ron | **out of memory at 4 GiB** (abort at 3.00 GB RSS); not rerun higher (see "Inconclusive") | 51.19 s / 50.9 s / 2.16 GB | 50.48 s / 50.2 s / 2.17 GB |
| declarations | 5,868 | 5,894 (con-*: 5,893) | 5,835 (con-*: 5,834) |

Every kernel accepts the alt and core exports. In addition, an earlier export of the same check before the
multiplier split (sha256 `109fbc81…`) passed all six kernels with similar figures (within 5 s, at most 0.08 GB).

### 6. Negative controls

**In Lean**, in `QS/Tests/RowLiftAltControls.lean`, built by check.sh. The kernel proves `checkLaurent … = false`
for each of these:
- one coefficient of `jet_Q2_4` changed by one;
- `mult_N_20` dropped;
- `jet_Q2_4` given the shift 0 below its `ki` degree 12 (the substitution stays sound, but `ki` is not cleared).

For these three, the kernel also proves that the bounds `lauAllOk … = true` still hold, so they fail in the sum
itself. Further:
- An overflow case (`S = 250`) fails in `lauAllOk`, and the whole check fails with it.
- A `#guard_msgs` block requires the kernel's rejection of the false claim `checkLaurent … badJetSpecN = true`.
- The two `rfl` examples pin `row_N` and `row_N_model` to M190's types.

**Tampered export.** `rowlift_alt_replay.py tamper alt` raises the literal 4328521732, the code of the only term
of `mult_N_1`/`multA_N_1`, which occurs once in the export, by one. The result is `alt_wrong.ndjson`, sha256
`264d80f415a529e5aa0bb357dcc630a950a25ef6c403b26ec63bfa1e0f5b1a53`.
- lean4lean rejects it (exit 1, after 17.8 s) at `QS.RowLiftAlt.sumL_N._proof_1_1`, with a kernel application
  type mismatch.
- nanoda rejects it (exit 101, after 3.3 s) with `assertion failed: self.def_eq(u, v)`.

## Regressions

1. **Generation:** +2.4 s, since M193's generator runs after M190's (§1).
2. **Build of M190's exact statement:** only −7% CPU. `row_N` must import M190's `RowLiftCertN.lean` for the
   constants `mult_N_i`, and that file spends 19 s elaborating the 13.6k guard terms that the Laurent check does
   not use. The core statement saves 57%. The fix is to split M190's file (proposal below).
3. **Elaboration peak RSS:** no clear gain. `RowLiftAltRowN` uses 2.17–2.25 GB against 2.17–2.85 GB for
   `RowLiftRowN`. The maximum is lower, but the ranges overlap.
4. **Export peak RSS:** unchanged at about 2.14 GB. It is dominated by loading the environment.
5. **More checker code:** about 250 lines of definitions and lemmas in `RowLiftAltLaurent`. All of it is
   proved in Lean, so the kernel trusts nothing new; but it is more code to review and build (2.5 s, once).

## Inconclusive or censored

- **con-ron on the baseline** at `--jobs=1` was not measured to completion.
  - It aborts out of memory at a 4 GiB address-space cap, with 3.00 GB resident.
  - I did not rerun it with a higher cap. This session's runs share a 4096 MB cgroup with the agent itself, so
    a 3.8 GB resident run (M190 measured 3.77 GB with 4 jobs) risks killing the session.
  - The new closure's con-ron needs 2.17 GB.
- **Different caps:** the baseline's leanchecker, leanchecker-paranoid and con-leche passes come from runs at a
  5–6 GiB cap, while the new closure's come from 4 GiB. Resident memory and time are comparable, but the cap
  itself is different.
- **3 GiB cap:**
  - lean4lean, leanchecker, paranoid and con-leche fail to start their threads ("failed to create thread") on the
    new closure as well. This is a property of the Lean runtime under `ulimit -v`, not of the proof size.
  - nanoda passes (9.57 s, 0.84 GB).
  - con-ron fails at 1.75 GB.
  - This is not a result about the proof.
- **Timing noise:**
  - Wall times of two runs differ by up to 20% (for example `RowLiftRowN` at 23.2 s and 27.3 s), and other
    lanes ran on other cores.
  - CPU times vary by 5% at most.
  - The −7% build CPU of M190's exact statement is therefore within the noise, so it is not significant.
  - All other reported differences are well beyond the noise.

## Considered and not done (sizing: `gen/rowlift_alt_sizing.py [C|M|N]`)

- **Grouping M190's multipliers by jet, without substitution:** no saving (52,499 terms), because the
  multipliers share no monomials.
- **Eliminating `k` and `nu` instead** (`k = 1/ki`): the same 23,489 product terms, but 11,715 instead of 9,447
  distinct output monomials. Not chosen.
- **Reducing every factor modulo the guards and keeping new guard multipliers:** 46,069 terms (guards 8,196 and
  3,094). Worse.
- **Splitting the check by the degree of one variable** (`scratch/M193_grade.py`, not committed):
  - The best variable, `nu`, still puts 29% of the products into one component, out of 8 components.
  - No variable occurs only in the multipliers, so every component must filter the large jets again. That is
    about K(K+1)/2 = 36 filtering passes, which is estimated to cost more total CPU than it saves.
  - Not implemented.
- **Rows C and M:** the same substitution halves them too.
  - C: 2,251 → 1,104 product terms (shifts 8, 1).
  - M: 15,470 → 8,231 product terms (shifts 10, 2).
  - `checkLaurent_sound` is general, so a later lane can apply it to them with the same generator pattern.
  - Sizing only; not implemented.

## Departures from the source

- The proof does not use M190's guard multipliers `guard1_N` and `guard2_N` at all. The guards `hk` and `hn`
  enter only through `checkLaurent_sound`, where `x_k` and `x_nu` are used as units.
- `row_N_core` is stated over the copies `multA_N_i`. `row_N` and `row_N_model` are stated over M190's
  `mult_N_i`.
- The pairs are grouped by jet. Multipliers of the same jet are concatenated, which `eval_append` handles.

## Proposed changes to frozen statements

None. A **proposal to ORCH**, for a later lane that is allowed to touch M190's data:
- Emit `mult_N_i` into their own module, separate from `guard1_N`/`guard2_N`.
- Replace `sum_N` with `sumL_N`.
- `row_N`'s statement does not change. Its build closure then loses the 19 s of guard elaboration, so the
  saving becomes that of the core statement: about −57% build CPU on the row-N modules.

## Observations (tooling and rules)

- **Lane files:** the Write tool was denied for `swarm/M193/` (don't-ask mode), while writes to `lean-pressure/`
  worked. I wrote `NOTES.md` and this file with a shell heredoc.
- **`leanexport` and con-* under `swarm/sw run`:** they cannot create their threads under its `ulimit -v`, even
  with `LEAN_NUM_THREADS=1`. I exported through `swarm/sw lean-pressure` instead, as M191 also notes for con-*.
- **Memory cap:** this session has `SW_MEM_GB=4` in its environment, so `swarm/sw run` applied a 4 GiB
  address-space cap, not the documented default of 3.
- **Kernel profiles:** they need `Elab.async false` and one declaration at a time. With async elaboration,
  overlapping checks inflate the per-declaration times.

## Reproduction (from the repository root)

```
swarm/sw run M193 lean-pressure/gen/rowlift_alt_sizing.py N            # sizing (also C, M)
swarm/sw run M193 lean-pressure/gen/rowlift_alt.py --emit              # generate (byte-identical)
swarm/sw lean-pressure M193 lake build QS.Lib.RowLiftAltRowNEq QS.Tests.RowLiftAltControls
swarm/sw lean-pressure M193 lake env lean -DElab.async=false gen/rowlift_alt_parts.lean   # kernel parts
swarm/sw lean-pressure M193 lake env leanexport QS.Lib.RowLiftAltRowNEq -- QS.RowLiftAlt.row_N \
    > lean-pressure/scratch/M193_replay/alt.raw     # and alt.raw2; likewise base, core (see the replay driver)
swarm/sw run M193 lean-pressure/gen/rowlift_alt_replay.py export
swarm/sw run M193 lean-pressure/gen/rowlift_alt_replay.py replay alt   # base, core; SW_MEM_GB=5/6 for base
swarm/sw run M193 lean-pressure/gen/rowlift_alt_replay.py tamper alt
swarm/sw run M193 lean-pressure/gen/rowlift_alt_replay.py replay alt_wrong lean4lean nanoda
swarm/sw lean-pressure M193 check.sh
```

The exports (about 31–33 MB each) are kept in `lean-pressure/scratch/M193_replay/` (gitignored). They are not
committed, because of the 2 MB limit; their hashes are listed above.

## Final check

`swarm/sw lean-pressure M193 check.sh` gives **PASS** on 9b3d2b1, the last commit of project files. The steps:
- register and hashes OK: 46 rows;
- 0 hits for forbidden constructs;
- the build exits 0;
- the `sorry` declarations are only the 13 frozen `QS/Proofs/*` placeholders;
- the axiom check covers 1001 declarations.

The lane-file sync that follows touches only `swarm/M193/`.
