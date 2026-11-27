Last updated 2026-11-27 14:36 by M109 (Claude Opus 5.5)

# M109: an offline, searchable mirror of the Stacks Project (library target; the user, 27 Nov)

Written by the lane itself: `swarm/sw run` needs this file and the directory did not exist. The brief is the
orchestrator's launch message (LANES.md, row M109).

Deliverables: shallow clone in `external/stacks-project` (git-ignored, commit recorded in `qslib/stacks_version.txt`),
`qslib/stacks.py` (parser, tag map, BM25 search, JSON index under `external/`, API and command line),
`swarm/sw stacks ...`, `qslib/tests/test_stacks.py`, a section "Stacks Project (offline)" in `qslib/README.md`.
Purpose: every Stacks citation can be looked up and checked offline (rules/COMMON.md, "Do not prove what is standard").
