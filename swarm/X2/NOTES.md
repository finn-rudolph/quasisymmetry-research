# X2 NOTES: general Theorem C / depth-three extension

STATUS: COMPLETE. D3 and general-form Theorem C proved in `theorem.md` (pending independent referee review). Both full prime certificates, both symbolic certificates, and both cached-background replays passed. All runs exited. Final summary: `result.md`.

## Scope and established input
- Write only in `swarm/X2/`; all Python and git/bulletin operations through `swarm/sw`.
- General class-(c) normal form: unknowns E,F(psi,s,t), Lambda,c(psi,s), data b,w,p'. M12's accepted Boozer-form theorem and depth-two argument are inputs.
- Target: at every solution jet near seeds A,C,D, six independent degree-(N-2) leading parts extend to degree N (N=9). The top-three kernel target is **36**, not 37 (the mission's prose has a typo; 37 is top FOUR). Seed top1..4 = 17,30,36,37.
- Exact finite-field samples are evidence, not a universal proof or evidence of a real nonsymmetric solution.

## Files read
`swarm/M12/{theorem.md,NOTES.md,m12lib.py,depth3.py,soljets.py,certify.py,certify_p*.txt}`; relevant M12 referee entries located in `swarm/ORCH/referee_round3.md`.

## Next round
1. Verify dependence of top-three matrix on low background jets; reproduce the six-dimensional leading space at seeds and truncated solution jets at two primes.
2. Seek a structural dimension bound via the pure-gauge (zeta) representation and the degree-two extension obstruction. Identify differential relations defining surviving potentials, rather than relying on rank samples.
3. Write a complete proof if obtained; otherwise record precisely the obstruction and useful negative results. Do not claim the general theorem without D3.

## Round 1: obstruction structure (exact finite-field CLAIM)
- `obstruction.py` solves the first extension jointly (curvature + Raychaudhuri), then the second curvature extension, allowing t-degrees 2 and 4 respectively. It computes the remaining Raychaudhuri residual R and the residual O from middle-level symbol freedom.
- N=9, p=33554393, seed A and nonsymmetric truncated solution jet (`soljets.background(2,9,rng(5))`): leading X has dimension 12; O has rank 3 and only a t^2 component beyond t-affine; R has ranks 7 at t^2, 2 at t^3, and vanishes at t>=4. Thus the joint high-t image has rank 9 and six leading parts survive. Top kernels reproduced: 17,30,36.
- At seed A the t^3 coefficient is annihilated by the frozen transverse Laplacian E0*d_pp + 2*F0*d_ps + ((b0+F0^2)/E0)*d_ss (exact). Its space therefore has dimension <=2. If this and t^4 cancellation hold universally, a dimension bound proves D3: dim X=N+3; high residual space has dim <=(N-2)+2=N; subtract the 3-dimensional O image, giving >=6 survivors.
- Matrix top-three block depends on background coefficients only through degree 3 (verified by truncation at both backgrounds; degree 2 is insufficient).
- M12 `S3.trunc` has a mask-shape bug when the requested order differs from storage order; X2 uses a local truncation, does not edit M12.
- Outputs: `runs/ob_seedA_p33554393.txt`, `runs/ob_sol5_p33554393.txt`. No assertion about actual nonsymmetric solutions follows from these finite jets.

Next: repeat harmonicity and cancellation at a second prime and nonsymmetric jets; derive them as identities from the pure-gauge/flatness constraints.

## Round 2: symbolic cancellation on a stronger leading subspace
- Second prime p=67108859, nonsymmetric solution jet rng(5): all counts reproduced, including transverse harmonicity of t^3. Output `runs/ob_sol5_p67108859.txt` (background cached locally).
- Instead of proving harmonicity for every leading element, restrict to a0.zeta0=0, a0=(B.grad)B at the base point. For t-independent zeta0=(rot chi,f), the usual Ray symbol only asks Lap(a0.zeta0)=0. The stronger condition removes two dimensions, giving dim X0=m+3 for leading metric degree m=N-2.
- `symbolic_high.py` uses B0=e_z, a0=(1,0,d), arbitrary trace-free first jet M and arbitrary relevant second jet Q, f=-chi_y/d. The first correction is zeta1=z^2 U+z V+W, U from M12 5b, V_perp=(f,0)+rot eta. The next correction is obtained by integrating the exact allowedness equations. Computed identically over Q(M,Q): div(zeta2) at z^4=0, Ray residual R4=0, and R3=-5*d_x G, where G=[z^3]div(zeta2). Thus a divergence-free curvature lift has R3=R4=0 on X0. `runs/symbolic_high.txt`.
- Candidate proof count: residuals now lie only in t^2 times binary degree m-1 polynomials (dimension m), modulo t-affine terms. Middle symbol freedom has a 3-dimensional obstruction image in this space. Therefore >=(m+3)-(m-3)=6 leading elements extend.
- Still checking: coordinate/truncation invariance; complete curvature-lift lemma; that ignored lower-z integration terms cannot alter R3; middle-symbol residual support <=t^2; nondegeneracy and over-Q certificate at seeds. No D3 claim until these are written and checked.

## Round 3: full proof and seed audit
- `theorem.md` supplies an invariant description of M_N, a curvature-lift lemma (previous Ray equation is exactly partial_z^2 of the next divergence defect), the X0 first extension, the explicit cubic-cancellation recurrence and compact G formula, and the dimension bound 36.
- Count improved: no separate rank-3 middle-image theorem is needed. Pair space has dimension >=10+16=26; residual quotient has dimension <=7; top full symbol has dimension >=17. Hence top-three kernel >=26-7+17=36.
- Arbitrary lower-z W1,W2,f1 included in `symbolic_high.py`; still R4=0, R3=-5G_x. Additional compact identities added for the final rerun: U=-zeta0_x/2, [z^4]zeta2=zeta0_xx/8, explicit G.
- `runs/certify_p33554393.txt`: ALL CHECKS PASSED at seeds A,C,D and nonsymmetric solution jet rng(5). Full ranks 507 (seeds), 512 (truncated jet); top kernels 17,30,36; affine Ray ranks 15,17; X0 dimension 10 and exactly six survivors; these span precisely the full depth-three leading space. Nondegeneracy checked. Potential annihilators printed and contain relabelling potential psi^8.
- The general theorem uses N=9: a safe hypothesis is adapted **11-jet / C^12**, not the Boozer theorem's 9-jet / C^10. The over-Q argument uses the structural 36 bound plus seven relabellings to prove full kernel >=43, then the modular rank gives <=43.
- Current running process: `certify.py`, p=67108859, output `runs/certify_p67108859.txt`. Poll to completion. Then rerun final symbolic assertions, audit proof/certificate details, sync the proved statement, write result.md and stop.

## Round 4: final verification and scope
- Both `runs/certify_p33554393.txt` and `runs/certify_p67108859.txt` end ALL CHECKS PASSED, seeds A,C,D and nonsymmetric truncated jet each.
- Final `runs/symbolic_high.txt` proves all five identities, including the compact G formula, with arbitrary lower W1,W2,f1 retained. `operator_identity.py` independently proves the underlying Raychaudhuri identity for arbitrary B and symmetric h, retaining the trace Hessian term (`runs/operator_identity.txt`, literal zero).
- Cached-background replay now explicitly rechecks all solved Ricci/Ray coefficients, not just the matrix ranks. p=33554393 replay passed; p=67108859 replay running in `runs/ob_sol5_p67108859.txt`.
- Proof audit tightened the theorem to C^12 **adapted normal-form coefficients** and an adapted 11-jet, on grad p!=0, B!=0, a.B!=0, a_perp!=0 and the stated symbol-surjectivity neighborhood. Only an upper bound of 30 on the top-two kernel is needed to infer six leading parts; no extra universal equality is assumed.
- Analytic continuation proved in theorem.md Section 9 for the same global affine Killing field on a connected domain; invariance of a separately chosen domain under the entire flow requires its own boundary/domain condition.
- Protocol note: two final cached replay processes briefly overlapped after a poll returned a still-running session; the earlier process was immediately polled to completion (a few seconds). No further concurrent runs launched. All edits remained in X2 and all Python used the helper.

Final: both replays exited successfully; `result.md` written. Suggested referee focus: curvature-lift lemma (Section 3) and cubic identity/dimension count (Sections 5-6). No computations remain running; lane finished after final sync.
