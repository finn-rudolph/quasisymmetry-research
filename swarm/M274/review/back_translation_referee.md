Sat Dec 19 11:52:25 EST 2026

# Blind back-translation of QS.Rigidity and QS.Rigidity_witness

## Conventions and common hypotheses

All spatial vectors lie in Euclidean \(\mathbb R^3\), with coordinates indexed by \(0,1,2\), the dot product, the length \(|y|=\sqrt{\sum_i y_i^2}\), and the right-handed cross product in that order. Write \(D\) for the real Fréchet derivative, \(\partial_j B_i=(DB\,e_j)_i\) for the standard coordinate vectors \(e_j\), and \(\nabla h\cdot v=Dh(v)\). Thus
\[
 \operatorname{div} B=\sum_i\partial_i B_i,\qquad
 \operatorname{curl} B=(\partial_1 B_2-\partial_2 B_1,\,
 \partial_2 B_0-\partial_0 B_2,\,\partial_0 B_1-\partial_1 B_0).
\]
Functions are total on their indicated ambient spaces. Smooth means real \(C^\infty\) on the specified set. Write \(P=2\pi\) and \(u\equiv v\) when \(u-v=kP\) for some integer \(k\). A period \(a\) means \(h(u+a)=h(u)\) for all real \(u\), with no minimality requirement in this condition.

Take sets \(U,\Gamma\subseteq\mathbb R^3\), \(B:\mathbb R^3\to\mathbb R^3\), and \(p,s:\mathbb R^3\to\mathbb R\). Use
\[
 V=U\setminus\Gamma,\quad J=s(V),\quad
 S_t=\{x\in V:s(x)=t\},\quad K_t=\Gamma\cup\{x\in V:s(x)\le t\}.
\]
The following conditions together are the filling hypothesis.

1. \(U\) is open. There is a map \(F:\mathbb R^3\to\mathbb R^3\) in product coordinates \((u,a,h)\), smooth on \(D_0=\{(u,a,h):a^2+h^2<1\}\), mapping \(D_0\) onto \(U\), with bijective derivative everywhere in \(D_0\). Two points there have equal images iff their disk coordinates agree and their first coordinates are congruent modulo \(P\). No relation of \(F(u,0,0)\) to \(\Gamma\) is prescribed.
2. \(B,p\) are smooth on \(U\). At every point of \(U\),
   \[
   \operatorname{div}B=0,\qquad (\operatorname{curl}B)\times B=\nabla p.
   \]
