# Resonance and a rotational total pressure

**CLAIM. Theorem J.** In an analytic filling as in [A](rotation.md), assume $RQ=0$ on some open set for a unit angular speed rotation field $R$, and that **some** magnetic line in the filling is nonclosed. Then one resonant angular QS torus $S$ of finite transform forces $[R,B]=0$ and rotation preserves the given filling. Pressure, current and shear are unrestricted. For the proof it suffices to have nonzero momentum $\ell=B\cdot R$ on $S$, automatic at finite transform by [Proposition 3](rational-rotation.md).

Together with [I](force-rotation.md) this gives the conclusion at **any angular torus of finite transform when pressure is constant**, under the two open-set and dynamical assumptions above. This includes arbitrary vacuum without a restriction on transform (a closed vacuum line is not a meridian). The assumption on total pressure is still required.

There are two global steps. First we fill the solid bounded by $S$ with an auxiliary closed one-form agreeing with the magnetic trace. It gives a periodic flow but may fail to be solenoidal. Next we average its inverse metric. A closed form built from this average detects the rotation, and its extremum on $S$ forces $L'=0$. This last step needs the form on the **enclosed solid**, not just on a collar.

## 1. Preparation

Write $s=s_0$ on $S$ and $V$ for its enclosed closed solid. In addition to $L=L(s)$, $D=[R,B]$ and $Q=p+|B|^2/2$ of A, use
$$
      f=2(Q-p(s_0)),\quad g=\nabla f,\quad
      d=f-\ell^2/r^2 .
$$
Thus $f$ coincides with the squared field strength on $S$ and is rotational throughout. The rotation line is disjoint from $V$, by Proposition 3. All uses of a meridional function here are local until an entire rotation circle is known to lie in $V$.

By [the pressure resonance lemma](../../knowledge/graph/bde114cd.md) $p'=0$ at $s_0$. Thus $J=\lambda B$ there with $B\lambda=0$ there by commutation, and
$$
                D=L'\nabla s+\lambda B\times R \quad\text{on } S.
                                                                    \tag{1}
$$
If both $p$ is constant throughout and $L'=0$ at $s_0$, Theorem I already gives the result. Otherwise $S$ is analytic. Indeed if $L'\ne0$ this is immediate. If $p$ is nonconstant, its finite order $m$ in $s-s_0$ exists by analyticity in space and gives $p-p(s_0)=(s-s_0)^m$ times a smooth unit. Taking $m-1$ derivatives in a fixed transverse Cartesian direction produces a regular analytic equation for the torus locally. In particular points where $d_S f\ne0$ are dense.

## 2. Positive meridional speed and nonzero gradient

The orbits of $B$ on $S$ are closed with $B f=0$, and $B/f$ has a common period $T$ in the joint angles. Use $q=(r,z)$ and $u=\dot q$ in magnetic time. On every orbit with $d_S f=0$, $g$ is normal to $S$ and somewhere nonzero (else the orbit would be straight). On that subarc $R$ is tangent and $D=0$, hence $D=0$ and $Rs=0$ on the whole orbit by A (1). Here the critical point property propagates along the orbit by invariance of $f|_S$.

Suppose $L'\ne0$. At an ordinary orbit with $d_S f\ne0$, any tangency of $R$ to $S$ has $R$ parallel to $B$ since both annihilate $f$ there. At such a point $B(Rs)=-L'|\nabla s|^2$ by (1). All zeros therefore would be simple with the same crossing sign on a periodic orbit. There are none. Also on a critical orbit $R$ cannot be parallel to $B$ by (1) and $D=0$. Hence $u\ne0$ everywhere.

If $L'=0$ and $u=0$ somewhere, $R$ is parallel to $B$ there and $D=0$ along that orbit by (1) and A (1). The proportionality persists along the entire orbit because both vectors solve the same linear variational equation there. This is a pure azimuthal orbit. As in [I §4](force-rotation.md), nearby resonant orbits have a stop in their meridional projection at a height extremum, since they are confined near this orbit on levels of $Q$ given by graphs over height. Thus they too are pure parallels and [X170, revolution §2](../X170/revolution.md) concludes. We may assume $u\ne0$ throughout. This also makes $R$ transverse at ordinary orbits as before.

