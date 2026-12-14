# Closed return near an azimuthal vacuum

**Extension.** [generic.md](generic.md) extends the tests from generic circular sections to a residual set of all smooth disk shapes. [cubic.md](cubic.md) obtains phase locking at the first two harmonics on generic sections.

**CLAIM, internal proof.** There is a quadratic obstruction on a **single** resonant QS torus which uses the whole enclosed vacuum. It rules out a two-phase leading perturbation at one toroidal frequency on a generic round reference torus. More generally it forces every frequency of a finite leading spectrum to have just one real phase per frequency. In a class of analytic families with higher harmonics this forces exact identity return. The base field here has zero transform. This is a branch theorem, with restrictions on the data specified below, not a classification of nearby fields.

## 1. Statement and normalization

Let the reference section be a smooth Jordan disk $D\Subset\{R>0\}$ in $(R,z)$ and rotate about the $z$ axis. Consider vacuum potentials
$$
 \chi=\phi+u(R,z)+h(R,z,\phi)
$$
on a common open neighbourhood of the rotated closed disk including its interior, with single-valued $h$ of zero toroidal mean. The circulation is normalized, constants in $u$ are immaterial. Suppose $\nabla\chi\to\nabla\phi$ smoothly, and there are invariant tori converging as $C^1$ embeddings to the rotated $\partial D$ with $G=\nabla\chi\cdot\nabla|\nabla\chi|^2=0$ there. Assume straight-line angles on them, as supplied by a regular smooth filling or by the angular QS hypothesis. No convergence of angle coordinates or flux spacings is assumed.

For the Taylor statements let the fields depend real analytically on $\epsilon$ at zero, allowing the tori just along a sequence $\epsilon\downarrow0$. Suppose
$$
 h=\epsilon^k\sum_{n\in E}(f_n\cos n\phi+g_n\sin n\phi)+o(\epsilon^k),
 \qquad k\ge1,
$$
with a finite set $E\subset\{2,3,\ldots\}$. We call a circle **generic** here if its ratio of minor to major radius belongs to $(0,1)$ outside a fixed countable set. For a fixed finite set of frequencies the excluded set can be taken locally finite. No explicit threshold or list of the exceptions is needed. Frequency one at leading order can be removed by a rigid fit as in [X142](../X142/audit.md), or retained as explained below.

**Theorem A.** For generic circular $D$, each pair $f_n,g_n$ is linearly dependent over the reals on the entire disk. Also $\nabla u=o(\epsilon^{2k})$ and the whole meridional one-turn map is identity through order $2k$. The same holds on any smooth $D$ for a single frequency if $\nabla u=o(\epsilon^{2k})$ is imposed. The conclusion on generic circles allows arbitrary axisymmetric corrections. The test has a version for exact sequences with no parameter series (§5).

Thus a leading harmonic need not vanish, but must be a standing wave. Arbitrary relative phases between **different** frequencies have not been excluded by this test. This matters because real amplitudes of a given frequency form a two-dimensional meridional kernel already on one circle.

## 2. The missing mean and a moment condition

Write
$$
 L_n f=f_{RR}+R^{-1}f_R+f_{zz}-n^2R^{-2}f,\qquad W_n(f)=R f_R+n^2 f .
$$
Then $L_0u=0$ and $L_n f_n=L_n g_n=0$. The line ODE with independent variable $\phi$ is
$$
 y'=\frac{R^2\nabla_y(u+h)}{1+h_\phi},\qquad y=(R,z).
$$
The map after $2\pi$ fixes the whole section of the selected torus pointwise. Indeed its section is a single graph over $\partial D$ by $C^1$ convergence, and the map on that circle tends to identity. It preserves the restriction of $|\nabla\chi|^2$, which converges in $C^1$ to $R^{-2}$. On an open arc where $R$ is strictly monotone with nonzero derivative it must therefore be identity on a smaller arc for small perturbations. In straight-line angles one closed orbit implies that all orbits are closed in the same primitive homology class. As $\phi$ increases strictly and the first orbit makes one turn, every orbit does. These arguments can also start with pointwise one-turn closure as an explicit hypothesis.

