# Infinitely many matched force-free shears of the other sign

**CLAIM, internally checked.** In the units and modes of [matching.md](matching.md) take
\[
 b=1+\eta (a^2-r^2),\quad \eta>0,\quad p'=0,\quad
 f'/f=-\frac{2rb^2+r^2 b b'}{1+r^2 b^2},\quad f(0)=1 .
\]
Choose $a=a(\eta)$ by $E(a)=0$ on the branch through $a_0$. The mixed second-order matching problem with a nonzero first wave and the QS trace has infinitely many **simple** zeros $\eta_n\downarrow0$, with
\[
     \eta_n\sim \left(\frac{\ell_0}{\pi n}\right)^2,\qquad
 \ell_0=\int_0^{a_0}\frac{2\,dr}{\sqrt{(1+r^2)(a_0^2-r^2)}} .
\]
Up to a finite shift of the numbering these are all sufficiently small positive solutions, in the sense of one solution per successive oscillation as specified below. At these values the full bending equations and the one-leaf QH trace hold through order two on the disk and a collar. The simple zeros also persist after turning on a sufficiently small pressure gradient, with smallness allowed to depend on the zero. This is actual forced matching in a force-free cylinder before bending, with fixed **negative** pitch derivative, in contrast to the exclusion in [layer.md](layer.md) for increasing pitch. The result concerns Taylor coefficients in bend only.

## 1. The forced Sturm equation and an integral

Set $s=a^2-r^2$, $A=1+r^2$, $D=1+r^2 b^2$, $k=1/\sqrt\eta$. The profiles and radius are analytic in $\eta$ near zero by the ordinary equation and simple stress root. Use the regular particular mixed solution of layer.md §1 with $J_p(a)=0$. Here $J_p$ is the mixed Jacobian of the particular displacement and all known products, after tangential elimination. The known $C_p=2iZ_m-U_m'$ for that solution tends to $C$ in matching.md (7) with $C(a_0)<0$. Its series at zero is $r^3$ times an even analytic function. All these data continue analytically in the parameter on the real interval and a common small complex neighborhood. This follows from the two first-order regular solves and algebraic formulas of matching.md, including the removable powers at zero.

