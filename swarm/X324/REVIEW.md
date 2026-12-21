# X324 · Referee review (21 Dec)

**Summary.** NL1a is ACCEPTED. The frozen right sides of 19π are correct. NL1b's reduction is sound
and complete down to the 17 base fields per speed. It is **not yet a complete Lean proof** of
`QS.ConicFifthSlots`.

1. **The frozen right sides are correct.** The three lists in `QS/Defs/ConicFifthValues.lean` equal the raw
   H, L, B of 19. I checked this symbolically in all constants, with an engine independent of the lane: the X313
   referee's `disk.py`. *Exact, ACCEPTED.*
2. **`of_base : BaseCheck → ConicFifthSlots` elaborates against the frozen statement itself.** The lane
   used a bundled copy of the statement. I replayed the lane from a `git archive` of HEAD, with the frozen
   modules compiled from `lean-pressure/QS`. A probe confirms that the proved `QS.ConicFifthSlots` is the
   constant declared in `QS.Statements.ConicFifthSlots`. Every regenerated file was reproduced byte for byte:
   the 30 tracked outputs (26 Python logs and tables, `ConicFifthValues.lean`, the three stencil files) and all
   73 generated scratch Lean files. Only the standard axioms are used. *ACCEPTED.*
   - Cost: 78 modules, 977 s of Lean in total, at most 53 s per module.
   - Every module ran under the 3 GB share.
3. **The reduction is not vacuous.** I checked all 34 fields of `Speed1.Base` and `Speed2.Base` against
   `disk.py`'s shapes and sources. All 34 are true on every compatible conic arc with its lower wave. As a
   negative control, removing any single atom breaks its field. So BaseCheck holds, with x the six fifth
   strengths, I₆, j₄, pp4 and the four quartic amplitudes. *Exact, ACCEPTED.*
4. **What remains for P19π is a Lean proof of BaseCheck.** BaseCheck is the lower tables with waves through
   shape 4, plus five source parts. The lane's attempt (LOWER.md, committed as `FifthVerified.lean` by the
   orchestrator) **does not elaborate**:
   - The degree-four stages `FifthStage14` and `FifthStage24` exceed the 3 GB share, for both speeds.
   - `FifthSourceJet.lean` has two proof errors.
   - So the `conic_fifth_slots` of `FifthVerified.lean` is not a proof.
   - This ended the lane's session. Its Lean runs ran inside its own 3 GB scope (`run-p123365-i20899444.scope`).
     The user journal at 07:50:51 reads "The kernel OOM killer killed some processes in this unit", while
     `FifthStage14` was elaborating. The scope ended with a 3G memory peak.

**Items 2 and 3 together prove the frozen 19π.** The kernel derives it from BaseCheck, and BaseCheck holds by
an exact, independent computation. Only the Lean proof of BaseCheck is missing. *ACCEPTED as mathematics.*

P5 is used nowhere: not in the chain, not in the base fields, not in my checks. The selection rule is not used
either. Only B₀₃ = 0 from `CompatibleOn` is used. Keeping P5 in the frozen statement is harmless.

## Verdicts