At any first order $j<2k$ with nonzero axisymmetric gradient, the return divided by $2\pi$ has leading displacement $\epsilon^j R^2\nabla u_j$, since the linear term in $h$ averages to zero. Thus $\nabla u_j=0$ on the reference boundary. Weighted Neumann uniqueness from $\operatorname{div}(R\nabla u_j)=0$ gives zero on the whole disk, and harmonic continuation on the collar. This proves $\nabla u=O(\epsilon^{2k})$ even if an earlier mean was allowed. The first variation of $G$ is
$$
 2R^{-4}(h_{\phi\phi}-Rh_R).
$$
It vanishes at order $k$ on the reference boundary, since the zeroth order vanishes identically. Thus both amplitudes obey $W_n=0$ there.

For functions of $y$ put $X_f=R^2\nabla f$, $\omega=R^{-1}dR\wedge dz$. Then
$\operatorname{div}_\omega X_f=n^2 f$ for a solution of $L_n f=0$. At order $2k$ the displacement divided by $2\pi$ is
$$
 V=X_{u_{2k}}+\sum_{n\in E}
 \left(\frac n2(f_n X_{g_n}-g_n X_{f_n})+\frac{[X_{f_n},X_{g_n}]}{2n}\right).
 \tag{1}
$$
In fact the first correction from the denominator gives the first term in parentheses. The second comes from evaluating the first order velocity on its primitive $(X_f\sin n\phi+X_g(1-\cos n\phi))/n$. Products of distinct frequencies integrate to zero. Brackets use $[X,Y]=DY\,X-DX\,Y$. Contracting with $\omega$ cancels the divergence terms in the bracket and gives
$$
 \iota_V\omega=d(\Psi+H),\quad
 d\Psi=R(u_{2k,R}\,dz-u_{2k,z}\,dR),\qquad
 H=-\sum_{n\in E}\frac{R^3}{2n}\det(\nabla f_n,\nabla g_n).
 \tag{2}
$$
Here $\Psi$ exists on the disk by $L_0u_{2k}=0$ and satisfies
$\Delta_*\Psi=0$ for $\Delta_*=\partial_R^2-R^{-1}\partial_R+\partial_z^2$. Frequency one contributes only a constant to $H$. Indeed for $n=1$, $P=Rf$ has $\Delta_* P=0$ and $P_R=0$ on $\partial D$. Then $L_0(P_R/R)=0$, so $P$ is affine in $z$ by Dirichlet uniqueness. Two such solutions have $R^3\det(\nabla f,\nabla g)$ constant.

On the limiting section $V=0$. Subtracting a constant, $H+\Psi$ has zero value and normal derivative on the whole boundary. This proves the moment condition
$$
 \boxed{\displaystyle
 \int_D q\,\Delta_*H\,\frac{dR\,dz}{R}=0
 \quad\text{for every smooth }q\text{ with }\Delta_* q=0 .}
 \tag{3}
$$
Use $\Delta_*/R=\operatorname{div}(R^{-1}\nabla)$ and Green's formula. Conversely (3) suffices to find the compensating mean at this order. Solve for $\Psi$ with boundary data $-H$. Testing by arbitrary smooth Dirichlet extensions $q$ forces the remaining Neumann data to vanish. The conjugate $u_{2k}$ exists since the disk is simply connected. Thus a criterion just using $dH=0$ on the boundary would be unjustified with unrestricted means.

## 3. Arbitrary sections when the compensating mean vanishes

For one frequency write $p=n^2>1$, $y=(f,g)$ (now a pair of scalar amplitudes), $J=\det(y_R,y_z)$, $W=R y_R+p y$. Assume $d(R^3 J)=0$ on $\partial D$. If $J$ vanishes there, the pair is dependent. In fact either $f$ vanishes on the whole boundary, or on a boundary arc with $f\ne0$ the ratio $g/f$ has zero gradient since $y_R=-p y/R$. Subtract a constant multiple of $f$ from $g$ and use elliptic Cauchy uniqueness on the arc, by extending by zero across it. This argument needs no analyticity of the boundary.

Otherwise $R^3J$ is a nonzero constant there. Write $\nu$ for the unit outer normal, $U=W-2(p-1)y$. At the boundary direct differentiation gives
$$
 \begin{split}
 R^{-2}(R^3J)_R&=\det(W_R,y_z)+\det(y_R,W_z)-2(p-1)J,\\
 R^{-2}(R^3J)_z&=\det(W_z,y_z)-\det(y_R,W_R).
 \end{split}
