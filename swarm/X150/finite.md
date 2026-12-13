# An exclusion for exact small bends with no differentiability in the bend

**CLAIM.** For a generic fixed sufficiently small negative shear on the original branch, there is **no sequence of exact equilibria** as below. The wave amplitude can be larger or smaller than the bend by arbitrary fixed powers. The proof uses differentiability in space only. All frequencies are allowed, including modes crossing arbitrarily close to the axis. It is a local exclusion in a specified class of approaches to a cylinder. In particular it gives no general obstruction for an individual curved equilibrium.

## 1. Hypotheses and conclusion

Use [estimate.md §1](estimate.md) with $b_*=1-\eta(r^2-a_*^2)$, $f_*=(1+r^2 b_*^2)^{-1}$ on the first stress root. Fix sufficiently small $\eta>0$. Assume a sequence of exact smooth equilibria in the cell chart of [matching.md §1](matching.md) with the following properties.

1. The bend $\delta>0$ tends to zero. The profiles $a,b,f$ converge smoothly to $a_*,b_*,f_*$, subject to (59), including convergence of the two displayed profile quotients. In particular $b(a)=1$ exactly. The actual pressure is any flux function. The pressure entering (59) need only be the reference cylinder pressure. The physical closure convention, when imposed, is $2/\delta$ integral.
2. The Cartesian section map is the identity plus $u$ on the inner disk and has the two normalizations in estimate.md. The displacement tends to zero in $C^0$ and is bounded in each fixed spatial $C^l$ norm. The polar mean normalization uses the freedom to prescribe the mean section radius and the origin of section angle on each labeled circle. The center condition fixes the time-averaged center of the section at the magnetic axis. These are assumptions on the chart in which the profiles are tested. There is no assumption that the pressure or pitch of a fixed physical field can be changed to meet them.
3. The exact strength trace $S=|B|^2/2$ on the circle at $a$ has the form
\[
              S^B=\overline S+h(\theta_B-2t_B)
\]
with $h$ of zero mean. Put $A=|\widehat h_1|$. For some constants $C<\infty$ and $P\ge1$ assume
\[
        \|h\|_{C^0}\le C A,\qquad
             C^{-1}\delta^P\le A\le C\delta^{1/P}.              \tag{67}
\]
Thus the fundamental is a visible part of the QH trace. There is no bound on Fourier support. The conclusion also holds if this hypothesis is imposed on the nonconstant strength itself before squaring, since the mean strength tends to a positive constant and the quadratic remainder then has size $O(A^2)$.

Then the reference shear must satisfy
\[
                        M(-\eta)=0 ,                            \tag{68}
\]
where $M$ is the actual forced axis matching scalar in [original.md §1](original.md). Thus all but a discrete set of these shears are excluded. If no sequence exists, this gives an exclusion for all sufficiently small bends with the stated asymptotic controls, by the sequence criterion.

## 2. Linear and nonlinear equations

Use the physical force covector pulled back to the reference Cartesian section. Its part with nonzero joint polar frequency is independent of the actual pressure, because the pressure contributes only $-p'(r)dr$. Thus in linearizing one can use the balanced reference pressure $p_c$ at the **current** $b,f$. Write $\mathcal L u$ for the transverse linear force, $\mathcal T u$ for the linear strength trace in labels, and $e_b,T_b$ for the first explicit metric variations at the unperturbed section. These linearized quantities are exactly those used in (60) and in matching.md. With means discarded, the actual equations are
\[
 \begin{split}
     \mathcal L u&=-\delta e_b-\mathcal Q(\delta,u),\\
     \mathcal T u&=-\delta T_b-\mathcal R(\delta,u)
                       +h(\theta-2t+\omega) .
 \end{split}                                                     \tag{69}
\]
Discard the polar mean on the entire right sides as well. Here $\mathcal Q,\mathcal R$ start at degree two in $\delta,u$. The shift $\omega=(b(a)-2)F_b/A_p$ uses the zero-mean tangential primitive and mean $W$ of [value.md](value.md). Constant angular choices can be incorporated into $h$.

Use the frequency indices $p=j+n/2$, $q=-n/2$. Denote the projection onto $p\ne0$ by $D$ and onto $q\ne0$ by $N$. For displacements and covectors use these indices in the polar frame. For scalars use ordinary angles. Both projections act boundedly on each $C^l$ norm. Indeed the discarded subspace is obtained by averaging a rotation and time shift, acting on the section and on the vector components together, or by time averaging alone. These same operations may be used for any fixed frequency or fixed $q$. The operators in (69) preserve indices at the linearization. The explicit first bend has $(p,q)=(\pm1,0)$. Metric factors of higher order can be counted by assigning the two such frequencies to the bend parameter, since the only explicit angular factors breaking planar rotation are from $\delta x_1$ and its derivatives. In particular, with $\delta=0$ and $Du=0$ all the nonlinear expressions also have $p=0$. With $Nu=0$ they are independent of time, including at nonzero bend.

