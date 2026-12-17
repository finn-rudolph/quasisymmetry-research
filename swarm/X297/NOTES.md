STATUS 07:31 | now: REQ ORCH X297/rows at df4893c | since last: shared profile formulas and both local degree-two checks passed | next: soundness, signed conic and witnesses

## REQ ORCH X297/rows

Please submit the direct recurrence check at
`df4893c01d048a5106dc329c9ce6ac73406c35e2` with the X296 dependencies
already shared, 2 cores, 128 GiB, 4h. From lean-pressure/ run

```sh
lake build QS.Proofs.ClockLinearExampleChecks
mkdir -p scratch
cp ../swarm/X297/checks.lean scratch/X297checks.lean
lake lean scratch/X297checks.lean
```

Please preserve and share the matching cache for assembly. No new data
files. X165’s rational functions are included directly. As in X296,
reconstruct once and reduce by the conic equation before substitution.
At k = 2n the two nonzero tests of 28 are n³ times rational numbers
using n⁴ = (56/243)² / A². The other four columns vanish as identities
in k and z. I will check all the proofs with the Boolean results as
parameters while the job runs.

X296 and X303 modules received as in INBOX. AGENTS.md applies on
handoff. ORCH resumes with swarm/ORCH/WORKING_MEM.md, the repository
rules and both complete Lean guides including memory and data policies.
