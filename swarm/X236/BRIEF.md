# Lean proof lane X236 · Cache direct dependencies in the pressure check

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X236`. Keep the vacuum project intact.

## Assignment

Implement the reviewed optimization in [X230](../X230/REVIEW.md)
for pressure only. Follow the adoption guidance. Keep the existing
check available as a baseline. Replace only the pressure-side
`check.py` symlink with a regular file by atomic rename, never
write through a symlink. Track the upstream digest and give a
simple, reproducible way to verify that the differences from the
baseline are exactly as intended. Leave the vacuum project, shared
scripts and tests, check launcher, imports, build and mathematical
sources intact. No persistent cache. Do not alter the axiom collector
or narrow coverage. The separate cycle diagnostic belongs to X235.

Preserve the original output on valid inputs. Reject incomplete
or inconsistent audit output and test the failure paths. Check the
integrated entry point, planted test cases, X230 controls and full
audit parity on a single build. Keep evidence of byte comparison,
time and memory, with the limitations. If the safe adoption conditions
cannot be met, keep the pressure checker unchanged and report why.
Use `swarm/X236/` for evidence and small support files. Document
use in the pressure guide. No other tracked changes.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Use the parity test above in place of the generic end
check. No comparator. Commit named files and use
`swarm/sw sync X236` for the lane files.
