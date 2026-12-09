# Lane M173: Lean pilot P2/P3, kernel cost of integer determinants and resultants

**Rules:** `rules/LANE.md`; for Lean, `lean/README.md` (Running Lean, Forbidden). This is a measurement lane, like
M167's pilot P1: you prove no theorem of the project and write nothing into `lean/`; your files go to `swarm/M173/`.

## The question

Can the Lean kernel check the determinant and resultant steps of the certificate layer in acceptable time and
memory, and in which stored form? The answer fixes the format of these step kinds before track C writes their
checkers, and says whether the largest instances (N = 0's minors, M152's eliminants, M153's route A) are feasible.

## Sources

- The step kinds and their instances with sizes: `rounds/R19/formalization_plan/certificates.md`, kinds 7 and 8.
- The pilots as planned: `swarm/M153/scoping.tex`, Sec. 3.2 (route A) and "Pilot measurements" (P2, P3).
- P1's method, numbers and pitfalls: `swarm/M167/result.md`, `swarm/M167/REVIEW.md`, `swarm/M167/pilot/`.
- The frozen certificate format and its checkers, to reuse where they fit: `lean/QS/Defs/CertPoly.lean`,
  `CertCheck.lean`, their soundness proofs in `lean/QS/Lib/Cert*.lean`; design `swarm/M169/design.md`.
- Real instances: the files `certificates.md` names for kinds 7 and 8.

## What to deliver

Kernel time and peak memory against size for P2 and P3 on real instances, extrapolated to the full instances of
kinds 7 and 8; `native_decide` only as a comparison, in your own files. Which instances fit the workstation, which
need the cluster, which are out of reach, and what would bring them in. A recommendation of one stored form per kind
for track C, with the range checks it needs in the kernel. `result.md` in plain words, the measurements in a table.

## Setup

Cores 4-7, memory 6 GB (`SW_MEM_GB=6 swarm/sw lean M173 …`), time limit 3 h from 17:10. The cluster is open to you
(`rules/LANE.md`, Cluster; Lean and Mathlib are installed there: `swarm/ORCH/HOWTO.md`, Lean); run each command at a
small size on the workstation first. If 6 GB is not enough for a size you need, say so in your status line and ask
for the cluster.
