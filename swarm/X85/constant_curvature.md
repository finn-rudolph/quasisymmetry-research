# Constant curvature with pressure at level 5

**Theorem (CC_p).** On X28's particular \(\phi\)-independent \(\beta\) branch, take \(B_0=\eta=1\), arclength \(s\), and \(\nu\ne0\). Every germ through level 5 with \(\kappa=k\ne0\) constant on an arc is Killing. This holds over \(\mathbb C\), and hence on real arcs, for all profile constants and arbitrary torsion. Stellarator symmetry and closure of the axis are unnecessary. Level 5 here is X28 physical order 4. The helical examples through level 4 show that the level bound is sharp. [X28, Theorem B](../X28/theorem.md) · [M141 review, verdicts 1, 2 and 8](../M141/REVIEW.md)

Write \(x=P=-\nu\sigma\), \(T=\tau-I_2+\nu/k^2\), and \(D=d/ds\). The Riccati equation gives
\[
 Dx=x^2+c_0+cT,\qquad c_0=\nu^2(1-k^{-4}),\qquad c=2\nu/k^2.
\]
If \(x\) is constant, this equation makes \(T\) constant. All the axis data are then constant in the Frenet frame, giving the Killing germ. Suppose \(x\) moves. We may restrict to an arc with \(Dx\ne0\). If \(T\) vanishes throughout that arc, it is already an algebraic function of \(x\). Otherwise we may first restrict to \(T\ne0\).

## Algebraicity at level 4

Put \(U=DT\). The coefficient of \(D^2T\) in \(Q_2\) is \(8T/3\). Solving gives \(DU=F(x,T,U)\), a Laurent polynomial in \(T\). In \(C_3\), substitute this equation and its derivatives. Denote the result by \(R\). A solution satisfies both \(R=0\) and \(DR=0\). Their degrees in \(U\) are 3 and 4. At \((x,T,U)=(\lambda,\lambda^{1/2},\lambda^{3/2}v)\) their leading coefficients, at powers \(9/2\) and \(11/2\), are
\[
 f=-3v^3+13v^2-28v+9,\qquad
 g=(30v^4-129v^3+229v^2-264v+44)/2 .
\]
Both retain full degree, and \(\operatorname{Res}_v(f,g)=-1538193267/8\). In the scaled Sylvester determinant the leading coefficient is therefore nonzero at every specialization of the constants. Clearing powers of \(T\) gives a nonzero polynomial in \(x,T\) vanishing on the orbit. Hence \(T\) is algebraic over \(\mathbb C(x)\). This argument uses \(Q_2,C_3\) and differentiates only in the \(Q_2\) flow. In particular it applies when \(P^2+T^2=0\).

Use the smooth projective model of \(\mathbb C(x,T)\). The derivation extends as \(D=(Dx)d/dx\), so \(U\) and every higher derivative belong to the same field and the hierarchy gives identities there. On the regular subarc the original ODE is analytic. Equivalently one can work directly with its germ and the algebraic relation. The curve has a place over \(x=\infty\), even when \(T\) itself is constant.

## Poles of \(T\)

All balances below are valuations of algebraic functions, with arbitrary Puiseux denominators. If \(T\sim Hx^a\) grows at a pole of \(x\), take \(H\ne0\).

| Exponent | Necessary balance | Consequence |
|---|---|---|
| \(0<a<2\) | \(Dx\sim x^2\). The top of \(TF\) is \(x^2T^2/2+5xTU/2-U^2\). Equating it to \(TD^2T\) gives \((a-1)(4a+1)=0\). | \(a=1\). Here \(R/x^5\to-9H(H^2+1)\), so \(H^2=-1\). |
| \(a=2\) | Put \(\mu=1+cH\). Then \(U/x^3\to2H\mu\) and \(D^2T/x^4\to6H\mu^2\), also at \(\mu=0\). The acceleration requires \(40\mu^2-23\mu+1=0\), while \(R/x^8\to-31H^3\mu/2\). | No value of \(\mu\) satisfies both. |
| \(a>2\) | \(Dx\sim cT\), and the sole top term of \(TF\) is \(-U^2\). The acceleration requires \(a(3a-1)=0\). | No such pole. |

There are also **no poles of \(T\) over finite \(x\)**. If \(x\to x_0\), write \(w=1/(x-x_0)\) and \(T\sim H w^a\) with \(a>0\). Then \(Dw\sim-cH w^{a+2}\) and \(U\sim-caH^2 w^{2a+1}\). Again the sole top term of \(TF\) is \(-U^2\). The two sides of \(TD^2T=TF\), at order \(w^{4a+2}\), require \(a(3a+1)=0\). The certificate checks each entire open weight interval by comparing affine weights at both endpoints, or at the finite endpoint and along the unbounded ray.

## Bounded \(T\) at a pole of \(x\)

Write \(T\to T_*\), allowing \(T_*=0\). Here \(Dx\sim x^2\) and \(D^jT=o(x^j)\) for \(j\ge1\), by differentiating the Puiseux expansion. Give \(x\) weight 1 and \(D^jT\) weight \(j\). In the **undivided** equations the largest weights of \(Q_3,Q_4\) are 6 and 10. After dividing by \(x^6,x^{10}\), every top monomial containing a positive-order \(T\) derivative tends to zero. The two limits satisfy
\[
\begin{aligned}
 A_3&=\frac{k^2\nu}{4}\lim\frac{Q_3}{x^6}
      =13k^2I_2-14k^2T_*-37\nu,\\
 A_4&=\frac{5\nu^3}{108}\lim\frac{Q_4}{x^{10}}
      =-91k^2I_2+98k^2T_*-61\nu .
\end{aligned}
\]
Thus \(7A_3+A_4=-320\nu\ne0\). This extends the helical identity to every bounded Puiseux branch, including \(T\equiv0\). No new level-5 constant enters. This is the only step in the proof using level 5. [Helical identity](../M141/REVIEW.md)

