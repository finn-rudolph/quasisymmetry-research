Last updated 2026-11-26 18:45 by X43

Status: phase 1 started. No cluster jobs requested. The prior-art computations in prior/results43.txt are inputs to this lane.

First check the exact-linear-algebra (n1) inputs at both primes. In parallel with reading the structural sources, inspect the integral presentations for a direct obstruction or a reduction before commissioning large plane bases. Record the hypotheses of every transfer and the distinction between the boundary cover and actual p-torsion.

(n1) returned [1] at both primes with explicit exact sparse linear algebra on the k2 g4 input. See n1.txt. Internally checked, same msolve solver as the prior check. Next test the toric transforms and the characteristic-zero transfer.

The contraction method in work/contract.py takes (J : theta^k) and eliminates the chart variables in Singular. It reproduces M83's entire degree-8 rtT generator, double factor included, after regenerating the guarded line and running the cluster driver end to end (linecontrol.txt). In two parameters the contraction need not be principal. PLANEBOUND is ready for the thick units and plane corners, with hashes for each independently scheduled weight. Local work continues on the T2 transfer, e-divisor and base boundary. The local rtT and a2thin runs are outside PLANEBOUND.

transfer.md and plane.txt contain the exact flat base change, the valuation cover, every order-one wt chart identity, a complete mod-65521 test for the dimension jump (two ample sections per test), the exact-linear-algebra plane certificates for crt and a2thin, and the three base-face probes. The a2vwt order-4 T1f request is now redundant on the localized locus. The contrast between the actual dimension jump and crt's nonhomogeneous cubic matters for pricing the residual curves.

base.md formulates (c1)-(c3) including simultaneous jet escapes. The generic affine faces at all three finite guard walls have dimension four. Bounded jets at base infinity in G=1 are excluded except at 0,-1/8,1/2 (walls.txt). Rechecked the dimension-jump bound in Singular, independently substituting the native exact line input into the six section patches, internally checked. Bs exact generic basis has 15 rows, vdim 20, 361 s/135 MiB including verification. Bn and p-validations in progress. The e-projection has a degree-20 resultant factor in m, degree 66 total, character under test.

The e-projection m=nr3/s1v has a degree-20 factor F(m,h,g) of total degree 66, with generic leading coefficient of degree 46. At (13,11), m is primitive and F(m)=0 on the length-20 native fibre. The projection discriminant has degree 2128 on a test line with double factors. ECRIT measures the actual exceptional locus for Lemma E (relative tangent, includes vertical components), which affects the phase-2 price. Work on the intrinsic flatness test and the line's corner classes does not depend on this answer.
