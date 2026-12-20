# M291 review addendum: check of resume 1 (commit 53873af), 20 Dec 2026

Referee: Claude Opus 5.5, cores 12–13, about 20 minutes. I read the diffs of `m13_E.py`, `design.py` and
`table.py`, the reruns `m13_E.txt`, `design.txt`, `table.txt` and `enb192.txt`, result.md v2 in full (Summary, §§1,
3(f), 4, 5, 6, 8, 9), and NOTES "Resume 1". I spot-checked the P2 citations in `swarm/P2/near_axis2.md` (l.61, 99–101)
and `near_axis.md` (l.37). I wrote no new scripts: I compared the numbers with `review/m13_E_ref.txt`.

## Do-now items and errors

| Item | Fixed? | Check |
|---|---|---|
| Error 1 (double ÷B00) | **yes** | `b = c` and `slope = cos/rho` in `m13_E.py` and `design.py` Part A. `table.txt` gives E/ε⁴ = 0.659, 0.722, 0.833, 0.910 against my 0.658, 0.723, 0.833, 0.910. E values are identical. |
| Error 2 (H1 radius) | **yes** | E and ε_B are now taken on the same line, ρ = 0.45: E/ε³ = 0.3827 (mine 0.383). QW125: 0.3463 (mine 0.346). |
| Error 3 (QAreac) | **yes** | It is now labelled as the same boundary at ns = 50 and reported only as the resolution spread. The test-file caveat and Landreman–Paul's ~5e-5 B are added. |
| Error 4 (direction of the bound) | **yes** | Summary 1, §1 and §5 now read "upper bound on the floor, lower bound on the gap, conditional cap". "Nothing shows the true floor is that close" is stated. |
| Error 5 ("equivalent") | **yes** | Now "reduces to, given explicit class bounds", accepted in outline (§2b l.278). |
| Error 6 (disk scope) | **yes** | Summary 3 and §2a. κ_m > ε is added to (T3). |
| Error 7 (P2) | **yes**, as a CLAIM | §3(f). The citations check out: p′(0) = 0.143 frozen, seed p′(0) = 0.3 with I₂ = 0.2, ι₀ = 0.216 + 14.6ε². The first reason alone settles it: P2's family is not vacuum, so it lies outside cb049dac's class. |
| 358b7994 text | **yes** (§9) | It matches my proposal and the corrected numbers. M13's F definition is right. |

The corrected ratios match mine:
- precise QA: 2.6–4.3 (QAlp) and 4.9–8.2 (LPQA), against my 2.6–4.4 and 4.9–8.2;
- precise QH: 1.3–1.5 against 0.35–0.38 ε³. My 1.2 included a trend extrapolation, and the lane omits it with a
  stated basis;
- A = 4: 4.2–6.9e-4;
- C₁ upper bound: 0.13–0.18 R⁻⁴;
- unit conversions in flux, effective-radius and outboard-distance form: all consistent.

The grade labels in v2 agree with REVIEW.md's verdicts: ACCEPTED, accepted in outline and CLAIM where I graded them
so. Nothing is upgraded.

## Remaining points (minor; none blocks the merge)

1. **§4's upper bound on C₁ is conditional on a₀.** Point (1) here predates resume 1. C₁ belongs to an inequality
   for a < a₀, so an M13 field at radius ρ_max bounds C₁ only if a₀ exceeds that radius. Each witness is also a
   different field. Below ρ ≈ 0.03 Δ the basin's third-order m = 1 term dominates (M13), so this basin gives no bound
   on the a → 0 constant. Suggested wording: "C₁ ≤ (0.66–0.91) η̄⁴ provided a₀ exceeds the witness radius".
2. **Summary 5, "extrapolated floor is 4.2–6.9e-4" at A = 4.** This should read "extrapolated basin law (an upper
   bound on the floor)", to match Error 4's fix. §5 says "same caveats", but the summary line alone reads as the
   barrier.
3. **§1, near-axis line.**
   - "10²–10⁴×": at s = 0.007–0.05 the factor is about 4e2–3e4.
   - "the design optimiser's level" is an interpretation. The ns-50 copy gives 1.7e-4 against 1.15e-4 at s ≈ 0.01,
     so solver numerics contribute too. Better: "the level in these files".
   - The robust part, that about 1% field change removes it (M13), is correctly stated.
4. **"η̄R about 1.3 for the QH and HSX designs".** HSX is 1.44 and QHreac 1.32.
5. **Citations of untracked files.** result.md §§1, 2a, 2b and §9 cite `swarm/M291/review/*.txt`, which is
   untracked under REFEREE.md. They must be committed with the review before the graph merge copies §9: the cited
   evidence has to be in git (COMMON.md).

## Verdict

**Errors 1–7 and all three do-now items are fixed. The corrected numbers reproduce mine.** Nothing new is
overstated beyond the four wording points above. The design reading in result.md v2 can be relayed as written,
preferably with point 2 applied. The 358b7994 text in §9 is ready for the graph merge once point 5 is done.