## The isotropic direction forces a conic

Every pole of \(x\) now has \(T=Jx+h\), \(J^2=-1\), \(h=o(x)\). For \(h\sim Hx^t\), \(-1<t<1\), one has
\[
 x^{-t-j}D^j h\ \longrightarrow\ H\,t(t+1)\cdots(t+j-1).
\]
The formula also holds when the product vanishes. In the undivided \(Q_2\), the coefficient at weight \(3+t\) is
\[
 \frac43 JH(t-1)(2t+3).
\]
It is nonzero throughout this interval. Thus \(h=O(x^{-1})\) at every pole, including \(h\equiv0\). It follows that \(x^2+T^2\) is bounded at every pole of \(x\). At all other places \(x,T\) are both regular by the finite-\(x\) argument. A regular function on a connected projective curve is constant, so
\[
 x^2+T^2=A\in\mathbb C .
\]
The argument allows opposite \(J\)'s at different poles and allows \(A=0\).

## No conic passes level 4

At one pole use the expansion \(T=Jx\sqrt{1-A/x^2}\) with square root tending to one. Write \([x^d]\) for a Laurent coefficient there and set
\[
 z=A/k^2,\quad y=I_2^2/k^2,\quad b=Jb_{11}/k^2,\quad m=bk^4,\quad B=4b_{20}-2b_{02}+p_\psi(0).
\]
Here \(p_\psi(0)\) is the constant called \(\mathtt{pp}\) in the engine. The following three coefficients must vanish.

| Normalized Laurent coefficient | Value |
|---|---|
| \(3[x^2]Q_2/k^2\) | \(-4z-B+4y+12b-2\) |
| \(-3[x]Q_2/(2J\nu)\) | \(8z-2B-2y+3m-6b+4\) |
| \(12[x^3]C_3/(Jk^2)\) | \(-260z-25B+20y+6m+60b-19\) |

Their coefficient matrix in \((B,y,m)\) has determinant \(-180\). They give
\[
 B=-1-84z/5,\qquad y=1/4-16z/5-3b,\qquad m=-16z-11/6 .
\]
After substitution, \([x^4]Q_3=6+171z/5\), so \(z=-10/57\) and \(m=37/38\). But \([x^{-2}]Q_2=-k^6z^2 b/2\) forces \(b=0\), whereas \(m=bk^4\ne0\). This also excludes the two lines \(T=\pm ix\) individually.

For the coefficient computation, put \(q=1/x\) and \(h=J(\sqrt{1-Aq^2}-1)/q\). Then \(Dq=-1-cJq-c_0q^2-chq^2\) is regular. Apply \((Dq)d/dq\) to the Taylor series of \(h\), keeping one extra input order for each derivative. The certificate retains every monomial able to reach each displayed exponent. No division by \(A\), \(b_{11}\), \(I_2\), or \(P^2+T^2\) occurs. The resulting contradiction at a place forced by algebraicity proves the theorem.

## Verification and implications

The two polynomial derivations start with the same first-order data and Riccati equation. One specializes the X28 recurrence with M23's pressure sources. The other constructs the coordinate coefficients from the five Boozer equations. In degree \(n\), \(E_1\) determines \(Z_n\), \(E_3\) determines \(X_n\), and \(E_4\) determines \(\partial_v Y_n\). The degree-\(n+1\) combination \(E_2-\partial_\theta E_1/(n+1)\) then determines the free \(u^n\) coefficient in \(Y_n\) and gives the obstruction. The angular equations for \(\beta\) are solved directly in \(E_5\). The exporters agree on all six complete symbolic polynomials, with \(T,D T,\ldots\) free. The certificate also compares the inputs in the isotropic chart. All consequent identities above are exact and internally checked. A swarm referee has yet to review the proof. [Certificate](cc_certificate.py) · [Transcript](cc_certificate.txt) · [Direct Boozer reconstruction](boozer_direct.py)

For an analytic Euclidean full-profile tube with a closed elliptic axis whose normalized germ lies on this branch, X82's two-function area criterion reduces to constancy of \(\kappa\) on an arc. Indeed, the theorem gives constant \(\sigma\). In the first-order map \(N=a u,\ L=b u+d v,\ ad=1,\ b=d\sigma\), the mixed normal Hessian of \((u^2+v^2)/2\) is \(-b/d=-\sigma\). A flux reparametrization multiplies this Hessian on axis by a constant. X82 then gives the Killing field and the area criterion. Whether every such tube lies on this branch remains X82's open question 5. [X82 review, verdict 4 and open questions](../X82/REVIEW.md)

On the stated class, a universal pressure (R5) for germs would be equivalent to all level-5 germs having constant curvature. For unrestricted local germs the latter assertion already fails on X31's certified varying-curvature, nonclosing level-5 example. The conditions \(\nu\eta\ne0\), the particular \(\beta\) branch, and the constant-curvature hypothesis delimit the present theorem. The proof uses the finite hierarchy on a smooth arc and establishes no analyticity or physical branch realization for arbitrary fields. [X31 result, item 3](../X31/result.md)
