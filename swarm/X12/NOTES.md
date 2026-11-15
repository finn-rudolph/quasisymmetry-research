# X12 memory

Status: active; protocol/brief and referenced referee decisions read. No result yet.

Scope: vacuum C=u.B=1 witness jets, stage 10, rank-two invariant stratum. Only X12 files may be written; Python and git/bulletin through swarm/sw.

Accepted inputs: X3 certificate is a real nonsymmetric stage-9 jet on U, with a 33-dimensional local family. X7's rank-one symmetric examples do not address U. X10 makes U relevant on analytic vacuum toroidal shells. Stage-10 overdetermination remains a count.

Round 1: implement exact variable-projection Hessian using all rows, affine cutoff high levels>=6. Fix B0 and residual rotation gauge but release physical u_perp amplitude. Normalize magnetic Hessian to one. Add hard checks for G, invariant cross and low-degree magnetic Killing singular ratio; record which boundaries bind. Verify Hessian against differentiated gradient before running Newton searches. Read-only imports from X3/M16/X7.

Next: finish Hessian/guard derivative implementation; check numerical derivatives and positive stage-9 control; run sequential stage-10 searches from certificate, original M16 branches and fresh nearby stage-9 points. No long run is active.

Round 1 result: exact affine-envelope Hessian derived with complete proof in hessian.md; newton.py implements it and hard feasible guards (including K3 magnetic symmetry ratio). check.py passed: objective Hessian FD relative error7.7e-9, guard Hessian2.4e-10, independent X7 K3 agreement to roundoff. Numerical implementation CLAIM; calculus identity LEMMA. First stage10 run cert10 is active (budget350 iterations, timeout1800) from X3 certificate; output runs/cert10.txt. Next: inspect whether hard guards bind, then independent branches/fresh stage9 points.
