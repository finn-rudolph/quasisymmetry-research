# Pressure level 6 on a lower orbit

Work on X28's particular, zero-angular-mean, arclength-independent beta branch with \(I_0=0, B_0=\eta=1, k=\kappa\ne0, \nu\ne0\). The lower equations are Riccati, \(Q_2,C_3,Q_3,C_{42},C_{43},Q_4\). The result holds without stellarator symmetry, over the real or complex constants. Evidence is exact algebra with a written rank proof and internal checks. It awaits review.

## Matrix

Use \(x=-\sigma, h=k^{-2}, y=x^2+h^2, \dot V=D_sV/\nu\). Write the quintic strength as \(B_5=\sum_{j=0}^5 g_{5-j,j}u^{5-j}v^j\), and put \(j=j_4/\nu, i=I_6/\nu\). Seven linear coordinates on the quotient of the eight constants \(B_5,j_4,I_6\) are
\[
\begin{aligned}
a&=10g_{50}-2g_{32}+j, & b&=2g_{41}-g_{23},\\
c&=2g_{32}-2g_{14}+j, & d&=g_{23}-2g_{05},\\
e&=6g_{14}+5j, & f&=30g_{50}-5j,\qquad i=I_6/\nu .
\end{aligned}
\]
The omitted line is addition of \(t v(u^2+v^2)^2\) to \(B_5\), the degree-five flux-angle freedom. For instance \(16j=3a+3c+e-f\), and \(g_{05}=0\) fixes a representative. The \(q^2\) coefficient of \(p_\psi\) provides a separate zero column if included in the parameter count.

With \(L=4x^2-y-2\dot x, B=xy-\dot y/2\), subtract the values at zero upper constants and normalize the rows as follows.
\[
\begin{aligned}
R_1=(h/\nu)\delta C_{52}&=a+3xb+yc-2hi,\\
R_2=(3h/\nu)\delta C_{53}&=3b+4xc+5yd,\\
R_3=(6h/\nu)\delta C_{54}&=c+5xd+ye-6hi,\\
R_4=-3h/(2\nu^2)\,\delta Q_5&=La+3Bb+f+6hi.
\end{aligned}
\]
All four are affine before subtracting their offsets. The four-column minor in \((a,b,c,f)\) equals 3. The pointwise rank is four everywhere on \(k\nu\ne0\), including \(P=T=0\), \(T=0\), \(P^2+T^2=0\), and \(y=0\).

### Derivation

Let \(q=u^2+v^2, S=(G+\iota I)/B_{\rm strength}^2, p_\psi=\mathrm{pp}+\mathrm{pp2}\,q+\mathrm{pp4}\,q^2\). The degree-four angular mean of E5 gives
\[
 \delta G_6=-I_2 j_4/3-\nu I_6-\mathrm{pp4}/6 .
\]
These summands in the E5 source are isotropic, so the zero-mean primitive gives \(\delta\beta_m=0\) for \(m\le4\). Also \(\delta[GS]_5=-2\delta B_5, \delta[IS]_6=I_6q^3, \delta S_4=0\). Solving E1, E3, E4 in order gives \(\delta Z_5=0, \delta X_5=k^{-1}\delta B_5\). The determinant fixes \(\partial_v\delta Y_5\), leaving a free \(F u^5\). In the degree-six angular dot products, \(\delta V_5\) couples only to \(V_1=(u/k,k(\sigma u+v),0)\). The extra transform term in the field-line derivative is \(j_4q^2\partial_\theta V_1\). This degree count proves exact affinity and permits evaluating differences with \(V_2,V_3,V_4\) set to zero throughout. The \(F\)-coefficient of the \(u^3v\) row of \((E_2-\partial_\theta E_1/6)_6/q\) is \(-10\nu k/3\). Substitution of the resulting \(F\) and its derivative gives the four rows above. The derivation uses Riccati through \(\tau=I_2+\nu(\dot x-1-y)/(2h)\), so the jets \(x,\dot x,h,\dot h\) are unrestricted on this chart. The script keeps the lower profiles symbolic, takes exact differences and verifies the normalized formulas. [Direct recurrence](boozer.py) · [Variation](matrix.py) · [Raw coefficients](matrix.txt) · [Coordinate and minor checks](rank_check.py) · [Transcript](rank.txt)

## Rank on a connected orbit

Orbit rank counts independent columns as functions along the orbit over the constant field. Ranks are the same whether one counts the nine parameters including \(\mathrm{pp4}\), the eight including the strength gauge, or the seven quotient coordinates.

| Lower orbit | Rank | Extra kernel in the seven coordinates |
|---|---:|---|
| Fixed | 4 | Three dimensions, the pointwise homogeneous equations above |
| Varying \(k\), both \(x+\mathrm{i}h\) and \(x-\mathrm{i}h\) varying | 7 | Zero |
| Varying \(k\), one slope constant \(\lambda=x\pm\mathrm{i}h\) | 6 | One dimension, given below |

