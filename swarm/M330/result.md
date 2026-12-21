# M330 result: the harvest of M279's arithmetic for X313's ending

**No GAP.** M279's arithmetic that does not depend on the route for 19π is now in `lean-pressure/`. It consists of
2 Lib modules, 9 data files, 4 proof modules and 6 generators, with register rows, a `CALCULATIONS.md` entry and
measurements. Every harvested theorem is proved: no `sorry` and standard axioms only. No frozen statement was changed
and no statement was added.

**Main efficiency change.** The chains of 23F and 23H no longer import the 19π evaluators.
- 23F's chain now takes about 20 s, against M279's 41 s.
- 23H's chain now takes about 15 s, against M279's 64 s.

**Second efficiency change: the checker and the data headers.** The evaluators are 18 % cheaper in CPU time:
28.5 → 23.3 s (full) and 58.4 → 48.1 s (half). Each change was measured by alternating A/B builds under the same
load, and the 18 % combines the two ([ab_runs.txt](ab_runs.txt)).
- `prodO` now puts the shorter operand outer in each product: −10 %, and 60–130 MB less peak.
- The generated data files switch the linters off: −11 to −12 %.

**What the chains assume about B₀₃** (for X328 and the frozen 26C, which leaves B₀₃ free): nothing.
- The Lean theorems are about polynomials in A, A⁻¹, ω, ω⁻¹, I (and V), and B₀₃ is not among their variables.
- The polynomials were generated at B₀₃ = 0 (X312's c₀₃ = 0). Rerun with c₀₃ a free symbol, they come out identical
  for all three chains (exact, internally checked, one engine).
- So the inputs of the final eliminations are free of B₀₃. The review claims the same from sample points ("B₀₃
  touches only pivots", `swarm/X325/review_batch1/REVIEW.md`, Important 1), and this confirms it symbolically for
  26C's four inputs. Details in Observations 1.
- Only the full-speed 19π evaluator depends on c₀₃: five of its slot values do, although their contraction L does not.

## Statements

This lane proves no frozen statement. Every harvested theorem is **proved**, with no `sorry` and no named lemma, and
`#print axioms` gives `propext, Classical.choice, Quot.sound` (the kernel checks alone: `propext`;
[axioms.txt](axioms.txt), [M330Axioms.lean](M330Axioms.lean)). The mathematics is M279's, ACCEPTED in
`swarm/M279/REVIEW.md` item 8 (copy in [m279/](m279/swarm/M279/REVIEW.md)).

| theorem | content | module |
|---|---|---|
| `QS.FullSpeed.regular_tests_excluded` | Assume 1 < A, ω ≠ 0 and V = 0 or 4V = ω(1 − 2AI²). Then F (r₃ residue), D = C₄₂[0], `Hreg` = 9H and `L83` = 360·L₈₃ (19's fifth-level tests with the fourth pole restored) do not all vanish at (A, A⁻¹, ω, ω⁻¹, I, V). | `QS/Proofs/FullSpeedTestChain.lean` |
| `QS.FullSpeed.regular_L_excluded` | The same with J (r₄ residue) and `Lreg` = 172800·L in place of H and L₈₃. | same |
| `QS.FullSpeed.H_rel`, `L_rel` | Hreg + 2ω²I²·rawJ = 0 and −Lreg + 480·L83 + qJ·rawJ = 0, i.e. H = −8ω²I²J/3 and L₈₃ = L + q·J | same |
| `QS.FullSpeed.no_zero0`, `no_zero1`, `rawF_I0` | X313's certificates full-0 and full-1; F ≠ 0 at I = 0 | same |
| `QS.HalfSpeed.half_B_excluded` | Assume 1 < A and ω ≠ 0. Then `Breg` = 1440·B, Q₃[0], 3ωC₄₂[0] − 2AQ₄[−1] and j₂Q₄[−1]\|_{V=0} do not all vanish. | `QS/Proofs/HalfSpeedTestChain.lean` |
| `QS.HalfSpeed.no_zeroH` | X313's certificate half | same |
| `QS.ThirdSpeed.third_excluded` | Assume 1 < A and ω ≠ 0. Then X313's `Third` inputs Q₂[−1], Q₃[−1], Q₄[−1] and Q₄[0] (26C) do not all vanish. | `QS/Proofs/ThirdSpeedExclusionChain.lean` |
| `QS.ThirdSpeed.no_zeroT` | X313's certificate third | same |
| `QS.ConicFifthSlots.Full.Lreg_eq_contraction`, `Half.Breg_eq_contraction` | `Lreg` (`Breg`) is the weighted sum of the 47 (58) slot values; each slot value is a checked sum of products of 264 (348) lower coefficients `fac i` (`check j`) | `QS/Proofs/ConicFifthSlotsEval.lean` |
| `QS.Products.checkProducts_sound`, `Step.sound`, `Step.sound_below`, `eval_liftP`, `eval_below`, `mono_split`, `mono_eq_prod_lt`, `mono_eq_prod8`, `mono_lt_256` | the checker of sums of products, a conversion step, layout changes of codes | `QS/Lib/CertProducts.lean`, `QS/Lib/CertStep.lean` |

Not in these files, as in M279: that 19's frozen recursion on the conic with its lower wave produces these
polynomials. That is the work of the lower jets and pivots of T1–T3, and of 19π.

## What changed against M279, and why

The data are M279's reviewed data up to the changes listed here. [compare_m279.sh](compare_m279.sh) prints every
difference, and only these appear.

| M279 | now | change and reason |
|---|---|---|
| `Lib.ProjectedCheck` | `Lib.CertProducts`, namespace `QS.Products` | a general name for a general checker. `prodO` now multiplies with the shorter operand outer (`mulO`, as 19's `mulPair` does). `mulP q p` makes one shifted copy of `p` per term of `q` and adds them in a balanced sum, so the outer operand fixes the depth of the merges. 10 % cheaper (Measurements); `checkProducts` and its soundness theorem are unchanged in statement. |
| `Lib.ProjectedStep` | `Lib.CertStep` | `shiftP` renamed `liftP`, since `QS.Cert.shiftP` is a different function in `CertCheck` and both namespaces are open in every user; `mono_one`, `mono_two`, `mono_var` dropped (unused); `mono_lt_256` added (it was the private `mono_A` of M279's half certificate proof, used by two modules, now without the needless `0 < k`); `mono_eq_prod8` and `Step.sound_below` added, which replace private copies in the chains (`mono8` in all three, `conv` in 23H and 26C) |
| `Data.ProjectedFullCert` | `Data.FullSpeedTestCert` | renamed |
| `Data.ProjectedHalfCert` | `Data.HalfSpeedTestCert` and `Data.ThirdSpeedExclusionCert` | split by family, so 23H and 26C each import only their own certificate |
| `Data.ProjectedFullConvert` | `Data.FullSpeedTestConvert` | `Lreg` moved in from the evaluator. M279's conversion imported the 22 s evaluator only for this one polynomial, and so did the chain. The unused strip factors `fR`, `fR1`, `fv`, `fu` were dropped: only `fI` occurs. |
| `Data.ProjectedHalfConvert` | `Data.HalfSpeedTestConvert` | `Breg` is now computed here from X313's projection; M279 imported the 47 s evaluator for it. The unused `fA`, `fAm`, `fAp`, `fS` were dropped: no strip factor occurs. |
| `Data.ProjectedThirdConvert` | `Data.ThirdSpeedExclusionConvert` | the unused `fA`, `fAm`, `fAp`, `fS` dropped |
| `Data.ProjectedFullPole` | `Data.FullSpeedTestPole` | renamed; reads `Lreg` from the conversion |
| `Data.Projected{Full,Half}Eval` | `Data.ConicFifthSlots{Full,Half}` | the target is no longer a second copy: `contract` names the conversion's `Lreg` (`Breg`), and the generator asserts that it equals D·L (D·B) |
| `Proofs.Projected{FullCert,FullChain,FullPole}` | `Proofs.FullSpeedTestChain` | 3 modules merged into 1; `regular_contraction_excluded` and `Lreg_eq_contraction` removed (below); `pt2` private; `mono8` from Lib |
| `Proofs.Projected{HalfCert,HalfChain}` | `Proofs.HalfSpeedTestChain` | merged; `half_contraction_excluded`, `Breg_eq_contraction` and the unused `relB_fS` removed; the two unused `simp` arguments M279 reported fixed; `mono8`, `conv` from Lib and `sq_pos'` inlined (one `pow_pos`), as in 26C |
| `Proofs.ProjectedThirdChain` and the 26C part of `ProjectedHalfCert` | `Proofs.ThirdSpeedExclusionChain` | merged; the same unused `simp` argument fixed; the same helpers from Lib or inlined |
| `Lreg_eq_contraction`, `Breg_eq_contraction` | `Proofs.ConicFifthSlotsEval` | moved next to the evaluators. Under route (b) 19π gives the tests as polynomials, so the chains need no contraction. `*_contraction_excluded` (one-line compositions) dropped. |
| `ProjectedBridge*`, `ProjectedBridgeInputs` | not harvested | route (a), stays on branch M279 (brief) |
| the data headers | all nine data files | `set_option linter.all false`, written by the generators: the linters check nothing in generated tables and cost 11–12 % of the evaluators' build (Measurements). The tables are unchanged ([compare_m279.sh](compare_m279.sh) skips headers); the register has the new sha256s. |

Kept although no harvested theorem uses them:
- the per-slot checks `check j` of the evaluators, which are the content P19π needs;
- the constant `D` of the evaluators, which documents the scale.

**Scale of `Lreg`.** L's own denominator is 360; the 172800 = 480·360 is the evaluator's. I kept 172800, so that
every table stays byte-identical to the reviewed data (`L_rel` reads −Lreg + 480·L83 + …). A regeneration for 19π may
prefer the primitive 360·L.

## Measurements

**How measured.** I measured CPU time (user + system of the `lean` process, all threads) besides wall time.
- The machine's load varied from 3 to 16 during this lane, and by 06:40 it had 5 GB in swap. That changed wall
  times by more than a factor of 100: `HalfSpeedTestCert` once took 260 s of wall time for 1.7 s of CPU.
- CPU time was far more stable: repeated runs of the larger modules agree within 7 %.
- [peak.sh](peak.sh) samples the peak (VmHWM) and the CPU time every 0.1 s, so both are lower bounds.
- Cores 10–11, 4 GB cap.

**The final modules** ([build_times.txt](build_times.txt)). Each is run as `lake lean FILE`, one at a time:
elaborated and checked in full, no `.olean` written. Two passes, at loads of 6 and 11–16. The peak is the larger of the two.
Lake's own build times, at low load, before the two cost changes, are in the last column for orientation. They are
wall times and so not comparable line by line: proofs elaborate on two threads, so their CPU time exceeds the wall.

| module | CPU s (pass 1; pass 2) | peak MB | Lake s, before |
|---|---:|---:|---:|
| `Lib.CertProducts` | 1.7; 1.1 | 1,230 | 1.9 |
| `Lib.CertStep` | 1.9; 1.2 | 1,221 | 2.8 |
| `Data.FullSpeedTestCert` | 3.9; 3.5 | 991 | 5.8 |
| `Data.FullSpeedTestConvert` | 4.7; 4.4 | 1,346 | 4.0 |
| `Data.FullSpeedTestPole` | 1.1; 1.0 | 1,211 | 1.2 |
| `Proofs.FullSpeedTestChain` | 6.7; 6.4 | 1,271 | 4.3 |
| `Data.HalfSpeedTestCert` | 0.8; 1.7 | 785 | 0.9 |
| `Data.HalfSpeedTestConvert` | 5.2; 5.9 | 1,541 | 6.4 |
| `Proofs.HalfSpeedTestChain` | 4.1; 4.6 | 1,257 | 2.8 |
| `Data.ThirdSpeedExclusionCert` | 0.9; 1.3 | 795 | 1.0 |
| `Data.ThirdSpeedExclusionConvert` | 2.7; 3.0 | 1,315 | 3.2 |
| `Proofs.ThirdSpeedExclusionChain` | 3.8; 4.4 | 1,255 | 2.9 |
| `Data.ConicFifthSlotsFull` | 21.5; 21.8 | 1,708 | 21.0 |
| `Data.ConicFifthSlotsHalf` | 46.8; 47.0 | 2,161 | 47.0 |
| `Proofs.ConicFifthSlotsEval` | 0.9; 1.2 | 1,201 | 1.0 |

The two Lib modules peak at 1.2 GB, which closes the gap of my first measurement. After the shared lemmas (What
changed), a Lake rebuild at 06:49 gave the same CPU times, within the spread of the two passes plus up to 2 s for
writing the `.olean`.

**The chains against M279** (Lake wall time at low load, measured before the two cost changes, which only make
them cheaper):

| chain (with the 4.7 s of the two Lib modules) | M330 | M279 (`result_1.md`, the same workstation) |
|---|---:|---:|
| 23F: certificate, conversion, pole, proofs | 20.0 s, ≤ 1.5 GB | 41.5 s (38.4 s chain + 3.1 s pole), 1.9 GB |
| 23H: certificate, conversion, proofs | 14.8 s, ≤ 1.7 GB | 63.9 s, 2.3 GB |
| 26C: certificate, conversion, proofs | 11.8 s, ≤ 1.4 GB | about 15 s |
| 19π evaluators (for P19π only) | 21.0 s and 47.0 s | 21.4–23.4 s and 46.6–53.0 s |

**The two cost changes**, by alternating builds of A (committed) and B (changed), two rounds each
([ab.sh](ab.sh), [ab_runs.txt](ab_runs.txt)), CPU s:

| module | checker A | checker B | B, linters on | B, linters off |
|---|---:|---:|---:|---:|
| `Data.FullSpeedTestConvert` | 6.6, 6.2 | 5.7, 5.7 | | |
| `Data.HalfSpeedTestConvert` | 7.3, 7.1 | 6.3, 6.1 | | |
| `Data.ConicFifthSlotsFull` | 28.6, 28.3 | 25.0, 26.0 | 26.4, 26.5 | 23.0, 23.6 |
| `Data.ConicFifthSlotsHalf` | 56.8, 60.0 | 51.8, 52.5 | 55.1, 53.1 | 48.3, 47.8 |

The checker's B also lowers the peaks: 1.45 → 1.39 GB, 1.68 → 1.55 GB, 1.79 → 1.72 GB and 2.28 → 2.19 GB.

**Where the evaluators' time goes** (full evaluator, CPU s, scratch copies run by `lake lean`;
[encode_probe.py](encode_probe.py), [encode_probe.txt](encode_probe.txt)):
- imports 2.6;
- elaborating the 407 definitions about 12, of which the linters about 3.5;
- the 48 kernel checks about 11.

The 12 s of elaboration scale with the number of list elements (8,318 literal terms, 3,829 factor references and
1,557 product rows):
- writing the tuples as `Prod.mk` changes nothing;
- one packed `Nat` literal per polynomial, unpacked by a `Nat.rec` in the kernel, cuts it to 4 s;
- with the checks included, packing saves 25 % of the full evaluator (24.2 → 18.1 s), the kernel giving back 2 s
  for unpacking. At half speed one run each gives 53.4 → 44.5 s for packing and the same for linters off.

I did not adopt the packing. It makes the reviewed tables unreadable and would need a new review, and P19π
regenerates these tables anyway (plan §5).

Inside the checks, an operation count ([eval_cost.py](eval_cost.py), [eval_cost.txt](eval_cost.txt),
[eval_merge.py](eval_merge.py), [eval_merge.txt](eval_merge.txt)) gives:
- the products dominate: 81,433 (full) and 231,693 (half) term multiplications, plus the balanced merges of `mulP`;
- `redP` sees only 901 and 40 terms, and the contractions are small;
- the model counts 96k (full) and 211k (half) merge steps that B saves. Dividing the A/B's savings by them gives
  the same 30 µs per step in both evaluators, so the model is consistent with the measurements;
- Grouping products by shared factors would save another 30–36 % of the multiplications, but needs a new
  "product of sums" checker, so I did not build it.

## Names, and fit with X325

By 06:43 X325 had frozen D1 (`QS.PressureData.HasConicTypeOn`), D2 (`HasLowerWaveOn`) and 26C
(`QS.ThirdSpeedExclusion`) on `swarm`. That was after these modules were written; 23F, 23H and 19π are not frozen yet.
I named the modules after the plan's §3 proposals:
- 23F `FullSpeedTest`, 23H `HalfSpeedTest`, 26C `ThirdSpeedExclusion`, 19π `ConicFifthSlots`;
- namespaces `QS.FullSpeed`, `QS.HalfSpeed`, `QS.ThirdSpeed`, `QS.ConicFifthSlots.{Full,Half}`, `QS.Products`.

The generators keep M279's names (`gen/projected_*.py`, after X313's projected rows), so that M279's review and
register history still point at them. Renaming them would change every data file's docstring and sha256 again.

These namespaces do not collide with the statement names. For 26C, the frozen `QS.ThirdSpeedExclusion` (a `Prop` in
`QS/Statements/ThirdSpeedExclusion.lean`, proved in `QS.Proofs.ThirdSpeedExclusion`) sits next to my
`QS.Data.ThirdSpeedExclusion{Cert,Convert}` and `QS.Proofs.ThirdSpeedExclusionChain` (`QS.ThirdSpeed.third_excluded`).
X328 will import these, so I kept the names, as the orchestrator asked. If X325 renames the others, the change is
mechanical: the generators write the module and namespace names.

**The modules keep their own definitions.** The frozen D1 and D2 are about profiles, not polynomials, so they
supply nothing these modules could read:
- the tests as packed polynomials: `FullSpeed.rawF`, `rawD`, `rawJ`, `Lreg`, `Hreg`, `L83`; `HalfSpeed.rawQ`, `rawM`,
  `rawP`, `Breg`; `ThirdSpeed.rawQ2`, `rawQ`, `rawR`, `rawS`;
- the evaluation points `pt1`: (A, A⁻¹, ω, ω⁻¹, I, V) at full and half speed, (A, A⁻¹, ω, ω⁻¹, I) for 26C.

The variables are X312's: A, ω, I = I₂ and the wave amplitude V. They fit the frozen D1: its A, ω and
`d.profiles.I₂`, with n = aω for a = 1, 2, 4/3. The frozen D2's wave is (U + iV)·Z (Z² at a = 4/3), and X312's
pivots force U = 0. The map from D2's (U, V) to X312's V is for T2 and T3 to state.
If 19π's frozen statement defines L, H, L₈₃ or B itself, the conversions should read those definitions instead of
`Lreg`, `Hreg`, `L83` and `Breg`. The evaluators already read the conversion's target, so that is a single change.

The half-speed chain carries V although Q, M, P and B are V-free. I kept it so that T3 can evaluate the chain and the
evaluator at the same point (the evaluator's factors use V).

## Observations

1. **c₀₃ (X312's name for B₀₃).** X312's `Disk` sets c₀₃ = 0 (`swarm/X312/curl.py:38`). X312's `Regular` and X313's
   `Third` inherit it, so every harvested input was computed at c₀₃ = 0. The name matches: with c₀₃ generic it enters
   the solved c₂₁, just as the review finds "the P4 rows force B₂₁ = B₀₃". [c03_probe.py](c03_probe.py) reruns each
   pipeline with c₀₃ generic ([c03_probe.txt](c03_probe.txt), flint, exact; internally checked, one engine).
   - The control passes: c₀₃ then enters the solved c₂₁, e₁₃ and e₃₁, and at 26C other coefficients of the rows C₄₃
     and Q₄, so the probe would have seen it.
   - Every input of every chain is unchanged and free of c₀₃: F, D, J, L (23F), Q, M, P, B (23H), and Q₂[−1], Q₃[−1],
     Q₄[−1], Q₄[0] (26C). The pivots absorb c₀₃.
   - So the arithmetic does not need `CompatibleOn`. This matters for 26C, which the user's decision (`CompatibleOn`
     in 23F, 23H and 19π) does not cover, and which X325 froze with B₀₃ free. The chain serves that statement as it
     is. What X328 must still show is that the frozen data at B₀₃ free give these four polynomials. That is the
     lower jets and pivots, where B₀₃ does enter.
   - At full speed, the 19π evaluator's slot values d0+00, d2+00, d4+00, f0+00, f2+00 and 26 recorded factors contain
     c₀₃ when it is generic, while their contraction L does not. At half speed nothing does. So 19π's slot data at
     full speed need c₀₃ = 0, which the user's decision provides, or c₀₃-generic tables.
   - This extends M279 REVIEW item 9 (23's own tests are c₀₃-free) to X312's regular tests and 26C.
2. **No strip factor occurs** in any of the 14 conversions (M279 observed it; the generators now emit only the factors
   used). The hypotheses A ≠ ±1 and S ≠ 0 are not needed for stripping.
3. **The heavy import.** `Lib.CertProducts` reduces with `QS.PressureInput.redP` from 19's `Lib.PressureInputTable`
   (1,300 lines, imports 19's Defs). Moving `redP` into a light module would rebuild everything downstream of
   `PressureInputTable` (23, 25), so I left it. The import costs about a second here (`CertProducts` builds in 1.9 s).
4. **Reuse.** `QS.Products.Step` with `liftP`/`below` applies to any certificate whose inputs live in different
   variable layouts. `checkProducts` applies to any sum of products modulo the two unit pairs.
5. **Generated data in general** (one evaluator measured; it likely holds for every large table in `QS/Data/`).
   Elaboration costs about 0.9 ms per list element (1.4 ms per literal term), and the default linters (core's and
   Mathlib's, several of them) about 30 % of that.
   - A generator can switch the linters off with one header line; 96 other data files already set linter options.
   - Where readability can go, one packed literal per polynomial cuts elaboration to a third.

## Proof checks (lean-pressure/README)

- **Builds.** Cached Lake builds of the 15 modules, one at a time, then together: "Build completed successfully", no
  warnings. After the two cost changes, the same again: Lake rebuilt the modules whose inputs changed, `lake lean`
  ran all 15, and the four proof roots built together ("Build completed successfully (5711 jobs)", no warnings).
  No clean build, as directed. No module of 23 or 25 was rebuilt. Lake built `Data.RowLiftBase` and
  `Lib.RowLiftRates`, imports of `PressureInputTable` that were stale in this worktree's cache.
- **Axioms.** Standard axioms on all roots, unchanged after the cost changes ([axioms.txt](axioms.txt)).
- **Register and forbidden constructs.** Steps 1–2 of `check.py` pass: 416 rows, 0 forbidden hits, the nine new
  rows' sha256 match, after the header line ([static_check.py](static_check.py)). I did not run the full `check.sh`, whose step 3 is a
  `lake build` of the whole package. That is the orchestrator's integrated check.
- **Replay.** [replay.sh](replay.sh) regenerates all nine data files in order from X312/X313 and finds them identical
  to the register (with the header line), and to the committed files.
- **Named obligations.** None. Nothing is inherited, since the harvested theorems use no frozen statement.

## Proposed changes to frozen statements

None.

## Open, and for the next lanes

- T1–T3: connect 19's rows on the conic with its wave to `eval (pt1 …) raw*`, and to `Hreg`, `L83` and `Breg` (or
  to 19π's polynomials once frozen). Then apply `regular_tests_excluded`, `half_B_excluded` and `third_excluded`.
  23H still has to derive P = j₂Q₄[−1]\|_{V=0} from "j₂ = 0 or V = 0" (M279: one line).
- P19π: the evaluators are in place. Before regenerating, look at the c₀₃ dependence of five full-speed slot values.
  Their cost is half elaboration of the tables, half the products in the kernel (Measurements). Erasing unneeded
  factors cuts both; packed literals would cut the first.
- Refused by the permission mode, so replaced: a per-declaration profile of the evaluators, replaced by scratch
  probes and an operation count.
