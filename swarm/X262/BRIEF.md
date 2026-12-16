# Lean proof lane X262 · Pressure input tables and size-based file divisions

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` for conventions and
`lean-pressure/README.md`. **Pressure only.** Do not inspect or edit (N).
The user wants mathematical units to determine the source files. Implement
a clean replacement for arbitrary sizes, without changing frozen files,
claims, checks or proof obligations. Small proofs for the change are allowed.

## Assignment

1. Consolidate the inputs to `QS.PressureInput.c43_input`. Start with
   [M213](../M213/result.md), [M220](../M220/result.md),
   `lean-pressure/gen/pressure_quartic_tables.py` and
   `QS/Lib/PressureQuarticTables.lean`. A and B have arbitrary halves.
   M213 records that S and Wv were divided for a 2 MB limit. Choose the
   natural grouping and implement it in the generator and its consumers.
   Verify the exact reconstructed tables, scales and order. Check if any
   intermediate tables are unused before retaining them. Preserve the keyed
   proof, unless direct evaluation removes substantial complexity at a
   reasonable measured cost. Avoid incidental changes to the eleven Key
   sources, the pinned toolchain and the cluster infrastructure. Check
   replay entry points under `cert/` too. X254 handles statement 23.
2. Check the other existing generators under `lean-pressure/gen/` and
   their outputs for the same problem outside X254, X257, X261 and
   statement 14. In particular remove the size assertion and the optional
   experiment's arbitrary byte partitions in `rowlift_cert.py`. Do not
   change the semantics of its block experiment. Check any remaining
   numeric file groups against their actual mathematics. Change those
   whose boundaries are driven by size. Leave natural proof structure
   intact. Report the reason for any ambiguous group retained. Keep
   unrelated experiments and historical reports intact.
3. Check regeneration, imports, affected modules and axiom dependencies
   including `c43_input` and `inputIdentification`. Use the cluster for
   large builds. For a register replacement provide `swarm/X262/REGISTER.md`
   with the new rows, commands and hashes and a separate list of the removed
   paths. ORCH owns `STATEMENTS.md`. Leave `CALCULATIONS.md` to ORCH, send
   any suggested summary. Use named paths and sync. Report before and after
   counts as evidence only, with the mathematical reason for each grouping.

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X262`. Time limit
5 hours from 2026-12-16 14:14 EST.

For a short paper and website, keep the argument easy for a fresh agent
to trace through named lemmas. Before expanding a family of cases, look
for a mathematical shortcut. For a large new certificate family outside
your assignment, derive your result from the precise named obligation
and hand off its inputs, guards, source, consumer and first test to ORCH.
Apply this to inherited algebra too. First decide whether any large
generated files are actually needed. Prefer direct checks from the inputs.
Remove intermediates and splits kept only for old workstation memory
limits. Explain why any large family still needs to be generated.
There is no file size limit. Do not split files for size.
Keep small checks with their argument. Any module prefix
restriction above applies to Proofs and Lib. Use lean-pressure/QS/Data/
for all bulky generated tables and checks, with generators in gen/
and register rows coordinated with ORCH. Point from the mathematical
lemma to the checked identity and generator. Preserve verified inputs until the replacement passes.
Use the pressure guide's targeted end checks. No lane-wide audit or
comparator. Use cached dependencies. Work on the conceptual
proof and certificates that naturally fit. Do no memory engineering for
local limits. For larger builds preserve sources and exact commands,
commit your work, request a cluster run and return PAUSED if blocked.
The local cap is for scheduling only. A few hundred GB per job on an
academic cluster is acceptable. Alert ORCH before costly memory work.
Choose the simplest version that passes. Test a large direct identity
on the cluster before splitting a calculation. Optimize only when a
real obstacle to verification appears.
