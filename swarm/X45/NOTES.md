Last updated 2026-11-26 22:47 by X45

Status: D1 and bounded-low residual equations checked. FIBRE and WALLPK submitted. Drafting theorem and testing the double-zero guard.

rows_q.py computes all affine rows in Cartesian harmonic coordinates over Q. audit.py verifies equality of all 28 old rows to M56, all five U35 coefficients over Q, total high degree <=1, E5/4+P3=g X, Omega integral; audit.txt. M63's polynomial fifth obstruction is 2240hs times the rational functional. Its first coefficient uses Omega(0), since Omega has a g term.

Write k0p=k0+3hg e8_3, w=e6_2, t=e7_1, y=b+w k1+t k0p. b has 12 entries. Set V=30g t+kappa w, U=g w. Stage 9 becomes A_short b + V e401 + U (A k1-kappa e401)/g = -F0. At g=0 this 14-column system has a full unit minor on hs nonzero, independent of kappa (rank.py, rank.txt, row 8,121). Thus b,V,U are ALL integral. Previous rank 12/13 follows separately. For i<=4, B_i=dF_i k0p/(30g), J_i=(kappa dF_i k0p-30g dF_i k1)/g^2 on stage 5 (use P3/g=X). F_i=F_i(b)+V B_i-U J_i/30. In F5 introduce T=w P5 integral by its equation, with g T=U P5. Reduce at g=0. Generate R1 with kappa=0, R2 with P5=0; use F1..4, stage 9 and U P5=0, and report role of T. See cluster/README.md FIBRE for the independent R3 jobs.

M71 Fact E only gives a chi-only jet. M64 syzygy integrates the missing degree-8 bracket/divergence residual with a homogeneous degree-9 multiple of B cross grad F for the 11-to-10 implication. Write the proof in theorem.md. Also work R4 and D3.

R2: wall.py builds the special fibre. The PK system with P5=0, kappa!=0 is a unit on the test line (cal_PK2.txt); requesting WALLPK. Without the kappa guard, P, KU (kappa=U=0) and even KUV (V=0 too) all have exact non-unit positive-dimensional fibres on that line. Next: distinguish genuine double zero from higher order, full stage-10 witness conditions versus the five necessary ones, and h-corner escape. No global exclusion follows from the line. R3 FIBRE setup and array registered.

R4 corner.py finds an exact compensating e7_5 column at h=0 for all g; its F4 derivative at the crossing is 7680 s(4e3_3 s-3e3_0). This excludes poles of this column when g²t is small on the unit minor locus. D3 transfer.py checks every raw h0 equation at 65521 up to units on g nonzero. R1 double.py generates five-obstruction and genuine stage-10 tests, plus both wall branches, with and without the AX0_2 guard W2=[x²]W. Test their native fibres at (3,7) and calibrate the native stage-10 and two guarded branches before a cluster request. Both WALLPK plane jobs submitted (30668864/5).
