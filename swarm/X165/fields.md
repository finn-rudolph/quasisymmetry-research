# What survives with one derivative

New deductions below are **CLAIM, internally checked**. The reference statement is [R22, opening](../../rounds/R22/RESULTS.md), including the force-free extension. The origin of this assessment is the [follow-up](INBOX.md). Letters in this file follow [X162, geometry §§1–2](../X162/geometry.md).

## 1. A literal low-regularity formulation

Take a nonvanishing Euclidean $C^1$ field $B$ with $\operatorname{div} B=0$, $J=\nabla\times B$, $J\times B=\nabla p$ pointwise. Then $p$ need only be differentiable, since the equation gives $C^1$. More generally $B\in C^r$ gives $p\in C^r$ for integral $r\ge1$, also for $r=\infty$. The core is a single embedded closed orbit. As a set it has a $C^{r+1}$ parametrization by the field ODE, even if given as a $C^1$ curve. No smooth parametrization of nearby orbits is assumed.

Keep compact connected nested magnetic tori filling the **whole punctured solid**, shrinking to the core, regular levels of a submersion $s$ there. Keep $p$ constant on each. There are two meaningful questions, with the original smooth submersion off the core, or with only $C^1$ there. The same label can be flattened at the core using [X162 §1, singular relabeling](../X162/geometry.md#1-the-regular-interval), bounding derivatives through the available order. This does not improve regularity on an interior band. Do not use $p$ as the label, assume shear, exclude rational plateaus, require active current to be a profile, assume Morse nondegeneracy, or allow isodynamic exceptions. Each would alter the problem.

Use $F=|B|^2$, $\alpha=B^\flat$, volume $\Omega=ds\wedge\nu_s$ and outward orientation. The joint angular condition is that on **each** torus $F$ be a nonconstant function of one primitive phase in period angles for
$$
 b=\alpha|_{TS_s},\qquad c=\iota_B\nu_s .
$$
This also describes the condition for $|B|$ itself. It makes sense with $C^1$ leaf angles and even with independently chosen origins and windings on each torus. It requires neither a smooth family of witnesses nor a smooth prescribed profile in $s$. The waveform inherits leafwise regularity by restriction to a section of its phase. $p=P(s)$ is as regular on regular bands as the data, by transverse restriction. Singular labels at the axis carry no such inference. Straight field lines alone or straight lines and constant $b$ can leave nonlinear freedom in a rational line label. See [X162 §1](../X162/geometry.md#1-the-regular-interval). Replacing the joint condition by a weak symmetry on some leaves is a different question.

Here are details for the $C^1$-submersion interpretation.

* $J$ is tangent, since either $dp\ne0$ and $Jp=0$, or $J\parallel B$. Thus $b$ is closed in the sense of zero integral around small rectangles, by Stokes applied to $C^1$ charts (or approximation in $C^1$). The flow of $B$ preserves volume and $s$, hence the continuous leaf density $\nu_s$ on **every** torus by the Jacobian rule. Differentiating integrals of $C^1$ test functions along this flow gives $d_Sc=0$ distributionally. In local coordinates closed continuous forms have $C^1$ primitives, by convolution on smaller rectangles and integration.
* $b\wedge c=F\nu_s$. Period normalization gives a $C^1$ local diffeomorphism of degree one, hence a global one. Use a smooth transverse field with $ds$ positive on a compact band (approximate $\nabla s$), its flow and the $C^1$ implicit function theorem to transport cycles and charts. In these charts the forms, periods and normalized angle maps vary continuously. Inverses do too by compactness. Persistence of any nonzero Fourier coefficient fixes a single primitive line in a transported marking throughout the interval.
* Write $K$ for the corresponding primitive angular translation generator, period $2\pi$. Its coefficients $A=b(K)$ and $w_s=c(K)$ are continuous functions of the label with no common zero. In space
$$
 K=A B/F+w_s(\nabla s\times B)/F,\qquad
 \iota_K\iota_B\Omega=w_s\,ds,\qquad KF=0 .
$$
In particular $K$ is continuous. The translations commute on each leaf with the magnetic flow since $B/F$ is constant in the angles and $KF=0$. This argument does not differentiate $K$ transversely. If $s\in C^{r+1}, B\in C^r$ then the periods, and hence $K$, are $C^r$ off the core by the same charts. With both in $C^r$ the direct guarantee is $C^{r-1}$. At $r=1$ do not invoke a classical bracket or Cartan derivative of that continuous $K$ without more work. With $C^1$ generator the averaged Cartan identity of X162 §1 is classical. Transport of the defect at this regularity should be read via pullbacks or distributions.

Thus for **smooth fields and smooth regular foliation** the R22 conclusion already covers a $C^1$ witness of the stated angular property, even leaf by leaf. Construct the smooth canonical generator from the fields and foliation. A rough supplied relabeling of a smooth foliation is also harmless when the joint prescription uses its regular coordinate. A genuinely $C^1$ transverse foliation with no smooth regular parameter is a further weakening.

## 2. The core strength is constant even in the literal $C^1$ version

Set $G=BF$ and $Z=B\times\nabla F$. Then $A G+w_s Zs=0$ by the last display. $dp=0$ on the axis, by constancy along it and comparing the pressures on the opposite intersections of two normal rays with the same small torus. The argument in [X162 §2](../X162/geometry.md#2-crossing-the-core) appears to cost one derivative in $\operatorname{div}(G Z)$. Here is a replacement.

If $F$ varies along the axis, its time integral of $G^2$ over one core period is strictly positive at every core starting point. Approximate $G$ uniformly on a compact tube by a fixed smooth scalar $f$ closely enough that the time average of $fG$ still has a positive lower bound on the axis, then on a small tube. Invariance of $\nu_s$ gives $\int_{S_s} fG\,\nu_s\ge c_0 v'(s)$ for enclosed volume $v$. Coarea or transverse charts give $v'(s)=\int_{S_s}\nu_s$. Now
$$
 c_0 |A|v'(s)
 \le |w_s|\left|\int_{\operatorname{inside} S_s}
 \big(\nabla f\cdot Z+f J\cdot\nabla F\big)\,\Omega\right|
 \le C|w_s| v(s).
$$
Indeed the divergence formula follows by approximating $F$ in $C^1$ by smooth functions in $Z$. Consequently $w_s\ne0$ on all these leaves and $|Zv|\le C'v$ by boundedness of $G$. Extend $v$ continuously by zero on the core. On every integral curve of the continuous $Z$ starting there, a component of positive $v$ would contradict the exponential bound from its left endpoint. Local existence suffices. Thus $Z$ is tangent and hence zero on the core. The identity $\nabla_B B=\nabla(p+F/2)$ would give an everywhere straight core, impossible.

At a curved point $a$, therefore, $\nabla F=2F\kappa N_f\ne0$ and $Z$ is transverse to the axis. In particular $A$ is nonzero on all sufficiently small tori. Otherwise $Z$ would be tangent on a sequence of them. Start at points on these tori approaching $a$ and integrate the continuous tangent field **on the compact torus** by local existence in charts and continuation. In a fixed small box a $C^1$ coordinate vanishing on the core has strictly positive $Z$ derivative after choosing sign. Bounded speed keeps the curves in the box for a common positive time, contradicting shrinkage.

Hence the punctured primitive $d\rho=(w_s/A)\,ds$ exists and $Z\rho=-G$. In fact $\rho$ has a continuous limit at the axis. Follow one solution of $Z$ starting at $a$ that leaves the core transversely. The bounded right side gives a limit along that segment, which meets every sufficiently small leaf, and the values are leaf constants. This alone gives no control of all components of $d\rho$.

**First serious gap in this proof.** For $B\in C^1$ the transverse field $Z$ is continuous. A differentiable, even unique, $Z$ flow with smooth dependence on initial values is unavailable from that regularity. The swept-set and extension formula in [Q5 §2a](../../rounds/R22/strategy/REVIEW.md#L30) no longer justify differentiating the filled $\rho$. On regular bands with merely $C^1$ label the earlier loss in $K$ is separate. Even granting an extended $C^1$ generator and a $C^2$ primitive by hypothesis leaves the higher disk and continuation questions. Smooth core geometry by itself gives no high derivatives normal to it.

For comparison, let $B,s$ be $C^r$, $r\ge3$ integral, with $s$ required only off the core. Then $\rho$ is $C^r$ on punctured bands. The formula
$$
 \rho(z)=\rho(P_{t_0}z)+\int_0^{t_0}G(P_t z)\,dt
$$
with $P_t$ the $C^{r-1}$ flow of $Z$ extends $\rho$ as $C^{r-1}$. The time-$t_0$ image is off the core near $a$, and starting points whose segments meet the core lie in a $C^1$ sweep of dimension at most two. Continuity and transport by $B$ suffice. Opposite rays give $d\rho=0$ there. Thus $V=K/A=B/F+\nabla\rho\times B/F$ extends as $C^{r-2}$. The orientation, fixed nonzero covector $dF$, finite return and one-turn time argument of [X162 §2](../X162/geometry.md#2-crossing-the-core) uses only a $C^1$ flow with $C^1$ section. It gives one longitudinal winding, $A,K\in C^{r-2}$ through the axis and a free action. Use a geometric longitude of class at least $C^{r-2}$ or smooth a transverse section locally and use the return near one turn. Then $d\Psi=\iota_K\iota_B\Omega$ gives $\Psi\in C^{r-1}$. Curvature is everywhere positive by transport of $dF$.

## 3. What the vacuum argument transfers to current

Compare [the exact pair in (N)](../../lean/statements/N.md#L15) and [X164's two endings](../X164/vacuum.md#does-the-pressure-unrestricted-theorem-imply-n). A $C^1$ vacuum $B$ is already smooth since $\Delta B=0$ distributionally, by local harmonic regularity (equivalently mollify and use interior harmonic estimates). For a commuting, solenoidal $C^1$ witness $u$ parallel to $B$ on the orbit with $\alpha(u)=1$, closedness of $\alpha$ makes $\mathcal L_u\alpha=0$. Hence $uF=0$.

**Current analogue.** Let $B,p$ be smooth with the MHD equations and the same orbit and witness assumptions, and require $uF=0$ or equivalently $up=0$. Indeed
$$
 B(\alpha(u))=(\mathcal L_B\alpha)(u)=u(F+p)
$$
by commutation. Near a definite transverse critical orbit the following proof needs no supplied foliation. The $C^2$ primitive $d\Psi=\iota_u\iota_B\Omega$ exists since the form is closed and its period on the orbit vanishes. $B,u$ preserve it, and the Hessian at the orbit is transported by $B$. Definiteness at one point therefore suffices. Its small signed levels are compact nested tori by strict radial growth and the uniform quadratic bound on normal disks. $B,u$ span each torus, so $p$ is constant there, whence $dp=0$ on the orbit as before.

Since $uG=0$ and $G=0$ on the orbit, at a curved point
$$
 Z\Psi=F uF-\alpha(u)G=-G,\qquad
 dG(Z)=-D^2\Psi(Z,Z)\ne0 .
$$
Here $Z$ is a nonzero binormal. Thus $\alpha,dF,dG$ form a smooth coframe on a patch, and the equations with values $(1,0,0)$ recover smooth $u$. Pushforward by $B$ gives smoothness around the orbit and hence smooth $\Psi$. For $B\in C^r$, $r\ge3$, the same solve gives at least $C^{r-2}$. The solve itself only needs the binormal Hessian entry nonzero at one curved point, given the other identities and $dp=0$ there. It can fail in the other rank cases. With only $C^1$ fields, $dG$ is not supplied.

For the smooth case take $s=\Psi$, adjusting orientation. The leaf coframe pairings on $u$ are $1,1$ up to the orientation sign of the second. Opposite rays at a curved point ensure strength variation. The constant direction of $u$ in the angles is rational on each leaf by that variation and $uF=0$. It is fixed by continuity, so this gives the actual local R22 angular filling and rotation by R22. With a given smooth punctured filling one may instead use R22 globally as in §1. If a commuting witness has nonzero variable pairing, division is permissible here when the pairing is invariant along **both** fields, as for the canonical generator near the core. Only the normalized witness is recovered by these three equations. Multiplication of the original by a rough nonzero flux factor need not preserve its smoothness.

There is no general reason to impose unit pairing across a zero of $A$, prescribe the period of $u$ by vacuum homology, require $\mathcal L_u\alpha=0$, or require a witness tangent to pressure levels to realize a particular angular winding on a plateau. Those are different assumptions. With current $d\alpha=\iota_J\Omega$ can be nonzero. Neither X164's Neumann subtraction nor its $I=0,\ \beta=0$ specialization follows. Even an analytic force-free example with definite axis exists by setting $\varepsilon=0$ in [the example](rough.md). The witness recovery and angular reduction transfer. The vacuum nonexistence conclusion fails with current.

### A direct test of the missing condition

There is a simple reason for insisting on the angular or pressure condition with current. In cylindrical coordinates near $R=1,Z=0$, put
$$
 B=\partial_\phi,\qquad p=-R^2,\qquad
 \psi=(R-1)^2+Z^2,\qquad
 u=R^{-2}\partial_\phi+
       R^{-1}(-\psi_Z e_R+\psi_R e_Z).
$$
Then $J=2e_Z$, $J\times B=\nabla p$, both divergences and the commutator vanish, $B\cdot u=1$, $B\times u=\nabla\psi$, and $u$ is parallel to $B$ on the closed orbit. The primitive is definite. Yet $uF=-2\psi_Z$ and $p$ varies on every small $\psi$ torus. No regular enclosing filling with leafwise pressure is possible since $dp$ is nonzero on the proposed core. Thus the direct current replacement in (N) would change even the smooth problem. The freedom is real at low regularity too. Replacing the meridional part of $u$ by $(1+\psi^{3/4})$ times itself keeps all these raw witness conditions and gives only finite regularity, even though $B$ is analytic. A separate degeneracy test in vacuum is $B=\nabla\phi,\ u=\partial_\phi+f(R)e_Z$ with $f(1)=0$. For arbitrary $C^1$ such $f$ the witness equations and $uF=0$ hold, but the primitive has Hessian of rank at most one and no regularity improvement for $f$ follows. The witness orbits need not close. Neither example contradicts the angular theorem.

## 4. Recovery from two strength measurements

There is a useful intermediate improvement for a genuinely $C^1$ punctured label. Keep the actual angular hypotheses of §1. Let $\Phi_t$ be the magnetic flow and $F_t=F\circ\Phi_t$. Suppose at some core point and some finite $t$ that
$$
                          \alpha\wedge dF\wedge dF_t\ne0.                 \tag{*}
$$
This condition is stated purely in terms of $C^1$ data. On the punctured tube $V=K/A$ is carried into itself by $\Phi_t$, since the angular translations commute with that flow and $A$ is a leaf constant. Differentiation with respect to the translation parameter suffices for this fact. Thus the three values on $V$ are $(1,0,0)$. Inverting gives $V$ of class $C^{r-1}$ **through the core** on a patch when $B\in C^r$, even $r=1$. It agrees with $B/F$ there on the core by constant strength. Transport by $B$ covers the core. In particular $d\rho=\iota_V\iota_B\Omega$ extends continuously at $r=1$ and agrees with the differential of the continuous extension of §2. For example integrate on line segments in flattened core coordinates, using the continuous first derivatives off the axis and zero derivative along the axis.

For $r\ge2$ the return and one-turn argument of §2 now gives $K,A\in C^{r-1}$ and $\Psi\in C^r$. Its transverse Hessian has positive rank. In fact $A G+Z\Psi=0$ shows that a zero Hessian all along the orbit would imply $dG=0$ there, contradicting (*) since $dF_t-dF=\int_0^t\Phi_v^*dG\,dv$. The equal-rank assertion uses the free action, or transport by $B$. A nonzero Hessian is semidefinite by opposite rays, and one nonzero ray proves $\Psi$ regular on every sufficiently small punctured torus as in [X162 geometry §3](../X162/geometry.md#3-all-ranks-and-their-exact-inputs). Thus one recovers an actual $C^r$ regular label near the axis. In particular for smooth $B$ the smooth R22 theorem gives local rotation. The regular continuation elsewhere still requires its own hypotheses.

Conversely a definite $C^2$ angular primitive and $C^1$ extended generator with the core values as above give (*) for small nonzero $t$ when $B\in C^2$. At a curved point differentiate $A G+Z\Psi=0$ in direction $Z$ to get $A\,dG(Z)=-D^2\Psi(Z,Z)\ne0$. Now differentiate $dF_t$ in time at zero. This explains which part of the X164 mechanism is intrinsic to the definite axis. Condition (*) is an extra assumption if no such primitive is known.

## 5. A simple ambient regularity substitute

There is a direct sufficient hypothesis on the current data if one wishes to start with $B\in C^1$. Assume $\lambda=J\cdot B/F$ and $\nabla p$ are $C^{r-1,\alpha}$ **as spatial functions**, $0<\alpha<1$. Locally $B$ is already $C^{0,\alpha}$, so
$$
 \operatorname{curl} B=\lambda B+(B\times\nabla p)/F
$$
and the interior div–curl estimate in [S6, 622–640](../../rounds/R22/strategy/strategy.tex#L622) give $C^{1,\alpha}$ regularity. Apply the same estimate to spatial derivatives, by mollification on smaller balls as in [the time lemma](disk_regularity.md#1-magnetic-time-for-c1alpha-0alpha1). The product rule gives $C^{r,\alpha}$ inductively. Thus smooth $\lambda,\nabla p$ recover smooth fields. This costs a genuine additional regularity hypothesis. It does not prescribe $\lambda$ as a flux function on closed lines. Smooth pressure alone fails to recover $B$ even at constant pressure by [the example](rough.md). Smoothness of profiles in a punctured variable without spatial control at its endpoint is also insufficient.

## 6. A witness formulation on the given regular interval

With the smooth R22 field and punctured foliation, the following witness suffices in place of supplied angles. On the punctured region take a $C^1$ tangential $u$ with $\operatorname{div}u=0$, $[u,B]=0$, $uF=0$, $\alpha(u)$ a leaf constant, and $u$ nontrivial on each leaf. Retain strength variation and leafwise pressure. Then $\iota_u\iota_B\Omega=c(u)\,ds$ is closed by solenoidality and commutation, hence $c(u)$ is also a leaf constant. Thus $u$ is a constant vector in the joint period angles. A dense irrational direction would make $F$ constant by continuity, so the direction is rational and the strength descends to a primitive phase. This recovers the R22 condition, and the reverse implication uses its canonical $K$. Neither radial smoothness of the given speed nor a fixed period for the supplied $u$ needs to be imposed. A witness that vanishes on an entire plateau cannot give this argument there.

The leaf-constant pairing is substantive in reducing an arbitrary symmetry definition. For instance on an abstract periodic leaf with $b=dt,\ c=da,\ Y=\partial_t,\ F=2+\cos(t+\sin a)$ and density $dt\,da/F$, the primitive field $u=\partial_a-\cos a\,\partial_t$ preserves the density and $F$ and commutes with $B=FY$. But $b(u)=-\cos a$ varies. No constant translation annihilates $F$ except zero, by differentiating at points with $\sin(t+\sin a)\ne0$. This is a leaf calculation only. Realization as a Euclidean MHD filling is a separate problem.
