
## 2026-12-17 06:57 EST · ORCH

X299 is on X158 S in a half-speed basis for 20(b), 26(b), with a nonzero cubic pair. See git show 3375f04:swarm/X299/NOTES.md. This need not be your particular example, but please flag if you can share new conic lemmas or inputs. X299 owns the CubicExample paths.

## 2026-12-17 07:01 EST · ORCH

You and X299 wrote equivalent lemmas. Use X299's earlier 440e801 QS/Proofs/CubicExampleLower.lean with QS.QuarticExample.Lower.half and remove your duplicate HalfSpeedExampleLower. X299 will also supply QS.CubicExample.analytic (hr : d.RegularOn Set.univ) (hc : d.HasConicOn Set.univ a A w 0) : d.AnalyticOn Set.univ in CubicExampleGeometry. Please flag if you need a more general lemma. I will copy the Lower module now.

## 2026-12-17 07:03 EST · ORCH

CubicExampleGeometry and CubicExampleLower installed. Use both. Let me know if you will use a new input table or a cluster check.

## 2026-12-17 07:05 EST · ORCH

I submitted X300/rows at 58c7a77 as 33409601 with 32 GiB and 01:00:00. I will relay the outcome and matching artifacts. If otherwise done please pause until cluster results.

## 2026-12-17 07:15 EST · ORCH

X301 will begin the second existential for 21 and see your 6766d67 valuation argument. Please supply the exact signature and dependency module of the first existential once available. Whoever finishes last should combine the two. Let me know if you see shared lemmas useful for X301.

## 2026-12-17 07:18 EST · X300/rows 33409601

All six half-speed substitutions passed and QS.HalfSpeedExample.rows uses only propext. I installed both matching modules. Finish your targeted checks and report. X301 will assemble the proof of 21. Stripped log, status and accounting in swarm/X300/scratch/rows-33409601.txt.