3. \(\Gamma\subseteq U\) is the range of a \(C^1\) map \(\gamma:\mathbb R\to\mathbb R^3\) with some period \(L>0\), injective on \([0,L)\), satisfying \(\gamma'(u)=B(\gamma(u))\ne0\) for every \(u\).
4. On \(V\), \(s\) is smooth, positive, bounded above by a single real number, and satisfies \(\nabla s\ne0\) and \(B\cdot\nabla s=0\). For each \(t\in J\), \(S_t\) is compact, nonempty and connected, \(K_t\) is compact, and \(\Gamma\subseteq\operatorname{int}_{\mathbb R^3} K_t\). For every \(\varepsilon>0\) some \(x\in V\) has \(s(x)<\varepsilon\). For every open \(W\supseteq\Gamma\) some \(\varepsilon>0\) satisfies \(\{x\in V:s(x)<\varepsilon\}\subseteq W\).
5. For each \(t\in J\) there exist a chart \(X\) as defined below on \(S_t\), integers \(M,N\) with \(\gcd(|M|,|N|)=1\), and a **smooth**, \(P\)-periodic \(b:\mathbb R\to\mathbb R\) such that
   \[
   |B(X(\theta,\phi))|=b(M\theta-N\phi)\qquad(\theta,\phi\in\mathbb R). \tag{1}
   \]
   Constant \(b\) is allowed. All choices can depend on \(t\), with no compatibility between leaves required.

There is no separate hypothesis of nonvanishing throughout \(U\), constancy of \(p\) on each leaf, or any value or regularity of \(s\) on \(\Gamma\).

A **chart** on \(S_t\) here means a \(C^1\) map \(X:\mathbb R^2\to\mathbb R^3\) with range exactly \(S_t\), injective derivative everywhere, and \(X(\theta,\phi)=X(\theta',\phi')\) iff \(\theta\equiv\theta'\) and \(\phi\equiv\phi'\). For each \(i=\theta,\phi\) there are real constants \(\beta_i,c_i\) such that everywhere, with \(x=X(\theta,\phi)\) and \(X_i\) the corresponding partial derivative,
\[
 B(x)\cdot X_i=\beta_i,\qquad
 \frac{\nabla s(x)\cdot(B(x)\times X_i)}{|\nabla s(x)|^2}=c_i.
\]
A **primitive representation** means such a chart and \(M,N,b\) satisfying (1), the same coprimality and periodicity, and \(b(u)\ne b(v)\) for some real \(u,v\). This definition in the conclusion imposes no explicit smoothness on \(b\).

## Circle, rotations and marking

For a center \(o\), unit vector \(e\) and \(r>0\), the circle condition is
\[
 \Gamma=\{x:(x-o)\cdot e=0,\ |x-o|=r\}.
\]
For \(v\in\mathbb R\), put
\[
 R_v y=\cos(v)y+\sin(v)(e\times y)+(1-\cos(v))(y\cdot e)e,\qquad
 T_v x=o+R_v(x-o).
\]
Rotation symmetry means for every \(v\) that \(T_v(U)=U\), \(B(T_v x)=R_v B(x)\) for all \(x\in U\), and \(T_v(S_t)=S_t\) for every \(t\in J\). There is no separate rotation equation for \(p\) or for \(s|_\Gamma\).

For a plane-valued map \(w\), its winding pair in \(X\) gives the windings in order of \(u\mapsto w(X(u,0))\) and \(u\mapsto w(X(0,u))\). Winding \(k\in\mathbb Z\) means the path is continuous on \([0,P]\), has equal endpoints, and equals
\(\rho(u)(\cos A(u),\sin A(u))\) there for some continuous angle \(A\) with \(A(P)-A(0)=kP\) and pointwise positive radii. Only the interval matters. For \(y=x-o\) define
\[
 C_f(x)=(|y-(y\cdot f)f|-r,\,y\cdot f),\qquad
 H_{f,d}(x)=(y\cdot d,\,y\cdot(f\times d)).
\]
A chart is **preferred** if some \(f\in\{e,-e\}\) and unit \(d\perp f\) satisfy
\[
 B(o+rd)\cdot(f\times d)>0,\qquad
 \operatorname{wind}_X C_f=(-1,0),\qquad
 \operatorname{wind}_X H_{f,d}=(0,1).
\]
The sign test is at one point of the circle. A **preferred phase** on \(S_t\) means there exist a preferred chart and a \(P\)-periodic \(b:\mathbb R\to\mathbb R\) with \(|B(X(\theta,\phi))|=b(\theta)\) everywhere. Here neither smoothness nor variation of \(b\) is required.

## QS.Rigidity

For **every** \(U,\Gamma,B,p,s\) satisfying the filling hypothesis, there **exist** common \(o,e,r\) as above satisfying the circle condition and rotation symmetry, with all the following conclusions.

* Some \(t_0\in J\) has the property that for all \(t\in J\) with \(t\le t_0\), two points of \(S_t\) have different values of \(|B|\).
* On **every** \(S_t\), \(t\in J\), where \(|B|\) is nonconstant, at least one primitive representation has a preferred chart. Moreover, **every** primitive representation \((X,M,N,b)\) there satisfies
  \[
  \operatorname{wind}_X C_e=(M,-N)\quad\text{or}\quad
  \operatorname{wind}_X C_e=(-M,N).
  \]
  This uses the fixed \(e\), with one simultaneous choice of sign. If that chart is preferred, then \(M\in\{1,-1\}\) and \(N=0\).
* Every \(S_t\), \(t\in J\), on which \(|B(x)|=|B(y)|\) for all \(x,y\in S_t\) has a preferred phase. In that case the profile must be constant, but a preferred chart is still required.
* For **every** function \(\mu:\mathbb R^3\to\mathbb R\) satisfying \(\operatorname{curl}B(x)=\mu(x)B(x)\) for all \(x\in U\), **some** \(\ell:\mathbb R\to\mathbb R\) smooth on \(J\) satisfies \(\mu(x)=\ell(s(x))\) for all \(x\in V\). No regularity is assumed of \(\mu\). This implication asserts neither its existence nor any profile identity on \(\Gamma\), nor regularity of \(\ell\) at endpoints outside \(J\).

## QS.Rigidity_witness

In Cartesian coordinates \((x,y,z)\) set
\[
 q=x^2+y^2,\quad s=(q-1)^2+qz^2,\quad
 U=\{s<1/4\},\quad \Gamma=\{q=1,\ z=0\},\quad B=(-y/q,x/q,0).
\]
The proposition asserts jointly that

* for **every** real \(p_0\) the filling hypothesis holds with \(p\equiv p_0\),
* \(J=(0,1/4)\),
* the circle condition holds with \(o=0,\ e=(0,0,1),\ r=1\), and rotation symmetry holds for this center and direction,
* for every \(t\in J\), \(|B|\) is nonconstant on \(S_t\) **and** \(S_t\) has a preferred phase with those parameters.

The witness does not quantify over all primitive representations or assert the force-free profile clause. The other field and nonconstant pressure defined in the packet do not enter either proposition.

## Domains, totalization and possible degeneracies

* Mathlib's real Fréchet derivative, one-variable derivative \(D\gamma(u)(1)\), and gradient default to zero at nondifferentiability. Here \(B,p\) are smooth on open \(U\). The range of \(\gamma\) equals its image of \([0,L]\), hence is compact and closed, so \(V\) is open and \(s\) is genuinely smooth at every required point. Every chart lands in \(V\). The cover domain \(D_0\) is open, and \(\gamma,X\) are globally \(C^1\). All ambient derivatives in the assertions are therefore genuine. The product coordinates use max norms, which give the usual finite-dimensional calculus. The lengths and inner products in the formulas are Euclidean.
* Real division by zero gives zero. The chart denominator is strictly positive by regularity on \(V\). In the witness \(q=0\) makes the total field zero on the vertical line, but \(s=1\) there. In fact \(1/2<q<3/2\) throughout \(U\). The numerical denominator \(4\) is nonzero. The sign test uses \(o+rd\in\Gamma\subseteq U\), and rotations preserve \(U\) as part of the conclusion. Off-domain extensions of the fields and arbitrary axis values of \(s\) cannot supply spurious witnesses.
* Positive radii explicitly rule out passing through the origin in either winding test. \(C_f\) vanishes exactly on \(\Gamma\) for the permitted circle data. \(H_{f,d}\) vanishes on the rotation line, so avoiding it on the two tested loops is a real requirement. No angle at zero is assigned. Coprimality rules out \((0,0)\), and either zero index forces the other to be \(\pm1\). Consequently the phase in (1) takes every real value, so profile variation cannot be hidden on unused arguments.
* \(J\) is nonempty with infimum zero by positivity and small values. It is open by the submersion condition. In fact \(U\) is connected by the cover, and resetting \(s\) to zero on \(\Gamma\) gives a continuous function on \(U\) since arbitrarily small \(K_t\) contain neighborhoods of \(\Gamma\). Its image is \(J\cup\{0\}\), hence \(J=(0,\sup J)\) with finite positive supremum. Thus the small-leaf assertion has content and smoothness on \(J\) has its ordinary open-set meaning.
* A zero of \(B\) on a leaf would set both \(\beta_i\) to zero throughout that leaf. The independent chart derivatives span the tangent plane, which contains \(B\), so the entire leaf would have zero field. This possibility is not explicitly excluded away from the axis. Near \(\Gamma\) the field is nonzero by continuity and shrinking. The profile implication is vacuous if no \(\mu\) qualifies. At a zero of \(B\) the equation itself would leave \(\mu\) unrestricted if the curl also vanished. There is no implicit division by \(B\).
* In fact, when a qualifying \(\mu\) exists, a zero leaf is impossible. The tensor \(T=B\otimes B-\tfrac12|B|^2 I_3\) has divergence \((\operatorname{curl} B)\times B=0\). The compact \(K_t\) has smooth boundary \(S_t\) by regularity and the interior condition at \(\Gamma\). If \(B=0\) on \(S_t\), the divergence theorem applied to \(x\mapsto T(x)x\) gives \(0=\int_{K_t}\operatorname{tr} T=-\tfrac12\int_{K_t}|B|^2\), contradicting nonvanishing on the interior axis.

Mathlib checks used the files under `Mathlib/` for `Analysis/InnerProductSpace/PiL2`, `Analysis/Normed/Group/Constructions`, `LinearAlgebra/CrossProduct`, `Analysis/Calculus/{FDeriv/Defs,FDeriv/Basic,Deriv/Basic,Gradient/Basic,ContDiff/Defs}`, `Algebra/GroupWithZero/Basic`, `Algebra/Ring/Periodic` and `Topology/Connected/Basic`.

## Satisfiability and triviality checks

The witness gives actual instances of the filling hypothesis. Here is a direct mathematical check, including the normalization of the chart coefficients.

Write \(R=\sqrt q\), \(a=q-1\), \(h=Rz\) and use the azimuth \(\phi\). Then
\[
 G(\phi,a,h)=(R\cos\phi,R\sin\phi,h/R),\qquad R=\sqrt{1+a},
 \qquad s=a^2+h^2.
\]
The map \(F(u,v,w)=G(u,v/2,w/2)\) on \(D_0\) has the prescribed image and fibers and a smooth local inverse by these coordinates. Use any total extension elsewhere. The axis is the unit circle with \(\gamma(u)=(\cos u,\sin u,0)\), \(L=P\). The field \(B=e_\phi/R\), with \(e_\phi=(-\sin\phi,\cos\phi,0)\), equals \(\gamma'\) along it, has zero divergence and curl on \(U\) by differentiation, and is tangent to \(s\). Thus every constant pressure works. Adding a constant to \(\phi\) gives the stated rotations and field equivariance.

The punctured cross-section is \(0<a^2+h^2<1/4\), giving the claimed image and regularity. At level \(t\), the circle \(a^2+h^2=t\) times the azimuth circle gives a compact connected leaf. The corresponding closed disk times the azimuth circle gives compact \(K_t\) containing an open neighborhood of the axis. These sets shrink into any such neighborhood by compactness and continuity of \(G\) on a fixed smaller closed solid torus, and positive \(t\) can be arbitrarily small.

Fix \(0<t<1/4\). Take
\[
 a=\sqrt t\cos\alpha,\quad h=\sqrt t\sin\alpha,\quad
 Y(\alpha,\phi)=G(\phi,a,h),\quad R(\alpha)=\sqrt{1+\sqrt t\cos\alpha}.
\]
In the cylindrical orthonormal frame,
\[
 \nabla s=(4Ra+2Rz^2)e_R+2R^2z\,e_z,\qquad
 Y_\alpha=-\frac{h}{2R}e_R+\frac{a+z^2/2}{R}e_z .
\]
Thus \(B\times Y_\alpha=\nabla s/(4R^3)\), \(B\cdot Y_\alpha=0\), \(Y_\phi=R e_\phi\), \(B\cdot Y_\phi=1\), and \(B\times Y_\phi=0\). Set
\[
 c=\frac{P}{\int_0^P R(u)^{-3}\,du},\qquad
 \theta=-c\int_0^\alpha R(u)^{-3}\,du .
\]
This is a smooth decreasing diffeomorphism of the line taking \(\alpha+P\) to \(\theta-P\). With inverse \(\alpha(\theta)\), \(X(\theta,\phi)=Y(\alpha(\theta),\phi)\) is a smooth immersion onto the leaf with precisely the required fibers. Its coefficients are
\((\beta_\theta,\beta_\phi,c_\theta,c_\phi)=(0,1,-1/(4c),0)\).
Take \(M=1,N=0\) and \(b(\theta)=1/R(\alpha(\theta))\). This is smooth and periodic with different values at \(\alpha=0,\pi\).

With \(f=e=(0,0,1)\) and \(d=(1,0,0)\), the sign test gives \(1>0\). The core projection
\((R-1,z)=(a/(R+1),h/R)\) has the same winding as \((a,h)\) by deforming both positive factors to one. Its pair is \((-1,0)\) because \(\alpha\) decreases by one turn. The azimuth projection \(R(\cos\phi,\sin\phi)\) gives \((0,1)\). This proves the preferred phase in the witness.

Thus **QS.Rigidity_witness** is a concrete, nontrivial true assertion by this calculation. **QS.Rigidity** is neither vacuous nor evidently trivially true or false. Even the force-free antecedent occurs here, with \(\mu=0\), while the constant-strength branch is untested by this example. The example alone cannot establish the common rotation symmetry for arbitrary fillings or the restriction on every primitive representation.