Here are specific bounds used from these equations. Take $K$ of (60), and choose a fixed $l$ sufficiently large compared with $K$, also at least 5. In this proof write $|u|_l=\|u\|_{C^l}$. Let $t=\delta+|u|_l$, $d=\delta+|Du|_l$, $v=|Nu|_l$, and $H=|h|_l$. Then in $C^K$ the pair $(\mathcal Q,\mathcal R)$ has size $O(t^2)$, its $D$ part has size $O(td)$ and its $N$ part has size $O(tv)$. The shifted target has size $O(H)$, its $D$ part has size $O(H d)$ and its difference from the unshifted target has size $O(H t)$.

For details, the physical force uses smooth Cartesian operations with at most two derivatives and the field strength uses one. The denominators remain separated from zero. Their second derivatives as maps on a small fixed $C^l$ neighborhood are bounded in $C^K$, and likewise the third derivatives for use below. Apply differences from $(0,(1-D)u)$ or $(\delta,(1-N)u)$, using the two invariances and the quadratic vanishing. The same bounded derivative statement holds for the primitive on the design circle. For an extension off solutions one can take the zero-mean inverse angular Laplacian applied to the divergence of $(U,W-bU)$, equal to the primitive when the form is closed. This costs at most a fixed number of derivatives by the Fourier series, preserves indices, and the denominator $A_p$ stays positive. Hence $\omega$ is $O(t)$ in $C^K$ and differs by $O(d)$ from a function of the helical argument alone. The chain rule proves the target bounds. In addition $h$ is uniformly bounded in every fixed higher norm by the actual trace equation and the inverse angle diffeomorphism close to identity. This follows from the spatial assumptions and interpolation, without any uniform assumption on a bend derivative.

## 3. Recovering the two leading factors

We detail the size argument because the desired mixed row can be much smaller than the quadratic remainder in either variable taken alone. For any $\alpha<1$ arbitrarily close to 1 and fixed $l$ as above,
\[
     |u|_l\le C_\alpha \|u\|_w^\alpha,\qquad H\le C_\alpha A^\alpha,    \tag{70}
\]
and the first inequality holds also for our projections and differences from uniformly smooth functions. To see it, with $m>l$ large compare the value near zero to a point of radius at least $\rho$ along a radial segment. This bounds the supremum by $\|u\|_w/\rho+2\rho |u|_1$. Optimizing over small $\rho$ gives $|u|_0^2\le C\|u\|_w |u|_1$ (enlarging the constant for the largest $\rho$). Ordinary interpolation $|u|_j\le C_m |u|_0^{1-j/m}$ for $j=1,l$ on the uniformly scaled disks gives the first bound with exponent $(m-l)/(m+1)$. These interpolation inequalities also follow by Taylor differences along a fixed finite set of inward directions spanning each derivative order, at step $|u|_0^{1/m}$. For $h$ use ordinary interpolation on the circle and (67).

Set $T=\|u\|_w$, $D_0=\|Du\|_w$, $N_0=\|Nu\|_w$ and $\beta=1/P$. By (60),(69),(70),
\[
 \begin{split}
 T&\le C(\delta+A^\alpha+T^{2\alpha}),\\
 D_0&\le C\delta+C(t+H)(\delta+D_0^\alpha),\\
 N_0&\le C A^\alpha+C t N_0^\alpha .
 \end{split}
\]
Thus $T=O(\delta^{\beta\alpha})$ since $T\to0$, and $t+H=O(\delta^{\beta\alpha^2})$. For $\alpha$ sufficiently close to 1 put $\gamma=\beta\alpha^2$. The last two inequalities give
\[
        D_0=O(\delta),\qquad N_0=O(A^\alpha),\qquad
                  d=O(\delta^\alpha),\quad v=O(A^{\alpha^2}).     \tag{71}
\]
Indeed in either scalar inequality $z\le C b_0+C\delta^\gamma z^\alpha$, either $z\le2C b_0$ or $z\le(2C\delta^\gamma)^{1/(1-\alpha)}$, and we choose $\gamma/(1-\alpha)>P+2$.

