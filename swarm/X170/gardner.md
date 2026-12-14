# Gardner deformation of the reference ellipsoidal vacuum

**CLAIM, internal proof, with exact polynomial checks.** Negative answer to [0d9f7da2](../../knowledge/graph/0d9f7da2.md) on the common regular tube of [Sengupta et al.](../../refs/vacuum_nested_surfaces.tex), lines 326–329. There is no nonconstant angular QS torus for any smooth regular filling there, for every $|\epsilon|\le1/10$, including zero. This treats all helicities and rational and irrational transform, without a shear or sign condition on a candidate. The separated field-line differentials are unchanged as functions of a reparametrized flux label. A two-point obstruction on just one real section suffices.

The tube means the region of regular nested analytic levels about the stated axis, in the open ellipsoidal chart with $|x|,|y|<K$, avoiding the profile poles, as in the appendix of the source. No particular small radius is needed. In particular the proof applies on any connected such tube of the label below. This is a result within the chart and the parameter family, not about the continuation of the Cartesian solution beyond it.

## 1. Coordinates and profiles

Use [X146, sections §§1–2](../X146/sections.md). We keep $0<k<1$, $m=k^2$, and write $K=K(m)$, $K'=K(1-m)$ for profile quarter periods. The reference has
$$
 k=m_g=1/2,\quad K_g=K_t=K(1/2),\quad
 R_0=F(\pi/4\mid 1/2),\quad u_0=v_0=2R_0,
 \quad \kappa=K'/(2K_t),\quad \delta=0,
$$
where $F(\cdot\mid m_g)$ here is the incomplete elliptic integral. In particular the profile parameter $m=1/4$ differs from the geometric one. Set
$$
 x=\kappa(u-u_0),\quad y=\kappa(v-v_0),\quad \tau=\kappa\zeta,
 \quad R=(u+v)/4,\quad S=(u-v)/4 .
$$
The geometric coefficients are
$$
 \lambda=\mathrm{sn}^{-2}(R\mid m_g),\quad
 \nu=m_g\mathrm{sn}^2(S\mid m_g),\quad
 \mu=\mathrm{dn}^2((\zeta+K_t)/2\mid1-m_g),
$$
$$
 4P=\lambda-\nu,\qquad 4E=\lambda+\nu-2\mu,\qquad
 D=P^2-E^2=(\lambda-\mu)(\mu-\nu)/4.
$$
In the chart $0<R<K_g, |S|<K_g$, $P,D>0$ and the signed volume coefficient in $(u,v,\zeta)$ is $\sigma P D$ with constant sign $\sigma$.

Write $p=\mathrm{cd}(x\mid m)$, $q=1/(k\,\mathrm{cd}(y\mid m))$, so $p'^2=Q(p)$, $q'^2=Q(q)$ for $Q(z)=(1-z^2)(1-mz^2)$, and primes here are in $x,y$. Put
$$
 r=\mathrm{sn}(\tau\mid1-m),\qquad c=\mathrm{cn}(\tau\mid1-m),
 \qquad L=\mathrm{dn}(\tau\mid1-m),\qquad U=r^2,\quad V=c^2.
