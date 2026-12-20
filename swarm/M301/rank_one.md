# Question A: curvature zeros are exactly rank one, and what rank one must look like

M301, 20 Dec. Evidence level: **CLAIM**, internally checked only. The algebra in (d) is checked exactly by
[check_model.py](check_model.py) ([check_model.txt](check_model.txt), "ALL OK").

- **Analogues used.** Parts (b), (c) are the force-free analogue of X140 [flat.md §1](../X140/flat.md) (vacuum,
  eq. (54)). Part (d) is the analogue of X140 flat.md §3, eq. (56). The degree lemma and the analyticity lemma for the
  modes are quoted from there; their proofs use only the circle structure and analyticity, not the vacuum equations.
- **Setting.** (S) of the brief at constant pressure with all lines closed. The notation, the circle action $Y$, the
  canonical label $G$ and the weak generator $u$ are from [reduction.md](reduction.md) §1–2.
- **The rank.** The core history rank is the rank of $\{d(b\circ\phi_t)(x_0)\}_t$. It is the same at every core point
  and agrees with the rank of $\{d\tilde F_k\}$ there (addendum (C)).

## Theorem A

In (S) with all lines closed:

1. **$\kappa$ has a zero iff the core history has rank one.**
2. In rank one, $P=\pm I$ (brief obs. 3, addendum (D)). Let $t$ be the circle time on the core: $t=2\pi\ell/L$ for
   $P=I$, $t=\pi\ell/L$ for $P=-I$ ($t$ runs over two turns). Then:
   - (a) **Pure sinusoid.** $d_\xi(b\circ\Phi^Y_t)(x_0)=c(t)\lambda$ with $c(t)=c_0\cos(nt+\theta_0)$, $n\ge1$, and
     $n$ odd if $P=-I$. So the zeros of $\kappa$ are simple, equally spaced in arclength, and the signed curvature
     changes sign at each. There are $2n$ per turn for $P=I$ and $n$ per turn for $P=-I$.
   - (b) **Needles of odd order.** The $n$-th Fourier mode $z$ of the waveform is analytic on the section, with
     $$z=e^{i\theta}(x+iV_1),\qquad dV_1(0)=0,\qquad V_1(0,y)=c\,y^d+O(y^{d+1}),\quad d\ \text{odd}\ \ge3 .$$
     It is a homeomorphism onto a disc and analytically invertible off $0$. $G$ is an increasing function of $|z|^2$,
     and $|z|^2=X^2+Y^{2d}$ in suitable analytic coordinates. So the selected tori are needles of length $\asymp R$
     along the transported binormal line $\ker\lambda$ and width $\asymp R^d$. Hence
     $$r_i=O(R_i^{\,d})\subset O(R_i^3),$$
     which sharpens the quadratic thinning of selections.md part 2.
   - (c) **Winding.** On each level in $D$ the waveform phase winds once, by $\pm2\pi/n$. For $P=I$ the QS
     generator $K_i$ then has class $n[\text{meridian}]\pm[Y\text{-orbit}]$, with degree $\pm1$ along the core. For
     $P=-I$ the same holds on the double cover.
   - (d) **Axis tests.** Take the signed Frenet frame, periodic over the $q$-fold cover; $B_0=1$, $x=\beta'/\beta$,
     $y=\tau$. Then:
     - (R1) $k_s=c\,\beta$ with $\beta>0$ analytic;
     - (R2) the normal block of $DB$ is $\begin{pmatrix}-x&-y\\ \lambda_0-y&x\end{pmatrix}$. Here $A_{12}=-\tau$ is the
       addendum's Frenet form of rank one;
     - (R3) the linear return is the identity on the cover iff $\displaystyle\oint\frac{\lambda_0-2\tau}{\beta^2}\,d\ell=0$;
     - (R4) at every zero of $c$: $\beta''=\beta\tau^2$ and $(\beta^2\tau)'=0$.

     $\lambda_0$ drops out of (R4), which is X140's vacuum condition (56) unchanged. (R3) differs from vacuum only by
     $\lambda_0$.
