STATUS 04:41 | now: PAUSED for ORCH X295/application 33397932 at c17546c | since last: 33397480 cancelled before running, ORCH replaced it with the combined target | next: address Lean diagnostics, check four axiom reports

Use the original scale W throughout. Give X, α, l = Dβ + 2pβ,
q = (β+2T)²−2G and 1/K weights 1,1,2,2,1 and normal degree one.
Choose a largest scaled normal r. The norm G/W² is a unit since
u=p/W is small, x and a vanish, and the conic forces both t,b nonzero.
Thus 1/G is of normal degree two at weight zero. Verify the corrected
Q C M rows mod normal degree two directly by polynomial expansion.
Use QS.Spin.Lead with external scales W and r. Every derivative
increases ordinary weight by one and preserves normal degree.
Pass to Laurent series with its formal derivative. The leading u has
zero constant term and derivative −tb with nonzero constant term.
Divide there by u and apply IndependentClock.Direction.Normal.angular_rank.
No surface bound, no derivative at the given place, no new generated checks.

## RESUME HERE

Read AGENTS.md and follow the repository restart instructions for
your role. Reread rules/lean/PROOF_LANE.md, the full lean/README.md
including memory and data, lean-pressure/README.md, the current user
decisions in swarm/ORCH/WORKING_MEM.md, this lane's BRIEF and INBOX.
The deadline supplied at launch was 09:23 workstation time.
ORCH asked for a pause twice and kept the local Lean hold in force.
There are no local runs. ORCH manages the cluster request and its log.
The four new modules and swarm/X295/Axioms.lean are pinned at c17546c.
No Lean results yet. The pin passed git diff --check and a static scan
of new modules for forbidden proof holes.

* Check for the combined build result of X295/application. The earlier
  X295/rows at 1a8f0bc never started. See cluster/README.md for commands.
* Fix any diagnostics beginning in TransverseSmallConicRows, then Rank
  and Scale independently, finally TransverseSmallConic. No proof holes
  have been inserted. No GAP or frozen changes identified. In Rows the
  doubled radial and angular errors have normal degree two. In the M
  check the target subtracted is G/K times the homogeneous row, with
  D²α at normal degree one. The second derivative itself drops out
  because it is multiplied by α. Compare X226/ROUTE.md and companion
  20's IndependentClockDimensionNormal if any coefficient fails.
* When ORCH releases the hold use SW_MEM_GB=5 LEAN_NUM_THREADS=1 with
  swarm/sw lean-pressure X295 lake build QS.Proofs.TransverseSmallConic
  then swarm/sw lean-pressure X295 lake lean ../swarm/X295/Axioms.lean.
  If not released obtain another cluster check via ORCH only as needed.
  No audit or comparator for a pressure proof lane.
* Once checked write result.md and sync. The assembly can call
  h.small_conic q hw nw pole m hu a directly. Axioms.lean exercises
  precisely that call on the unpacked Fast.Other. No changes to
  TransverseInvPath.lean, other alternatives or shared proofs.
* The sandbox blocks Git index writes in swarm/sw sync. Commit the named
  files with the approved git commands and run swarm/sw sync X295 on
  the clean lane for the timestamp.
