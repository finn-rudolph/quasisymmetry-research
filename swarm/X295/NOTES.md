STATUS 05:55 | now: running the targeted build with the shared lock | since last: resumed on cores 0-1, repaired Grade binders and simplifications | next: check rank, scales and application on Other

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

## Checks on resumption

Follow AGENTS.md as appropriate for the role. Read the rules and
lean/README.md including memory and data, the pressure guide from
6ce09a5, user decisions in working memory, this lane's BRIEF and INBOX.
The resumed deadline is 10:34 workstation time, cores 0-1, 5 GB.
ORCH stopped duplicate cluster job 33397932. Local hold lifted.
Use the targeted command prefix before each Lake check

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X295 lake
```

Append build QS.Proofs.TransverseSmallConic then separately
lean ../swarm/X295/Axioms.lean. No package check or comparator.
See scratch/r2.log for the current attempt. The earlier r1 identified
two Nat.add_zero simplifications needed in Grade.minus and Grade.frac.
No GAP or frozen changes identified. Keep main JOBS at integration.
