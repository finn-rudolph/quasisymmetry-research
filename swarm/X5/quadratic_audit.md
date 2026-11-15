# Quadratic tangent audit at the exact regular seed

Evidence level throughout this note: float64 CLAIM using AD derivatives, with
explicit numerical controls. No interval or exact finite-field certificate.

At the negative-v exact seed, stage11 leaves five low tangent directions. Three
are derivatives of the explicit analytic family with respect to (v0,alpha*r0,k).
They are independent and satisfy the numerical tangent equations. Their
orthogonal complement in the five-dimensional low tangent has dimension two.

For F(y)=0 and a tangent v with Jv=0, an extension y(t)=y+t v+t² a/2+... must obey

    J a + F''(y)[v,v]=0.

Thus W^T F''[v,v]=0 is necessary and sufficient for a second-order correction
whenever W spans the exact left kernel of J. We construct W by affine elimination
above level6 and low-row elimination, then orthonormalise it. No assumption that
the stage11 solution set is smooth is made for the stage12 calculation.

At stage12 the high matrix is1169x1119 with rank1077 (gap8.70 decades); its92
compatibility equations have differential rank49 on the54-dimensional tangent to
Z6 (gap8.31). Hence the full Jacobian has a43-dimensional left kernel and a
five-dimensional low tangent. Numerically ||W^T J||=3.2e-12 and ||J V||=1.4e-13.
All analytic-family and mixed quadratic controls tested have norms<=1e-13.

On the two extra directions v3,v4, write v=a v3+b v4 and collect the three
coefficient vectors Q=[W^T F''[v3,v3],2W^T F''[v3,v4],W^T F''[v4,v4]]. At stage12:

    singular values(Q) = 2.7896e-6, 6.4994e-14, 8.9705e-15.

The dominant scalar quadratic has coefficients (-.697478,-.709020,-.103994)
in (a²,ab,b²), with matrix eigenvalues(-.863049,+.061577). It is indefinite.
Both real null slopes b/a=-5.625742,-1.192187 leave the complete43-vector
quadratic residual at9.7e-15 /3.9e-14. Stage11 independently has the same
rank-one indefinite pattern (different tangent basis), with signal1.42e-6 and
other singular values<=1.21e-13.

Consequently neither stage11 nor stage12 supplies a second-order exclusion of
all extra tangent combinations. This does not imply a nonlinear branch: cubic
and higher compatibility may obstruct them. High affine-fiber lift choices do
not supply additional low directions; this calculation uses a fixed lift and
includes the full Jacobian cokernel. The controls check sensitivity to the
known analytic family, not arbitrary higher-order existence.

Files: `seed_quadratic.py`, `seed_quadratic_full.py`, `runs/seed_quadratic.txt`,
`runs/seed_quadratic_full12.txt`, and the corresponding coefficient/direction text
files. `pinned.py` attempts finite-amplitude continuation with three family
coordinates and one transverse amplitude fixed, so it cannot simply return to
the known three-parameter family.
