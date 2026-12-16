# X225 · Statement 23 · Paused for the cluster

At 08:29 EST on 15 December the incremental build had stopped at the 5 GiB memory limit. Per [ORCH's instruction](INBOX.md) the next run belongs on the cluster. [NOTES.md](NOTES.md) gives the job request, exact sources, restart commands and dependencies. No mathematical GAP found and no change proposed to a frozen statement.

## Status

The three original propositions and tables are unchanged. Code commit `5483043` supplies proof terms for all three. There are no new admissions. Two proofs still lack a successful kernel run. The full package check and axiom audit remain pending.

| Target in QS.Quartic.Ellipse.Half | Internal verification |
| --- | --- |
| `transferRemainder` | Lean proved the exact list comparison in HalfSplitTransfer and built the original theorem via `Split.residue_check`. The subsequent private import and the new upstream pressure proofs require the final rebuild. |
| `pu23_check` | Unfinished. Lean built the normal term `outUN_eq`. It ran out of memory in the first binormal module, HalfSplitOUTULData0. The remaining L and T contributions, their combination, and the final comparison with pu23 need kernel verification. |
| `pv32_check` | Unfinished. The shared shape and wind proofs and key checks passed. The V modules follow OUTU in the import chain, so the V products, their combination and the final comparison with pv32 have yet to build. |

The frozen parent still uses `ParticularConics.proof` and `PressureRows.proof.2`. Its axiom closure was not measured in this lane. No claim of completion of statement 23 or change to the graph.

## Remaining checks

In [the hash manifest](generated.txt), 47 of 69 generated modules built. Five additional handwritten HalfSplit modules built. At line 48, `outULGuard` checks carry safety of the two support tables and `outULPart0Row23_ok` and `outULPart1Row23_ok` compare the (2,3) coefficient after consuming left-table ranges [19,20) and [14,19), respectively. The module died before Lean reported a specific declaration. A larger allocation is needed to retry this module. The memory requirements of later modules are unknown.

In lines 49–56, the rest of OUTUL checks the successive suffix rows at (2,3), OUTUT checks the T product there, and OUTU checks the three scale ratios and the pressure coefficient after subtracting the density term. Lines 57–69 do the corresponding checks at (3,2) for OUTVN, OUTVL, OUTVT and OUTV. The exact named statements are in the generated source. `outU_compare` and `outV_compare` transport the original Boolean comparisons to the resulting single-row tables. The two original files then run `decide +kernel` with the unchanged pu23 and pv32. A conditional scratch test checked the linking arguments on the earlier split with the closed checks as hypotheses. It provides no evidence for the closed computations themselves.

## Method

X209's independent review and its generator agree on the rational identities. The assignment needs equalities of the actual Boolean checks, including carry guards. Following the key splitting used by M220, I retain the order of the input lists. Each replacement is justified by a kernel comparison of all codes and signed coefficients at a present key. Unmentioned keys stay symbolic. The compact literals are proposals that Lean decodes and checks. The product lemma separates the original carry check from each coefficient computation. The consecutive blocks use the original right fold with the normalized suffix as accumulator.

For the last dot products the raw common denominator is divisible by 2^88. To avoid the low-bit cache collisions described in the Lean guide, the proof removes 2^32 from both scale and coefficients of the binormal shape and two wind components after checking divisibility. HalfSplitScale proves the list identities through product, normalization, differentiation, extraction and the Laurent comparison. The scale checks are designed to recover the original pressure output by multiplying by 2^54. The two final scale calculations have yet to pass Lean.

For the Laurent transfer the recoding changes order. A sparse dictionary calculation sees 9,144 terms, while replay of the actual list merge gives 12,618. Of 321 consecutive blocks reducing individually to empty I group adjacent blocks to get lengths 1,533, 1,885, 2,318, 4,338 and 2,544. The right-fold identity `empty_split` composes these five checks without a sortedness assumption. This and the support-mask and suffix lemmas should be reusable.

## Exact replay and cost

From the repository root, the first command regenerates X209's original and candidate modules in scratch. It checks 322 and 58 hashes respectively. The next two are the original replays, then the transfer cuts and the new proposal generator. The last check covers every generated file in this lane.

```bash
bash swarm/X225/reproduce.sh
swarm/sw run X225 swarm/X209/review/verify_half.py
swarm/sw run X225 lean-pressure/gen/quartic_verify_half.py
swarm/sw run X225 swarm/X225/cuts.py
swarm/sw run X225 lean-pressure/gen/quartic_half_split.py
sha256sum --check --quiet swarm/X225/generated.txt
```

Both hash sets matched. Both original replays returned zero residuals. The new producer independently of Lean computes 32,755 and 32,903 raw terms versus 5,679 and 5,613 target terms and checks both differences exactly after Laurent reduction. It reuses the existing Python arithmetic, so these are internal checks. The new producer writes only HalfSplit modules. The original generators, witnesses, frozen files and vacuum project were left intact.

[Timings](timings.txt) contains the measured Lake times and wrapper costs. The 52 successful HalfSplit module timings sum to about 5,444 seconds across incremental runs, including 90 seconds for the transfer. These are rounded module times on a shared workstation. Previous failures in the normal projection, two scale lemmas, combined third minor and combined normal wind calculation were resolved. In the last run the normal contribution to the u entry took 327 seconds across seven modules. OUTULData0 stopped after 80 seconds with exit 137. Maximum process RSS in that run was 4,870,940 KiB and the 5 GiB limit applied to the entire cgroup. No peak near 64 GB has been measured. The earlier coarser generator revisions are recorded in the notes.
