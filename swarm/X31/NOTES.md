# X31 working memory

Status: ACTIVE. Read protocol, search brief, mission, referee X8/X28/X30/M23, M23 theorem/result/notes and X28 reductions; inspected P2 NAE, X8 terminal code, M23 class engine and closure data. Formal expansions only; no field candidate.

## Work allocation and constraints
Parent handles independent closure and P2 E1-E5 cross-check of M23's three closed examples. Delegates (all writing X31 only, parent alone syncs): vacuum_flow (singular charts/restricted vacuum families); fifth_order (exact fifth-order class elimination); pressure_families (other MHS families/restricted classification). One heavy run at a time, coordinated by parent; fifth_order holds the first slot. Python only via swarm/sw run X31, SW_MEM_GB <=4. No network/install/direct git.

## Findings / caveats
- M23 closed_examples.json stores only 10 decimal parameter digits: its own closure_dx is 5e-10..9e-10, unlike earlier 1e-13 closure searches. Refine parameters before high-precision closure verification; this is a data precision issue, not yet a mathematical disagreement.
- For conversion from arclength s to toroidal angle phi (s=g phi, g=L/(2pi)): multiply G and iota coefficients by g; I and p_psi are unchanged. Test with P2's independent residual assembly and its rotating Cartesian frame.
- M23 eta scaling statement has a likely direction typo (delegate auditing); eta=1 actual computations unaffected.

## Next
1. Independent high-precision Bishop integration/root refinement, preferably interval certificate if feasible.
2. Build V1..V4 from class recurrence, independently insert into P2 NAE and check Fourier convergence of P4 residual; P5 obstruction via F4,D4.
3. Act on delegate results; keep hypotheses and exact/numerical evidence distinct.
