# One method for every zero-Hessian core

**CLAIM, internally checked.** The critical-circle proof of
[flat.md](flat.md) works under the single degeneracy assumption
$\nabla^2\Psi=0$ on the core, still assuming the setting of the
[brief](BRIEF.md), including formal rotation. This gives an alternative
to [angular_jet.md](angular_jet.md) for finite-order primitives.
It does not require a current profile on any open subinterval or
the degree-four prolongation of the full-profile strain system.
The extra steps concern the quartic leading term and the use of
high-order derivatives in a model whose background is circular only
to low order. This file is a guide to all changes in the flat proof.
The case actually flat does not need the changes.

## 1. Orders at the axis and the orbit estimate (39)

The opposite-ray argument gives $\Psi-\Psi_0=O(r^4)$ in physical
distance $r$ since the cubic would change sign on a pair of rays.
The squeeze gives $A-A_0,p-p_0=O(r^4)$. Hence $B$ agrees with
the toroidal model $A_0 e_\phi/\rho$ through order two. The third jet
of its meridional part can now be nonzero. Every fixed jet of the
background at the core is rotational by the formal assumption, which
is separate from agreement with the toroidal model.

Use the proof of [flat_orbit.md](flat_orbit.md). The direction
ratios in (34) have second derivatives $o(1)$ in all fixed angular
$C^k$ norms. The third meridional derivatives tend to real constants,
by rotationality. Higher fixed derivatives are bounded. These facts
already suffice for the jet-order induction there. The only change
in (41) is that at two slots on $e_4$ there may be a periodic primitive
of a **constant** real combination of $S_1$, in addition to the indicated
small-coefficient terms. In fact third derivatives of a ratio occur
there only in the differentiated curl of $T_1,T_2$. The first
crossed-derivative equation still bounds $A_1$ by $o(1)H_*$
modulo $I^{p+1}$. Consequently the diagonal strains in $S_1$ cost
$o(1)H_*$ modulo these errors. The remaining combination is a real
constant times
$$
               D^{-1}(u_y+Z_\rho)=2D^{-1}(1+D^{-2})W
                                      \pmod {I^{p+1}} ,
$$
where $D^{-1}$ is mean-free integration and here $D=d/dt$.
This extra term on the right of the second crossed-derivative equation
is skew-adjoint. Moved to the left, it does not decrease the modulus
of the real multiplier $2(1-n^2)/\rho_0^2$ on $|n|>1$. Means already
have the required bounds and the first modes are removed by the fit.
This gives exactly the same estimate on $W$ and proves (39) as before.

## 2. Selection of critical points

Use [flat_record.md](flat_record.md) with its notation. Now $J=O(r^2)$
in physical distance since $B$ agrees through order two with a vacuum
field. Thus the secant argument gives $j(r)=O(r^2)$ in the width
variable $r$ as well. Equations (45), (46) and (47a) are unchanged,
including the zero initial slope at the core, for which the fourth
power bound on the ray is enough.

For arbitrarily short intervals $[0,r_0]$ maximize $j(r)/r$ there.
The maximum is positive at $r_*>0$. In the integral selection argument
$J_*(r)\le j(r_*)r/r_*$ on $[0,r_*]$, so
$$
 \int_0^{r_*}\left(\frac{J_*(r)}{4r}+
   \frac{M_+ b_+'+M_- b_-'}{\sqrt{r_*}}\right)dr
                  \le (1/4+C\sqrt{r_*})j(r_*).
$$
Select an active point where $J_*'$ exceeds this integrand.
This yields (72) except that the last estimate is
$|J_1|=O(|\nabla J|)$. This suffices because in the last paragraph
of flat.md only the bound $O(E+E s/d)$ is used.

## 3. Which transverse coefficients must agree with the circular model?

The estimates in [flat_frame.md](flat_frame.md) through the displayed
first derivatives of the frame are unchanged. Drop the assertion of
agreement to all higher orders with the vacuum model. All fixed
derivatives are bounded and (39) still makes every coefficient
rotational to arbitrary relative precision on an individual circle.
To check the low-order coefficients needed here, the following direct
derivation from (49) is useful. It also checks the leading terms of
(51)–(53) without using the Cartesian pressure calculation.

Use $R_0=b\tau$, $h_0=b\kappa$, and
$M_{\perp\perp}=\left(\begin{smallmatrix}\alpha&\beta\\
 \delta&\epsilon\end{smallmatrix}\right)$. Thus $k=\beta+R_0$.
