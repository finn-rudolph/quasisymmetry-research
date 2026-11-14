# X2 NOTES: general Theorem C / depth-three extension

STATUS (2026-11-14): active; protocol, search instructions, mission, M12 theorem/code/certificates read. No new mathematical claim yet.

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
