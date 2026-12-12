# A filled force-free cable with a resonant QH torus

**CLAIM for review.** For all sufficiently small $\epsilon>0$ there is a smooth embedded solid torus with a smooth nonvanishing force-free field, with all lines closed, and a smooth foliation around a regular axis. On an interior leaf its strength is a nonconstant function of $\vartheta_B-3\varphi_B$ in the physical marking. The transform is 3. No nonzero Euclidean Killing field preserves the field on this tube. This gives the **resonant** version of the one-torus assertion. No finite two-term coefficient works on this torus.

The idea is to perturb a thin tube on a *multiple cover* of the circular vacuum. The amplitude needed to separate the strands is comparable to the minor radius. The perturbation is large in that sense. However its effect on the metric used to solve the field equations is small. This permits use of an analytic-strip boundary inverse related to [X141](../X141/proof.md). New issues include enforcing return without reflection, allowing a field-aligned current, the shrinking aspect ratio, both signs of meridional modes without parity, and continuing through a characteristic surface.

This file gives the geometry and reduction. [inverse.md](inverse.md) and [bulk.md](bulk.md) give the linear estimates. [iteration.md](iteration.md) constructs the solution on the closed disk. [collar.md](collar.md) continues it. All smallness bounds are existence bounds.

## 1. Equations with free time averages

Use a unit label disk $D$ with Cartesian coordinates $y$, polar coordinates $(r,s)$, and an action coordinate $\tau$ of period $4\pi$. Subscripts on $X$ denote partial derivatives, holding the other coordinates fixed. Put
\[
 V=X_\tau,\quad h=V\cdot V,\quad F=\frac{\log h}{2\epsilon},\quad
 b_i=\frac{V\cdot X_i}{\epsilon^2 h},\quad
 \mu=\log\frac{\det(V,X_1,X_2)}{\epsilon^2 h}.
\]
Use the holomorphic continuations of the real branches. Let $P$ average over $\tau$ and $Q=1-P$. Solve
\[
 Q b=0,\qquad Q\mu=0,\qquad Q F|_{r=1}=0.                 \tag{1}
\]
Only the last equation is a boundary equation. Write $R(\tau)$ for the orthogonal matrix with columns $e_R(\tau),-e_z,e_\phi(\tau)$ in cylindrical notation. To fix mean displacements also impose
\[
 P[R^t (X-X_*)]=0,                                      \tag{2}
\]
where $X_*$ is the finite approximate solution below, and superscript $t$ on a matrix means transpose.

For an embedded solution, set $B=V/h$. Its covector is $d\tau+\epsilon^2 b$ and its flux two-form is $\epsilon^2 e^\mu dy_1\wedge dy_2$. Thus
\[
 \operatorname{div} B=0,\qquad \operatorname{curl} B=
 e^{-\mu}(\partial_1 b_2-\partial_2 b_1)B .
\]
Take pressure constant. Magnetic travel time has element $h\,d\tau$. A section at constant $\tau$ has identity first return, even though different lines can have different magnetic periods.

## 2. Starting geometry and finite approximations

Use the shorthand $R(u,q)$ for multiplication of $(u_1,u_2,q)^t$ by $R(\tau)$. Take
\[
 c=4(\cos(3\tau/2),\ \sin(3\tau/2)+\tfrac14\sin(5\tau/2)),\quad
 q'=-c_1,\quad Pq=0,\quad d=c'-(q,0),\quad p=-d\cdot y .
\]
The starting map is
\[
 X^{(0)}= e_R+\epsilon R(y+c,q)+\epsilon^2 R(0,p).
\]
Indeed $V=R(\epsilon d+O(\epsilon^2),1+\epsilon y_1+O(\epsilon^2))$ and the order-two term of $V\cdot X_i$ is $d_i+p_i=0$. Thus
\[
 b=O(\epsilon),\quad \mu=O(\epsilon),\quad F=y_1+O(\epsilon).
                                                               \tag{3}
\]
We will always preserve the order-one term of $X$ and the order-two term of its tangential component in this frame.