The unknown $v$ is $r$ times the additional radial displacement. Its trace condition is $v(a)=0$ by (21) of [location.md](location.md), including the angular correction even though the pressure is constant. By (40) of layer.md the mixed equation divided by $\eta^2$ becomes
\[
 \begin{split}
     (\mathcal L-k^2 W)v&=k^2 W g,\qquad
               \mathcal L u=-(P u')'+Q u,\\
     P&=r f^2 s^2/A,\qquad Q=f^2 s^2(4/r-4rb^2/(AD)),\\
     W&=f^2 s\left(4rb/A^2-2(1+r^2 b)b'/(A D)\right),
             \qquad g=f s C_p/W .
 \end{split}                                                       \tag{46}
\]
Here $P,W$ are positive on $(0,a)$ for small positive $\eta$. Both vanish linearly at zero, while at $a$ their orders are two and one respectively. The function $g$ is $r^2$ times an even analytic function at zero, and is analytic at $a$ with a nonzero limiting value as $\eta\to0$. Also $g_1=\mathcal Lg/W$ and $g_2=\mathcal Lg_1/W$ have the same regularity and order at zero, with uniform bounds. Indeed $\mathcal L$ takes $r^2$ times an even analytic function to $O(r^3)$ by cancellation in its leading Euler row, and to $O(a-r)$ at the other end on analytic data.

Let $w$ solve the homogeneous equation $(\mathcal L-k^2W)w=0$ with $w/r^2\to1$ at the axis. Let $w_a$ be the regular homogeneous solution at $a$ with $w_a(a)=1$. At $a$ the equation has indicial roots $0,-1$, so this normalization determines $w_a$ uniquely. The inhomogeneous solution shot from $a$ with value zero also exists uniquely and is analytic, since the right side vanishes at $a$. Smoothness suffices for uniqueness by the flatness argument of matching.md. A second homogeneous solution near $a$ is $w_a\int (P w_a^2)^{-1}dr$, of size $O((a-r)^{-1})$ with derivative $O((a-r)^{-2})$. Write
\[
      B_*=\lim_{r\to a}P w',\qquad I_j=\int_0^a w W g_j\,dr
            \quad(g_0=g).
\]
The condition for matching from $a$ to a regular axis is precisely $I_0=0$. In fact the Wronskian against $w$ of the solution from $a$ vanishes at that endpoint by its zero value, and the Wronskian for a regular particular solution from the axis vanishes at zero. Subtracting at an interior point gives, up to sign, $k^2 I_0$. This is the sole missing scalar. The integral converges even for the irregular behavior of $w$. Applying the Lagrange identity twice gives
\[
                k^2 I_0=-B_*\big(g(a)+k^{-2}g_1(a)\big)
                                      + k^{-2} I_2 .             \tag{47}
\]
In particular the zero trace makes the singular endpoint amplitude relevant. Dividing by $W$ in the definitions of the smooth $g_j$ is what lets the integral error in (47) be smaller than the main oscillation.

## 2. Endpoint estimates with uniform control

Use the normalized Liouville coordinate and amplitude
\[
     x=\frac1\ell\int_0^r\sqrt{W/P}\,dr,\quad
     \ell=\int_0^a\sqrt{W/P}\,dr,\quad
     S=(P W)^{1/4},\qquad Z=S w,\quad Z_a=S w_a .
\]
The length is analytic near $\eta=0$ with the stated value $\ell_0$. For example substitute $r=a\sin u$ in the integral. This removes the endpoint square root and gives a nonvanishing analytic derivative of $x$ in $u$, with analytic inverse up to both ends. Near zero $r$ is odd in $x$ with nonzero linear coefficient. At the right end $a-r$ is even in $1-x$ with a positive quadratic leading term. The transformed solutions satisfy
\[
        -Z_{xx}+\mathcal U Z=K^2 Z,\quad K=k\ell,\quad
        \mathcal U=\ell^2 Q/W+S_{xx}/S
                =\frac{15}{4 x^2}+\frac{3}{4(1-x)^2}+U_b(x,\eta).
                                                                    \tag{48}
\]
The remainder $U_b$ is uniformly bounded and analytic on a neighborhood of the closed interval for small complex $\eta$. Indeed $S$ has leading powers $x^{1/2}$ and $(1-x)^{3/2}$ times nonvanishing even analytic functions at the respective ends. The term $\ell^2 Q/W$ has leading $4/x^2$ at zero and vanishes at 1. The powers for the regular $Z,Z_a$ are $5/2,3/2$ at their own endpoints, with analytic nonzero leading coefficients. Parameter derivatives of the bounded remainder are bounded on a smaller neighborhood.

For real $k\to\infty$ at $x=1/2$ let
\[
 R_l=\sqrt{Z^2+(Z_x/K)^2},\qquad
 R_r=\sqrt{Z_a^2+(Z_{a,x}/K)^2}.
\]
The estimates needed below are
\[
 R_l\asymp k^{-5/2},\qquad R_r\asymp k^{-3/2},\qquad
 |I_2|=O(k^{-5/2}).                                             \tag{49}
\]
Their first real $k$ derivatives are bounded by the corresponding upper bounds. Here is a proof to include the behavior at both singular endpoints.

Work first with $k$ in a complex disk of fixed radius 1 about a large real $k_0$, so $K/k_0$ stays bounded away from zero and infinity and $|\operatorname{Im}K|$ is bounded. Let $d$ be the distance to the endpoint under consideration and $p$ its regular power $5/2$ or $3/2$. On $0<d\le c/k_0$, with a small fixed $c$, the regular solution is $d^p$ times its leading coefficient times $h$, with $|h-1|<1/2$ and $|d h'|\le C$. Indeed
\[
       (d^{2p}h')'=d^{2p}\big(\mathcal U-p(p-1)/d^2-K^2\big)h .
\]
The right coefficient in parentheses is bounded by $C k_0^2$ there. Integrating twice from zero bounds the integral operator on $h$ by $C' c^2$ and proves the estimates. Thus the norm of $(Z,Z_x/K)$ at its first endpoint cutoff is comparable to $k_0^{-5/2}$, and that of the other regular solution at its own cutoff is comparable to $k_0^{-3/2}$.

On $[c/k_0,1-c/k_0]$ the free system for that two-vector has propagator bounded in both directions by a constant since the imaginary part of $K$ is bounded. The integral of $|\mathcal U/K|$ is bounded independently of $k_0$. Variation of constants and Gronwall in either direction propagate both upper and lower bounds in these norms. This proves the first two comparisons on the real axis, with complex upper bounds for the components. Near the opposite end of the left solution use the regular $Z_a$ and $Z_a\int_{1-c/k_0}^x Z_a^{-2}dy$ as a basis, valid by the preceding $h$ estimate. Their Wronskian is one. With $d=1-x$ this gives
\[
            |Z|\le C k_0^{-5/2}\big[(k_0 d)^{3/2}
                                           +(k_0 d)^{-1/2}\big].
\]
For instance the two coefficients from the data at the cutoff are $O(k_0^{-1})$ and $O(k_0^{-3})$, respectively. Since $W dr=\ell S^2 dx$, the integral in $I_2$ is $\ell\int Z S g_2\,dx$. These estimates prove the third upper bound with a locally uniform integrable majorant, also for complex $k$. The analytic regular solutions on interior subintervals and this integral are holomorphic in those disks by ordinary parameter dependence and the endpoint constructions. Cauchy estimates give the derivative bounds for the components and integral. The derivative assertions for $R_l,R_r$ on the real axis follow by taking norms there.

## 3. Phase, transversality and conclusion

For real $k$ write the left two-vector as $R(\sin\theta,\cos\theta)$ and the right one using the derivative in $1-x$ as $R(\sin\phi,\cos\phi)$. Start the angles at zero at their respective endpoints and lift continuously to the midpoint. Put $\Phi=\theta(1/2)+\phi(1/2)$. Then
\[
     B_*=(Z_a Z_x-Z_{a,x}Z)/\ell
                             = k R_l R_r\sin\Phi .              \tag{50}
\]
Indeed the Wronskian in $r$ with coefficient $P$ is that in $x$ divided by $\ell$, and $P w w_a'$ vanishes at $a$. The phase satisfies
\[
               \Phi=K+O(1),\qquad \partial_k\Phi\ge c_1>0       \tag{51}
\]
for large $k$. To prove the first relation, at the two cutoffs the angles are bounded because the regular solutions there keep their sign from the endpoints. Then use $\theta_x=K-(\mathcal U/K)\sin^2\theta$ and its reflected version with the integral bound from §2.

For the derivative use the Wronskian between $Z$ and its $k$ derivative. At the midpoint this gives
\[
 \partial_k\theta=
 \frac{\int_0^{1/2}(2K K'-\partial_k\mathcal U)Z^2\,dx}{K R_l^2}
 +\frac{K'}{K}\sin\theta\cos\theta .
\]
The endpoint term vanishes by the regular expansion, $K'=\ell_0+O(k^{-2})$, and $\partial_k\mathcal U=O(k^{-3})$ by (48). On $[1/4,1/2]$ the amplitude is comparable to $R_l$, while $K/2\le\theta_x\le2K$. Thus the integral of $Z^2$ there is bounded below by a positive constant times $R_l^2$, by integration over complete half-periods. Apply the same argument from the right for $\phi$. This proves (51).

Divide (47) by $-k R_l R_r(g(a)+k^{-2}g_1(a))$. The denominator has magnitude comparable to $k^{-3}$ and bounded logarithmic derivative by (49). The result is
\[
                     \sin\Phi+O_{C^1}(k^{-3/2}) .
\]
It has exactly one simple zero for each sufficiently large integer $n$ in $|\Phi-n\pi|<\pi/4$, by (51), the endpoint signs and the derivative estimate. There are no other sufficiently large zeros. Equations (50)–(51) now give the stated asymptotic for $\eta_n=k_n^{-2}$. The Wronskian match is simple also in $\eta$ by the chain rule at each finite $k_n$. By §1 this gives the regular mixed solution satisfying (42) of layer.md through an exterior collar. Use the nonzero noncrossing responses in matching.md §5 to solve all other rows. The transform and marking there hold with the sign of the shear reversed, so $d\iota/d\psi=-2\eta_n/(\delta f(a))$.

For persistence at fixed large $n$, allow $p'=-\sigma r$ and solve for $f$ by the pressure equation with the same normal value, still taking the continued stress root. Keep the particular mixed displacement with $J_p(a)=0$. The trace sets $v(a)=0$ for all parameters, and the degree-zero crossing equation holds identically because $\mathcal R(a)=0$. The indicial ratio is near zero, so all rows of degree at least one at the crossing are uniformly invertible locally in the parameters. The smooth crossing solution with this value and the Wronskian match thus depend analytically on $\eta,\sigma$, also at $\sigma=0$. The regular axis solve is analytic as before. The simple zero therefore continues to $\eta=\eta_n(\sigma)$ for all sufficiently small $|\sigma|$. For $\sigma>0$ the pressure derivative is strictly negative at every positive radius and the shear remains negative. This perturbation does not impose the original specific relation between pressure and pitch in (14).

The pressure-free trace was essential to selecting the homogeneous constant at the crossing. No continuation proof for a nonlinear bent equilibrium follows from the simple zeros here.
