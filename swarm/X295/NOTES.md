STATUS 06:02 | now: DONE Path.small_conic | since last: targeted build, Other test and four axiom reports passed at 74359f8 | next: ORCH integration, keep main JOBS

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
Both checks passed on 74359f8. See [checks.txt](checks.txt) for
the commands and [result.md](result.md) for proof and application.
No GAP or frozen changes identified. No outstanding checks in this lane.
