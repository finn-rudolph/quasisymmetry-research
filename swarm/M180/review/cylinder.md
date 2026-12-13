# Independent cylinder checks

These calculations concern first variations of MHS about a smooth cylindrical base in a periodic cylinder. The definition in [smooth.md:118–120](../smooth.md#L118) allows pressure variations and imposes no independent condition of a varying foliation. The check [cylinder.py](cylinder.py) starts from acceleration and total pressure and uses no lane code.

## Reduction and singular ends

Write the base as $(0,T,Z)$, with $Z\ne0$. For one mode $e^{i(m\theta+kz)}$, write the perturbation as $(u,b,c)$, scalar pressure perturbation $q$, total pressure perturbation $\Pi=q+Tb+Zc$. Set $F=mT/r+kZ$ in this file, $L=m^2/r^2+k^2>0$. Linearizing $\nabla_B B=\nabla(p+|B|^2/2)$ and divergence in the moving cylindrical frame gives
$$
 \Pi'=iFu-2Tb/r,\quad im\Pi/r=iFb+(T'+T/r)u,\quad
 ik\Pi=iFc+Z'u,\quad (ru)'/r+i(mb/r+kc)=0 .
$$
Where $F\ne0$, put $u=iF\xi$. The last three equations give
$$
 D=\frac{(mT/r-kZ)\xi/r-F\xi'}{L},\qquad
 \Pi=FD,\quad b=mD/r-(T'+T/r)\xi,\quad c=kD-Z'\xi .
$$
Thus $q=-p_0'\xi$, and $r(iFu-2Tb/r-\Pi')=(f\xi')'-g\xi$ with
$$
 f=rF^2/L,\qquad
 g=2k^2p_0'/L + (r-1/(rL))F^2 + 2k^2(kZ-mT/r)F/(rL^2).
$$
This also verifies $k=0$ without division by $k$. The formulas and their [symbolic verification](cylinder.txt) agree with [newcomb.py](../checks/newcomb.py). They do not parametrize arbitrary modes on an interval with $F=0$.

At a finite-order zero $\rho>0$ of order $n$, write $x=|r-\rho|$. Flatness from the known side implies flatness of $\xi$ by division by a finite power of $x$. The system for $(\xi,x\partial_x\xi)$ in $\log x$ has bounded coefficients if $g=O(x^{2n-2})$. A nonzero solution has at worst power decay by integrating the norm inequality backwards. This covers simple zeros, $k=0$, and the stated double-zero test. On any compact subinterval with only simple zeros there are finitely many, so iterate continuation, mode by mode. This says nothing about the $(0,0)$ mode.

More generally suppose $g$ has order $j<2n-2$ on that side. With $\zeta$ tending to infinity and $|d\zeta|=|dr|/f$, one has $\xi_{\zeta\zeta}=fg\xi$. Write $Q=|fg|\sim C\zeta^{-\alpha}$ with $\alpha=(2n+j)/(2n-1)<2$. Smooth nonzero leading factors imply $Q^{(l)}=O(Q\zeta^{-l})$ for $l=1,2$ by differentiating with $\pm f\partial_r$. Put $\sigma=\int\sqrt Q\,d\zeta$, $y=Q^{1/4}\xi$. Then
$$
 y_{\sigma\sigma}=(\operatorname{sgn}g+E)y,\qquad
 E=Q''/(4Q^2)-5(Q')^2/(16Q^3),\qquad
 \int^\infty |E|\,d\sigma<\infty
$$
since the integrand against $d\zeta$ is $O(\zeta^{-2+\alpha/2})$. For positive sign the recessive solution has $y,y_\sigma\sim e^{-\sigma},-e^{-\sigma}$ respectively by [Liouville–Green](https://dlmf.nist.gov/2.7#iii), or directly by solving the terminal integral equation with kernel $\sinh(t-\sigma)E(t)$ on $t\ge\sigma$ in the norm $\sup e^\sigma|y|$ on a tail. Reduction of order gives the growing solution. Both exponential rates dominate powers since $\sigma\sim c x^{-(n-1-j/2)}$. The equation and its derivatives then give flatness of the decaying mode to every order, also after reconstruction. For negative sign conjugate the first-order system by the free oscillator. The resulting coefficient is integrable so the fundamental matrix has a nonsingular limit (apply the same estimate to its inverse). Nonzero real solutions oscillate with unbounded envelope in $\xi$ and cannot be flat.

For $k\ne0$, $p'_0(\rho)\ne0$ gives $j=0$. In the force-free case $g/f\sim4k^3/[(m^2+k^2\rho^2)(m\mu+k)]$, $\mu=T/(rZ)$, giving $j=n$. This proves X1 with exactly its local scope. The same order test also handles mixed pressure zeros by taking the order of the **combined** $g$ after cancellations.

## Bands and the exact helical statement

On a constant-twist plateau $T=\beta r Z$, $\beta m\ne0$, $k=-m\beta$, the tangential equations imply $p'_0 u=0$. Where $p_0'\ne0$ this sets $u=0$, then $\Pi=0$ and the radial and divergence equations force $b=c=q=0$. For Gold–Hoyle, $Z=(1+\beta^2r^2)^{-1}$, there is a different statement. For **any** smooth compactly supported $u$ in the open annulus take
$$
 \Pi=\frac{2\beta r Z^2 u}{im},\qquad
 b=-\frac{\Pi'}{2\beta Z},\qquad c=\frac{mb-i(ru)'}{m\beta r},
 \qquad q=\Pi-Tb-Zc=\frac{2i\beta r Z^2u}{m}.
$$
Direct substitution gives all four equations. Thus imposing $q=0$ as in [the brief test](../brief/gold_hoyle_ff.py) kills the mode, but the unrestricted linear problem has compactly supported modes. Requiring variation of a regular invariant label would also force $u=0$ by integrating $B_0\delta s=-u e^{i(m\theta+kz)}s'$ around a closed line. These distinctions matter for the claim in smooth.md:192–193.

For X2, $V=k\partial_\theta-m\partial_z$, $K=|V|^2$, $m\ne0$. The curl of $V\times B$ vanishes by commutation and divergence. On a collar of a cylindrical leaf the periods of this form vanish since its restriction to that leaf vanishes (the mean radial flux is zero in a filled cylinder). Write $V\times B=\nabla\psi$ there. In helical coordinates $u=m\theta+kz$, $B_r=-\psi_u/r$ and $\psi_r=rF$. Write $G=B\cdot V$. Pressure is also invariant since $d(Vp)=0$ and the flow is bounded on each compact radius torus. The $V$ component of force balance makes $G$ constant along the regular level curves of $\psi$ in the quotient, as is $p$. Near a full radius with $\psi_r\ne0$, these curves are graphs over the quotient circle. Use a primitive angular coordinate if necessary. Thus both profiles are smooth there.

Taking the curl for $B=\nabla\psi\times V/K+GV/K$ gives
$$
 J\cdot V=-K\left[\frac1r\partial_r\left(\frac{r\psi_r}{K}\right)+\frac{\psi_{uu}}{r^2}\right]-\frac{2mkG}{K}.
$$
The transverse force is $[(J\cdot V)\nabla\psi-G\nabla G]/K$, giving the stated equation. Differentiate it in $u$. The derivative solves a linear equation with smooth positive definite principal part on a small annulus and bounded potential, and vanishes on the known side. [Aronszajn, pp. 235–236](https://sites.math.washington.edu/~blwilson/Nodal/Aronszajn.pdf) applies. Thus a first departure at a positive radius must have $F=0$. At resonance the profile regularity may fail. It need not fail in every example.

## Referee replacement for the two failed examples

**CLAIM for separate checking.** The existence part of result 10 can be recovered for different bases without numerical shooting. This is a first-order statement in a periodic cylinder only.

Take $m=1$, $k=-a$, axial period $2\pi/a$ with $a>0$ sufficiently small. For $a\le t\le1$ set
$$
 d=\mu-a=-t(1-r^2)^n,\qquad T=r\mu Z,\qquad
 (n,p'_0)=(3,0)\ \text{or}\ (2,ar).
$$
With $H=(1+r^2\mu^2)Z^2/2$, solve
$$
 H'=-p'_0-2r\mu^2 H/(1+r^2\mu^2),\qquad H(0)=1/2 .
$$
This is radial balance. $H$ is analytic in $r^2$ and stays positive on a neighbourhood of $[0,1]$ uniformly for small $a$ by continuous dependence and compactness in $t\in[0,1]$ at $a=0$. Take $Z>0$. The base is Cartesian analytic, with an isolated zero of order $n$ of $F=Zd$ at 1. In the force-free case $\lambda=(2\mu+r\mu')/(1+r^2\mu^2)$ differs at 0 and 1.

With $K=1+a^2r^2$,
$$
 f=r^3 Z^2 d^2/K,\qquad
 g/a^2=2r^2p'_0/K + r^3Z^2[(a^2r^2-1)d^2-4ad]/K^2.
$$
For $t=a$, $0<-d\le a$ on $[0,1)$, so $g>0$ on $(0,1)$. For $t=1$ and $a\downarrow0$, $g/a^2$ converges uniformly to $-r^3Z_{a=0,t=1}^2(1-r^2)^{2n}$, whose integral is strictly negative. Fix a small $a$ for both signs.

The regular solution normalized by $\xi(0)=1$ is even analytic near zero, continuous in $t$ on compact radial subintervals of $[0,1)$. Indeed $f=r^3 f_0(r^2)$, $f_0(0)>0$, $g=r^3 g_0(r^2)$, with indicial roots $0,-2$ and no obstruction to the larger root. Equivalently integrate twice from $f\xi'(0)=0$ using the bounded Volterra operator on a small interval. At $t=a$ the solution is increasing and positive by the equation. At $t=1$ it has a zero before 1. Otherwise every smooth test $v$ vanishing near 1 satisfies
$$
 \int_0^1(fv'^2+gv^2)\,dr
 =\int_0^1 f(v'-v\xi'/\xi)^2\,dr\ge0 .
$$
The boundary term vanishes at 0. Cutting off the constant 1 over a layer of width $O(\epsilon)$ near 1 costs $O(\epsilon^{2n-1})$ in derivative energy, contradicting $\int g<0$.

There must be a parameter with the recessive solution at 1. Otherwise the number of interior zeros is locally constant in $t$. Indeed $g>0$ on a common left neighbourhood of 1 by the displayed formula. Every nonrecessive real solution eventually has $\xi$ and $\xi'$ of the same strict sign there by the asymptotics above. This sign pair at a fixed radius persists for nearby parameters and precludes any subsequent zero by monotonicity of $f\xi'$ while the sign holds. On the remaining compact interval zeros are simple and the left endpoint value is fixed. This proves local constancy, contradicting the two endpoint counts.

At the parameter so obtained extend the mode by zero for $r\ge1$. It is smooth by flatness. At 0 the reconstruction gives even analytic $u,b$ with $b(0)=iu(0)$, and odd analytic $c,q$. The Cartesian combinations have frequencies 0 and 2 with the frequency-2 coefficient $u+ib=O(r^2)$, and the axial and scalar terms have frequency 1. Hence all are Cartesian smooth. The real part gives a nonzero first variation, with $q=0$ on the force-free base. This argument makes no claim of a nearby nonlinear solution or of a Euclidean toroidal example.
