# Lean proof lane X250 · Mathematical simplifications in the pressure proof

Read the [pressure guide](../../lean-pressure/README.md) and
[rules for proof work](../../rules/lean/PROOF_LANE.md). This is a review
of the existing Lean formalization. Leave both Lean projects unchanged.

## Assignment

Find the places where a shorter mathematical argument could substantially
simplify the smooth pressure proof. Start with the
[dependency map](../../lean-pressure/DEPENDENCIES.md), English statements
and the proof of the main theorem. Survey the whole proof, including
finished sections and the outstanding branches. Then inspect the strongest
possibilities in the actual Lean declarations and their mathematical
sources. Consider ways to eliminate families of cases or auxiliary
objects, use weaker sufficient intermediate conclusions, or share a
mathematical argument across branches. Think independently.

The [R20 examples](../../rounds/R20/RESULTS.md#L80) illustrate the sort
of savings that interest the user. Keep all hypotheses and conclusions of
the published statement exact. Distinguish routes that work with the
frozen companions from those that bypass or would require changing one.
Consider what the potential saving would mean for both the main theorem
and the companions. Timing, memory engineering, code style and line count
are outside this review.

Write a ranked shortlist in `swarm/X250/result.md`. For each promising
candidate give precise Lean names, file references, the current argument,
the proposed mathematical replacement, what would disappear, what is
still needed and the most informative first test. Supply proofs or small
checks where available. Label speculative routes and state obstacles.
A brief coverage list should distinguish material actually inspected
from material skimmed or omitted. If a branch looks worth keeping, say
why. Report any mathematical gap promptly. No quota or pressure to find
a simplification. Share a high-value lead early in NOTES.md.

Work from the launch revision. The pending X226, X232, X233 and X249
batch can be inspected at 344b293. Identify which version you use.
Keep the report and any supporting work in `swarm/X250/`. Use untracked
scratch for small optional Lean probes. This review requires no package
audit, comparator, production changes or cluster job. A report replaces
the normal proof lane end check. Commit named files and run
`swarm/sw sync X250`.

## Setup

Astra xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/X250`. Time limit
5 hours from 2026-12-15 13:26 EST.

Use the cached build for any targeted probes. A fresh agent should be
able to trace your references. No expensive tests or new implementation.