3. **No contradiction in (a)–(d).** Planar axes of the following kind pass (R1)–(R4) with $\lambda_0=0$:
   $$k_s=\cos(\omega\ell)\big(\alpha+\gamma\cos\omega\ell\big),\qquad \omega=2\pi n/L,\quad \gamma=4\pi/L,\quad \alpha>\gamma .$$
   $\beta=\alpha+\gamma\cos\omega\ell$ has $\beta''=0$ at the zeros of $\cos$. The curve has $n$-fold rotational
   symmetry, hence closes for $n\ge2$.

   Numerical check (float64, samples $(n,\alpha)=(3,2.5),(4,2.5),(6,3)$ with $L=2\pi$): closure gap
   $<10^{-14}$, $2n$ sign changes of $k_s$, embedded polygon of 1200 vertices.
   [planar_axis.py](planar_axis.py), [planar_axis.txt](planar_axis.txt).

   In force-free fields, unlike vacuum (X140 §3), nothing found here excludes a reflection-symmetric axis. So rank one
   is not excluded; an example must satisfy (a)–(d) and the higher-order (W) system of reduction.md §5.

## Proofs

**Waveform coordinates.** For $P=I$ the section $D$ is the orbit space. Write $b(t,\xi)=b(\Phi^Y_t\xi)$, which is
analytic on $\mathbb R/2\pi\times D$. Then $b(t,0)=B_0$ and
$d_\xi b(t,0)=db(\Gamma(t))\circ D\Phi^Y_t=B_0k^\flat\circ D\Phi_t$. The $\tau_q$-term drops because $db(B)=0$ on
$\Gamma$. In rank one this is $c(t)\lambda$ for a fixed covector $\lambda$, and $c\not\equiv0$ because a closed curve
is not straight. $c(t_1)=0$ iff $k(\Gamma(t_1))=0$. For $P=-I$ use the same coordinates on the double cover, with
$b(t+\pi,\xi)=b(t,-\xi)$.

On each $G$-level the waveforms are translates of one function, $b(t,\xi)=f_g(t+\varphi(\xi))$, with $\varphi$
continuous along the level after lifting. Reason:
- on the rank-two set the waveform is constant along $N$ (M180 Lemma 2.1, for the flow of $B$);
- $\tau_q$ is constant along $N$ (reduction.md Lemma 1(iv));
- the waveform is translated along $B$;
- the set of translates of one function is closed, and each level is connected.

**1 (⇐).** For $P=-I$: $c(t+\pi)=-c(t)$, so $c$ has a zero.

For $P=I$:
- Take a line $\ell\subset D$ through $0$ transverse to $\ker\lambda$. For large $i$ it meets $T_i$ at points
  $\xi_\pm$ on either side of $0$, with $m_\pm=|\lambda(\xi_\pm)|\asymp|\xi_\pm|\le R_i$.
- The two waveforms $B_0\pm c(t)m_\pm+O(m^2)$ are translates of each other. Comparing oscillations gives
  $m_+/m_-\to1$, and then $c(t)+c(t+s_i)=O(m)$.
- A limit $s^*$ of the $s_i$ satisfies $c(\cdot+s^*)=-c$, so $c$ has a zero.

**1 (⇒).** Rank two excludes a zero (selections.md part 4, accepted). Rank zero would mean $\kappa\equiv0$.

**2(a), (b), (c).** Let $z_k(\xi)=\frac1{2\pi}\oint b(t,\xi)e^{-ikt}dt$. These are analytic on $D$, and on the level
$\{G=g\}$ we have $z_k=\hat f_{g,k}e^{ik\varphi}$. Their linear parts are $\hat c_k\lambda(\xi)$.

1. **Nonvanishing.** Fix $k$ with $\hat c_k\neq0$. At the crossing of any small level with $\ell$,
   $z_k=\hat c_k\lambda+O(|\xi|^2)\ne0$. So $\hat f_{g,k}\ne0$ for all small $g>0$, and $z_k$ has no zero on the
   punctured disc.
2. **Winding equals degree.** Hence the winding of $z_k$ along the level $c_i=T_i\cap D$ is its local degree
   $\deg_k$ at $0$. The differential of $z_k$ at $0$ has real rank one. By the counting argument of X140 flat.md
   l. 53–61, $\deg_k\in\{0,\pm1\}$: write $z_k=e^{i\theta}(x+iV)$ with $dV(0)=0$ and $V(0,y)=cy^d$, $c\ne0$
   ($V(0,\cdot)\not\equiv0$ since the zero is isolated). Then $\deg=0$ for even $d$ and $\pm1$ for odd $d$.
3. **The phase must wind.** Going once around $c_i$, the argument changes by $k\Delta\varphi_i=2\pi\deg_k$. The
   $K_i$-orbits are the level curves of $t+\varphi$ on $T_i$, since $K_i$ preserves $b$ and is tangent. If
   $\Delta\varphi_i=0$ they would be meridians, of degree $m=0$ along the core. This contradicts selections.md
   part 1, which gives $m\ne0$, accepted.
