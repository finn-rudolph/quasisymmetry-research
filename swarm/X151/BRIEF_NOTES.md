# X151 brief notes

**Closest work.** [X28 H6](../X28/higher_order_reduction.md) gives weighted
integrals without a sign. [X31 §§1–4](../X31/result.md) certified closed
level-4 controls and a different, nonclosing level-5 point. [X87](../X87/result.md)
excludes bounded poles on algebraic orbits for real profiles. The new
question uses spatial closure on arbitrary real orbits, including
transcendental ones.

**First test, by hand, internally checked.** Take a common period $P$
of $k>0,\tau$ with $L=mP$, $m$ a positive integer, on a closed curve. Write
$dt=k\,ds$, $C=\int dt$, $r=1/k$, $q=\tau/k$ on that period.
Choose a fixed unit vector along the axis of its frame rotation (any
direction for identity). Its Frenet components $a,b,c$ are periodic.
Indeed the Frenet frame obeys $F(s+P)=R F(s)$ with
$R=F(P)F(0)^\top$ by uniqueness. Each repeat has the same projected
displacement, and their sum vanishes, so
$\int ra\,dt=0$ even if one repeat does not close.

With primes in $t$, $a'=b$, $b'=-a+qc$. For any periodic smooth $z$,
$$
\int zqc\,dt=\int(z''+z-r)a\,dt.
$$
Integrating $(e^{it}(a+ib))'=ie^{it}qc$ over a period starting anywhere
gives $|a+ib|\le d=\int|q|\,dt/(2|\sin(C/2)|)$ when the denominator is
nonzero. If $d<1$, reverse the vector if necessary so $c\ge\sqrt{1-d^2}$.
For one-sign torsion, $z=r$ now requires
$$
\sqrt{1-d^2}\int r|q|\,dt\le d\int |r''|\,dt.
$$

**Control.** Use the [X31 level-5 box](../X31/runs/pressure_fourth_candidate_cert.json)
of [§6](../X31/pressure_new_family.md), $h=k^2=A+B\cos u$,
$B=\sqrt{A^2-1}$, $u=2\omega s$, $\tau=\omega(\rho-1/h)<0$.
Here $1.104<A<1.105$, $0.464<\rho=J/\omega<0.465$,
$0.1503<\omega<0.1504$, so $B<0.471$, $0.633<h<1.576$.
Bound the $u$-mean of $\sqrt h$ by its chord on $[A-B,A+B]$
and Jensen's inequality to obtain
$$
21.4<(\pi/\omega)\sqrt{(A+1)/2}\le C\le(\pi/\omega)\sqrt A<22.
$$
The $u$-mean of $1/h$ is one by the tangent half-angle substitution.
Thus $\int|q|\,dt=\pi(1-\rho)$, $|\sin(C/2)|>0.95$, $d<0.89$.
Jensen applied to $h^{-3/2}$ and $h^{-1/2}$ as powers of $1/h$ gives
$\int r|q|\,dt\ge\pi(1-\rho)>1.68$.
Also $r'=\omega B\sin u/h^2$ has one extremum per half-cycle since
$A x+2B-Bx^2$ increases strictly on $[-1,1]$ for $x=\cos u$.
Thus $\int|r''|\,dt\le4\omega B/0.633^2<0.71$.
The required inequality has left side $>0.75$ and right side $<0.64$.
Any smooth closing length must be a period of the nonconstant cosine in
$k^2$, hence a multiple of $\pi/\omega$. This excludes all such lengths.

**Likely limit and recommendation.** Near $C\in2\pi\mathbb Z$ or for
large absolute torsion this bound loses control. Even the closed M23
$I_2=0$ example has $\int|q|\,dt=\pi$. Launch X151. The exact moment
survives those limits and can be paired with the pressure rows. The scope
is S6 §7.2 with numerical checks assigned separately. Success would settle
the covered analytic elliptic branch of Question 1.
