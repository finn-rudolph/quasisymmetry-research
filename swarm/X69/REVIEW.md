Last updated 2026-12-02 21:15 by the referee of the brief writer's first test (Claude Opus 5.5)

# X69 review: the first test of "the universal degree of (AX)(i) at stage 11" (not launched)

Scope. The brief writer's first test and recommendation in `BRIEF_NOTES.md` and `brief/FIRST_TEST.txt` (no
`BRIEF.md`). The lane as posed: `rounds/R14/strategy/opus.md` P1, first lane: M120's LUPROBE template on (i) at stage
11 (universal pure degree mod p, first on a line and on the plane h0 = 0, then the gap; size of the exact Dixon
certificate; a job spec). Read: `BRIEF_NOTES.md`, `FIRST_TEST.txt`, `brief/probe_core.py`, `restrict.py`, `sizes.py`
and all outputs, `swarm/M60/exp60.py` and `core60.py` (usage), `rounds/R14/RESULTS.md` Sec. 1.3, the CERT21D and
CERT21F rows of `rounds/R14/JOBS.md`, the graph facts f785685f, 0ff527cf.

Reruns on cores 12-15 (`swarm/sw run X69`, at most 3 GB), driver `review/regen.sh`, log `review/regen_log.txt`
(scratch files in the session scratchpad, not kept):

| step | time, memory | result |
|---|---|---|
| `exp60.py 11 sym sym sym` (raw stage-11 export) | 186 s, 1.4 GB | sha256 5ea8f2d2..., equal to M88's W11GEN3 raw and to the notes |
| `core60.py RAW 65521 t u v --order lin` | 192 s, 1.9 GB | 52 polynomials in 5 unknowns + 3 parameters, 22 pivots; equal to the brief's pickle as a set of polynomials, pivots equal |
| `restrict.py` to the lines (3, 5, 7) and (2, 7, 3) | seconds | 52 polynomials each |
| `probe_core.py` on (3, 5, 7), D = 35 and D = 36 parity 0 | 158 s + 181 s, within the 3 GB cap (32-bit dense block 1.49 GB) | identical to `brief/probe_line357*.txt`: D = 35 none (dim I_D 7922 + 6341), D = 36 parity 0: the same 10 pure forms |
| `probe_core.py` on (2, 7, 3), D = 35 and D = 36 parity 0 (a second line, mine) | 157 s + 180 s | the same: D = 35 none with the same ranks, D = 36 parity 0: x^36, x^34 k^2, ..., x^18 k^18 |
| `count_check.py` (mine): Macaulay sizes by power series | 1 s | `review/count_check.txt`: columns and rows equal `brief/sizes_all_kummerw.txt` at D = 34-39 |

## Verdicts

1. **Inputs.** The stage-11 raw export and the three-parameter core (52 polynomials, unknowns s1v, nr2, nr3, ni2,
   ni3; parameters h0, g0, s0) regenerate exactly (hash, polynomial set, pivots). **ACCEPTED (exact mod 65521).** I did
   not regenerate the plane-h0 = 0 core (raw f33e0798...).
