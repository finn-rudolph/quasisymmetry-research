# An axial test in physical variables

**X162, new deduction, internally checked.** This corollary uses only steps 1–3 and 5 of [the short proof](proof.md). It needs neither X158's surface theorem nor X161. It gives a geometric statement of exactly what first-degree transport would require.

In the same angular filling with pressure, use physical arclength $l$ oriented by the field, $g=\operatorname{length}(\Gamma)/(2\pi)$, $T=B/|B|$, and put
$$
 F=|B|^2,\qquad \lambda=\frac{(\nabla\times B)\cdot B}{F},\qquad
 \chi=B\cdot(\nabla F\times\nabla\lambda)\big|_\Gamma .
$$
Then the following conditions are equivalent.

1. A rotation group about one line preserves the field and every given torus.
2. $\chi$ vanishes identically.
3. At **one** point of $\Gamma$, $\chi=D_l\chi=0$.

If these fail, there is a nonzero integer $m$ such that
$$
 \chi(l)=c_1\cos(m l/g)+c_2\sin(m l/g),\qquad c_1^2+c_2^2>0 .
$$
Here $m$ is the constant $\iota-N$ near the axis in the preferred marking. In particular there would be exactly $2|m|$ zeros on the axis, all simple. The separate [first-pair theorem](../X161/REVIEW.md#L64) excludes this alternative. The tests here can be proved before invoking it. One can also use the binormal derivative of $\lambda$ for conditions 2 and 3, since $\chi=2|B|^3 k\,\nabla_{L_f}\lambda$ and $k>0$, with $L_f=T\times N_f$.

## Proof

Assume first that the desired rotation exists. The core is an invariant circle, and [X154 and X155](geometry.md#5-from-one-circle-to-the-whole-solid) identify the primitive $K$ with a unit rotation throughout. On each torus with $w_s\ne0$ we have
$$
 \lambda=-A p_\Psi/F-A_\Psi
$$
by [the action identities](geometry.md#1-the-regular-interval) and $\mathcal L_K\alpha=0$. Hence $\lambda$ is affine in $1/F$ along that torus. On any open interval with $w_s=0$, $A$ is constant by the same identities and $B=A K/|K|^2$. This is locally $A$ times the gradient of azimuth about the rotation line, so $\lambda=0$. The affine relation on individual leaves extends to all remaining regular tori by continuity. To see this without dividing by $w_s$, take two smooth transverse sections near a given leaf where the values of $1/F$ differ. This is possible by strength variation. The secant defines continuous coefficients, and the relation holds on a dense set in that band. No uniform bound at the core is needed.

At any axial point take a short normal disk and the smooth arc $F=F_0$ on it, where $F_0$ is the constant axial value. Its tangent there is binormal by $\nabla F=2F_0 k N_f$. Its opposite halves meet each sufficiently small enclosing torus. On such a torus the two values of $\lambda$ agree by the affine relation. A nonzero derivative along the arc would make this impossible. Thus $\chi=0$ everywhere. The second condition implies the third immediately.

Conversely, failure of rotation requires a definite primitive and an initial integer plateau with a nonzero first transported pair, by [steps 1–3 and 5](proof.md#proof). Use the normalized [disk](disk.md#1-the-equations-in-one-gauge). Write $H$ for the mean-free difference in that check. Since the particular solution is independent of $l$, the two transport identities give
$$
 h=\bar\lambda-\lambda=-\frac1n\partial_l H=R H,\qquad
 H_{[1]}=a(l)u_d+b(l)v_d,\qquad (h)_{[1]}=b(l)u_d-a(l)v_d .
$$
In these coordinates $\bar\lambda=-A p_\Psi/F-A_\Psi$ has differential proportional to $dF$ at the axis. Indeed $d\Psi=0$ there and $A,p$ are smooth functions of $\Psi$ on this branch since $w(0)\ne0$. On the core,
$$
 dF=2\,du_d,\qquad
 \alpha=dl,\qquad
 \Omega=du_d\wedge dv_d\wedge dl .
$$
Using $dF\wedge d\lambda\wedge\alpha=\chi\Omega$ gives **$\chi=2a(l)$** in these units. Hence $D_l\chi=-2n b(l)$ and $D_l^2\chi=-n^2\chi$ by [the oscillator law](disk.md#2-transport-including-accumulating-plateaus). The fixed norm $a^2+b^2>0$ precludes a common zero of $\chi,D_l\chi$. Constant field normalization and a spatial dilation multiply $\chi$ by a constant and preserve $l/g$. This proves the assertion in physical units, including the third implication.

As another sufficient test, if the pressure Hessian vanishes at the core and the **full spatial** differential $d\lambda$ vanishes at one core point, there is rotation. In the only possible exception, $D^2 p=p_\Psi D^2\Psi$ on the core with definite transverse $D^2\Psi$. Thus $p_\Psi=0$ there, so $d\bar\lambda=0$. This would make both coefficients of $(h)_{[1]}$ vanish at that point. In particular this test applies on a constant-pressure core with a critical point of $\lambda$.


## A test using two circulations

Here is another formulation with no Boozer angles in the test itself. Failure of rotation of the field and tori is equivalent, under the same hypotheses and the accepted reductions, to **both** of the following.

* In a neighborhood of the axis, the magnetic lines form a smooth circle bundle with the axis one of its fibers.
* With $\gamma_z$ the field line through $z$, oriented along $B$, put
$$
 \Lambda(z)=\frac{\displaystyle\oint_{\gamma_z} J\cdot dX}
                  {\displaystyle\oint_{\gamma_z} B\cdot dX}.
$$
Then $d\Lambda$ is nonzero at some point of the axis.

In fact $d\Lambda$ would be nonzero throughout a smaller tube. The ratio is smooth in any such bundle by integration in a local product. Its denominator is positive since it equals the time integral of $F$.

**Proof.** On failure of rotation, take the definite disk and initial integer interval given by the accepted reductions. In its normalized units set
$$
 U+iV=(u_d+i v_d)e^{-inl}.
$$
This is a smooth disk coordinate through the entire tube since $2\pi gn=2\pi w$ and $w$ is an integer. At fixed $U,V$, the parameter $l$ follows the field with $dX/dl=S B$. Its first return is after $2\pi g$, since $l$ is itself a circle coordinate on the product. Moreover $\iota_B\Omega=dU\wedge dV$. Thus the field lines are precisely the fibers of this disk projection and close in one longitudinal turn.

Put $\mathcal P=G+nI=FS$ in the notation of [disk §1](disk.md#1-the-equations-in-one-gauge). The circulation of $B$ is $2\pi g\mathcal P$. The magnetic period is $2\pi g\mathcal P\langle1/F\rangle_\theta$, since the angle traverses $w\ne0$ whole turns. In particular both are constant on each torus. Equation (1) there also gives
$$
 \frac{d}{d\psi}\oint_{\gamma_z} B\cdot dX
 =-(p_{\rm phys})_\psi\,\mathrm{period}_B .
$$
The ratio $\Lambda$ is the mean of $\lambda$ in $l$. With $h$ constant on the line,
$$
 \Lambda=-A p_\Psi\langle1/F\rangle_\theta-A_\Psi-h .
$$
The first two terms are smooth functions of $(U^2+V^2)/2$. Hence $d\Lambda=-dh$ on the axis. In any fixed $l$ section the linear form of $h$ is $b(l)u_d-a(l)v_d$, nonzero since $a^2+b^2>0$. Compactness gives the claimed smaller tube. Constant changes of field or length units preserve this test.

Conversely suppose there is rotation and such a bundle. Shrink to a saturated tube of whole magnetic tori. The ratio is constant along $B$ and invariant under $K$, since the rotation preserves both $B$ and its curl and carries fibers to fibers. Where $w_s\ne0$ these two directions span the leaf, so the ratio is constant on the leaf. On open intervals of $w_s=0$ it vanishes by the preceding azimuthal-field argument. Constancy on all remaining tori follows by continuity in a regular band. The opposite-ray argument of [geometry §2](geometry.md#2-crossing-the-core) gives $d\Lambda=0$ on the axis, proving the equivalence.

This criterion does not assert existence of an exception. Its usefulness is that a failure would already be visible in a first variation of two line integrals.