| # | Result (hypotheses, scope) | Grade | Evidence | Missing for next grade |
|---|---|---|---|---|
| 1 | **NL1a statement interface.** The D3 slot dictionary ([K^j] = p.coeff(10+j), [K^j b] = −q.coeff(10+j), η = −b), H, L (with **+4Aω q₁₀**), B, Π, 19π's hypotheses, the consumers and the placement in Defs. | ACCEPTED | Frozen as FAITHFUL ([X325 REVIEW](../X325/REVIEW.md)). My item 2 confirms the indices and signs symbolically. The frozen files are byte-identical to the 10d83f5 copy the lane used: [prepare_draft.txt](prepare_draft.txt), and my own `cmp` of six files. | — |
| 2 | **The frozen FifthValues H, L, B equal the raw projections of 19.** Lean's normalization, type 1 (H, L) and type 2 (B). All constants symbolic, B₀₃ = 0, no P5, no pivots. 388, 496 and 90 terms. | ACCEPTED, exact | [review/values_check.py](review/values_check.py), [log](review/values_check.txt), 4.5 s. It decodes the frozen Lean literal (sha256 6fee86a1…) and compares it with `disk.py`'s `raw()`. Before this, X325's independent check covered eight rational points (CLAIM level). | — |
| 3 | **NL1b §§1–6, the written proof.** Linearization at degree five (Lemmas 1–2), free solve 6Q = 4nc₀ + Dc₁ − 2p_D c₁ (Lemma 3), grades and K¹⁰ (Lemma 4), adjoint (§5), residual formulas (Lemma 5). On RegularOn and the conic, no P5. | ACCEPTED as the description of a kernel-checked argument. The text alone: accepted in outline. | I rederived Lemma 1 (t, N, L_i) and Lemma 3 (Δc₀, Δc₁, the boxed formula) by hand. Every step has a Lean counterpart that elaborated in my replay: `pre_linear`, `pre_curl`, `post_Q`, `Rep.expand`, `force_rep`, `transpose_H/L/B`, `part_euler4` … `part_curl4`. | — |
| 4 | **`QS.Fifth.of_base : BaseCheck → QS.ConicFifthSlots`**, together with `of_lower`, `of_tables`, `of_selected`, `of_products`, `of_forms` and `of_entries` (FifthTransfer … FifthBase). | ACCEPTED (scratch Lean, kernel) | [review/replay_shadow.sh](review/replay_shadow.sh), [log](review/replay_shadow.log), 08:02–08:21. Shims replace the bundle (see Reproduction). [review/logs/RefProbe.txt](review/logs/RefProbe.txt) proves the constant is the frozen one, standard axioms only. The code contains no `sorry`, `axiom` or `native_decide`. | Integration into `lean-pressure/QS/Data` (P19π). |
| 5 | **The 17 base fields per speed are true.** That is, `Speed{1,2}.Base d J ω y` holds on every nonempty preconnected regular J. Hypotheses: `CompatibleOn` (only B₀₃ = 0), `HasConicOn` a ∈ {1, 2} and `HasLowerWaveOn`. Here y = `extend` with x = (b₅₀…b₀₅, I₆, j₄, pp4, p₂, q₂, p₄, q₄), where (p₂, q₂, p₄, q₄) are the constants of `Wave.quartics`. | ACCEPTED, exact | [review/base_check.py](review/base_check.py), [log](review/base_check.txt), 6 s. It parses the generated Lean lists (`input_*`, `fac*`) and compares them, in the frame N = x/k, L = ky, with `disk.py`'s `shape[1..4]`, q·Sβ₃, SG₅, S₄, R(Sβ₄) and SJ₄. My reading of the source confirms that `disk.py`'s recursion and sources are Lean's PressureShape and PressureSources. The fields refer to the actual `QS.Pressure.shape`, `density`, `radial`, `longitudinal`, `angular`, `R` and `q`, not to copies; [review/logs/RefProbe3.txt](review/logs/RefProbe3.txt) lists the constants of `Base.mk`. | A Lean proof (item 6). |
| 6 | **The lower-input verifier** (LOWER.md: FifthStep, FifthStart, FifthNull, FifthSeed, FifthStage1–4, FifthBuild, FifthSourceJet, FifthAngles, FifthSrc*, FifthFromSources, **FifthVerified**). It is meant to prove BaseCheck from the Lean definitions. | **Rejected as a proof in its present state.** The method stands at CLAIM. | [replay_shadow2.log](review/replay_shadow2.log), [replay_shadow3.log](review/replay_shadow3.log), [diag14.txt](review/diag14.txt). Degrees 2 and 3 pass for both speeds (`advance2`, `advance3`, standard axioms). `FifthStage14` and `FifthStage24` are killed at the 3 GB cap. `FifthSourceJet` fails at 112:36 (`rewrite`) and at 236:42 (unsolved goals). So FifthAngles, FifthSrc*, FifthFromSources and FifthVerified cannot be built. | The degree-four stage on a larger node, or split (below). Fix FifthSourceJet. |
| 7 | **NL1a §4 chain interface.** Type 1: 3ω²F = Q₄[−1] − (A/2)Q₄[−2], and rawF = 6F, (rawD, Hreg, L83) ≡ (30D, 9H*, 360L*) mod F. Type 2: (rawQ, rawM, rawP, Breg) = (Q, 10M, 5P, 1440B*). | Accepted in outline | [chain_check](chain_check.txt) reproduced byte for byte. NL1a's Q₄ principal part, Q₄[−2] = −12ω²I²F/5 and Q₄[−1] = 3ω²(5 − 2AI²)F/5, is the assertion that `disk.py` proves in `remove(3)` with the same F. That gives the F identity independently. The M279 literal comparisons were reproduced, not rederived. | An independent recomputation of the M279 inputs (T2/T3 will need it anyway). |
| 8 | **§7, the specialized route with P5.** M279's evaluators plus a unit pole response ΔL/ρ = −qJ/14400 on shape 2. | CLAIM | [pole.py](pole.py) and [factors.py](factors.py) reproduced byte for byte. Not rederived. | Not needed now: item 4 makes it unnecessary. |
| 9 | **Upper-input erasure.** The fifth strength, I₆, j₄, pp4 and both quartic amplitudes cancel in H, L, B, while seven type-1 and two type-2 weighted f slots change. | ACCEPTED (exact) for the cancellation | `disk.py`'s `raw()` asserts the independence (item 2). The slotwise statement: [raw_contract.txt](raw_contract.txt), reproduced. | — |
| 10 | **Cost (NL1b §9).** | Measured here | The reduction chain: 78 modules, 977 s Lean, the largest 53 s (StencilL), 47 s (Block1C23, Match2J23), 41 s (Match1G). All ran under 3 GB. Python: 160 s. Degree-four stage: see "Important". | A cluster run of the degree-four stage. |

