# Local differential tests at a new angular slope

**CLAIM.** Consider a finite triangular bending problem at a matched solution. At the first appearance of a new simple interior crossing, the bulk axis condition and a separate exterior design trace have independent differentials on localized profile variations, subject to the hypotheses and explicit nonvanishing test below. These two conditions are independent even modulo any already fitted finite list of lower regular conditions. At a crossed design surface there is just the axis condition. When the higher singularity test is used, varying $f$ alone suffices. Here $p'$ is always determined by the cylinder equation. This result concerns the differential **at a match**. Finding a simultaneous match at different angular slopes remains open.

## 1. Hypotheses and test quantities

Work in the positive sector of [multiple.md §5](multiple.md). For indices $p,q\ge0$ retain only degree $p+q$, with frequency $(j,n)=(p+q,-2q)$. Equivalently use a complexified positive bend coefficient and positive waveform coefficients. Products of these indices stay in the sector and lower data determine the forcing at each new one. In the real reflection class all scalar amplitudes are real, with the customary factor $i$ in the tangential displacement. Choose a terminal index $m$ with $p,q>0$. Keep its rectangle of predecessor indices and use the algebra of polynomials in the two amplitudes modulo indices beyond the rectangle. Thus the mean is exactly the cylinder. At positive radii its coefficients obey the equations of [value.md](value.md). The cylinder profiles $b,f$ are held fixed in the bending expansion, with $P=p'/f$.

Suppose at the profiles being tested the sector through $m$ is solved on the disk, including a regular axis. Assume the terminal frequency has a single simple crossing of $k=-n/j$ at $c\le a$, with $p'(c)<0$ and
\[
       \kappa=\frac{2 k^2 p'(c)}{c f(c)^2 b'(c)^2}<-1/4 .       \tag{82a}
\]
Take $b,f>0$. Suppose no lower index in the rectangle has a crossing at $c$. The case of a primitive new slope with smaller positive predecessors satisfies this condition. The linearized lower solves may include other crossings and scalar controls away from $c$. We specify their needed regularity in §2. Keep $a$ fixed and consider directions in $f,b$ supported close to $c$ but vanishing on a neighborhood of $c$. In the case $c<a$ take supports also disjoint from $a$.

Use $U,W,Z,J$ as before and define the finite coefficient functions
\[
 \begin{split}
 G&=f|X_\theta|^2/J,\qquad D_c=1+r^2 b^2,\qquad
 C=\partial_\theta Z-U',\\
 L&=(G-U^2/W)^{-1},\qquad
 T=L\left(\frac{C-C_0}{P}-\frac{JU}{W}+\frac{U_0}{W_0}\right).
 \end{split}                                                     \tag{83}
\]
Subscript 0 denotes the constant coefficient. Here $L$ is a transverse metric factor, unrelated to the reciprocal strength variable in value.md. The constant $G_0-U_0^2/W_0=r^2 f/D_c$ is strictly positive. Only use these formulas where $P\ne0$. The test is
\[
                      T_m(c)\ne0\quad\text{or}\quad L_m(c)\ne0. \tag{84}
\]
For a variation of $f$ alone use the first alternative. All terms are computable from the finite smooth solution, with no pressure variation needed to evaluate (84).

## 2. What rows are tested

Consider the scalar outputs of the regular solves after tangential elimination, as in [several.md §2](several.md). For the terminal forcing compare the regular axis and crossing solutions by their Wronskian against the regular axis homogeneous test on $(0,c)$. For $c<a$ use the unique outer continuation from $c$ and test its required strength trace at $a$ separately. For $c=a$ no such additional row is needed by value.md. At $c<a$ the outer trace functional on the additional unknown $y$ has coefficients from (4) of matching.md and is nonzero since $F(a)>0$.

The argument assumes the following familiar finite setup for the lower rows. They have been solved by regular scalar ODEs with regular axis data, using nonzero trace responses for the noncrossing modes. Any lower matching conditions are recorded by shooting at singular endpoints outside a fixed neighborhood of $c$, with the off-constraint corrected solves and fixed smooth error directions as in multiple.md §1, or solved by previously established finite-rank controls. All scalar variations upstream of these lower solves either are fixed, are tested as outputs, or are solved by a nonsingular finite implicit system. Any lower matching or trace outputs being retained have independent differentials, with a fixed finite choice of smooth compensating directions if needed. This includes the case with just a stress solve and regular lower modes. More generally all that will be used outside the neighborhood is bounded dependence of the lower solutions and outputs on finite-dimensional data delivered at the two cuts around it. At $c=a$ lower traces are imposed at $c$ itself. For the supported changes below the profiles and all their derivatives are unchanged there. These assumptions do not posit any solvability at the terminal mode beyond the given match.