The transverse columns of $[D,X],[D,Y]$ are those of
$$
       \begin{pmatrix}0&-R_0\\R_0&0\end{pmatrix}-M_{\perp\perp}.
$$
The longitudinal parts are multiples of $D$.
With $p_1,p_2$ as in (49) the exact transports of the $V$ components
are
$$
\begin{split}
 Dv&=-Xu-\alpha v-(\beta-R_0)w-2 h_0(p_1 u+p_2 z),\\
 Dw&=-Yu-(\delta+R_0)v-\epsilon w .
\end{split}
$$
Also $Dz=w+B_1 u+\epsilon z$.
Taking $-D$ of the last divergence in (49), using these commutators
and writing $\Delta_0=X^2+Y^2$, gives
$$
 \Delta_0 u+2\{\alpha Xv+\beta Xw+\delta Yv+\epsilon Yw
                         +h_0 p_2 Xz\}
            +\ell_1 Xu+\ell_2 Yu+\ell_0 Z=0.                 \tag{79}
$$
Indeed the two rotation matrices cancel in the first derivatives
of $v,w$. The longitudinal parts of the commutators give only first
derivatives of $u$ and zero-order terms. The coefficients in (49),
the commutators and the first-order part of (79) agree with their
circular values up to $O(r^2)$, and $\ell_0$ up to $O(r)$.
Here are details of that count. In formal rotating coordinates
$D=D_0+O(r^3)\cdot\nabla$, with $D_0=A_0\partial_\phi/\rho^2$,
and $X,Y$ agree through order two with $-\partial_\rho,\partial_y$.
The latter follows from $T,DB$ agreeing through order two,
since the rotational $B-B_0$ is $O(r^3)$ and the magnetic derivative
preserves that order. The algebraic coefficients of $U,V$ differ
by $O(r^3)$, the differentiated ones and frame connection by
$O(r^2)$. The same holds for $A_1$ since $DH=O(r^3)$, and the
coefficient in the divergence of $U$ uses only first derivatives of
the original fields. In taking $-D$ of the divergence of $V$, the
only extra transverse derivatives of these coefficients in (79)
multiply undifferentiated unknowns. Applying $D$ to a coefficient
preserves its order, and to an exactly circular scalar coefficient
produces $O(r^3)$.

Following (79) by $D$ gives
$\Delta_0(Du)-4 S u$ plus lower terms. Indeed $[D,\Delta_0]u$
contributes $-2 S u$ at second order and the first derivatives of
$v,w$ give the other $-2 S u$. In this second equation expanded on
$Z$, the order-two coefficients agree with the circular ones up to
$O(r^2)$, those of order one up to $O(r)$. In particular one
derivative of a transport coefficient multiplying a first derivative
of $Z$ is harmless at the core. Differentiate again. The $-6 S(Du)$
term and $2c X$ on the braces of (79) arise by commutation and by
eliminating $-c X\Delta_0 u$ using (79). The other second derivatives
come from $\Delta_0 D^2 u$ and terms on $u$ alone. This gives (52),
since the coefficients in $D^2u+c Xu$ are exactly those of (3)
projected onto $Z$, and $M_{NT}=h_0$, $M_{LT}=0$.
The resulting order-two coefficients agree with the circular ones
at the center. The preceding first-order coefficients need no
transverse derivative to contribute to order two, and the preceding
order-two ones need at most one. Differentiation once more gives
$4c X S u$ at order three, as in (53). At the core the order-two
coefficient on a harmonic $(v,w)$ still agrees with (54). In fact
the differentiated second-order coefficients have zero $D$ derivative
there by rotationality. Of the lower first-order terms only derivatives
of $u$ can be raised in order by this step (via $Dv,Dw$). A derivative
of $\Delta_0 u$ is eliminated by (79) with its circular first-order
coefficients at the core. This proves all the required leading-order
claims. The calculation of the real columns (58) is unchanged.