## Errors and overstatements

- **`FifthVerified.lean:7`** says "All table equalities are discharged internally, without adding hypotheses to the
  public theorem." That is false at HEAD: the module does not elaborate (verdict 6).
  - Correct statement: draft. It depends on `FifthStage14` and `FifthStage24` (over 3 GB) and on
    `FifthSourceJet` (two errors).
  - It was committed by the orchestrator (26601f8) and never built by the lane: there is no `verified_lean.txt`.
- **LOWER.md** presents "a local verifier of the lower inputs … to supply the fields of BaseCheck." Add that it is
  unfinished:
  - degree four does not fit in 3 GB;
  - the source jets do not compile.
- **NL1b §9, "All individual arithmetic and factor-to-slot modules elaborated under the workstation's 3 GB
  limit."** True for the chain up to `FifthBase`. False for the lower stage at degree four, which NL1b §8 and
  LOWER.md propose as the way to supply BaseCheck.
- **result.md and the LANES row: "FifthBase verifies `BaseCheck → ConicFifthSlots`".** Correct, but the lane proved
  it against a bundled copy of the X325 draft. It now also holds against the frozen module itself (verdict 4).
- **NL1b §9** cites `swarm/M330/m279/result.md`, which is not in git. It is not decisive evidence. Every other link
  in NL1a, NL1b, result, LOWER and NOTES is tracked; I checked by script.
- No mathematical error found in NL1a or NL1b §§1–6.

## Relation to the graph

R25's graph merge has not yet added X313's proposed node "Projected disk rows and certificates" (X313 REVIEW,
"Relation to the graph"). The following is new, and it sits beside that node and `b29712d1` (19). It contradicts
no fact.

**Proposed text, "19π in Lean's normalization" · ACCEPTED, exact (mathematics). Lean status: scratch reduction
ACCEPTED, base tables unformalized.**
- *Hypotheses.*
  - Let J be nonempty and preconnected, with `d.RegularOn J` and `d.CompatibleOn J`; only B₀₃ = 0 is used.
  - Assume `d.HasConicOn J a A ω l₀` with a ∈ {1, 2}, and `d.HasLowerWaveOn J a A ω U V`.
- *Claim.* For Lean's 19, as in `QS/Defs/PressureShape.lean` and `PressureRows.lean`:
  - Q d 5, C d 5 2 and C d 5 3 have representations K¹⁰F = p(K) + ηq(K) on J.
  - Their tested numbers are H = p₈(Q₅) and L = Q₅.p₁₀ − 2ωC₅₂.p₁₀ + (4/3)AωC₅₂.p₁₁ + 4AωC₅₃.q₁₀ +
    (8/3)(3A²+1)ωC₅₂.p₁₂ at a = 1, and B = C₅₂.p₁₂ − (5A²+1)C₅₂.p₁₄ at a = 2.
  - These equal the generated polynomials `QS.Pressure.FifthValues.H`, `.L`, `.B` in A, A⁻¹, ω, ω⁻¹, I₂, V, U,
    I₄, pp, pp2, j₂ and the strengths of degrees 2–4. They contain 388, 496 and 90 terms, at scales 270, 540
    and 60.
  - P5, P6, pivots and the selection rule are not needed. B₀₃ = 0 is needed (X325, one point per type).
