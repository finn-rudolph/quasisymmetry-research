STATUS 17:58 | now: done | since last: check.sh PASS on 25d4fee; ZeroHessianMoments.proof and ZeroHessianCircle.proof proved (axioms: propext, Classical.choice, Quot.sound); result.md written | next: none (orchestrator: comparator)

## State (for a fresh agent)

- `first_moment`, `second_moment` (`lean-pressure/QS/Proofs/ZeroMomentPhysics.lean`) are proved by
  `first_moment_assembled`, `second_moment_assembled` in the new upstream module
  `lean-pressure/QS/Proofs/MomentAssembly.lean`. See `result.md`.
- Import cycle avoided: `MomentForcingTrace` (M242) → `ZeroMomentTransport` → `ZeroMomentPhysics`. So the assembly
  uses `MomentForcing` (quartic_forcing_V/Z), `MomentTransverseOmega` (`fderiv_lapAccel_param`),
  `MomentTransverseRows` (`transverse_first/second`) and `ZeroMomentTrace` (`trace_identity`) only. The transitive
  closure was checked by a script.
- `Vλ = 0` at `η l` comes from `trace_identity` and constant energy `hE`, not from `binormal_current`.
- Frame: `t = deriv η l`, `n = Frenet.normal η l`.
- Cores 4-5, 4 GB: `SW_CORES=4-5 SW_MEM_GB=4 swarm/sw lean-pressure M251 ...` (no `.state/M251.cores` file).
- Check log: `check_25d4fee.txt`.
