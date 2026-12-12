# A second route to shear by balancing the bending harmonic

**CLAIM, finite jets or formal as specified.** This route starts from a high-pitch cylinder with the energy cancellation in [bending.md](bending.md). Work in cells of period $2\pi$ in axial arclength $t$. The bend is $\delta=1/R_0$, with $R_0$ large and integral when closing the cells into a round torus. The prescribed strength wave in cell Boozer angles is $\cos(\theta_B-t_B)$ at order $\delta$, so in the physical marking
\[
 (M,N)=(1,R_0),\qquad
 \iota=R_0 b(a_*),\qquad
 M\iota-N=R_0[b(a_*)-1]\ne0.
\]
The selected label radius $a_*$ is adjustable. The result has two versions.

* For every finite order $L$ there are bent-cylinder jets satisfying the full equilibrium and the one-torus Boozer trace through order $L$, with **nonzero cylindrical shear already at order zero**. The allowed magnitude of this fixed shear depends on $L$.
* There is a single formal series satisfying all orders with $b(r)=b_0+\delta s_0 r^2$, $s_0\ne0$. In this version the physical derivative $d\iota/d\psi$ has a finite nonzero limit, despite the vanishing cylindrical shear.

These are full-disk constructions with regular axis and a common exterior collar. **No convergence** as $L\to\infty$ at fixed nonzero bend is asserted. The relation of a cell to the physical marking, including its growing period, matters here.

## 1. Lagrangian formulation

Let the cylinder have coordinates $r,\theta,t$ with positively oriented Cartesian section $(r\cos\theta,r\sin\theta)$. Use $t$ as the third coordinate and $e_t$ as the axial unit vector at zero bend. In physical space use the metric and embedding of bending.md §2, initially keeping the **section coordinates** free to vary. Use the circular profiles
\[
 B_0=f(r)(\partial_t+b(r)\partial_\theta),\qquad
 h=b f,\quad f=(1+r^2 b^2)^{-1},\qquad
 p_0'=r^2 b b' f^2 .
\]
Use $b=b_0+\sigma r^2$ as in bending.md §4. A generic choice of $b_0$ in $(0,1)$ will be made in §4. For the second version put $\sigma=\delta s_0$ in the equations before expansion. The leading $a$ is the simple positive zero of (3) of bending.md for the leading profiles.

Seek a near-identity map of the Cartesian section depending periodically on $t$, leaving $t$ unchanged. Compose with the physical bending map. Call the total map $X$ and its volume density relative to the reference volume $r\,dr\,d\theta\,dt$ by $J_X$. Use
\[
                 B(X)=X_*B_0/J_X,\qquad p(X)=p_0 .
\]
These equations enforce solenoidality, tangency, and the profiles of pressure and toroidal flux exactly. In particular the flux coordinate is $\psi(r)=\int_0^r u f(u)\,du$. Use the pulled-back planar components of the covector for
$(B\cdot\nabla)B-\nabla(p+|B|^2/2)$ as bulk residual. Its contraction with the reference flow direction is zero, so these components suffice. Work with maps equivariant under $(\theta,t)\mapsto(-\theta,-t)$ with the section reflected. The field reverses relative to the symmetry, and the residual is equivariant without the sign. In particular its tangential component has zero joint mean and its radial component is even. All operations, including angular normalizations below, have finite Fourier support at each order if the coefficients of the maps do. Use real analytic Cartesian coefficients on a disk of radius slightly larger than $a$.

## 2. The linearized bulk solve at zero bend

