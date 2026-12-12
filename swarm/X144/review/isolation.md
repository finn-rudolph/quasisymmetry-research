# Two extensions of the transverse constructions

**Referee proposals, CLAIM, 12 Dec 2026.** These need a fresh check. They play no part in my grades for X144. I use the two closed-line fields in [transverse.md](../transverse.md) and [phase.md](../phase.md) and their proven estimates. Here $u=m^{-2/3}$ and the angular variables are $(s,t)$ of those files.

## 1. Isolation even with changes of flux surfaces

**Proposed result.** In either transverse family, take $m$ sufficiently large as there, and for the second family first fix the phase parameter $\beta$ sufficiently small and nonzero. One can choose a positive exterior collar so that the design torus is the **only** embedded invariant torus in the enlarged tube on which a nonconstant angular Boozer profile is possible, allowing other helicities and other foliations. This would exclude two leaves or a shell for these fields.

### Two invariants on the disk of closed lines

The action vector $Y=B/|B|^2$ is $X_\tau$. Its least return is $2\pi$, and $|Y|^2=h$. Define
\[
 P_u=(\Pi h-1)/u,\qquad
 A_u(y)=\frac{2}{u}\Pi(F e^{-it}),\qquad F=\frac{\log h}{2u}.
\]
Thus $P_u$ is an affine function of the least magnetic period and $|A_u|$ is the modulus of a Fourier coefficient in action time, independent of time origin. The cell average here extracts the same coefficient as a full action average with $e^{-im\tau}$.

An invariant embedded torus in the product is saturated, and meets $\tau=0$ transversely in a single embedded circle by connectedness. On a transverse Boozer torus the straight field in action time has constant angular velocity, and the strength is a profile of a linear phase with nonzero velocity. Thus every line has the same $h$ up to action shift. Both $P_u$ and $|A_u|$ must be constant on that circle. On a resonant torus $A_u$ must vanish there. These tests use no derivatives of any chosen foliation.

### The limiting signal is the harmonic extension

On the entire Cartesian closed disk,
\[
 P_u\longrightarrow r^2,\qquad A_u\longrightarrow A_\infty=\mathcal H(E/a),
\]
where $\mathcal H$ is ordinary harmonic extension and $a=\widehat E_1$. Convergence holds at least in $C^8$. Indeed the $O(u)$ map bounds through 180 derivatives allow extraction of subsequences of the divided differences. The first-order seed contribution to the time-one amplitude of $F$ divided by $u$ is $r e^{is}$, since the other term $-r^4/4$ is independent of time. The correction is the same amplitude of $y\cdot\eta+Tv$. In the limiting bulk solve the oscillatory $\eta$ is a harmonic gradient by divergence and curl, and $v$ is harmonic by the gradient equation. The Euler operator $y\cdot\nabla$ preserves harmonicity. The boundary data of the total amplitude converge to $E/a$ by the exceptional row. Harmonic uniqueness identifies every subsequence. The period assertion follows directly from $h=e^{2uF}$. This reasoning does not need differentiability in $m$.

Normalize $P_u$ by subtracting its minimum and dividing by its boundary value minus that minimum. The boundary value is constant by the prescribed profile. Strict convexity and the outward derivative give a unique interior minimum $c_u\to0$. There are Cartesian diffeomorphisms $\Phi_u$ of the closed disk tending to identity in $C^5$ in which the normalized function is exactly $r^2$. For detail, near $c_u$ the normalized function in $v=y-c_u$ is $v^t H_u(v)v$, where $H_u$ is the Hessian integrated along the segment against $1-t$, and tends to identity in $C^6$. Invert $v\mapsto H_u(v)^{1/2}v$ there and add back $c_u$. Cut the difference of this inverse chart from identity to zero outside a fixed small ball. The resulting near-identity map is a disk diffeomorphism. Away from the central ball the composed function has uniformly positive radial derivative, so reparametrize the rays there to obtain exactly $r^2$. This last change agrees with identity on their overlap. It extends just past the unit circle by the collar, for each fixed $m$. All noncentral contours in the resulting disk are connected. The chosen torus is $r=1$.

### Testing all the contours, including the two ends