We have $d>0$ on $S$. We show $g\ne0$ there, including on the entire critical orbits. Take such an orbit and a point with $g\ne0$. Nearby projected orbits can be launched from a fixed transversal in the meridional plane with initial position determined analytically by $a=f$, and with velocity the tangent to the level with magnitude $\sqrt d$ and the fixed local orientation. This follows by the implicit function theorem, since the nonzero $u$ is tangent to the level and the nearby lines can be shifted in time to make this crossing. The meridional data determine the subsequent orbit up to a rotation about $R$ by Newton uniqueness. More explicitly, choose initial azimuth fixed at the original crossing and use the analytic Newton field $\nabla Q$ for a finite time around one full period of the given orbit. For all sufficiently close lines their initial azimuth shift is small, so the common rotational germs work throughout this compact time. Their rotation back gives these same Newton solutions. There are values $a\ne f_{\rm crit}$ arbitrarily close by analyticity on $S$. Thus the analytic identity $f(q(t,a))=a$ for this family holds at every time considered, by accumulation in $a$. Differentiating in $a$ shows $g\ne0$ everywhere along the orbit.

## 3. The projection fills the solid

On $S$ the meridional velocity is $\epsilon\sqrt d\,\mathcal J g/|g|$, with $\mathcal J$ rotation through a right angle in the meridional plane and a fixed $\epsilon=\pm1$ by connectedness. At every ordinary orbit $R$ is transverse. Hence projection has rank two there, and closedness of $B^\flat|_S$ after subtracting $\ell\,d\phi$ implies in this open plane projection
$$
     \operatorname{div}_{q}(\sqrt d\,g/|g|)=0.
$$
After clearing denominators the identity
$$
       |g|^2 g\cdot\nabla d+
             2d\big(|g|^2\Delta_q f-\nabla^2_q f(g,g)\big)=0           \tag{2}
$$
is analytic throughout $V$. It holds on a spatial open set by rotation and therefore everywhere. Meridional derivatives are the local plane derivatives at fixed azimuth.

In fact $d>0$ on $V$. At a zero with $g=0$ we have $d_r=2\ell^2/r^3>0$. At a zero with $g\ne0$, (2) gives $|\nabla d|^2=(2\ell^2/r^3)d_r$. A multiple zero is impossible. Locally $g\cdot\nabla d=b\,d$ for smooth $b$ by (2). Both $d$ and its differential would then remain zero along the local $g$-trajectory from a multiple zero, by differentiating the flow transport. But there $g=-2\ell^2 e_r/r^3$. Thus $d$ would vanish on a radial interval and by analyticity up to a boundary point of $V$, where $d>0$. All zeros must have $d_r>0$, impossible on each radial component with positive endpoint values.

Let $\Omega$ be the set of meridional points whose whole rotation circle is contained in the interior of $V$. This is a bounded open set away from $r=0$. Every Jordan loop in $\Omega$ bounds its disk in $\Omega$. Indeed the corresponding torus of revolution lies inside $V$, so its compact enclosed solid also lies in the interior of $V$ since the exterior of that interior is connected and unbounded. At every point of $\partial\Omega$ the full rotation circle lies in $V$ and touches $S$ tangentially. As $R,B$ are independent on $S$ this makes the contact a critical point of $f|_S$. Here $f$ is single valued on $\overline\Omega$ by rotationality.

Suppose $\Omega$ nonempty. The function $f$ is nonconstant on each open patch by analyticity. Choose a value attained in $\Omega$, regular there and outside the critical values of $f|_S$, using Sard's theorem. Its level in $\Omega$ is compact and smooth, so contains a Jordan loop. On its disk in $\Omega$, $f$ has a strict change of value somewhere and hence a maximum or minimum set compactly in the interior, at a value different from the boundary value. Take a point of greatest radius in that extremum set. Approximate it by regular points. Near each regular point the plane vector $\epsilon\sqrt d\,\mathcal J g/|g|$ is a gradient by (2), and its integral curve solves
$$
                  \ddot q=\tfrac12 g+\ell^2 e_r/r^3.                 \tag{3}