- *Evidence.*
  - The frozen statement is `QS.ConicFifthSlots` (with P5 as an extra, unused hypothesis).
  - Exact symbolic agreement of the frozen literal with the independent `disk.py` (`swarm/X324/review/values_check.py`).
  - The kernel reduction `of_base` to 17 lower fields per speed (`swarm/X324/FifthBase.lean` and its closure,
    replayed against the frozen module).
  - The exact truth of those fields (`swarm/X324/review/base_check.py`).
- *Missing.* A Lean proof of the 17 fields per speed (P19π).

## Open questions

1. What does the degree-four lower stage (`advance4` with its four kernel checks, both speeds) cost in time and
   memory on a large node? Can splitting it, or changing the representation, bring it under 3–4 GB?
2. The lower tables in BaseCheck are unpivoted and generic. T2 and T3 need the pivoted values of the same
   quantities (NL1a §4). Can one table proof serve 19π, 23F and 23H, with the pivots applied afterwards as ring
   identities on the table entries?
3. 19π holds without P5 and without the selection rule. Does a P5-free 19π help elsewhere, for instance in a P4
   variant of 29′? The user's decision keeps P5, so this needs no action now.

## What it answers

- **The brief asked for NL1a and NL1b.**
  - NL1a fixed the statement. X325 drafted it, and it is frozen with no edit.
  - NL1b asked for a Lean-ready proof by route (b): a frame dictionary, the linearization, adjoint weights in
    Lean's normalization, factor identification, a Lean skeleton and a program check.
- **The lane delivered more than a skeleton.** It is a kernel-checked reduction of the frozen 19π to concrete
  lower tables, with every other step formal: linearization, free solve, K¹⁰ grading, adjoint, product filters,
  integer arithmetic, velocities and derivatives.
- **The premise holds.** The brief expected that route (b) is feasible and that the identity needs no P5; both are
  confirmed.
- **The brief's main open price remains open**: the lower jets with waves through shape 4, shared with T1–T3. The
  lane estimated a node of 128–256 GB. That is a heuristic based on wave-free sizes, and it would apply to 23's
  table style. In the lane's own sparse-certificate style:
  - degrees 2 and 3 cost seconds;
  - degree 4 exceeds 3 GB, by an unknown amount.
- **Nothing changes in the equilibrium classification**: 44 is proved, and this lane serves the shorter formal
  ending only.

## Tools and techniques

- **The signed k-grading** u = k⁴û, v = k²v̂ (NL1b §4). It proves that K¹⁰ suffices by monomial bounds, with no
  tail cancellation. It also gives a cheap support filter for selecting slots. It applies to any slot test on a
  conic, for instance to T1's 26C.
- **The `Atom`/`Cell` format.** Homogeneous parts are written as Σ zⁱ k^p b^e f(y) with integer polynomial
  factors. Kernel-checked zero tests (`zeroHom`, `checkProducts`) and generic step lemmas (`stepT`, `stepN`,
  `stepL`, `stepFinal`) go with it. At degree three it verifies a lower stage with waves in seconds under 2 GB.
  It is the natural candidate format for T1–T3's lower jets.
- **The transposed stencil as ring identities on arbitrary arrays** (FifthStencil*). It separates the weights from
  the data completely.

## Important

1. **Tell X333 (P19π) now.**
   - `FifthVerified.lean`'s `conic_fifth_slots` does not elaborate. Do not count 19π as proved in scratch.
   - What does elaborate against the frozen statement is the chain to `FifthBase`, plus `FifthPhases`. It takes
     about 16 min of Lean in total, under 3 GB per module. P19π can import it as is.
   - The remaining work is BaseCheck alone.