Set
\[
 M_k(r)=\langle |A_u(\Phi_u(r e^{is}))|^2\cos(ks)\rangle_s .
\]
For a $C^k$ scalar on the disk this angular moment is bounded by its $C^k$ norm times $C_k r^k$, by subtracting its Taylor polynomial at zero of degree $k-1$. Also $M_k(1)=0$ exactly. Thus if the limiting moment has fixed sign and magnitude at least $c r^k(1-r)$ for $0<r<1$, the same bound with $c/2$ holds for large $m$. Apply the Taylor estimate to the difference for $r\le1/2$ and the first derivative estimate backwards from $1$ otherwise. The derivative at $1$ is nonzero, so a sufficiently short exterior collar excludes all additional zeros there too.

For [transverse.md](../transverse.md) use $k=2$, $a=1/5$, $w=r e^{is}$. Direct harmonic extension gives
\[
 A_\infty=w+\frac{(1/a-a)\bar w}{1+a\bar w^2},\qquad
 |A_\infty|^2=r^2\frac{1+K^2+2K x}{1+b^2+2b x},
 \quad b=a r^2,\quad K=b+1/a-a,\quad x=\cos(2s).
\]
The derivative in $x$ is $2r^2(K-b)(1-bK)/(1+b^2+2b x)^2$. Here $1-bK=(1-r^2)(1+a^2r^2)$. Pair $x$ and $-x$ in the average, or subtract the value at $x=0$ before multiplying by $x$. This proves the lower bound. Moreover $K>1$ throughout, so the only zero of $A_\infty$ is the origin and it is simple as a map of real planes, since the derivative there is $w\mapsto w+(1/a-a)\bar w$.

For [phase.md](../phase.md) use $k=5$ and first multiply the limiting signal by $a$. Its expansion in $C^5$ is
\[
 a A_\infty=\bar w^4+\tfrac{\beta}{2}(w-\bar w^9)+O(\beta^2).
\]
This follows by expanding $e^{-4is+iz}$ on a fixed strip and extending termwise. The fifth cosine moment of its squared modulus is
\[
 \tfrac{\beta}{2}r^5(1-r^8)+O(\beta^2 r^5(1-r)).
\]
The error bound follows by the same two-end argument since the boundary modulus is identically one. This gives the required bound after fixing sufficiently small nonzero $\beta$.

All zeros of the second limiting signal are also simple. Its allowed indices give $a A_\infty=a w+c\bar w^4+O(|\beta|r^6)$ with $c=1+O(\beta^2)$ and derivative error $O(|\beta|r^5)$, by the strip expansion. No zero is possible at $r^3\ge3|a|$ for small $\beta$. On setting $w=|a|^{1/3}\xi$ and dividing by $|a|^{4/3}$ one gets a $C^1$-small perturbation of $\operatorname{sign}(a)\xi+\bar\xi^4$ on $|\xi|\le 3^{1/3}$. The origin and the five unit-modulus zeros have real Jacobian determinants $1$ and $-15$, respectively. Outside small neighborhoods of these points the modulus is bounded below. This proves simplicity.

In either case $C^1$ closeness and compactness therefore preclude a circle of zeros of $A_u$, also on a short collar because its boundary modulus is positive. This excludes resonance. The moment argument excludes every other transverse torus. The collar in the flux-spacing construction can be reduced before choosing its supported cutoff.


## 2. A possible answer to Question 3.a with transverse QH

**Additional referee CLAIM.** For one sufficiently large fixed $m$, the first construction admits smooth families of arbitrarily large finite rank through one field, even modulo rigid motions, keeping the pair $(1,2m)$, constant pressure and zero shear. The tube can move. This would address the smooth-family formulation of Question 3.a for constant pressure. It makes no local manifold assertion for the whole solution set.

### Add freely chosen higher harmonics

Keep the phase of [transverse.md](../transverse.md). For any $d\ge1$, add to the prescribed right side of its (3)
\[
 u\sum_{\ell=2}^{d+1} p_\ell\,\operatorname{Re}\big(e^{i\ell t} E(s)^\ell\big)
\]
with real parameters near zero. These are harmonics in the same Boozer phase. Use the reflection $(y,t)\mapsto(Sy,-t)$ with $S=\operatorname{diag}(1,-1)$, under which $U$ transforms by $S$ and $Z$ changes sign. The equations preserve this symmetry with $d(s)$ in the gauge even and $A$ real, as one sees from (1) and $E(-s)=\overline{E(s)}$. Average the correction with its reflected image on symmetric data, using the same choice for every family. The smoothing commutes with this reflection. Thus $A>0$ at the base for large $m$ by (11), and remains positive for each small real parameter neighborhood.

