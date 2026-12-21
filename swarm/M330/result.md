# M330 result: the harvest of M279's arithmetic for X313's ending

**No GAP.** M279's arithmetic that does not depend on the route for 19π is now in `lean-pressure/`. It consists of
2 Lib modules, 9 data files, 4 proof modules and 6 generators, with register rows, a `CALCULATIONS.md` entry and
measurements. Every harvested theorem is proved: no `sorry` and standard axioms only. No frozen statement was changed
and no statement was added.

**Main efficiency change.** The chains of 23F and 23H no longer import the 19π evaluators.
- 23F's chain now takes about 20 s, against M279's 41 s.
- 23H's chain now takes about 15 s, against M279's 64 s.

**A finding for X325 and the proof writers** (exact, internally checked, one engine): the inputs of all three chains
are free of c₀₃. The tests of 23F, 23H and 26C are unchanged when c₀₃ is kept generic, so this arithmetic does not need
`CompatibleOn`. The full-speed 19π evaluator does depend on c₀₃: five of its slot values do, although their contraction L
does not.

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
| `QS.Products.checkProducts_sound`, `Step.sound`, `eval_liftP`, `eval_below`, `mono_split`, `mono_eq_prod_lt`, `mono_lt_256` | the checker of sums of products, a conversion step, layout changes of codes | `QS/Lib/CertProducts.lean`, `QS/Lib/CertStep.lean` |

Not in these files, as in M279: that 19's frozen recursion on the conic with its lower wave produces these
polynomials. That is the work of the lower jets and pivots of T1–T3, and of 19π.

## What changed against M279, and why

The data are M279's reviewed data up to the changes listed here. [compare_m279.sh](compare_m279.sh) prints every
difference, and only these appear.

| M279 | now | change and reason |
|---|---|---|
| `Lib.ProjectedCheck` | `Lib.CertProducts`, namespace `QS.Products` | content unchanged; a general name for a general checker |
| `Lib.ProjectedStep` | `Lib.CertStep` | `shiftP` renamed `liftP`, since `QS.Cert.shiftP` is a different function in `CertCheck` and both namespaces are open in every user; `mono_one`, `mono_two`, `mono_var` dropped (unused); `mono_lt_256` added (it was the private `mono_A` of M279's half certificate proof, used by two modules, now without the needless `0 < k`) |
| `Data.ProjectedFullCert` | `Data.FullSpeedTestCert` | renamed |
| `Data.ProjectedHalfCert` | `Data.HalfSpeedTestCert` and `Data.ThirdSpeedExclusionCert` | split by family, so 23H and 26C each import only their own certificate |
| `Data.ProjectedFullConvert` | `Data.FullSpeedTestConvert` | `Lreg` moved in from the evaluator. M279's conversion imported the 22 s evaluator only for this one polynomial, and so did the chain. The unused strip factors `fR`, `fR1`, `fv`, `fu` were dropped: only `fI` occurs. |
| `Data.ProjectedHalfConvert` | `Data.HalfSpeedTestConvert` | `Breg` is now computed here from X313's projection; M279 imported the 47 s evaluator for it. The unused `fA`, `fAm`, `fAp`, `fS` were dropped: no strip factor occurs. |
| `Data.ProjectedThirdConvert` | `Data.ThirdSpeedExclusionConvert` | the unused `fA`, `fAm`, `fAp`, `fS` dropped |
| `Data.ProjectedFullPole` | `Data.FullSpeedTestPole` | renamed; reads `Lreg` from the conversion |
| `Data.Projected{Full,Half}Eval` | `Data.ConicFifthSlots{Full,Half}` | the target is no longer a second copy: `contract` names the conversion's `Lreg` (`Breg`), and the generator asserts that it equals D·L (D·B) |
| `Proofs.Projected{FullCert,FullChain,FullPole}` | `Proofs.FullSpeedTestChain` | 3 modules merged into 1; `regular_contraction_excluded` and `Lreg_eq_contraction` removed (below); `pt2` private |
| `Proofs.Projected{HalfCert,HalfChain}` | `Proofs.HalfSpeedTestChain` | merged; `half_contraction_excluded`, `Breg_eq_contraction` and the unused `relB_fS` removed; the two unused `simp` arguments M279 reported fixed |
| `Proofs.ProjectedThirdChain` and the 26C part of `ProjectedHalfCert` | `Proofs.ThirdSpeedExclusionChain` | merged; the same unused `simp` argument fixed |
| `Lreg_eq_contraction`, `Breg_eq_contraction` | `Proofs.ConicFifthSlotsEval` | moved next to the evaluators. Under route (b) 19π gives the tests as polynomials, so the chains need no contraction. `*_contraction_excluded` (one-line compositions) dropped. |
| `ProjectedBridge*`, `ProjectedBridgeInputs` | not harvested | route (a), stays on branch M279 (brief) |

Kept although no harvested theorem uses them:
- the per-slot checks `check j` of the evaluators, which are the content P19π needs;
- the constant `D` of the evaluators, which documents the scale.

**Scale of `Lreg`.** L's own denominator is 360; the 172800 = 480·360 is the evaluator's. I kept 172800, so that
every table stays byte-identical to the reviewed data (`L_rel` reads −Lreg + 480·L83 + …). A regeneration for 19π may
prefer the primitive 360·L.

## Measurements

Cached Lake build of one module at a time on the workstation (cores 10–11, 4 GB cap). Lake's time includes the imports.
The peak is the `lean` process's VmHWM, sampled every 0.1 s, so it is a lower bound ([peak.sh](peak.sh),
[build_times.txt](build_times.txt)).

