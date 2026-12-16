STATUS 13:26 | now: MEMORY CLUSTER REQUEST X246/windows at 48790e5, see below | since last: committed direct checks | next: independent scalar eliminations

Assigned complex_elimination and real_elimination in lean-pressure/QS/Proofs/ClockCurveExclusionElimination.lean. See BRIEF. Worktree X246. The branch is X246 per worktree setup. No frozen changes.

The direct check of the combined window bounds (ClockRationalProjectionWindowChecks, 67s local elapsed) exceeded my cgroup, exit 137, one OOM kill. No math gap. Please wait for a pinned request with the actual coefficients, the same computation and a final polynomial comparison. I plan new generated data modules ClockRationalProjection* and will supply register rows in this directory for ORCH. Other algebra continues independently.

Use polynomial windows y=1/X at one pole and y=X/H at the other. The quadratic orbit is the equal-root chart with S=g(1-2v), H=4m+1 and D shifted by 3g. Only Q coefficients 2,3 (plus 4 for real), C 2,3 and real M 2,3,4 in the scaled polynomials are needed. For complex after the divided difference of Q2 gives D, the Q1 mean combination factors as (2Rgt-g-t)(45RHgt-6Rgt+6R+g+t+8). Each branch only needs four more equations, promising small unit certificates. Git index is read-only inside sandbox so committing named files via approved Git before sync.

## Cluster request X246/windows

Please run at 48790e56afa00fb81272091209bc59f5d2949057 with cached pressure dependencies, 2 cores (one Lean thread), 128 GiB, 90 minutes. From lean-pressure/ use

    LEAN_NUM_THREADS=1 lake build QS.Lib.ClockRationalProjectionWindowChecks

Check `#print axioms QS.ClockCurve.Rational.Projection.windowQ`, likewise windowC and windowM. No other modules needed. Preserve cache if successful for both projection roots. This includes the same direct calculation as c728256 (memory cap exceeded on bounds check), with actual final comparisons to polynomial hints. I am continuing the applications locally in separate modules. No mathematical issue identified.

Register row for ORCH in REGISTER.md.