$$
The second equation uses $L_n y=0$ and $W=0$. Since $W_i=\nu_i W_\nu$ there, write $W_\nu=a y_R+b y_z$. The two equations read $a\nu_R+b\nu_z=2(p-1)$ and $a\nu_z-b\nu_R=0$. Thus $U_\nu=0$. But each scalar component $f$ satisfies
$$
 \begin{split}
 0&=\oint_{\partial D} R f\,(W_n(f)-2(p-1)f)_\nu\,dl\\
 &=-2\left[p\int_D R(f_R+f/R)^2+
 (p-1)\int_D R(f_z^2+p f^2/R^2)\right] .
 \end{split} \tag{4}
$$
Indeed $L_n W_n(f)=-2 f_{zz}$ and $W_n(f)=0$ on the boundary. Green's formula replaces $\oint R f (W_n(f))_\nu$ by $-2\int R f f_{zz}$. Write $f_{zz}=-f_{RR}-f_R/R+p f/R^2$, integrate by parts, use $R f_R=-p f$ at the boundary, and use $\oint f^2\nu_R=2\int f f_R$. The remaining $\oint R f f_\nu$ is the usual $L_n$ energy. This proves (4), a contradiction. This part is a restricted test and §4 treats the full mean.

## 4. Independence of the filled-disk moments on generic circles

This part uses the same disk separation as [X142, circles §1](../X142/circles.md) and the thin limit of [X142, schwarz §4](../X142/schwarz.md). Details are included to specify where genericity enters. No arithmetic or transcendence input is used.

Translate and dilate to put the hyperbolic center at $(1,0)$, so the Euclidean center and radius are $C=\cosh Q$, $S=\sinh Q$. Use
$$
 w=R+iz,\quad v=R-iz,\quad t=(w-1)/(w+1),\quad s=(v-1)/(v+1),\quad
 \tau=\tanh(Q/2).
$$
The section is $|t|<\tau$, $s=\bar t$. We use $t,s$ as independent complex variables in continuations near zero. For fixed $n\ge2$ put $p=n^2$, $\ell=p-1/4$, $\beta=p-1/2$. For an amplitude $h$ as in §2 set $F=\sqrt R\,h$. Its equation and trace become
$$
 F_{ts}=\ell F/(1-ts)^2,\qquad F_w+F_v+2\beta F/(w+v)=0
 \quad\text{on the boundary for the second equation}.
$$
In the disk the regular separated modes of $F$ are $t^j A_j(ts)$ and $s^j A_j(ts)$ for $j\ge0$, counting the constant mode once. Here
$$
 x A_j''+(j+1) A_j'=\ell A_j/(1-x)^2,\qquad A_j(0)=1 .
$$
The regular series has positive coefficients by recursion, is analytic for $|x|<1$, and $A_j=1+O(1/(j+1))$ uniformly on compact subdisks. Indeed integration after multiplication by $x^j$ gives $0\le A_j'/A_j\le\ell/((j+1)(1-x)^2)$ on $0\le x<1$. Positivity transfers the estimate to complex compact subsets, and derivatives follow on smaller disks. The other radial solution is singular at zero by reduction of order. Thus every smooth solution in the **filled** disk has these regular modes by Fourier separation.

Write $t=\tanh(q/2)e^{i\alpha}$, and denote by $c_j$ the signed Fourier coefficients of $F$ on $q=Q$. The radial logarithmic derivatives there are
$$
 r_j=j/S+(1-\tau^2)\tau A_j'(\tau^2)/A_j(\tau^2).
$$
Since $1/R=\cosh q-\sinh q\cos\alpha$, the boundary operator on $F$ is
$\beta(C-S\cos\alpha)-(S-C\cos\alpha)\partial_q-(\sin\alpha/S)\partial_\alpha$.
Its rows at $m\ge1$ are
$$
 d_{m+1}c_{m+1}+a_m c_m+u_{m-1}c_{m-1}=0,\qquad
 d_j=(C r_j-\beta S+j/S)/2,\quad a_j=\beta C-Sr_j,\quad
 u_j=(C r_j-\beta S-j/S)/2.
 \tag{5}
$$
The zero row is $2d_1\Re(c_1)+a_0 c_0=0$ for real $F$. Except at the zeros of $d_j$ for $j\ge1$, the real amplitudes have dimension two. Use an even and odd basis in $z$ with $(c_0,c_1)=(1,-a_0/(2d_1))$ and $(0,i\tau)$. Enforce reality $c_{-m}=\bar c_m$ by the respective parity signs.

