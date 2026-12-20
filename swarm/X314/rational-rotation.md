# Rotational total pressure at a rational torus

**CLAIM.** Use the notation of [A](rotation.md). Assume $R Q=0$ on an open set and that **some** line in the analytic filling is nonclosed, and let $S$ be an angular torus of nonconstant strength. Here $S$ can have rational direction.

**Proposition 3.** If $\ell=L|_S\ne0$, then $D=[R,B]$ vanishes along some complete orbit of $S$. This holds in both resonance and transversality. At a transverse torus with $(p',L')\ne(0,0)$, either the field and the supplied levels are rotational, or $D$ vanishes along some orbits and every other loss of rank of the meridional projection occurs at a critical time. In this last case $A=B\cdot Y\ne0$, and $Z=Y-(A/\ell)R$ vanishes along the exceptional orbits.

The condition on $\ell$ is automatic for any torus of finite transform in the linking marking. Indeed $L$ is constant on irrational tori, hence is a smooth flux function on every regular collar by [M180, Lemma 3.2](../M180/proof.md). All irrational levels avoid the rotation line by A §2. Their compact enclosed solids also avoid it, since this infinite line cannot cross a boundary. By exhaustion this holds on the filling. The angular map $\phi$ on this solid has nonzero degree on its generator since a lifted angle is unbounded on any one irrational orbit, so cannot be a real function there. On a closed line of nonzero longitudinal degree $\ell$ cannot vanish since $\dot\phi=\ell/r^2$.

## 1. Simple tangencies

In resonance $B F=0$ on $S$, $F=|B|^2$. On an extremal orbit of $F$, $\nabla Q$ is normal to $S$ and somewhere nonzero (else the orbit would be straight). On a subarc there $R$ is tangent to $S$. At any tangency $D$ is normal by A §4 and $B(Rs)=-D s$. Hence $D=0$ on the subarc, and thus throughout the orbit by A (1).

In the transverse case use $t,y,Y$ as in A §4 and [Lemma 2](point-fold.md), and $q=(r,z)$, $u=\dot q$, $d=\det(u,q_y)$. Whenever $d=0$ and $D\ne0$, the zero is simple in $t$, and this must be a critical time of the strength. Indeed A §4 excluding regular folds uses no density on the selected torus itself. The final contradiction in A §2 only needs one dense orbit on **any** level. A zero of $d$ with $D\ne0$ therefore propagates at fixed $t$ throughout the connected component in $y$ of $D\ne0$.

First suppose $D$ never vanishes on $S$. Take such a zero of $d$, which exists by the rotation flux, and set its time to zero. Then $d(0,y)=0$ on the whole circle. If $q_y=0$ anywhere there, necessarily $u\ne0$ there by immersion. In this neighborhood write $q_y=h_0 u$. Formula (4) of A applies wherever $h_0\ne0$. At an endpoint tending to $h_0=0$ it forces a positive function with bounded logarithmic derivative to tend to zero. In applying this locally, both $d_t$ and $|u|$ are bounded away from zero, and the same degree of the root $\psi$ works by the fixed strength profile. Thus the set of zeros of $q_y$ is open and closed. Collapse of the whole circle is excluded by Lemma 2.

This gives a regular immersed projected circle at the fold. Here $u$ may vanish, but cannot vanish throughout, since then $F=\ell^2/r^2$ on the circle, forcing constant radius on a regular immersed closed plane curve. At any point, including $u=0$, the kernel of projection is transverse to $t=0$ because $q_y\ne0$. The root construction and normal strip comparison in A §5 apply there. The two nearby times with the same $\psi$ give the same perturbed closed curve with the same multiplicity and circulations. If the two $|\dot\psi|$ differ, then one tangential speed
$$
          \sqrt{2(V-p_S)-|\dot\psi|^2/|\nabla Z_0|^2}
$$
is strictly larger everywhere, where $Z_0$ is the signed plane root of A §5. Its corresponding signed tangential component has no zeros. Its absolute circulation therefore strictly exceeds even the integral of the other speed, impossible. With the two $|\dot\psi|$ equal we have opposite normal components and, near a point with $u\ne0$ at the fold, equal nonzero tangential components. Now A §2 applies. This proves the first assertion.

## 2. Tangent exceptional orbits

At any zero of $D$ the determinant $\delta$ and the first equation of [Lemma 2, (1)](point-fold.md) show that either $R$ is tangent or $p'=L'=c=0$. Thus under the derivative hypothesis the exceptional orbits satisfy $Rs=0$ identically. At regular times, $R$ is then a multiple of $Y$ by $R Q=0$, so $A\ne0$ and $Z=0$ there, hence on the entire orbit. In particular $u\ne0$ there by immersion. If all orbits are exceptional the torus and trace are rotational. A, Lemma 1 and §6 conclude.

Otherwise §1 locates every other loss of rank at a critical time. This proves the proposition. The logarithmic argument by itself cannot continue through an exceptional orbit since $d_t$ can tend to zero along with $q_y$.
