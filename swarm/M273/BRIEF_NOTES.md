# M273 brief notes

**Closest earlier work.**
- [R24 timing review](../../rounds/R24/formalization/check_times.md): 31 authors screened their checks over 15 min.
  X310 tried three small changes. It kept one deletion (27) and dropped a special case (25), with no elapsed gain.
  This covers single checks only, with no map by companion.
- [Benchmarks](../../rounds/R24/formalization/benchmarks.md): M193, M200, M209, M213 and M220 measured particular
  input calculations (clearing denominators, selected coefficients, splits that trade memory for time). These
  measurements are from the early project.
- [X250](../X250/REVIEW.md): five mathematical shortcuts ACCEPTED with scopes, each with an obligation left before it
  can replace the existing proof.
- [X261](../X261/result.md) grouped 13's calculations and retired 290 modules. It measured the four raw-row modules
  of 13 (45,354, 9,012, 11,310 and 2,549 s).
- None of these gives time, memory and conceptual weight per companion for the merged tree.

**What is new.** A whole-proof map of the merged tree in time, memory and conceptual weight. It is organised by
companion and calculation family, and its purpose is to choose R25's fresh-proof lanes and the build-speed lane.

**First test** ([output](brief/first_test.txt); scripts `brief/coverage.py`, `register_extra.py`, `critical.py`,
`users.py`; under a second each; data in `scratch/M273/`). The import graph of the 4,310 current modules was
matched against every module time in the committed pressure logs and registers.
- Coverage is poor. 483 modules carry a logged time and about a dozen more a time in register text. The times come
  from mixed jobs and are inflated inside parallel builds: one module is logged at 6.3 s and at 104 s.
- The recorded time is concentrated. Of about 46 h in total, the 20 slowest modules make 94 %. 13's transverse rows
  make about 79 % (by imports, some of it shared with 20). Next come 25 (10 %) and 21 (8 %).
- One chain in 13 (`RawNormal → RawArea → RawR43 → N → SignedForms`) holds 23 h of recorded time in sequence. This is
  a lower bound for a cold build with any number of cores.
- Untimed: 23's split data (about 95 MB), `AlgStarMixed` (24 MB) and the pressure-quartic data. Memory is recorded
  only per job.
- Conclusion: the records show where the giants are but cannot rank the rest. A uniform per-module measurement from
  the verified build `run-33707756-0` is needed. The brief says so but leaves the method to the lane.

**Likely failure point.**
- Getting uniform measurements in time. Re-elaborating the slowest module alone takes 12.6 h. A per-module peak
  needs one process per module. Pausing for the cluster does not count toward the 4 h, but the turnaround may still
  delay the map.
- Second risk: drowning in history (290 `OUT` rows, about 35 integrated lanes). The brief asks for depth in
  proportion to cost.
- Third risk: attribution by imports overstates use. Example: 20 imports 13's raw rows. The lane needs constant-level
  use where that changes a decision.

**Recommendation: launch.**
- How it serves the aim: R25's fresh-proof and build-speed lanes need exactly this map. The first test already
  points at 13, which suggests launching that branch's fresh-proof lane early.
- Changes against the problem as given:
  1. A uniform cluster measurement is named as probably necessary, because the registers cannot rank most of the
     modules.
  2. Attribution by constants rather than imports where it matters.
  3. "A weaker statement that still serves every consumer" is added as a kind of conceptual cut, since the 43
     companions may now be replaced.
  4. Depth in proportion to cost.
  5. One line per costly branch on whether X186's route to `QS.Rigidity` needs it.
- For ORCH:
  - Keep `run-33707756-0` until M273's measurements are done (WORKING_MEM already marks it as the build to keep).
  - Lean in this lane runs only on the cluster.
