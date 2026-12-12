# Fields, sections and one displayed contour

X146, internal derivation (CLAIM). Source conventions are those of [Sengupta et al., lines 116–129, 250–309, 331–335](../../refs/vacuum_nested_surfaces.tex). I use $N_f\ge1$ for their $N$. All phases are real. The scope here and in the companion arguments is the **open chart** in their appendix.

## 1. Reconstruction

Take $0<k<1$, $m=k^2$, $K=K(m)$, $K'=K(1-m)$, $\kappa L=4N_f K'$, and
$$
 x=\kappa(u-u_0),\quad y=\kappa(v-v_0),\quad \tau=\kappa\zeta+\delta,\qquad |x|,|y|<K .
$$
The axis $(u_0,v_0)$ lies in the same geometric chart as the field. Let $\lambda,\nu,\mu$ be chosen so
$$
 4P=\lambda-\nu,\quad 4E=\lambda+\nu-2\mu,\quad
 4D=(\lambda-\mu)(\mu-\nu),\quad D=P^2-E^2 .
$$
Thus $l=P+E=(\lambda-\mu)/2,\ n=P-E=(\mu-\nu)/2$.

* Paraboloid, $u>|v|,\ L=2\pi$. Use $\lambda=2\cosh(u+v),\ \nu=-2\cosh(u-v),\ \mu=2\sin2\zeta$. In axes rotated through $\pi/4$ the map is
$$
 ((\sinh u-\sinh v)\cos(\zeta-\pi/4),\
 (\sinh u+\sinh v)\sin(\zeta-\pi/4),\
 \sinh u\sinh v+\tfrac12\sin2\zeta).
$$
* Ellipsoid, $0<m_g<1$, $K_g=K(m_g)$, $K_t=K(1-m_g)$, $L=8K_t$.
Use $R=(u+v)/4\in(0,K_g)$, $S=(u-v)/4\in(-K_g,K_g)$, $T_g=(\zeta+K_t)/2$,
$\lambda=\mathrm{sn}^{-2}R$, $\nu=m_g\mathrm{sn}^2 S$, $\mu=\mathrm{dn}^2 T_g$. The map is
$$
 (\mathrm{cn} R\,\mathrm{sn}T_g\,\mathrm{dn} S,\enspace
 \mathrm{dn}R\,\mathrm{cn}T_g\,\mathrm{cn} S,\enspace
 \mathrm{dn}T_g\,\mathrm{sn} S)/\mathrm{sn} R .
$$
Here $R,S$ use $m_g$ and $T_g$ uses $1-m_g$.

In both cases $\lambda>\mu>\nu$. Direct differentiation gives the diagonal metric in $(u+v,u-v,\zeta)$ with entries $Pl/2,Pn/2,D$. For example the ellipsoidal components squared are
$(\lambda-1)(1-\mu)(1-\nu)/(1-m_g)$,
$(\lambda-m_g)(\mu-m_g)(m_g-\nu)/(m_g(1-m_g))$,
$\lambda\mu\nu/m_g$. For distinct $a,b\in\{\lambda,\nu,\mu\}$ the sum of their mixed products of component derivatives is zero by interpolation of a linear polynomial at $0,m_g,1$. The diagonal entry at $a$ is $(a-b)(a-c)/(4a(a-1)(a-m_g))$ for remaining $b,c$, giving the asserted metric by the Jacobi derivative formulas, with continuity at turning points. Hence in $(u,v,\zeta)$ the transverse block has diagonal $P^2$ and off-diagonal $PE$. The signed volume coefficient is $\sigma PD$ ($\sigma=\pm1$).

Write $p=\mathrm{sn}(K+x)=\mathrm{cd}(x)$ and $q=1/(k\,\mathrm{cd}(y))$. Primes here mean derivatives in $x,y$. Put $(r,c,\Lambda)=(\mathrm{sn},\mathrm{cn},\mathrm{dn})(\tau|1-m)$ and $d_j=c^2+m j^2 r^2$. The derivative of the paper's $k^{-1}\log(\mathrm{dn}-k\,\mathrm{cn})$ is $\mathrm{sn}$. The two profiles are $p(x+i\tau),q(y+i\tau)$ since $\mathrm{sn}(z+iK')=1/(k\,\mathrm{sn}z)$. The addition formula gives potential derivatives
$$
 b=p'rc/d_p,\qquad e=q'rc/d_q,\qquad A=\Lambda(p/d_p+q/d_q)>0
$$
in $u,v,\zeta$. With $h_0=E/P$ the contravariant field and its square strength are
$$
 B=(b-h_0 e,e-h_0 b,A)/D,\qquad F=(b^2+e^2-2h_0be+A^2)/D .
$$
The potential gives zero curl. Multiplying the divergence by $PD$ and using Cauchy–Riemann gives $b(P_u-E_v)+e(P_v-E_u)+A P_\zeta=0$. Constant pressure works.