Let a profile direction be
\[
           \dot f=f u\,h(r),\qquad \dot b=v\,h(r)                \tag{85}
\]
with $u,v$ fixed real constants and $h$ supported on a small open subinterval to one side of $c$. The symbol $u$ here is a scalar coefficient. We use $\|h\|_1=\int |h|dr$. All lower linearized systems reduce on a fixed neighborhood of $c$ to first-order systems for the section displacement components. To verify this, solve $W-\lambda U=0$ for $J$ at each index, with $\lambda=b-k_i$ for the corresponding slope $k_i$. The coefficient is $-f(1+r^2 b k_i)$, nonzero here. Then $J,U,W$ are algebraic in the displacements. The determinant supplies the radial displacement derivative, and the force equation supplies the other derivative because the scalar leading coefficient in (4) of matching.md is nonzero. Lower derivatives can be replaced at earlier steps. This is the first-order reduction of [negative.md §2](negative.md). In particular only $b,f$ and their first derivatives occur. It applies to any retained corrected lower solve with fixed smooth scalar errors, which vanish at the match.

Thus the linearized lower solutions have the form $A(r)h+O(\|h\|_1)$ in that neighborhood, and derivatives $A(r)h'+B(r)h+O(\|h\|_1)$, with smooth coefficients independent of the support size. In fact a smooth first-order linear system with input $A h'+B_0 h$ reduces to an ordinary bounded-input integral after subtracting $A h$. All data outside the supports, including at $c$ and the two cuts, change by $O(\|h\|_1)$, including the resulting finite scalar outputs. First derivatives at the cuts are controlled as well. This proves the stated bounds by triangular propagation and the bounded external solves. Smooth fixed compensations of the lower rows cost $O(\|h\|_1)$ in the terminal outputs too, so it suffices to test (85) directly before making these compensations.

## 3. Computing the highest derivative in the forcing

Express the displacement derivative in the family as
\[
                  \dot X=\alpha X_r+\chi X_\theta .
\]
This is possible since the time coordinate is kept fixed. The amplitudes $\alpha,\chi$ refer to the whole sector. For the present calculation denote the coefficients of $h$ in $\alpha_r,\chi$ by $\mu,\xi$ respectively. There is **no** term proportional to $h$ in $\alpha$ itself in the first-order reduction. Indeed once $J$ has been solved algebraically, its variation
\[
       \dot J=\frac1r\partial_r(rJ\alpha)+\partial_\theta(J\chi)
\]
determines $\alpha_r$ without a derivative of $h$. This formula holds also with the bent volume factor by the change of variables for a planar vector field. The leading local terms in the radial equation will be proportional to $h'$.