Let $u_b$ denote the first-order bend for the actual reference profiles, with center fixed, **including** the cosine factors and with its actual stress trace, and let $u_h$ be the complex wave displacement at $(1,-2)$ with unit trace. Both are uniformly smooth and converge smoothly to the corresponding starred solutions, by the axis argument of estimate.md and regular continuation. Write $P_{-2}$ for projection to time frequency $n=-2$ and $h_1=\widehat h_1$. Then
\[
 \begin{split}
     \|Du-\delta u_b\|_w&=O(\delta^{\gamma+\alpha}),\\
     \|P_{-2}u-h_1 u_h\|_w&=O(\delta^\gamma A^{\alpha^2}).
 \end{split}                                                     \tag{72}
\]
For the first estimate apply (60) to (69) after subtracting the first bend. The first bend trace is disposable in (60), so the rate at which the stress approaches zero is immaterial. For the second estimate the unshifted target at $n=-2$ is exactly the fundamental. Use the bound for the difference from the unshifted target and the $N$ bound on the nonlinearities.

Take $\alpha$ still closer to 1 if needed. Interpolating (72) gives, in $C^l$,
\[
     Du=\delta u_b+O(\delta^{1+\beta/2}),\qquad
     P_{-2}u=h_1 u_h+O(A\delta^{\beta/2}).                       \tag{73}
\]
Indeed $\alpha(\gamma+\alpha)>1+\beta/2$ and $\alpha\gamma-P(1-\alpha^3)>\beta/2$ are strict in the limit $\alpha\to1$. We can also arrange $P(1-\alpha^2)<\beta/4$. This derivation uses a finite number of spatial derivatives depending on $P$ and the reference shear. In particular the uniform bounds of every order may be replaced by sufficiently high finite ones.

## 4. The mixed force and the range condition

For the Fourier row $(j,n)=(2,-2)$, i.e. $(p,q)=(1,1)$, the nonlinear part $\mathcal Q$ divided by $\delta h_1$ converges in $C^K$ to the mixed force of the **two starred linear solutions**. Here the explicit bend metric is included with $u_b$, and $u_h$ has unit strength trace. To prove this, decompose the inputs to the quadratic and higher terms into the three disjoint sets
\[
  \{q=0,p\ne0\}\ \text{including the bend},\qquad
  \{q\ne0,p=0\},\qquad \{q\ne0,p\ne0\}.
\]
Their $C^l$ sizes are respectively $O(\delta)$, $O(A^{\alpha^2})$, $O(\delta^{1+\beta/2})$, and the third is also $O(A^{\alpha^2})$, by (71),(73). Each product entering this row must contain **distinct** factors bearing a nonzero $p$ and a nonzero $q$. Indeed if a factor carries both, every other input carries at least one since the polar mean was removed. A quadratic contribution involving $q=0$ uses precisely time frequency $-2$ for the other factor. Hence (73) gives the stated limit for these terms. The remaining quadratic terms must contain a member of the third set and another time-dependent term. They are bounded by
\[
            C\delta^{1+\beta/2} A^{\alpha^2}=o(\delta A)
\]
by (67) and the choice of $\alpha$. All terms of degree three and above are bounded together by $C\delta A^{\alpha^2}t=o(\delta A)$ using the two distinct factors. Here the force has a convergent power series in the small $C^l$ inputs with values in $C^K$, directly from the determinant, inverse metric factors and products with at most two derivatives in Cartesian variables. Thus the estimate on the sum follows by a geometric majorant, also allowing the finite choices of sets for each factor. The frequency argument uses rotation equivariance of these derivatives, or the polar frame with constant connection coefficients for angular differentiation. It does not charge an angular derivative per input.

For the actual mixed row, (69) gives a smooth solution of the linearized force equations with forcing $e=-\mathcal Q$ in that row. Eliminate the tangential part as in (61). Let $w$ denote the regular homogeneous solution normalized by $w/r^2\to1$ at zero for the current profiles. Necessarily
\[
                       \int_0^a w g\,dr=0 .                     \tag{74}
\]
Indeed the boundary term in the Lagrange identity is zero at the regular axis and also at $a$. To check the latter uniformly, for $z=a-r$ the system for $(w,z w_z)$ is regular singular with limiting eigenvalues of real part $-1/2$ and nonzero imaginary parts by (16) of original.md and the profile closeness. Thus $|w|+|zw_z|\le C z^{-1/2}$ near the crossing. To see the bound directly in $\log z$, the constant matrix exponential after extracting the scalar growth is uniformly bounded for positive and negative times by diagonalization, and the error is $O(z)$, integrable in $\log z$. Initial data at a point a fixed distance from the crossing are uniformly bounded by the axis solution and ordinary continuation. The factor $F$ in the boundary term has a double zero and the actual solution is smooth for each bend, proving (74). No derivative bounds on the unknown mixed solution divided by $\delta h_1$ are required here.