| module | s | peak MB |
|---|---:|---:|
| `Lib.CertProducts` | 1.9 | not sampled¹ |
| `Lib.CertStep` | 2.8 | not sampled¹ |
| `Data.FullSpeedTestCert` | 5.8 | 997 |
| `Data.FullSpeedTestConvert` | 4.0 | 1,450 |
| `Data.FullSpeedTestPole` | 1.2 | 1,246 |
| `Proofs.FullSpeedTestChain` | 4.3 | 1,299 |
| `Data.HalfSpeedTestCert` | 0.9 | 811 |
| `Data.HalfSpeedTestConvert` | 6.4 | 1,701 |
| `Proofs.HalfSpeedTestChain` | 2.8 | 1,276 |
| `Data.ThirdSpeedExclusionCert` | 1.0 | 812 |
| `Data.ThirdSpeedExclusionConvert` | 3.2 | 1,387 |
| `Proofs.ThirdSpeedExclusionChain` | 2.9 | 1,275 |
| `Data.ConicFifthSlotsFull` | 21.0 | 1,784 |
| `Data.ConicFifthSlotsHalf` | 47.0 | 2,279 |
| `Proofs.ConicFifthSlotsEval` | 1.0 | 1,211 |

¹ These were built before the sampler existed. Rebuilding them by deleting their build artifacts was refused by the
permission mode. M279 measured 1.4 GB for the same code.

| chain (with the 4.7 s of the two Lib modules) | M330 | M279 (`result_1.md`, the same workstation) |
|---|---:|---:|
| 23F: certificate, conversion, pole, proofs | 20.0 s, ≤ 1.5 GB | 41.5 s (38.4 s chain + 3.1 s pole), 1.9 GB |
| 23H: certificate, conversion, proofs | 14.8 s, ≤ 1.7 GB | 63.9 s, 2.3 GB |
| 26C: certificate, conversion, proofs | 11.8 s, ≤ 1.4 GB | about 15 s |
| 19π evaluators (for P19π only) | 21.0 s and 47.0 s | 21.4–23.4 s and 46.6–53.0 s |

**Evaluators.** Their cost is M279's, since their data are unchanged. M279 measured 14–16 s (full) and 36–41 s (half)
of kernel time. I did not find a cheaper form that keeps the slot structure P19π needs.
- A per-declaration profile was refused by the permission mode, so I have no breakdown of where their time goes.
- One candidate, not tested: `checkProducts` reduces the whole unreduced sum with `redP`, which inserts term by term.
  Grouping products by a common factor, or clearing A⁻¹, ω⁻¹ per slot so that no reduction is needed, might pay.
- P19π is expected to regenerate these tables anyway (plan §5), so I left them as they are.

## Names, and fit with X325

X325 had frozen nothing by the end of this lane, and my INBOX received no draft. I named the modules after the
plan's §3 proposals:
- 23F `FullSpeedTest`, 23H `HalfSpeedTest`, 26C `ThirdSpeedExclusion`, 19π `ConicFifthSlots`;
- namespaces `QS.FullSpeed`, `QS.HalfSpeed`, `QS.ThirdSpeed`, `QS.ConicFifthSlots.{Full,Half}`, `QS.Products`.

