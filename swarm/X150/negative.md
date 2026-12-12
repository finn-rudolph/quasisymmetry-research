# Simultaneous harmonic controls also work with decreasing pitch

**CLAIM.** Fix any finite bending order $L\ge2$. There are solutions through that order as in [multiple.md](multiple.md), now with **both** the pressure derivative and the pitch derivative negative throughout the positive-radius disk and some collar. The leading pressure can be made arbitrarily close to constant and the pitch arbitrarily close to a member of the decreasing force-free sequence in [oscillation.md](oscillation.md) with sufficiently large index depending on $L$. This sign combination is the one in the original brief. The exact choice $f=(1+r^2 b^2)^{-1}$ at nonzero shear is no longer imposed. [zeros.md](zeros.md) treats that restriction at degree two.

The point is a different source of independent pressure directions. Near the oscillatory force-free branch their effects can be tested in a compact annulus away from every singular endpoint. This file gives the details for any finite number of the matching derivatives. The result does not pass to arbitrary order at a fixed shear.

## 1. Normalized tests at a force-free zero

Fix a finite list $1\le m\le M$, $M=\lfloor L/2\rfloor$. Use the individual harmonic chains of multiple.md §2, in the decreasing-pitch profiles of oscillation.md. All lower intermediate indices on each chain are nonresonant for sufficiently small $\eta$, by finiteness. Likewise all other indices needed through degree $L$, except the selected crossings, have nonzero responses apart from the designated translation. The individual chains and their particular terminal data are analytic in $\eta$ near zero.

Here are details on the particular terminal data. Start with the radial particular choice in [harmonics.md §1](harmonics.md) at $\eta=0$ and keep it at nearby parameters with fresh tangential elimination. Then impose $J_{m,\rm wave}(a)=0$ by adding $r^{2m}$ times a constant to $r$ times the radial displacement, using the multiplier $2/A(a)$ there. This correction tends to zero. Let $J_{p,m}$ denote the resulting terminal Jacobian and $C_{p,m}$ the corresponding $\partial_\theta Z-U'$ Fourier coefficient. Thus $J_{p,m}\to0$ and $C_{p,m}\to C_m$ in the notation of harmonics.md, for the chain normalized by unit incoming waveform amplitude. For the additional radial displacement $v/r$ the complete terminal trace condition is $v(a)=0$. In fact the lower trace conditions imply that the target inverse strength has no mixed terminal row in Boozer coordinates, so (21) of location.md gives the assertion. This reasoning is valid for these individual chains, even with constant pressure.

Keep $k=\eta^{-1/2}$ and $s=a^2-r^2$. With the notation of (46), the terminal equation uses the **same** $P,W$ at every $m$, with
\[
  Q_m=Q+(4m^2-4) f^2 s^2/r,\qquad
  g_m=f s C_{p,m}/W .
\]
Let $w_m$ denote the inner homogeneous solution normalized by $r^{2m}$ at zero. For a matched terminal mode denote the additional regular solution with $v(a)=0$ by $v_m$. Matching need not hold when $m>1$. For any mode it is tested by the determinant at a fixed interior point of $w_m$ and the difference of the outer and inner inhomogeneous solutions, as in oscillation.md. Call the output $M_m$. It vanishes for $m=1$ at any of the shears $\eta_n$ found there.

Uniformly for this finite list, the left power $5/2$ of (48) becomes $2m+1/2$ and the right power $3/2$ stays unchanged. The estimates there thus give, with $R_m$ the left amplitude at the midpoint,
\[
  R_m\asymp k^{-2m-1/2},\qquad
  \int_0^a W |w_m|\,dr\le C R_m .                               \tag{53}
\]
All other notation in (48), including $K,x,S$, is independent of $m$ except the potential. On each compact positive-radius subinterval strictly inside the disk,
\[
     w_m=\frac{R_m}{S}\big[\sin(Kx+\zeta_m)+O(k^{-1})\big]       \tag{54}
\]
for a real $k$-dependent phase $\zeta_m$. This follows by evolving the two-vector from the midpoint with the free rotation and using the $O(1/k)$ integral of the perturbation on a compact interval.

Wherever the terminal match holds,
\[
               v_m=-g_m+o(1),\qquad v_m'=O(k),\qquad
                 v_m''=O(k^2)                                  \tag{55}
\]
on those interior subintervals. To check (55), $u=v_m+g_m$ satisfies
$(\mathcal L_m-k^2 W)u=\mathcal L_m g_m$ with $u(a)=g_m(a)$ and $\mathcal L_m=-(P\partial_r)'+Q_m$ in operator notation. The quotient $\mathcal L_m g_m/W$ is uniformly bounded near $a$. In (48) for $Su$ this gives a bounded right side times $S$, of size $O((1-x)^{3/2})$ at 1. Over $1-x\le c/k$ the integrated endpoint equation after division by $(1-x)^{3/2}$ gives the same upper bound as in oscillation.md §2 for the regular right solution. Indeed its regular leading coefficient is bounded and the extra divided forcing is bounded, contributing $O((1-x)^2)$ in the double integration. The scaled two-vector has size $O(k^{-3/2})$ at the cutoff. Variation of constants to any interior compact interval adds $O(1/k)$ by the integrable forcing divided by $K$ and gives $Su=O(1/k)$ there. The derivative and second derivative bounds follow from the same two-vector estimate and the differential equation.

