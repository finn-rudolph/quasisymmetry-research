# A closed-axis obstruction from the quadratic jet

**Sign theorem.** Every noncircular analytic closed embedded spherical curve has an $H^4$ neighbourhood in which **every solution of levels 2 and 3 with $W_0\ne0$ satisfies $h_F>0$**. The nearby axes may leave the sphere. There is no bound on the fields, the multipoles, or any Taylor constants. Neighbourhoods refer to arclength parametrizations with length normalized to that of the reference curve. A spatial homothety preserves the sign of $h_F$. Either orientation can be used since replacing $B$ by $-B$ replaces $h(F,G)$ by $h(F,-G)$.

The proof eliminates the three level-3 constants by an identity around the loop. A hypothetical sequence with $h_F\le0$ approaching a noncircular curve on a sphere of radius $R$ would force its signed geodesic curvature $d$ to have constant energy
$$
                 \frac{R^2(d')^2}{1+R^2d^2}+\frac{1+R^2d^2}{4R^2}.              \tag{1}
$$
A complete positive lobe of any such nonconstant $d$ has a self-intersection. For a noncircular planar reference curve of positive curvature the same neighbourhood conclusion holds with any prescribed bound on the sextupole. Section 2 gives the loop criterion for more general reference curves. The sign on an arbitrary closed axis remains open.

## 1. Tube operators

Use the normal connection of the brief. A dot on a fibre polynomial means horizontal differentiation with its argument parallel for $\nabla$. Write $P=\langle k,\xi\rangle$, $q_j=\chi_j$, $d_v$ for the fibre gradient, and $[f,g]=\omega(d_v f,d_v g)$. Thus $q_2=\langle M\xi,\xi\rangle/2$. Set
$$
\begin{split}
 \mathcal D f&=\dot f+\langle M\xi,d_v f\rangle,\\
 L_1 f&=2P\dot f+\langle d_v q_3,d_v f\rangle,\\
 L_2 f&=(3P^2+\dot q_2)\dot f+\langle d_v q_4,d_v f\rangle .
\end{split} \tag{2}
$$
The index of each $L$ is its increase in fibre degree. The potential jets are the harmonic multipoles plus their uniquely determined parts divisible by $|\xi|^2$. For the latter, the two source equations are
$$
 \Delta_v q_3=\langle k,M\xi\rangle-\dot P,\qquad
 \Delta_v q_4=P\Delta_v q_3+\langle k,d_v q_3\rangle-\ddot q_2-2P\dot P. \tag{3}
$$
Indeed the horizontal lift of unit arclength has Euclidean length $a=1-P$, points along $T$, and is orthogonal to the fibres. The volume density relative to arclength and parallel fibre area is $a$. Thus $a\Delta\chi=(\dot\chi/a)^{\displaystyle\cdot}+a\Delta_v\chi-\langle k,d_v\chi\rangle$, which gives (3). On the axis $\dot\chi=1$ and $q_1=0$.

For $F_1=2P$, $G_1=\mathcal D F_1$, $H_1=\mathcal D G_1=h_F F_1$, the required jets are
$$
\begin{aligned}
 F_2&=3P^2+2\dot q_2+|M\xi|^2,&
 F_3&=4P^3+4P\dot q_2+2\dot q_3+2\langle M\xi,d_v q_3\rangle,\\
 G_2&=\mathcal D F_2+L_1F_1,& G_3&=\mathcal D F_3+L_1F_2+L_2F_1,\\
 H_2&=\mathcal D G_2+L_1G_1,& H_3&=\mathcal D G_3+L_1G_2+L_2G_1 .
\end{aligned} \tag{4}
$$
These follow from $F=(\dot\chi/a)^2+|d_v\chi|^2$ and $B\cdot\nabla f=(\dot\chi/a^2)\dot f+\langle d_v\chi,d_v f\rangle$.

For the area jets, put $W_0=[F_1,G_1]=4\omega_0$ and $A_1=[F_1,G_2]+[F_2,G_1]$. Then
$$
\begin{aligned}
 W_1={}&A_1+P W_0,\\
 W_2={}&[F_1,G_3]+[F_2,G_2]+[F_3,G_1]+P A_1+(P^2+\dot q_2)W_0\\
       &+\dot F_1[G_1,q_2]+\dot G_1[q_2,F_1].
\end{aligned} \tag{5}
$$
In fact $a W=\dot\chi[F,G]+\dot F[G,\chi]+\dot G[\chi,F]$ by the volume formula.

To impose the target equations, let $v_j=(F_j,G_j)$, $b=h_F$, $o=(\omega_F,\omega_G)$, $\ell=(\ell_{ij})$. Take the symmetric forms $U=h''$, $V=h'''$ with components in the order of increasing number of $G$ arguments
$$
\begin{aligned}
 U&=(h_{FF},\ b\omega_G,\ \omega_F),\\
 V&=(h_{FFF},\ h_{FF}\omega_G+2b\ell_{FG},
       \ \ell_{FF}+b\omega_G^2+b\ell_{GG},\ 2\ell_{FG}+\omega_F\omega_G).
\end{aligned}
$$
These are the consequences of (D) given in the brief. With $R=H-h(F,G)$ and $S=W-w(F,G)$, the equations are $R_2=S_1=0$ at level 3 and additionally $R_3=S_2=0$ at level 4, where
$$
\begin{aligned}
 R_2&=H_2-bF_2-\tfrac12 U(v_1,v_1),&
 R_3&=H_3-bF_3-U(v_1,v_2)-\tfrac16 V(v_1,v_1,v_1),\\
 S_1&=W_1-W_0\,o v_1,&
 S_2&=W_2-W_0\big(o v_2+\tfrac12\ell(v_1,v_1)+\tfrac12(o v_1)^2\big).
\end{aligned} \tag{6}
$$

**Independent equations.** On a harmonic addition $q$ of degree $n=3,4$ the change in $S_{n-2}$ is
$$
                        [F_1,\langle d_v q,d_v F_1\rangle]
                       =4\,\partial_{Jk}\partial_k q,
$$
where $J$ is the positive right-angle rotation. This is an isomorphism from harmonics of degree $n$ to those of degree $n-2$. Indeed in orthonormal axes along $k,Jk$ the two real harmonics are the real and imaginary parts of a complex power, and the mixed derivative multiplies its lower power by a nonzero imaginary constant. This solves for both components of each new multipole. At degree two in $S$ there is also a trace, so the remaining area condition is $\Delta_v S_2=0$.

There is a transport identity for the other components,
$$
 B\cdot\nabla S=h_G S+\det(\nabla F,\nabla R,B)-w_G R. \tag{7}
$$
Indeed $W\,d\mathrm{vol}=dF\wedge dG\wedge d\chi$. Its Lie derivative along $B$ replaces $dG$ by $dH$, while differentiating $dF,d\chi$ gives repeated factors. Use $G w_F+h w_G=h_G w$ and $\operatorname{div} B=0$. If lower levels hold, the leading part of (7) is $\mathcal D S_{n-2}=[F_1,R_{n-1}]$. Once the area equations hold along the curve, this says $R_{n-1}$ is a multiple of $F_1^{n-1}$. In particular a complete choice of scalar tests after eliminating the multipoles is
$$
              R_2(k)=0,\qquad \Delta_v S_2=0,\quad R_3(k)=0
$$
in the indicated order. The cube test uses the trace equation as an identity along the axis. This accounts for the one new scalar at level 3 and the two at level 4. On $M\ne0$ the trace and cube have the commutator and quadratic interpretations of known result 6. The tests themselves use no division by $M$.

**Exact check.** From this directory run
```sh
taskset -c 8-15 ~/Code/lanes/.venv/bin/python -B check_levels.py
```
The script forms (2)–(6) over Gaussian rationals, with Laurent powers of $K,\bar K$. Substitution of the supplied sextupole and octupole kills precisely the indicated harmonic components. The script checks coefficient identities for all of `w0`, `c`, `C3`, `O`, `w11`, `e03`, `e12`, before imposing the remaining scalar tests. It also checks the loop reduction (9), the traces in (10a), the squared inequality in (15), and the reduction in (18).

## 2. A loop identity and its singular limit

Put $g=Dk$ and introduce the two coefficients in $g=p k+q Jk$,
$$
     y=\kappa^{-2},\qquad p=\langle k,g\rangle y,\qquad q=\omega_0 y.
$$
A bar on a real function below denotes its arclength mean. Write $b=h_F$. The local equation in (LM) is
$$
                 p'=b-p^2-q^2+2q\tau.                         \tag{8}
$$
Use $A=A_0/\kappa^4$ from known result 5. Equivalently it is $2R_2(k)/F_1(k)^2$ calculated with $h_{FF}=\omega_F=\omega_G=0$ after the area equation has fixed $q_3$. For this normalization $R_2=(A/2)F_1^2$. Substitution of $a=-p/\omega_0$ in that known result and use of (8) give
$$
 \begin{split}
 A&=h_{FF}+\omega_F U_0+\omega_G V_0,\\
 U_0&=p^2-3q^2+4q\tau,\qquad
 V_0=2bp+4pq\tau+2qq'.
 \end{split}                                                   \tag{9}
$$
For example the coefficient of $\omega_G$ before (8) is $2p(p^2+q^2)+(p^2+q^2)'$. In particular, for any four smooth scalar test functions on the loop there is the constant-free identity
$$
 \det\left(\overline{\varphi_i f_j}\right)_{i,j=1}^4=0,\qquad
              (f_1,f_2,f_3,f_4)=(1,U_0,V_0,A).                                \tag{9a}
$$
Taking $\varphi_i=f_i$ gives a Gram determinant. At rank loss the stronger statement in (9) remains available, namely $A\in\operatorname{span}_{\mathbb R}\{1,U_0,V_0\}$.

We need the smooth extension of the constant-free $A$ to $g=0,b=0$. The mixed derivative used to solve for the sextupole stays invertible wherever $\kappa>0$, even when $\omega_0=0$. At such limiting data $Dk=0$, so $G_1=0$. Equation (5) at level 3 with zero target reduces to $[F_1,G_2]=0$, hence $G_2=\beta F_1^2$. Then $H_2=\beta' F_1^2$. Intrinsically,
$$
 \beta=y\mathcal E',\qquad
 \mathcal E=\frac{|\nabla k|^2}{\kappa^2}+\frac{\kappa^2}{4},\qquad
                      A=2(y\mathcal E')'.                       \tag{10}
$$
For the trace calculation, use $M^2=m^2\operatorname{Id}$ and let $E_F,E_G$ be the symmetric matrices of the quadratics $F_2,G_2$. The following short formulas work at general level-2 data. For $E_G$ in these formulas use the area equation with all three level-3 constants set to zero. This gives
$$
\begin{aligned}
 E_F&=3k\otimes k+\nabla M+m^2\operatorname{Id},\qquad E_G Jk=E_F Jg-\omega_0 k,\\
 t:=\operatorname{tr}E_G&=2\langle k,\nabla k\rangle+7\langle k,g\rangle+4(m^2)',\\
 2\kappa^2 A&=t'+2\operatorname{tr}(M E_G)+b(\kappa^2-2m^2)-2\langle g,Mk\rangle-|g|^2 .
\end{aligned}                                                               \tag{10a}
$$
The vector equation is (5). For the trace of $G_2$ take half the fibre Laplacian in (4). The contribution of $\mathcal DF_2$ is $(3\kappa^2+2m^2)'+2\operatorname{tr}(ME_F)$, with $\operatorname{tr}(ME_F)=3\langle k,Mk\rangle+(m^2)'$. The contribution of $L_1F_1$ is $4\langle k,\nabla k\rangle+\partial_k\Delta_v q_3$. Substitution of (3) yields $t$. The same trace on $H_2-bF_2$ gives the last line using $4\langle k,\nabla g\rangle+\partial_g\Delta_v q_3=4b\kappa^2-2\langle g,Mk\rangle-|g|^2$.

At $g=0$, the trace of $\beta F_1^2$ is $4\kappa^2\beta$, so $\beta=\kappa'/(2\kappa)+y(m^2)'$. Here $Mk=-\nabla k$ gives $m^2=|\nabla k|^2/\kappa^2$, proving (10). Formula (10a) also isolates the only distributional derivative needed in the limit argument below.

**Limit criterion.** On a closed reference curve of positive curvature let $v$ be the mean-zero periodic primitive of $2(y\tau-\overline{y\tau})$. If the functions $1,v',(v^2+y^2)'$ are linearly independent, a necessary condition for the curve to be an $H^4$ limit of closed level-3 axes with $b\le0$ and $\omega_0\to0$ is
$$
               y\mathcal E'\in\operatorname{span}_{\mathbb R}\{1,v,v^2+y^2\}.       \tag{11}
$$
Thus if the independence holds and (11) fails, all axes sufficiently close to the reference have $h_F>0$ for sufficiently small $|W_0|>0$. If also $\overline{y\tau}=0$ on the reference curve, the same sign holds in a neighbourhood for **all** $|W_0|>0$. Neither assertion assumes compactness of the fields.

*Proof.* In a sequence tending to the reference curve, write $w=\omega_0\ne0$ for each member. All quantities in the following estimates are for that member except when a limit is taken. The mean of (8) and reality give
$$
     |b|+\overline{p^2}+w^2\overline{y^2}=2w\overline{y\tau}.                    \tag{12}
$$
When the limiting $\overline{y\tau}$ is zero, (12) itself forces $w\to0$ since $\overline{y^2}$ is bounded below. In either assertion we now have $w\to0$ and $|b|+\overline{p^2}=O(|w|)$. Equation (8) also gives $\int|p'|\,ds=O(|w|)$. Put $P_*=\bar p$ and $v_w=(p-P_*)/w$. Then $P_*\to0$ and $v_w$ is uniformly bounded by the variation estimate. Subtracting the mean of (8) gives
$$
 v_w'=2(y\tau-\overline{y\tau})-2P_*v_w-w(v_w^2+y^2-\overline{v_w^2+y^2}).
$$
Consequently $v_w\to v$ in $C^1$. To check the regularity in the limit, use the Frenet frame on the fixed period. Arclength $H^4$ convergence of the axes with positive limiting curvature implies $H^2$ convergence of the frame, $k,\kappa,y$ and $H^1$ convergence of $\tau$, by their definitions. In one dimension $H^1$ embeds in $C^0$ and is closed under multiplication. The displayed equation for $v_w'$ now bounds $v_w$ in $H^2$. Thus $p,q,g$ go to zero in $H^2$, and $M$ converges in $H^1$ to the unique symmetric trace-free map with $Mk=-\nabla k$. In (10a), $E_F,t$ converge in $L^2$. The trace and the vector $E_G Jk$ determine $E_G$ with bounded inverse coefficients since $\kappa$ stays positive, so $E_G$ converges in $L^2$ as well. It follows that the constant-free $A$ converges to (10) in distributions. Indeed $y t'$ can be tested by integrating by parts once, since $y$ converges in $C^1$.

The subspace in (9) has a basis candidate with a regular limit. Retain 1 and use
$$
 \frac{U_0-P_*^2}{w},\qquad
 \frac{V_0-P_* U_0-2bP_*+P_*^3}{w^2}.
$$
The first tends to $4y\tau$, which differs from $2v'$ by a constant. The second is exactly
$$
   2\frac{b-P_*^2}{w}\,v_w+4v_w y\tau+2yy'+P_*(3y^2-v_w^2).
$$
Here $(b-P_*^2)/w=w\overline{v_w^2+y^2}-2\overline{y\tau}$ tends to $-2\overline{y\tau}$ of the reference curve. The limit is $(v^2+y^2)'$. By the independence assumption, the limiting Gram matrix of the three basis functions is invertible. Test (9) in the regularized basis against the three fixed limiting basis functions, which are smooth on the analytic reference curve. The resulting matrices converge to that Gram matrix, and the right hand sides converge by distributional convergence of $A$. Thus the three coefficients converge. This step permits arbitrary divergence of $h_{FF},\omega_F,\omega_G$ in the original basis. It follows that $2(y\mathcal E')'$ is in the span of $1,v',(v^2+y^2)'$. Its mean kills the constant term and one periodic integration gives (11). ∎

For example, an orientation-reversing Euclidean isometry taking $\gamma(s)$ to $\gamma(-s)$ makes $y,\mathcal E,v$ even and $\tau$ odd. Formula (11) would make the odd function $y\mathcal E'$ even. Whenever $\mathcal E$ is nonconstant and the stated independence holds, such an axis has a neighbourhood with $h_F>0$ for all level-3 solutions. Another sufficient test at $\overline{y\tau}=0$ is that $v$ is nonconstant, $y=Y(v)$ smoothly, $v^2+Y(v)^2$ is strictly convex, and $\mathcal E$ is nonconstant. The proof is the two-extrema argument below, since both $\kappa'$ and $\tau$ vanish at extrema of $v$.

**Rank loss and a bounded sextupole.** If the harmonic part of $q_3$ is uniformly bounded, (11) remains necessary even without the independence assumption. In particular every noncircular closed planar axis of positive curvature has an $H^4$ neighbourhood with $h_F>0$ for solutions of levels 2 and 3 with any prescribed bound on the sextupole. The neighbouring axes may be nonplanar.

Indeed (3) bounds the trace part of $q_3$ uniformly. The actual $W_1$ is bounded in $H^{-1}$ as a fibre-linear form in the Frenet frame. To see this, $F_2$ is bounded in $L^2$, hence $\dot F_2$ in $H^{-1}$ (the frame rotation term has bounded $\tau$). The remaining terms in $G_2$ are bounded in $L^2$ by (4) and the bound on $q_3$. Formula (5) then gives the bound on $W_1$ since $k,g$ are bounded in $H^2$. Identify $W_1$ with its coefficient vector. The target in (6) gives
$$
       \langle W_1,Jk\rangle=8w^2\omega_G,\qquad
       \langle W_1,yk\rangle=8w(\omega_F+p\omega_G).
$$
Pairing around the loop against the uniformly $H^1$ test sections $Jk,yk$ therefore bounds $w^2\omega_G$ and $w(\omega_F+P_*\omega_G)$. These are the coefficients of the second and first regularized nonconstant basis functions, respectively. The mean of (9) bounds the remaining constant coefficient. A convergent subsequence now gives (11), regardless of the limiting rank.

For a planar reference curve, $\tau=0$, $v=0$ and (11) says $y\mathcal E'=C_0+C_2 y^2$. At the maximum and minimum of nonconstant $y$, both $\kappa'$ and $\mathcal E'$ vanish. The two evaluations give $C_0=C_2=0$. But $\mathcal E=(\kappa'/\kappa)^2+\kappa^2/4$ takes different values at these same extrema, contradicting constancy. This proves the neighbourhood assertion by (12).

## 3. Spherical reference curves

Let $n=k/\kappa$, $t=Jn$, and let the radius vector from the sphere centre be $r$. It is normal to the axis with $\nabla r=0$, and $\langle r,k\rangle=-1$. Thus there is a single-valued periodic angle $-\pi/2<\phi<\pi/2$ such that
$$
     r=R(-\cos\phi\,n+\sin\phi\,t),\qquad
     \kappa^{-1}=R\cos\phi,\quad \tau=\phi',\quad d=R^{-1}\tan\phi.
$$
The torsion formula follows by parallel differentiation. In particular $y\tau=R^2\cos^2\phi\,\phi'$ is exact around the loop. By (12) every spherical axis itself has $b>0$. For a neighbourhood result the positive lower bound in (12) degenerates as $w\to0$.

Suppose the curve is noncircular. Then $\phi$ is nonconstant, since constant $\phi$ gives zero torsion and constant curvature. The primitive $v$ above is a function of $\phi$, with $dv/d\phi=2y>0$. Consequently $y$ is a function of $v$. The decisive convexity is
$$
             \frac{dy}{dv}=-\tan\phi,\qquad
             \frac{d^2}{dv^2}(v^2+y^2)=\sec^2\phi>0.                            \tag{13}
$$
In particular $1,v',(v^2+y^2)'$ are independent. Indeed taking the mean of a relation kills its constant coefficient, and integrating would make a linear combination of $v$ and the strictly convex function $v^2+y(v)^2$ constant on a nontrivial interval.

In these variables $\mathcal E=\sec^2\phi\,((\phi')^2+1/(4R^2))$, which is (1). Its derivative vanishes at extrema of $\phi$. If (11) holds, write $y\mathcal E'=C_0+C_1 v+C_2(v^2+y^2)=f(v)$. This function vanishes at both ends of the range of $v$. If $C_2\ne0$, strict convexity or concavity makes it have a strict fixed sign throughout the interior. That contradicts $\int f(v)/y\,ds=\int\mathcal E'\,ds=0$. If $C_2=0$, both zeros force $f=0$. Hence $\mathcal E$ must be constant. Consequently every spherical reference curve with nonconstant (1) has the claimed neighbourhood, since its failure would give the sequence just excluded. For a nonconstant $d$ of one sign, its extreme values have different squares, and (1) takes different values there. ∎

## 4. Embeddedness excludes the exceptional energy

In fact **every noncircular closed embedded spherical reference curve has the neighbourhood in the sign theorem**. The extra point is that a noncircular periodic solution with constant $\mathcal E$ would cross itself within a single lobe of its geodesic curvature.

Scale the sphere to unit radius and write $x$ for its radius vector, $T=x'$, and $e=x\times T$. Then $T'=-x+d e$, $e'=-dT$. Denote the constant in (1) by $E$. A nonconstant periodic $d$ satisfies
$$
 4(d')^2=(1+d^2)(a^2-d^2),\qquad a=\sqrt{4E-1}>0,\qquad
 d''=(E-\tfrac12)d-\tfrac12 d^3.                                             \tag{14}
$$
The second equation follows by differentiation and continuity. Both extrema of $d$ are roots of the first right hand side, so they are $-a,a$. The ambient vector
$$
 V=d x+d'T+(E+\tfrac12-\tfrac12 d^2)e
$$
is constant by (14) and the frame equations. Evaluation at $d=0$ gives $J_0=|V|=\sqrt{E(E+2)}$. Use $V/J_0$ as polar axis. The height of $x$ is $d/J_0$. On one complete positive lobe set $d=a\sin u$, $0\le u\le\pi$. Then $ds=2\,du/v$ with $v=\sqrt{1+a^2\sin^2u}$, using (14) on both halves. Points at $u$ and $\pi-u$ have the same height.

Away from a pole, the azimuth $\theta$ has derivative
$$
 \theta'=\frac{(V/J_0)\cdot(x\times T)}{1-(d/J_0)^2}
       =J_0\,\frac{E+1/2-d^2/2}{J_0^2-d^2}.
$$
If $E\ne1$, there is no pole since $J_0^2-a^2=(1-E)^2$. The azimuth increment $\alpha$ over the lobe satisfies
$$
 \alpha-2\pi\,{\bf1}_{E<1}
 =2\int_0^{\pi/2}
       \left(\frac{J_0(2+v)}{v(1+E+v)}-1\right)du>0.                         \tag{15}
$$
For the equality, the increment before subtraction is $2J_0\int (1+(1-E^2)/(J_0^2-d^2))\,du/v$, on the same quarter-period. Subtract $2\int (1+J_0(1-E)/(J_0^2-d^2))\,du$, which equals $2\pi{\bf1}_{E<1}$ by the substitution $\tan u$. Cancellation uses $J_0^2-d^2=(1+E)^2-v^2$.

For strict positivity let $z=\sqrt{(1+4E)/2}>1$, the root mean square of $v$ in $du$ on $[0,\pi/2]$. The function $f(v)=(1+2/v)/(1+E+v)$ is decreasing and convex, as a product of two positive decreasing convex functions. Thus the mean of $J_0 f(v)$ is at least $J_0 f(z)>1$. For the last inequality both sides are positive, and substitution of $z^2=2E+1/2$ gives
$$
 J_0^2(z+2)^2-z^2(1+E+z)^2=(z-1)(6z^2+14z+7)/4 .
$$
This proves (15).

For $E<1$, the azimuth difference of the equal-height pair has endpoint values $\alpha>2\pi$ and zero as $u$ moves from 0 to $\pi/2$. It takes the value $2\pi$ at an interior pair. For $E>1$, the difference starts at $\alpha>0$ and is negative near the midpoint because $E+1/2-a^2/2=1-E<0$. It takes the value zero at an interior pair.

When $E=1$ the lobe passes through the pole at its midpoint. The regular azimuth derivative simplifies to $J_0/2$. Its integral over the two open halves is $\alpha_{\rm reg}=2J_0\int_0^{\pi/2}du/v>\pi$, by the same convexity estimate (at $E=1$, $f(v)=1/v$). The unit-speed curve passes through the pole with nonzero horizontal tangent, so the limiting meridians on the two sides differ by $\pi$. A continuous lift of the azimuth difference of symmetric pairs is therefore $\pi$ plus the integral of the regular derivative between the two points. Its endpoint values are $\pi+\alpha_{\rm reg}>2\pi$ and $\pi$. Again an interior pair has the same azimuth. In all three cases the two distinct parameters give the same point on the sphere. A positive lobe is shorter than the closed period since $d$ also takes negative values. This contradicts embeddedness and completes the theorem. ∎

**The open class includes axes allowing ellipticity at level 2.** For an explicit example start with a convex planar curve with radius of curvature $u(\theta)=1+\tfrac12\cos 2\theta$ in turning angle. It closes because $\int_0^{2\pi}u(\theta)(\cos\theta,\sin\theta)\,d\theta=0$, and its strictly monotone tangent angle makes it embedded (each linear height has a unique maximum and minimum). Under a vertical variation of height $f(s)$, the first variation of $\tau$ is $(f''/\kappa)'+\kappa f'$, by the torsion determinant. Speed and curvature are unchanged to first order. Consequently
$$
 \delta\int y\tau\,ds=\int C f'\,ds,\qquad
 C=y\kappa+(y'/\kappa)'=u+(2u^2u')' .
$$
Here primes are arclength derivatives. At the extrema of $u$, $C=u+2u_{\theta\theta}$ takes distinct values. Take the periodic analytic $f$ with $f'=C-\bar C$ to make the variation strictly positive. Lift this fixed planar curve horizontally parametrized by $\eta$ to the spherical graph $(\eta,\sqrt{R^2-|\eta|^2}-R)$ for large $R$. It is noncircular and converges smoothly to the planar curve. The derivative of $\int y\tau\,ds$ under the same vertical variation is still positive by continuity of the torsion determinant on regular positive-curvature curves. The spherical graph has $\int y\tau\,ds=0$, so arbitrarily small vertical perturbations in its sign-theorem neighbourhood have $\int y\tau\,ds\ne0$. Length normalization preserves nonvanishing. Known result 3 allows elliptic level-2 data on such axes. Level 3 excludes them here without a multipole bound.

## 5. Constant curvature and the trace identity

**If the curvature and the norm of the quadrupole $M$ are constant on a closed level-3 axis, the axis is a circle and $h_F>0$.** The obstruction in this case reduces to the strictly positive scalar $\kappa^2+2m^2$, where $M^2=m^2\operatorname{Id}$.

Here is a trace formula also useful when $m$ varies. Throughout this section $\kappa=r>0$ is constant and $q=\omega_0/r^2\ne0$. In the Frenet normal frame $e_1=k/r$, $e_2=Je_1$, put $n=q-\tau$. Then $Me_1=p e_1+n e_2$, $m^2=p^2+n^2$. Write $S,A$ for the symmetric matrices of $F_2,G_2$ in the convention $F_2=\langle S\xi,\xi\rangle$. Equations (3)–(6) give
$$
\begin{aligned}
 S&=3k\otimes k+\nabla M+m^2\operatorname{Id},\qquad T_2:=\operatorname{tr} A=7r^2p+4(m^2)',\\
 A e_2&=S(-q e_1+p e_2)
       +r^2q\big((2\omega_F-1+2\omega_G p)e_1+2\omega_Gq e_2\big),\\
 \operatorname{tr}(MA)&=pT_2+2\langle M e_2,A e_2\rangle .
\end{aligned}                                                                  \tag{16}
$$
Indeed half the fibre Laplacian of $G_2$ is $(\operatorname{tr}S)'+2\operatorname{tr}(MS)+4\langle k,\nabla k\rangle+\partial_k\Delta_v q_3$. The vector equation in (16) is $S_1=0$ from (5). Taking half the fibre Laplacian of $R_2$ in (6) now gives the scalar equation
$$
\begin{aligned}
0={}&T_2'+2\operatorname{tr}(MA)+b(r^2-2m^2)
       -2\langle g,Mk\rangle-|g|^2\\
   &-2h_{FF}r^2-4b\omega_G r^2p-2\omega_F |g|^2 . 
\end{aligned}                                                                  \tag{17}
$$
Here $4\langle k,\nabla g\rangle+\partial_g\Delta_v q_3=4br^2-2\langle g,Mk\rangle-|g|^2$ by level 2. Equations (16)–(17) require only first derivatives of $M$ in the area equation and the second derivative of $m^2$ in the scalar equation.

*Proof of rigidity.* Suppose $m$ is constant and the pair $(p,n)$ is nonconstant. Then $m>0$, and (8) becomes $p'=b+q^2-m^2+n^2-2qn$. If $n$ never vanishes, it is a smooth single-valued function of $p$ on the range of $p$, by $p^2+n^2=m^2$. A scalar autonomous first-order equation with smooth right hand side cannot have a nonconstant periodic solution, by uniqueness at an extremum. Thus $n=0$ somewhere, where $p'=0$ by constant $m$. It follows that $b=m^2-q^2$. Differentiating the circle relation gives $(p+in)'=i(2q-n)(p+in)$, first where $n\ne0$ and then everywhere. In the normal connection this says $\nabla M=\rho JM$ with $\rho=4q-3n$, since the Frenet frame contributes $2\tau$ to the phase speed of $M$.

Divide (17) by $2r^2$, substitute (16), and take the part even in $p$ on $p^2+n^2=m^2$. This is legitimate because the polynomial before taking the even part vanishes on a nonconstant arc of that circle, hence on all of it. Up to an additive constant the result is
$$
 \left(\omega_F-2+\frac{2m^2}{r^2}\right)n^2
       +4q\left(\omega_F-4-\frac{2m^2}{r^2}\right)n=0
       \quad\pmod{\text{constants}}.                                           \tag{18}
$$
For detail, in $\langle Me_2,S(-q e_1+p e_2)\rangle$ the three summands of $S$ contribute $-3r^2nq$, $\rho m^2q$, and $-m^2(nq+p^2)$, respectively. In (17) use $T_2'=7r^2(n^2-2qn)$ and $p^2=m^2-n^2$, which gives (18). The two coefficients must vanish. Eliminating $\omega_F$ gives $r^2+2m^2=0$, impossible over the reals.

Thus $p,n$ are constant and so is $\tau=q-n$. A closed curve with constant positive curvature and constant torsion has $\tau=0$. In fact $(\tau/r)T+e_2$ is a constant vector and its inner product with $\int T\,ds$ is $(\tau/r)L$. It follows that the axis is a circle and (8) gives $b=p^2+q^2>0$. ∎

**An axis-only consequence of the same trace.** A constant-curvature level-3 axis cannot have nonconstant torsion which is a finite trigonometric polynomial in arclength. In particular, a closed axis of this class with a QS germ is a circle. This criterion applies at any $W_0\ne0$, without a hypothesis on $M$.

*Proof.* Write $z=\exp(i\nu s)$ for the fundamental frequency $\nu>0$. Then $n=q-\tau$ is a Laurent polynomial with a pole at infinity, by reality and nonconstancy. Use $D_s=i\nu z\,d/dz$, which preserves bounds on pole order at infinity. Equation (8) gives $D_s p=b+q^2-2qn-p^2$. After using it to replace derivatives of $p$, the right hand side of (17) is a polynomial in $p$ over $\mathbb C(z)$. We give the leading-order argument to avoid expanding this polynomial.

In the Frenet frame $\nabla M=\dot M_{\rm fr}+2\tau JM$, where the dot with subscript differentiates the entries $p,n$ of $M$. Three contractions in (16) are
$$
 \langle Me_2,3(k\otimes k)Jg/r\rangle=-3r^2nq,\qquad
 \langle Me_2,JM Jg/r\rangle=m^2q,\qquad
 \langle Me_2,m^2Jg/r\rangle=-m^2(nq+p^2).
$$
Evaluate the polynomial first at the formal value $p=0$, *after* the derivative replacements. There $p'=O(n)$, $p''=O(n)$, $m^2=n^2$, and $T_2'=O(n^2)$. Here orders denote absolute growth on a branch at infinity. In $\langle Me_2,SJg/r\rangle$ the leading part is $-3q n^3$, from $2\tau m^2 q-m^2nq$ with $\tau=q-n$. The entry derivative term is $O(n^2)$, since $Jg/r=-q e_1$ at this evaluation. All other terms of (17) are $O(n^2)$ apart from the multiple $4$ of this contraction. As $q\ne0$, the polynomial is nonzero.

It follows that the actual $p$ is algebraic over $\mathbb C(z)$. On a branch at infinity it is meromorphic after a finite ramification. Indeed the square-free minimal polynomial defines a finite covering outside a large disk away from infinity. Taking a finite root of $1/z$ removes the permutation of its branches, and the monic polynomial root bound gives at most a pole. The Riccati equation continues to the branch by the identity theorem. There $D_s p$ has at most the pole order of $p$, so the Riccati equation forces $p$ to have a pole and $p^2\sim-2qn$. In particular $p,D_s p=O(|n|^{1/2})$ and $m^2=n^2+O(n)$.

Now $T_2,T_2'=O(n^2)$, while $\langle Me_2,\dot M_{\rm fr}\,Jg/r\rangle=O(|n|^{5/2})$. The leading part of the contraction with $S$ is
$$
 2\tau m^2q-m^2(nq+p^2)\sim -q n^3 .
$$
The $pT_2$ term in (16) and all remaining contributions to (17) are $O(|n|^{5/2})$. This contradicts (17), proving the claim. ∎

## 6. Test at the circle and scope of the obstruction

At a circle $y$ is constant, $v=0$, and $\mathcal E$ is constant. All three differentiated functions in the limit test vanish. The neighbourhood theorem for a noncircular sphere gives no lower bound on its neighbourhood size as the reference curve becomes round.

One can see precisely which equation survives. In the small-$W$ scaling of [near_circle.md](near_circle.md), let $I=\operatorname{Im}\gamma$, $B_*=a_F k_0+a_G\operatorname{Re}\gamma$. Then $w/\varepsilon^2\to k_0 I$, $P_*/\varepsilon^2\to\operatorname{Re}\gamma/k_0$. The coefficients of the first and second regularized functions in (9) tend to $I B_*$ and $k_0^2 I^2 a_G$, respectively. At order $\varepsilon$ their nonconstant parts are $4k_0^{-2}\tau_1$ and $-4k_0^{-5}\kappa_1'$ (with means removed). This follows from their displayed formulas, $v_w=O(\varepsilon)$, and $2yy'=-4\varepsilon k_0^{-5}\kappa_1'+O(\varepsilon^2)$. The order-$\varepsilon$ part of $A$ is $\kappa_1''/k_0$ by (10), since $g,b$ and their relevant jets are $O(\varepsilon^2)$ and the square $|\nabla k|^2$ starts in degree two. For a closed first variation with height $z_1$ above the circle plane, linearization of $\det(T,T',T'')/\kappa^2$ gives $\tau_1=z_1'''/k_0+k_0z_1'$. Thus the centered identity (9) gives
$$
 \kappa_1''+4a_G I^2 k_0^{-2}\kappa_1'
          =4 I B_* k_0^{-1}\tau_1,
$$
exactly the linear equation in known result 7(b). Its closed Fourier modes can have negative rescaled $h_F$. In particular the positive-root exceptional modes with $|n|\ge4$ in 7(c)–(d) survive this test. The real positivity and the second-harmonic minor from the subsequent orders in that result are additional information. A positive Gram determinant at a nonsingular reference shape cannot substitute for them at the circle.

**What remains open.** The loop identity (9) gives no general sign when $|\omega_0|$ stays away from zero and the reference data need not satisfy a special geometric condition. The planar neighbourhood argument permits a prescribed sextupole bound. Removing it would require controlling a diverging coefficient of a basis function tending to zero. The spherical result has no such bound because of the independence proved in (13). These results prove the inequality for the stated classes. They do not settle $(\mathrm N_h)$ for all germs or give an impossibility theorem for general loop identities.

**Further directions.** The trace $\Delta_v S_2$ and the last scalar $R_3(k)$ in Section 1 offer an intrinsic pair of functions to add to the loop projection. I would first try this at a noncircular planar reference with unbounded sextupole. There $(v^2+y^2)'$ is nonzero, so only one nonconstant direction in the level-3 basis is lost. At the circle both are lost, and the next derivatives of the projection would have to recover the sign of the subleading factors in known result 7. A different approach would use the elliptic $D$-parallel quadratic form $g\otimes g-h_F k\otimes k$, which is positive definite for $h_F<0$, to take traces of the level-4 equations around the entire loop. I have not obtained a constant-free sign from those traces.
