# M279 result (second session): the bench answer and route (a)'s bridge in Lean

**No GAP found.**

The cluster request `bench` settles the price of the direct bridge (route (a)).
- 19's step-5 terminal on X312's pivot-substituted regular data (probe P5) takes **442 s and 62 GiB**.
- 23's own generic terminal with the same fingerprint (G5) takes **2,557 s and 238 GiB** on the same node.
- So route (a) is 5.8× faster and needs a quarter of the memory.
- Cancelling A·A⁻¹ (variant R) does not pay: R5 takes 615 s and 71 GiB.

Route (a)'s bridge is now proved in Lean as far as the terminals:
- 19's recursion, in 23's tables with X312's pivot values as leaves, represents 19's shapes 2–5.
- It also represents the step-4 and step-5 terminals (`terminal5Rg_ok`).
- Its 17 table literals occur verbatim in the benchmarked probe file P5, so bench prices exactly these tables.

`Pivots` (18 identities) is an explicit hypothesis of those theorems. **13 of its 18 fields are now proved** from
19's frozen `CompatibleOn` (c₀₃ = 0), 23's own pivot solves and n = ω. `terminal5_bridge` assembles them: its
hypotheses are exactly 23's lower solves (which 23's `lower_results` derives), `CompatibleOn` and five open fields.
- 23's solves also force X312's V = 0, so `Rg` covers the whole regular full-speed case under 23's hypotheses.
- Still missing:
  - e₀₄, e₂₂, e₄₀ and pp₂ (with the derived c₄). X312's pp₂ value differs from 23's as a function, so these
    need 23's lower tests as hypotheses;
  - the kernel read-off of H and L₈₃ from the step-5 terminal.

The arithmetic after the bridge was finished in the first session (`result_1.md`): the full-speed, half-speed and
26C chains are all kernel-checked. No `sorry` anywhere, and no frozen statement was changed. `bench-e` (33858883,
still queued) no longer decides anything (below). I end normally, not PAUSED.

## The bench answer

Source: `swarm/M279/cluster_out/bench/summary.tsv` (sha256 `b4c87c99…e623c862`) and the Slurm log
`bench_33835186.txt` (sha256 `087695dd…31adab3912`). Neither file is committed (INBOX 16:39;
`swarm/M279/.gitignore`). Job 33835186: rc 0, 1 h 08, one node with 8 cores, all 23 tasks ok. Wall time is in seconds
and includes imports; memory is Lake's maxrss.