$$
Use $e=\epsilon$. For the deformation in the paper, apply $z\mapsto z/(1+e z)$ to $p(x+i\tau)$ and $z\mapsto z/(1-e z)$ to $q(y+i\tau)$. The undeformed first profile equals $(pL+i p'rc)/(V+mp^2U)$ and has squared modulus $(Vp^2+U)/(V+mp^2U)$ by the Jacobi addition formula, likewise for $q$. Define
$$
 d(z)=(mU+e^2 V)z^2+2eLz+V+e^2U,\quad
 N(z)=Lz+e(Vz^2+U),\qquad a=d(p),\quad b=d(-q).
$$
Then $a,b$ are positive away from the poles in this real chart. The covector of the deformed vacuum is
$$
 B^\flat=b_1\,du+b_2\,dv+A\,d\zeta,\quad
 b_1=rc p'/a,\quad b_2=rc q'/b,\quad
 A=N(p)/a-N(-q)/b=\frac{(p+q)J}{ab},
$$
$$
 J=L[V-e^2U+(mU-e^2V)pq]+e(V^2-mU^2)(p-q).
$$
Indeed the $b_i$ are the imaginary parts and $A$ the sum of real parts. The contravariant coefficients equal $(b_1-E b_2/P,b_2-E b_1/P,A)/D$. Vacuum follows by the same Cauchy–Riemann and metric identities as in X146.

## 2. Explicit conserved label

Set
$$
 d_0=(1-e^2)(m-e^2),\qquad K_0=e(2e^2-m-1),
$$
$$
 W=(m-e^4)L(q-p)+K_0+e(1-e^2)(1-m)U
 +e[2m-e^2(1+m)-(m-e^2)(1-m)U]pq,
$$
$$
 s=\frac{W/\sqrt{ab}-K_0}{d_0},\qquad
 H=d_0s^2+2K_0s+4e^2
   =\frac{W^2/(ab)-e^2(1-m)^2}{d_0}.                              \tag{1}
$$
These expressions are analytic on the real pole-free chart for the given parameters. At $e=0$ they reduce to X146's $s$ and $H$. On $\tau=0$ in the axis component $1+e p,1-e q>0$, and
$$
 s=\frac{q}{1-e q}-\frac{p}{1+e p},\qquad
 A=\frac{q}{1-e q}+\frac{p}{1+e p}.                                \tag{2}
$$
The label was obtained by solving the two cancellations valid for arbitrary metric weights. Its derivatives are
$$
 s_p=-\frac{J}{a\sqrt{ab}},\qquad s_q=\frac{J}{b\sqrt{ab}},
 \qquad s_\tau=\frac{rc\,(Q(p)b^2-Q(q)a^2)}{(p+q)(ab)^{3/2}} .
$$
Consequently $b_2s_x+b_1s_y=0$ and $b_1s_x+b_2s_y+A s_\tau=0$, proving $B s=0$. Two useful squares are
$$
 \frac{J^2}{ab}=L^2-H U V,
 \qquad
 \frac{Q(p)(b/a-1)+Q(q)(a/b-1)}{(p+q)^2}=H-m(q-p)^2 .                \tag{3}
$$
These are polynomial identities after clearing positive denominators. [gardner.py](gardner.py), [output](gardner.txt) check all the algebra by taking remainders modulo $L^2=1-(1-m)U$, with $V=1-U$. The label derivative in $\tau$ uses $U_\tau=2rcL$, $L_\tau=-(1-m)rc$.

The axial value $s_0=1/(k-e)-1/(1+e)$ gives $H_0=(1-k)^2=:\alpha$ and $H'(s_0)=2(1-k)(k+e^2)>0$. It is attained for all $\tau$ at $x=y=0$ by the derivative formula. Put $\beta=(1+k)^2$. On the axis $J>0$ by (2)–(3) and $L^2/(UV)\ge\beta$ where defined. Thus a surrounding tube exists, since the real section has a strict Morse minimum by (2) and the transverse velocity $B^\zeta$ is positive on the axis. More explicitly the same positivity persists on nearby sections and the transverse Hessian stays positive by the $s_p,s_q$ formulas. A regular nested level continuing these tori cannot reach $H=\beta$. It would meet a section where $L^2/(UV)=\beta$, since its toroidal degree about the axis is one. There $J=0$ by (3), and differentiating the first square at this minimum gives $H'(s)s_\tau=0$. As $H'>0$ for $s\ge s_0$, this would make the full differential zero. Thus $H<\beta$ and $A>0$ throughout this regular tube.

## 3. Period transfer to the undeformed family

Here is the reason arbitrary alternative fillings do not change the test. Let $a_1=x+y$, $a_2=x-y$ and write $Q_*(t)$ for the common one-variable elliptic function in [X146, periods §1](../X146/periods.md), namely
$$
 Q_*(t)=-\left(\frac{\mathrm{sn}' w}{\mathrm{sn} w}\right)^2,\qquad
 w=K+t/2+iK'/2 .
$$
The separated one-forms are
$$
 \omega_1=\frac{A\,da_1}{2s_{a_2}},\quad
 \omega_2=\frac{A\,da_2}{2s_{a_1}},\quad
 \omega_3=-\frac{2b_1}{s_x}d\tau=\frac{2rc\,d\tau}{\sqrt{L^2-H U V}} .
$$
Matching coefficients as in X146 gives the magnetic flux two-form up to the common factor $\sigma/(4\kappa^2)$ as
$ds\wedge(\lambda\omega_1+\nu\omega_2+\mu\omega_3)$.
Also $\omega_1+\omega_2+\omega_3=0$ on the level. The new observation is
$$
 (2s_{a_2}/A)^2=H-Q_*(a_1),\qquad (2s_{a_1}/A)^2=H-Q_*(a_2).
$$
Indeed the squares on the left are $(p'\sqrt{b/a}\ \pm q'\sqrt{a/b})^2/(p+q)^2$. The second identity of (3) shows that each differs from its **undeformed real-section** expression by exactly $H-m(q-p)^2$. The undeformed expression is $m(q-p)^2-Q_*(a_j)$ by the Jacobi addition identity of X146, periods §1. This proves the formulas without an inverse choice at the turns.

On a small interval above the axis the two periods are therefore exactly the functions $T(H),L_b(H)$ of [X146, periods §2](../X146/periods.md) for the undeformed field, with $H$ now given by (1). To spell out the cycles, on the real section the two lifted pairs $(a_j,2s_{a_{3-j}}/A)$ run once around their ovals in opposite senses. They are regular ellipse deformations near the Morse center, or equivalently $a_j=0$ has just two transverse intersections and $\omega_1=-\omega_2$ on the curve. At simple turns $da_j/w_j$ on $w_j^2=H-Q_*(a_j)$ is regular by $-2dw_j/Q_*'(a_j)$. On $y=0,x>0$ the lifted ovals have zero winding since $s_{a_1}=s_{a_2}=s_x/2>0$ there. This gives the meridian and longitude periods
$$
 T=2\int_{-a_H}^{a_H}\frac{\lambda(t)-\nu(t)}{\sqrt{H-Q_*(t)}}dt,
 \qquad L_b=\int_0^{4K'}\mu\,\omega_3 ,
$$
where $Q_*(a_H)=H$, $a_H>0$ small, and $\lambda(t),\nu(t)$ have the same offsets as in the undeformed geometry. The return rotation number is their signed ratio as in X146. In particular the derivative of $H$ with respect to the physical toroidal flux at the axis changes by the factor $(k+e^2)/k=1+2e^2$ for the reference, since the toroidal flux derivative with respect to $s$ has the same factor $T$ for both fields.

The accepted [X146 ellipsoidal period result](../../knowledge/graph/a712a9f3.md), [proof §4](../X146/periods.md), excludes a constant nonzero transform interval and excludes a zero interval unless a real section aligns with a metric reflection. The reference has $N_f=1,\delta=0$, so is unaligned. Thus the transform is nonconstant near the axis for every deformation here. The projective period direction depends real analytically on the regular label throughout the connected tube. For example one can transport cycles locally by the analytic vector $\nabla s/|\nabla s|^2$ and integrate the closed transverse form. Hence the direction is constant on no subinterval and irrational displayed tori are dense in label.

Every compact connected invariant torus inside this tube must be a displayed torus. Otherwise the restriction of $s$ to it has an interval of values including an irrational regular level, and the orbit closure contains that entire level, forcing equality by embeddedness and dimension. Any other smooth first integral in a neighbourhood of a displayed torus is constant on all sufficiently close displayed tori by density. Such tori lie in the neighbourhood by compactness. The alternative regular label is thus a regular scalar reparametrization, including at rational levels. For the lane's shear question alone one can alternatively use density in the *putative* sheared filling to make $s$ constant on each torus of that filling near the selected one.

## 4. Two points on the real section

Let $F=|B|^2$, $G=B F$. On the section $\tau=0$ the $b_i$ and $A_\zeta$ vanish. In particular
$$
 F=A^2/D,\qquad G=2 A^3 E E_\zeta/D^3 .
$$
Each regular level cuts this section in a closed curve enclosing the center. Its radial derivative is positive off the center by (2), since $p$ decreases with $|x|$ and $q$ increases with $|y|$. Take the two points
$$
 (x,y)=(t,-t),\quad(-t,t),\qquad t>0 .
$$
Both lie on the curve, since (2) is even in each argument and the chart restrictions on this line are symmetric. More explicitly, each ray meets the surrounding curve and the strict monotonicity makes $t$ unique. The points have the same $R=R_0$, opposite $S$, and the same $A,P,E,D,G$. At them $\lambda=2$ and $\nu\ge0$, while $\mu<1$ and $\mu_\zeta\ne0$. Thus $E>0$ and $G\ne0$. This excludes resonance.

For transverse QS the two-term equation with this regular label is necessary with a finite scalar constant on the torus, including possibly zero. On the real section its left hand side is, up to a fixed sign,
$$
 (B\times\nabla s)\cdot\nabla F
    =\frac{\kappa^2 A}{\sigma P D}
                   (s_x F_y-s_y F_x).
$$
The right hand side is a constant times $G$, identical at the two points. In the determinant on the left, the $A$ derivatives in $F=A^2/D$ reverse sign at the two points, as do $s_x,s_y$. The $D_S$ term reverses sign as well. But $D_R=\lambda_R(\mu-\nu)/4\ne0$ has the same sign and value there, since $0<R_0<K_g$. Its contribution to the determinant is
$$
 -\frac{A^2 D_R}{4\kappa D^2}(s_x-s_y),
$$
which is nonzero and opposite, since at $(t,-t)$ one has $s_x>0>s_y$. All the remaining contributions agree. This contradiction proves the result.

**Reproduction.** From the root run
`SW_MEM_GB=1 swarm/sw run X170 swarm/X170/gardner.py`.
The check is exact symbolic algebra for (1)–(3) and the axis values. The no-constant-period input is the accepted undeformed analytic argument above. No sampled shear or Fourier zeros enter the exclusion.

## 5. Extension to arbitrary unaligned ellipsoids

**Further CLAIM.** Keep any $0<k,m_g<1$, any axis location in the open ellipsoidal web, $K_t=K(1-m_g)$, $\kappa=N_f K'/(2K_t)$ for a positive integer $N_f$, and $\tau=\kappa\zeta+\delta$. Take any real $|e|<k$ and the regular nested axis tube in the same open chart. If $\delta\ne N_f K'/2\bmod K'$, no angular QS leaf exists there for any filling. With alignment the transform is identically zero on the displayed tube. In particular the entire family in this parameter range excludes a **sheared** angular leaf. For the latter case this is not a claim that there are no zero-shear selections.

The label, positivity, near-axis periods and transfer in §§1–3 use no reference specialization. On the axis the real parts have positive sum at $\tau=0$, the denominators are positive for $|e|<k$ (a pole would require a real profile at $rc=0$), and the same argument by (3) applies. For alignment, the displayed return map is identity by the period transfer and analytic continuation. Equivalently the line ODE in $\zeta$ has an odd right hand side about an aligned real section, since both profiles have real values there and the metric weights are even. This gives a whole region of closed lines, which precludes shear for any regular filling. In the unaligned case the period argument is unchanged and the displayed levels are forced. On $\tau=0$ one has $E_\zeta\ne0$ by the unaligned hypothesis. Indeed a stationary point of $\mu$ requires $\zeta=-K_t\bmod 2K_t$. Also $E_R\ne0$ at fixed $S$, so $E=0$ contains no section circle. Thus $G$ cannot vanish identically.

For the transverse case take
$$
 f(x)=\frac{\mathrm{cd}(x)}{1+e\,\mathrm{cd}(x)},\qquad
 g(y)=\frac{1}{k\,\mathrm{cd}(y)-e}.
$$
On the real section $s=g-f$, $A=f+g$. Parameterize a contour arc by $f=t,g=t+s$ and use dots on $f,g$ for actual $u,v$ derivatives. As in X146, sections §3, after dividing wherever regular the two-term condition requires
$$
 4D-(2t+s)\frac{dD}{dt}=\frac{\sigma C_* P(2t+s)D_\zeta}{\dot f\dot g},       \tag{4}
$$
where $C_*$ is constant. This follows directly by differentiating $(2t+s)^2/D$ along the contour as in §4 above. It includes $C_*=0$.

Start at $x=0,y<0$. Continue $x$ up the imaginary axis to $iK'$ and then in the negative real direction at this imaginary height. The values of $t$ go from $1/(1+e)$ to $1/(k+e)$ and then to infinity. In fact
$$
 f(i v)=\frac{1}{\mathrm{dn}(v\mid1-m)+e},\qquad
 f(u+iK')=\frac{1}{k\,\mathrm{cd}(u)+e}.
$$
Use the strictly increasing $\mathrm{cd}$ on $(-2K,0)$, whose values run from $-1$ to $1$. The endpoint is $x_*=u_*+iK'$ with $k\,\mathrm{cd}(u_*)=-e$. The simultaneous inverse $g(y)=t+s$ stays real with $y<0$ up to $y_*$ defined by $k\,\mathrm{cd}(y_*)=e$. Indeed $t+s$ starts strictly above $g(0)$, and $g$ has a nonzero derivative on this inverse branch. The reciprocal formulas are regular through any crossed zero of $\mathrm{cd}$. One can continue (4) with denominators cleared, using $x$ itself as parameter at the two turns. All identities are meromorphic there, including through intervening metric poles.

At the endpoint write $\rho_*=1/\sqrt{d_0}$. The convergent inverse expansions are
$$
 \begin{split}
 x&=x_*+\rho_*\left(t^{-1}+\frac{K_0}{2d_0}t^{-2}\right)+O(t^{-3}),\\
 y&=y_*+\rho_*\left(t^{-1}-\left(s+\frac{K_0}{2d_0}\right)t^{-2}\right)+O(t^{-3}).
 \end{split}
$$
Indeed $f_x^2=((1-et)^2-t^2)((1-et)^2-mt^2)=d_0t^4-2K_0t^3+O(t^2)$, and $g_y^2$ has the opposite cubic coefficient in $g$. Both derivatives have negative sign on the final branches. Hence $R-R_*^{\rm end}$ has exact order one in $1/t$, and $S-S_*^{\rm end}$ exact order two since $s+K_0/d_0=H'(s)/(2d_0)>0$.

Both limiting arguments $R,S$ have imaginary part $K_t/(2N_f)$, in the open strip $(0,K_t)$. The Jacobi sine there is finite and nonzero with nonzero derivative. To see it, use the addition formula in [X146, sections §3](../X146/sections.md). The denominator is positive and the two numerator parts cannot vanish simultaneously. A real square is possible only on the verticals through $0,K_g\bmod 2K_g$, giving respectively a negative square or a square strictly between $1$ and $1/m_g$, which avoids the stationary values. Thus $P,E,D$ stay finite, a zero of $\lambda-\mu$ has exact order one, and a zero of $\mu-\nu$ has exact order two. In particular if $D\sim D_j t^{-j}$ then $0\le j\le3$. The left side of (4) has leading term $(4+2j)D_j t^{-j}$, whereas the right side is $O(t^{-3})$ because both profile derivatives are of order $t^2$. In the only borderline case $j=3$, both factors vanish, so $P$ and $E$ vanish too. Then $D_\zeta=-2E E_\zeta$ and the right side is $O(t^{-5})$. This is impossible in every case.

The transfer to general $|e|<k$ is exact in the stated common web. For the paraboloidal geometry of X146 in the same axis tube, the separated calculation instead gives the undeformed constant return number [a712a9f3](../../knowledge/graph/a712a9f3.md) with relabeled flux. It therefore also excludes shear (if the displayed constant is irrational, alternative regular tori are forced by density, and if rational the lines are all closed).