2. **Line degree 36 on (h0, g0, s0) = x (3, 5, 7)**, with Kummer weights (3, 2, 4, 3, 5) and weight 1 on kappa and x:
   no pure form at D = 20-35, at D = 36 (parity 0) K_D = span(x^36, x^34 k^2, ..., x^18 k^18). **ACCEPTED (exact mod
   65521, one prime)**: D = 35 and 36 rerun from regenerated inputs; on a second line, (2, 7, 3), the same degree, the
   same ten forms and the same ranks. Lower degrees not rerun (the brief's log shows D = 20, 24, 28, 30, 32, 34).
3. **The universal pure degree is at least the line degree.** ACCEPTED: a pure form g0^a s0^b h0^c kappa^m of degree D
   in the three-parameter ideal restricts to a pure form x^(a+b+c) kappa^m of degree D on any line through the origin
   (weights are preserved). Mod p, with the usual caveat that a pure form over Q could be invisible mod an unlucky
   prime.
4. **The plane h0 = 0 is the worst core for this probe** (17 variables; no pure form up to D = 22, both parities, and
   D = 24, parity 1; 48 GB at D = 26). CLAIM (one prime), not rerun; an incidental observation.
5. **Sizes** (three-parameter core: 1.40 M columns at D = 36, 2.33 M at D = 39; generic plane 0.23 M and 0.36 M).
   **ACCEPTED (exact counts)**, reproduced by an independent power-series count.
6. **Memory of M120's dense method: "about 1.9 TB at D = 36 and 5 TB at D = 39 per parity at 32 bits".**
   **Corrected** (Errors): the block is rows x columns, and rows < columns here; it is at most 1.37 TB at D = 36,
   2.15 TB at D = 37, 5.05 TB at D = 39 (before triangular pivots).
7. **Universal degree about 39 (M120's gap of 3).** Heuristic, as the notes say. The gap recurs (M127 v7), but it is
   not measured at stage 11.
8. **No-go for the exact universal certificate by M120's dense method.** **Accepted, with a condition.** With verdict
   6's numbers the dense block fits a 1.5 TB node only if the universal degree is exactly 36; at 37 or more it does
   not. So the no-go rests on the expected gap (verdict 7), not on a measurement. The notes' second argument, that
   CERT21D could not finish at 0.78 M columns, has changed since: M135's blocked lifting runs at 1.3-1.7 s per step
   instead of 255 s (CERT21F, submitted 20:50), so time is no longer the binding constraint; memory is.
9. **Other obstacles: core60 eliminates mod p only (an exact core needs a rebuild with the same pivots); the rank is
   about half the columns at the line degree.** ACCEPTED (core60's usage line; at D = 36 parity 0 on the line,
   dim I_D = 9467 of 17553 columns).

## Errors and overstatements

- `BRIEF_NOTES.md`, first test, and `FIRST_TEST.txt`, "Dense block per parity at 32 bits ~ (cols/2)^2 * 4 B: ~1.9 TB at
  D 36, ~5 TB at D 39: beyond the 1.5 TB nodes": the dense block of `probe_core.py` / `dixon_abcd.c` is
  (rows - pivots) x (columns - pivots), and at D = 36 the three-parameter core has 0.98 M rows against 1.40 M columns
  (`brief/sizes_all_kummerw.txt`). Correct: at most 1.37 TB at D = 36 (within a 1.5 TB node), 2.15 TB at D = 37,
  5.05 TB at D = 39 (`review/count_check.txt`). "Beyond the nodes" holds from D = 37 on.
- "M120's dense allocation would need about 1.9 TB at D = 36": the same correction.

## Relation to the graph

Proposed note on 0ff527cf ((AX)(i) at stage 11 on h0 g0 s0 != 0, M88), the open step from mod p to exact:

> Exact universal certificate (X69 first test, refereed): in M60's stage-11 core (Kummer weights (3, 2, 4, 3, 5),
> kappa-homogenised), the line degree is 36 on the lines (3, 5, 7) and (2, 7, 3) (pure forms x^(36-2j) kappa^(2j),
> j <= 9), so the universal pure degree is at least 36 (exact mod 65521). Macaulay sizes at D = 36: 1.40 M columns,
> 0.98 M rows; M120's dense block per parity at 32 bits is at most
> 1.37 TB at D = 36, 2.15 TB at 37, 5.05 TB at 39. M120's dense probe and Dixon certificate fit a 1.5 TB node only if
> the universal degree is 36; M120's line-to-universal gap of 3 would give 39 (heuristic). `swarm/X69/brief/`,
> `swarm/X69/REVIEW.md` verdicts 2-8.

## Does the test stop the lane?

Yes, as posed. The lane's deliverable was a go/no-go with a measured cost. The test measured the line degree and the
exact sizes, and the answer is no-go for M120's dense method unless the universal degree equals the line degree,
against the gap of 3 seen in the cases measured so far (M120; M127 v7). A 4-hour workstation lane cannot measure more: the universal probe at
D >= 36 needs a terabyte, and the plane h0 = 0 is the most expensive core. The drop stands. It does not close the goal
(i) exact; the routes to that are the notes' list (sparse or rank-aware certificates, a reason for the gap, M93's
lift), none of them this lane.

## Alternative route

- **The generic-plane probe at D = 36-37 decides the go/no-go, not only "the gap".** It is feasible (50-80 GB, one
  cluster job; `brief/sizes_plane_generic.txt`). The universal degree is at least the plane degree. If the plane
  degree is 37 or more, the dense route is closed by measurement. If it is 36, a universal probe at D = 36 (at most
  1.37 TB per parity) becomes the one remaining test, and with M135's lifting (CERT21F) a certificate at that size is
  no longer out of reach by time. I would submit the plane probe only after CERT21F has finished, so that its outcome
  can be acted on.
- At D = 36 the rank is at most 0.70 of the columns (rows < columns), so at least 30 % of the columns are never
  pivots: a rank-aware elimination (the notes' first item) would gain most exactly at these degrees.

**Verdict: first test reproduced (inputs and line degree exact mod 65521; sizes exact); the memory estimate corrected;
the no-go accepted on the expected gap. Drop stands.**