In [flat_dispersion.md](flat_dispersion.md) the limiting matrix
of the finite band is still invertible. Use increasing degree, first
$u_j^+$ by (52), then $v_j^+$ by (53) at index $j$, ending with
$u_m^+$. At the core $\lambda=0$ so the latter equation has no
order $j+1$ terms. Derivatives of its third-order coefficient in
the prolongation only add terms in $u_j$ or below. Once the lower
terms have been solved, (51) leaves just the two harmonic powers
in the chosen sign at degree $j$, and the two diagonal coefficients
are precisely those checked above. The same applies to the other
sign. Thus pure circular agreement of higher jets is unnecessary.
All other arguments, including the limiting values in (61), remain
unchanged.

## 4. Bounded Fourier frequencies in (69)

The trace estimates (65) use just the leading coefficients established
above. The only remaining change is the bounded-$n$ part of (69)
in [flat_modes.md](flat_modes.md). In that paragraph a limiting
system on all the lower slots need not equal the vacuum one. We
give an alternative kernel argument. Use $j\ge7$ as in (69).
If that estimate failed, divide a violating sequence by $y_{j-1}(n)$
so this norm is one, $s y_j(n)=o(1)$ and all the super-polynomial
errors tend to zero. More precisely a bound
$C(s y_j(n)+s^a)$ for each fixed $a$ suffices, so in a contradiction
one may require $s^a/y_{j-1}(n)\to0$. The jet $u_j$ stays bounded
by (59). Take convergent lower arrays and $u_j$ at the limiting core.

For the actual $W_*=K-R_*=U+fK$, take also the scalar Fourier
coefficient $f_n$. Its jets through order $j$ are bounded by
$C y_j(n)$ plus super-polynomial errors, and those through $j-1$
are bounded, by $K f=-\operatorname{div}U$ and (2). Use the
first-order strain one-form
$$
       \eta=(\mathcal L_{W_*}g_{\rm Euc})(B,\cdot).
$$
It annihilates $B$ and satisfies $\mathcal L_B\eta=0$ by the angular
defect equations, including on zero leaves by continuity. For the
Fourier-projected $U_n+f_n K$ the corresponding one-form $\eta_n$
therefore satisfies
$$
     i n\eta_n=\mathcal L_{K-qB}\eta_n
$$
through order $j-2$ up to super-polynomial errors before the additional
division, by (39) and the Fourier comparison at the end of
flat_dispersion.md. Equivalently use the actual projected one-form,
averaging its pullbacks under the $K$ action, for which the identity
is exact. The difference from the strain of the projected field has
the stated errors by (39) through order $j-1$, also using the
undivided bound of §1 of flat_modes.md. Since $K-qB=O(d)$ with
first derivatives $O(s)$ and higher derivatives bounded, induction
on derivative order now gives $j^{j-2}\eta_n=o(1)$. Terms using the
one extra derivative or the first derivative of the vector cost
$O(s y_j(n))$ in the additional normalization, and all others are
lower jets of $\eta_n$.

Thus the limiting jet of $U_n+f_n K$ is solenoidal and satisfies the
homogeneous strain equations through order $j-2$. In cylindrical
components it has just the mode $n$, since the frame and the
background are rotational to all orders on the core. The two
direction ratios vanish through degree two and have real constant
cubic coefficients. Apply the calculation (26)–(27) of
[angular_jet.md §5](angular_jet.md) to this jet. It uses at most
three slots on the strain equations. The two transverse values
vanish, using the fit for $|n|=1$. Hence the values of $u,z$ vanish,
then those of $v,w$ by (49).

For each subsequent degree $1\le a\le j-1$ suppose all lower
terms vanish. The equations for $Dv,Dw$ in degree $a-1$ give
$Xu_a=Yu_a=0$, so $u_a=0$. Divergence gives $z_a=\text{const}\,\xi^a$.
Then $Du,Dz$ in degree $a$ give $v_a=0$, $w_a=i n z_a$ in the
unit model. Finally $Dv,Dw$ there give $Xu_{a+1}=0$,
$Yu_{a+1}=n^2 z_a$. Crossed derivatives force $z_a=0$.
These leading equations are unaffected by higher background jets
because every lower unknown is zero. The final order-$j$ drift terms
vanish by $s y_j(n)=o(1)$. This contradicts unit norm and proves
(69). All subsequent uses in flat_modes.md are unchanged.

## Conclusion

Equations (73)–(78) of flat.md use bounded higher derivatives and
the estimates (39), (42) with the adjustment of §2 above. None
requires higher toroidal agreement. Thus the same contradiction
proves local rotation at every zero-Hessian core with formal
rotation, regardless of the quartic or higher jets.
