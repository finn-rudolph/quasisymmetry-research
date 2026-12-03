# When the equipotential Hessian supplies no forcing

**Evidence.** CLAIM, analytic argument with proofs, pending review. This gives a condition under which the mixed and evolution equations together are incompatible with varying strength in vacuum. It also treats the central-return exception to the core-only criterion when the extra condition holds on a whole shell.

Use \(s=\chi,\ E=|B|^2,\ Z=B/E,\ N=E^{-1/2}\) and \(q\) for the induced metric on a level of \(\chi\). Let \(D=(\operatorname{Ric}|_{n^\perp})^\circ\) and let \(C=\operatorname{Ric}(n,\cdot)|_{n^\perp}\), with \(n=B/\sqrt E\). Assume compact regular flux tori in the full vacuum bundle. Its projected \(Z\) flow is nonvanishing on each base circle and is autonomous.

**Proposition.** Suppose the trace-free endomorphism \(U=[q^{-1}(\operatorname{Hess}_q N+N\,\operatorname{Ric}|_{n^\perp})]^\circ\) vanishes on a regular shell. Then the equipotential foliation is umbilic there. If \(C=0\) also, the strength is constant on each flux torus. In particular a varying-strength shell with \(C=D=0\) must have \((\operatorname{Hess}_q N)^\circ\ne0\) somewhere.

In coordinates moving with \(Z\), (6) in [propagation.md](propagation.md) says that the determinant-one transverse metric satisfies
\[
 (H^{-1}\partial_sH)'=0,\qquad H(s)=H(0)\exp(sS)
\]
along a material line, where \(S\) is trace-free self-adjoint at \(H(0)\). Any \(S\ne0\) has opposite nonzero real eigenvalues and gives exponential growth.

To bound growth directly on the given shell, use \(K=\partial_s\) in fixed bundle coordinates. The horizontal projected motion is the autonomous circle field \(b/E\). Near any fixed regular torus choose flux and angle coordinates \((I,\theta)\) so this field is \(\nu(I)\partial_\theta\). Construct \(\theta\) by normalized travel time around the base circle, with a smooth local section. The full \(Z\) flow in these coordinates is \((s,I,\theta)\mapsto(s+\tau,I,\theta+\nu(I)\tau)\). Its transverse derivative and inverse grow at most linearly in \(|\tau|\), with determinant one. The physical transverse matrices and their inverses are bounded on the chosen compact torus by positivity and periodicity. Their pullbacks, including their determinant-one normalizations, grow at most quadratically. This excludes \(S\ne0\). Since \(H^{-1}\partial_s H\) is twice the lapse times the trace-free shape operator, each leaf is umbilic.

Write its shape as \(k\,\mathrm{id}\). Contracted Codazzi is then \(C=-d_q k\). If \(C=0\), the differential \(dk\) is proportional to \(ds\). But \(2k=\operatorname{div}n=-n(\log\sqrt E)\) is \(K\)-invariant, and \(ds(K)=1\). Thus \(dk=0\). The magnetic unit flow is complete on every torus; \(\log\sqrt E\) is bounded, hence \(k=0\). Now \(B(E)=0\), and since \(K(E)=0\) and \(B,K\) span the torus, the strength is constant there.

On the explicit [evolution tube](evolution.md), \(U=0\) everywhere, \(D=0\), and \(C\ne0\) even at the center. It realizes exactly the umbilic alternative, with a nonconstant closed fibre loop and a resonant return. On the [two-scalar tubes](cauchy.md) with noncentral elliptic data, (7) in [propagation.md](propagation.md) shows that the integrated phase derivative of the combined source has strictly positive work. A proof from all of flatness would have to analyze the surviving Hessian term; periodicity gives no pointwise sign for it.

## An invariant shear test without a prescribed Hessian

This separate observation applies to a smooth full-profile bundle, including pressure. Set \(\alpha=B^\flat\) and
\[
 G=g-\alpha^2/E,\qquad T=\sqrt E\,G
\]
on the quotient vector bundle \(TM/\langle B\rangle\). Both tensors there are positive metrics. Write \(D_B=T^{-1}\mathcal L_B T\). It is trace-free: its determinant is measured by the square of the invariant transverse area form \(i_B\mu\), as is seen in an orthonormal basis with \(B=\sqrt E\,n\). Up to the speed factor \(2\sqrt E\), \(D_B\) is the symmetric trace-free part of \(X\mapsto\nabla_Xn\) on \(n^\perp\), using the natural identification with the quotient. No surface orthogonality of \(B\) is required.

On a dense magnetic torus, suppose \(\mathcal L_K D_B=0\). If \(D_B\ne0\) anywhere on that torus, the fibre metric is constant around every \(K\)-orbit on the torus. To see this use the flows of \(B,K\) on quotient tensors, which commute. For \(M=T^{-1}\mathcal L_K T\), differentiating \(\mathcal L_B T=T D_B\) gives
\[
                       \mathcal L_B M=[M,D_B].
\]
In particular \(\operatorname{tr}M^2\) is constant on the torus by density. On a fibre with \(D_B\ne0\) trivialize by \(K\). The same nonzero endomorphism \(D_B\) is self-adjoint for every \(T(t)\), with two distinct real eigenlines fixed in this trivialization. Their orthogonality and fixed area put \(T(t)\) on one fixed hyperbolic geodesic, represented by diagonal matrices \(\mathrm{diag}(e^{v(t)},c e^{-v(t)})\) in a fixed frame. Here \(\operatorname{tr}M^2=2(v')^2\) is constant. A periodic differentiable real function has a critical point, so this constant is zero. It follows that \(M=0\) everywhere on the torus. On a whole shell of such tori, \(\mathcal L_Kg=0\) by density, since \(E,\alpha\) are invariant.

This test is conditional on invariance of a transverse endomorphism. No implication from flatness to this additional condition was found. In the shear-free case \(D_B=0\), the transport argument for \(T\) in [pressure.md](pressure.md) and the Codazzi equation address the case the eigenline argument leaves.
