# X87 continuation · curvature poles with pressure

**Level 6 excludes every bounded-tilt, bounded-speed, bounded-spin curvature pole with \(l/x\to-1/2\), including both poles of X31's physical control.** Here \(k=\kappa\), \(x=-\sigma\), \(l=k'/(\nu k)\), \(z=(\tau-I_2)/\nu\), and \(J=x(0)=\pm i\) at \(t=1/k=0\). The local obstruction on any such algebraic lower orbit is
\[
 12[k^4]C_{52}+18J[k^4]C_{53}=\nu^3\ne0 .
\]
It holds for complex profiles, either sign of \(J\), and all choices of level-6 constants. The other bounded-spin residue is \(l/x\to-1\). It includes M23's class, which a separate five-coefficient local test excludes. The general residue \(-1\) remains open. [Bounded-pole proof and controls](bounded.md)

## Pole table from this continuation

| At a pole of \(k\) | Necessary conditions or exclusion | Evidence |
|---|---|---|
| \(x,l,z\) bounded | At level 5, \(J^2=-1\) and \(r=l(0)/J\) is \(-1\) or \(-1/2\). All three state functions have convergent series in \(k^{-2}\). At \(r=-1\), \(z(0)=0\). At level 6 only \(r=-1\) remains. | Exact symbolic rows, indicial and truncation certificates. The level-6 formula also matches two off-class Laurent jets in M23's recurrence. [Proof](bounded.md) · [Level-5 factors](bounded_residues.txt) · [Level-6 unit](bounded_six.txt) · [M23 checks](half_m23.txt) |
| \(x,l\) bounded, \(z\) divergent with \(z=O(k)\) | In \(w=1/(z+k^{-2})\), \(U=(z+k^{-2})/k\), the \(Q_2\) equation solves regularly for \(\dot l\) at every \(w=0\), including \(U=0\). Its boundary value recovers the previous pressure relation. Higher-level exclusion remains open. | Exact derivation from raw \(Q_2\). [Formula and proof](other_poles.md) · [Output](spin_edge.txt) |
| \(x,z\) bounded and \(l/k\to J/(2\nu)\), \(J^2=-1\) | Complex arclength is a local coordinate on the normalization of the axis-state field. \(k=2J/(s-s_0)+O(1)\), and \(x,z,l/k\) are analytic there. A quadratic pressure relation is necessary at the first speed resonance. | Exact indicial rows and algebraic Puiseux argument. Local coefficients through degree seven for the rows through level 5. [Proof and resonance](other_poles.md) · [Indicial output](fast_indicial.txt) · [Jet-table hash](fast_pole.txt) |
| \(x\sim aYk^a,\ l\sim Yk^a,\ a>0\) | Second recurrence confirms the earlier \(a>2\) determinant and the necessary profile relation at \(1<a<2\). At \(a=1\) the two tied lower rows imply \(\theta=2\) or \(2b_{02}-4b_{20}-\mathrm{pp}=169/4\), with \(\theta=\lim R/(Yk)\) for the chosen signed component. The smaller exponents and \(a=2\) still admit candidates. | Exact second-engine reconstruction and separate monomial valuation on the stated sectors. [Definitions and derivation](other_poles.md) · [Determinant and factors](reduced_pole_faces.txt) |

The universal bounded-spin assertions are new exact calculations, internally checked and awaiting referee grading. Boundedness in all three state functions implies \(J^2=-1\) directly from Riccati. Thus the first row can be used independently of the previous unbounded-sector classification. The earlier review graded the overall three-type pole table CLAIM. This continuation supplies complete second-engine matches for \(Q_2,C_{32},Q_3,\Xi,W_p,H,C_r,C_i\) on the signed and ordinary charts. It does not provide a new referee grade. [Earlier verdicts](REVIEW_1.md) · [Signed-chart comparison](reduced_m23.py) · [Exact transcript](reduced_m23.txt)

## Both controls at individual places

- **X31.** Its physical point passes the exact lower rows. Substituting its certified intervals into the general local formulas gives \([k^4]C_{54}=8.5093752800721121977665904\,10^{-5}\) with radius \(4.56\,10^{-31}\) at each infinity. The other three coefficients also agree with the earlier class calculation. [Local interval evaluation](half_control.txt) · [Earlier class coefficients](double.txt)
- **M23.** On \(A>1,\ F_4=D_4=0\) with real lower data and \(\nu\ne0\), the level-5 rows vanish at both infinities. At either one, the level-6 coefficients of \(k^4,k^2,1,k^{-2},k^{-4}\) already imply X31's characteristic-zero unit. The \(k^{-2}\) terms of \(C_{52},C_{54}\) first force both odd observable upper coordinates to vanish. The remaining coefficients recover the two profile-free equations and the two left-kernel compatibilities. This sharpens the accepted power window \([-40,8]\). The eliminant uses the previously verified rational Bézout identity. Minimality of the five powers is open. [Local derivation](bounded.md) · [Coefficient certificate](g0_local.txt) · [Bézout check](g0.txt)

## Structure and limits

After differential reduction by \(Q_2\), the bounded-spin chart has a regular boundary flow in \(x,l,z,\dot z\). Its first level-5 residue is proportional to \((r+1)^2(2r+1)\). At the simple root, two level-6 rows have incompatible affine conditions on the same scalar. At the repeated root the level-5 odd resonance also vanishes, leaving a single integer-power problem in \(h=k^{-2}\). This gives a concrete order in which to test the remaining jets. It leaves open whether every algebraic varying-curvature orbit is excluded at level 6. [Boundary equations](bounded.md) · [Odd-resonance certificate](bounded_one.txt)

Taking raw leading residues alone lost the obstruction because those terms vanish on the lower equations. Full symbolic products of the unreduced series also exceeded workstation memory in an initial full-speed calculation. Filtering products by series degree and solving the monic lower equations before each coefficient extraction completed the reported calculations. At fast speed, imposing the monic equations leaves integer resonances and profile compatibilities. No unit was obtained for that family through the orders studied. [Filtered recurrence](scaled.py) · [Fast residual orders](fast_pole.txt)

## Handoff

1. For general \(r=-1\) with bounded spin, continue the even series past the displayed leading coefficients. Eliminate the lower resonant jets and use the rank-seven upper-constant relations or local left kernels. Start with the powers tested on M23. A pilot through the next two powers should take roughly 1–3 hours on the four-core, 4 GB lane.
2. For divergent spin, use the unit speed coefficient to reduce \(C_{32},Q_3\) in the \(w,U\) chart before testing level 5. For fast speed, start from the included degree-seven table and eliminate the resonant jets before adding the four level-6 rows. Allow several workstation hours per family. An exact elimination exceeding 4 GB belongs on the cluster after a small-size run.
3. At unbounded tilt, the two \(a=1\) possibilities and the guarded \(1<a<2\) interval are candidates for level-5 and level-6 faces in the signed chart. The full reduced rows now have a second implementation for comparisons. The previously requested separate re-derivation of every zero-sector valuation chain was outside this pole calculation. No new equilibrium, restriction on transcendental curves or result on another beta branch is asserted.

All reported runs finished locally. There are no pending cluster requests. The continuation stopped on the context limit with the three-type exclusion incomplete.
