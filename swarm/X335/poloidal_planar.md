# Arbitrary planar closed orbits at a poloidal join

**CLAIM.** In [the smooth setting of the brief](BRIEF.md), suppose the joining field is purely poloidal, and every exterior line is planar and closed on a collar. Use the fixed equivariant section and normalized magnetic time chart of [the mixed planar proof §1](planar.md#1-periodic-chart-and-equations). Suppose the position $X(r,t,\alpha)$ is uniformly analytic in the line label $\alpha$ up to the join, meaning bounded in a fixed strip. Then the rotation continues. No analyticity in the radial variable or of the profile laws is assumed. The pressure can vanish or vary.

This last angular hypothesis distinguishes the statement from [the mixed theorem](planar.md) and [the arbitrary-speed ellipse theorem](ellipse.md). It is satisfied for example by finite-degree transverse embeddings in the stated chart. There is also a necessary condition on any smooth failure without this hypothesis, at the end below.

## 1. Reduction to a linear calculation with quadratic errors

Use the notation of [planar §1](planar.md#1-periodic-chart-and-equations), in particular (1)–(3) there. The meridional angle traverses one turn per period at the join and the azimuthal winding is zero. Use the rotating frame to represent vector functions, including the frame derivative in physical differentiation. Differentiate by translating the label $\alpha$ and counterrotating in space, obtaining
$$
          Y=X_\alpha-\mathscr R X,\quad
          \sigma=b_\alpha,\quad \pi=p_\alpha,\quad \Lambda=C_\alpha .
$$
Here $\mathscr R$ is the constant infinitesimal rotation matrix. These variations have zero angular mean in the rotating frame. They are flat at $r=0$ by matching and the section construction. They solve (3) there and throughout the exterior by symmetry of the equations.

Write
$$
       D_0(r)=\sup_{0\le x\le r}\|(Y,\sigma,\pi)(x)\|_{L^2_{\alpha,t}} .
$$
A symbol $O_2$ in what follows denotes an error bounded, also with any fixed finite number of derivatives needed in the calculation, by $C D_0(r)^{3/2}$ at radius $r$. To justify this convention, extend the flat differences by zero to a negative interval, and work on $[-d,r]$ for fixed small $d>0$. For any fixed derivative order, smooth boundedness in sufficiently many higher derivatives, Sobolev interpolation and embedding give bounds $C D_0(r)^{3/4}$ through that order. The constants are uniform since the interval lengths stay between two positive constants. Products of two such differences therefore qualify. The same applies to the departures of $X,b,p$ from their respective angular means by the periodic primitive. There is no need to estimate $\Lambda$ in this convention, since it is an additive term with constant coefficient in (3).

Use a poloidal background
$$
               X_0=\mathcal R_\alpha(\rho(r,t),0,Z(r,t))
$$
by taking the first and third entries of the angular mean in the rotating frame, and the means for $b,p$. In fact the discarded second entry is $O_2$. To see this, average the equation $\Omega_{t\alpha}=p_\alpha/b$. Its first-order nonzero angular terms have zero mean, leaving $b\,\partial_t\det(f,f_t)=O_2$ for the horizontal pair $f$ of the mean position. Divide by $|f|^2$ after integration and use the zero winding of this nearby curve to bound the integration constant by $O_2$. Its initial phase is fixed at zero by the section. The estimate persists with radial derivatives by the same formulas. Likewise $\Omega_{tr}=p'/b+O_2$ and $\partial_t H=O_2$ on the mean, with prime denoting $r$ derivative and $H$ its nonzero volume determinant. All these statements also follow by Taylor expansion of the smooth angular operators on a compact regular collar.

Thus (3) holds modulo $O_2$ with coefficients on this poloidal background, since coefficient differences multiply the variations or their derivatives. Use these background coefficients from now on, including (2) to define $v,z$ from the actual $Y,\sigma$. In particular $\bar v^a=0$, where a bar now denotes **time** mean. The quantities $v,z$ still have zero $\alpha$ mean in components. Set
$$
      g=|T|^2,\quad d=T\cdot E_r,\quad m=|E_r|^2,\quad
      J=p'/b,\quad u=v^r,\quad D=\partial_\alpha.
$$
Use $D^{-1}$ for the periodic zero-mean primitive on nonzero angular modes. The one-form of the linearization is, modulo $O_2$,
$$
  \rho_t^*=g v^t+d u-J z^r,\qquad
  \rho_r^*=d v^t+m u+J z^t,\qquad
  \rho_\alpha^*=\rho^2 v^\alpha .                                  \tag{1}
$$
A superscript star distinguishes these components from derivatives of cylindrical radius.

## 2. Recovering two plane variations and the pressure

At a poloidal orbit the plane normal is the azimuthal unit vector, up to sign. By the planarity row in (3),
$$
      z^\alpha=\frac{a_1+a_2 Z}{\rho}+a_3+O_2,\qquad
      \rho_\alpha^*=f a+O_2,\quad
      f=b(-\rho_t,\rho Z_t-Z\rho_t),\quad a=(a_1,a_2)^t .
$$
The three coefficients are functions of $r,\alpha$ only, linear in the second rotating-frame component of $Y$ at the three fixed times. Thus they have zero angular mean. The fixed section gives $z^\alpha(0)=0$ in time and controls $a_3$ by $a$ and $O_2$. The $(t,\alpha)$ equation now gives
$$
              \rho_t^*=-\pi/b+ f_t D^{-1}a+O_2.                   \tag{2}
$$
Let $\mathcal I_0$ integrate from time zero after removing the time mean. Then
$$
 z^r=b^{-1}\mathcal I_0 u,\qquad
 v^t=(\rho_t^*-du+Jz^r)/g,\quad
 \sigma=\overline{v^t+b'z^r},\qquad z^t=b^{-1}\mathcal I_0(v^t+b'z^r).
$$
Consequently
$$
 \rho_r^*=\mathcal A u+h\pi+F D^{-1}a+O_2,\qquad
 h=-\frac{d}{b g}-\frac{p'}{b^3}\mathcal I_0(1/g),                  \tag{3}
$$
where $\mathcal A,F$ are specified by (1)–(2) and the displayed recovery formulas. They are bounded time operators on $L^2_t$ (a smooth row for $F$), with no angular dependence. The $(r,\alpha)$ equation and the time mean of the $(t,r)$ equation are
$$
 \begin{split}
 f a_r-hD\pi-\Lambda&=\mathcal A D u+(F-f_r)a+O_2,\\
                       p'\sigma-b'\pi&=O_2.                       \tag{4}
 \end{split}
$$
For the second use $\overline{\rho_t^*}=-\pi/b+O_2$. Its angular derivative is one more equation on $D\pi$ with coefficient $-(b'+p'\overline{1/g}/b)$ after substituting for $\sigma$. Its other inputs are bounded linear functions of $D u,a$ modulo $O_2$.

We show this system on $(a_r,D\pi,\Lambda)$ has full column rank at the join. The three functions $1,f_1,f_2$ are independent. If $fa$ is constant, divide by $\rho^2$ and integrate in $t$, obtaining that this constant is zero. Then $(a_1+a_2 Z)/\rho$ is constant and $a=0$ by noncollinearity. It remains to treat
$$
                       b'+p'\overline{1/g}/b=0.                    \tag{5}
$$
Take arclength $l$ on the meridian, $v_0=\sqrt g$, unit tangent $\mathfrak t$ and normal $\mathfrak n$, with $\partial_l\mathfrak t=\kappa\mathfrak n$. We use the signed constant $H_0=\rho v_0 E_r\cdot\mathfrak n\ne0$ at the join, independent of time by divergence. Differentiating $h$ in (3) and using $[T,E_r]=p'/b^2+(b'/b)g$ gives at (5)
$$
          h_t=-\frac{2}{bg}T_t\cdot(E_r-(d/g)T)
                          =-\frac{2 H_0}{b\rho v_0}\kappa .        \tag{6}
$$
Here the bracket means $T_t\cdot E_r-T\cdot(E_r)_t$.

Suppose $h$ lies in the span of $1,f_1,f_2$. The nonconstant part would be $b v_0 U\cdot\mathfrak t$ for a planar Killing field
$$
                 U=(-A_1-A_2 Z,\ A_2\rho)
$$
with constants $A_1,A_2$, not both zero since the closed meridian cannot be straight. Put $j=U\cdot\mathfrak t$ and $q=U\cdot\mathfrak n$. Then
$$
 j_l=\kappa q,\qquad
      (v_0)_l j+\kappa\left(v_0 q+\frac{2H_0}{b^2\rho v_0^2}\right)=0. \tag{7}
$$
The first identity is the Killing property, the second is (6). The vector $U$ is nonvanishing throughout the meridian disk in $\rho>0$. Its direction has winding zero, while the simple closed tangent has winding of magnitude one. Hence there is a point with $j=0$ and $q$ of the same sign as $H_0$. The coefficient of $\kappa$ there is nonzero. Equations (7) give $j_l=c(l)j$ nearby with smooth coefficient, hence $j=0$ there. The set where $j=0$ and $q H_0>0$ is thus open, and it is also closed since $U$ is nonzero. This would give $\kappa=0$ everywhere, a contradiction. This proves the claimed rank even at (5), without assuming strict curvature at any extremum.

Use a left inverse of the finite column matrix in $L^2_t$ plus the scalar row, by its Gram matrix. It stays uniformly bounded on a smaller collar. Consequently
$$
      a_r=\mathcal L D u+M a+O_2,\qquad
      \pi=\mathcal K u+L D^{-1}a+O_2,                              \tag{8}
$$
for uniformly bounded time rows $\mathcal L,\mathcal K$ and finite-dimensional coefficients $M,L$. In particular the $L^2_{\alpha,t}$ norms of $Y,\sigma,\pi$ at each $r$ are bounded by $C(\|u\|+\|a\|)+O_2$, using the above formulas.

## 3. Energy and the angular assumption

Divergence in the background chart gives
$$
     \partial_r u+\partial_t v^t+D v^\alpha+
             (\partial_r\log|H|)u+(\partial_t\log|H|)v^t=O_2 .
$$
By the recovery formulas and (8) this takes the form
$$
             u_r=(d/g)u_t-\rho^{-2} f D a
                                 +\mathcal B u+\mathcal C D^{-1}a+O_2 ,
$$
with bounded operators in $L^2_t$. Indeed the only derivative of $u$ inside $\partial_t v^t$ comes from $-d u/g$. The primitive of $u$ there needs no derivative of $u$. Put $E=(\|u\|^2+\|a\|^2)^{1/2}$ in the angular and time norms. The real transport $(d/g)u_t$ gives only $C E^2$ in the derivative of the energy by integration by parts. With $E_*(r)=\sup_{0\le x\le r}E(x)$, absorb $C D_0^{3/2}$ in the estimate after (8) on a short collar to get $D_0\le C E_*$. Thus
$$
            E'\le C(E+\|Du\|+\|Da\|+E_*^{3/2})                    \tag{9}
$$
almost everywhere, using regularization of the norm at zeros if desired.

Up to here only smoothness has been used. The strip hypothesis gives bounded Fourier tails $C e^{-\nu |k|}$ in $\alpha$ for $u,a$ for some $\nu>0$. Indeed $Y$ is an angular derivative in the rotating frame, $a$ uses only fixed time evaluations, and $u=b z_t^r$ uses just one further time derivative, controlled on a smaller strip by the difference quotient argument in [periodic §6](periodic_beltrami.md#6-uniqueness-up-to-the-join). By splitting at $|k|\simeq 1+2\nu^{-1}\log(1/E)$ on a small collar we get
$$
                \|Du\|+\|Da\|\le C E(1+\log(1/E)).
$$
The continuous increasing envelope $E_*$ is locally Lipschitz and increases only where $E=E_*$. Since $E_*(0)=0$, (9) gives $E_*=0$ on a collar by integration of $1/(x(1-\log x))$ from zero. Thus $Y=\sigma=\pi=0$ and the field retains the rotation.

**Scope.** The proof works also if the tails are bounded by $C\exp(-\nu |k|/\log(2+|k|))$, by taking the split proportional to $L\log(2+L)$ with $L=1+\log(1/E)$ and using the corresponding divergent integral. In general (9) forces the quotient $(\|Du\|+\|Da\|)/(E L\log(2+L))$ to be unbounded arbitrarily close to any genuine departure. This is a restriction on high frequencies, not a smooth uniqueness theorem. The rank calculation by itself excludes no smooth solution with such growth.

