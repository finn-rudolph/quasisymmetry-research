# Starting from one torus of revolution

**Referee CLAIM for a separate check.** This is additional to X186. It plays no part in my verdicts.

On a smooth real regular collar with the field, pressure and angular-or-isodynamic hypotheses of [X186](../proof.md#1-statement-and-reduction-to-a-regular-torus), suppose a single isodynamic leaf $S$ is a surface of revolution about a line. Suppose every transverse jet of squared strength is a flux function there. The latter condition holds at any accumulation of isodynamic leaves. I claim the rotations preserve $B$ and the given tori throughout the collar. No invariance of $B$ is assumed even on $S$.

The starting condition at a varying-strength leaf with rotational strength follows already from [adc439ff](../../../knowledge/graph/adc439ff.md) on the open varying band, followed by X186. The argument below treats the other extreme of infinite transverse order. It does not settle a single isodynamic leaf of finite transverse order.

## The field on the symmetry torus

Write $F_B=|B|^2$ and let $R$ generate the rotations with angular speed one. On **any** regular torus invariant together with its strength, set $\alpha=B^\flat|_S$ and let $\alpha'$ be its pullback by a rotation. The forms are closed and cohomologous since each rotation acts by an isotopy on $S$. If $\alpha'-\alpha=df$, then
$$
 Bf=\langle\alpha',\alpha\rangle-|\alpha|^2=-\tfrac12|\alpha'-\alpha|^2
$$
by equality of the norms. Integrate against the positive $B$-invariant density $dA/|\nabla s|$. Its invariance follows from solenoidality and $Bs=0$. This forces equality, so the **field** is rotational on the torus, regardless of the normal derivative of the label.

## Rotation of the full jet

Use $s=0$ on $S$ and put
$$
 x=p+F_B/2-(p+F_B/2)|_S .
$$
In jets $x$ is a function of $s$. Its linear coefficient is nonzero. Otherwise $\nabla_B B=\nabla x=0$ on the compact torus, giving complete straight nonstationary orbits. Thus $x$ is a regular coordinate, $s,F_B$ have flux jets in $x$, and $Bx$ is flat. Write $G=|\nabla x|$ and $N=\nabla x/G$ on $S$. Both are invariant in the appropriate tensor sense since $\nabla_B B$ there only uses tangential differentiation of $B|_S$.

Let $V=[R,B]$ and $f=Rx$. Initially $V=O(x)$ and $f=O(x^2)$. The latter follows since $f$ and $\nabla f=\mathcal L_R\nabla x$ vanish on $S$. Because $R$ is Killing and preserves the Euclidean connection, one has
$$
 \operatorname{div}V=0,\qquad
 \nabla_B V+\nabla_V B=\nabla f,\qquad
 2 B\cdot V=R F_B,\qquad Vx=-Bf+O(x^\infty).
$$
Assume $V=x^j V_1$, $f=x^{j+1} f_1$, $j\ge1$, with smooth quotients. On $S$ denote their restrictions by $v,u$. Then $v$ is tangent and perpendicular to $B$. In coordinates with transverse variable $x$ the normal coordinate component of $V$ is $-x^{j+1}Bf_1$ modulo flat terms. Taking leading terms in the last display gives
$$
 \nabla_B v+\nabla_v B=(j+1)u G N,\qquad
 \operatorname{div}_{\nu}v=(j+1)Bu,\qquad
 \nu=dA/G .
$$
Indeed the ambient volume factors as $dx$ times a smooth density restricting to $\nu$, and differentiation of the density itself times $Vx$ has order at least $j+1$. Also $\operatorname{div}_\nu B=0$ because $Bx$ is flat.

Choose a rotational unit vector field $U$ tangent to $S$ perpendicular to $B$, for example $N\times B/|B|$, and write $v=hU$. The $U$ component of the first equation gives
$$
 Bh+h\,\operatorname{div}_S B=0,\qquad B(Gh)=0,
$$
since $|B|$ is constant on $S$ and $\operatorname{div}_S B=B\log G$. The normal component gives $(j+1)u=2h\,\mathrm{II}(B,U)/G$ with $\mathrm{II}(B,U)=\langle\nabla_B U,N\rangle$. Substitute in the divergence equation. Explicitly, putting $c_0=2\mathrm{II}(B,U)/G$,
$$
 Uh=(Bc_0-c_0 B\log G-\operatorname{div}_\nu U)h .
$$
Both $Bh$ and $Uh$ are real rotational multiples of $h$. Express $R$ in this frame. Along each rotation orbit $Rh$ equals a constant real multiple of $h$ and periodicity forces $Rh=0$. Thus $v$ itself is rotational.

The rotation average of $V=\mathcal L_R B$ is zero on a fixed rotational neighborhood of $S$. Dividing by $x^j$ and restricting to $S$ gives zero average of $v$ since $x\circ\mathrm{Rot}_t=x+O(x^2)$ uniformly for one period. Hence $v=0$, so $u=0$ as well. Induction proves that $V,f$ are flat. It follows that $Rs$ is flat too. This jet argument needed no angular restriction off $S$.

## Using X186 from jets

The torus avoids the fixed line. For example, the quotient of a connected embedded surface of revolution meeting its axis would be an interval with two capped ends, giving a sphere. The rotation has least period $2\pi$ and is free on $S$. The marked-coframe translation $Z$ extending its period vector agrees with $R$ to all orders. To see this, take the rotation average $\bar s$ of the label and use its rotational normal flow as a product collar. Here $s-\bar s$ is flat. Adjust just the transverse coordinate to parametrize the actual $s$ levels, a change equal to the identity in jets. In these coordinates all Taylor coefficients of the leaf coframe are rotationally invariant. The normalized angle differentials have the same property, as their normalization is a matrix depending only on the level. Their evaluations on $\partial_\phi$ are constant in the meridional variable in jets by leafwise closedness. The rotation-circle integrals fix those constants to the same primitive period vector at every order, with zero derivatives. Inverting the coframe proves $Z-R$ flat.

The proof at a flat frontier in X186 uses the known side to give just these jets. More explicitly, $B\times Z$ gives regular flux as in [proof §2](../proof.md#2-the-rotational-jet-and-the-departure), so rotation averaging and reconstruction give $\Psi-\psi,B-B_*$ flat. The rotational isodynamic jet calculation applies. In the marked lifts of [my check §5](check.md#5-components-and-an-exact-phase-calculation), $T\theta_*=\tau_0 |B_*|^2/b$ and $T\gamma_*=q_B T\theta_*-\omega$ hold in jets, by $G=\mathrm{id}$ in jets for the matching map of X186 and the marked expression for $Y$. Integration gives the slope derivative and the zero circuit integral of $J_c$ at the join. The matching-map construction, one-sided interpolation, lower endpoints of flatness and vanishing starting data for the estimates only need flatness on $S$. Run [the estimates](check.md#3-independent-metric-calculation) separately on each side, reversing $Z,R$ together when needed. They give a rotational neighborhood. The accepted continuation theorem of X186 then propagates it throughout the collar.
