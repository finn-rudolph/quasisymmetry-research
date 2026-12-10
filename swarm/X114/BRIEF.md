# Lean statement lane X114: formats for certificate kinds 9, 13, 15, 16 (R20, S2)

**Rules:** `rules/lean/STATEMENT_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Sources:** S5's inventory `rounds/R19/formalization_plan/certificates.md`, kinds 9, 12, 13, 15, 16 and
"Requirements"; `rounds/R19/RESULTS.md` §2 item 2. The models for checkers and their statements: M169's format
(`lean/QS/Defs/CertPoly.lean`, `CertCheck.lean`, `lean/statements/CertSound.md`), X93's branch checker
(`CertBranch*.lean`), M177's kinds 7, 8 and X99's kinds 10, 11 (`swarm/M177/`, `swarm/X99/`: BRIEF, result, REVIEW;
`CertMinor`, `CertElim`, `CertSeries`, `CertWeighted`). The consumers on `QS.N`'s tree and their sources:
- kind 9 (rank over a function field): N = 0's C5 (`NineRowsGenericFibre`; M160 `n0/branch9.py`, `X89/branch_rank.py`);
- kind 13 (irreducibility): dominance (`ThreefoldDominance`; M148 C4);
- kind 15 (the hierarchy from the PDE): `Hierarchy`; X103 proved most of it directly and left two named lemmas,
  `QS.Hierarchy.ResidualSeries.cubic_rows` and `quartic_rows` (branch X103, `swarm/X103/result.md`, under review);
- kind 16 (depth and order tables): `RadialDepths`, `CollisionBoundaryOrders` (M162, M165).

**Statements**, all **light**:
- First, for each of kinds 9, 13, 15, 16: is a format still needed, given how the proof lanes now go (X103 for 15;
  X112, running, proves the threefolds and may need 13 and 16)? Write the answer per kind in `result.md`; make a
  format only where a consumer needs one.
- For each kind needed: the stored form in M169's format and a Boolean checker for the kernel (new `QS/Defs/` files),
  and one soundness statement (a passing check implies what the certificate means, stated in the problem's own
  objects, never in the checker's). Witnesses: the checker accepts a real certificate or a real piece of one (data
  from a generator in `lean/gen/` that records the source sha256) and rejects controls.
- Kind 12 (symbolic exponents, M155's first-exponent charts, M158's fan): a design note only, in `result.md` (what a
  format would carry and check, and which consumer needs it); no Lean.
- English text first: one file in `lean/statements/` for the new kinds. Lean names and file names are yours.

**Decisions already taken:**
- Frozen files are imported, never edited: among them every existing `Cert*` checker and statement.
- No new certificates go through Python checkers: the Lean checkers replace them.
- Kernel only: nothing from `lean/README.md`, Forbidden. Before a kernel check of real data, lint it for the hash
  pitfall (`lean/README.md`, Data). A checker on generator-extracted data must not accept identities that hold for
  any data (an empty product, or the same polynomial with opposite signs): X106's referee found such vacuous sums
  (`swarm/X106/REVIEW.md` on branch X106).
- Running beside you, each in its own worktree: X112 (the threefolds), X113 (the regular leaves). None of you writes
  another's files.

**Small proofs:** witnesses, if the kernel checks them within your share.

**Setup:** cores 8-11, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X114` (branch X114), time limit 3 h
from the start your log gives. Memory is not a design constraint (`lean/README.md`): if a check needs more, say so
in your status line (`STATUS HH:MM | MEMORY: <which check, how much> | ...`).
