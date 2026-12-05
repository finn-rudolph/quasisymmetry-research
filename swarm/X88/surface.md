# The position-surface exclusion using level four

Assume the position image \(B\) has dimension two, \(t\) varies, and an invariant \(S\) with fixed \(\Xi_4\) has dimension four. Write \(K_B=\mathbb C(B)\) and work at the generic smooth position. Section 5 of the main proof makes the position velocity dense in the full tangent plane over \(K_B\). We will derive a contradiction from level two, \(\mathcal C_3,W_{11}\) and \(H_{03}\). All coefficient identities here are obtained from the original Bishop rows using the invariant jets \(r_j,s_j\). [Dimension argument](proof.md) · [Exact calculation](surface.py) · [Transcript](surface.txt)

## The second derivatives and the quadratic terms

Use \(q=cd,\ k=1/t,\ y=Dt/t,\ U=Dc,\ V=Dd,\ p=Dq=dU+cV\). Put \(b=a+\delta t,\ \sigma=\delta t+2(c-d)\). From level two,

\[
a=c+d-(\delta t+y)/2,\quad u=U/c-\sigma,\quad v=V/d+\sigma,
\qquad Dy=2(U+V-\delta ty/2-h_F+a^2+2\delta tc).
\tag{1}
\]

The two second jets in \(t\mathcal C_3\), together with \(16q\,uv\), give \(8D^2q\), since \(D^2q=q(r_2+s_2+2uv)\). The exact remainder is

\[
\begin{aligned}
t\mathcal C_3-8D^2q
={}&16(c+d)p-k(cu+dv)+4q(bu+av)+(4-\omega_F)kab+P,\\
P={}&4q(k-h_F)-8qA-2k(c^2+d^2)+17kB_1/2-23kA/2\\
 &+(5h_F-h_{FF})k+2\omega_F k(A-B_1)
 -\omega_G k\{h_F(a+b)+2(b-a)(da-cb)\},
\end{aligned}\tag{2}
\]

where \(A=cb+da,\ B_1=db+ca\), and \(da\) in these products means \(d\cdot a\). In particular \(P\) is affine in the velocities, since \(b-a=\delta t\) is a position function. There are just two quadratic contributions in the remainder. The term \(4q(bu+av)=4a p+4q\,\delta t\,u\) contributes \(-2yp\). The term \((4-\omega_F)kab\) contributes \((4-\omega_F)y^2/(4t)\). Both are divisible by \(y=Dt/t\). This identifies all terms that could affect the ray. The certificate checks all of (2) as a Laurent polynomial identity.

## When \(q\) is algebraic over \(\mathbb C(t)\)

Let \(E=t\,d/dt\) on \(\mathbb C(t,q)\), extended uniquely by separability. On this field \(D=yE\), so \(p=yEq\) and \(D^2q=(Dy)Eq+y^2 E^2q\). The free tangent direction at fixed \(Dt,Dq\) changes \(U,V\) by \(c\lambda,-d\lambda\). Indeed \(c\) is transcendental over \(\mathbb C(t,q)\) by the dimension of \(B\), \(d=q/c\), and assigning \(dc=c\lambda\) defines precisely this vertical tangent. By (1) it changes \(Dy\) by \(2(c-d)\lambda\).

In (2), \(u,v\) change by \(\lambda,-\lambda\), while \(a,b,p\) stay fixed. The two varying remainder terms contribute \(-k(c-d)\lambda+4q\delta t\lambda\). Thus the coefficient of \(\lambda\) in the entire equation is

\[
(c-d)(16Eq-1/t)+4\delta t q=0.
\]

Here \(\delta t q\ne0\). The coefficient \(16Eq-1/t\) must be nonzero, and the identity solves for \(c-d\) in \(\mathbb C(t,q)\). Together with \(cd=q\) this makes both \(c\) and \(d\) algebraic over \(\mathbb C(t)\), contradicting \(\dim B=2\).

## When \(t,q\) are algebraically independent

Then \(K_B\) is finite separable over \(\mathbb C(t,q)\). Its partial derivations extend uniquely, and on \(K_B\) we have \(D=ty\,\partial_t+p\,\partial_q\). Thus \(U,V\) are linear in the independent velocity coordinates \(y,p\). Equation (1) gives \(Dy\) as a polynomial of degree at most two. Equation (2) gives \(Dp=D^2q\) as a polynomial of degree at most two, with the constant pivot \(8\) in \(t\mathcal C_3\). Consequently \(D\) acts on \(K_B[y,p]\) and raises velocity degree by at most one. Its degree-raising part \(D_1\) satisfies

\[
D_1 y=y^2/2,\qquad D_1p=yp/4+(\omega_F-4)y^2/(32t),\qquad
D_1 f=ty\,\partial_t f+p\,\partial_q f\quad(f\in K_B).
\tag{3}
\]

