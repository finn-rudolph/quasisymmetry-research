# Tests on a single torus

These tests use no derivative of quasisymmetry normal to the torus. They spell out the single-leaf versions of [S5 §1](../../rounds/R21/strategy/strategy.tex#L58), [91e264cc](../../knowledge/graph/91e264cc.md) and [bde114cd](../../knowledge/graph/bde114cd.md). Evidence for the arguments here is **CLAIM**, internally checked.

Let $S$ be a connected compact regular flux torus, $s$ the flux label, $p=P(s)$, $F=|\mathbf B|^2>0$, $G=\mathbf B F$ and $Y=\mathbf B/F$. Vector fields acting on functions denote directional derivatives. Write $d$ for the surface differential in the tests below.

## 1. The angular condition implies a rank condition

In Boozer angles the field lines are straight and $b=\mathbf B^\flat|_S$ has constant coefficients. Thus $Y$ is a constant vector in the angles, by $b(Y)=1$. For a one-angle profile $F=f(M\vartheta_B-N\varphi_B)$, $G=F YF$ depends on the same angle. In particular

$$
                         dF\wedge dG=0.                         \tag{1}
$$

This is also necessary for a nonzero tangent symmetry commuting with $\mathbf B$ and preserving $F$, since it annihilates both $F$ and $G$. This includes the restriction of a smooth weak generator on a region by taking the curl of $\mathbf B\times u=\nabla s$ with both fields divergence free. Failure of (1) on the leaf excludes even the scalar triple-product test there, independently of the spacing of nearby levels.

For the two-term test orient $S$ by $\nabla s$, put $q=|\nabla s|$ and $c=q^{-1}\iota_{\mathbf B}dA$ with $dA$ the oriented area form. The standard Boozer contravariant representation gives constant coefficients for $c$ as well. Equivalently, $b,c$ are a closed coframe. Indeed $\mathbf J=\nabla\times\mathbf B$ is tangent by force balance, giving $db=0$. The volume decomposition $dV=ds\wedge(dA/q)$, solenoidality and tangency to the foliation give $dc=0$. Their wedge is $(F/q)dA$. Integrating their primitives on the cover and normalizing by periods gives Boozer angles. The period determinant is nonzero by the wedge integral, and the resulting local diffeomorphism to the angle torus has degree one by its period matrix. The dual fields are $Y$ and $Z=(\nabla s\times\mathbf B)/F$.

The constant angle direction preserving a helical profile is either parallel to $Y$, giving $G=0$ (resonance), or can be normalized as $u=CY+Z$ for a single real constant $C$. In the transverse case one needs

$$
 (\mathbf B\times\nabla s)\cdot\nabla F=C G,
 \qquad\text{equivalently}\qquad (b-Cc)\wedge dF=0 .          \tag{2}
$$

In fact $b(u)=C$, $c(u)=1$ and $uF=0$. The rank obstruction (1) works in both cases even if one uses only the straight-line and covariant properties of the angles.

## 2. Resonance at active pressure

Suppose $\nabla p\ne0$ on $S$. Then $\mathbf B,\mathbf J$ are tangent and span $TS$. They commute by taking the curl of force balance and restricting to $S$. The flows are complete by compactness. Their joint orbits are open by spanning, so there is just one by connectedness.

If $G=0$ with nonconstant $F$, the straight direction of $Y$ must be rational, since a dense line would force constancy. Every $\mathbf B$-orbit therefore closes. Commutation conjugates the parametrized orbits by current flow, so the least period $T$ in magnetic time $\dot x=\mathbf B$ is common. The oriented orbits are homologous since they are carried to one another by flows isotopic to the identity. Closedness of $b$ makes $\oint b$ common too. But this integral is $TF$ on each orbit since $G=0$. Hence $F$ is constant on $S$, a contradiction. This uses the equilibrium in a neighborhood but requires $G=0$ only on $S$. In vacuum the current gives no second flow.

## 3. Closed lines with a common time coordinate

Consider a line angle $t$ of period $2\pi$ and a connected circle of line labels $\alpha$. Let $H(\alpha,t)$ be smooth with both $H$ and $H_\alpha$ real analytic in $t$ locally in the label chart. Assume

$$
                        dH\wedge d(H_t)=0.                       \tag{3}
$$

Then either every line has a constant profile (possibly a different constant), or all profiles are translates of one nonconstant periodic function.

To see this, take a line on which $H_t$ is nonzero at some $t_0$. This property persists on a label interval. Equation (3) gives $\partial_t(H_\alpha/H_t)=0$ where defined, so $H_\alpha=v(\alpha) H_t$ near $t_0$ with $v=H_\alpha(\alpha,t_0)/H_t(\alpha,t_0)$. Analyticity in $t$ gives the same identity around each full line. Integrate in $\alpha$ to get translations by a primitive of $v$. Consequently the labels giving translates of a chosen nonconstant profile form an open set. They are closed as well since its orbit under circle shifts is compact in the uniform norm. Connectedness proves the assertion. This proof needs no global choice of phase.

We use (3) in two ways.

- In the closed pressure families $\mathbf B=\Omega\partial_t$ with $\Omega$ a common nonzero constant. Take $H=F$, so (1) implies (3).
- In the vacuum calculation $Y=\partial_t$. Take $H=1/F$. Then $H_t=-G/F^3$ and $dH\wedge d(H_t)=F^{-5}dF\wedge dG$.

The required time analyticity also holds when the label circle is merely smooth, since the formulas below are analytic in the ambient line labels and in time. For angular transverse QS a direct check is that translation in the constant symmetry direction commutes with $Y$ and $\mathbf B$ on $S$ and carries any line to any other up to flow along the line. The argument using (3) gets the same profile restriction from the weaker scalar equation.
