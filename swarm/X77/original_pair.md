# The two components in X65's original question

**Evidence.** CLAIM, exact differential identities and a restricted obstruction, internally checked. They leave the original pair open on a Euclidean-matched elliptic vacuum core.

Use material coordinates for the vacuum field, obtained by transporting the labels on an equipotential disk by \(Z=B/|B|^2\) on the cover of \(\chi=s\). Write
\[
 g=N^2ds^2+N h,\qquad f=\log N,\quad B=N^{-2}\partial_s,\quad
 K=\partial_s+Y,\qquad M=h^{-1}\partial_sh .
\]
The area form of \(h\) is independent of \(s\) by harmonicity of \(s\). Since \([K,Z]=0\), \(Y\) is a fixed disk field in these labels. It preserves this area by invariance of \(N,\mu\) under \(K\), and \(f_s=-Yf\). On a regular flux disk \(Y\) has closed meridians by the planar Hamiltonian description or directly by identifying the material disk with the base at \(s=0\); there \(Y\) is the negative projected field \(b/E\). The endomorphism \(M\) is self-adjoint and trace-free.

With \(n=N^{-1}\partial_s\), the shape endomorphism of \(s=\mathrm{const}\) is \((f_s\mathrm{id}+M)/(2N)\). The contracted Codazzi formula is
\[
 2N\,\operatorname{Ric}(n,\cdot)|_{n^\perp}
       =\operatorname{div}_h M - N d_q(f_s/N).
\]
Here \(d_q\) denotes spatial differentiation; the divergence of the symmetric endomorphism is a one-form. In dimension two, for a trace-free self-adjoint \(M\), \(\operatorname{div}_{Nh}(N^{-1}M)=N^{-1}\operatorname{div}_h M\), as follows by substituting the conformal connection difference. The normal Ricci formula is (with spatial Laplacian)
\[
 N^2\operatorname{Ric}(n,n)=-f_{ss}+\tfrac12 f_s^2-
                        \tfrac14\operatorname{tr}M^2-\Delta_h N .
\]
Consequently the equations \(\operatorname{Ric}(B,B)=\operatorname{Ric}(B,K)=0\) are precisely
\[
 \Delta_h N=-Y^2f+\tfrac12(Yf)^2-\tfrac14\operatorname{tr}M^2,\qquad
             (\operatorname{div}_h M)(Y)=N Y^2(1/N).
\]
These hold on the punctured disk and extend through the core by regularity. The second equation has lost its factor \(Y\) at the center. Dividing by its length in a single fixed direction does not give a regular Cauchy equation there.

In particular, if \(\operatorname{div}_h M=0\), then \(1/N\) is affine in meridional flow time and periodic, hence constant on each meridian. It follows that \(f_s=-Yf=0\), so the strength cannot vary along magnetic lines. This excludes both spatially homogeneous normalized material metrics and the whole zero-shear construction as constructions for the pair.

More generally, integrate over a material disk \(D\) bounded by a regular meridian, at fixed \(s\). With the \(h\)-area and induced boundary length, and \(m\) the outward unit normal in this disk, the identities become
\[
 \begin{split}
 \int_{\partial D}\partial_mN
    &=\tfrac12\int_D(Yf)^2-\tfrac14\int_D\operatorname{tr}M^2,\\
 \int_D(Yf)^2
    &=\int_{\partial D}h(MY,m)
       -\tfrac12\int_D\operatorname{tr}(M h^{-1}\mathcal L_Y h).
 \end{split}
\]
The integrals of \(Y^2 f\) vanish since \(Y\) is divergence free and tangent to the boundary. The second right side is integration by parts of \((\operatorname{div}_h M)(Y)\). Its boundary shear flux and its last term have no prescribed sign. Thus the proposed closed-orbit argument from these two components needs additional information about the transverse shear. These are identities for actual metrics throughout the tube and do not invoke the axis hierarchy.
