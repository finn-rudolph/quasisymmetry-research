# Uniqueness of the travelling-wave disk, including the smooth case

**X312 • CLAIM, internally checked.** A converse to [waves.md](waves.md). For a nonconstant periodic wave the higher coefficients of a pure-strength solution are forced up to changes of disk coordinates. The proof uses one energy identity to determine the current at every successive order. A further argument for smooth disks uses periodicity on an interval that shrinks to zero. It also removes a possible smooth flat fluctuation of the angular covector. It does not impose spatial closure.

## Scope

Use the disk of [12](../../lean-pressure/statements/RankOneDisk.md) in the L case. Drop the strictness and regularity conditions on the critical level and require $H=H(x_d)$, with $H''(0)=1$. Keep the field, force, volume, flux and pairing equations, the smooth profiles in $H$, and the fixed longitudinal period $L_0$. An immersion with fixed Euclidean monodromy is allowed. Assume the central curve is one of the nonconstant travelling waves of [§3](waves.md#3-seed-data-and-exact-return-criteria) with periodic tilt. Use $B$ for the normalized field, $Z=\partial_l$ for the action generator in length units. Assume $\nabla H=B\times Z$, $[B,Z]=0$, $|B|=1+x_d$, $B\cdot Z=a(H)$ and $p=p_d(H)$, as in 12. The two versions are as follows.

* For formal power series in the disk variables take all equations coefficientwise, with smooth longitudinal coefficients. This applies when the pure-strength reconstruction passes **all** the curl and primitive conditions. Indeed the reconstructed position then satisfies the volume, radial, norm and two remaining covector equations formally. A flat term has zero Taylor series.
* For smooth fields require the actual equations near the line. In this case $H$ is a function of $x_d$ in the neighborhood. **Having its Taylor series** is insufficient for this version. We allow the actual multiplier $\rho$ of 12.

With the central curve, period and initial placement fixed, there is just the [constructed solution](waves.md#4-a-unit-shell-on-the-cover-of-an-arbitrary-such-wave) in canonical coordinates defined below. The pressure has its usual additive freedom. The second area coordinate can be sheared by a function of strength, with a corresponding choice of longitude for the radial gauge. Thus arbitrarily divergent coordinate changes are compatible with the formal assertion. In canonical coordinates even the smooth solution is analytic. In particular it has a local Euclidean screw symmetry. The proof uses an entire line of critical points. No transverse analyticity follows for a strictly nested filling.

## 1. Commuting coordinates and the energy

Write $\beta=1+x_d$, $T=B/\beta$. Define a transverse coordinate $u$ by
$$
          u(0)=0,\qquad du=d\log\beta+dp/\beta^2.
$$
This has derivative one at the center in $x_d$. The unit field has $\nabla_T T=\nabla u$, $\operatorname{div}T=0$, $Tu=0$. Let
$$
 W=T\times\nabla u=k\mathbf L,\qquad
 2I=T\cdot\operatorname{curl} T .
$$
Here $k=|\nabla u|>0$ and $\mathbf N,\mathbf L$ are the Frenet normal and binormal for $T$. Since $[T,\operatorname{curl}T]=0$ and $\operatorname{curl}T=W+2I T$, one has $TI=0$ and $[T,W]=0$. For the first conclusion one can dot the bracket with $T$, using $W\cdot\nabla u=0$.

Start on the normal trajectory through a marked point with velocity $\nabla u/k^2$ in $u$, then use $(s,z)$ for the times of $T,W$. The position $X$ satisfies
$$
 X_s=T,\qquad X_z=k\mathbf L,\qquad
 X_u=\alpha T+k^{-1}\mathbf N+k h\mathbf L .
$$
This is also a formal change of variables. Normal and $W$ flows use formal times, and the flow along $T$ uses the ordinary differential equations of the successive transverse variations over any fixed finite range of $s$. We take enough range for a whole period and some overlap. At $s=z=0$, $\alpha=h=0$ for all $u$. Put $D=\partial_s$, $w=k^2$, $x=D\log k$, $y=\tau-I$, $r=x^2+y^2$, $E=r+w/4$.

Here are [C3 steps 1–2](../C3/theorem_closed_line_symmetric.md) in our notation. The normal variation gives $D\alpha=1$ and $T^\flat=ds+\alpha\,du$ gives $\alpha_z=-2I$. The binormal flow gives
$$
 w_z=-2w(Dy+2x\tau),\qquad \tau_z=D(Dx+x^2-\tau^2+w/2).
$$
Indeed $T_z=-k\tau\mathbf N+kx\mathbf L$, $\mathbf L\cdot\mathbf N_z=Dx+x^2-\tau^2$. Differentiating $X_s\cdot X_z=0$ and $|X_z|^2=w$ in $u$ gives
$$
 Dh=-2y/w,\qquad h_z=1-2Dx/w-2\tau Dh .
$$
In the second comparison $k_u/k=1+\alpha x+(-Dx+x^2-\tau^2)/w-(D\tau+2\tau x)h-2\tau Dh$ from the $s$ frame. Its counterpart from $X_z$ is $\alpha x+(Dx+x^2-\tau^2)/w+(k_z/k)h+h_z$. Compatibility $D h_z=(Dh)_z$ gives
$$
        DE=I_z/2,\qquad DI=0.                                   \tag{1}
$$
This is the energy behind the degree-two curl, now at every center. We use $z$ only for the binormal time here.

For the longitudinal period,
$$
 Z=t(u)T-m(u)W,\qquad t=a(H)/\beta,\qquad m=H_u/\beta .
$$
Indeed $T\times W=-\nabla u$. Also $t(0)=1$, $m(0)=0$, $m'(0)=1$. With $S=L_0t$, $M=L_0m$ and the fixed rigid motion $S_0$ this gives
$$
             X(s+S,z-M,u)=S_0 X(s,z,u).                          \tag{2}
$$
Intrinsic scalar quantities satisfy the same relation with identity on the right. All formulas to this point use only the equations on the disk.

## 2. Short formal proof

In formal series (2) forces $I$ independent of $z$. In fact $I(z-M,u)=I(z,u)$, and after dividing the difference by $M$ the factor on $I_z$ has constant term $-1$ and subsequent terms divisible by $u$. Equivalently compare successive $u$ coefficients. Thus $DE=0$. At $z=0$, $\alpha=s$ and $Dh=-2(\tau-I)/w$, $h(0,0,u)=0$. Suppose $X(s,0,u)$ is known through order $j$ in $u$, starting with the given curve. Then $k,x,\tau$ are known through that order. In
$$
         D\big[x^2+\tau^2+w/4\big]=2I D\tau
$$
the factor $D\tau$ at the initial curve is nonzero at some fixed $s$ by (4) of [waves.md](waves.md) and $c\ne0$. So this equation determines $I$ through order $j$. It determines $h$ there by one integral. Now $X_u$ gives the next coefficient of $X(s,0,u)$. This proves uniqueness by induction. All $z$ derivatives follow from $X_z=X_s\times X_{ss}$. Equation (2) determines $S,M$ uniquely near $(L_0,0)$ by independence of $X_s,X_z$ at the returning point, using two components. Section 4 below then recovers the original field and profiles.

No monodromy classification or smooth uniqueness for the binormal flow is needed for this part. In particular [the three finite profile pivots](waves.md#5-checks-against-the-finite-equations) reflect the **same** nonzero $D\tau$ after the coordinate change.

## 3. Smooth uniqueness even with a flat fluctuation

Equation (2) permits functions of $z$ with very short period $|M|$. To eliminate them, first obtain a bound on the second derivative in $z$ involving only the first derivatives and the slope of (1). This works near any point of the central curve with $x\ne0$. Take that point as $s=0$.

### A closed differential estimate

Use $a_0=I_z/2$, $b_0=E_z$, $p_0=(a_0)_z$. In particular $Da_0=Dp_0=0$ and $Db_0=p_0$. Where $r>0$ put $\sigma=a_0/(2r)$ and define $\lambda$ by
$$
 Dx=-w/4+\lambda y+\sigma x,\qquad Dy=-\lambda x+\sigma y .
$$
This uses exactly (1). Write $g=\lambda-2\tau$. The two flow equations and the derivative of $E$ give
$$
 \begin{aligned}
 b_0&=2D(\lambda r-2E y)-2I a_0,\\
 D\lambda&=\frac{b_0}{2r}-2\lambda x-\frac{(g+I) a_0}{r}
                   +\frac{2E\sigma y}{r}=F,\\
 w_z&=2w(gx-\sigma y),\quad x_z=D(gx-\sigma y),\quad
 y_z=D(gy+\sigma x)-a_0 .                                       \tag{3}
 \end{aligned}
$$
For example expand $E_z$ using the two flow equations and subtract $2D(yDx-xDy-2Ey+w y/4)-2Ia_0$. The difference is $2(2y-I)(DE-a_0)$. These identities are checked on unrestricted jets in [pure.py](pure.py), [output](pure.txt).

Thus all $s$ derivatives of $(w,x,y,I,\lambda,a_0,b_0,p_0)$ are functions of this list alone. The $z$ derivatives of the first five entries are also functions of the list. For the last of these use
$$
 r\lambda_z=
    y(D x_z+w_z/4)-xD y_z
    -\lambda(y y_z+x x_z)-\sigma(y x_z-x y_z).
$$
This follows by commuting the derivatives of $x,y$. Consequently $D\lambda_z=\partial_z F$ determines $(b_0)_z=E_{zz}$ as a smooth function of the list, with coefficient $1/(2r)$ on the right. No $(p_0)_z$ occurs. This function vanishes when $a_0=b_0=p_0=0$. Indeed on this substitution $Dg=0$ and the $z$ derivatives of the first five entries are just $gD$ of the same entries. All the remaining terms cancel in the commutation, leaving $(b_0)_z/(2r)=0$.

Choose two distinct fixed $s$ in a small interval on which $r$ stays positive. By smoothness and compactness
$$
             |E_{zz}|\le C(|a_0|+|b_0|+|p_0|)
$$
there for all small $u,z$. Writing $E=B_0(z,u)+s a_0(z,u)$ and using the two points gives a uniform bound
$$
 |(B_0)_{zz}|+|(a_0)_{zz}|
 \le C_1\big(|a_0|+|(B_0)_z|+|(a_0)_z|\big).                    \tag{4}
$$
The constant term $B_0$ here is a scalar energy, independent of the notation for the field.

### Use the whole short period

At fixed $u\ne0$ take any interval in the chart of length $\delta=|M|$. On a smaller neighborhood every point belongs to such an interval, with the overlap in (2) available. There $I$ and $a_0$ are periodic, $a_0$ has zero mean and
$$
          B_0(z+M,u)=B_0(z,u)+S\,a_0(z,u).
$$
These relations follow at once from (1)–(2) and the affine dependence on $s$, which holds across the entire longitudinal range without dividing by $r$. Write $H_0$ for the supremum of the sum on the right of (4), without $C_1$. The zero means of $(a_0)_z,a_0$ bound their suprema successively by $C_1\delta H_0,C_1\delta^2 H_0$. The mean of $(B_0)_z$ is therefore bounded by $|S|C_1\delta H_0$ and its oscillation by $C_1\delta H_0$. As $S$ stays bounded, $H_0\le C_2\delta H_0$, forcing $H_0=0$ for all short enough periods. By continuity this includes $u=0$. We have shown
$$
                    I=I(u),\qquad E=E(u).
$$
In particular $\mathcal L_Z T^\flat=0$ by the averaging proof of [waves §1](waves.md#1-two-profiles-at-a-quadratic-critical-point). In the original disk $(\partial_l\rho)dH=0$ now implies $\rho=0$ by the zero mean and continuity.

### The remaining evolution is the analytic one

By (3), $D(w\lambda)=Dg=0$ and the first five entries evolve by $gD$ in $z$. Thus $c=w\lambda$, $A=-g/2$ are functions of $u$ only, and the travelling equations [waves (4)](waves.md#3-seed-data-and-exact-return-criteria) hold with $v=2(A-I)$ and $U=E-v^2/4$. They hold throughout the finite $s$ interval even where $r=0$. Indeed start on the patch with $x\ne0$ and extend at fixed $u,z$. At any boundary where $r=0$, the equation already obtained gives $Dx=-w/4\ne0$ there. Thus on the other side $r>0$ and the same equations apply. The limit of $D^2 y=-\lambda Dx$ at the zero fixes the same $c$, hence the same $A$. This extension cannot stop at an accumulation point, since at a first such endpoint the same nonzero $Dx$ would hold.

On $z=0$, $X_u=sT+\mathbf N/k+k h\mathbf L$ with $Dh=-2y/w$ and $h(0,0,u)=0$. This is precisely [the moving frame equation](waves.md#moving-the-frame). The four parameters must obey (8) there. Indeed the formula for $\tau_u$ fixes $A',c'$ by the coefficients of $1,1/w$ after substituting $w_u$, and the energy fixes $U',I'$ by the same two independent functions. The coefficient of $I'$ in the latter comparison includes a nonzero multiple of $c/w$ since $c\ne0$. The identities for the solution are verified in [rod.py](rod.py), so uniqueness of this linear comparison gives (8). Then the curve at $z=0$ is unique by those ordinary differential equations and the scalar and frame evolutions of [§4](waves.md#4-a-unit-shell-on-the-cover-of-an-arbitrary-such-wave). Equivalently solve for the initial $k,x$ at $s=0$ and that frame, then integrate in $s$. For general small $z$ one has the same $k,\tau$ translated in $s$ by $gz$. Integrating the frame at $s=0$ in $z$ by the formulas of §1 and then along $s$ gives uniqueness on the patch. This avoids any smooth Cauchy assertion for the binormal partial differential equation.

## 4. Recovering the original field

Equation (2) now fixes $t,m$ as in §2. For both smooth and formal solutions put $R(0)=0,\ R'=m/t$. The physical identity $H'=\beta m=a(H)R'$ implies $R=\int_0^H a(\xi)^{-1}\,d\xi$. Hence the two branches of $R$ are the two branches of $H$. Also $a_H=-2I-(t/\beta)p_{d,H}$. Subtract across the branches to get
$$
 \frac{p_{d,H}}a=-\frac{2I_+-2I_-}{t_+^2-t_-^2}.
$$
This is exactly the divided difference of [waves (3)](waves.md#1-two-profiles-at-a-quadratic-critical-point). The denominator has a simple zero in the signed square-root coordinate. The right side is already fixed by the analytic solution just obtained. That first-order solve fixes $\beta,H,a,p_d$ up to the pressure constant, on the realized side of the critical value. Comparing disk coordinates with the same generator and strength, the new longitude differs by a disk function, and the volume formula forces the new second coordinate to have derivative one in the old second coordinate. The radial gauge fixes the longitude shift given the shear and choice of origin.

This also gives a way to verify the scope of [4d7e1b87](../../knowledge/graph/4d7e1b87.md). A pure-strength solution at every order cannot choose a different current series to improve the return criterion. The position and frame return are decided at the seed, and the extension has only coordinate freedom. Solutions with genuine dependence of $H$ on the second disk coordinate remain outside the argument.

The computational check can be repeated from the repository root with `SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/pure.py`. It verifies the energy, the first-order equations and the commutation on $r\ne0$. The estimates, extension and uniqueness are written arguments pending review.