The elimination forming $g$ from $e$ is continuous from $C^K$ to $C^0$ for this fixed row, including at zero because $D_j^{-1}=r^2/(4+4r^2)$. Divide (74) by $\delta h_1$ and take the limit using the integrable endpoint bound, smooth convergence on closed interior subintervals and uniform regularity at the axis. This is exactly the forced mixed range condition for the starred profiles. In fact subtracting the tangential particular solution with zero radial part gives the right side $\mathcal R$ of (15) of original.md in the sign convention of (61). At this degree the pulled-back force and the residual multiplied by $J$ agree, since lower force coefficients vanish. The actual positive bend coefficient $1/2$ and the normalization of the fundamental by strength multiply the test by nonzero constants only. Integrating the Lagrange identity for the regular inner and the regular outer inhomogeneous shots separately identifies the limiting integral with their Wronskian mismatch up to sign. This proves (68).

Nothing here establishes that the discrete zeros in [zeros.md](zeros.md) admit exact continuations. Superpolynomial separation of wave and bend scales, concentration into a waveform with relatively vanishing fundamental, displacement sequences without spatial control, slow detuning beyond the extension below, and other profile classes require further arguments.

## 5. Allowing detuning and general profile changes

There is a second version of this theorem. Drop (59) **for the actual profiles**, even $b(a)=1$, and allow an arbitrary mean displacement. Instead assume convergence to the reference data at any fixed positive power rate in spatial norms. More precisely, work on the fixed disk $r\le a_*$, by radial rescaling if necessary and adjusting $f$ by the change of reference area, so the design torus has label $a_*$. Write the actual section as the identity plus $u_0+u$, where $u_0$ is the joint polar mean. Impose the same uniform spatial bounds and convergence on $u$ as before, with the center normalization. Require for some $\mu>0$
\[
           |u_0|_l+|b-b_*|_l+|f-f_*|_l=O_l(\delta^\mu)
                                                                    \tag{75}
\]
for all fixed $l$. Finitely many sufficiently high norms again suffice. The actual profiles need only be smooth, with $p$ any flux function. In particular they may change the order of vanishing of the reference pressure gradient at zero. The center normalization can also be relaxed by subtracting a time-independent translation from the section. It leaves all zero-bend force and trace expressions unchanged and enters the metric through $1+\delta(x_1+u_{\rm trans,1})$. If the translation is $O(\delta^\mu)$ this has the same error bounds below. No translated mode is counted in $u$.

Use (60) only at the **fixed** starred profiles. In (69) linearize about these, with $e_b,T_b$ fixed there as well. The extra errors consist of
* a pure bend term of size $O(\delta^{1+\mu})$ in the first bend pair, from changing the coefficient of the explicit bend,
* a linear operator on $u$ of size $O(\delta^\mu)$ from $C^l$ to $C^K$ preserving each frequency,
* changes of size $O(\delta^\mu)$ in the coefficients of the terms of degree two and higher, with the same product bounds and index rules.

These follow by holding the mean data as coefficients. At $\delta=0$ they are equivariant under rotation and time shift. Their pure force and trace are means, and the explicit linear metric perturbation carries only the first bend indices. The primitive of the mean data vanishes, so no independent angular shift enters. The constant change $\delta u_{\rm trans,1}$ if used can be included in the mean metric from the start.

In the proof of (71), the first bound on $T$ acquires $C\delta^\mu T^\alpha$. Absorb as before by taking $\alpha$ closer to 1. In the remaining estimates replace $\gamma$ by $\min(\mu,\beta\alpha^2)$ and replace $\beta/2$ in (73) by $\min(\mu,\beta)/2$. The same strict exponent inequalities work for $\alpha$ sufficiently close to 1. The quadratic limit in §4 is unchanged, and higher terms are still $o(\delta A)$. It remains to bound the linear error on the particular mixed component $u_m$, $m=(2,-2)$. For this component the unshifted target vanishes. Its shifted trace contribution is $O(\delta A^\alpha)$ by the $D$ estimate and (73). The nonlinear part of the trace at this component is $O(\delta A)$ by the very same product argument as for force. Apply (60) to this one mode and set $Z=\|u_m\|_w$. This gives
\[
             Z\le C\delta A^\alpha+C\delta^\mu Z^\alpha .
\]
Choose $\mu/(1-\alpha)>P+2$ to obtain $Z=O(\delta A^\alpha)$. The actual linear error is then bounded by $C\delta^{\mu+\alpha} A^{\alpha^2}=o(\delta A)$, since $\mu+\alpha-1-P(1-\alpha^2)>0$ for $\alpha$ sufficiently close to 1. This proves (74) in the limit for the fixed operator and hence (68) without any assumption of exact rational pitch at nonzero bend. The Wronskian is tested on the reference disk. There is no need for an estimate at an irrational boundary pitch.