Here are convergence and parameter details. For $b_j=c_j/\tau^j$ at $j\ge0$, the three entries in (5) become
$d_{m+1}\tau,a_m,u_{m-1}/\tau$. They are analytic at zero and locally analytic along the positive real parameter axis. For $j\ge1$, $d_j\tau\to j/2$ as $Q\to0$. On a small complex neighbourhood of any compact real parameter interval $0\le Q\le K$, the entries have leading terms $(m+1)/2,-m,(m-1)/2$ with bounded errors for $m$ large. This uses $A_j=1+O(1/j)$ on complex compact subsets, $(C+1)\tau=S$ and $C-1=S\tau$. There are locally only finitely many exceptional denominators. After clearing their poles the $b_j$ grow at most as $C_\eta(1+\eta)^j$ for any $\eta>0$, locally uniformly. In fact the two by two transfer matrices tend uniformly to the matrix with rows $(2,-1),(1,0)$, which has a single Jordan block at 1. A fixed rescaling of a Jordan basis bounds its norm by $1+\eta/2$, which suffices on the tail. Hence the expansions with coefficients $b_j/A_j(\tau^2)$ converge normally on compact subsets of the bidisk, with meromorphic parameter dependence and analytic limits at zero. The low denominators can be kept nonzero on a small complex neighbourhood whenever they are nonzero on the real compact set in question. This proves existence of the two basis functions as well as uniqueness from (5).

For each $n$ take these two amplitudes $h$ in a column $y=(h_e,h_o)$, and put
$$
 H_n=R^3\det(y_R,y_z),\qquad D_n=\Delta_*H_n.
$$
An arbitrary pair at this frequency replaces $D_n$ by its scalar multiple given by the determinant of the change of amplitudes. We show the functionals $q\mapsto\int qD_n/R$ in (3) are linearly independent for any fixed finite frequency set outside a locally finite set of radii.

Use $q_m=\sqrt R\,s^m B_m(ts)$ for $m\ge0$, where $B_m$ is the regular series $A_m$ above with $\ell$ replaced by $3/4$. Indeed
$\Delta_*(\sqrt R\,b)=R^{-3/2}(R^2\Delta b-3b/4)$.
By the conformal Jacobian $4/((1-t)^2(1-s)^2)$, the moment divided by $\pi\tau^{2m+2}/(m+1)$ tends as $Q\downarrow0$ to the $t^m$ coefficient of
$$
 \left.\frac{4D_n}{\sqrt R(1-t)^2(1-s)^2}\right|_{Q=0,\ s=0}.
 \tag{6}
$$
To see this, integrate each term $t^a s^{b+m}$ in the disk, so only $a=b+m$ survives. All $b>0$ terms cost another factor $\tau^2$. Normal convergence justifies the operation and gives meromorphic dependence of the moments along the positive real interval by scaling the unit disk. The factor in front of $D_n$ in (6) is an invertible analytic germ independent of $n$.

**Calculation of the limiting germs.** On $s=0$ put $x=w+1$, so $v=1$. The boundary Schwarz relation is $v=C+S^2/(w-C)$. In the limit the trace of $y$ satisfies
$$
 y_v=-2p y/x-y_w,\qquad
 y_{wv}=p y/x^2-(y_w+y_v)/(2x)=2p y/x^2 .
$$
Indeed the boundary identity continues on $s=\tau^2/t$ for $\tau^2<|t|<1$ by the convergent bidisk expansions. At fixed nonzero $t$ take $\tau\to0$, then extend through $t=0$. Differentiating along $w$ gives $y_{ww}=-2p y_w/x$. Consequently
$$
 y=a+bT,\qquad T=x^{1-2p}
$$
for two independent constant columns $a,b$. At the center the even component has value 1, and the odd component has value 0 and $w$ derivative $i/2$ by $b_1=i$ in the odd series. This proves independence. In this calculation both components can be complexified.

Differentiate the interior mixed equation before restricting to $v=1$. This gives
$$
 \partial_w(y_{vv})+y_{vv}/(2x)=p y_v/x^2-4p y/x^3,
 \qquad
 y_{vv}=\frac{4p(p+2)}{3x^2}a+
        \frac{10p}{4p+1}\frac{T}{x^2}b+x^{-1/2}(c_1 a+c_2 b).