The constant-curvature theorem of X85 makes every constant-curvature lower germ fixed. The stationary-slope line is conditional. It includes \(y\equiv0\) at \(\lambda=0\). Real data with \(k\) varying always have rank 7. The same varying-curvature rank calculation needs only Riccati, so any further lower-order restrictions can affect existence of a stratum, never its stated rank. [Constant-curvature result](../X85/REVIEW.md)

Here is the kernel calculation.

* If \(1,x,y\) are independent, \(R_2=0\) gives \(b=c=d=0\). Then \(R_1=0\) forces \(a=i=0\) because \(h\) moves. The other rows give \(e=f=0\).
* If \(x\) is constant, \(h\) moves and \(y=x^2+h^2\). In \(R_1\) the quadratic and linear coefficients in \(h\) give \(c=i=0\). The \(h^2\) coefficient of \(R_2\) gives \(d=0\), and then \(b=a=e=f=0\).
* Otherwise, when the three functions are dependent, \(x\) moves and \(y=p+tx\) for constants \(p,t\). From \(R_2\), \(3b=-5pd, 4c=-5td\). If \(4p+t^2\ne0\), \(h\) is independent of \(1,x\), since \(h^2=p+tx-x^2\) has two distinct roots. Thus \(R_1\) forces \(i=0\) and its linear coefficient is \(-5(4p+t^2)d/4\). This gives \(d=b=c=a=0\), then \(e=f=0\). It includes \(y\) a nonzero constant.
* If \(4p+t^2=0\), put \(\lambda=t/2\). On the connected germ \(h=s(x-\lambda)\) with \(s=\pm\mathrm{i}\), since \(h\ne0\). Substituting in \(R_2,R_1\) gives \(b=5\lambda^2d/3, c=-5\lambda d/2, i=0, a=\lambda^2c\). The linear coefficient of \(R_3\) sets \(5d=-2\lambda e\), with the constant coefficient then zero. For this direction \(La+3Bb=\lambda^6 e\), since \(\dot y=2\lambda\dot x\). Hence
\[
 (a,b,c,d,e,f,i)=e(\lambda^4,-2\lambda^3/3,\lambda^2,-2\lambda/5,1,-\lambda^6,0).
\]
No division by \(\lambda\) occurs. On a fixed orbit the offsets are constant, so the pointwise minor also gives a level-six completion for every such lower orbit.

## Rational recovery

Let \(M\) be the displayed four-by-seven matrix and \(z\) the four normalized zero-upper-constant offsets obtained from the direct recurrence. On a regular rational chart of the lower flow both are rational functions of its state and the lower constants. The same formulas in finitely many jets apply wherever the original hierarchy is defined.

Form \(D_s^jM,D_s^jz\) for \(0\le j\le3\). On a subarc choose \(r\) independent rows of the stack containing the four original rows and choose \(r\) pivot columns. Here \(r\) is the orbit rank in the table. Denote the selected square matrix by \(N\) and the selected offset vector by \(z_*\). For each pivot index \(\ell\) define
\[
 \Phi_\ell=\frac{\det N[\ell\leftarrow-z_*]}{\det N}.
\]
The chart denominators and \(\det N\ne0\) are the guards. Level 6 is attainable along that subarc exactly when all \(\Phi_\ell\) are constant. For prescribed upper constants their class modulo the constant kernel must agree with the result. The statement is local and extends across isolated minor zeros along a connected analytic germ by the original equations.

Indeed, the row space starts in dimension four over the meromorphic function field. As derivatives are added it grows strictly, or it stabilizes under differentiation. It lies in seven columns, so three derivatives suffice. In a derivative-stable row space, derivatives of the reduced-echelon basis belong to the space and have zero pivot coordinates. Every such derivative vanishes. The row space thus has a constant basis and its dimension is the orbit rank over the constants. If a solution exists, subtracting a vector in the constant kernel sets all its nonpivot entries to zero. Its remaining entries are the displayed determinants. Conversely, these determinants, when constant, solve all four original equations because those rows were included.

For an explicit generic pivot, if \(D_s h\ne0, W=(D_s x)(D_s^2y)-(D_s y)(D_s^2x)\ne0, y\ne0\), use \(R_2,D_sR_2,D_s^2R_2\) to find \(b,c,d\), \(R_1,D_sR_1\) for \(a,i\), \(R_3\) for \(e\), and \(R_4\) for \(f\), differentiating the corresponding offsets throughout. On a stationary-slope germ use \(e=0, D_s x\ne0\) and the six rows \(R_2,\partial_xR_2,R_1,\partial_xR_1,\partial_xR_3,R_4\) where \(\partial_x=D_s/(D_s x)\). Their determinant is nonzero even at \(\lambda=0\). These recovery functions test constancy along a lower orbit. They apply to algebraic and transcendental orbits alike.
