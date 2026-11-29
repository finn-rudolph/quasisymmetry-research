# A curvature obstruction for homogeneous potentials

Suppose the potential is locally homogeneous of real degree \(k\) about a point on the symmetry line distinct from the point under consideration. Then the exact equations \(T=D=0\) and (N1)–(N4) are incompatible. The argument also applies to formal power series. Homogeneity is an additional assumption throughout this result.

Write \(\chi=r^k f(n)\), with \(n\) on the unit sphere about the center of homogeneity. Choose units so that at the point under consideration \(r=1\) and \(F=1\). The case \(k=1\) violates (N2), since \(F\) is then constant on the symmetry ray. We treat \(k\ne1\).

First, \([u,B]=0\) and \(\operatorname{div}u=0\). Indeed, \([u,B]\) applied to \(\chi,F,G\) gives \(0,0,T/W\), respectively, and these are independent coordinates. Also \(\operatorname{div}N=0\) gives \(\operatorname{div}u=-D/W^2\).

### Magnetic coordinates

Harmonicity gives \(\Delta_{S^2}f=-k(k+1)f\). The symmetry point has \(f=0\) and \(df\ne0\). Take coordinates \((f,q)\) on the sphere, with \(q\) constant along spherical gradient lines of \(f\), and \(q=0\) at the chosen point. Their orthogonal metric has the form
\[
 g_S=A^{-1}(df^2+L^2dq^2).
\]
The coordinate on the initial curve \(f=0\) can be chosen so that \(L(0,q)=1\). The half-turn sends \((f,q)\) to \((-f,-q)\). Let \(R\) be the radius at which a gradient line of \(\chi\) crosses \(f=0\), and put \(j=\log(r/R)\). Along such a line \(j_f=k f/A\). The spherical Laplacian gives \((\log L)_f=-k(k+1)f/A\), so \(L=e^{-(k+1)j}\).

Use \((p,R,q)=(\chi,R,q)\) as spatial coordinates. Then \(B=F\partial_p\). Since \([u,B]=uF=0\), the transverse components of \(u\) are independent of \(p\). The scaling of \(u=N/W\) under dilations and \(up=1\) give
\[
 u=\partial_p+R^{1-k}a(q)\partial_R+R^{-k}b(q)\partial_q .
\]
The magnetic flux form \(\iota_B\mathrm{vol}\) is, up to orientation, \(R^k dR\wedge dq\). This follows on \(f=0\) from \(\mathrm{vol}=r^2(L/A)dr\wedge df\wedge dq\) and \(Bf=r^{k-2}A\), and propagates since \(B/F\) preserves the flux form. The field \(u\) also preserves this form, whence \(a=-b'\). The axis condition gives \(b(0)=b'(0)=0\). The half-turn changes the sign of \(u\), so \(b\) is even.

Introduce the scale-invariant variables
\[
 v=p/R^k,\qquad m=R^{2k-2}/F,\qquad J=(r/R)^2,\qquad K=J-k^2v^2m .
\]
The functions \(m,J,K\) depend on \((v,q)\). The identities \(uF=0\) and \(B(r^2)=2k\chi\) become
\[
 (1+kvb')m_v+b m_q=-(2k-2)b'm,\qquad J_v=2kv m,\qquad J(0,q)=1.
\]
Along \(q=0\) these determine the transverse two-jets needed for Gaussian curvature. Set \(c=b''(0)\), \(C=2(1-k)c\), and \(d=m_{qq}(0,0)\). Since \(m(0,q)\) is even, differentiation gives

| Quantity | Value along \(q=0\) | First \(q\) derivative | Second \(q\) derivative |
| --- | --- | --- | --- |
| \(m\) | \(1\) | \(Cv\) | \(d-(6k-3)cCv^2/2\) |
| \(J\) | \(1+kv^2\) | \(2kCv^3/3\) | \(kdv^2-k(6k-3)cCv^4/4\) |

In particular \(c\ne0\). Indeed,
\(G=F\partial_pF=-R^{3k-4}m_v/m^3\) vanishes on \(q=0\), and its \(q\) derivative there is \(-R^{3k-4}C\). If \(c=0\), then \(dG=0\), contrary to (N3).

### Unit-sphere curvature

In \((v,q)\) coordinates the sphere metric is
\[
 g_S=\frac{m}{K}\left(\frac KJ dv-\frac{kvJ_q}{2J}dq\right)^2+
       \frac{m}{JK}dq^2 .
\]
In fact \(f=vJ^{-k/2}\), \(L^2=J^{-(k+1)}\), and \(A=J^{-k}K/m\) by \(F=r^{2k-2}(k^2 f^2+A)\).

Here are the curvature calculation and its two decisive coefficients. Write the orthonormal coframe as \(h(dv+z\,dq),l\,dq\), with
\[
 h=\sqrt{mK}/J,\qquad l=\sqrt{m/(JK)},\qquad z=-kvJ_q/(2K).
\]
The connection form is \((P\,dv+Q\,dq)/\sqrt J\), where the two structure equations give
\[
 P=K\bigl(z_v+z(\log h)_v-(\log h)_q\bigr),
 \qquad Q=(J/K)(\log l)_v+zP.
\]
Its exterior derivative equals minus the area form because the Gaussian curvature is one. Equivalently,
\[
 E=Q_v-\frac{QJ_v}{2J}-P_q+\frac{PJ_q}{2J}+\frac mJ=0 .
\]
Insert the two-jet table above. Along \(q=0\), \(36K^3E/J\) is a polynomial in \(v\) whose coefficients at \(v^8,v^6\) are respectively
\[
 c^2 k^3(k-1)^4(18k-5),\qquad
 -4c^2 k^2(k-1)^3(20k-11).
\]
For \(k\notin\{0,1\}\), their simultaneous vanishing would require both \(k=5/18\) and \(k=11/20\). For \(k=0\), the same curvature polynomial has coefficient \(-18c^2\) at \(v^2\), again impossible. This excludes the whole homogeneous family.

Every calculation takes place at units in the local series ring and uses only finitely many Taylor coefficients. The argument concerns potentials satisfying the extra homogeneity identity. The hypotheses of (AX) allow unrestricted harmonic jets.

Run `Singular -q check_sphere_curvature.sing` to verify the three curvature coefficients directly from the two-jet table. The calculation takes place modulo $v^{12}$ and $q^3$, retaining the necessary orders after differentiation. [Curvature calculation](check_sphere_curvature.sing). The independent Cartesian calculation in [check_homogeneous.sing](check_homogeneous.sing) gives the sharper nominal bound of stage 7 for the homogeneous family.