2. **The degree-four stage is the bottleneck.** My diagnosis is in [review/diag14.txt](review/diag14.txt). A
   watchdog stopped each run at 2.57 GiB RSS; the baseline with all imports loaded is 1.65 GiB.
   - Everything in `FifthStage14` before `advance4` elaborates in 3 s at 1.65 GiB, with the four kernel checks
     set to `sorry`.
   - Inside `advance4`, the step `have hF := ctx.of_T (X := withT d 4) … shortF4` alone passes the watchdog limit
     within 15 s. My unverified guess is that the elaborator unfolds a Boolean certificate through a defeq check.
   - Of the four kernel checks, `checkedE4` passes in 6 s at 2.13 GiB. `checkedG4`, `checkedJ4` and `checkedC4`
     each pass the limit within 10 s.
   - `FifthStage24` (type 2) is killed in the same way.
   - So degree four needs a larger memory share, or each check split per column or slot.
3. **Operational: this ended X324.**
   - Inside a lane's sandbox, `swarm/sw lean-pressure` finds no user bus. The Lean process then runs inside the
     agent's own capped scope ("SW_MEM_GB does not apply").
   - X324's `FifthStage14` drove its scope `run-p123365-i20899444.scope` to the 3 GB cap. The kernel OOM killer
     acted at 07:50:51 (user journal) and the lane's session ended.
   - X333 runs the same way with 4 GB, launched by `codex_lane.sh` with `MemoryMax=4G`. It should not elaborate
     `FifthStage14` or `FifthStage24` as generated, unless it uses a watchdog or a separate scope.
   - My own runs used a separate `sw-lean-X324-*` scope (oom-kill confined there).
4. `FifthSourceJet.lean` needs two fixes:
   - line 112, in `Valid.neg`: `← zero_sub` rewrites the `-η` in the atom value before the `-P`, so
     `part_sub` finds no match;
   - line 236: unsolved goals, not diagnosed.

## Next steps

- **P19π (X333).**
  - Integrate the chain to `FifthBase` into `QS/Data` and `QS/Proofs`, with the register rows.
  - Prove BaseCheck with the stage method. Split each degree-four check by disk index and by residual. `zeroHom` already loops over the disk
    indices (LOWER.md), so a split per index is natural. Then fix `FifthSourceJet`.
  - Measure the degree-four stage on a cluster node before choosing the split.
- **T1–T3.** Adopt the same `Cell` tables for the lower jets with waves, so that 19π, 23F and 23H share one table
  proof (open question 2).
- **The referee rule's check of the cluster result** applies when the degree-four stage is run there.

## Reproduction

From the repository root:

~~~sh
bash swarm/X324/review/setup_shadow.sh      # git archive of HEAD, symlinked olean tree, frozen modules compiled (≈1 min)
bash swarm/X324/review/replay_shadow.sh     # lane's replay_all against the frozen statement (19 min; log replay_shadow.log)
bash swarm/X324/review/replay_shadow2.sh    # lower stage (killed at FifthStage14; replay_shadow2.log)
bash swarm/X324/review/replay_shadow3.sh    # remaining modules independent of FifthStage14 (replay_shadow3.log)
swarm/sw run X324 -u swarm/X324/review/values_check.py
swarm/sw run X324 -u swarm/X324/review/base_check.py /tmp/claude-1000/s/540343430912/scratchpad/tree/swarm/X324/scratch
# probes: review/logs/RefProbe.lean (statement provenance) and RefProbe3.lean (constants of Base.mk), run with review/lean1.sh
python3 swarm/X324/review/diag14_make.py   # writes the Diag14* variants of the generated FifthStage14.lean
bash swarm/X324/review/diag14.sh Diag14cut506 Diag14advT Diag14advJT Diag14advHF Diag14kE4 Diag14kG4 Diag14kJ4 Diag14kC4
~~~

[diag14_make.py](review/diag14_make.py) makes the diagnostic variants from the generated `FifthStage14.lean`.
It replaces kernel checks by `sorry` or truncates the file; its docstring describes each variant.

The shims are [review/logs/ConicFifthValues.lean](review/logs/ConicFifthValues.lean) and
[review/logs/FifthDraft.lean](review/logs/FifthDraft.lean). Each module ran under the 3 GB scope on cores 4–5. Key
logs are in [review/logs/](review/logs/). Not committed, as the referee rule says.