$$
For $\widehat H=(w+v)^3\det(y_w,y_v)$ the operator is
$\Delta_*=4\partial_w\partial_v-2(\partial_w+\partial_v)/(w+v)$.
Use $\widehat H_v=3x^2\det(y_w,y_v)+x^3(\det(y_{wv},y_v)+\det(y_w,y_{vv}))$. The result is
$$
 \frac{\Delta_*\widehat H}{\det(a,b)}
 =-\frac{16}{3}p(p-1)(2p-1)(2p+1)x^{-2p}
  -8c_1(p-1)(2p-1)x^{3/2-2p}.                              \tag{7}
$$
Here $H_n=(-2i/8)\widehat H$. The algebra has an [exact check](quadratic.py) with [output](quadratic.txt). These explicit germs are independent, since the most negative integer exponent of a nonempty finite combination occurs for its largest $p$ and has nonzero coefficient. Equivalently continue the expressions down $0<x\le2$ using the positive square root.

By (6) a finite set of coefficient rows gives a nonzero limiting square minor for any fixed finite set of frequencies. The associated normalized moment determinant is meromorphic and not identically zero along the connected real interval. Its zeros and poles, and the above exceptional denominators for those frequencies, are locally finite. Taking the union over finite sets gives the asserted countable exceptional set. By (3) all determinants of amplitude changes must vanish. Then $H$ is constant and (2) gives $\nabla u_{2k}=0$ by the same Neumann uniqueness. This finishes Theorem A.

## 5. Unequal scales and exact identity return

Write $h=h_o+h_e$ for its odd and even parts in $\phi$, both of zero mean. Thus with $h_e=u=0$ the line motion is reversible about $\phi=0$ and has identity return for every small $h_o$. We allow a different angular origin for each field.

**Theorem B, sequence form.** Retain the geometric and closure assumptions in §1 with generic circular section. Consider any sequence with positive $\alpha,\delta\to0$, $\delta=O(\alpha)$ and
$$
 h_o/\alpha\to\sum g_n\sin n\phi,\qquad
 h_e/\delta\to\sum f_n\cos n\phi .
$$
Take convergence in $C^3$ on a fixed slightly larger compact solid, with smooth limits (a slightly smaller compact set for the limits suffices by harmonicity). Allow a finite **overlap** of limiting frequencies $n\ge2$, even if the individual spectra are infinite. Assume $\nabla u$ either vanishes or has a precompact normalized family in $C^2$ on that same solid, normalized by its sup norm there. Then $f_n,g_n$ are linearly dependent for every $n\ge2$, $\nabla u=o(\alpha\delta)$ and the return is identity up to $o(\alpha\delta)$ on smaller compact solids. If $\nabla u=o(\alpha\delta)$ is known from the outset, its normalized precompactness may be replaced by this bound in $C^2$. The §3 version applies on arbitrary sections for just one overlapping frequency under the latter bound. No lower bound on $\delta/\alpha$ is required.

**Proof.** Put $\mu=\|\nabla u\|_\infty$. The displacement map on any compact interior set containing the reference solid has expansion
$$
 P-\mathrm{id}
  =2\pi X_u+O(\mu(\mu+\alpha+\delta))+O(\delta(\alpha+\delta)).
$$
Indeed the map is smooth to the needed order on the bounded time interval by the ODE. Subtract first the mean and use its linearization. In the rest subtract the map at $h_o$ alone, which is identity. The derivative in $h_e$ at zero integrates to zero, proving the bound by a mixed derivative estimate. If $\mu/(\alpha\delta)$ is unbounded, divide by $\mu$ along a subsequence tending to that ratio limit. Closure forces the limiting normalized mean to have zero gradient on the boundary, hence on $D$ and throughout the connected solid by harmonicity. This contradicts the normalization. So $\mu=O(\alpha\delta)$ and we can pass to a limit $u_*$ of $u/(\alpha\delta)$ modulo constants.

For the trace, start at the actual section point of the torus at $\phi=0$. The orbit with $h_o$ only and the same start stays within $O(\delta+\mu)$ of the actual orbit on $[-2\pi,2\pi]$. Its value of $G$ is odd in $\phi$, since the reference for this subtraction has the reversing reflection. The difference of the two values of $G$ is
$$
 2R_0^{-4}(\partial_\phi^2 h_e-R_0\partial_R h_e)(R_0,z_0,\phi)+o(\delta)