| step | P (pivot-substituted) | R (P, A·A⁻¹ cancelled) | G (23's generic data, same fingerprint) |
|---|---|---|---|
| 2 | 64.7 s (59 s of it import), 1.5 GiB | 12.3 s, 1.6 GiB | 12.0 s, 1.6 GiB |
| 3 | 12.8 s, 2.3 GiB | 12.9 s, 2.4 GiB | 17.2 s, 3.1 GiB |
| 4 | **52.4 s, 8.8 GiB** | 61.3 s, 9.1 GiB | 164.5 s, 21.7 GiB |
| 5 | **441.8 s (kernel 433), 62.4 GiB** | 614.7 s (607), 70.6 GiB | 2,557.0 s (2,540), 237.7 GiB |

- **Calibration** (same job):
  - 23's `FullLowerJets` takes 187.8 s / 21.9 GiB, against 249 s in M273's table.
  - `FullRaw` takes 20.0 s against 29.5 s, and `FullPivots` 12.2 s against 8.0 s.
  - So the node is about 0.7× M273's time on the big modules.
  - In those units G5 corresponds to about 3,400 s, which is at least the 2,994 s of 23's `FullFifth`. The
    fingerprint therefore forces as much work as `FullFifth` does, and P5 is a fair proxy for a regular `FullFifth`.
- **The first-round modules** on the cluster (wall s / GiB):

  | module | wall s | GiB |
  |---|---:|---:|
  | `Data.ProjectedFullEval` | 22.3 | 1.9 |
  | `Data.ProjectedHalfEval` | 42.9 | 2.4 |
  | `Data.ProjectedFullCert` | 7.6 | 1.0 |
  | `Data.ProjectedHalfCert` | 7.1 | 0.8 |
  | `Proofs.ProjectedFullCert` | 4.5 | — |
  | `Proofs.ProjectedHalfCert` | 5.5 | — |
  | `Lib.ProjectedCheck` (import) | 60.2 | — |

  The axioms task was ok. The local numbers in `result_1.md` hold.
- **The step-4 wall is gone.** P4 needs 8.8 GiB, which explains why it was killed at 2.8 GB locally.
- **What bench decides:**
  - Route (a) is a worthwhile interim saving at full speed.
  - R does not pay, so the tables keep A and A⁻¹ apart.
  - `bench-e` was to show whether erasing the upper inputs (g₅ⱼ, j₄, I₆, pp₄) pays on top of R. Since R is slower
    than P at steps 4 and 5, and E3 was at most a little below R3 locally, it no longer changes the decision. It
    would only refine a variant that was not chosen.
  - It needs no further action. If it finishes, its numbers belong in M279's record as a footnote.
  - P5 prices X312's branch V = 0 (j₂ = ω(1 − 2AI²)/4). Under 23's hypotheses that is the only branch (open
    item 2), so no second price is needed.

## Statements

Every root below is proved with no `sorry`. `#print axioms` gives `propext, Classical.choice, Quot.sound`
(`swarm/M279/checks/M279AxiomsChain.lean`). The kernel checks alone (`contract`, `hcheck`, …) use only `propext`.

### New in this session: route (a)'s bridge (`QS.Quartic.Ellipse.Bridge`)

| statement | status | file |
|---|---|---|
| `RIns`, `RInsOk x J d R`: 23's conic input (`input 1 n`, `fifth 1`) with its profile-constant leaves replaced by arbitrary tables. `RInsOk` says each leaf represents its constant at every degree (b_ij for 2 ≤ i+j ≤ 5, n, j₂, j₄, I₂, I₄, pp, pp₂, c₄ = 2j₂I₂ − pp₂, j₂/n²) | definitions | `QS/Proofs/ProjectedBridge.lean` |
| `inputR_ok`: `ConicInput d J 1 A w l₀` and `RInsOk` ⇒ `InsOk (vars d A w) J d n (inputR R n)` for 1 ≤ n ≤ 4, i.e. the substituted input represents 19's inputs | proved | same |
| `fifthR_ok`: the same for 23's degree-five input (`fifth`), n = 5 | proved | same |
| `twoR_ok` … `fiveR_ok`: the substituted recursion represents `Pressure.shape d m`, m = 2…5 (23's generic `step_ok`) | proved | same |
| `terminal4R_ok`, `terminal5R_ok`: it represents 19's terminal `Pressure.terminal d (Pressure.shape d m) m`, m = 4, 5, which are the tables the probes P4 and P5 force | proved | same |
| `Rg`, `Pivots d A w J`: X312's regular full-speed pivot values as tables `cstO N P` in 23's chart. These are the 11 strength pivots, j₂, I₄, pp, pp₂ and the derived c₄, j₂/n², with c₀₃ = 0, on branch U = V = 0. `Pivots` is 18 identities: 17 of the form N·(constant) = P(chart variables), and c₀₃ = 0 | definitions (generated) | `QS/Data/ProjectedBridgeInputs.lean` (sha `2a89e2ba…`), `gen/projected_bridge_inputs.py` |
| `Rg_ok`: `ConicInput` and `Pivots` ⇒ `RInsOk (vars d A w) J d Rg` | proved | `QS/Proofs/ProjectedBridgeRg.lean` |
| `c03_of_compatible`, `zero_pivots`: 19's `CompatibleOn` ⇒ c₀₃ = 0, and with 23's solves `solveb11`, `solvec21`, `solvee13`, `solvee31` = 0 at `Raw.base d A w` ⇒ the `Pivots` fields c₀₃, b₁₁, c₂₁, e₁₃, e₃₁ | proved | `QS/Proofs/ProjectedBridgePivots.lean` |
| `pp_of_solve`, `b20_of_solve`, `b02_of_solve`, `c30_of_solve`, `c12_of_solve`, `I4_of_solve` (A, ω ≠ 0), `j2_of_solve`: 23's solves ⇒ the `Pivots` fields pp, b₂₀, b₀₂, c₃₀, c₁₂, I₄, j₂, in exactly the form `Pivots` states them | proved | same |
| `pre_of_j2`: `ConicInput`, ω ≠ 0 and the j₂ field ⇒ the derived field j₂/n² | proved | same |
| **`terminal5_bridge`**: `ConicInput d J 1 A w l₀`, 19's `CompatibleOn`, 23's eleven lower solves at `Raw.base d A w` (all derived in 23's `lower_results`) and the five open fields e₄₀, e₂₂, e₀₄, pp₂, c₄ ⇒ the step-5 terminal of 19's recursion on X312's pivot values represents 19's (`terminalO 5 (fifthR Rg) (fiveR Rg) 5`) | proved | same |
| `terminal4Rg_ok`, `terminal5Rg_ok`: `ConicInput` and `Pivots` ⇒ `Rep (vars d A w) J m (Pressure.terminal d (Pressure.shape d m) m) (terminalO m … Rg … m)`, m = 4, 5 | proved | same |

- The 17 table literals of `ProjectedBridgeInputs` occur verbatim in `swarm/M279/cluster/probes/M279Probe5.lean`.
  The cluster ran exactly that file: sha256 `936dd635…56992160` in `tasks.txt` and in `results/P5.json`. So the
  bench numbers are the kernel price of these tables.
- Build (cached Lake, workstation): `ProjectedBridge` 4.8–7.1 s, `Data.ProjectedBridgeInputs` 7.0 s,
  `ProjectedBridgeRg` 1.6 s, `ProjectedBridgePivots` 19–20 s. No warnings.

### From the first session (unchanged; details in `result_1.md`)

| statement | status | file |
|---|---|---|
| `FullChain.regular_L_excluded`, `regular_contraction_excluded`, `Lreg_eq_contraction` (full-speed L from F, D, J, L, or from the 47-slot 19π contraction) | proved | `QS/Proofs/ProjectedFullChain.lean` |
| `FullPole.regular_tests_excluded` (19's tests F, D, H, L₈₃ with the fourth pole restored ⇒ False, in X313's order of deletions), `H_rel` (H = −8ω²I²J/3), `L_rel` (L₈₃ = L + q·J) | proved | `QS/Proofs/ProjectedFullPole.lean` |
| `HalfChain.half_B_excluded`, `half_contraction_excluded`, `Breg_eq_contraction` | proved | `QS/Proofs/ProjectedHalfChain.lean` |
| `ThirdChain.third_excluded` (26C) | proved | `QS/Proofs/ProjectedThirdChain.lean` |
| X313's four integer certificates; `Step.sound`; `checkProducts_sound` | proved | `ProjectedFullCert`, `ProjectedHalfCert`, `QS/Lib/ProjectedStep`, `QS/Lib/ProjectedCheck` |

### Open (stated as hypotheses or not yet formalized)

1. **The last five `Pivots` fields.** The other thirteen are proved (table above). Their hypotheses are 19's
   `CompatibleOn` and 23's solves at `Raw.base d A ω`, which 23's `QuarticRigidityFullSummary.lower_results`
   derives from `ConicInput` and `Lower`. Two of its steps, `hsolvee13` and `hsolvee31`, are internal `have`s
   there rather than fields of `Results`.
   - **e₀₄, e₂₂, e₄₀, pp₂ are open.** X312's pp₂ value (`ppp2`, 38 terms) is not 23's solved pp₂ (`solvepp2`)
     as a function of (A, ω, I):
     - X312's value has degree 6 in ω and 23's degree 4;
     - the ω⁶ coefficient of X312's value is (2/A)(9A² − 7)(A² − 1)(2AI₂² − 1), computed by hand from the decoded
       tables (`checks/decode_solves.py`).
     - So these fields cannot follow from 23's solves alone. Presumably the values agree on the zero set of the
       lower tests (X312 pivots step 4 after its r₃ residue; 23 has `testQ4a`, `testQ4b`, `testC42`), and the
       fields need those tests as hypotheses.
     - A numeric check, `checks/pp2_vs_23.py`, stopped on a type error at its first run. I fixed it, but the
       rerun was denied, so it has never run.
     - The likely source is 23's own `Results` structure. Besides the solves used above, it carries
       `hsolvee04`, `hsolvee22`, `hsolvee40`, `hsolvepp2` and the lower tests `htestQ4a`, `htestQ4b`,
       `htestC42`.
     - So the five open fields should follow from `Results` alone, but with polynomial multipliers. A generator
       would find those (ideal membership modulo A·A⁻¹ = ω·ω⁻¹ = 1) and emit one `checkSum` per field, as 23's
       `solve*_check`.
     - Estimate: half a day.
   - **c₄** follows from j₂ and pp₂, so it waits for pp₂. j₂/n² is done (`pre_of_j2`).
2. **The V branches: settled for 23F.**
   - X312's C₃₂ pivot gives j₂ = n(1 − 2AI²)/4 − V (`regular.py`, `complete3`), and its Q₃ pivot forces U = 0.
   - 23's solves give 4j₂ = ω(1 − 2AI₂²) (`j2_of_solve`), i.e. V = 0.
   - On X312's other branch, j₂ = 0, they give 2AI₂² = 1 and hence V = 0 again.
   - So under 23's hypotheses only `Rg`'s branch occurs, and no second table set is needed. X313's chain covers
     both branches anyway (`regular_tests_excluded`).
3. **The read-off.** The missing link is that the Q₅, C₅₂, C₅₃ jets of the step-5 terminal are X313's H = Q₅[−4]
   and L₈₃ after the chart change.
   - 23 does this for its own data with `finalCheck` (`QuarticRigidityFullFifth`, `q_direct`, `c_direct`).
   - Route (a) needs the same checks on `terminalO 5 (fifthR Rg) (fiveR Rg) 5`, with jets generated from X312.
   - Then one conversion `Step` from 23's chart (k, z, A, ω, n⁻¹, I₂) to (A, ω, I), of `ProjectedFullConvert`'s size.
   - The kernel price is P5's plus the checks, about 450–500 s and 62 GiB. It can only run on the cluster.
   - F, D (and J) do not need step 5. They are lower jets, which 23's kept `FullLowerJets`/`FullRaw` already supply.
   - Estimate: one day, plus a cluster run.

No step resisted for an hour, so there are no named `sorry` lemmas. Items 1 and 3 are open because of time.
Item 3 is also blocked by memory (62 GiB against my 3 GB), and item 1's remaining hypotheses are not yet known
exactly. A named `sorry` with a guessed statement would be worse than an explicit hypothesis, so the open fields
stay explicit hypotheses of `Pivots` (and of `terminal5_bridge`).

**Why I stopped at 17:35 rather than 18:34.** Each remaining item clearly needs more than the hour left.
- Item 1's five fields need polynomial multipliers against 23's tests. Finding them is an ideal-membership
  computation with a generator, then one kernel certificate per field. The hand method used for the other
  thirteen fails here because the values differ as functions. My numeric probe of that difference could not be
  rerun (denied).
- Item 3 needs about 62 GiB, so it can only run on the cluster.
- The half-speed probe would not get a cluster answer before the deadline.

## What a full port needs and costs (updated)

1. **23F, full-speed L.**
   - Route (a), measured:
     - Keep 23's lower part: `FullLowerJets` + `FullRaw` + `FullPivots`, about 220 s on the bench node.
     - Replace `FullFifth` + `FullCert` (3,002 s / 237 GB in M273) by the substituted step 5 with its read-off,
       about 450–500 s and 62 GiB.
     - Add the conversion, certificate, chain and pole modules: about 15–20 s, all under 2 GB (`result_1.md`).
       The 19π evaluator (`ProjectedFullEval`, 22 s) is then not needed, since route (a) reads L₈₃ off the
       recursion.
     - Total: about 700 s and 62 GiB peak on the bench node. 23's full-speed chain is about 2,800 s there (the
       220 s lower part plus G5's 2,557 s; 3,363 s in M273's table) and 237 GB.
     - Lean work left: items 1 and 3 above, about a day and a half plus one cluster run. The representation
       theorems (the hardest part of route (a) in my first estimate) and 13 of the 18 pivot fields are now done.
   - Route (b), X313's plan: unchanged from `result_1.md`. It proves the 19π adjoint identity beside 19, which is
     one to two weeks of Lean. Only (b) removes the general level-six computation. X313 REVIEW: "An adapter using
     19 still imports general P6", and route (a) is such an adapter.
   - Recommendation:
     - Route (a) is now affordable and nearly formalized. Take it as the interim port of 23F: it cuts 23F's
       ending by about 2,100 s (G5 − P5 on the bench node) and 175 GiB of peak memory.
     - Keep (b) as the target if 19's general P6 is to go.
     - The two share everything after the tests (`FullPole`, `FullConvert`, `FullCert`, `FullChain`).
2. **B, 23H (half speed).**
   - The evaluator chain is measured (about 60 s in all).
   - No half-speed probe was built, so route (a) has no price at half speed. A probe needs Regular(2)'s sixteen
     pivots including U, a small extension of `probe_gen.py`.
   - Given the full-speed ratio, a half-speed P5 is expected well below `HalfY5`'s 1,014 s / 92 GB. That is an
     extrapolation, not a measurement.
3. **H.** Done (`FullPole`). With route (a), H is a jet of the same terminal as L₈₃.
4. **26C.** Done (`ProjectedThirdChain`). Its bridge runs through 25's cubic data, not 23's.
5. **Clock and cubic changes (24′, 25E, 25C, 26′).** Not prototyped. They are restructurings of statements, not
   kernel computations (`result_1.md` item 5).
6. **Retyping of 25.** Static estimate unchanged (`result_1.md` item 6). One field changes, `ClockCurve.Curve.rows :
   TaylorRowsThrough d s 4`, which has about two dozen direct users. The cost is one rebuild of what remains of 25.

## Route departures

- **Route (a) is not X313's route.**
  - X313 wants 19π proved beside 19 (route (b)).
  - Route (a) runs 19's own recursion on regular data. It still imports 19's general level-six machinery,
    23's `step_ok` and `rep_terminal`.
  - It is the "temporary adapter" of X313 REVIEW item 1, made concrete and priced.
- **The source tables are 23's, leaf for leaf.**
  - Only the leaves change, and their soundness proofs are 23's.
  - One deviation: `RInsOk.b` asks for the strength leaves up to i + j = 5. The fifth-level ones are the generic
    atoms in `Rg`, proved by 23's `b_value`.
- The first session's departures are unchanged (`result_1.md`): A > 1 and ω ≠ 0 only; P at half speed as given;
  Q₂[−1] = 0 at 26C.

## Proposed changes to frozen statements

None.

## Observations

- **23's representation layer is already generic in the leaves.** Every soundness lemma of 23's sources goes
  through with a leaf `Rep` in place of a `val` identity. `step_ok` and `rep_terminal` take any `InsOk` input. So
  the "bridge from 19's rows" reduces to identities between constants (`Pivots`) and needs no new recursion
  theory. The bridge is about 430 lines (`ProjectedBridge`, `ProjectedBridgeRg`) and builds in under 15 s.
- **23 and X312 agree on the lower pivots, exactly.** Eleven of X312's pivot values, through I₄ and c₃₀, are
  linear consequences of 23's own solves (four of them with 19's c₀₃ = 0). Each takes a constant-coefficient `linear_combination` (for I₄, plus
  A·A⁻¹ = ω·ω⁻¹ = 1). This extends the first session's step-3 validation (`checks/M279Val3.lean`) from rows to
  constants. At step 4 (pp₂, e₄ⱼ) they part: X312's values are not 23's as functions, and only agree on a
  subvariety (open item 1).
- **Regular data pay off from step 4 on.**
  - At step 3, substitution only reorders the work: P3 12.8 s against G3 17.2 s.
  - At step 4: P4 52 s against G4 165 s.
  - At step 5: P5 442 s against G5 2,557 s.
  - Memory falls with it (8.8 against 21.7 GiB, then 62 against 238 GiB). The pivots kill the generic lower
    constants before they multiply through the cubic and quartic tables.
- **Cancelling A·A⁻¹ inside the recursion (R) costs more than it saves** at steps 4 and 5 (+17 % and +39 %).
  Presumably the extra `redCode` pass on every product outweighs the smaller tables; I did not profile it.
- **Literal hashing (`lean/README.md`, M173): a hypothesis, not tested.**
  - 23's chart packs variable i at 256ⁱ for i up to 50. Every monomial free of the first eight variables (k, k⁻¹,
    ω, ω⁻¹, n⁻¹, A, z, I₆) therefore has zero low 64 bits.
  - The README warns that such literals make kernel reduction quadratic.
  - This may account for part of G5's and P5's cost. A variable order with the frequently varying variables in
    the low slots could be timed on P4 (52 s), which is cheap.
  - `ProjectedBridgeInputs` keeps 23's encoding on purpose, so that the bench numbers apply. It fails the README's
    `lint64` criterion by construction, as 23's own tables do.