For any fixed integer $L$ one can make all three residuals (1) $O(\epsilon^{L})$ by adding finitely many terms with coefficients polynomial in $y$ and trigonometric in $\tau$. Here is the recursion. At order $j\ge1$ add
\[
 \epsilon^j\left(\epsilon^2 v V+W_i\eta_i\right),\qquad
 W_i=X_i-\epsilon^2 b_i V,\qquad Pv=P\eta=0
\]
with the current approximate coefficients, keeping the map through degree $j+2$ at this step. The changes to $(Q\mu,Qb,QF|_{\partial D})$ at order $j$ are
\[
 \operatorname{div}_y\eta,\quad \nabla_y v+\partial_\tau\eta,
 \quad \eta_1|_{\partial D}.                            \tag{4}
\]
They follow by differentiation, also from (6) below. After the indicated scaling the equations are regular at zero. In particular $V\cdot X_i/\epsilon^2$ is regular for maps with the fixed leading displacement. Hence terms nonlinear in this correction do not affect order $j$. To fit arbitrary zero-mean polynomial data $f,g,k$ in (4), solve $\Delta v=\operatorname{div}g-\partial_\tau f$ by a polynomial particular solution. Add a harmonic polynomial to prescribe $\partial_1 v=g_1-\partial_\tau k$ on the circle. Every circle polynomial has a harmonic polynomial extension and every such extension is $\partial_1$ of a harmonic polynomial by integration of powers of $y_1\pm i y_2$. Now set $\eta=\partial_\tau^{-1}(g-\nabla v)$ with zero mean. This works for both signs of the frequencies. Denote the resulting finite map by $X_*$. Orders at least two beyond (3) will be understood. Higher orders do not change the coefficient of $\epsilon$ in (3) once fixed by the recursion. Use, for definiteness, the zero-boundary polynomial Poisson particular solution and the harmonic primitive with no constant or $y_2$ term.

## 3. Variations and the approximate derivative

Use
\[
 T=\partial_\tau,\qquad D_i=\partial_i-\epsilon^2 b_i T,\qquad
 g_{ij}= W_i\cdot W_j/(\epsilon^2 h).
\]
We have $g=I+O(\epsilon)$. At arbitrary nearby immersions vary by
\[
 \dot X=\epsilon^2 v V+W_i\eta_i .                       \tag{5}
\]
Then
\[
\begin{split}
 \dot b_i&=D_i v+g_{ij}T\eta_j+(D_j b_i-D_i b_j)\eta_j
                  +\epsilon^2 v T b_i,\\
 \dot\mu&=D_i\eta_i-\epsilon^2 T v+
   (D_i\mu+\epsilon^2 T b_i)\eta_i+\epsilon^2 v T\mu,\\
 \dot F&=\epsilon T v+(D_i F-\epsilon T b_i)\eta_i+\epsilon^2 v T F .
                                                               \tag{6}
\end{split}
\]
For example the relative change of $|V|$ is the material derivative of $\log |V|$ along $\epsilon^2 v T+\eta_i D_i$, plus $\epsilon^2(Tv-\eta_i T b_i)$ from the bracket with $T$. The change of log volume is the divergence of this displacement in volume density $\epsilon^2 h e^\mu$. For $b$, differentiate $V^\flat/h$ on the label domain. The Lie derivative contributes $d(\epsilon^2 v)+\iota_{\epsilon^2 v T+\eta_jD_j}d(d\tau+\epsilon^2 b)$ on horizontal vectors, and the change of the selected direction contributes $\epsilon^2 g_{ij}T\eta_j$.

Form the approximate derivative by replacing $D$ with $\partial_i-\epsilon^2(P b_i)T$ (called $D$ from here on), $b,\mu$ in the displayed coefficients with their means and, only on the boundary, dropping the last term of $\dot F$. Keep
\[
 L_i=D_i F|_{\partial D},\qquad g
\]
with the actual $F$ and $W_i$, so no normal derivative of the trace is prescribed. With $M=\exp(P\mu)$, $\lambda=\partial_1 P b_2-\partial_2 P b_1$ and $J(\eta_1,\eta_2)=(-\eta_2,\eta_1)$, the equations for the correction are
\[
\begin{split}
 Q[M^{-1}D_i(M\eta_i)-\epsilon^2 T v]&= f,\\
 Q[D v+g T\eta+\lambda J\eta]&=l,\\
 Q[\epsilon T v+ L\cdot\eta]|_{r=1}&=k,\qquad
 P[R^t\dot X]=d_0.                                      \tag{7}
\end{split}
\]
Here $P f=P l=P k=0$. In these expressions $D$ commutes with $P,T$. The error in differentiating (1) is a sum of products involving at least one residual $(Q b,Q\mu,Q F|_{\partial D})$ or its first derivatives and one correction or its first derivatives. Indeed the only $T F$ dropped is on the boundary. This feature is needed for the iteration.

## 4. Geometry of an exact solution

The inverse and iteration below give a solution on the closed disk with
$X=X_*+O(\epsilon^4)$ in at least $C^4$. The collar argument gives a solution on a larger disk, agreeing on the first one. We check embedding first on $r\le1$. The physical azimuth is $\phi=\tau+\epsilon q+O(\epsilon^2)$ with strictly positive derivative. For fixed lifted $\phi$ the map to the scaled cross section $((R_{\rm cyl}-1)/\epsilon,-z/\epsilon)$ is
\[
 y\longmapsto y+c(\phi)+O(\epsilon)
\]
in $C^1$, hence injective by convexity. The other lift gives $-c(\phi)$ in place of $c(\phi)$, and $|c|\ge3$. The images are disjoint. This proves global injectivity and it persists on a sufficiently small exterior collar by compactness and the positive Jacobian. At the center the return chart is nonsingular in Cartesian $y$.

