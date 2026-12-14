# Classification for a separated vertical energy

**CLAIM, internal proof.** This is a family-wide result. It does not impose any Fourier assumption in magnetic angles and does not prescribe the horizontal dependence. The time variable below is the actual flow time of $B$.

**Theorem.** In the analytic Cartesian filling of the [brief](BRIEF.md), suppose that for some constant unit vector, called vertical, the pressure satisfies
$$
             p+\tfrac12 B_z^2=p_0-V(z).                            \tag{1}
$$
Assume nonconstant pressure and nonzero shear on some regular torus. Then either a rotation preserves $B$, or, up to rigid motions, uniform scaling of length and field and a pressure constant, the field belongs to the sheared Landreman–Issan family throughout the given regular tori, on the branch covered by [a8cbc327](../../knowledge/graph/a8cbc327.md). In the latter case **no regular torus is angular QS**. In particular in this family the occurrence of even one angular QS torus in a nonrotational analytic filling forces zero shear everywhere. The axis, pressure well and horizontal Fourier content are not assumed nondegenerate or prescribed. One may assume (1) on just an open set, since vanishing of both horizontal derivatives continues analytically, and the one-variable germs continue uniquely on the interval of heights.

The shear hypothesis only serves to identify a second invariant with a pressure profile. In particular the classification also applies given an interval of irrational directions. The theorem leaves general pressure laws open. Its scope includes every analytic equilibrium with a vertical pressure separation (1), including possible nonlinear couplings of horizontal phase to pressure. For the explicit solutions see [Landreman §3](../../refs/analytic_3d_equilibrium.tex#L466) and [Issan et al. §3](../../refs/equilibria_without_stellarator_symmetry.tex#L373).

## 1. First-order identities

Use $B=(u,v)$ with $u$ horizontal, $v=B_z$. Write $D=B\cdot\nabla$, $Z=\partial_z$, and $C=(i u)\cdot\nabla$ where multiplication by $i$ rotates through $+\pi/2$ in the oriented horizontal plane. Put
$$
 E=p_0-p=V(z)+v^2/2,\quad R=|u|,\quad d=Zv,\quad T=Cv,\quad S=ZE=V'+v d .
$$
Neither $u$ nor $v$ vanishes identically. Otherwise compact tori are impossible or nonconstant pressure would have planar regular levels. Since $D E=0$,
$$
 Dz=v,\qquad Dv=-V',\qquad Z R^2=0 .                             \tag{2}
$$
The last equality follows by comparing vertical tension with $\partial_z(p+|B|^2/2)$. Horizontal force balance and solenoidality give
$$
 Zu=-i h u,\qquad \operatorname{curl}_{xy}u=h v,\qquad
 \operatorname{div}_{xy}u=-d,                                    \tag{3}
$$
for an analytic scalar $h$. In fact horizontal tension minus the gradient of $R^2/2$ is $i u\,\operatorname{curl}_{xy}u+v Zu=0$. Near $u\ne0$ use the phase derivative of $u$ in (3), and near $v\ne0$ use the curl quotient. They agree and extend the identities by continuity. In three-dimensional notation
$$
             \operatorname{curl}(u,0)=h B .
$$
Consequently $D h=0$. The sheared interval has a dense set of irrational tori, so $dh\wedge dE=0$ there by continuity and throughout by analyticity.

Use $\log R$ and the local angle $\phi=\arg u$ where $u\ne0$, and put $a=D\log R$, $b=C\log R$. The equations above imply
$$
 D\phi=b,\qquad C\phi=-d-a,\qquad Z\phi=-h,\quad
 Za=-h b,\quad Zb=h a .
$$
For example $u\cdot\nabla\phi=b+h v$ by the horizontal curl. The following identities will be used along the axis and just off it:
$$
 \begin{aligned}
 [Z,D]&=-h C+d Z,&[Z,C]&=h(D-v Z),\\
 [D,C]&=-2bD+(2a+d)C+(2b v-T)Z,\\
 Dd&=h T-V''-d^2,& Zd&=-h^2 v+C h,\\
 DT&=2b S+2a T,& ZT&=C d-h S,\qquad C a=D b-d b .
 \end{aligned}                                                    \tag{4}
$$
The brackets follow by differentiating $u=R e^{i\phi}$. Apply them to $v$ and $\log R$ for the remaining identities, except $Zd$ which follows by taking the horizontal divergence of $Zu=-i h u$.

## 2. The axis and a formal return argument

The pressure has zero gradient on the axis. Indeed the enclosing flux tori shrink to it, and a regular point of $p$ on the axis would give a local regular level containing off-axis points at the axis value, hence complete nearby tori at that value. In more detail, such a level contains a transverse arc from the axis hitting all sufficiently close labels. This would make pressure constant on a neighbourhood. By (2) at a maximum of height on the axis, $v=0$ and $V'=0$. Uniqueness for the oscillator fixes the entire axis at one height. Center it at $z=0$, set $V(0)=0$. The axis is a smooth embedded planar closed orbit, $u$ nonzero there. It is analytic as an orbit of an analytic field.

$V$ has a strict minimum at zero. Arbitrarily close tori have lines with nonconstant $z$ (otherwise $v$ vanishes on an open set). They are recurrent in both directions by the straight-line property. Their oscillations shrink to zero and require an interior well, giving the assertion by one-variable analyticity. More explicitly, a nonconstant recurrent orbit of the scalar autonomous oscillator traverses an interval between two regular turning points at equal potential, with smaller potential inside. There is no such interval near a strict maximum or on a monotone branch. A locally constant potential also fails. Write $k=V''(0)\ge0$. Near the axis $E$ is zero only there. On a nearby regular torus $E=0$ would give $z=v=0$ everywhere, impossible for a compact embedded torus.

Primes on functions restricted to the axis in §§2–4 denote flow derivatives unless a scalar function has a displayed argument or is explicitly a function of energy or height. Let $c=h|_{\Gamma}$. From (4),
$$
                T'=2aT,\qquad d'=c T-k-d^2 .                      \tag{5}
$$
In particular $T/R^2$ is constant. We next show $T$ is **nonzero**. This step avoids imposing a quadratic axis or a quadratic well in (1).

Suppose $T=0$ on the axis. By periodicity in (5), $k=d=0$ there. All first derivatives of $v$ vanish there (also $Dv=-V'=0$). On a planar meridian section through one axis point, use variables $(n,z)$ with $n$ signed horizontal normal distance from that point. Denote the restrictions of $v,E$ by the same letters. Then
$$
 r=\operatorname{ord}_{n=0} v(n,0)\ge2
$$
is finite, since $E(n,0)>0$ off the axis nearby. Let $P$ be the analytic positive first-return germ, with time $\tau$ and positive preserved flux area form $\mu\,dn\wedge dz$. Its linear part is unipotent. Indeed the vertical variation after one circuit is the initial vertical variation by $\nabla v=0$, and area preservation gives the other diagonal entry. The dependence of the return time gives no extra vertical variation at the base point.

Here are details of the formal infinitesimal return used in this argument. Let $X$ be the derivation $\log P^*$ on formal power series at that fixed point. On each finite jet space pullback is unipotent, so its logarithm is a finite series. Its exponential at indeterminate time is polynomial at every jet order. The composition and multiplication identities for integer times give the derivation property by polynomial identity and differentiation, as well as area preservation and $XE=0$. Equivalently apply this argument to the mapping of formal coordinates, taking one extra jet for differentiation of the area form. We also have
$$
                     X z=t v,\qquad X v=-t V'(z)                 \tag{6}
$$
for some formal unit $t$ with constant term $\tau(0)>0$. To see this, let $L$ be the oscillator vector field $v\partial_z-V'(z)\partial_v$ in its own two variables. Its linearization is nilpotent since $k=0$, so its flow on each finite jet is polynomial in time. For integer $l\ge0$, set
$$
 \tau_l=\sum_{j=0}^{l-1}(P^*)^j\tau .
$$
At each order this is polynomial in $l$ with zero value at zero. The pair $(z,v)\circ P^l$ is the oscillator flow applied to $(z,v)$ for time $\tau_l$, by the exact equations (2). Substitution is valid in formal series since both $z,v$ vanish at the origin. Extend by polynomial identity in $l$ and differentiate at zero to get (6).

Preservation of $\mu\,dn\wedge dz$ now implies a formal Hamiltonian $H$ with
$$
 H_n=\mu t v,\qquad
 E_n=v v_n,\qquad dE=g\,dH,\qquad
 g=\frac{v_n}{\mu t}.
$$
Here subscripts are section derivatives. The Hamiltonian sign is chosen for the first formula and the third follows from $XE=0$ and the first two, cancelling nonzero series in an integral domain. Thus $dg\wedge dE=0$. On $z=0$ the orders of $E,g$ in $n$ are respectively $2r,r-1$.

For clarity, these orders propagate to any complex formal divisor of $E$. Choose a regular formal parameter $w$ on $z=0$ with $E=w^{2r}$ and write $g=g_0(w)$ there. The polynomial
$$
 \mathcal R(Y,E)=\prod_{\xi^{2r}=1}\big(Y-g_0(\xi E^{1/(2r)})\big)
                 \in\mathbb C[[E]][Y]
$$
satisfies $\mathcal R(g,E)=0$ as a two-variable identity. Indeed the left side vanishes on $z=0$ and is killed by $E_n\partial_z-E_z\partial_n$. The lowest nonzero positive power of $z$ would give a contradiction since $E_n(n,0)\ne0$ as a series. If $Q$ is an irreducible factor of $E$ of multiplicity $m$, take the $Q$-valuation (extend to the completion with a $2r$-th root of $E$). Every root in the product has valuation $m(r-1)/(2r)$, so $g$ has this valuation too.

On the other hand $Q$ is not $z$ since $E(n,0)\ne0$, and $Q$ cannot divide $v$ since it would then divide $V(z)$. In characteristic zero $E_n$ has $Q$-order exactly $m-1$ (use the Weierstrass polynomial in $n$ for $Q$). Hence $g=v_n/(\mu t)$ has order $m-1$. The equation $m-1=m(r-1)/(2r)$ gives $m=2r/(r+1)$, impossible for integer $r>1$. This proves $T\ne0$. Notice that the argument used the actual return through a full circuit about the axis.

## 3. A variable rotation rate forces constant data on the axis

Because $T\ne0$, we have local analytic coordinates $(\theta,v,z)$ at the axis with $\theta$ a horizontal parameter along it (take a horizontal tubular chart). The relation $dh\wedge dE=0$ gives
$$
                         h=h(E)
$$
as an analytic profile even at $E=0$. For example on $z=0$ it is analytic and independent of $\theta$ in $v$, and the values at $v$ and $-v$ agree since each small level in the $(v,z)$ disk is a connected oval. The even series is analytic in $E$. In particular $C h=h_E v T$.

We have $c\ne0$. If $c=0$ then (5) gives $k=d=0$ on the axis. On the sheet $v=0$ the equation $Zd=v(-h^2+h_E T)$ becomes $\partial_z d=-d\,\partial_v d$ at fixed $(\theta,v)$. Hence $d(\theta,0,z)=0$ by the homogeneous scalar ODE. The equation for $Dd$ on that sheet would give
$$
 V''=h(V)T+V'\partial_v d,
$$
impossible by the finite vanishing order of $V$ and $h(0)=0$. Thus $c\ne0$. Also $X=cT>0$ on the axis by (5), periodicity and the strict sign of $T$.

Assume $h$ nonconstant near the axis. We show first that $R,d,T$ are constant on it. Define
$$
 K=-h^2+h_E T,\qquad
 M=(vd-V')T+v(a T+b S).
$$
Then $Zd=vK$. Using $Z(Dd)=D(Zd)-h C d+d Zd$ in (4) gives
$$
 h ZT=\tfrac12 V'''-2h^2 v d+h_E M.                              \tag{7}
$$
A second expression obtained by differentiating $ZT=C d-h S$ is
$$
 Z^2 T=h_E T^2+(-2h h_E+h_{EE}T)v^2 T+v h_E C T
              -2 h(V''+d^2+v^2 K)-h_E S^2 .                     \tag{8}
$$
For the low-degree comparison below one may use just these two expressions. To spell out the subtraction, differentiating (7) and substituting (8) yields
$$
 \begin{aligned}
 0={}&\tfrac12 V''''+2h^2 V''-4h h_E S v d+
             h_{EE}(S M-h v^2 T^2)\\
 &+h_E\big[(d^2+v^2 K-V'')T-2V' ZT+d(a T+b S)\\
 &\qquad+v(-h b T+a ZT+h a S+b(V''+d^2+v^2K))\\
 &\qquad-hT^2+2h^2v^2 T-h v C T+h S^2\big].
 \end{aligned}                                                    \tag{9}
$$

Write $h=c+g E^l+\cdots$, $l\ge1$, $g\ne0$. Compare homogeneous degree $2l-2$ in $(v,z)$ at fixed $\theta$. Use $E_2=(v^2+k z^2)/2$ and the following axis functions:
$$
 A=-d'-2k+a d,\qquad X=c T,\qquad X'=2a X.
$$
Apart from a constant multiple of $z^{2l-2}$, the degree in question is
$$
 l g T\left[A E_2^{l-1}
    +(l-1) E_2^{l-2}\big((A+k)v^2+k a z v-k^2 z^2\big)\right].     \tag{10}
$$
Omit the second term for $l=1$. Indeed the constant slot of the bracket in (9) is $T(d^2-k+d a-cT)=T A$. In the term multiplying $h_{EE}$ the quadratic is
$T[(kz+dv)((d+a)v-kz)-c v^2T]$. This proves (10) using (5).

If $l\ge2$, the pure $v$ coefficient in (10) forces
$A=-2k(l-1)/(2l-1)$. For $k>0$ the $v^{2l-3}z$ coefficient forces $a=0$. Then $d'=-2kl/(2l-1)$, contradicting periodicity. For $k=0$ this case instead gives $d'-a d=0$.

If $l=1$, the constant slot in (9) gives
$$
                      X(d'+2k-a d)=L                            \tag{11}
$$
with $L$ constant. When $k=0$ divide by $X^{3/2}$ and integrate the derivative of $d/\sqrt X$ to obtain $L=0$. Thus for $k=0$ in every case, $d/\sqrt X$ is constant. Then $d'=X-d^2$ is a constant multiple of $X>0$, hence vanishes, and $d,X$ are constant.

For $l=1$, $k>0$ we give the elementary periodicity argument for (11). If $d$ has a zero, the value of $X$ there must be the unique positive solution of $X(X+k)=L$, so $d'=X-k$ is the same at every zero. A nonzero common derivative is impossible for a periodic function with zeros. Thus $X=k$ at such a zero and $L=2k^2$. Then
$$
 a d=(X-k)(1+2k/X)-d^2.
$$
At an isolated zero of $d$ of order $j\ge2$, $X-k=d'+d^2$ has order $j-1$, impossible in this equation. Analyticity now gives $d\equiv0$ if there is any zero. If $d$ has no zero, at extrema of $X$ we have $a=0$ and by differentiating (11), $a'=-2d'$ there, since $d'=X-k-d^2$. At a maximum $d'\ge0$ and at a minimum $d'\le0$. Therefore
$$
                   2k X_{\max}\le L\le 2k X_{\min}.
$$
So $X$ is constant, and $d$ is constant by (5) or (11). This finishes all cases, giving $a=0$ and constant $R,T,d$ on the axis.

## 4. Circularity and analytic uniqueness

On the axis (7) gives $ZT=C d=e=V'''(0)/(2c)$ constant. Apply $Z$ to $DT=2b S+2a T$ there. Its right derivative is $2b(k+d^2)-2c b T=0$, so (4) gives $C T=d e/c$ constant. Next $C a=b'-d b$, $C S=dT$ there, so $C(DT)=2 b' T$. Taking $[D,C]T$ gives
$$
             -2 b' T=d^2 e/c-T e=-k e/c.
$$
Thus $b'$ is constant and must vanish by periodicity. As $D\phi=b$ and $R$ is constant on the planar orbit, the axis has constant signed curvature and is a circle.

We include the uniqueness step since axis circularity alone does not give symmetry. In a horizontal plane through the axis use ordinary radial coordinate $n$ measured from the axis circle and polar angle $\theta$. Consider the functions $u$ (in the rotating radial and azimuthal frame), $v,d,T$ on $z=0$. Their data at $n=0$ are independent of $\theta$. Write $U=D-v Z=u\cdot\nabla$. The following formulas determine their Taylor series in $n$ uniquely:
$$
 \begin{aligned}
 C\log R&=b=U\phi-hv,\qquad C\phi=-d-a,\qquad a=U\log R,\\
 Cv&=T,\qquad C d=ZT+h S,\\
 h C T&=D(ZT)+d ZT-Z(2b S+2a T).
 \end{aligned}                                                    \tag{12}
$$
Use (7) to compute $ZT$. For $D(ZT)$ differentiate that formula, using $D h=0$, $D a=U a-v h b$, $D b=U b+v h a$ and (2), (4). In the last term use $Za,Zb$, $ZS=V''+d^2+v Zd$ and $Zd=vK$. Thus the right sides of (12) require only the plane data and repeated $U$ derivatives on them. For $\phi$ one uses the angle relative to the polar frame plus $\theta$; derivatives of $\theta$ are known. In particular nothing divides by $v$. At $n=0$ the field $U$ is tangent to the circle, so the Taylor coefficients of any repeated $U$ derivative through order $j$ depend only on the given functions through order $j$. Since $C$ is transverse with nonzero coefficient, (12) determines order $j+1$ from these. Uniform rotation leaves all the equations and initial data unchanged. Hence the plane data are rotational to all orders. Equations (3) for $Zu$ and $Zv=-\operatorname{div}_{xy}u$ determine all further $z$ derivatives with the same symmetry. Analyticity gives a rotation preserving $B$ everywhere on the connected domain.

We have proved that in the nonrotational case the vertical rotation rate $h$ must be a **nonzero constant**. This conclusion used only (1), genuine filling, and the first-integral property of $h$ as a profile. No QS assumption has entered yet.

## 5. Classification of the constant rate

After reflecting height we may assume $h=c>0$. From (9), $V''''+4c^2 V''=0$, so the strict well requires $k=V''(0)>0$ (a first nonzero cubic term would not give a well). On a horizontal annulus about the axis let $w=x+i y$, $\partial_w=(\partial_x-i\partial_y)/2$, and denote the horizontal velocity by a complex number. By (3),
$$
 u=e^{-icz}W(w,\bar w),\qquad
 v=(2/c)\operatorname{Im}(e^{-icz}W_w).
$$
Using (2) and differentiating gives
$$
 -V'=\frac{2}{c}\operatorname{Im}
  \left[e^{-2icz}\big(W W_{ww}-W_w^2\big)+\overline W W_{w\bar w}\right].
$$
Hence
$$
 W W_{ww}-W_w^2=C_0,\qquad
 \operatorname{Im}(\overline W W_{w\bar w})=-\operatorname{Im} C_0,
 \qquad \operatorname{Re} C_0=k/4>0,                              \tag{13}
$$
where $C_0$ is a complex constant, using $V'(0)=0$.

Put $Q=-W_{ww}/W$. The $w$ derivative of (13) shows $Q$ is antiholomorphic. It is nonzero on the axis and has winding number $-2$ there in the positive planar orientation. Indeed $W_w$ is real there since $v=0$, so $-Q W^2=C_0+W_w^2$ lies in the open right half-plane while the nonzero tangent $W$ winds once around a positively traversed Jordan curve. Shrink the annulus, and take a single-valued antiholomorphic square root $K$ of $Q$ by even winding. Thus $K$ is nonconstant. There is a locally analytic complex phase $\Xi$, with additive periods in $2\pi\mathbb Z$, satisfying
$$
 W=\frac{i\sqrt{C_0}}K\sin\Xi,\qquad
 W_w=i\sqrt{C_0}\cos\Xi,\qquad
 \Xi=w K+D_0(\bar w) .
$$
The first two definitions are consistent by (13), and differentiation of the second gives $\partial_w\Xi=K$. In particular
$$
 P_*=-\frac{W_{w\bar w}}{W}
       =\tfrac12 w Q'(\bar w)+K D_0'(\bar w).                   \tag{14}
$$

### 5.1 The imaginary constant in (13) vanishes

Here is a short separated-functions argument. Suppose otherwise. By (13), $(W\overline W)^{-1}$ is a nonzero constant times $P_*-\overline{P_*}$. Complexify on a small bidisk with independent variables $x_1=w,y_1=\bar w$ and denote the conjugate germs by tildes, interchanging these variables. By (14),
$$
 F=(W\widetilde W)^{-1}
      = x_1 A(y_1)+B_0(y_1)+y_1 A_1(x_1)+B_2(x_1).
$$
For every fixed $y_1$ there, $F,F_{y_1},F_{y_1 y_1}$ as functions of $x_1$ belong to the **same** finitely generated field
$\mathbb C(x_1,A_1(x_1),B_2(x_1),\widetilde Q(x_1))$ of meromorphic germs. The differential equation for $\widetilde W=1/(F W)$ gives, writing subscripts $y$ for $y_1$,
$$
 -\widetilde Q=
 2\left(\frac{F_y}F+\frac{W_y}W\right)^2-
 \frac{F_{yy}}F-2\frac{F_y W_y}{F W}-\frac{W_{yy}}W .
$$
At a fixed $y_1$, $W_y/W$ is affine in $\cot\Xi$ with coefficient $x_1 K'(y_1)+D_0'(y_1)$, and $W_{yy}/W$ is at most affine in that cotangent. Thus for every $y_1$ with $K'\ne0$ this is a genuine quadratic over the fixed field. It makes $\exp(2i K(y_1)x_1)$ algebraic over that field. This is impossible since a nonconstant $K$ takes arbitrarily many values linearly independent over $\mathbb Q$. The corresponding exponentials are algebraically independent over $\mathbb C$ by linear independence of exponentials with distinct exponents, whereas the fixed field has finite transcendence degree. Consequently $C_0=k/4>0$ and $P_*$ is real.

### 5.2 The axis selects the elliptic coordinates

Since $P_*$ is real and affine in $w$ with antiholomorphic coefficients, it is also affine in $\bar w$ with holomorphic coefficients. Thus
$$
 P_*=\alpha|w|^2+\beta w+\bar\beta\bar w+\delta,\qquad
 K^2=\alpha\bar w^2+2\beta\bar w+\epsilon_0,\qquad
 K D_0'=\bar\beta\bar w+\delta
$$
with $\alpha,\delta$ real. The winding of $Q$ implies $\alpha\ne0$ and both polynomial roots are enclosed by the axis, counting multiplicity. Translate the horizontal origin to remove the linear term, so that in the new notation
$$
               K^2=\alpha \bar w^2+\epsilon_0,\qquad K D_0'=\delta .
$$
On the axis $\operatorname{Re}\cos\Xi=0$, so $\sin\Xi$ is real of fixed strict sign. Thus $dw/\overline K$ evaluated along the axis is purely imaginary and nonzero of fixed imaginary sign, since $K u$ is. Its integral equals $\pm2\pi i/\sqrt\alpha$ by continuing the square root on the exterior of the Jordan curve to infinity. This forces $\alpha>0$. The period of $D_0$ is $\delta\oint d\bar w/K$, purely imaginary, and is a real multiple of $2\pi$. Hence $\delta=0$ and the additive phase shift is constant.

Set $\rho=\alpha^{1/4}$, rescale lengths by $\rho$, rotate $w$ by $e^{-i\gamma}$ with $e^{2i\gamma}\epsilon_0/\rho^2=\epsilon\ge0$, and divide the rotated field by $2\sqrt{C_0}/\rho$. In these new variables, with $\lambda=c/\rho>0$, the field is
$$
 \begin{aligned}
 K^2&=\bar w^2+\epsilon,\qquad
 \Xi=wK+D_0,\\
 B_x+iB_y&=\frac{i e^{-i\lambda z}}{2K}\sin\Xi,\qquad
 B_z=\frac1\lambda\operatorname{Re}(e^{-i\lambda z}\cos\Xi),\\
 \lambda^2(p_{\rm axis}-p)&=\tfrac12(\sin^2(\lambda z)+(\lambda B_z)^2).
 \end{aligned}                                                    \tag{15}
$$
For the last equation use $V=2C_0\sin^2(cz)/c^2$ before rescaling. Changing the sign of $K$ with $\Xi$ and $D_0$ preserves the field. Use the branch $K\sim\bar w$ at infinity. The real part $\sigma=\operatorname{Re}(wK)$ is constant on the axis, since $\operatorname{Re}\Xi=\pi/2\bmod\pi$ there. Its zero set lies on the focal segment $w=i y$, $|y|\le\sqrt\epsilon$: indeed $(wK)^2=|w|^4+\epsilon w^2$ must be real nonpositive. Thus the axis misses this segment. At a real point exposed from infinity its $\sigma$ is positive, so it lies on the standard positive branch with $\sigma=S>0$. The level is one confocal ellipse as in [X145 §3.1](../X145/pressure.md), hence is the entire axis. Up to reversal of the field, $D_0=\pi/2-S+i\tau_1$ for real $\tau_1$. If $\epsilon=0$ the field is rotational, which continues throughout by analyticity. Otherwise (15) is precisely the sheared family in the cited chart.

## 6. Scope of the chart in the given filling

For completeness the chart restriction does not silently discard a possible selected torus beyond a focal cut. Use the normalized variables of (15) and denote the energy radius by $r=\sqrt{2\lambda^2(p_{\rm axis}-p)}$. The pressure formula in terms of $z,B_z$ continues on the entire connected domain. On each regular magnetic torus there is a line with nonconstant height, since otherwise $v=0$ there and the constant pressure would force a planar torus. This line is recurrent and the oscillator (2) with the sinusoidal potential forces $0<r<1$: the separatrix is not recurrent and higher energies have unbounded height. At an ordinary vertical turn $dp\ne0$. Consequently the pressure derivative in the regular label is nonzero on every regular leaf, and $r$ increases strictly outward from zero.

For $\arcsin r<S$ and $r<1$ the standard chart tori from (15) are smooth compact regular levels depending continuously on $r$, by [X145 §3.1](../X145/pressure.md). The given tori agree with them starting near the axis, by the explicit chart and regular level uniqueness. Agreement throughout the overlap of radius intervals follows by continuation. More precisely include agreement of the analytic fields on a neighbourhood of the torus. This property is open by the regular level theorem and compactness. At a limit radius in the overlap the compact surfaces agree by continuity, and the field equality continues across that common torus since both fields are analytic on a neighbourhood and coincide arbitrarily nearby on open sets. This gives closedness there.

If $S<\pi/2$ and the threshold $r=\sin S$ occurred on a regular leaf, approach it from inside. On the standard tori take $\zeta=\pi/2$ and $\sigma=S-\arcsin r$. These points occur by the identity in [X145 §3.1](../X145/pressure.md),
$$
 r^2=\sin^2\xi+
       (\cos\xi\cosh\nu\sin\tau-\sin\xi\sinh\nu\cos\tau)^2,
 \quad \xi=\sigma-S,\quad \tau=-\lambda z,
$$
choosing $\tan\tau=\tan\xi\tanh\nu$ with $\cos\tau>0$. Then $|K|\to0$ while $|\sin\Xi|\ge\cos(\arcsin r)$ stays bounded away from zero. The field would be unbounded on a compact subsolid, impossible. If $S\ge\pi/2$ the condition already follows from $r<1$. Thus the whole regular filling is on the accepted branch. The nonvanishing rank test somewhere on each given torus, [a8cbc327](../../knowledge/graph/a8cbc327.md), excludes any angular QS trace. This completes the proof. $\,\square$

## 7. What is still free

The result uses the single Cartesian scalar separation (1). If $p$ is constant this reduction does not apply as stated. If $p+B_z^2/2$ has horizontal dependence then the projected horizontal speed need not be independent of height and (3) is no longer available. In particular an arbitrary nonrotational analytic MHD solution is not known to have a separated vertical energy. The theorem is a new classification inside this ansatz, followed by an invocation of X145's already accepted test on the resulting explicit family.

[Exact coordinate algebra](vertical.py), [output](vertical.txt). Reproduce with
`SW_MEM_GB=1 swarm/sw run X170 swarm/X170/vertical.py`. This checks the brackets in an instantaneous Cartesian frame and the eliminations (7)–(10), plus selected axis and oscillator identities. The return, classification and continuation arguments above are analytic proofs, not computer certifications.