The preserved label is
$$s=\Lambda(q-p)/\sqrt{d_p d_q},\qquad s_0=1/k-1.$$
Indeed $s_x=-\Lambda p' J/(d_p\sqrt{d_p d_q})$, $s_y=\Lambda q' J/(d_q\sqrt{d_p d_q})$ with $J=c^2+m p q r^2>0$. Thus $e s_x+b s_y=0$. Also $b s_x+e s_y+A s_\tau=0$ on substituting $j'^2=(1-j^2)(1-m j^2)$ for $j=p,q$ and differentiating in $\tau$ with $r'=c\Lambda,c'=-r\Lambda,\Lambda'=-(1-m)rc$. These cancellations work for arbitrary separated $\lambda(u+v),\nu(u-v),\mu(\zeta)$. The section gradient points outward along every ray in the sense of a strictly positive radial derivative off center. At the axis $s=s_0$ and $s-s_0$ has a positive definite transverse quadratic part, seen at $\tau=0$ from $p''(0)=-(1-m), q''(0)=(1-m)/k$, then transported by the regular flow. The displayed tori are exactly the full enclosing regular contours staying in the chart throughout the circuit. No radius estimate is used below.

At $\tau\in K'\mathbb Z$ both profiles are real, with the reciprocal swap at odd multiples, and $A_\zeta=b=e=s_\zeta=0$. The potential is constant on each such section in the cover. Its increment between successive ones is $\pi/(\kappa k)$, as seen on axis by integrating $1/\Lambda+\Lambda/k$ via the amplitude (the two terms have equal quarter-period integrals). The circulation is $4\pi N_f/(\kappa k)$. At $\tau=0$, $s=q-p,\ A=p+q$. The flux form $\iota_B\mathrm{vol}$ divided by $\sigma$ is
$$
 (Pb-Ee)\,dv\wedge d\zeta+(Pe-Eb)\,d\zeta\wedge du+PA\,du\wedge dv .
$$
Consequently $2\pi I=\int_{q-p\le s}P(p+q)\,du\,dv$ on the enclosed disk, and with the paper's orientation $2\pi J_{\rm pol}=-\sigma\int_0^L\int_{u_0}^{u_+(s,\zeta)}Eb\,du\,d\zeta$ on $v=v_0$. See [periods](periods.md) for the return and separation.

## 2. Consequences on any torus

We use the [angular definition](../../OPEN_QUESTIONS.md), including resonance. On a regular torus with any smooth local first integral $s'$ with nonzero gradient, $B^\flat$ and $\iota_B dA_{\rm surf}/|\nabla s'|$ form a closed coframe (vacuum and divergence respectively). Integrating gives affine coordinates on the universal cover with a rank-two period lattice by integrating the wedge. The induced torus map has degree one and is a local diffeomorphism. These are Boozer coordinates after period normalization, as in [S5 lines 65–85](../../rounds/R21/strategy/strategy.tex). The duals are $Y=B/F$ and $Z=\nabla s'\times B/F$, with surface normal along $\nabla s'$. Hence angular QS requires one of the following.