Write $g=\mu+\partial_\theta\xi$, $D=\partial_t+b\partial_\theta$, $Y=D\xi+v$, $\tau=f(D_c u+r^2 b v)$. To compute the terms proportional to $h$ in $\dot U,\dot W$, the variation of $V=DX$ uses $\xi V_\theta+Y X_\theta$. The dot products therefore give
\[
 \begin{split}
    [\dot U]_h&=u U+\partial_\theta(\xi U)+G Y-g U,\\
    [\dot W]_h&=u W+\xi W_\theta+2 U Y-g W,\\
    [\dot Z]_{h'}&=\xi U .
 \end{split}
\]
The last equation comes from differentiation of the displacement against $X_r$. The profile pressure equation gives $[\dot P]_{h'}=-\tau$. Consequently the tangential variation at order $h$ and the radial variation at order $h'$ in $DZ-W'+b'U-PJ=0$ reduce, respectively, to
\[
       D(GY-gU)-\partial_\theta(UY-gW)=0,
              \qquad UY-gW=\tau J-uW .                         \tag{86}
\]
For the first identity use $DU=W_\theta$ and the change $\dot D=v h\partial_\theta$. For the second use $D(\xi U)-[\dot W]_h+vU+\tau J=0$. The cancellation is at the level of the full coefficient algebra. Treating lower responses as fixed would miss terms in (86).

For the moment continue this algebra also at the terminal mode away from $c$. Using $D C=P\partial_\theta J$ from the equilibrium equations gives
\[
            Y=\tau T+v L/L_0,\qquad
            g=(U Y-\tau J+uW)/W.                               \tag{87}
\]
Indeed substitution in the first identity of (86) yields
$D((G-U^2/W)Y+\tau JU/W)=\tau\partial_\theta J$.
The mean is fixed by $Y_0=v$, $g_0=0$. Away from $c$ all nonconstant multipliers of $D$ in the rectangle are nonzero in the neighborhood, so this determines (87). The right sides extend smoothly through $c$. In the terminal row one would have
\[
            \mu_m=g_m-\frac{Y_m}{b-k} .
\]
Condition (84) is exactly the statement that $Y_m(c)$ can be made nonzero by (85), since $\tau(c)$ and $v$ can be chosen independently. For the first alternative choose $u=1,v=0$.

Now form the actual terminal particular variation by setting $\alpha_m=0$ and solving just its tangential equation, with the actual lower linearized data. The unspecified new tangential amplitude has nonzero pivot even at $c$. The derivative reduction in §2 shows that the resulting radial residual, in the normalization multiplied by $f$ of matching.md, has the form
\[
                  Q h'+B h+O(\|h\|_1),\qquad
           Q=-r F\left(g_m-\frac{Y_m}{b-k}\right),             \tag{88}
\]
with smooth real $Q,B$ near $c$. To verify the order of differentiation, all lower $J,U,W$ variations are algebraic after the tangential solves, as is $J_m$ once the displacement at this row is given. In the relative displacement coordinates the determinant uses $\alpha_r$ and no $\chi_r$. The lower $\alpha_r$ have the bounded-input form above. Thus the terminal tangential solution has the form $A h+O(\|h\|_1)$, with remainder whose first derivative is a smooth multiple of $h$ plus $O(\|h\|_1)$ by the same lower systems. The radial equation uses only these first derivatives after eliminating the determinant. To obtain $Q$, compare the local coefficients with the formal full solve (86). The only highest derivative suppressed by setting $\alpha_m=0$ is $\alpha_{m,rr}$ with coefficient $\mu_m$ on $h'$, together with its corresponding tangential correction. The scalar principal coefficient on $\alpha_{m,rr}$ after tangential elimination is $rF$ by (4) since the terminal new radial displacement equals $\alpha_m$ in the cylindrical frame. This proves (88) off $c$, hence throughout by smoothness. In particular
\[
           Q(c)=0,\qquad Q'(c)=
                  \frac{c^2 f(c)^2 b'(c)}{1+c^2 k^2}Y_m(c)\ne0 .
                                                                    \tag{89}
\]

## 4. Independence from the earlier conditions

Take the differential of the two terminal outputs at the given match. On $(0,c)$ use the real homogeneous test $w$ regular at zero. On $(c,a)$ when $c<a$ use the real homogeneous test with endpoint data giving the nonzero linear trace on the unknown $y$ by the Wronskian. Namely $F(w y'-w'y)$ at $a$ equals that linear trace, up to any fixed sign convention. The Lagrange identity as in (38) in several.md applies on each interval, since the base solutions match and the variations of the coefficients on them are included in (88). All boundary terms at $c$ vanish by (82a) and smoothness of the crossing variations. Taking $\alpha_m$ instead of an absolute radial displacement changes any endpoint trace by terms depending on lower variations, bounded by $O(\|h\|_1)$ there. The same holds for the change of Boozer angles at the design trace. The two differentials are therefore, up to nonzero fixed multiples,
\[
     \int_{\text{its side}} w (Q h'+B h)\,dr+O(\|h\|_1) .       \tag{90}
\]
For completeness only the portion near $c$ needs this coordinate calculation. One may use ordinary shooting on the rest of each side with the bounded data from the cuts. The derivative of the homogeneous comparison vector multiplies a zero mismatch at the base if the inner free constant is chosen to give the matched solution. This is the same freedom used in (57) of negative.md. All remaining regular contributions are bounded by $O(\|h\|_1)$, since $w$ is integrable at $c$.

Integrate by parts for the supported $h$. On either side, with $z=r-c$, the density in (90) becomes
\[
 \begin{split}
 (B-Q')w-Qw'={}&
  \operatorname{Re}\{d\,[B(c)-(1+\nu)Q'(c)] |z|^\nu\}
                  +O(|z|^{1/2}),\\
     \nu&=-1/2+i\sqrt{-1/4-\kappa}.
 \end{split}                                                     \tag{91}
\]
Here $d\ne0$ since a nonzero real test has a nonzero pair of Frobenius coefficients at the crossing. For analytic base coefficients this follows by the convergent series argument of matching.md §4. Smooth coefficients give the same leading expansion with error and its Euler derivative of relative order $O(|z|)$ by diagonalizing in $\log|z|$ after removing $|z|^{-1/2}$, with integrable $O(|z|)$ perturbation and invertible limiting propagator. By reality and (89) the bracket cannot vanish. The density is therefore unbounded on intervals approaching $c$ on the chosen side. Smooth nonnegative bumps of integral one supported on such intervals can make the output arbitrarily large, while all earlier scalar variations and the output from the opposite side stay bounded. This proves that no nontrivial real linear combination of the new outputs belongs to the span of the earlier bounded functionals. If required, subtract the fixed earlier controls of §2 to work exactly in the kernel of the earlier rows.

In particular a finite number of fixed smooth pressure or pitch directions realizes full rank. The usual finite-dimensional implicit function theorem applies to small changes in other data near this match when the regular shots depend smoothly on the chosen data. There is no assertion of a uniform right inverse as the frequency grows or as other crossings approach $c$.

## 5. Nonvacuity near the limiting fundamental crossing

At the fundamental mixed row of matching.md take $c$ near $a_0$ and close profiles with $b(c)=1$, $P(c)\ne0$. Assume the regular match and the same two incoming modes. At the crossing the resonant Jacobian vanishes, so the calculation in [location.md §2](location.md) applies there even if the design radius differs. The choice $J_p(c)=J_p'(c)=0$ and the particular data are local. No zero of the first bend strength at $c$ is needed for (23). Let $v$ in this paragraph denote the additional radial displacement times $r$ from that equation. By $\lambda C_m=P J_m$ and $J_m(c)=0$ we have
\[
        C_m/P=J_m'/b'=\frac{(2-c b')v'}{(1+c^2)b'}
                            \qquad(r=c).
\]
At this point the additional $U_m$ is $-cf v'$, the additional $W_m,J_m$ vanish, and $W_0=f(1+c^2)$. The two lower rows have bounded values of $C_i/P=J_i/\lambda_i$. Consequently the test of (83) at this row is
\[
             T_m=L_0\left[\frac{2 v'}{(1+c^2)b'}+O(1)\right].
\]
Indeed the terms of $L$ above its constant coefficient only multiply the bounded lower data or the identically zero mean inside the parentheses of (83). By (23), $v'/b'=-(1+c^2) f C_p/[2(c f^2 (b')^2-p')]$ with $C_p$ bounded away from zero near $a_0$ by (7). The test is thus nonzero at every sufficiently close such match with negative pressure derivative. This recovers independent profile controls even with support arbitrarily close to either side of the crossing, provided (82a) holds. It includes the ratios $-1$ in matching.md and several.md and all sufficiently small negative shears at a match of (14). For several nearby radii with the same resonant row, the Wronskian tests on an intermediate interval have independent leading cosine and sine coefficients at either end, by the nonzero Wronskian of the test pair. The same localized argument applies to their two bulk conditions.

For a genuinely new slope in a higher chain there is no proof in this argument that (84) always holds. It is a test using the complete matched data at that row. The mere existence of lower smooth coefficients cannot replace it.

## 6. The entire original negative-shear interval

**CLAIM with exact internal checks.** At **every** match of [zeros.md](zeros.md), and more generally at every original on-design match for $-1/40\le e<0$, the pressure direction test $T_m(a)$ is strictly positive for unit positive bend and incident wave normalized to $Y(a)=1$. Thus the original profile is transverse in the space of $f$ profiles at fixed $b,a$ and fixed stress, whether or not the scalar zeros in the shear parameter are simple. This result permits varying $f$ away from the original prescription. The reference pressure derivative remains strictly negative away from zero under sufficiently small fixed compactly supported changes of $f$ in the open disk.

Here $x=a^2$, $B=ab'(a)=2ex$, $w=(rY)'(a)$, $Y(a)=1$. With the notation of §1, direct simplification gives
\[
   \frac{T_m}{L_0}=
    \frac{2[16x^3+68x^2+18x+B(20x^2-27x-13)
                -w(12x^2+2x-B(4x^2+15x+1))]}
            {B(B-x)(1+x)(1+4x)}.                                \tag{92}
\]
Here are derivation details for [testprofile.py](testprofile.py). Use the scaled bend and wave entries of [zeros.md §2](zeros.md), with $H=E/x=0$ at the endpoint and Euler derivative denoted by a dot. In the script $w$ in the calculation stands for the incident $y'$ with $y=rY$. Thus $\dot Y=w-1$ at the endpoint and $\dot w$ is the second wave row in (52) before the factor $x-U$. The entries $J_s,W_s,U_s,Z_s$ are exactly the product entries `Js,Ws,Us,Zs` of that table. Let $y,t$ temporarily denote the mixed particular radial and real tangential amplitudes multiplied by $r$. The equalities $J_m=W_m=0$ and $\dot J_m=0$, with $\dot W_m=B U_m$, give
\[
       y=-W_s/2,\qquad
       \dot y=\frac{-\dot W_s-2 B y+B(J_s+U_s)}{2-B},\qquad
       t=(J_s+\dot y)/2 .
\]
Indeed $xJ_m=J_s+\dot y-2t$, and $W_m/f=W_s+2b^2 y-4b(b-1)t-(1+x b^2)J_m$ before evaluation at $b=1$. The particular $U_m/f$ is $u_m=U_s+2y-2t$ at the endpoint and
\[
      a C_p/f=-2(Z_s-2t)-\dot U_s-2 B y-2\dot y
                      +4 B t+2x(1+B)u_m/(1+x) .
\]
Here the $\dot t$ terms cancel and $C_p$ means the coefficient for the particular displacement. The additional matched contribution to $T_m/L_0$ in §5 is $2 v'/((1+x)b')=-(a C_p/f)/[B(B-x)]$ by (23). The remaining terms are the negative particular mixed coefficient of $JU/W$, plus the product of each lower coefficient of $L/L_0$ with the other lower coefficient of $C/P-JU/W$. For the latter use $C_i/P=J_i/\lambda_i$. The script performs the rational substitution and checks (92). It also compares the formula on twelve exact rational jets to a direct dot-product calculation with the value and first derivative of the radial equation enforced.

We verify the sign without evaluating the wave at a matching zero. Along the regular wave use $w=r y'/y$ with $y=rY$ again. It tends to 1 at zero and remains finite by the positivity argument of zeros.md. Write $M=1+4r^2$, $B=2er^2$, $g=b-2$, $D=1+r^2 b^2$ and $V_1$ for the wave potential. Its Riccati equation is
\[
      r w'=\frac{M r V_1}{f^2 g^2}
        +\left(\frac{4r^2 b(b+B)}D-\frac{2 B}g+
                                    \frac{8r^2}M\right)w-w^2 .
\]
The strict upper barrier $w_+=5+2r$ has $r w_+'$ larger than this right side at $w_+$ throughout the disk. At $8\le x\le18$ the numerator bracket of (92) evaluated at $w_+$ is strictly positive and the coefficient of $-w$ is positive. The barrier therefore implies (92) is positive since $B<0$. Both strict inequalities involving $w_+$ are checked by interval subdivision in the script. The box is $0\le r\le\sqrt{18}$, $-1/40\le e\le0$, $0\le t\le1$ with $b=1-e(1-t)(18-r^2)$ covering all $r^2\le a^2\le18$. The second test is required on every box not certified below $r^2=8$. The 128-bit Arb calculation terminated in 8186 boxes. Reproduce with `swarm/sw run X150 swarm/X150/testprofile.py`, output [testprofile.txt](testprofile.txt).

Finally (16) of original.md gives (82a). The stress derivative at fixed $a,b$ in a compactly supported $\dot f=f h$ is $2\int_0^a r f^2(r^2 b^2-2)h\,dr$, nonzero on some such input. This row is bounded by a constant times $\|h\|_1$. By (90)–(92) the axis condition has an independent differential on these same directions. Hence at each of the five or more exceptional shears **one can keep the shear and design radius fixed**, vary pressure and restore both stress and matching by two profile controls in a neighborhood. In particular the original profile at each match lies on a local family of arbitrarily high finite dimension of second-order fits, by allowing further independent compactly supported profile changes and using the two pivots. All other quadratic responses stay nonzero by continuity at each fixed reference. This is a statement about second-order coefficients.
