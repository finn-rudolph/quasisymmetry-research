# No quasisymmetric leaf in the ellipsoidal constant-$\lambda$ tube

**X147 · CLAIM, internally checked.** The problem uses [the angular definition](../../OPEN_QUESTIONS.md#2-can-a-non-axisymmetric-equilibrium-be-exactly-quasisymmetric-on-one-flux-surface), including the possibility of variation *between* closed lines with constancy along each line. The field is [Sengupta, Bhattacharjee, Klotz and Brown, arXiv:2611.31603v1](https://arxiv.org/pdf/2611.31603#page=2), equations (2)–(4), called the Letter below. This proof uses its real analytic separated ansatz, the [earlier map](../../refs/vacuum_nested_surfaces.tex#L272), the [S5 proposal](../../rounds/R21/strategy/strategy.tex#L409) for a pole test, and the [brief writer's period argument](BRIEF_NOTES.md). I derive the field and periods here. I use the pole on a chart of **one fixed leaf**, and finish the period argument by comparing Laurent coefficients.

**Result.** Take any
$$
 0<m=m_g<1,\qquad 0<R_0<K=K(m),\qquad -K<S_0<K,\qquad
 a,b>0,\quad 0\ne\lambda\in\mathbb R .
$$
Allow an arbitrary additive normalization of the weight. On every component $T_s$ about this axis with $0<s=\psi<\psi_*$ of the Letter, both possible angular conditions fail. With $F=|\mathbf B|^2$ and $G=\mathbf B\cdot\nabla F$,
$$
 G\not\equiv0,\qquad
 (\mathbf B\times\nabla\psi)\cdot\nabla F\ne C G
 \quad\text{as functions on }T_s\quad\text{for every constant }C .
$$
This part needs no shear hypothesis. Moreover $q$ has no constant interval. Every compact connected invariant embedded torus meeting this open tube is a displayed torus, and a smooth regular nested label there differs locally by a regular scalar reparametrization. The tube is also maximal for smooth regular nested continuation about this axis in the sense of §6. Section 7 extends the exclusion to **all compact invariant tori contained in the real chart**, including those around other axes. A [separate interval check](e1.md) recovers the E1 crossing.

## 1. The map and what the field equations determine

### Geometry and orientation

Write $K_c=K(1-m)$. Jacobi arguments $R,S$ have parameter $m$ and $\tau$ parameter $1-m$ (DLMF uses the square root as modulus). Take
$$
 X=\frac1{\operatorname{sn} R}
 \begin{pmatrix}
  \operatorname{cn} R\,\operatorname{sn}\tau\,\operatorname{dn} S\\
  \operatorname{dn} R\,\operatorname{cn}\tau\,\operatorname{cn} S\\
  \operatorname{dn}\tau\,\operatorname{sn} S
 \end{pmatrix},\qquad
 \ell=\operatorname{sn}^{-2} R,\quad \nu=m\operatorname{sn}^2 S,\quad
 \mu=\operatorname{dn}^2\tau .
$$
The real chart has $0<R<K$, $|S|<K$, $\tau\bmod 4K_c$, and
$\ell>1\ge\mu\ge m>\nu\ge0$. In fact for $a_i=1,m,0$ the squared components are
$$
 X_i^2=\frac{(\ell-a_i)(\mu-a_i)(\nu-a_i)}
                    {\prod_{j\ne i}(a_i-a_j)}.
$$
Consequently $1-\sum_i X_i^2/(z-a_i)=\prod_{t\in\{\ell,\mu,\nu\}}(z-t)/\prod_i(z-a_i)$. After clearing denominators the ordered roots recover $R,|S|$ and the squared Jacobi sine and cosine of $\tau$. The signs of $X_i$ recover the remaining choices, including across zeros. This proves injectivity. The metric is
$$
 (\ell-\nu)(\ell-\mu)dR^2+
 (\ell-\nu)(\mu-\nu)dS^2+
 (\ell-\mu)(\mu-\nu)d\tau^2 .
$$
Indeed differentiation in a root $t$ gives $X_i/(2(t-a_i))$ away from coordinate zeros. The rational identity above at two different roots gives orthogonality, its derivative gives each diagonal coefficient, and $(dt/dv)^2=4t(t-1)(t-m)$ for the corresponding Jacobi argument $v$. Continuity handles the zeros. The determinant in $(R,S,\tau)$ is negative, as seen at $S=\tau=0$ where the columns point along $-e_y,e_z,e_x$.

In $u=2(R+S)$, $v=2(R-S)$, $\zeta=2\tau-K_c$ put
$$
 P=(\ell-\nu)/4,\qquad E=(\ell+\nu-2\mu)/4,\qquad
 D=P^2-E^2=(\ell-\mu)(\mu-\nu)/4 .
$$
The metric becomes $P^2(du^2+dv^2)+2PE\,du\,dv+D\,d\zeta^2$ and the oriented Jacobian is **positive** $PD$. The map period in $\zeta$ is $8K_c$. Increasing $\tau$ by $2K_c$ gives a half turn in space. Cylindrical azimuth winds negatively as $\tau$ increases at fixed $R,S$.

### Necessity and sufficiency in (3)

Use $\mathcal F,\mathcal G$ for the Letter's phase primitives, $L$ for its field coefficient called $K$, and set
$$
 U=\mathcal F(R)-\mathcal F(R_0),\quad V=\mathcal G(S)-\mathcal G(S_0),
 \quad Q_1=U-V,\quad Q_2=U+V,\quad x=\lambda U,\quad y=\lambda V .
$$
With $A_1=a e^{-\lambda H}$, $A_2=b e^{\lambda H}$ define
$$
 n_j=A_j\cos(\lambda Q_j),\quad b_1=A_1\sin(\lambda Q_1),
 \quad b_2=-A_2\sin(\lambda Q_2),\quad L=n_1+n_2,\quad M=A_1+A_2,\quad
 \Delta=A_1-A_2 .
$$
Equation (3) reads
$$
 b^\flat:=\mathbf B^\flat=b_1du+b_2dv-L\,d\zeta,\qquad
 \psi=M^2-L^2 .
$$
The functions required by curl, tangency and periodicity satisfy
$$
 \boxed{ f=\mathcal F'=\ell-c,\qquad g=\mathcal G'=c-\nu,\qquad
 H=h_0-Z(\tau),\qquad
 c=\mathrm E(1-m)/K_c,\quad Z(0)=0,\quad Z'=\mu-c .}                 \tag{1}
$$
Here $\mathrm E$ is the complete second kind integral and $Z$ the Jacobi zeta of parameter $1-m$. In particular $m<c<1$. One explicit choice centered at $K$ uses Jacobi zeta $Z_m$ of parameter $m$,
$$
 \mathcal G(v)=(c+\mathrm E(m)/K-1)(v-K)+Z_m(v),\qquad
 \mathcal F(v)=-\mathcal G(v)-\operatorname{sn}'v/\operatorname{sn}v .
$$
This follows since $(\operatorname{sn}'/\operatorname{sn})'=\nu-\ell$ at the same argument. The Jacobi identities used here and below are in [DLMF §§22.4](https://dlmf.nist.gov/22.4), [22.6](https://dlmf.nist.gov/22.6), [22.8](https://dlmf.nist.gov/22.8), [22.13](https://dlmf.nist.gov/22.13), [22.16](https://dlmf.nist.gov/22.16).

For the derivation, initially allow a real analytic $H$ of all three coordinates. Put
$$
 \alpha=Q_{1,v}-P=Q_{2,u}-P=(\mathcal F'+\mathcal G')/4-P,\quad
 \xi=Q_{1,u}=Q_{2,v}=(\mathcal F'-\mathcal G')/4,\quad
 \eta=E-\xi-H_\zeta,\quad n=n_1-n_2 .
$$
The cyclic components of $\iota_{\mathbf B}\mathrm{vol}$ in $(u,v,\zeta)$ are
$(P b_1-E b_2,P b_2-E b_1,-P L)$ by metric inversion. Direct differentiation gives the cyclic components of $\lambda^{-1}d b^\flat-\iota_{\mathbf B}\mathrm{vol}$ as
$$
 b_1\alpha+b_2\eta+nH_v,\qquad
 b_2\alpha+b_1\eta-nH_u,\qquad
 -L\alpha+b_2H_u+b_1H_v .                                       \tag{2}
$$
Curl sets all three to zero. Taking $n$ times the third, plus $b_2$ times the second minus $b_1$ times the first, gives $(A_2^2-A_1^2)\alpha=0$. If the amplitudes agree identically then $H$ is constant and $L$ is positive near the axis, so the third again forces $\alpha=0$ there. Thus $\alpha=0$ by analyticity, and separation gives $\mathcal F'=\ell-c$, $\mathcal G'=c-\nu$ for some constant $c$.

Neither $b_1^2-b_2^2$ nor the pair $(b_1,b_2)$ vanishes identically near the axis. Indeed both primitive differences vary on intervals abutting zero, so one can arrange $U=V$ or $U=-V$ with arbitrarily small nonzero magnitude, making just one sine vanish. If $A_1=A_2$ identically, the first two equations now force $\eta=0$, impossible for constant $H$ since $E$ depends on $\tau$.

For tangency use
$$
 d\psi=2\lambda\{L(b_1dQ_1-b_2dQ_2)+(b_2^2-b_1^2)dH\} .
$$
With $\alpha=0$ set $h_g=E/P$. Then
$$
 \frac{D}{2\lambda}\mathbf B\psi=-(b_1^2-b_2^2)
 \{L\eta+(b_1-h_g b_2)H_u+(b_2-h_g b_1)H_v\}.
$$
Multiplying by $n$ and using (2) replaces the braces by $(A_1^2-A_2^2)\eta$. Hence $\eta=0$. Nor can $n$ vanish identically, since near the axis $n_1=n_2$ would determine $H$ by a ratio of cosines independent of $\tau$, contradicting $H_\zeta=E-\xi$. It follows from (2) that $H_u=H_v=0$, and $H_\tau=c-\mu$. Single-valuedness on the axis already requires $M=2\sqrt{ab}\cosh(\lambda H+\tfrac12\log(b/a))$ to be periodic. A nonzero real increment of $H$ over $4K_c$ would be repeated each turn and make $M$ unbounded. Thus $4K_c c=\int_0^{4K_c}\mu\,d\tau=4\mathrm E(1-m)$, giving (1). This reasoning is local near the axis followed by analytic continuation of the separated formulas.

Conversely (1) makes (2) and $\mathbf B\psi$ zero. Divergence vanishes by exterior differentiation of the curl equation since $\lambda$ is a nonzero constant. The field is force-free with constant pressure. The oscillating part of $H$ has period $2K_c$, hence the required period. The Letter specifies phase differences and refers the closed forms to its ref. 38. Equations (2)–(3) of the Letter do not individually prescribe the numerical zero of $H$. A change $h_0$ just replaces $(a,b)$ by $(a e^{-\lambda h_0}, b e^{\lambda h_0})$ at $h_0=0$. The product is unchanged. The E1 data agree with $h_0=0$ as checked in [e1.md](e1.md). The exclusion covers all $h_0$.

## 2. The real component

Let $w=2\sqrt{ab}$, $k=|\lambda|$, and abbreviate
$$
 T=b_1-b_2=M\sin x\cos y-\Delta\cos x\sin y,\qquad
 N=-b_1-b_2=M\cos x\sin y-\Delta\sin x\cos y .
$$
Then $L=M\cos x\cos y+\Delta\sin x\sin y$, and at fixed $\tau$,
$$
 -L_x=T,\qquad -L_y=N,\qquad
 T^2=\psi-w^2\sin^2 y,\quad N^2=\psi-w^2\sin^2 x .              \tag{3}
$$
Thus the base point $x=y=0$ at every $\tau$ is a magnetic axis with $L=M>0$, $\mathbf B^\tau=-M/(2D)$ there. The transverse quadratic form of $\psi$ is $M^2(x^2+y^2)-2M\Delta xy$, positive definite since $M>|\Delta|$.

The three distances from the axis to the finite chart edges in the coordinates $U,V$ are
$$
 d=\mathcal F(K)-\mathcal F(R_0),\quad
 e=\mathcal G(K)-\mathcal G(S_0),\quad
 e_-=\mathcal G(S_0)-\mathcal G(-K).
$$
All are positive. The fourth end $R\downarrow0$ gives $U\to-\infty$. With $d_*=\min(d,e,e_-)$ put
$$
 s_*=\psi_*=w^2\sin^2(\min(kd_*,\pi/2)).
$$
For $0<s<s_*$ write $t=s/w^2$, $\rho=\arcsin\sqrt t$. The surrounding contour in each slice has $|x|,|y|\le\rho<\pi/2$ by (3), with $L=\sqrt{M^2-s}>|\Delta|$. These inequalities keep the whole contour inside the chart.

More explicitly, in $|x|,|y|<\pi/2$, at fixed $x$ the function $L$ of $y$ is a sinusoid attaining its positive maximum $\sqrt{M^2-w^2\sin^2 x}$ at $y=\arctan((\Delta/M)\tan x)$. Its endpoint values are at most $|\Delta|$. Thus $L=\sqrt{M^2-s}$ has two solutions in $y$ precisely when $|x|<\rho$, meeting at each $x=\pm\rho$. Between them is the disk section of the sublevel. At the endpoints $N=0$ and
$T=w^2\sin x\cos x/L\ne0$. Exchanging $x,y$ gives the same description for the other projection. This proves smoothness, the full projection ranges, and uniqueness of the surrounding component. The contours depend smoothly and periodically on $\tau$. For instance
$$
 \sin x=\sqrt t\cos\sigma,\qquad N=\sqrt s\sin\sigma
$$
give a circle parametrization, since $(L,N)$ is the rotation by $y$ of $(M\cos x,-\Delta\sin x)$, and $(\sin x,N)$ gives a smooth angle even at the turning points. The torus is embedded with nested interiors filling the tube, and the field is nowhere zero there by $L>0$. This also proves that
$$
 S=S_0,\quad x=\arcsin(\sqrt s/M),\quad L=M\cos x,\quad
 T=\sqrt s,\qquad N=-(\Delta/M)\sqrt s                             \tag{4}
$$
gives a section on the chosen torus for either sign of $\lambda$.

## 3. Flux periods

Let $\beta$ denote the tangential one-form on a regular surface defined by $\iota_{\mathbf B}\mathrm{vol}=d\psi\wedge\beta$ (any extension, unique restriction). It is closed on that surface by solenoidality and annihilates $\mathbf B$. In $(R,S,\tau)$ we have
$$
 \begin{aligned}
 b^\flat&=2(-N\,dR+T\,dS-L\,d\tau),\\
 \iota_{\mathbf B}\mathrm{vol}
 &=2\{(\mu-\nu)N\,dS\wedge d\tau+(\ell-\mu)T\,dR\wedge d\tau+
          (\ell-\nu)L\,dR\wedge dS\},\\
 d\psi&=2\lambda\{L(T f\,dR+N g\,dS)+H_\tau NT\,d\tau\}.
 \end{aligned}
$$
Wedge multiplication, using $H_\tau=c-\mu$, gives
$$
 \beta=\frac1{\lambda}\left(-\frac{dR}{N}+\frac{dS}{T}+\frac{d\tau}{L}\right)
 \quad\text{on the surface}.                                      \tag{5}
$$
This representation is used away from its zero denominators. On the sheet where $R=R(S,\tau)$, $T\ne0$, implicit differentiation gives
$$
 R_S=-\frac{Ng}{Tf},\qquad R_\tau=-\frac{H_\tau N}{Lf},\qquad
 \beta=\frac1{\lambda}\left(\frac{\ell-\nu}{Tf}\,dS+
                            \frac{\ell-\mu}{Lf}\,d\tau\right).     \tag{6}
$$
Thus $N=0$ causes no singularity. The chart solving for $S$ works at $T=0$.

Take the positive meridian counterclockwise in $(R,S)$, equivalently in $(x,y)$. In the circle parametrization of §2 this runs toward $N>0$ from $x=\rho$. Consequently
$-dR/N=d\sigma/(\lambda w f\cos x)$. For the other term use
$\sin y=\sqrt t\sin\sigma'$, $T=\sqrt s\cos\sigma'$ in its own circle parametrization. The same orientation starts toward $y>0$ at the point with $y=0,T=\sqrt s$ and gives $dS/T=d\sigma'/(\lambda w g\cos y)$. In particular both turning-point quotients are regular on the meridian. Define
$$
 \begin{aligned}
 P_R&=\int_0^{2\pi}\frac{d\sigma}{k w\sqrt{1-t\sin^2\sigma}\ f(R)},&
   U(R)&=\lambda^{-1}\arcsin(\sqrt t\sin\sigma),\\
 P_S&=\int_0^{2\pi}\frac{d\sigma}{k w\sqrt{1-t\sin^2\sigma}\ g(S)},&
   V(S)&=\lambda^{-1}\arcsin(\sqrt t\sin\sigma),\\
 P_\tau&=\int_0^{4K_c}\frac{d\tau}{\sqrt{M^2-s}} .
 \end{aligned}
$$
A shift of the meridional integration variable replaces cosine by sine. The meridional period of $\beta$ is $(P_R+P_S)/k$.

Choose the longitude (4) with decreasing $\tau$, the direction of the field's toroidal advance. It has linking zero with the core. Indeed deform its $R(\tau)$ to a constant on the same side of $R_0$ in the chart, then move the pair of curves by taking $S_0$ to zero. The two resulting ellipses are disjoint and coplanar. The positive meridian above links the oriented core positively by the determinant sign. By (6), on this longitude
$$
 \beta=\frac1{\lambda L}\left(1+\frac{H_\tau}{f}\right)d\tau .
$$
Here $f,L$ are single-valued functions of the real $H$ on (4), so the second term integrates to zero. The longitudinal period is $-P_\tau/\lambda$.

The field lines are the kernel of $\beta$. Its integral around a meridian is a positive period and its restriction there never vanishes because $\mathbf B^\tau<0$. Integrating on the cover therefore gives a coordinate on the return circle modulo that period. The one-turn return adds minus the longitudinal period in this coordinate, since the integral along a line is zero. This proves the transform and its lift in the specified framing, hence the Letter's (4),
$$
 q=\frac1\iota=\operatorname{sgn}(\lambda)\frac{P_R+P_S}{P_\tau}.    \tag{7}
$$
For irrational $q$ each orbit is dense on the torus. For rational $q$ all close, and for $q=1$ they close in one positive turn of each kind. Formula (7) has a regular limit at zero. The [E1 certificate](e1.md) checks both values in the Letter's (5) and a bracket for a closed-line torus.

## 4. A single-level test

On a fixed $T_s$, the pair $b^\flat|_{T_s},\beta$ is a closed coframe. Indeed curl gives $d b^\flat=\lambda\,d\psi\wedge\beta$, and $b^\flat(\mathbf B)=F>0$. In Boozer angles these two forms have constant coefficients, since the covariant tangential components and the volume-weighted contravariant components are flux functions for a fixed regular label. Explicitly, with oriented volume $J_B\,d\psi\wedge d\vartheta_B\wedge d\varphi_B$, one has $\beta=J_B(B^{\varphi_B}d\vartheta_B-B^{\vartheta_B}d\varphi_B)$. Conversely their integrals on the cover normalized by their periods give such angular coordinates. The period matrix is invertible by integration of the wedge product, and the resulting local diffeomorphism of tori has degree one by its action on periods. These are surface statements, as in [S5](../../rounds/R21/strategy/strategy.tex#L58).

It follows that for a single angular profile either $G=0$ throughout or
$$
 (b^\flat+C\beta)\wedge d_{T_s} F=0                                 \tag{8}
$$
for one real $C$ (the forms are pulled back to $T_s$). In fact the differential of the profile angle is a fixed linear combination of the coframe. Vanishing $b^\flat$ coefficient means the angle is constant along $\mathbf B$, including the parallel rational case. Otherwise normalize that coefficient to one. Since $\beta=(\mathbf B\times\nabla\psi)^\flat/|\nabla\psi|^2$ on the torus, (8) gives the two-term equation of the question, including $C=0$. Squaring the strength loses no information on a real nonvanishing surface.

### Continuation on (4)

Use coordinates $(S,\tau)$ from (6), with $s$ fixed. Both tangential derivatives are taken **before** evaluation at $S=S_0$. The two candidate identities, restricted there, are analytic in the real variable $\tau$. Their continuations will only use $R$ from (4), $R_S,R_\tau$ from (6), and meromorphic formulas in the coefficients. In particular no normal derivative of the symmetry condition occurs.

Here is an explicit path on which $Z$ is real with $\lambda Z\to+\infty$. In the rectangle $\tau=u'+iv'$, $0<u'<K_c$, $0<v'<K$, put $I=\Im Z$. Then $I_{u'}=\Im\mu<0$. Indeed $\operatorname{sn}(u'+iv')$ has strictly positive real and imaginary parts by the addition formula and imaginary transformation (the denominator is real positive). On the left edge $\mu(iv')=\operatorname{dn}^2(v'|m)/\operatorname{cn}^2(v'|m)\ge1$, on the right $\mu(K_c+iv')=m/\mu(iv')\le m$. Integrating $I_{v'}=\Re\mu-c$ up these edges gives opposite signs. Thus each height has one interior zero $u'(v')$ of $I$. As $v'\downarrow0$ it starts at the unique $\tau_*\in(0,K_c)$ with $\mu=c$, by the uniform limit of $I/v'$ on the bottom edge. Along this path
$$
 \frac{d}{dv'}\Re Z=-\frac{I_{v'}^2+I_{u'}^2}{I_{u'}}>0 .
$$
On the top edge away from the left corner, $\operatorname{sn}(u'+iK|1-m)=1/(\sqrt{1-m}\operatorname{sn}(u'|1-m))$, so $I$ is constant and strictly negative by the right edge. The path must end at $iK$, where $\mu$ has a double pole and $Z$ a simple pole. There are no other poles in the rectangle or on its closure. Hence $Z\to+\infty$. For negative $\lambda$ reflect by $\tau\mapsto-\overline\tau$ so that $Z\mapsto-\overline Z$. The initial real point on either path is harmless since $\tau$ itself is the continuation variable.

Along the whole path $A_1,A_2$ stay real positive, $M\ge w$ and $0<\sqrt s/M\le\sqrt t<1$. Thus the branch of $x$ in (4) stays real in the allowed interval even if $M$ initially decreases. The inverse for $R$ stays in a compact subinterval of $(0,K)$ with $f>0$. The formulas defining $x$ and $R$ have holomorphic germs along this path. Also $P>0$, $T=\sqrt s$ and $L>0$. A possible isolated zero of $D$ only gives meromorphic expressions, so the identities, if true on the real section, continue by clearing denominators. In fact $\mu$ is nonreal on the interior path. The continued squared norm uses the bilinear extension of the real formula.

### Orders in the two identities

Write $A=A_1$, so $A\to+\infty$, $A_2=ab/A$, and $|\mu|\asymp |Z|^2$. Write $O_{\rm pol}(A^j)$ for $O(A^j(1+|\mu|)^d)$ with some fixed finite $d$. Each extra power of $A$ dominates every such polynomial. On (4),
$$
 \begin{gathered}
 R-R_0=O(A^{-1}),\quad L=A+O(A^{-1}),\quad N=-T+O(A^{-2}),\\
 R_S=g_0/f_0+O(A^{-1}),\qquad R_\tau=O_{\rm pol}(A^{-1})
 \end{gathered}
$$
with $f_0=f(R_0), g_0=g(S_0)$. Subscripts $S,\tau$ on quantities below mean tangential partial derivatives at fixed $s$. Metric inversion and trigonometric identities give on the local two-dimensional chart
$$
 DF=M^2-2ab\{(1-E/P)\sin^2x+(1+E/P)\sin^2y\}.
$$
All terms after $M^2$ and their first partial derivatives are $O_{\rm pol}(1)$ along the path, by (6) and $\mu'=O(|\mu|^{3/2})$. Let $D_0(\mu)=(\ell_0-\mu)(\mu-\nu_0)/4$ at the base coordinates, and put
$$
 J(\mu)=\tfrac14\{(g_0/f_0)\ell'_0(\mu-\nu_0)-(\ell_0-\mu)\nu'_0\}.
$$
Then $D_S=J(\mu)+O_{\rm pol}(A^{-1})$ and
$$
 F_S=-A^2 J(\mu)/D_0(\mu)^2+O_{\rm pol}(A),\qquad
 F_\tau\sim 2AA_\tau/D .                                        \tag{9}
$$
Indeed $D_\tau/D=O(|\mu|^{1/2})$ while $A_\tau/A=\lambda(\mu-c)$, and $D$ and $D_0$ are asymptotic to $-\mu^2/4$. The replacement by $D_0$ in the first expression uses $D-D_0=O_{\rm pol}(A^{-1})$. Crucially $J(\ell_0)=(g_0/f_0)\ell'_0(\ell_0-\nu_0)/4\ne0$ even when $\nu'_0=0$. This is evaluation of a polynomial, with no assertion that the path reaches $\ell_0$.

The field in this chart gives
$$
 G=\frac{2T}{(\ell-\nu)(\mu-\nu)}F_S-\frac{L}{2D}F_\tau
 \ \sim\ -\frac{L}{2D}F_\tau\ne0
$$
near the pole, since the second term has exponential order three and the first at most two. Thus $G$ cannot vanish identically. Next let $\omega=b^\flat+C\beta$ with arbitrary constant $C$. Equations (4) and (6) give
$$
 \omega_S=O(1),\qquad \omega_\tau=-2A+O_{\rm pol}(A^{-1}).
$$
Consequently the coefficient of (8) in $dS\wedge d\tau$ is
$$
 \omega_S F_\tau-\omega_\tau F_S
   =-2A^3 J(\mu)/D_0(\mu)^2+O_{\rm pol}(A^2).
$$
A nonzero rational function of $\mu$ cannot decay exponentially along this path. This contradicts (8) for every $C$. This proves the assertion for every displayed $T_s$ independently of (7).

## 5. The safety factor cannot be constant on an interval

This section uses (7) only to control alternative invariant surfaces. It allows isolated zeros of shear.

### The scalar inverses and their strip

Center $\mathcal F,\mathcal G$ at $K$ as in §1. Use
$$
 r(z)=(\mathcal F^{-1})'(z),\qquad p(z)=(\mathcal G^{-1})'(z)
$$
with real inverses through $K$. Here we continue **scalar functions**, without extending the physical chart at a focal set. On the real line $\mathcal F$ maps $(0,2K)$ increasingly onto $\mathbb R$ with simple poles at the ends. Also $\mathcal G$ is increasing onto $\mathbb R$ on the entire real axis, with positive increment $P_g$ under translation by $2K$. Both $r,p$ are positive and even by reflection about $K$, and $p$ is $P_g$-periodic.

Let $Z_*=Z(\tau_*)>0$ at the real critical point used in §4. Both inverse derivatives extend holomorphically to
$$
 |\Im z|<Z_* .                                                     \tag{10}
$$
To see this, $f,g$ are elliptic for the lattice generated by $2K,2iK_c$, each with a single double pole modulo the lattice and zero residue. Thus their primitives are meromorphic on the plane. The shifts of Jacobi functions give
$$
 \ell(K+iv)=\mu(v),\quad \nu(K+iv)=m/\mu(v)=\mu(K_c-v),
$$
hence
$$
 \mathcal F(K+iv)=iZ(v),\qquad \mathcal G(K+iv)=iZ(K_c-v).           \tag{11}
$$
Here $Z(K_c)=0$, $Z$ is odd and $2K_c$-periodic. In particular the vertical period increments are zero. The horizontal increments are real, so the imaginary parts of these primitives are well defined on the respective punctured period tori. Each derivative has precisely two zeros counted with multiplicity, by the pole count, and (11) exhibits both simple zeros with critical values of imaginary parts $\pm Z_*$.

For either primitive $\Phi$ continue the local inverse by $dv/dz=1/\Phi'(v)$. Along any polygonal path in (10) starting at zero, $\Phi(v)=z$ while the solution exists. The imaginary part condition excludes fixed neighborhoods of all critical points modulo the lattice, since the path stays in a compact substrip. The reciprocal derivative is bounded away from those neighborhoods, including at the poles of $\Phi$, where it extends with a zero. Thus at any finite stopping point the lifted solution has a finite limit by bounded speed. It cannot reach a pole since $\Phi(v)=z$ stays finite. The ordinary inverse theorem now continues it further. This gives (10) by monodromy on the simply connected strip. Evenness and the period of $p$ persist there.

There is a genuine Laurent expansion on the positive real end, valid also after bounded shifts,
$$
 r(z)=z^{-2}+a_3 z^{-3}+a_4 z^{-4}+O(z^{-5}) .                   \tag{12}
$$
Indeed $\mathcal F(2K-\epsilon)=1/\epsilon+O(1)$, so the regular inverse of $1/\mathcal F$ near that pole gives $\mathcal F^{-1}(z)=2K-1/z+O(z^{-2})$ and its differentiated series. It agrees with the branch in (10) by agreement on the positive ray.

### Recovering a one-variable identity

Write $M/w=\cosh L_h$ with $L_h=k(Z-h)$ for real $h$, absorbing $a/b,h_0$ and the sign of $\lambda$ by evenness. Set
$$
 W(z)=\tfrac12\{r(z+d)+r(z-d)+p(z+e)+p(z-e)\}.
$$
For real $\sigma$ let $u=\sqrt t\sin\sigma$. The numerator sum in (7) equals
$$
 \frac{2\pi}{kw}\operatorname{avg}_\sigma
 \frac{W(k^{-1}\arcsin u)}{\sqrt{1-u^2}} .
$$
Here we symmetrized the sine and used evenness, so either sign of $\lambda$ gives the same formula for the sum. The denominator is $w^{-1}\int_0^{4K_c}(\cosh^2 L_h-t)^{-1/2}\,d\tau$. Both are real analytic in $0<t<1$ as scalar formulas, and analytic at zero by even averaging. Physical surfaces need only exist on the smaller prescribed interval.

Suppose $|q|=q_0>0$ on a nonempty open interval. The ratio identity extends to zero. The mean of $\sin^{2n}\sigma$ and the $n$th coefficient of $(1-t)^{-1/2}$ are both $\binom{2n}{n}4^{-n}$. Comparing Taylor coefficients and cancelling this factor gives the convergent germ
$$
 \frac{W(k^{-1}\arcsin u)}{\sqrt{1-u^2}}
  =C_0\int_0^{4K_c}
  \frac{\operatorname{sech} L_h}{1-u^2\operatorname{sech}^2 L_h}\,d\tau,
 \qquad C_0=\frac{k q_0}{2\pi}.
$$
Substitute $u=\sin(kz)$ and multiply by $\cos(kz)$ to obtain
$$
 W(z)=\frac{C_0}{2}\int_0^{4K_c}
    \sum_{\pm}\operatorname{sech}(L_h\pm ikz)\,d\tau .             \tag{13}
$$
For $x_0=\pi/(2k)$ this holds on $|\Re z|<x_0,\ |\Im z|<Z_*$ by (10) and holomorphy of the integral, whose denominators cannot vanish there.

### Boundary values and contradiction

Let $\rho_Z(v)$ be the density of the image of $d\tau$ under $Z$ over $[0,4K_c]$. On $|v|<Z_*$ it is
$$
 \rho_Z(v)=2\{r(iv)+p(iv)\}.                                     \tag{14}
$$
For $0<v<Z_*$ the two branches in $(0,K_c)$ have arguments $\tau_1<\tau_*<\tau_2$. The inverse in (11) through $K$ uses $\tau_1$ for $\mathcal F$ and $K_c-\tau_2$ for $\mathcal G$. The reciprocal slopes are $1/(\mu(\tau_1)-c)$ and $1/(c-\mu(\tau_2))$, respectively. There are two full periods, giving (14). Oddness of $Z$ and regularity at zero give the rest. Both extrema are nondegenerate because $\mu'(\tau_*)\ne0$.

Take real parts of (13) at $z=x_0-\epsilon/k+iy$ for $\epsilon\downarrow0$. For each sign the real part in the integral is
$$
 \frac{\cosh v\,\sin\epsilon}{\sinh^2 v+\sin^2\epsilon},
 \qquad v=k(Z-h\mp y).
$$
As a kernel in $v$ this tends to $\pi\delta_0$ by the substitution $u'=\sinh v$. At $y=0$ the left side has a finite strictly positive limit. For $|h|>Z_*$ the right side would tend to zero uniformly in the integrand, and for $|h|=Z_*$ the integral diverges since on a segment of length comparable to $\sqrt\epsilon$ near the extremum the integrand is bounded below by a positive multiple of $1/\epsilon$. Hence $|h|<Z_*$.

For small real $y$, both $h\pm y$ are regular values. Local change of variable near those values and the uniform zero limit away from them give
$$
 \Re W(x_0+iy)=\frac{\pi C_0}{2k}
                \{\rho_Z(h+y)+\rho_Z(h-y)\}.
$$
Using (14), reality under conjugation and evenness of $r,p$, we obtain first at $z=iy$, then by holomorphic continuation for $|\Im z|<Z_*-|h|$,
$$
 W(x_0+z)+W(x_0-z)
   = q_0 \sum_{\pm}\{r(z\pm ih)+p(z\pm ih)\}.                      \tag{15}
$$
In particular (15) holds for every real $z$. The difference of its $p$ parts is periodic in real $z$ with common period $P_g$. It tends to zero at $+\infty$ by (12) and evenness of $r$, hence vanishes identically. The remaining identity is
$$
 \tfrac12\sum_{\epsilon,\delta\in\{\pm1\}}r(z+\epsilon x_0+\delta d)
       =q_0\{r(z+ih)+r(z-ih)\}.
$$
The order $z^{-2}$ term gives $q_0=1$. The $z^{-4}$ coefficient in $r(z+\alpha)$ is $a_4-3a_3\alpha+3\alpha^2$. Thus the same identity forces
$$
 x_0^2+d^2=-h^2,
$$
impossible since $x_0>0$. This proves the nonconstancy assertion. It does not impose a sign on the shear.

## 6. Other fillings, and the extent of the exclusion

Let $\mathcal U$ be the open tube consisting of the axis and the surrounding $T_s$, $0<s<s_*$. By §§3 and 5 the levels with dense orbits are dense in every subinterval. A compact connected invariant embedded torus meeting a $T_s$ with irrational $q(s)$ contains the orbit closure $T_s$, hence equals it by dimension and connectedness. If an invariant torus meets the punctured tube and $\psi$ varies locally on a connected piece there, the piece meets such an irrational level, a contradiction. Otherwise $\psi$ is locally constant on the intersection. A piece with value $s$ then extends over the whole connected torus since the intersection with the compact $T_s$ is open and closed. A torus meeting the axis would also meet the punctured tube nearby, so cannot occur. This argument even allows the competing torus to be initially proposed on a larger domain of the same field.

For a smooth regular filling near any such torus its nearby leaves also meet $\mathcal U$, so are displayed leaves. Its label is locally $\widehat\psi=\chi(\psi)$ with $\chi'\ne0$, by taking a smooth transverse section. In particular the normal multiplier $\chi'(s)$ is constant on the entire leaf even at an isolated rational resonance. The form $\beta$ scales by its reciprocal, and the two exclusions of §4 apply unchanged. An arbitrary first integral of the dynamics restricted just to a rational torus would not justify this step.

### Maximality for regular nested continuation from this core

Suppose a smooth filling by compact connected regular tori around the stated axis could reach outside $\mathcal U$. We require that the intervening leaves be regular with no singular leaf between the axis and the proposed torus, as in the question. Near the axis the leaves necessarily coincide with $T_s$. On the open interval of such leaves continuing from the core their $s$ values increase continuously and strictly from zero by nesting and the local label relation. At the first exit there would be a compact smooth regular leaf $T'$ approached by these leaves. In detail, a compact regular leaf has a product collar by flow of the label gradient divided by its squared norm, and the collar slices are entire leaves by connectedness. Thus levels vary continuously as compact sets at every positive interior label. The first exit must have limiting $s=s_*$, since a smaller positive limit gives a torus still in the tube with its collar. Consequently all limit points obtained with $s\uparrow s_*$ must lie in $T'$, and the field must stay bounded nearby. The same argument works for a constant-$\lambda$ extension agreeing near the axis, since $\Delta_{\mathbb R^3}\mathbf B=-\lambda^2\mathbf B$ gives analytic agreement along the overlap reached from the core.

* If $s_*<w^2$, take a minimizing edge. For the $R=K$ edge choose $\tau=0$ and the point of the contour with $x=\operatorname{sgn}(\lambda)\rho$, so $R\to K$ and $\mu=1$. For $S=\pm K$ choose $\tau=K_c$ and the corresponding endpoint of the $y$ projection, so $\nu\to m=\mu$. These points exist by §2 and tend to finite physical points. In each case $D\to0$ and $L^2\ge w^2-s_*>0$, so $F\ge L^2/D\to\infty$ by positive definiteness of the meridional metric block. Ties cause no problem.

* If $s_*=w^2$, choose a generic real $\tau_0$ with $m<\mu<1$ and $\Delta\ne0$. Such values exist since $H$ varies. Set $\epsilon=-\operatorname{sgn}\lambda$, $\delta=\epsilon\operatorname{sgn}\Delta$ and consider $(x_c,y_c)=(\epsilon\pi/2,\delta\pi/2)$. Here $R_c<R_0$ is interior and $|S_c|\le K$ by the edge distances. Even in the equality case the analytic map is a local diffeomorphism there, by the metric and $m<\mu<1$, $f,g>0$. Work near this point with $x=\epsilon(\pi/2-u')$, $y=\delta(\pi/2-v')$, $u',v'\ge0$. Then
  $$
  L=M\sin u'\sin v'+|\Delta|\cos u'\cos v' .
  $$
  The corner $u'=v'=0$ belongs to the limiting set for every nearby $\tau$ (take $u'=v'\downarrow0$). At fixed $\tau_0$ the equation $L=|\Delta|$ contains two different arcs into the quadrant,
  $$
  \tan(v'/2)=\frac{M\pm w}{|\Delta|}\tan(u'/2).
  $$
  This follows by the half-angle substitution and $M^2-\Delta^2=w^2$. Both slopes are positive. Between the arcs $L>|\Delta|$, so all nearby points strictly between them belong to the central family by §2, with $s\uparrow w^2$ on approach to either arc. Thus $T'$ must contain the two arcs as well as the curve in the $\tau$ direction through their common endpoint. Their three independent tangent vectors cannot all lie in its tangent plane.

Both possibilities preclude the first exit. In particular choosing a smaller tube or a different smooth nested label from this axis cannot yield one quasisymmetric leaf, two nested quasisymmetric leaves, or a quasisymmetric shell. This continuation argument assumes regular nested leaves and the same field throughout.

### Symmetry of the field itself

There is also a consequence for the qualification in the Letter about axis transform. Any infinitesimal Euclidean symmetry on an open part extends as a bracket identity through the connected analytic tube. Its small rigid motions take the compact axis to closed lines inside the tube. Their $\psi$ values vary continuously from zero. A positive value would sweep an interval containing an irrational torus, impossible for a closed line. Thus the axis is preserved even if the on-axis transform is integral. A nontrivial continuous Euclidean motion preserving a compact nonstraight closed curve must be a rotation, and a connected smooth embedded curve so preserved must be a circle. For $S_0=0$ the axis is an ellipse with squared semiaxes differing by $1-m>0$. For $S_0\ne0$ it is nonplanar. Indeed the half turn $\tau\mapsto\tau+2K_c$ negates the first two coordinates and preserves the third, so a plane relation forces both horizontal coefficients to vanish, and the third coordinate varies. Thus there is no continuous Euclidean symmetry of $\mathbf B$ itself anywhere locally on this tube.

## 7. In fact all compact invariant tori inside the real chart

There can be other phase cells visible in the same formula (3) of the Letter. Within the **entire injective chart** $0<R<K,\ |S|<K,\ \tau\bmod 4K_c$ one can classify all compact connected smooth embedded invariant tori of this field, whether or not they surround the specified axis.

First extend the *scalar coordinates* to $0<R<2K$ and $S\in\mathbb R$. Then $(x,y)$ ranges bijectively over the plane. No extended physical embedding is assumed. On a cell
$$
 |x-j\pi|<\pi/2,\qquad |y-l\pi|<\pi/2,\qquad j,l\in\mathbb Z,
$$
replace $x,y$ by $x-j\pi,y-l\pi$ and choose its center $(R_c,S_c)$ as base point. This changes $T,N,L$ and the covariant field only by the common sign $(-1)^{j+l}$. The label is unchanged. For $0<s<w^2$ the formal torus in this cell is given by the complete contours of §2 on the extended scalar domain. It is compact in that domain and regular since $f,g>0$ there. In the physical chart multiplying $\mathbf B$ by the absolute Jacobian in $(R,S,\tau)$ gives the analytic vector field
$$
 \mathcal V=(-2N(\mu-\nu),\ 2T(\ell-\mu),\ -2L(\ell-\nu)).
$$
It continues the dynamics through any chart degeneracies on the formal torus, with $\mathcal V^\tau\ne0$ there. Indeed $d\psi(\mathcal V)=0$ by the formulas of §3. The closed meridional and longitudinal period calculation is unchanged. One can use $-dR\wedge dS\wedge d\tau$ as volume form for $\mathcal V$ to obtain exactly the flux two-form of §3 even where $D=0$. Its contraction is closed by the same algebra or analytic continuation. The signs of the two periods change together if the common field sign is negative, preserving irrationality of the slope. Here the longitude is just the section (4) in the shifted phases. The linking interpretation is unnecessary.

In (7) and §5 one now uses the centered phases with shifts $d=-\mathcal F(R_c), e=-\mathcal G(S_c)$, possibly zero or negative. Neither their positivity nor a nonzero derivative $\ell'(R_c)$ was used for the period argument. In particular the same impossibility $x_0^2+d^2=-h^2$ applies to every formal cell. Irrational levels are dense throughout each formal interval $0<s<w^2$.

Now let $T'$ be a compact invariant torus in the injective physical chart, pulled back to that chart.

1. It cannot contain a point with $\psi>w^2$. On the complete orbit through such a point $N^2\ge\psi-w^2>0$ by (3), and $\mathbf B^R=-2N/((\ell-\nu)(\ell-\mu))$ has constant sign and is bounded away from zero by compactness. This contradicts bounded $R$.
2. If $\psi$ varies on $T'$, its tangential differential is nonzero somewhere. This occurs at $0<\psi<w^2$ and inside a cell by (3). Thus in one cell it meets a formal irrational torus. The entire $\mathcal V$ orbit stays on $T'$ by compactness and tangency, and is dense in the formal torus. Its closure forces that whole torus into $T'$, even if some formal points were originally suspected to lie outside the physical chart. Equal dimension and connectedness force equality, contradicting variation.
3. The constant value zero gives only the axes by (3). Constant $\psi=w^2$ is also impossible. There must be a point with $\Delta\ne0$ since its zeros in $\tau$ are isolated and no compact embedded torus lies in a single open planar slice. At that $\tau$ the entire intersection has $L^2=\Delta^2>0$, so $\mathbf B^\tau\ne0$. It is a nonempty compact smooth one-manifold. The coordinate $x$ must have an extremum there. A vertical tangent with $dx=0$ requires $N=-L_y=0$, hence $\cos x=0$ and then $\cos y=0$ since $\Delta\ne0$. There $L_x=L_y=0$ but $L_{yy}=-L\ne0$. Differentiating twice along any such regular vertical tangent contradicts constancy of $L$ on the local intersection curve.
4. At a constant value $0<s<w^2$, the torus stays in one cell and is contained in its regular formal torus. Again it must equal the whole torus. Both phase projections fill $[-\rho,\rho]$ about the shifted center, so the center itself is in the physical chart and the shifted edge distances give $s<s_*$ there.

Thus the only possibilities are the translated copies of the central family up to their respective edges. Conversely these copies are invariant by construction. Section 4 applies to each, including either overall sign of the field, since the center is now interior. Compactness of a regular leaf in the open chart puts a collar there as well, so §6 handles its label in any smooth filling. This gives the exclusion throughout the chart without a requirement that the proposed leaf be in the stated core's tube.