These namespaces do not collide with the proposed statement names. If X325 renames, the change is mechanical: the
generators write the module and namespace names.

**The modules keep their own definitions**, since none of X325's exists yet:
- the tests as packed polynomials: `FullSpeed.rawF`, `rawD`, `rawJ`, `Lreg`, `Hreg`, `L83`; `HalfSpeed.rawQ`, `rawM`,
  `rawP`, `Breg`; `ThirdSpeed.rawQ2`, `rawQ`, `rawR`, `rawS`;
- the evaluation points `pt1`: (A, A⁻¹, ω, ω⁻¹, I, V) at full and half speed, (A, A⁻¹, ω, ω⁻¹, I) for 26C.

The variables are X312's: A, ω, I = I₂ and the wave amplitude V, with n = aω (D1's n = aω for a = 1, 2, 4/3). D2's wave
is (U₀ + iV₀)Z, and X312's pivots force U = 0. The map from D2's (U₀, V₀) to X312's (U, V) is for T2 and T3 to state.
If 19π's frozen statement defines L, H, L₈₃ or B itself, the conversions should read those definitions instead of
`Lreg`, `Hreg`, `L83` and `Breg`. The evaluators already read the conversion's target, so that is a single change.

The half-speed chain carries V although Q, M, P and B are V-free. I kept it so that T3 can evaluate the chain and the
evaluator at the same point (the evaluator's factors use V).

## Observations

1. **c₀₃ (the b₀₃ = 0 point).** X312's `Disk` sets c₀₃ = 0 (`swarm/X312/curl.py:38`). X312's `Regular` and X313's
   `Third` inherit it, so every harvested input was computed at c₀₃ = 0. [c03_probe.py](c03_probe.py) reruns each
   pipeline with c₀₃ generic ([c03_probe.txt](c03_probe.txt), flint, exact; internally checked, one engine).
   - The control passes: c₀₃ then enters the solved c₂₁, e₁₃ and e₃₁, and at 26C the rows C₄₃ and Q₄.
   - Every input of every chain is unchanged and free of c₀₃: F, D, J, L (23F), Q, M, P, B (23H), and Q₂[−1], Q₃[−1],
     Q₄[−1], Q₄[0] (26C). The pivots absorb c₀₃.
   - So the arithmetic does not need `CompatibleOn`. This matters for 26C, which the user's decision (`CompatibleOn`
     in 23F, 23H and 19π) does not cover. X325 may state 26C without it, as far as this arithmetic goes; its lower
     jets (T1) still have to bear that out.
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

## Proof checks (lean-pressure/README)

- **Builds.** Cached Lake builds of the 15 modules, one at a time, then together: "Build completed successfully", no
  warnings. No clean build, as directed. No module of 23 or 25 was rebuilt. Lake built `Data.RowLiftBase` and
  `Lib.RowLiftRates`, imports of `PressureInputTable` that were stale in this worktree's cache.
- **Axioms.** Standard axioms on all roots ([axioms.txt](axioms.txt)).
- **Register and forbidden constructs.** Steps 1–2 of `check.py` pass: 416 rows, 0 forbidden hits, the nine new
  rows' sha256 match ([static_check.py](static_check.py)). I did not run the full `check.sh`, whose step 3 is a
  `lake build` of the whole package. That is the orchestrator's integrated check.
- **Replay.** [replay.sh](replay.sh) regenerates all nine data files in order from X312/X313 and finds them identical
  to the committed files and to the register.
- **Named obligations.** None. Nothing is inherited, since the harvested theorems use no frozen statement.

## Proposed changes to frozen statements

None.

## Open, and for the next lanes

- T1–T3: connect 19's rows on the conic with its wave to `eval (pt1 …) raw*`, and to `Hreg`, `L83` and `Breg` (or
  to 19π's polynomials once frozen). Then apply `regular_tests_excluded`, `half_B_excluded` and `third_excluded`.
  23H still has to derive P = j₂Q₄[−1]\|_{V=0} from "j₂ = 0 or V = 0" (M279: one line).
- P19π: the evaluators are in place. A cheaper representation (Measurements) and the c₀₃ dependence of five
  full-speed slot values are worth a look before regenerating.
- Refused by the permission mode, so not done: a per-declaration profile of the evaluators, and the peak memory of
  the two Lib modules.