4. **One frequency.** So $k|\Delta\varphi_i|=2\pi$ for every $k>0$ with $\hat c_k\ne0$. Exactly one such $k=n$
   exists, and $c=c_0\cos(nt+\theta_0)$. For $P=-I$, antiperiodicity leaves only odd $k$.
5. **Odd order.** $\deg_n=\pm1$ forces $d$ odd. Also $d\ge2$ because $dV_1(0)=0$, so $d\ge3$. The $K_i$-orbits
   close after $n$ loops with one fibre turn, which is (c).
6. **Homeomorphism.** On $c_i$, $\varphi$ is affine in the Boozer orbit coordinate, so $z$ has nonzero angular speed
   there. With the normal form $X^2+Y^{2d}$ of $|z|^2$ (X140 l. 71–80), $dz$ has full rank on $c_i$. The analytic
   zero set of the Jacobian therefore cannot reach $0$ (X140 l. 82–91). So $z$ is a local diffeomorphism off $0$ of
   degree $\pm1$, hence a homeomorphism.
7. **Levels and thinning.** $|z|$ is constant on $G$-levels and both have circle levels, so the levels coincide.
   Width and length of $\{X^2+Y^{2d}=w^2\}$ are $\asymp w$ and $\asymp w^{1/d}$. The inner radius is at most the
   crossing distance $\asymp w$, which gives the bound on $r_i$.
8. **Equally spaced zeros.** $t$ is proportional to arclength on $\Gamma$ because $|B|=B_0$ there.

**2(d).**
- **Transport.** For a transported vector $v=v_1e_1+v_2e_2+v_tt$, the equation $D_Bv=D_vB$ with $A_{12}=-\tau$ gives
  $v_1'=av_1$ and $v_2'=(\lambda_0-2\tau)v_1-av_2$ (checked, part (c) of the script). Here $A_{11}=a=-A_{22}$ by
  divergence and $A_{21}-A_{12}=\lambda_0$ by the curl on the axis.
- **(R1), (R3).** $c=B_0k_sv_1$, so $k_s=c\beta$ with $\beta=e^{-\int a}$, and $a=-x$. The transported $e_2$-line has
  length $\propto\beta$ and $(v_2/\beta)'=(\lambda_0-2\tau)v_1/\beta$. Since $\beta=k_s/c$ is periodic, the return
  is the identity iff (R3) holds.
- **Section Hessians.** By X140 l. 98–125 the waveform is analytic in $z$: $b=\Phi(e^{int}z)$. The Jacobian of $z$ is
  $V_{1,y}$, which has strict sign off $0$ and vanishes at $0$. So $\partial_x\partial_yV_1(0)=\partial_y^2V_1(0)=0$,
  and every section Hessian of $b$ at $0$ is a multiple of $\lambda^2$.
- **(R4).** At a zero of $c$, $db=0$. So the ambient Hessian of $b$, equal to $\operatorname{Hess}(F/2)$ for
  $B_0=1$, annihilates $e_2$ on the transported section plane. Also $\operatorname{Hess}b(t,e_2)=k_s\tau=0$ there.
  Force-free gives $\nabla(F/2)=D_BB$ exactly, so $\operatorname{Hess}(F/2)=A^2+D_BA$. Its 22 and 12 entries at
  $k_s=0$ are $x'+x^2-y^2$ and $-(y'+2xy)$, with no $\lambda_0$ (checked, part (b) of the script). With
  $x'+x^2=\beta''/\beta$ these are (R4). $\square$

## What this says for Question A

- **Rank one and curvature zeros are the same case.** Excluding curvature zeros is equivalent to excluding rank one.
  The axis then satisfies (a) and (d), and the tori are needles of odd order $d\ge3$ along a transported line, as in
  the vacuum case.
- **The brief's guesses.** "Pinching beyond $O(R^2)$" is confirmed: the width is $R^d$ with $d\ge3$ odd. "Possibly
  to every order" is false: $d$ is finite because $z$ is analytic with an isolated zero.
- **Where an obstruction must come from.** Nothing at the order of (R1)–(R4) excludes rank one. A proof would have to
  come from the higher-order (W) system (reduction.md §5) at a curvature zero, for instance from the next weighted
  order of $V_1$ or from the sign of $C=B\cdot u$ on the needles. A short look at the sign of $C$ (NOTES.md) excludes
  even $d$ a second way but gives only inequalities for odd $d$.