1. Parallel resonance $G=BF=0$ everywhere.
2. A transverse constant generator $CY+Z$ kills $F$ with finite $C$, i.e. $(B\times\nabla s')\cdot\nabla F=C G$. This includes $C=0$.

Every compact invariant torus intersects each section transversely in embedded circles, since $B^\zeta>0$. A real section component runs along $Z$ as the potential is constant. For $C=0$ all $Y^jF$ are constant on that component. For $C\ne0$ the field $X=-Z/C$ tangent to the component satisfies $X(Y^jF)=Y^{j+1}F$ for all $j\ge0$ by commutation, and $F$ sweeps the whole nonconstant profile there. In particular $G$ cannot vanish on the entire circle. These facts require no choice of the speed of the transverse label. In the parallel case varying $F$ cannot pass the finite two-term equation.

On a real section
$$G=2A^3EE_\zeta/D^3.$$
If $E_\zeta\ne0$, parallel resonance is impossible since $E=0$ contains no circle ($E_v>0$ for paraboloids and $E_R<0$ at fixed $S$ for ellipsoids). Even $C=0$ is impossible there. Indeed constancy of $F$ and $G$ forces $E/D^{3/2}$ constant. This function is $(l-n)/(2(ln)^{3/2})$. Its two derivatives in $l,n$ vanish only at $l=3n$ and $n=3l$ respectively, never together. In the paraboloid $l,n$ are local coordinates. In the ellipsoid the only possible critical points have $S=0,\ l=3n$. They are saddles since the function has a strict maximum in $l$ and increases on varying $S$ from zero at fixed $l$ ($n$ has a strict maximum). A circle of constant value would force an interior extremum in the convex chart.

Conversely any real section with $E_\zeta=0$ rules out $C\ne0$. All real sections have $E_\zeta=0$ exactly when $N_f=1$ and $\delta=K'/2\bmod K'$ for either web (section spacing $L/(4N_f)$, reflection spacing $L/4$). Then $b,e$ are odd, $A,E$ even about such a section. The transverse ODE in $\zeta$ is odd and periodic, so its return is the identity wherever defined for a full circuit. The same reflection reasoning applies whenever even one real section is aligned.

## 3. Audit on a displayed leaf

This part confirms the common-pole test of [S5, lines 354–407](../../rounds/R21/strategy/strategy.tex). The inverse on a real interval and the orders at its far end are important. Here use dots for derivatives in physical $u,v$, and $s$ fixed at any regular displayed value. On $\tau=0$ the determinant of $(d\Phi,ds,dF)$ is $-A(\dot p F_v+\dot q F_u)$. Thus for finite $C$ and $p=t,\ q=t+s$ the necessary equation is
$$
 4D-(2t+s)\frac{dD}{dt}=\frac{\sigma C P (2t+s)D_\zeta}{\dot p\dot q}. \tag{1}
$$
This follows by differentiating $F=(2t+s)^2/D$ along the contour and using $F_\zeta=-A^2D_\zeta/D^2$. If a second filling has the same label up to regular relabeling, absorb the derivative in $C$.

Start at $x=0,y<0$ on the contour. The inverse for $q=t+s$ stays real analytic in $-K<y<0$ for $1\le t<\infty$. Continue $x$ from 0 to $iK'$ and then horizontally to $-K+iK'$. On the first segment $p=1/\mathrm{dn}(\Im x|1-m)$, on the second $p=1/(k\mathrm{cd}(\Re x))$. Thus $t$ goes from 1 to $1/k$ to infinity. Use $x$ as local parameter through the turn. Continue the identities with denominators cleared, so intermediate isolated poles or zeros need no exclusions. At the end, in convergent series with $\rho=1/(k\kappa)$,
$$
 u=u_*+\rho/t+O(t^{-2}),\quad v=v_*+\rho/t+O(t^{-2}),\quad
 (u_*,v_*)=(u_0+(-K+iK')/\kappa,\ v_0-K/\kappa).
$$
Both residues are positive by the reciprocal formula. Hence $\dot p,\dot q\sim-t^2/\rho$ and $\ddot p,\ddot q\sim2t^3/\rho^2$.

In the paraboloid $D=(\cosh(u+v)-\sin2\zeta)(\cosh(u-v)+\sin2\zeta)$. The imaginary parts are $\pi/(2N_f)$, and $\Re(u_*-v_*)=u_0-v_0>0$. The second factor cannot vanish. The first has at worst a simple zero in $1/t$ because $\sinh(u_*+v_*)\ne0$.

In the ellipsoid $R_*,S_*$ have imaginary part $K_t/(2N_f)$. In $0<b<K_t$,
$$
 \mathrm{sn}(a+ib|m_g)=
 \frac{\mathrm{sn}(a)\mathrm{dn}(b|1-m_g)+
 i\,\mathrm{cn}(a)\mathrm{dn}(a)\mathrm{sn}(b|1-m_g)\mathrm{cn}(b|1-m_g)}
 {\mathrm{cn}^2(b|1-m_g)+m_g\mathrm{sn}^2(a)\mathrm{sn}^2(b|1-m_g)} .
$$
Its square is finite, nonzero and real only for $a=0,K_g\bmod 2K_g$, then negative or in $(1,1/m_g)$ respectively. The derivative of the square never vanishes there or elsewhere in the open strip by the differential equation. Since $\Re S_*=S_0\in(-K_g,K_g)$, $\mu-\nu_*\ne0$. The factor $\lambda-\mu$ has at most a simple zero as $R=R_*+\rho/(2t)+O(t^{-2})$.

Thus all metric coefficients $P,E,D$ are finite and $D$ is of order 0 or 1 in $1/t$. The RHS of (1) is $O(t^{-3})$. A leading $D\sim d_j t^{-j}$ contributes $(4+2j)d_j t^{-j}$ on the left. This is impossible even for $C=0$.

For parallel resonance §2 leaves only alignment. Here $\mu$ has an endpoint value so $D_*\ne0$ by the same strip or hyperbolic tests. At the section $BG=0$ requires
$$
 0=F_{\zeta\zeta}+
 \big[(\dot p-h_0\dot q)F_u+(\dot q-h_0\dot p)F_v\big]/A .
$$
Indeed $b_\zeta=\dot p,\ e_\zeta=\dot q,\ A_{\zeta\zeta}=-\ddot p-\ddot q$. Multiplying by $PD$, the order-four part comes only from
$$4P(\dot p^2+\dot q^2)-8E\dot p\dot q-2PA(\ddot p+\ddot q).$$
Differentiated metric terms are $O(t^3)$ or smaller. In particular no division by $P_*$ is made. The coefficient of $t^4$ is $-8(P_*+E_*)/\rho^2\ne0$ since $D_*\ne0$. This finishes the single-contour check without assumptions about transform.