- **`Pivots` has two derived fields** (c₄, j₂/n²). They follow from j₂, pp₂ and n = ω (j₂/n² is proved,
  `pre_of_j2`). I kept them as table leaves to match the probe's tables exactly. A port either proves them, or
  rebuilds c₄ and j₂/n² as table products (`mulO`). The second option changes the tables and needs a re-timing.

## Proof checks (lean-pressure/README)

- Cached Lake builds on the workstation, no clean build, as directed: `QS.Proofs.ProjectedBridge`,
  `QS.Data.ProjectedBridgeInputs`, `QS.Proofs.ProjectedBridgeRg`, `QS.Proofs.ProjectedBridgePivots` (20 s). All
  succeed with no warnings.
  - The last one imports 23's `QS.Data.QuarticRigidityFullPivots`.
  - This worktree's cache had only the old `QS/Proofs/` copies of 23's full-speed modules, from 14 Dec. Lake
    therefore built `QS.Data.QuarticRigidityFullRaw` (18 s) and `QS.Data.QuarticRigidityFullPivots` (3.6 s) here,
    both unchanged.
  - I did not import `QuarticRigidityFullSummary`. That would have built `FullLowerJets`, which needs 22 GiB.
  - The first-session modules are unchanged since `a9ebfd8`.
  - The only first-session warnings are the two known unused simp arguments in `ProjectedHalfCert`.
- `#print axioms` on all roots, old and new (`checks/M279AxiomsChain.lean`, run with `lake env lean`): standard
  axioms only.
- Revision: branch M279. Lean sources last changed at `cabacb1`. Later commits touch `swarm/M279/` only.
- STATEMENTS.md: a `draft M279` row for `QS/Data/ProjectedBridgeInputs.lean` with its command and sha256.
- Named obligations: none in Lean. The open items are listed above.

## Unfinished and pending

- **bench-e** (33858883) is still queued and no longer needed for the decision (see above). If it runs, E5 against
  R5 and P5 is a footnote.
- **No new cluster request.** The read-off (open item 3) is the natural next request: one module of about
  450–500 s and 62 GiB, built like `QuarticRigidityFullFifth`. I did not register it because its jets and finalCheck
  scales are not generated yet. Registering a request whose Lean file has not built at a small step would waste a
  node.
- Not pursued, with an estimate each:
  - open items 1 and 3 (about a day and a half plus one cluster run);
  - a half-speed probe (1 h);
  - a variable-order experiment on P4 for literal hashing (1 h plus a short cluster run);
  - the census of 25 with per-module seconds (30 min; the script's write was denied in the first session).
