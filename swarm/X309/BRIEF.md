# Lean proof lane X309 · Smaller isotropic check for 13 and 20

Read the rules in rules/lean/PROOF_LANE.md and both complete Lean guides.
Apply the current user decisions in swarm/ORCH/WORKING_MEM.md.

## Assignment

Implement the easy change X271 identified for the X292 check.
See `git show 0f9955c:swarm/X271/memory.md` and the implementation
at `git show 121be98:lean-pressure/QS/Proofs/AlgStarDirect.lean`.
The original successful check used roughly 727 GB in job 33402889.
The repeated check with regrouped inputs in 33419056 has already
crossed the user's threshold. It runs separately as a fallback.

Use the supplied `0607579` inputs. Scope is QS.Proofs.AlgIsotropicCheck
and your lane folder. Preserve the theorem, hypotheses, applications
and all frozen files. Do not import the large X271 proof. If needed
coordinate a common small helper with ORCH. Check a small example and
the logical steps locally under the shared lock. Send ORCH a targeted
cluster request in NOTES.md with the exact source pin and axiom check.
Pause after the request. No prolonged optimization. If no easy fix
works, explain the alternatives for the user and pause. Give the
initial decision within a few minutes. Follow the pressure guide
for final checks after the full calculation.
