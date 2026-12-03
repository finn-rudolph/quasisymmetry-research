# Two scalar equations on a closed elliptic vacuum tube

**Evidence.** CLAIM with analytic proof, internally checked. This proves item 3 of the X77 brief and adds a direct local curvature witness. The scalar equations hold on the tube, including the core.

Take any of the real analytic elliptic level-2 data on a closed embedded Euclidean curve allowed by X65. Write its length as \(L\), its elliptic coefficient as \(b<0\) and its oriented determinant as \(w\ne0\). Use X65's tube \((s\bmod L,x,y)\), \(F=1+x, X=y\partial_x+bx\partial_y, B=F\partial_s+X, K=\partial_s\). Its metric and free functions are
\[
 g=ds^2/F + k_{ij}(dq^i-X^i ds/F)(dq^j-X^j ds/F),\qquad
 k^{-1}=\begin{pmatrix} A&C\\ C&(C^2+w^2/F)/A\end{pmatrix},\quad q=(x,y).
\]
Here \(A>0\), \(B^\flat=ds\), the volume is \(ds\wedge dx\wedge dy/w\) for the chosen orientation, \(G=B(F)=y, B(G)=bx, W=w\). The flux differential is \((bx\,dx-y\,dy)/w\). These algebraic identities apply to every choice of the two free functions.

**Theorem.** There are positive analytic metrics of this form on a common-radius tube about the full circle for which
\[
                  E_1=\operatorname{Ric}(B,B)=0,\qquad E_2=R=0.
\]
The metric and Levi-Civita connection on the core match the prescribed Euclidean ones in the Fermi identification of X65. The fibre action has a nonconstant core loop. One may arrange that a mixed component of Ricci is nonzero at any chosen core point. In particular these metrics can be chosen curved for every one of the prescribed data.

**Normal derivatives.** Since the potential \(s\) is harmonic, \(2E_1=\Delta F-2|\nabla^2s|^2\), with
\[
 \Delta F=A_x+C_y+bx/F-y^2/F^2,\qquad 2\nabla^2s=\mathcal L_Bg .
\]
Dependence of the last tensor on derivatives of \(A,C\) is only through \(B(A),B(C)\). At the core \(B=\partial_s\), so the normal derivatives in \(E_1\) have coefficients \(E_{1,A_y}=0, E_{1,C_y}=1/2\). The dependence on \(C_y\) there is affine and of nonzero slope.

For a variation \(h=\delta g\), we have \(h(B,\cdot)=0\) and \(\operatorname{tr}_g h=0\). In coordinates normal for \(g\) the second-order symbol of Ricci follows by differentiating the Christoffel formula. With \(v=\xi^\sharp\) it is
\[
 2\sigma_{\xi}(\operatorname{Ric})h=\xi\otimes h(v,\cdot)+h(v,\cdot)\otimes\xi-|\xi|^2h.
\]
Thus the scalar symbol is \(h(v,v)=-\delta g^{-1}(\xi,\xi)\). At the core and \(\xi=dy\), \(E_{2,A_{yy}}=(C^2+w^2)/A^2>0\) and \(E_{2,C_{yy}}=-2C/A\).

**Existence with periodic data.** On \(y=0\) prescribe \(A,C,A_y\) as analytic functions of \((s,x)\), periodic in \(s\). At \(x=0\) prescribe the values of \(A,C\) specified below. The analytic implicit function theorem determines \(C_y\) on the initial surface from \(E_1=0\). For the mixed-order system, use the ordinary second-order equations \(\partial_y E_1=0, E_2=0\). They are affine in the two pure normal accelerations \(A_{yy},C_{yy}\). At every point of the initial core circle the two rows of their coefficient matrix are \((0,1/2)\) and \(((C^2+w^2)/A^2,-2C/A)\). Invert this matrix in a neighborhood of the Cauchy data. The right-hand sides can use derivatives of total order at most two with fewer than two normal derivatives, exactly as allowed by the analytic Cauchy–Kovalevskaya theorem. Its local solutions glue by uniqueness for the fixed periodic data. Compactness provides one smaller tube and \(A,F>0\) there. Since \(\partial_yE_1=0\) and \(E_1=0\) on the initial surface, the unprolonged equations both hold.