$$
where $(R_0,z_0)$ is the start. In fact the change due to evaluating the odd-field $G$ at the displaced point is $O(\alpha(\delta+\mu))$ by $G_0\equiv0$, and the remaining difference is its linearization at zero up to $O(\mu+\delta(\alpha+\delta))$. The displayed term is even. As $G$ on the actual orbit vanishes, taking the even part and dividing by $\delta$ gives $W_n(f_n)=0$ on the limiting boundary. Taking the odd part of the original trace divided by $\alpha$ likewise gives $W_n(g_n)=0$.

Now divide the return displacement by $2\pi\alpha\delta$. Besides the mean $X_{u_*}$ only mixed terms in the two limiting functions remain. The quadratic return with $h_e$ alone vanishes by (1) without any trace hypothesis. The error after subtracting the exactly reversible map is $o(\alpha\delta)$, by continuity of the second derivative on the normalized families and $\delta=O(\alpha)$. Equivalently, integrate the variation in $h_e$ and expand its derivative to first order along that segment. Harmonic interior regularity gives all needed higher derivatives on smaller compact sets. The limit is exactly (1) with the overlapping frequencies, by termwise Fourier integration. Thus (2)–(3) apply, proving all conclusions along every subsequence. In the case of a prescribed little-oh mean simply set $u_*=0$.

**Theorem C, an exact branch.** Here is one condition under which this gives zero shear to all orders and exactly. Work with an analytic parameter family as in §1 on a generic circle, and fix $n_0\ge2$. In some angular origin, possibly chosen analytically in $\epsilon$, suppose the first nonzero odd term is of order $k$ with a nonzero meridional amplitude $g$ at $n_0$, and $h_e=O(\epsilon^k)$. Use a real linear functional $l$ with $l(g)\ne0$ and set the $l$ projection of the cosine amplitude at $n_0$ to zero for all small parameters. This phase choice is available by rotating the sine and cosine coefficients at $n_0$ if the corresponding projected complex coefficient has leading order $k$. Suppose the **first** nonzero coefficient of $h_e$, if present, has no frequencies other than $n_0$. Then $h_e=0$, $\nabla u=0$ and the return is identity for all small parameters. In particular shear is zero on every qualifying torus. The hypothesis concerns the first term breaking this reflection, with no truncation of the odd part.

For example it suffices, in the chosen origin, to zero just the following kernel data at each other cosine frequency $j\ge2$ for all parameters. Take the value and $z$ derivative of the meridional amplitude at $(1,0)$ in normalized coordinates, and zero both. Those two data determine an amplitude obeying $W_j=0$ at the reference circle by (5) and the regular series (the center selects $c_0$ and the odd part of $c_1$). At $j=1$ use the same two conditions by §2. One can also use any two functionals separating that reference kernel. This permits arbitrary higher angular modes in the full field, including forced corrections with zero values of those data. It is a restriction on the family. It does not follow just from QS.

To prove the claim, if $h_e$ is nonzero let its order be $m\ge k$. Apply Theorem B with $\alpha=\epsilon^k$, $\delta=\epsilon^m$. Analytic dependence supplies normalized precompactness for a nonzero mean. The proof of B forces all first even amplitudes into their reference kernels, which justifies the alternative data restriction above. The nonzero remaining amplitude at $n_0$ must be proportional to $g$ by B, impossible by the phase choice. Hence $h_e$ vanishes identically. A first nonzero mean would now give only $2\pi X_u$ at its leading order by exact reversibility of $h_o$ alone. The Neumann argument excludes it. The reflection now gives identity return by ODE uniqueness in a common open tube containing the design tori. This is a statement about the field. Any regular foliation in that tube has locally constant transform in a fixed marking.

**Scope.** This excludes shearing the resonant vacuum class near $\nabla\phi$ by adding a second meridional polarization in one existing carrier at the first departure from reflection under the stated hypotheses. It also excludes genuinely two-phase leading data on a generic circle without any alignment between different frequencies. It does not exclude a first departure at a different frequency, relative phase differences when all pairs are separately dependent, a shrinking angular scale without normalized compactness, or a finite-amplitude field unrelated to such a limit. Pressure and nonzero current could contribute to the mean and to the oscillatory equations. Condition (3) was derived using the harmonic mean throughout the enclosed solid.

Reproduce the algebra in §§2–4 from the root with
`SW_MEM_GB=1 swarm/sw run X170 swarm/X170/quadratic.py`.
