# Where the forced crossing can occur

**CLAIM.** Under the first-mode assumptions below, the original negative-shear family cannot solve the second-order trace if the crossing lies anywhere in a compact positive radius range inside the tube and differs from the design radius, for sufficiently small cylindrical shear. This exclusion is uniform even for very small detunings. A separate local argument applies to more general profiles. In particular a smooth exact family continuing the tuned jets of [matching.md](matching.md) would have to retain **exactly** the rational pitch on the design surface.

Use the length units, angular conventions and cell formulation of matching.md. Assume that at order one we have the bend and a QH waveform with nonzero fundamental $(1,-2)$, including their conjugates. A mean and the higher harmonics of this same wave are allowed. As in [original.md §4](original.md), no product besides the bend times the fundamental affects the mixed row $m=(2,-2)$. Divide it by the nonzero product amplitude. In particular no additional first-order modes with vanishing trace and unrelated wave vectors are assumed. For the original on-design branch that last restriction follows from original.md §4.

## 1. The original profile with an off-design crossing

Fix $c$ in an arbitrary compact subset of $(0,\infty)$ and set
\[
 s=r^2-c^2,\quad b=1+e s,\quad f=(1+r^2 b^2)^{-1},\qquad e<0 .
\]
Let $a$ denote the continued stress root $E(a)=0$ near $a_0$. Assume the crossing at $c$ belongs to the region of smooth solutions, which thus includes the interval between $a$ and $c$. The first-order bend and wave are the regular axis solutions. All constants below may depend on the compact radius range. Enlarge it to a compact positive interval $I$ containing these segments and $a_0$ in its interior. Estimates on a solution only use its portion between the two indicated radii.

As in matching.md §3 choose the mixed particular radial displacement $x_0$ from the zero-shear profiles, then solve the actual tangential equation with this radial part. Write $J_p$ and $\mathcal R$ for its mixed Jacobian and remaining radial residual, including the first-mode products. Let $v$ denote $r$ times the additional mixed radial displacement, without scaling by $e$. Put $A=1+r^2$, $f_0=1/A$, $\eta=-e$, and
\[
   F_*=rf^2s^2/A,\qquad D_e=V_2/e,\qquad Q_e=\mathcal R/e .
\]
By (4),(6),(7) of matching.md and expansion of (18) in original.md these have the limits
\[
    D_0=4r f_0^2(r^4+c^2)/A^2>0,\quad
    Q_0=f_0 s C,\qquad J_p|_{e=0}=0 .                           \tag{19}
\]
For example the first derivative in $e$ of $rV_2/f^2$ is $4r^4/A-4r^2s/A^2$. The limiting source follows because $p'=O(e)$ and the mixed $J_p$ vanishes in the limit. All these data depend analytically on the parameters, uniformly in fixed derivative norms on $I$. The first two modes have no singularities there, and their continuation from zero is regular as before.

