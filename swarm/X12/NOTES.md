# X12 memory

Status: active; protocol/brief and referenced referee decisions read. No result yet.

Scope: vacuum C=u.B=1 witness jets, stage 10, rank-two invariant stratum. Only X12 files may be written; Python and git/bulletin through swarm/sw.

Accepted inputs: X3 certificate is a real nonsymmetric stage-9 jet on U, with a 33-dimensional local family. X7's rank-one symmetric examples do not address U. X10 makes U relevant on analytic vacuum toroidal shells. Stage-10 overdetermination remains a count.

Round 1: implement exact variable-projection Hessian using all rows, affine cutoff high levels>=6. Fix B0 and residual rotation gauge but release physical u_perp amplitude. Normalize magnetic Hessian to one. Add hard checks for G, invariant cross and low-degree magnetic Killing singular ratio; record which boundaries bind. Verify Hessian against differentiated gradient before running Newton searches. Read-only imports from X3/M16/X7.

Next: finish Hessian/guard derivative implementation; check numerical derivatives and positive stage-9 control; run sequential stage-10 searches from certificate, original M16 branches and fresh nearby stage-9 points. No long run is active.

Round 1 result: exact affine-envelope Hessian derived with complete proof in hessian.md; newton.py implements it and hard feasible guards (including K3 magnetic symmetry ratio). check.py passed: objective Hessian FD relative error7.7e-9, guard Hessian2.4e-10, independent X7 K3 agreement to roundoff. Numerical implementation CLAIM; calculus identity LEMMA. First stage10 run cert10 is active (budget350 iterations, timeout1800) from X3 certificate; output runs/cert10.txt. Next: inspect whether hard guards bind, then independent branches/fresh stage9 points.

Round 2 notable result: extension_certificate.py passed with Arb120 digits. Universal symbol rank<=171 proved in extension_certificate.md; a172x172 augmented minor stays strictly positive for EVERY lower coefficient in the raw infinity box of radius1e-7 about X3's certified center (radius1e-6 test inconclusive). This PROVES nonextension of the particular accepted stage9 jet, and a small neighborhood, with arbitrary new high coefficients. Evidence CLAIM, validated computer-assisted certificate with written proof. Files runs/extension_certificate.{json,txt}. Not a theorem on the full33-dim family.

Search update: scipy trust-constr350 iterations and dense Newton350 both ended; neither stationary. Last saved residuals roughly1e-3 and2.5e-4 with inactive hard guards. Final JSON serialization hit a NumPy int bug (fixed), so recover.py will archive last COMPLETE checkpoints explicitly (not the lost endpoints). Dense solver uses exact sphere retraction and dense indefinite trust eigensolve, with small log barrier and hard feasibility. Next: recover checkpoints; fresh random tangent stage9 points; multiple hard-guard runs and continuation.

Round 3 in progress: fresh9.py found three random tangent perturbations of the accepted stage9 family with weighted residuals2.95e-13,8.76e-13,6.82e-13; all retain rank-two diagnostics. They are numerical new points in the SAME component, not independent global branches. old27 dense Newton (600 iterations) is active and decreasing slowly from2.47e-6; guards still interior. Added manifold.py to keep all stage9 equations satisfied and optimize the level10 affine high fiber; it specializes X5's Lagrange/Schur Hessian. check_manifold.py must pass before using this solver. Added interval dual solve to extension_certificate.py to derive a uniform raw residual lower bound; rerun pending after old27 ends.
