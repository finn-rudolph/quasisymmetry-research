# X21: second referee of round 4 (X15-X20): independent audit of the near-symmetry rigidity theorems

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X21. Your cores
are 0-5 (`swarm/sw run X21 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 0-5` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X21/`, run code only through `swarm/sw run X21`, no git, no installs, no network);
only you sync. Other lanes' scripts write into their own `runs/` directories: copy a script into `swarm/X21/` and change
its output path before running it.

## Why

Round 4 produced theorems that the report now states (Section `sec:round4` of `reports/quasisymmetry.tex`): local
rigidity near regular symmetric solutions for vacuum fields (X15) and for equilibria with pressure (X18), and
nonlinear rigidity at some exceptional symmetric points via a division argument (X17 Theorem 3, X19 at k^2 = 1/11).
The orchestrator's referee notes (`swarm/ORCH/referee_round3.md`, sections X15-X20) checked the main steps, reran the
certificates and verified the explicit fields and modes by hand, but read several geometric ingredients only in
outline. M17 played this role for round 3 and found a typo but no error. Do the same here, independently.

## Task

For each statement accepted as proved in the referee sections X15, X17, X18, X19, X20 (and X16 Theorems 5 and 9):
1. Re-derive the argument line by line from the lane's written proof (`theorem.md` and the files it cites). In
   particular: X15 `symmetric_geometry.md` (dim Sym_m = 2m + 6, the analytic extension section) and the family
   N_L (dimension 3L + 14, embeddedness, that it is exactly the set of stage-L jets with symmetric (L-2)-projection);
   X18's MHS versions (dim Sym_m = 4m + 5, N_L of dimension 5L + 13, transfer rank L - 3 at every symmetric second jet,
   the use of M19's symbol theorem, the germ corollary with K = u/a(p)); the germ and formal-germ corollaries (ideal
   membership, a^2 = sum c_j E_j); X17's division argument (the 30-dim family D of exceptional points inside N_10,
   `tail30.md`, `structural.md` S5; why h vanishes on D; the rank 15 of the divided equations modulo im J); X19's
   directional blow-up (`blowup_geometry.md` B1-B5) and the k^2 = 1/11 rigidity; X16 Theorems 5 and 9.
2. Reproduce the exact ranks independently: write your own assembly of the stage equations (Cartesian jets of the
   vacuum witness system, and of M19's MHS one-system) rather than importing the lanes' assembly code, and recompute
   the key ranks at a new prime: X15's 553 / 736 at its seeds, X18's 673 / 901, X17's 735 / 749 / 750 at the
   inverse-Gaussian seed, X19's 953 / +20 / +21 at k^2 = 1/11. Seeds may be taken from the lanes' seed files.
3. Report: for each statement ACCEPTED / GAP (with the precise missing step and whether it is fixable) / ERROR (with a
   counterexample or the failing computation). Typos and imprecise hypotheses too.
4. Write `swarm/X21/audit.md` (the audit, statement by statement), `swarm/X21/NOTES.md`, and `swarm/X21/result.md`.
