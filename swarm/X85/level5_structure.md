# Pressure level 5 as rational functions constant along an orbit

Use X28's particular \(\beta\) branch with \(B_0=\eta=1,\ k=\kappa\ne0,\ \nu\ne0\). The seven new constants are the five coefficients of the quartic strength \(B_4\), the shear \(j_4\), and \(r=\mathtt{pp2}\). Consider any connected germ satisfying levels through 4, with no symmetry restriction. The **orbit rank** is the rank over the constant scalars of the seven columns as functions along the germ. This counts how many combinations of profile constants the complete orbit detects. At a single point the rank is always 3.

Put \(h=k^{-2}\), \(u=P-k'/k=-\nu\sigma\), and \(v=u^2+\nu^2h^2\). The full orbit ranks are as follows.

| Lower orbit | Rank in the seven new constants | Unobservable directions |
|---|---:|---|
| Fixed point | 3 | Four dimensions |
| \(k\) constant and \(P\) moving | 6 | \(j_4\) |
| \(k\) moving, both \(u+i\nu h,\ u-i\nu h\) moving | 6 | \(j_4\) |
| \(k\) moving, one of \(u\pm i\nu h\) constant | 5 | \(j_4\) and the explicit direction below |

The last line is a conditional rank statement for complex germs. Every moving real orbit has rank 6. On any regular chart of the reduced level-\(\le4\) flow, level 5 is equivalent, locally on a full-rank subarc, to constancy of a vector of rational functions of the lower state. There are \(r_*=6,5,3\) components according to the orbit rank. The constancy test concerns the existence of compatible upper constants. For prescribed upper constants their detectable combinations must also equal the recovered values.

## The matrix

Make the following invertible change of constant coordinates on the six active parameters.
\[
 a=e_{40}-e_{22}/4+r/8,\quad b=e_{31}-2e_{13}/3,\quad
 c=8e_{22}-12e_{04}+r,\quad d=e_{13},\quad e=e_{22},\quad r=\mathtt{pp2}.
\]
For any row, \(\delta\) denotes its difference from its value with all new constants zero. With \(D=d/ds\), the complete new-constant response is
\[
\begin{aligned}
 M_1=\frac{5\nu}{k^2}\delta C_{42}
   &=24\nu^2 a+18\nu u b+vc-2hr,\\
 M_2=\frac{5\nu}{k^2}\delta C_{43}
   &=3\nu^2 b+\tfrac23\nu u c+5v d,\\
 M_3=\frac{5}{k^2}\delta Q_4
   &=L_a a+L_b b-15\nu^2 e-(15\nu^2/2+6h)r,\\
 L_a&=12(8\nu hT-\nu^2-2v)=12(4Du-8u^2-5\nu^2+2v),\\
 L_b&=(18/\nu)(Dv/2-uv).
\end{aligned}
\]
The determinant in columns \((a,b,e)\) is \(-1080\nu^6\). Thus all three inhomogeneous rows can be solved at every individual point. The column of \(j_4\) vanishes identically.

Here is a short derivation from the Boozer equations. Use angular variables \((\xi,\zeta)\), \(q=\xi^2+\zeta^2\), and write \(a_1=1/k,\ d_1=k,\ b_1=k\sigma\) for the first-order shape. The variation of the quartic coordinate has
\[
 \delta Z_4=0,\qquad \delta X_4=a_1 F,\qquad
 \delta Y_4^*=d_1\int_0^\zeta(-d_1\partial_\xi\delta X_4+b_1\partial_\zeta\delta X_4)\,d\zeta,
 \qquad F=\delta B_4+rq^2/4 .
\]
These follow from \(E_1,E_3,E_4\) in order. \(E_5\) gives \(\delta\beta_3=-2rq\zeta/\nu\). In the degree-five terminal combination \(E_2-\partial_\theta E_1/5\), the varied quartic coordinate couples only to the first-order coordinate. These substitutions give the displayed matrix. The earliest term containing \(j_4\,q^2\partial_\theta V_1\) has degree five in the field-line derivative and enters the angular dot product at degree six. An implementation using the original X28 terminal identity separately verifies the matrix on symbolic variable-curvature jets. For this second calculation the contributions containing \(V_2,V_3\) cancel on subtracting the zero-new-constant rows, allowing those two coordinates to be set to zero. [Direct variation](level5_matrix.py) · [Two-derivation certificate](rank_certificate.py) · [Transcript](rank_certificate.txt)

## Rank along an orbit

**Constant \(k\).** If \(u=x=P\) moves, \(M_2=0\) is a polynomial identity in \(x\). Its quadratic, linear and constant terms force \(d=c=b=0\). Then \(M_1=0\) gives \(a=hr/(12\nu^2)\). On this two-dimensional space the remaining row is
\[
 M_3=-15\nu^2 e-\left(15\nu^2/2+7h+2h^3+(2h/\nu^2)G\right)r,\qquad
 G=x^2-4\nu hT .
\]
If \(G\) were constant, \(T=(x^2-G)/(4\nu h)\) would be a quadratic polynomial on the moving \(x\)-line. Its pole at infinity has \(\mu=1+2\nu h\lim(T/x^2)=3/2\). The \(Q_2\) necessary condition \(40\mu^2-23\mu+1=0\) excludes it already at level 3. Thus \(G\) moves and \(e=r=0\) in the homogeneous kernel. This proves rank 6, including on all of M141's moving helical lower germs. At constant \(k,P\), the Riccati identity gives constant \(T\) and the pointwise rank is the orbit rank. [Quadratic-pole calculation](constant_curvature.md)

**Variable \(k\).** The function \(h\) moves. If \(u\) is constant, \(v=u^2+\nu^2h^2\) moves. The coefficient of \(h^2\) in \(M_2\) forces \(d=0\). In \(M_1\) the quadratic and linear terms in \(h\) force \(c=r=0\). The remaining equations force \(b=a=e=0\). If \(1,u,v\) are linearly independent over the constants, \(M_2=0\) instead gives \(b=c=d=0\) immediately, and the other two rows force \(a=r=e=0\).

It remains to take \(u\) moving and \(v=v_0+v_1u\). From \(M_2=0\),
\[
 b=-5v_0d/(3\nu^2),\qquad c=-15v_1d/(2\nu).
\]
If \(4v_0+v_1^2\ne0\), \(h\) is independent of \(1,u\), since \(\nu^2h^2=v_0+v_1u-u^2\) has two distinct roots. Now \(M_1\) forces \(r=0\). Its coefficient of \(u\) is \(-15(4v_0+v_1^2)d/(2\nu)\), forcing \(d=0\). Again the rank is 6.

If \(4v_0+v_1^2=0\), write \(\lambda=v_1/2\). Then \(v=2\lambda u-\lambda^2\) and \(\nu h=\pm i(u-\lambda)\). Exactly one complex slope \(u\pm i\nu h\) equals \(\lambda\). Substitution into \(M_1,M_2\) gives
\[
 r=0,\qquad (a,b,c)
 =\left(-\frac{5\lambda^3}{8\nu^3},
          \frac{5\lambda^2}{3\nu^2},
          -\frac{15\lambda}{\nu}\right)d .
\]
In \(M_3\), use \(Dv=2\lambda Du\). The \(Du\) terms cancel, and the last condition is
\[
 e=\left(\frac{\lambda^5}{\nu^5}+\frac{5\lambda^3}{2\nu^3}\right)d .
\]
This gives exactly one kernel direction among the six active constants. Reality with \(\nu\ne0\) would make \(u,h\) both constant if either complex slope were constant.

## Rational recovery

Write the normalized equations as \(M(y)\theta+f(y)=0\) in the active constants \(\theta=(a,b,c,d,e,r)\). The zero-new-constant part \(f\) is obtained by the same finite recurrence. On a regular reduced chart both \(M,f\) are rational functions of the lower state after differentiating its rational flow. This applies, for example, on M141's \(k\nu T(P^2+T^2)\ne0\) chart. The matrix itself and the rank proof use only \(k\nu\ne0\) and the unreduced Riccati identity. On constant curvature, \(Q_2\) gives a rational flow on \((P,T,DT)\) already at \(T\ne0\), and \(T\equiv0\) has the scalar Riccati flow.

Stack the rows \(D^j M\) for \(0\le j\le3\), differentiating \(f\) at the same time. Over the meromorphic functions on the orbit, the row space starts at dimension 3 in six columns. At each derivative it grows, or it is stable under \(D\) and will stay fixed. Hence three derivatives suffice. The row space at stabilization has a constant basis along the orbit. Indeed, differentiate a reduced row-echelon basis. Each derivative is in its row space, and all its pivot coordinates are zero. Hence the derivatives are zero. The stabilized dimension is precisely the orbit rank computed above. This argument concerns rank on a subarc and allows a turn or a high-order zero at a selected point.

Choose \(r_*\) independent rows including the original three and \(r_*\) pivot columns. Set the remaining coordinates to zero and solve this square linear system with right-hand side \(-D^j f\). Its determinant is the only extra guard for that choice of rows and columns. Cramer's rule gives a vector \(\Phi(y)\) of \(r_*\) rational functions. If a constant solution exists, the constant kernel lets one set its nonpivot coordinates to zero, so it gives \(\Phi\) on the subarc. Conversely, constant \(\Phi\) solves all three original rows everywhere on that subarc, since they were included in the solve. Thus \(\Phi\) constant is necessary and sufficient for extension of a level-\(\le4\) orbit to level 5 there. On a connected analytic orbit the identities extend across isolated chart or minor zeros wherever the original rows are defined.

For variable curvature, where \(Dh\ne0\) and \(Du\,D^2v-Dv\,D^2u\ne0\), \(M_2,DM_2,D^2M_2\) recover \(b,c,d\). Then \(M_1,DM_1\) recover \(a,r\) and \(M_3\) recovers \(e\), taking the same operations on the offsets.

For moving constant curvature use \(\partial_x=(Dx)^{-1}D\), write primes for \(\partial_x\), and let \(f_i\) be the normalized offsets. The rows \(M_2,M_2',M_2'',M_1\), with their offsets, give
\[
 d=-f_2''/10,\qquad c=-3(f_2'+10xd)/(2\nu),\qquad
 b=-(f_2+\tfrac23\nu xc+5vd)/(3\nu^2),\qquad
 \alpha=-f_1-18\nu xb-vc .
\]
Here \(\alpha=24\nu^2a-2hr\). Set \(K=-(15\nu^2/2+7h+2h^3+2hG/\nu^2)\). The last two rows \(M_3,M_3'\) give
\[
 r=-\frac{f_3'+L_a'\alpha/(24\nu^2)+L_b'b}{K'},\qquad
 a=\frac{\alpha+2hr}{24\nu^2},\qquad
 e=\frac{f_3+L_a\alpha/(24\nu^2)+L_b b+Kr}{15\nu^2}.
\]
Only the row coefficients and offsets are differentiated in the recovery. The guards \(Dx\ne0,\ G'\ne0\) hold on a subarc of every moving constant-curvature lower orbit. Constancy of the resulting six rational functions is equivalent to level 5 there. The rigidity theorem excludes that possibility on a moving arc. [Constant-curvature theorem](constant_curvature.md)