At a coefficient solve the new unknown is a planar displacement with radial and tangential amplitudes $\xi,c$ in harmonic $\exp(i(j\theta+n t))$ of the leading cylinder. The other terms in the residual from previous orders and bending are known. The derivative of the pullback of the residual contributes no extra terms since the unperturbed residual vanishes identically. Use
\[
 y=r\xi,\quad d=(y'+i j c)/r,\quad q=j h+n f,\quad
 D=j^2/r^2+n^2,\quad Q=r^2 h^2+f^2 .
\]
The Eulerian field variation follows from $[B_0,\xi e_r+c e_\theta]-d B_0$ and the pressure variation is $-\xi p_0'$. Thus with $P$ the Eulerian total pressure variation,
\[
 \begin{split}
 B_{1r}&=i q \xi,\quad
 B_{1\theta}=i q c-r h'\xi-r h d,\quad B_{1t}=-f'\xi-f d,\\
 P&=2 h^2 y+i q r h c-Qd.
 \end{split}
\]
The two force residual components in the unit polar frame are
\[
 \begin{split}
 E_r&=-q^2 \xi-2h B_{1\theta}-P',\\
 E_\theta&=-f^2 D c+i f\left[2 n h\xi+(j f/r-n r h)y'/r\right] .
 \end{split}                                                     \tag{1}
\]
For example the second is $i q[B_{1\theta}+(r h'+2h)\xi]-i j P/r$ after substitution. The trace variation in $|B|^2/2$ at fixed label is $P-h^2 y$ since $(p_0+Q/2)'=-r h^2$.

Given the two right sides $e_r,e_\theta$ in (1), for $(j,n)\ne(0,0)$ first add the particular tangential displacement $c_e=-e_\theta/(f^2D)$, with $y=0$. Subtract its radial effect from $e_r$. Now set $E_\theta=0$, expressing $c$ from $y$ in (1). The axial equation also vanishes by orthogonality to $B_0$. Provided $q$ has no zero on the disk, the remaining formulas are exactly those of [resonances.md §2](resonances.md):
\[
     P=-F y'+G y,\qquad E_r=(F y')'-V y,\qquad
     F=\frac{q^2}{rD},\quad G=\frac{2j h q}{r^2D},\quad
     V=G'+\frac{q^2-2h(r h'+2h)}r+\frac{4 j^2 h^2}{r^3D}.
                                                                  \tag{2}
\]
We require a solution with regular Cartesian displacement at the axis. This leaves one homogeneous scalar per nonzero mode.

Here are details of that regularity assertion. Take $j>0$, using conjugation for negative $j$. Smooth analytic planar forcing in polar components has the form
\[
 e_r=r^{j-1} A(r^2),\quad e_\theta=r^{j-1} B(r^2),\quad B(0)=i A(0)
\]
by passing to the two circular Cartesian components of indices $j\pm1$. Then $c_e=O(r^{j+1})$. Its $P$ equals
$i(j f/r-n r h)e_\theta/(f D)$, with leading term $i r e_\theta/j$. Thus its $E_r$ has leading coefficient $-i B(0)=A(0)$ at degree $j-1$. The remaining forcing starts at degree $j+1$ with increments of two. Since $F=r(F_0+O(r^2))$, $V=(j^2F_0+O(r^2))/r$, $F_0=q(0)^2/j^2>0$, the regular solution is $y=r^j A_1(r^2)$ with $A_1(0)$ arbitrary. Indeed dividing the equation by $F/r^2$ gives an Euler operator with indicial polynomial $\lambda^2-j^2$ plus even analytic coefficients vanishing to order two multiplying $y,r y'$. All denominators at $\lambda=j+2l$, $l\ge1$, are nonzero, and the forcing after division starts at $r^{j+2}$. In (1) this gives $c=i\xi+O(r^{j+1})$ with the correct parity, exactly the Cartesian regularity condition.

At $j=0,n\ne0$ both input components start at $r$ and are odd analytic in $r$. Then $c_e=O(r)$ and its radial effect is $O(r)$ with the same parity. Here $F=f^2/r$ and $V=O(1/r)$. The indicial polynomial is $\lambda(\lambda-2)$ after the same division, and the divided forcing starts at $r^4$. Take $y=r^2 A_1(r^2)$ with free leading coefficient, giving a regular solution and $c=O(r)$. Finally for the mean mode take $c=0$. There is no tangential forcing by symmetry. Direct substitution into (1) gives
\[
                   E_r=(Q y'/r)'-2h h' y .
\]
Use a regular $y=r^2 A_1(r^2)$ with zero free leading coefficient. The same recurrence as for $j=0,n\ne0$ applies.

For completeness the recurrences converge near zero. After division, apart from the indicial part, the coefficients of degrees $2l$ are bounded by $C^{l+1}$ for $l\ge1$ and multiply at most one Euler derivative. In the recurrence for coefficient $k$ this costs at most $C_1(1+k)\sum_{l=1}^k C^{l+1}|A_{1,k-l}|$ plus a geometric forcing. Divide by the indicial value bounded below by $c k^2$ for $k\ge1$. Induction gives a geometric bound by taking a sufficiently large exponential base and initial constant. This proof works locally uniformly in analytic parameters with no vanishing denominators. Ordinary linear ODE continuation from a positive radius now gives the solution on the full slightly enlarged real disk wherever $q\ne0$ for the mode. The zero-mode equation needs only $Q>0$. This argument also shows analytic dependence on parameters on such neighborhoods.

## 3. Trace response

For the homogeneous solution of each nonzero mode the new scalar affects the strength trace at $a$ through
\[
                     -F y'+(G-h^2)y\quad\text{at }a .          \tag{3}
\]
When $n=0,j\ne0$, (2) reduces to
\[
       (r^3 h^2\xi')'=(j^2-1)r h^2 \xi,\qquad
               \text{response}=-r^2 h^2\xi' .
\]
For $|j|\ge2$ the regular homogeneous solution with positive leading coefficient has $\xi,\xi'>0$ throughout $r>0$ by integration until any purported first sign loss. For $|j|=1$ the regular solution is a constant translation and its response is zero. Set that freedom to zero. The cosine row $j=1,n=0$ is handled by the adjustable design radius. The sine row is absent by symmetry.

For $n\ne0$ we show next that one can avoid every accidental zero of (3) at the leading constant-pitch cylinder, and avoid any fixed finite set also for a small nonconstant pitch. This step is needed because setting the pressure and flux profiles in advance has removed any freedom to change them during the solve.

## 4. Generic choice for the axial harmonics

First use $\sigma=0$. Scale distances by $b_0$ so that $x=b_0 r$, $f=(1+x^2)^{-1}$, $h=b_0 f$, $q=b_0(j+\lambda) f$ with $\lambda=n/b_0$, and the design endpoint $x_*=b_0 a$ is constant by bending.md §4. Equivalently in the ODE use $b_0=1$, $r=x$ and axial frequency $\lambda$. Indeed $D$ scales by $b_0^2$, $F$ by $b_0$, $G$ by $b_0^2$, $V$ by $b_0^3$ and the response by $b_0^2$, with $y$ normalized in the new variable. Normalize the homogeneous $y$ to have leading coefficient one.

For $j\ne0$ the response is holomorphic in $\lambda$ along the real axis away from $-j$, and continues along any path avoiding that point and the imaginary rays where $j^2+\lambda^2 x^2=0$ for $0<x\le x_*$. This follows from §2 with complex parameters, first near the origin and then by continuation along the real spatial interval. These forbidden sets leave the real intervals connected to each other by a small detour about $-j$. For $j=0$ use $\lambda\ne0$, with $F=f^2/x$ and $G=0$. In all cases the response is nonzero for sufficiently large real $|\lambda|$ of sign opposite to $j$ (either sign for $j=0$). To see this, $V$ is then positive on $0<x\le x_*$. Its $q^2/x$ term is bounded below by $c\lambda^2/x$. For fixed $j\ne0$ write
$G=2j(j+\lambda) f^2/(j^2+\lambda^2 x^2)$. Then $|xG'|\le C_j(1+|\lambda|)$ since the logarithmic radial derivative of the denominator is bounded by two. The last term in $V$ is nonnegative and the other contributions after multiplication by $x$ are bounded independently of $\lambda$. For $j=0$ the argument is immediate. Hence $y,y'>0$ by (2) and the positive leading term. With $G\le0$, (3) is strictly negative.

It follows by the identity principle that the excluded real parameters for each $j,n$ with $n\ne0$ form at most a countable set, including $j+\lambda=0$. Choose $b_0\in(0,1)$ irrational avoiding the union over all pairs. For the second version of the construction this single choice suffices for every order. For the finite version the necessary pairs at any fixed order are a finite set independent of the small $\sigma$ in $b_0+\sigma r^2$. Indeed expansions of the polar metric and finite Fourier products generate only finite sets at each step, and linear solves preserve modes. A finite bound follows inductively using the union and finite sums of the previous sets, including the fixed prescribed first wave. Thus for each fixed $L$, by continuity on a slightly enlarged disk and (3) at the moving simple endpoint, all needed conditions persist for sufficiently small nonzero $\sigma$. This last argument gives no such interval uniform in $L$.

## 5. Induction and marking

At each order solve the two bulk equations by §2, leaving the homogeneous constants for the nonzero modes. The remaining trace prescription is
\[
     |B|^2/2\big|_{r=a_*}=\text{constant}+\delta\cos(\theta_B-t_B)
\]
as a series. The constant is free at every order. The pulled-back flux form is exactly
$d\psi\wedge(d\theta-b\,dt)$ tangentially in the second factor. By the solved force equations $B^\flat$ is closed on each reference torus to the same order. This follows by contracting its tangential exterior derivative with the nonzero flow, since the pressure differential is normal. Write the restricted form as
$I\,d\theta+g\,dt+dF_b$, extracting periods and the periodic zero-mean primitive. Define
\[
 t_B=t+F_b/(g+b I),\qquad
 \theta_B=\theta+b F_b/(g+b I) .
\]
The denominator at leading order is $Q/f>0$. The angles equal the geometric ones at leading order and have the required periods in a cell. They are formal Boozer angles with Fourier support finite at each order. The primitive is odd under simultaneous reversal so the prescribed trace is even. The new order of the angles cannot affect the wave at that order since it has the factor $\delta$. At leading order the strength square is constant on every circle.

At order one the forced zero-axial-frequency cosine row of the strength is $E(a)/a=0$ by bending.md. This holds also when $\sigma=\delta s_0$, since changing the leading profiles contributes only a mean in that order. Use the nonzero responses of §§3–4 to fit every other nonconstant row apart from the missing sine row. Take the constant as the trace mean. At each order $l\ge2$ first determine the coefficient of $\delta^{l-1}$ of $a_*$ from the zero-axial-frequency cosine row. Its multiplier is precisely $(E(r)/r)'|_{r=a}\ne0$. Indeed the first-order forced harmonic on neighboring circles has that amplitude, while the prescribed first-order wave is independent of radius in the leading angles. The coefficient of degree $l$ of the radius affects only the freely chosen mean from the unperturbed strength. The new homogeneous bulk correction in the cosine row has zero response. Thus there is no circular dependence. Fit all other rows with the homogeneous constants and set the mean as before. For a finite truncation take the unused last radius coefficient zero. The map is smooth analytic through the core at each step. All coefficients are defined on the common real disk and collar in the formal version since its constant-pitch leading cylinder has no crossing for any nonzero mode. No common bounds on the coefficients or complex radial neighborhoods are asserted.

For a positive small bend with $R_0=1/\delta$ integral, each fixed truncation is an embedded map on the slightly enlarged tube by Cartesian closeness to the identity in each cross section and strictly increasing physical azimuth. The images of circles are nested, the central line is a regular axis and the design label is interior. A constant $\theta$ orbit of the product chart has zero linking with the axis, by the section isotopy. The positively linking meridian increases $\theta$. Thus $\vartheta_B=\theta_B,\ \varphi_B=t_B/R_0$ have the marked physical periods, and the claimed helicity follows. These are formal angles to the truncation order. The slopes and the flux are exact for the pushed field because the contravariant field direction was built in. In particular
\[
              \frac{d\iota}{d\psi}=\frac{R_0 b'(a_*)}{a_* f(a_*)}
                    =\frac{2R_0\sigma}{f(a_*)} ,
\]
giving the nonzero limit $2s_0/f(a)$ in the second version. Pressure is an exact flux function. The wave prescribed above is nonzero already at first order.

The truncated fields at small positive bend have no preserving Euclidean rotation. Here are details for that assertion about the fields themselves. The $j=1,n=-1$ first-order displacement is a nonzero homogeneous solution, since the bend forces only $n=0$ and (3) fits a unit wave. In fixed section coordinates the radial Eulerian variation $i q\xi$ is nonzero at some interior radius. Hence the field is not invariant under ordinary vertical rotation, which acts by translation in the cell coordinate on components in the moving cylindrical frame. The field is invariant under the discrete rotation through $2\pi/R_0$. If any infinitesimal Euclidean motion preserves the field, averaging its conjugates by this finite group leaves the vertical rotation and vertical translation components. A preserving combination of these must have zero translation component. Indeed average its action on $|B|^2$ over physical azimuth at fixed $R,Z$ on a common inner round annulus. The vertical derivative of this average is nonzero somewhere because $Q$ at zero bend varies radially, with $C^1$ convergence of the section averages. Thus the combination must be a vertical rotation, already excluded unless zero. If the original motion has a nonzero horizontal rotation component, bracket it with a discrete conjugate. The resulting vertical rotation component is nonzero by the cross product of the two horizontal vectors. Averaging again gives the same contradiction. This rules out rotations about every line.

This is a perturbation result. At each fixed truncation order the force residual is $O(\delta^{L+1})$ on the full tube in fixed local smooth norms, and the covector and strength trace conditions hold to that order in the cell variables. No use is made of these residuals as exact MHD. The crossing obstruction of resonances.md returns at a fixed nonzero shear on a sufficiently broad range of Fourier modes. This is a different limitation from the cosine solvability condition in bending.md.