The mixed radial equation is
\[
            \eta(F_*v')'+D_e v=Q_e .
\]
Here $F_*=(r-c)^2 G$ with $G$ uniformly smooth positive, and $D_e$ is uniformly positive. Set $u_e=Q_e/D_e$, $w=v-u_e$. Smoothness gives $w(c)=0$. The right side of the equation for $w$ is $q=-\eta(F_* u_e')'=O(\eta |r-c|)$. Along either side moving outward from $c$, use $t=|r-c|$ and
\[
    \mathcal E=\eta F_* w_t^2+D_e w^2,\qquad
    \mathcal E_t=-\eta(F_*)_t w_t^2+(D_e)_t w^2+2q w_t .
\]
The solutions here are real under our normalization, or use moduli and real parts. Since $-(F_*)_t/F_*$ is bounded above, $\mathcal E_t\le C_1\mathcal E+C_1\sqrt\eta\sqrt{\mathcal E}$. Integration from zero yields $\sqrt{\mathcal E}\le C_2\sqrt\eta\,t$, for example by regularizing the square root. Consequently
\[
         w=O(\sqrt\eta |r-c|),\qquad w'=O(1) .                 \tag{20}
\]
This argument does not assume a bounded solution operator at $e=0$.

For the trace use the exact change of variables from [value.md](value.md) at arbitrary $r$. Write $A_p=g+bI$ for the period combination in that file and $F_b$ for the tangential primitive. The mixed Fourier coefficient of the volume factor in Boozer angles satisfies
\[
 \mathcal H_m^B= A_p\widehat{(|B|^{-2})}_{m}^{\ B}
    =\left[ H\exp\{-2i(b-1)F_b/A_p\}\right]_m,\qquad H=J/f .   \tag{21}
\]
Here brackets take the Lagrangian Fourier coefficient. The left side must vanish at a transverse QH design surface with the indicated phase. Write $\mathcal H_{m,2}^B$ for its bending degree two. The first-order changes of $b$ cannot create a mixed term since neither the degree-zero nor first-order field has that harmonic. The degree-two contribution from the exponential beyond its constant term is $O(\eta|r-c|)$. Indeed $F_{b,m}=U_m/(2i)$ in the mixed row and needs at most $v,v'$ by (3) and the tangential elimination. These are bounded by (20). Thus the angle correction is controlled even when $c$ approaches $a$.

By (3), the degree-two coefficient of $H$ here is
\[
    \frac{1}{f}\left[J_p+\frac{2b v-r(b-1)v'}{A}\right] .
\]
Replacing $v$ by $u_e$ in the undifferentiated part costs $O(\sqrt\eta|r-c|)$. The derivative term is $O(\eta|r-c|)$. The smooth expression $(J_p+2b u_e/A)/f$ vanishes at $r=c$ by (1) of value.md and $v(c)=u_e(c)$. This also follows directly from $\mathcal R(c)=-p'(c)J_p(c)$ and $V_2(c)=2p'(c)/A(c)$. Its difference from its $e=0$ limit is therefore $O(\eta |r-c|)$ by uniform differentiability. Combining the bounds gives
\[
         \mathcal H_{m,2}^B(a)
           =(a-c)\left[\frac{2(a+c) C(a)}{A(a)D_0(a)}
                              +O(\sqrt\eta)\right].              \tag{22}
\]
Because $C(a_0)<0$ and $a\to a_0$ uniformly, the bracket stays strictly negative. This proves the exclusion for **all** such $c\ne a$. It requires no second-order axis matching. The corresponding test for $c=a$ is instead [original.md](original.md).

The same reasoning works with changed profiles if the smooth divided coefficients in (19) have $D_0$ uniformly positive, the limiting pitch and axial field are unchanged, $b=1+e s$ as above and $p'=O(e)$. In particular positivity is an important sign hypothesis in this estimate. In the tuned family of matching.md the divided potential tends to zero.

## 2. A local derivative obstruction and exact rational pitch in any continuation

Assume the leading profiles $b,f$ are sufficiently close to $1,f_0$ on a disk and collar with their needed derivatives, $a$ is near $a_0$, and $b(a)=1$, $b'(a)\ne0$. For definiteness one may take analytic profiles even in $r$ close on a common complex neighborhood, so the first wave and bend and their derivatives are close by the first-order regular solves. The argument also applies whenever this latter closeness holds directly. Require smooth second-order force balance locally at the crossing and the mixed trace condition there. The latter follows from force at active pressure.

Take a particular mixed solution of the tangential equation with
\[
                      J_p(a)=J_p'(a)=0 .
\]
To make it, start from the same particular displacement as in §1 and add a radial correction times $r$ denoted by $y$. Its Jacobian effect is $(2b y-r(b-1)y')/A$. Thus solve successively for $y(a),y'(a)$ with pivots $2/A,(2-a b')/A$ at $a$. Use a linear polynomial locally. This choice tends to the particular solution of (6) in matching.md as the profiles approach the limit, since its limiting Jacobian vanishes identically. In particular
\[
             C_p=(2i Z_m-U_m')_{\rm particular}(a)
                   \longrightarrow C(a_0)\ne0 .
\]

Write $v$ for $r$ times the remaining radial displacement. Equations (21) and (3) force $v(a)=0$. The radial equation is $(Fv')'-V_2 v=-\mathcal R$, with $\mathcal R=f(b-1)(2i Z_m-U_m')_{\rm particular}-p'J_p$. Differentiating it at $a$ gives
\[
  \frac{2}{A}\big[a f^2 (b')^2-p'\big] v'=-f b'C_p .          \tag{23}
\]
This already rules out the exceptional **degree-one** ratio $p'=a f^2(b')^2$, without any test at the axis. The case is compatible with profiles close to the limiting profiles, since (8) of matching.md allows prescribing this positive pressure derivative at the crossing.

For all other ratios compute the derivative of (21). Its Jacobian term contributes $(2-a b')v'/(A f)$, using $J_p'=0$. The exponent contributes $-2i b'[H F_b/A_p]_{m,2}$. In that product the only dependence on $v'$ is from the mixed primitive, with $U_m$ increment $-a f v'$ at $v(a)=0$ by (3). Since $H_0=1/f$ and $(A_p)_0=f A$ there, this restores exactly $a b' v'/(A f)$. Hence
\[
 \frac{(\mathcal H_{m,2}^B)'(a)}{b'(a)}
   =-\frac{C_p}{a f^2(b')^2-p'}
       -2i[H F_b/A_p]_{m,2,\mathrm{particular}}(a).             \tag{24}
\]
The last term stays bounded and the first fraction has numerator bounded away from zero and denominator tending to zero. Thus the derivative is nonzero for all sufficiently close profiles, including the tuned family. This uses the full first change of Boozer angles. The derivative here is a derivative of an unconstrained strength row off the design surface. We did not differentiate a QS assumption in radius.

**Consequence for exact families.** Take an exact small-bend continuation in this class, even along a sequence of admissible bends, with the above jets and $p'(a)\ne0$ at leading order. Assume the expansions hold with a remainder $o(\delta^2)$ in the local radial $C^1$ norm of (21), and that the actual pitch and pressure converge with one derivative. The zeroth and first mixed coefficients vanish identically on this annulus. In a fixed neighborhood of $a$ the exact mixed coefficient divided by $\delta^2$ has a strictly monotone real projection, by (24), after rotating by a constant phase. There is an exact crossing $b=1$ nearby by transversality. Equation (2) of value.md makes the mixed coefficient zero there by active pressure. Any exact design surface approaching $a$ with the specified QH trace also makes it zero, and must coincide with that crossing. In particular the selected pitch cannot detune even by a correction flat in $\delta$. The argument needs the stated expansion and local pressure hypothesis. It makes no assertion about an isolated curved equilibrium outside this class.

