# X2 NOTES: general Theorem C / depth-three extension

STATUS (2026-11-14 18:41): active; found a smaller candidate proof obligation: the last Raychaudhuri residual has no t^4 term and its t^3 coefficient is transverse harmonic. Exact evidence so far, not a universal proof.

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