**Linking.** The positively oriented meridian increases $s$ since $(e_R,-e_z)$ is positive transverse to $e_\phi$. For a small constant nonzero label the line links the core $+3$ times. To see this, deform the two graphs at fixed lifted $\phi$ to $c(\phi)$ and $c(\phi)+y$, then remove the fifth harmonic. During the first deformation the same-lift difference is $y+O(\epsilon |y|)$, and across lifts there is a uniform gap. The linking of two closed braids in the untwisted circular tube equals the total winding of their cross-section differences, summing over all pairs at each azimuth. One proof uses the circle map on the complement of the first braid given by the phase of the product of complex differences from its points. It has degree one on each positive small meridian and zero on the outer constant-section longitude. These determine the linking class, since a punctured-disk mapping torus has first homology generated by fiber meridians and a lift of the base, and the constant outer longitude has zero linking. Here same-lift differences are constant and the two other differences each contribute $3/2$ turns in the sum at $y=0$ for those factors. The sign uses complex coordinate $(R_{\rm cyl}-1)-i z$. The integer persists for every nonzero label by nesting.

**Periods.** Give the leaf the flux coordinate
\[
 \psi(r)=\frac{\epsilon^2}{2\pi}\int_{|y|\le r}e^\mu\,dy,\qquad
 \alpha_s=e^\mu/\langle e^\mu\rangle_s,\quad \alpha(r,0)=0.
\]
Here $\langle\cdot\rangle_s$ is circular average. Then $d\psi\wedge d\alpha$ is the flux form, $\psi$ is smooth in Cartesian labels with a nondegenerate minimum at zero by circular averaging, and each positive level is regular. On each torus put
\[
 I=\frac{\epsilon^2}{2\pi}\oint b,\qquad
 \chi=\tfrac12(\tau+f_0),\qquad d_s f_0=\epsilon^2 b|_{\tau=\mathrm{const}}-I\,d\alpha .
\]
The primitive is single-valued. The Boozer angles are
\[
 \varphi_B=\chi,\qquad \vartheta_B=\alpha+3\chi.
\]
They have identity periods divided by $2\pi$ on the meridian and the field-line cycle minus three meridians, respectively. The latter is the zero-linking longitude. Indeed $B^\flat=2d\chi+I\,d\alpha$ tangentially, with periods divided by $2\pi$ equal to $(I,2-3I)$, and $B=\nabla\psi\times\nabla\alpha$. Thus the transform is 3. At $r=1$ equation (1) gives $|B|=\exp(-\epsilon F)=1-\epsilon\cos s+O(\epsilon^2)$ independent of $\tau$, hence a nonconstant function of $\vartheta_B-3\varphi_B$. The kernel is parallel to $B$. The along-field derivative is zero everywhere and the other independent tangential derivative is nonzero somewhere, ruling out every finite two-term coefficient.

**Field symmetry.** Suppose that along a sequence $\epsilon\downarrow0$ there were preserving Killing fields $K=v_0+\omega\times x$ with unit normalized parameters. Take a convergent subsequence. In physical coordinates the derivative of $B$ on the core tends uniformly to that of $\nabla\phi$. In fact the first-order field correction to $\nabla\phi$ is independent of $y$ in the rotating frame, as follows from $V$ in §2 and $\phi=\tau+\epsilon q+O(\epsilon^2)$. The inverse chart costs $O(\epsilon^{-1})$ in transverse derivatives. Thus in the limit the bracket vanishes on the reference circle. Its vertical component gives $\omega_x=\omega_y=0$ and invariance of strength gives $v_{0,x}=v_{0,y}=0$. The limit is $C\partial_\phi+D e_z$.

On the exact core the tangential derivative of $\log|B|$ is $O(\epsilon^2)$ by (3), while its normal gradient is exactly the curvature vector by force balance. Parameterized by physical $\phi$, the core is $(1+\epsilon c_1)e_R-\epsilon c_2 e_z+O(\epsilon^2)$ in $C^2$. Its curvature vector is
\[
 -e_R+\epsilon[(c_1+c_1'')e_R+c_1'e_\phi-c_2''e_z]+O(\epsilon^2).
\]
Subtract $K\log |B|=0$ at the two lifts of the same azimuth and divide by $2\epsilon$. The zeroth-order radial term on the reference circle cancels even for the varying parameters, and the change in evaluation of the limiting Killing field has zero radial component. This leaves
$C c_1'-D c_2''=0$. The fifth harmonic forces $D=0$, then $C=0$, contradicting the normalization. This argument tests the field alone.

Finally the period $\int h\,d\tau=4\pi(1+2\epsilon y_1+O(\epsilon^2))$ is a submersion on the closed disk, also on a small collar. By the period argument of [X72 §5](../X72/lane/result.md) this particular tube admits **no transverse QS torus** even after reselecting the flux levels. This limitation is specific to the branch.

[Checks and current coefficient](checks.md) gives the reproducible finite tests. The field carries nonzero current, with leading core multiplier $-105\epsilon^2$ for this seed.