The limiting functions
\[
               G_m=\lim_{\eta\to0}g_m
                         = A^2 C_m/(4r f_0)
\]
are nonzero and analytic, by harmonics.md. For $m>1$ none is proportional to $G_1$ on any open interior annulus. Indeed $G_m=O(r^{2m})$ at the axis, while $G_1$ has order exactly two. In (7) of matching.md the coefficient with unit incoming radial displacement is $C=-16 r^3+O(r^5)$ by $Y=1+7r^2/2+O(r^4)$, and normalization by trace only multiplies it by a nonzero constant.

## 2. Pressure directions away from the endpoints

Take a compact subinterval $I$ with nonempty interior in $(0,a_0)$, fixed for large $k$. Change $f$ at fixed $b,a$ by an infinitesimal direction supported in $I$, adjusting $p'$ by the cylinder equation. We use the complexified directions
\[
          \dot f=\frac{\eta}{k}\chi(r)e^{iK x(r)}
                         +O(\eta/k^2)\chi_0(r)                  \tag{56}
\]
where $\chi$ is any fixed real smooth test function in the interior of $I$. The fixed real smooth $\chi_0$ there has nonzero derivative of $E(a)$ in its direction at the limiting profiles. Such a choice exists by (5) of matching.md. Set the scalar coefficient multiplying $\chi_0$ to make $\dot E(a)=0$. It has the indicated size by one integration by parts because $x'$ is bounded below on $I$. The real and imaginary parts are ordinary real variations. Actual paths preserving $E(a)=0$ are available by a scalar implicit solve using $\chi_0$. These variations are analytic near both endpoints, where they vanish identically. Their spatial smoothness suffices on the interior compact interval. In particular
\[
   \dot f'=i\eta\ell x'\chi e^{iKx}+O(\eta/k),\quad
   \dot f''=O(\eta k),\qquad \dot p'=O(\eta).
\]

We justify the regularity costs from the lower chain. On compact positive-radius intervals the nonresonant equations determine a first-order system in the two displacement components alone. In $W-\lambda U=0$ solve first for $J$ at each new index. Its coefficient is $-f(1+r^2 b k_j)$ using $k_j=-n/j$ for the pitch of the mode, hence invertible for the pure bends and the chain up to its final member. Thus $J,U$ are algebraic in the displacements at fixed radius, without radial derivatives. This is triangular over all these indices by the formulas for $W,U$ as dot products divided by $J$. Use the determinant to solve for the radial component derivative. With $J$ already determined, $Z$ uses at most first derivatives. The radial equation then determines the tangential component derivative, with nonzero pivot since (3) of matching.md gives a nonzero coefficient $(1+r^2 b k_j)/(j A_{k_j})$ of $y'$ in the tangential solve, and (4) has $F>0$. Lower first derivatives in these formulas can be replaced by their own equations. This avoids adding a radial derivative cost at every step of a chain. The resulting system depends on $f,f'$ but no higher derivative.

The linear variations of these regular solutions and their first derivatives are $O(\eta)$ on $I$, with second derivatives $O(\eta k)$. Indeed the direct forcing in the first-order system is $O(\eta)$, and the varying homogeneous constants are determined by a finite triangular system of trace rows with uniformly nonzero responses for this fixed list. For a pure translation use the fixed normalization and for the bend use $\dot E(a)=0$. On neighborhoods of the two endpoints the variations have $O(\eta)$ bounds with every fixed number of derivatives by the regular endpoint series and ordinary continuation, since no profile variation is present there. At the terminal particular solution only the tangential elimination is performed with prescribed radial part. Its determinant now involves lower first derivatives, so differentiating the result once can use lower second derivatives. The additional constant setting $J_{p,m}(a)=0$ varies by $O(\eta)$. Consequently
\[
             \dot C_{p,m}=O(\eta k)=o(1)
\]
in the interior, with the stronger $O(\eta)$ endpoint series bounds including order $r^{2m+1}$ at the axis. This calculation is for a finite chain at a time.

## 3. The differential of a missing row