$$
It stays on its initial $f$-level. Use the analytic Newton equation (3) for a common short time neighborhood inside the disk. Constancy of $f$ extends for this time by analyticity even if the trajectory were to reach a critical point. A converging subsequence of initial velocities now gives a solution through the selected extremum, remaining in the extremum set. But there $\ddot r=\ell^2/r^3>0$ at time zero, impossible at greatest radius. This proves $\Omega$ empty.

Every point of $V$ is consequently joined to $S$ by a rotation arc in $V$, simply by following the angular circle to the first boundary point. Thus $g\ne0$ throughout $V$. The field
$$
                B_0=\epsilon\sqrt d\,\mathcal J g/|g|
                                  +(\ell/r)e_\phi
$$
is analytic near $V$, agrees with $B$ on $S$, is rotational and is curl free by (2). Its acceleration is $\nabla Q$ because $|B_0|^2=f$. It has $B_0 f=0$. The field $E=B_0/f$ has time-$T$ map the identity on $V$. Indeed it preserves the solid by tangency. At any point start with the corresponding orbit on $S$ along the rotation arc. The two solutions agree up to that rotation locally by uniqueness and rotationality, and then for all time by time analyticity. No rotational invariance of the solid is required.

## 4. Averaging a metric over the auxiliary periodic flow

Let $\Phi_t$ be the flow of $E$. Use the positive definite bilinear form on covectors
$$
    H=\frac{1}{T}\int_0^T \Phi_t^*(g_{\rm Eucl}^{-1}/f)\,dt .
$$
It is invariant under $E$ by periodicity and under $R$ since $[R,E]=0$ and the integrand before pullback is rotational. These are local Lie derivative statements at interior points, extending to $S$ by continuity. In the plane of covectors annihilating $E$, let $w$ be the $H$-dual of evaluation on $R$, normalized by $w(R)=1$. This exists since $E,R$ are independent. In particular
$$
          H(w,\eta)=H(w,w)\eta(R)\qquad(\eta(E)=0).                  \tag{4}
$$
The form $w$ is invariant under both fields. Its exterior derivative kills both by Cartan's formula, so vanishes in dimension three. It is exact on the solid, since its integral on a magnetic orbit of $S$ vanishes and this orbit has nonzero longitudinal degree. Write $w=db$.

Along $S$ put $B-B_0=(s-s_0)C$ by smooth division on a collar. Then
$$
 C\cdot B_0=-p'=0,\quad C\cdot R=L',\quad
             \nabla_{B_0}C+\nabla_C B_0=0 \quad\text{on } S .
$$
The last equation follows by subtracting the two Newton equations and using $Bs=0$. Thus $\eta=C^\flat$ is transported as a full covector on these orbits, $\mathcal L_E\eta=0$ there. Here we used the symmetry of $\nabla B_0$ and $\eta(B_0)=0$.

At a maximum of $b|_S$, $w$ is a nonzero multiple of $ds$. This remains true all along its orbit, since both annihilate the tangent plane and $w$ is transported. Write $w=k\,ds$ there. From $E s=-(s-s_0)C s/f$ we have
$$
                E k=k(C s)/f=w(C)/f .
$$
Integration over the period gives $H(w,\eta)=0$ at the initial point by transport of the two covectors. Now (4) forces $L'=0$.

Finally take a critical orbit of $f|_S$. Since $g\ne0$ everywhere, $df$ is a nonzero multiple of $ds$ there. It too is invariant under $E$ and kills $R$. The same period argument gives $H(df,\eta)=0$ at that orbit. The covector $\eta$ kills $E$ and $R$ now, hence is proportional to $df$, so $\eta=0$. More generally at **any** starting point on $S$, transport the initial conormal $ds$ along one period. It remains conormal, returns to its initial value, and the same equation for the multiplier gives $H(ds,\eta)=0$ there. In a neighborhood of the critical orbit $H(ds,df)\ne0$ by continuity. Since $\eta$ is proportional to $df$, $C=0$ on this open patch of $S$.

On that patch $B_0$ therefore has the full first derivative of $B$, in particular zero divergence. There are ordinary points in it. Rotation of a smaller transverse patch gives $\operatorname{div} B_0=0$ on an open set. This contradicts the local calculation in [I §3](force-rotation.md), equations (2) there and following, for a curl-free solenoidal rotational field with $B_0 f=0$, nonconstant $f$ and nonzero meridional speed. This finishes Theorem J.
