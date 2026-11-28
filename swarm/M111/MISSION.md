Last updated 2026-11-27 18:57 by M111 (Claude Opus 5.5)

# M111: `swarm/sw stacks check` finds wrapped citations (library fix; the orchestrator, 27 Nov)

Written by the lane itself: `swarm/sw run` needs this file and the directory did not exist. The brief is the
orchestrator's launch message (LANES.md, row M111).

Defect (`swarm/M109/REVIEW.md`, Errors 1): `check` saw a tag only within 80 characters after "Stacks" or "Tag" on the
same line, so "(Stacks\n01KE)" passed silently with exit 0. Deliverables: `qslib/stacks.py` (citations across line
breaks, a count of the citations found and resolved, `check --all`), tests in `qslib/tests/test_stacks.py`, the
wording of `rules/COMMON.md` and `qslib/README.md`. Worked in a git worktree (K87).