This justifies the restriction to \(Dt=0\). First, each polynomial residual vanishes identically in \(y,p\) by dominance of the tangent-plane image. Therefore each of its homogeneous components vanishes. Second, the ideal \((y)\) is preserved by \(D_1\), with \(D_1p=0\) in the quotient. The nominal homogeneous recurrences restrict there at **every** jet order, giving ordinary \(p\,\partial_q\) on the coefficients. This is an evaluation of a polynomial identity. It requires no actual trajectory with \(Dt=0\).

The highest parts of \(u,v\) on this ray are \(p\,c_q/c,\ p\,d_q/d\). It follows inductively from \(r_{j+1}=(D+u)r_j\) that the nominal part of \(r_j\) there is \(p^j(\partial_q^j c)/c\), and for \(s_j\) it is \(p^j(\partial_q^j d)/d\). The leading part of \(a\) vanishes. By homogeneity put \(p=1\).

Define \(H=q\partial_q,\ l=Hc/c,\ l_i=H^i l\), with \(l_0=l\). For explicit verification, \(q^j\partial_q^j c/c=C_j\) starts at \(C_0=1\) and satisfies \(C_{j+1}=HC_j+(l-j)C_j\). For \(d=q/c\) replace \(l\) in the multiplier by \(1-l\). Substituting into the raw \(W_{11}/i\) gives \(32(l_2-l_1)/q^2=0\). Differentiate this identity in the position field with \(H\) to get \(l_3=l_2=l_1\). The raw \(H_{03}\) coefficient of degree four then gives

\[
-\frac{8t^2}{3q^3}(l-l_1)(l-l_1-1)=0.
\]

Hence \(A_0=l-l_1\) is 0 or 1, and \(H(l-A_0)=l-A_0\). Thus \(l=A_0+B_0q\) with \(\partial_q B_0=0\). The constants for \(\partial_q\) in \(K_B\) are algebraic over \(\mathbb C(t)\). Otherwise \(K_B\) would be separable algebraic over \(\mathbb C(t,B_0)\) for a transcendental constant \(B_0\), forcing \(\partial_q=0\).

Extend constants to \(\overline{\mathbb C(t)}\) and take a place over \(q=\infty\). If a local parameter is \(s\), then \(q=s^{-m}\) times a unit with \(m>0\), and \(c=s^k\) times a unit. The ratio \(l=(dc/c)/(dq/q)\) is regular there, since its denominator has a simple pole with nonzero residue and its numerator has at most a simple pole. Hence \(B_0=0\). Now \(l=0\) makes \(c\) algebraic over \(\mathbb C(t)\), and \(l=1\) makes \(d=q/c\) algebraic over \(\mathbb C(t)\).

## The cylinder contradiction

Take \(c\) algebraic over \(\mathbb C(t)\). The exchanged case follows because swapping all barred and unbarred variables preserves \(\mathcal C_3\) and changes the sign of \(W_{11}/i\). The certificate checks these two signs term by term. The exchange sends \(\delta\) to \(-\delta\), and the following calculation keeps \(\delta\) arbitrary.

Put \(c_j=E^jc,\ E=t\,d/dt,\ w=Dd\) in this section. The quantities \(d,y,w\) are algebraically independent over \(\mathbb C(t,c)\) by the two independent tangent velocities and the dimension of \(B\). In (1), \(U=c_1y,\ V=w\). To reconstruct the exact jets use the derivation specified by

\[
Dt=ty,\quad Dc_j=c_{j+1}y,\quad Dd=w,\quad
Dy=2(c_1y+w-\delta ty/2-h_F+a^2+2\delta tc).
\]

Start \(u=c_1y/c-\sigma,\ v=w/d+\sigma\). Form \(r_2=Du+u^2,\ s_2=Dv+v^2\). The coefficient of \(Dw\) in \(\mathcal C_3\) is \(8c/t\), coming from \(s_2\) with coefficient \(1/d\). Thus \(Dw=-t(\mathcal C_3|_{Dw=0})/(8c)\). Its degree in \(w\) is at most one, also clear from (2) using \(D^2q=c\,Dw+d\,D^2c+2c_1yw\) and \(D^2c=c_2y^2+c_1Dy\).

Use this \(Dw\) in \(r_3=Dr_2+ur_2,\ s_3=Ds_2+vs_2\). The recomputed \(\mathcal C_3\) vanishes identically. The Laurent coefficients of the raw \(W_{11}/i\) are

\[
[w^2]\,(W_{11}/i)=64(c+2c_1),\qquad
[wd^2]\,(W_{11}/i)=-520c-320c_1-128c_1^2/c .
\]

These are identities of the full rows at arbitrary profiles. Independence forces both coefficients to vanish. The first gives \(c_1=-c/2\) and the second then gives \(-392c=0\), contrary to \(c\ne0\). This completes the surface proof. [Coefficients and exact checks](surface.txt)