At a matched mode, take the unscaled operator $-(F\partial_r)'+V_j$ from matching.md (4) with $F=\eta^2 P$, $j=2m$. Write
\[
    \mathcal R=f\eta s C_{p,m}-p'J_{p,m}
\]
for its particular right side. Whether or not we retain force-free pressure in the interior, this identity follows from (1) of value.md after the tangential equation. The derivative of the matching determinant in direction (56), up to a fixed nonzero normalization for that mode at that parameter, is
\[
       D_m=\int_0^a w_m
       \left[\dot{\mathcal R}+(\dot F v_m')'-\dot V_j v_m\right]dr .
                                                                    \tag{57}
\]
To see this, use the same regular matched solution for both shots at the base point by choosing the free inner coefficient appropriately. In the derivative the difference then kills variations of the test and Wronskian coefficients. The usual integrated Wronskians give (57), since $\dot v_m$ from the crossing still has value zero there and $w_m$ has at worst the simple singularity described in oscillation.md. The pressure is unchanged near the endpoints for these directions.

In (57) the first term contributes $o(\eta R_m)$. Indeed $\dot p'=O(\eta)$ multiplies $J_{p,m}=o(1)$ on $I$, $p'=0$ at the base, and the terms multiplied by $\eta s$ have the bounds from §2. The endpoint terms are controlled by (53) since $s\dot C_{p,m}=O(\eta W)$ off $I$. Also $(\dot F v_m')'=o(\eta)$ on $I$ and vanishes elsewhere by $\dot F=O(\eta^3/k)$, $\dot F'=O(\eta^3)$ and (55). The remaining derivative from (4) is
\[
          \dot V_j/\eta=-2i f_0\ell x' \chi e^{iKx}+o(1).
\]
Only the $f'$ term contributes at this size. Thus (54),(55) and an integration by parts on the doubled phase give
\[
          \frac{D_m}{\eta R_m}
             =e^{-i\zeta_m}\int_I
              \frac{f_0\ell_0 x_0'}{S_0}\,G_m\chi\,dr+o(1),       \tag{58}
\]
where $x_0,S_0$ in this equation are the limits of the Liouville coordinate and its amplitude. The sign corresponds to the integral convention (57). The bounded oscillatory factor outside the integral has modulus one.

For every $m>1$ choose two $\chi$ functions for which the two real integrals in (58) at indices $1,m$ give an invertible two-by-two matrix. This is possible by the nonproportional functions of §1 and the common positive weight. The phases in (58) only multiply rows by units. At all sufficiently large $n$, if the $m$ response also vanishes at the force-free zero $\eta_n$, its differential and that of the first response on the stress surface are therefore linearly independent. The argument applies along any subsequence of such zeros, with uniform estimates for the fixed finite list. Independence on complexified directions implies independence on their real and imaginary parts over the reals.

## 4. Choosing strictly decreasing pressure

Fix such a large $n$. First turn on a strictly negative derivative $p'=-\sigma r$ with $\sigma>0$ sufficiently small, adjusting $\eta,a$ to retain $E(a)=0$ and $M_1=0$ by oscillation.md §3. At each mode the matching determinants and their derivatives vary continuously in this step. Indeed the crossing constant term has been fixed identically by the trace, all positive-degree indicial denominators stay away from zero locally at fixed $n$, and the choice of particular displacement preserves the degree-zero equation. Compactly supported parameters can be taken in a fixed interior subinterval, and the solutions depend smoothly on them by the regular systems there and analytically at both spatial endpoints. For this continuity one may fix the test directions at the force-free point, correcting the stress derivative again by $\chi_0$ at nearby parameters.

Any higher response already nonzero stays nonzero in a sufficiently small neighborhood. For those initially zero, the independent derivative pairs persist. Thus on $E(a)=M_1=0$ their remaining zeros are locally contained in smooth hypersurfaces in a finite-dimensional variation space, using the directions of §2 and the stress correction. Move arbitrarily little to avoid the finite union. These changes can be made at fixed pitch and radius after the strictly negative derivative is introduced. The perturbations are supported away from the endpoints and can preserve strict negativity throughout. The derivative of $(E(a),M_1)$ with respect to two controls still has rank two, either using the original simple shear zero and the radius or the available profile directions. At this nearby point the indicial ratio at the crossing is strictly negative. It can be kept close to zero at fixed $n$. The corrected solves of multiple.md §1 work unchanged, with the real indicial roots now in $(-1,0)$ when the pressure change is sufficiently small. In particular homogeneous test solutions remain integrable there and the endpoint Wronskian terms still vanish.

Apply the finite recursion of multiple.md §§4–5 with these controls in place of $a,t_0$. Keep $b(a)=1$ identically, using $b=1+\eta(a^2-r^2)$ if the radius or shear varies. On compact interior intervals only smooth coefficients and finite parameter derivatives are needed. Analyticity near the axis and the crossing suffices for the series arguments there. This proves the stated negative-shear, negative-pressure-gradient construction. All assertions are through prescribed finite order, and the new perturbations may depend on that order. The methods here give no common nonzero shear for the full coupled problem at every order.