The added term is independent of all unknowns, so the same right inverse, derivative error and Taylor bounds work. On a complex parameter polydisk require the sum **without** $u$ to have norm at most one through order 20000 on the initial strip. This is possible for each finite $d$ at the same width. Complexify the real-linear operations, continuing each real-part prescription by its two Fourier terms and the two real components of the amplitude by separate complex variables. Reflection averaging is extended linearly. The small coefficient estimates and series bounds in the spin inverse use absolute norms and the same fixed reference operator. The energy estimate uses only the fixed real $\kappa=u$ in that operator. Consequently the induction of [spin-iteration.md](../spin-iteration.md) up to order 20000 holds on these polydisks with the same sufficiently large $m$. At higher fixed orders allow constants depending on $d$ in the direct residual bound, since the added data there have finite norms. The high recurrence and interpolation still give uniform convergence in each fixed derivative norm on each such polydisk.

Holomorphic dependence at a linear step follows first in the weighted Hilbert norm from the fixed reference solve, the algebraic mean inverse and the uniformly converging perturbation series. On smaller strips the derivative estimates give locally uniform bounds through every finite order. Testing the weak solution against smooth functions gives the Cauchy formula there, which also holds in each lower smooth norm by the bounds, compact embedding on smaller strips and uniqueness of distributional limits. Thus smoothing and the next evaluation preserve holomorphic dependence. The uniform limit has the same property. The radial power series of [collar.md](../collar.md) works uniformly for traces near the base on a fixed smaller strip, with coefficients holomorphic in the parameters. Its denominators are separated from zero at the base and the same majorant works on a ball there. Choose the collar at the base with room for this and for §1, and then shrink parameter neighborhoods. For real parameters the maps and fields are smooth in the parameters, including in spatial coordinates on compact subsets of the common interior by the smooth inverse function theorem. The field at $p=0$ and its enlarged domain are independent of $d$.

The same ray construction realizes the angular spacing. The period is constant on the selected leaf by translation of the full waveform, and the winding argument against symmetry still works since the nonconstant analytic waveform has only isolated critical phases. The exclusion of other tori in §1 persists for fixed $m$ and sufficiently small parameters. The endpoint zero of $M_2$ is exact, its slope remains nonzero, and its interior lower bound persists by $C^2$ closeness in the period chart. The zeros also remain isolated by the same derivative test.

### Distinguish physical fields and measure the rank

For a point $x$ on the selected torus let $\Phi^\tau$ be the flow of $Y=B/|B|^2$ and put
\[
 a_\ell(x)=2\left\langle
     \frac{\log |Y(\Phi^\tau x)|^2}{2u}e^{-i\ell m\tau}
                         \right\rangle_{0\le\tau\le2\pi}.
\]
There $a_1=A e^{i\lambda(x)}$ and $a_\ell=u p_\ell e^{i\ell\lambda(x)}$ for $\ell=2,\ldots,d+1$. Thus
\[
 \mathcal I_\ell=\frac1u\operatorname{Re}\left[
       a_\ell\left(\frac{\overline{a_1}}{|a_1|}\right)^\ell\right]
       =p_\ell .
\]
These numbers are independent of starting point and are invariant under rigid motions. By isolation any congruence of the fields on these tubes takes one selected torus to the other, since it transports the Boozer coframe and any witnessing foliation. Hence no two parameter vectors give congruent fields.

One can read off the same rank locally without assuming smooth dependence of an abstract choice of torus. Use the base period chart near its unit circle. Choose two fixed radial arcs there on the physical section $\tau=0$ at angles where the radial derivatives of $|A_u\circ\Phi_u|^2$ differ. They exist since $M_2'(1)\ne0$. For fields near the base on a compact neighborhood of the design torus use the same finite-time integral for $a_1$ and the finite-time average of $|Y|^2$ for the period divided by $2\pi$. Along either arc solve for the point where this last average equals a common specified value near its base value. Both derivatives along the arcs are nonzero and equal at the base by the chart construction. Vary the common value to impose equality of $|a_1|^2$ at the two points. The derivative of this last equation is nonzero by the chosen arcs. These three scalar solves are locally unique and differentiable by finite-time ODE dependence and the implicit function theorem. They also apply to sufficiently small rigid images of the family. The actual nearby design torus intersects both arcs and supplies exactly this solution, since on it both averages in the test are constant. Evaluate $\mathcal I_\ell$ at the first point. On the family the resulting Jacobian is identity and on rigid motions of the base the derivatives are zero. Thus even the infinitesimal variations are independent modulo rigid motions. The construction uses neither the outer boundary as an observable nor changes in the flux label as parameters.