**Core and curvature.** Write \(k_1=k, k_2=Dk\) for the prescribed datum and set \(A(s,0,0)=4|k_1|^2, C(s,0,0)=4\langle k_1,k_2\rangle\). X65's core-matching proof uses just these values and their tangential derivatives. It compares the Gram matrices of \(\nabla F/2,\nabla G/2\) and \(k_1,k_2\), then the metric and self-adjoint parts of their \(D\) connections. It therefore applies with the present Cauchy data. A constant core Gram matrix would give \(b>0\) on an embedded closed axis by X65, verdict 5. Any Killing field preserving \(B\) must be a constant multiple of \(K\) by the independence of \(dF,dG\) and preservation of \(ds\).

There is also direct control of curvature. Change the free datum \(A_y\) on \(y=0\) by \(\lambda\phi(s)\), where \(\phi(s_*)=0, \phi'(s_*)=1\). The first derivatives of the metric at \((s_*,0,0)\) stay fixed. On the entire core the \(E_1\) equation for \(C_y\) is independent of \(A_y\), so \(C_{ys}\) stays fixed there. The tangential data \(A,C\) are unchanged on the initial surface. Thus among the second derivatives with one \(s\) index the only change at the marked point is \(\delta A_{sy}=\lambda\). With \(n=B/\sqrt F\) and \(e\perp n\), the Ricci symbol on this block is \(\xi(n)h(\xi_\perp^\sharp,e)/2\). Pure spatial accelerations, including the two solved by the equations, contribute zero to this block at the core. It follows that the change of the mixed Ricci covector is
\[
         \tfrac12\lambda\,(\partial_A g)((dy)^\sharp,\cdot)|_{n^\perp}.
\]
It is nonzero for \(\lambda\ne0\), since the restriction of \(\partial_A g\) is a nonzero trace-free symmetric tensor on a positive two-plane and is therefore invertible. At most one value of \(\lambda\) can cancel the original covector. This argument uses only the curvature symbol at a single marked point, without solving any higher axis condition.

**Other second equations.** The construction works for any analytic linear contraction of Ricci whose scalar symbol on the transverse plane at the initial conormal is a nowhere-zero multiple of that of \(R\) on the core. Indeed there \(dy(n)=0\) and the symbol of the transverse Ricci block is \(g|_{n^\perp}\,\sigma(R)/2\). In particular any transverse diagonal coordinate component works. The mixed *coordinate* component \(\operatorname{Ric}_{xy}\) works on a circle where \(g_{xy}\ne0\) throughout. In the displayed coordinates \(g_{xy}=-C/w^2\) on the core, and this need not hold for arbitrary prescribed data. One may instead use a constant shear of the transverse frame to arrange a nonzero inner product throughout the compact core, or choose data for which \(C\) stays nonzero. An orthogonal mixed component has zero scalar symbol and is a different problem.

Sources for the input are X65, section “What a scalar Bochner or quotient argument can prove” and REVIEW verdicts 5 and 7, and X77/brief/symbol_test.txt for the supplied coordinate calculation. Only the differentiated normal system and the pointwise curvature control are needed beyond these inputs.

**A sheared version for every prescribed core.** In all of the above one can replace \(bx\) in \(X\) by \(J(x)=-a^2x-dx^3\), with \(a=\sqrt{-b}\) and arbitrary \(d>0\). The Hamiltonian becomes \(\Psi=(-a^2x^2/2-dx^4/4-y^2/2)/w\). The equation \(B(G)=J(x)\) has the same differential \(b\,dx\) on the core, which is the only part used by the core-matching argument. The first and second normal rows in the proof are unchanged: the metric block is the same, the extra shift is an analytic base coefficient with zero linear part, and its contributions to \(\Delta F\) with free spatial derivatives still come solely from \(A_x+C_y\). Thus the Cauchy construction, linear response of the mixed curvature, and nonconstant matched loop apply without a smallness condition on \(d\).

On the base oscillator orbit with maximal \(x=r>0\), the integral of \(x\) in base flow time is zero by the half-period symmetry \((x,y)\mapsto(-x,-y)\). The magnetic advance in \(s\) is \(\int(1+x)\,dt=T(r)\), the full oscillator period. Conservation of \(y^2+a^2x^2+dx^4/2\) and the substitution \(x=r\sin\theta\) give
\[
 T(r)=4\int_0^{\pi/2}\frac{d\theta}
 {\sqrt{a^2+\frac d2r^2(1+\sin^2\theta)}} .
\]
It is strictly decreasing for \(r>0\), so the magnetic rotation number \(T(r)/L\) varies on every punctured annulus and irrational tori are dense. Thus even this shear hypothesis and the core connection do not make the two scalar equations force a constant fibre loop. In contrast, adding both trace-free transverse equations to the same two scalars gives full flatness on a filled sheared tube by [Bianchi and the flux integral](propagation.md).
