# Functional obstructions to exact quasisymmetry

**Vacuum rigidity near a torus of revolution.** Fix any smooth solid torus obtained by revolving a meridional disk disjoint from the rotation axis. In a sufficiently small $C^{80}$ neighborhood of its boundary embeddings, an exact quasisymmetric (QS) vacuum field with a regular outer flux surface must be the azimuthal field about a straight line. This holds for both Boozer QS and the weaker symmetry-field condition. The neighborhood depends on the reference torus. The proof uses uniqueness of the harmonic Neumann field, azimuthal Fourier modes and a Sobolev interpolation estimate. Section 12 gives the proof and a quantitative bound for the continuum residual.

**Pressure near the same toroidal vacuum.** A jointly real-analytic branch of pressure equilibria on a common spatial collar cannot break rotational symmetry there under the same QS and boundary hypotheses. For smooth branches the rotational symmetry defect vanishes to all orders in the branch parameter. A separate estimate for individual smooth equilibria shows that, after fitting the axis and field amplitude, a nontrivial leading perturbation must be axisymmetric and poloidal. These conclusions allow pressure to develop from zero. Sections 10 and 13 give their precise hypotheses. The existence question on unrestricted nonsymmetric solid tori remains open in both regimes.

| Input | Conclusion and location |
|---|---|
| An embedded flux torus and its normal spacing | A Korn inequality bounds the intrinsic Killing eigenvalue. Two weighted harmonic forms determine every candidate field on the leaf. For every fixed embedding, an open dense set of spacings gives a positive continuum gap over all normalized candidates. Sections 1, 2 and 4. |
| A vacuum boundary or closed-line map | In every knot type, an open dense set of domains fails even local weak QS. A relative version preserves nested tori and closed field lines. An explicit one-form and a Neumann projection test reconstruct a possible flux label on a regular set. Section 5. |
| A specific solution family | Fourier powers exclude the nonsymmetric López polynomial vacuum examples for every flux labeling. A single-valued harmonic conjugate satisfying (12) near the axis forces rotational symmetry. Closed-line profiles and axial strength also test the cited pressure and sheared vacuum families. Sections 3, 6, 7 and 8. |
| A nonzero closed magnetic axis | Coarea and finite-time averaging force constant axial strength for two-term QS. They also exclude the identically zero parallel-current pressure branch with regular pressure levels and such an axis. Section 8. |
| A family of deformed boundaries | In finite-dimensional analytic families the integrated defects control the squared distance to the rotation family as in (15a). Exact high-frequency harmonic perturbations show why the constant depends on the family. The weaker uniform estimate (22a) applies to arbitrary nearby shapes. Sections 9, 11 and 12. |

The symmetry-field and two-term formulations used here have their coordinate-free meanings. Results requiring only a commuting symmetry of field strength are identified explicitly. [Burby, Kallinikos and MacKay](https://arxiv.org/abs/1912.06468) · [Rodríguez, Helander and Bhattacharjee](refs/quasisymmetry_conditions.tex)

Throughout, $H=|\mathbf B|^2$, $J=\operatorname{curl}\mathbf B$, and a regular leaf $S=\{s=\mathrm{const}\}$ has $q=|\nabla s|>0$, oriented normal $n=\nabla s/q$, induced metric $h$ and area form $dA$. The field is smooth and nonzero on the leaves in question. In the pressure case $p=p(s)$ and one may use $s=p$ where $dp\ne0$. In vacuum $J=0$ and $s$ is a flux label. All metrics and fields in physical space are Euclidean. A *weak generator* obeys $\mathbf B\times u=\nabla s$, $\operatorname{div}u=0$ and $uH=0$. The finite two-term condition in the question also requires $C=\mathbf B\cdot u$ to be a flux function. We distinguish those conditions on closed-line regions.

## 1. A spectral inequality on one torus

Define the first eigenvalue of the surface Killing operator squared, including its kernel, by
\[
 \lambda_K(S)=\inf_{v\in H^1(TS),\,v\ne0}
       \frac{\int_S |\operatorname{sym}\nabla^S v|_h^2\,dA}
            {\int_S |v|_h^2\,dA}.
\]
Then a necessary condition for two-term QS in either regime is
\[
 \boxed{\qquad \sqrt{\lambda_K(S)}
        \ \leq\ \|\nabla^S\log |\nabla s|\|_{L^\infty(S)} .\qquad}       \tag{1}
\]
It applies on **each** regular leaf. Its right-hand side is invariant under every smooth regular relabeling $s\mapsto f(s)$. Both sides use physical inverse-length units. In particular, a leaf with constant $|\nabla s|$ must have a nonzero intrinsic Killing field. Approximately constant spacing also suffices for an exclusion if the strict reverse of (1) holds.

**Proof.** The tangential one-forms
\[
 b=(\mathbf B^\flat)|_S,\qquad c=q^{-1}\iota_{\mathbf B}dA
\]
are closed. Indeed, $d_S b=(J\cdot n)dA=0$ since the tangential component of $J\times\mathbf B$ vanishes. Further, $\operatorname{div}\mathbf B=0$ and tangency on the foliation imply $d_S c=0$ by the volume decomposition $dV=ds\wedge(dA/q)$, with $dA$ extended tangentially. Pointwise $qc=*b$ where the surface star sends the first member of a positive orthonormal coframe to the second. Hence
\[
 h=H^{-1}(b\otimes b+q^2 c\otimes c).
\]
The two-term generator $u=(C\mathbf B+\nabla s\times\mathbf B)/H$ satisfies $b(u)=C(s)$, $c(u)=1$ and $uH=0$. If the two-term equation is given for $p$ with $p'\ne0$, divide both $u$ and $C$ by $p'$ to use $s$. By Cartan's formula $\mathcal L_u b=\mathcal L_u c=0$ intrinsically on $S$. In particular $u$ preserves the leaf measure $b\wedge c/H=dA/q$, so its ambient divergence also vanishes. Thus
\[
 \tfrac12\mathcal L_u h=(u\log q)\,\frac{q^2c\otimes c}{H}.
                                                        \tag{2}
\]
The last tensor factor is a rank-one orthogonal projector in covariant form, of norm one. The Rayleigh quotient evaluated on $u$ gives (1), since $|\operatorname{sym}\nabla^S u|=|u\log q|$. This argument also covers a nonsingular Boozer chart at a resonance if its helical generator is parallel to the field. In Boozer angles $b=I\,d\vartheta+G\,d\varphi$ and $c$ is a flux-dependent constant linear combination of the angle differentials by the contravariant flux representation. The constant helical vector annihilating $H$ preserves both forms, which suffices for (2).

For clarity, the infimum detects actual Killing fields. On the closed surface integration by parts and the Ricci commutator give
\[
 2\|\operatorname{sym}\nabla v\|_2^2
 =\|\nabla v\|_2^2+\|\operatorname{div}v\|_2^2-\int_S K_h |v|^2\,dA .
\]
This follows by expanding the square and integrating $\nabla_i v_j\nabla^j v^i$ twice. A normalized minimizing sequence is bounded in $H^1$. Rellich compactness and weak lower semicontinuity give a minimizer of norm one. If its strain vanishes it is a smooth Killing field, for example by the elliptic equation for the adjoint of the Killing operator composed with the operator (its principal quadratic form is $|\operatorname{sym}(\xi\otimes v)|^2\ge|\xi|^2|v|^2/2$). Conversely a Killing field has zero quotient. This proves the positive spectral gap when the kernel is trivial. The same compactness proof in one fixed atlas gives $\liminf\lambda_K(h_j)\ge\lambda_K(h)$ for $h_j\to h$ in $C^2$ because the curvature and norm-equivalence constants are uniform, and the strains of a bounded sequence for $h_j$ and $h$ differ by $o(1)$ in $L^2$ after identifying tensors. Thus a strict exclusion is stable under small smooth perturbations of both the embedding and the spacing.

### Consequence for distance tubes

Let $S_r$ be an embedded tube of sufficiently small radius $r$ about a smooth embedded closed space curve $\gamma$ with arclength parameter $s_0$ and curvature $\kappa$. We take $r\max\kappa<1$ and work inside its normal tubular neighborhood. A nonvanishing intrinsic Killing field on $S_r$ forces $\gamma$ to be a round circle.

Here are the details. Where $\kappa>0$ use the Frenet normal angle $\theta$, torsion $\tau$ and $h_0=1-r\kappa\cos\theta$. Differentiation of $X=\gamma+r(N\cos\theta+N_{\!b}\sin\theta)$, with $N_{\!b}$ the Frenet binormal, gives
\[
 h=h_0^2 ds_0^2+r^2(d\theta+\tau ds_0)^2,\qquad
 K=-\frac{\kappa\cos\theta}{r(1-r\kappa\cos\theta)}.
\]
For the curvature formula the outward normal has derivatives on the unit circumferential and longitudinal directions equal to $1/r$ and $-\kappa\cos\theta/h_0$ times those directions. At a zero of $\kappa$ one uses any normal frame and $K=0$. The positive maximum $\kappa_*=\max\kappa$ exists since the core is closed. The minimum set of $K$ is exactly the graph $\theta=0$ above $\{s_0:\kappa(s_0)=\kappa_*\}$. A nonvanishing Killing flow preserves this graph. At every point of it the flow has nonzero longitudinal derivative since the graph lies in the smooth curve $\theta=0$. Its projection therefore contains an interval about each maximizer. The maximizing set is both open and closed, so $\kappa$ is a positive constant. Now $K$ depends on $\theta$ alone. Where $K_\theta\ne0$, a nonvanishing Killing field is along $\partial_{s_0}$ and preserves
\[
 |\nabla^S K|^2=K_\theta^2\big(r^{-2}+\tau(s_0)^2/h_0^2\big).
\]
Consequently $\tau^2$ is constant, hence so is $\tau$. The Frenet equations show that $\tau T+\kappa N_{\!b}$ is a constant vector with scalar product $\tau$ against the unit tangent. Integrating along the closed curve gives $\tau=0$, and the core is a circle.

In fact **every** nontrivial Killing field on an oriented Riemannian two-torus is nowhere zero. At a zero its derivative is skew, and it cannot vanish too, because a Killing field restricts along geodesics to a Jacobi field determined by its initial value and derivative. Thus every zero is isolated of index $+1$. The index sum equals the torus Euler characteristic zero. It follows that a noncircular distance tube has $\lambda_K>0$. This gives exclusions also for a neighborhood of that tube with small tangential variation of $\log q$ by (1).

Suppose now that **all** flux surfaces in a tube are the distance tubes about its core. Use the distance $r$ as regular label, so $q=1$. Under two-term QS the core must be circular. In that case use cylindrical coordinates with $R=R_0+r\cos\theta$, $z=r\sin\theta$. On each torus the closed and co-closed form $b$ is invariant under rotations in the toroidal angle $\phi$ because rotations are isotopic to the identity, preserve $h$, and harmonic representatives of a cohomology class are unique. Explicitly the difference of two such representatives is $df$ with harmonic $f$, hence is zero. Closedness and co-closedness now give physical field components
\[
 B_\phi=I(r)/R,\qquad B_\theta=A(r)/R,\qquad B_r=0.
\]
In fact closedness gives $\partial_\theta(RB_\phi)=0$ and divergence gives $\partial_\theta(RB_\theta)=0$. Writing the radial force equation $dp=\iota_{\mathbf B}d\mathbf B^\flat$ in these orthogonal coordinates yields
\[
 p'(r)R^3=-(II'+AA')R-A^2 R_0/r .
\]
Indeed $b_\phi=I,\ b_\theta=rA/R$ are the covariant components and $B^\phi=I/R^2,\ B^\theta=A/(rR)$. The displayed polynomial identity holds on an interval of $R$ for every $r>0$. Thus $p'=0$, $A=0$ and $I$ is constant for a nonvanishing field. The only possible field is the ordinary toroidal vacuum field $I\nabla\phi$. This classification is a necessary-result statement including resonance. In particular a nonzero pressure gradient is impossible in the specified class. A field with noncircular or unequally spaced cross-sections is outside this classification.

The same classification applies if the initial assumption is only that the positive normal spacing is constant on *every* regular surface, $|\nabla s|=q(s)$, with the nested tori collapsing onto a smooth embedded core. Reverse $s$ if necessary so it increases outwards. The unit gradient $n$ has $\nabla_n n=0$, by differentiating $|\nabla s|^2=q(s)^2$. Its inward rays are straight and reach the core in finite distance because they stay in a compact subtorus, and a unit-speed straight ray cannot do so indefinitely. The only possible terminal level is the critical core (the flow extends at any regular interior point). Their length is $r(s)=\int_{s_a}^s d\sigma/q(\sigma)$, and $|\nabla r|=1$ off the core with $r=0$ there by continuity. In a small normal collar the shortest segment to the core stays in the domain, so integration of $|\nabla r|=1$ gives $r(s)\le\operatorname{dist}(\cdot,\gamma)$. The inward ray gives the reverse inequality. Thus the inner leaves are genuine distance tubes. Farther regular leaves are their parallel offsets by the same straight normal flow. Once the core is known to be round, these are concentric round tubes as long as the foliation is regular. This proves the classification for the transnormal ansatz, without presupposing a circular cross-section in a parametrization.

## 2. Eliminating the magnetic field on a prescribed foliation

On a regular shell write $X(s,y^1,y^2)$, with $2\pi$-periodic angles. Write $\mu=|\det DX|$, $h_{ab}=X_a\cdot X_b$, and use $h^{ab}$ for the inverse matrix. The surface density in these coordinates is $\mu\,dy^1dy^2=dA/q$. Fix the two closed one-forms $e_i=dy^i$. Solve two scalar periodic variational problems to determine the mean-zero functions $f_i$ by
\[
 \int_{\mathbb T^2} \mu h^{ab}(b_i)_b\,\partial_a v\,dy=0
                    \quad (v\in H^1(\mathbb T^2)).
                                                        \tag{3}
\]
Here $b_i=e_i+d_y f_i$. Existence and uniqueness follow from coercivity on mean-zero $H^1$ (uniform ellipticity and Poincaré) and Lax–Milgram. Smoothness follows by elliptic regularity. Differentiating the invertible operator on the mean-zero space gives smooth dependence on the regular parameter $s$. Uniform bounds are only asserted on compact regular subshells.

Every candidate is now of the form
\[
 b=\sum_{i=1}^2 t_i(s)b_i,\qquad B^a=h^{ab}b_b,\quad B^s=0 .
\]
Indeed closedness fixes $b$ up to an exact form once its periods $2\pi t_i$ are given, and divergence imposes (3). Conversely this representation gives tangency, zero divergence and zero normal current. In particular no modes of a three-dimensional vector field remain to be chosen. This step uses *weighted* harmonic forms unless $q$ is constant along the leaf.

The missing normal force is exactly one identity of functions on the torus. Set $b_s=X_s\cdot\mathbf B$ and $L=\mathbf B\cdot\nabla=B^a\partial_a$. Then
\[
 F=L\Big(b_s-\sum_i t_i\partial_s f_i\Big)-\sum_i t_i' b_i(\mathbf B)
    =p'(s).                                             \tag{4}
\]
This is the $s$ component $B^a(\partial_a b_s-\partial_s b_a)$ of $\iota_{\mathbf B}d\mathbf B^\flat$. The angle components already vanish. Let $\langle\ \rangle$ denote the angular average weighted by $\mu$ and normalized by $\int\mu\,dy$. Integration by parts gives $\langle Lg\rangle=0$. Thus $p'=-\sum_i t_i'\langle b_i(\mathbf B)\rangle$ and (4) is equivalent to this profile relation and $F-\langle F\rangle=0$. In vacuum the full two-form $d\mathbf B^\flat$ must vanish. This is equivalent to $t_i'=0$ (by periods) and $d_y(b_s-\sum_i t_i\partial_s f_i)=0$. On a solid torus the meridional period is zero by Stokes' theorem. Thus just one normalization remains on a prescribed vacuum foliation.

There is a finite algebraic surface test for QS in this representation. At a fixed $s$, form the angular functions
\[
 P(t)=(\mathbf B\times\nabla s)\cdot\nabla H,\qquad
 Q(t)=L H .
\]
Only angular derivatives of $H$ enter, so both are homogeneous cubics in the two numbers $t_1,t_2$. Use the real $L^2(\mu\,dy)$ inner product. For $Q\ne0$ the least possible squared two-term residual over all real $C$ is
\[
 \|P\|^2-\frac{\langle P,Q\rangle_{L^2}^2}{\|Q\|^2}.
\]
When $Q=0$, finite $C$ requires $P=0$. One can reject all directions at once if the homogeneous degree-twelve polynomial
\[
 \|P(t)\|^2\|Q(t)\|^2-\langle P(t),Q(t)\rangle_{L^2}^2
\]
is strictly positive on the real projective line (equivalently on $|t|=1$). Its coefficients are finitely many integrals after (3) has been solved. Zeros must be checked for the finite-$C$ qualification, compatibility with (4), and smooth radial continuation. Equations (3), (4), and $P=CQ$ for smooth profiles are also sufficient for force balance and the specified two-term condition on the regular shell. Smooth extension to an axis, embeddedness and variation of $H$ are separate requirements of the full problem. Finite angular sampling or a small positive floating-point value alone gives no certificate of positivity.


## 3. Fourier rigidity of a closed-line vacuum construction

Consider the following Weierstrass family in Cartesian coordinates $w=x+iy,z$, defined by
\[
 G(\zeta;\mathbf x)=g(\zeta)+\bar w\zeta^2-2z\zeta-w=0,\qquad
 \mathbf B=\nabla\arg\zeta .
                                                        \tag{5}
\]
Here $g$ is holomorphic on a circular annulus $r_-<|\zeta|<r_+$ with $0\le r_-<r_+\le\infty$, and the chosen nonzero root is regular ($G_\zeta\ne0$). This includes the principal cubic and all supplemental polynomial configurations in the supplied López paper, whose selections of $g$ and explicit maps are given in its main construction and supplemental section “Further configurations and polynomial families”. The exclusion below uses the field ansatz and allows any domain in the line-label plane. [López, local source](refs/vacuum_closed_line_field.tex)

**Theorem.** Suppose that (5) has a single-valued regular branch on a solid torus foliated by compact invariant flux surfaces, with the field smooth and nonzero there. If it has a weak QS generator on the regular region, then, throughout the annulus of $g$,
\[
                g(\zeta)=c_0+c_1\zeta-\bar c_0\zeta^2,
                \qquad c_1\in\mathbb R .                \tag{6}
\]
The resulting field is a translated ordinary azimuthal vacuum field. In particular none of the non-axisymmetric López examples is weakly QS, even after changing the magnetic axis and the flux function. The proof also rules out a helical Boozer generator parallel to $\mathbf B$ on an open set in the excluded cases. Once the closed-line coordinates below exist, the obstruction already holds on any open three-dimensional patch. It involves no assumption on extension of a QS generator across an axis.

**Geometry of the straight fibres.** Put $\zeta=\rho e^{i\phi}$ and
\[
 a=\frac{1-\rho^2}{1+\rho^2},\qquad b=\frac{2\rho}{1+\rho^2},\qquad
 n=b e_R-a e_z,\quad m=a e_R+b e_z,\quad t=e_\phi ,
\]
where $e_R,e_\phi$ are the horizontal unit vectors at the *parameter* angle $\phi$. The complex vector $N=(1-\zeta^2,i(1+\zeta^2),2\zeta)$ equals $(1+\rho^2)e^{i\phi}(m+i t)$. Equation (5) is $N\cdot\mathbf x=g$. Thus at fixed $\rho,\phi$ the physical point has the form
\[
 X=U m+V t+\xi n,\qquad
 U+iV=\frac{e^{-i\phi}g(\rho e^{i\phi})}{1+\rho^2}.
\]
At a simple root $\nabla\zeta=N/G_\zeta$, so $\nabla\rho$ and $\nabla\phi$ are orthogonal and nonzero with common orthogonal $n$. Indeed $N\cdot N=0$ with the bilinear complex dot product. For completeness, $N'\cdot N=0$ and $N\cdot\nabla_{\mathbf x}G_\zeta=-N\cdot N'=0$, so differentiating $\nabla\zeta=N/G_\zeta$ gives $\Delta\zeta=0$ and $\Delta\log\zeta=0$. This verifies the vacuum equations.

Along a field line $\rho$ is fixed, $d\phi/dt_{\rm flow}=H>0$, and $dX/d\phi$ is perpendicular to $n$. Since $m'=a t,\ n'=b t,\ t'=-a m-b n$ (primes here mean $\partial_\phi$), this last condition is precisely $\xi'=bV$. Write
\[
 g(\zeta)=\sum_{j\in\mathbb Z}c_j\zeta^j,\qquad
 U+iV=\sum_{k\in\mathbb Z} K_k e^{ik\phi},\qquad
 K_k=\frac{c_{k+1}\rho^{k+1}}{1+\rho^2}.
\]
The series and all needed derivatives converge on compact subannuli. The drift of $\xi$ per turn is $2\pi b\,\operatorname{Im}K_0$. On a compact regular invariant torus $H$ has a positive minimum, so the line completes indefinitely many turns, while $\xi=n\cdot X$ is bounded. This proves $\operatorname{Im}c_1=0$.

Define $\kappa=b\sum_{k\ne0}\operatorname{Re}(K_k e^{ik\phi})/k$, so $\kappa'=-bV$, and label lines by $\beta=\xi+\kappa+aK_0/b$. The shift by $aK_0/b$ only depends on $\rho$. Then $Y=\mathbf B/H=\partial_\phi$ at fixed $(\rho,\beta)$. In fact $Y\rho=0$, $Y\phi=1$ and $Y\xi=bV$. These are regular local coordinates since $\nabla\rho,\nabla\phi$ are independent and the remaining coordinate runs with unit speed along the fibre $n$.

**The profile and its invariants.** Write $U_k+iV_k=K_k e^{ik\phi}$ and define
\[
 A_k=k+a,\qquad D_k=k+a-b^2/k \quad(k\ne0).
\]
Differentiating $X$ at fixed line labels gives
\[
 X_\phi=-m\sum_{k\ne0} A_k V_k+
                 t\Big(b\beta+\sum_{k\ne0}D_k U_k\Big).
\]
In particular $S=1/H=|X_\phi|^2$ is a quadratic polynomial in $\beta$ whose coefficients are analytic periodic functions of $\phi$. Let $\widehat S_j=(2\pi)^{-1}\int_0^{2\pi} S e^{-ij\phi}\,d\phi$. The mean and the nonzero coefficients have the form
\[
 \widehat S_0=b^2\beta^2+V_0^*(\rho),\qquad
 \widehat S_j=b\beta\,L_j(\rho)+W_j(\rho),\qquad
 L_j=D_j K_j+D_{-j}\overline{K_{-j}},\qquad j\ge1.   \tag{7}
\]
Here $V_0^*$ and $W_j$ are simply the remaining Fourier integrals, independent of $\beta$. Full periods of the formula for $S$ exist even when a given coordinate patch does not cover a full period.

A weak generator commutes with $\mathbf B$, by taking the curl of $\mathbf B\times u=\nabla s$ and using the two zero divergences. Since $uH=0$ it commutes with $Y$ as well. The same properties hold for the constant helical generator in Boozer coordinates because $Y$ has flux-dependent constant angle components, by straight field lines and $b(Y)=1$ (here $b$ denotes the magnetic covector of section 1). Thus in the present coordinates
\[
 u=D+v\partial_\phi,\qquad D=D^\rho\partial_\rho+D^\beta\partial_\beta ,
\]
where all three coefficients depend only on the two line labels. Since $uS=0$, the Fourier equations are $D\widehat S_j+ijv\widehat S_j=0$. For a local patch this follows by real analyticity in $\phi$ of the explicit profile, with the coefficients of $u$ held fixed for each pair of labels. In particular $D$ annihilates $\widehat S_0$ and $|\widehat S_j|^2$. For a weak generator, $D$ is nonzero by $\mathbf B\times u=\nabla s\ne0$. Thus the Jacobian of these two real invariants with respect to $(\rho,\beta)$ must vanish. The means and Fourier powers are used because they are unchanged by any choice of the origin of phase on a line.

Use the order $(\partial_\beta\widehat S_0)(\partial_\rho|\widehat S_j|^2)-(\partial_\rho\widehat S_0)(\partial_\beta|\widehat S_j|^2)$. Its $\beta^3$ coefficient from (7) is
\[
                         2 b^4\,\partial_\rho |L_j|^2 .
\]
It must vanish for every $\rho$ in an interval since the Jacobian is a polynomial vanishing on an open set. Hence $|L_j|$ is constant on an interval, and then on $0<\rho<\infty$ because $L_j$ for this fixed $j$ is the explicit rational function in (7), even if $g$ itself only exists on a narrow annulus. No analytic continuation of $g$ is being used here. If instead the helical generator has $D=0$ throughout a patch, then $\partial_\phi S=0$ there. Every nonzero $\widehat S_j$ in (7) must vanish there, which gives $L_j=0$ and the same constancy conclusion. If $D$ is nonzero anywhere, apply the previous argument on that open set.

**Classification.** For $j>1$ the positive-index term in $L_j$ grows as $(j-1)c_{j+1}\rho^{j-1}$ at infinity, while the negative-index term tends to zero. Near zero the latter has leading term $(1-j)\bar c_{1-j}\rho^{1-j}$, while the former tends to zero. Constant modulus therefore forces $c_{j+1}=c_{1-j}=0$. For $j=1$, $D_1=a(1+a)$ and $D_{-1}=a(1-a)$, giving
\[
 L_1=\frac{a(1-a)}{1+\rho^2}(c_2+\bar c_0).
\]
It vanishes at $\rho=1$ and its real prefactor is not identically zero. This proves (6). Finally translate by the point with horizontal complex coordinate $c_0$ and vertical coordinate $c_1/2$. In the translated coordinates (5) reads $\bar w'\zeta^2-2z'\zeta-w'=0$. For $w'\ne0$ either root is $(z'\pm\sqrt{z'^2+|w'|^2})/\bar w'$. Its phase gradient is $\nabla\arg w'$. This implies ordinary rotational symmetry, and every domain foliated by its complete circular lines is rotationally invariant. This completes the theorem.


## 4. A generic exclusion with the flux surface fixed

**Theorem.** Fix any smooth embedded torus $S\subset\mathbb R^3$. For an open dense set of positive smooth functions $q$ on $S$, there is no nonzero magnetic field on the leaf compatible with the tangential equilibrium and divergence equations of section 1 and with two-term QS. This holds even allowing the projectivized condition $kP-lQ=0$ for any real $(k,l)\ne(0,0)$, including the limiting case $Q=0$. Openness and density hold in the smooth topology and in $C^m$ for, e.g., integer $m\ge5$. The varying datum is the normal spacing $q=|\nabla s|$, not the shape of $S$. Any such $q$ is geometrically realizable in a collar by using signed normal distance $\delta$ and setting $s=s_0+\delta q(y)$.

**An explicit choice of spacing giving a complex obstruction.** Flatten the conformal class of $h$ by solving $\Delta_h f=K_h$ with the divergence-of-gradient convention. The right side has integral zero by Gauss–Bonnet. The elliptic solution makes $e^{2f}h$ flat by the conformal curvature formula. A complete oriented flat torus is a translation quotient of the Euclidean plane because its simply connected complete flat cover is the plane, and any orientation-preserving Euclidean isometry with nontrivial rotational part has a fixed point, impossible for a deck transformation. Thus on the cover we can write $h=A^{-1}(dX^2+dY^2)$ with $A$ positive and lattice periodic. It is nonconstant. Indeed, at a point farthest from a fixed point off $S$, the maximum condition on squared Euclidean distance gives a definite second fundamental form (in the radial normal direction), and hence strictly positive Gaussian curvature there. A constant $A$ would give zero curvature everywhere.

Choose a point $y_*$ with $dA\ne0$ and put the $X$ direction along a vector of the dual lattice oblique to $dA(y_*)$, avoiding both parallelism and orthogonality. Such directions are dense. Scale a constant $\omega>0$ so that $\omega X$ has periods in $2\pi\mathbb Z$. Choose a positive smooth $2\pi$-periodic function $q_*(\theta)$ with at least five distinct stationary **values**, for instance by putting five separated smooth bumps of different heights on a positive constant. Try spacings $q_N=q_*(N\omega X)$. For these, a basis of the two allowed magnetic covectors is exactly $q_N\,dX,dY$. They are closed, and their weighted contravariant vector densities are respectively $(1,0)$ and $(0,1/q_N)$, both divergence free. The forms are independent in cohomology since the average of $q_N$ over its $X$ phase is positive. This proves the assertion about the basis also by (3).

We allow complex periods $t,v$ in this step, extend all quadratic forms bilinearly, and write $q=q_N$. Then $\mathbf B=A(qt\,\partial_X+v\,\partial_Y)$, $H=A(q^2t^2+v^2)$, and $\mathbf B\times\nabla s$ has angle components $q A(v,-qt)$ after choosing positive orientation (a reversal can be absorbed into $k$). At any stationary phase of $q$ the common projectivized QS equation reduces to
\[
 (q^2t^2+v^2)
 \big[q(kv-lt) A_X-(kq^2t+lv) A_Y\big]=0.             \tag{8}
\]
Suppose arbitrarily large $N$ admitted a solution with $[t:v],[k:l]\in\mathbb{CP}^1$. Normalize each pair in the Euclidean complex norm and pass to a convergent subsequence. For each of the five selected phases choose points tending to $y_*$ realizing exactly that phase (move $O(1/N)$ in the $X$ direction in a lift). Thus (8) holds in the limit at five distinct values of $q$, with the *same* limiting pairs and $A_X,A_Y$ evaluated at $y_*$. Its degree in $q$ is at most four. It is identically zero. The first factor is not the zero polynomial. Since $A_X A_Y\ne0$, the second implies $kt=lv=kv-lt=0$, impossible for two nonzero pairs. This proves that for all sufficiently large $N$ there is **no complex projective solution**.

**Why this gives density.** Fix one such spacing $q_{\rm good}$. In (3) use closed representatives of a fixed real cohomology basis. For any point $x$ let $P_x(t,v),Q_x(t,v)$ be the two cubic evaluation polynomials. A common projective solution exists exactly when some $[t:v]$ annihilates all binary sextics
\[
 M_{xy}=P_x Q_y-P_y Q_x,\quad x,y\in S .
\]
Indeed vanishing says that the rows $(P_x,Q_x)$ at that $[t:v]$ span a space of dimension at most one, including the zero-row case. At $q_{\rm good}$ choose one nonzero $M_{xy}$ as $M_1$. It has finitely many projective roots. For each root select another minor which is nonzero there. Some fixed linear combination $M_2$ of the latter minors is nonzero at all the roots, since finitely many proper hyperplanes cannot cover the coefficient space. The homogeneous binary resultant $\operatorname{Res}(M_1,M_2)$ is nonzero. This is simply the determinant of the Sylvester map $(U,V)\mapsto U M_1+V M_2$ from pairs of degree-five binary forms to degree-eleven forms. The map between these two dimension-twelve spaces has a kernel exactly when the sextics share a factor (or one vanishes), by factorization over $\mathbb C$.

Keep these points and combination fixed. For any competing positive $q_0$, set $q_\tau=(1-\tau)q_0+\tau q_{\rm good}$. The harmonic representatives, their derivatives needed in the cubics, and the resultant are real analytic in $\tau$ on a neighborhood of $[0,1]$. To see this, the coefficients of (3) depend analytically on $1/q_\tau$, and on mean-zero functions the uniformly elliptic inverse depends analytically by the local Neumann series for an invertible operator. One can take the fixed-volume divergence operator $H^4/\mathbb R\to H^2_0$, an isomorphism by elliptic regularity and the variational result. Its coefficients have more than the needed derivatives for $m\ge5$, and $H^4(\mathbb T^2)$ embeds into $C^2$. The determinant uses only finitely many evaluations and algebraic operations. Nonzero at $\tau=1$, it is nonzero arbitrarily close to $\tau=0$ by the one-variable identity theorem. Nonvanishing is also open by the same elliptic dependence. More directly, absence of a projective solution is open by compactness of the normalized pairs. This proves the theorem.

This is a statement about generic *prescribed flux geometry*. It does not establish density within a family already constrained to consist of exact equilibria with unknown flux geometry. It identifies an independent obstacle even on a torus of revolution, where the Killing spectral gap in (1) is zero.


**A residual gap even for approximate fields on the fixed geometry.** Assume there is no real projective solution of the leaf test for the given $(S,q)$. For $b\in H^1(T^*S)$ put $\mathbf B=b^\sharp$ and evaluate $P,Q$ as in section 2. Then
\[
 \inf_{\|b\|_{L^2}=1,\ k^2+l^2=1}
 \left(\|d_S b\|_2+\|d_S(q^{-1}*b)\|_2+\|kP-lQ\|_1\right)>0 .       \tag{8a}
\]
All norms may use the induced area. To prove this, the first two operators together form a first-order elliptic system $D$, since wedging both $b$ and $*b/q$ with the same nonzero covector has trivial simultaneous kernel. The compact-surface elliptic estimate bounds $\|v\|_{H^1}$ by a constant times $\|Dv\|_2+\|v\|_2$. On the $L^2$-orthogonal complement of the two-dimensional harmonic kernel this improves to $\|v\|_{H^1}\le C\|Dv\|_2$. A normalized violating sequence, compactness in $L^2$, and the first estimate would give a nonzero kernel element in the complement. A minimizing sequence with all three residuals tending to zero would therefore converge in $H^1$ along a subsequence to a unit harmonic representative, and the normalized scalar pair also has a convergent subsequence. The cubics $P,Q$ are continuous $H^1\to L^1$ on a surface since they contain at most two undifferentiated factors times one differentiated factor, and $H^1\hookrightarrow L^4$ (terms with three undifferentiated factors are harmless). The limit would be a projective solution, a contradiction. The gap concerns continuum norms on the specified geometry.

The gap in (8a) can be bounded from finite-dimensional surface data and elliptic constants. Write $d=\|d_S b\|_2+\|d_S(q^{-1}*b)\|_2$, and let $h$ be the kernel projection of the unit field $b$. Take $C_D$ with $\|b-h\|_{H^1}\le C_D d$ and $K$ with $\|h\|_{H^1}\le K$ on the kernel unit ball. For unit kernel representatives let $m$ be the minimum of the smaller eigenvalue of the $2\times2$ Gram matrix of $P,Q$ in $L^2$, and let $U$ bound $|kP-lQ|$ on that compact family over $k^2+l^2=1$. Absence of a projective solution gives $m>0$. In the basis (3), the entries of the Gram matrix are binary sextics, with the periods constrained to the ellipse $\|h\|_2=1$. For example its determinant divided by its trace bounds the smaller eigenvalue from below. The inequality $\|f\|_2^2\le\|f\|_\infty\|f\|_1$ gives a kernel gap $\gamma=m/U$ in $L^1$.

Let $L_S$ be a uniform constant in the cubic estimate $\|f(b)-f(h)\|_1\le L_S(\|b\|_{H^1}+\|h\|_{H^1})^2\|b-h\|_{H^1}$ for $f=kP-lQ$. It follows by subtracting one factor at a time and using the surface Sobolev inequality. If $C_D d\le1/2$, orthogonality gives $\|h\|_2\ge\sqrt{3}/2$. Homogeneity and the cubic estimate give $\|f(b)\|_1+L_S(2K+1)^2 C_D d\ge (3\sqrt3/8)\gamma$. Thus an explicit lower bound for (8a) is the smaller of $(2C_D)^{-1}$ and $(3\sqrt3/8)\gamma/\max\{1,L_S(2K+1)^2 C_D\}$. This specifies which integral, elliptic and interpolation constants a certified numerical implementation would need.

**A near-symmetric explicit instance.** Take a round ring torus with $R=R_0+r_0\cos\theta$. It has flat conformal coordinates $x=\int_0^\theta r_0\,du/(R_0+r_0\cos u)$ and $y=\phi$ with $A=R^{-2}$ depending on $x$ alone. Let $L$ be the period of $x$. For *every* $0<|\epsilon|<1$, the realizable spacing
\[
                    q=1+\epsilon\cos(2\pi x/L+y)
\]
rules out two-term QS on this leaf. To see this, rotate flat coordinates so $X$ points along the phase gradient and $Y$ is orthogonal. At a fixed $x$ with $A'(x)\ne0$, varying $y$ sweeps all phases, while $A,A_X,A_Y$ stay fixed and both derivatives are nonzero. Use the explicit representatives $q\,dX,dY$ above. Without imposing $q_X=0$, the left side of (8) acquires only the additional term $2A q^2t^2(kv-lt)q_X$, by the derivative of $q^2t^2$ in $H$. At opposite phases the derivative changes sign while $q$ is unchanged. Adding the two equations gives (8) for an entire interval of $q$. The same polynomial contradiction applies. This example excludes even projective complex solutions for arbitrarily small nonzero departures from constant spacing.

## 5. A flux-label-free differential test and generic vacuum domains

Write $L=\mathbf B\cdot\nabla$ and define the three-form
\[
             \mathcal D(\mathbf B)=dH\wedge d(LH)\wedge d(L^2H).        \tag{9}
\]
For either a weak generator or a Boozer helical generator, $[u,\mathbf B]=0$ and $uH=0$, as in section 3. Hence $u(L^jH)=0$ for every $j$. A nonzero $u$ forces (9) to vanish pointwise. For example, in the analytic vacuum case it takes just one nonzero value of (9) to exclude QS on **any open subset of the same connected physical domain**, by analyticity of harmonic fields. Choosing another foliation cannot circumvent (9).

There is also a **local converse** for the weak condition, for every smooth solenoidal $\mathbf B$ on the open set where $x=H$, $y=LH$ have independent differentials and $y\ne0$. If (9) vanishes identically there, shrink to a coordinate neighborhood. Then $L^2H=f(x,y)$ for a smooth $f$. Put $W=\nabla x\times\nabla y$. A positive $\lambda(x,y)$ solving
\[
            y\,\partial_x\lambda+f\,\partial_y\lambda=-f_y\lambda
\]
exists locally by characteristics since $y\ne0$. Now $\lambda(f\,dx-y\,dy)$ is closed by this equation, and nowhere zero. Let $ds$ be this form. Then $u=\lambda W$ obeys $\mathbf B\times u=\nabla s$, $\operatorname{div}u=0$ and $uH=0$ by direct substitution. In vacuum the additional necessary and sufficient local condition for the finite two-term form on this set is
\[
                         W(W\cdot\mathbf B)=0.                         \tag{10}
\]
Indeed any weak generator there must annihilate $x,y$ and so has the form $\lambda W$ with $W\lambda=0$ by zero divergence. With $d\mathbf B^\flat=0$ and $[u,\mathbf B]=0$, Cartan's formula gives $\mathbf B(u\cdot\mathbf B)=(\mathcal L_u\mathbf B^\flat)(\mathbf B)=uH=0$. The remaining condition for $u\cdot\mathbf B$ to be a local function of $s$ is $u(u\cdot\mathbf B)=0$, which is exactly (10). Global reconstruction also requires continuation through extrema, compatible periods and a nested axis.

For an exact pressure equilibrium one can use the same calculation to obtain a **complete local test** which distinguishes the weak and finite two-term conditions on this rank-two set. Assume $dp\ne0$ and $y=LH\ne0$. The pressure is known up to a constant by force balance. The weak condition with $\mathbf B\times u=\nabla p$ holds locally precisely when $dp\wedge dx\wedge dy=0$. Indeed necessity follows since $u$ annihilates $p,x,y$. Conversely this wedge condition gives $p=p(x,y)$ locally. From $Lp=yp_x+(L^2H)p_y=0$ and $dp\ne0$ it follows that $p_y\ne0$. Thus $\lambda=-p_y/y$ gives $dp=\lambda((L^2H)\,dx-y\,dy)$, and $u=\lambda W$ has the required cross product, zero divergence and $uH=0$. For this generator $C=\mathbf B\cdot u$ already satisfies $\mathbf B C=0$. In fact $[u,\mathbf B]=0$, and Cartan's formula evaluated on $\mathbf B$ gives $uH=d\mathbf B^\flat(u,\mathbf B)+\mathbf B C$. The two-form term is $-J\cdot\nabla p=0$ by force balance. Finally $uC=\lambda^2 W(W\cdot\mathbf B)$ since $W\lambda=0$. The two independent tangent directions on a pressure leaf are $\mathbf B$ and $u$. Consequently (10) is exactly the extra condition making $C$ a local pressure function. This test eliminates both unknown profiles from the local pressure problem and applies even on closed lines.

On a vacuum shell where $W\cdot\mathbf B\ne0$ there is a particularly short **global reconstruction** for the $C\ne0$ branch. Use the flux relabeling $d\chi=ds/C(s)$ to normalize the generator to $\mathbf B\cdot u=1$. It must be $u=W/(W\cdot\mathbf B)$, since it annihilates $H,LH$. Thus the only possible gradient is the explicit covector
\[
 \eta=\frac{(L^2H)dH-(LH)d(LH)}{W\cdot\mathbf B}.
\]
It must be exact. Conversely, if $\eta=d\chi$, set $u=W/(W\cdot\mathbf B)$. Then $\mathbf B\times u=\nabla\chi$ and $uH=0$. To check divergence, write $u=(\mathbf B+\nabla\chi\times\mathbf B)/H$. The numerator is solenoidal in vacuum, and $uH=0$ gives $\operatorname{div}u=0$. Where $d\chi\ne0$ this constructs a two-term generator. At $W\cdot\mathbf B=0$ one can still use this reconstruction if the covector extends smoothly from a dense regular set, checking the resulting field by the displayed formula involving $\nabla\chi$. On a bounded smooth connected shell where $\eta$ is regular up to the boundary, exactness is equivalent to
\[
                   \min_{\int f=0}\|df-\eta\|_{L^2}^2=0.
\]
This minimum over $H^1$ is attained by Poincaré and Lax–Milgram for the scalar Neumann problem. Its residual includes nonzero periods as well as local failure of closedness. For smooth data a zero residual supplies a smooth primitive. Nesting, the axis and the field strength variation must be verified from that primitive.

**A lower-derivative inverse test for closed vacuum lines.** Suppose the potential angle and two line labels give a product chart $(a^1,a^2,\phi)$, $\mathbf B^\flat=d\phi$, $\mathbf B=H\partial_\phi$. Normalize the potential period to $2\pi$ as necessary. Write $S=H^{-1}$ and the volume as $S\,\omega\wedge d\phi$, where the area form $\omega$ on the label plane is independent of $\phi$ by $\operatorname{div}\mathbf B=0$. Use the $L^2(d\phi)$ inner product along one complete line, and set
\[
 G_{ij}=(S_{a^i},S_{a^j}),\quad h_i=(S_{a^i},S_\phi),\quad k=(S_\phi,S_\phi).
\]
Where $G$ is positive definite there is a necessary and sufficient test for a finite two-term generator with nonzero transverse component, locally in the label plane. Compute $U=-G^{-1}h$. The conditions are
\[
           k-h^TG^{-1}h=0,\qquad d(\iota_U\omega)=0,\qquad U\ne0.       \tag{10a}
\]
Indeed any commuting generator has the form $D+v\partial_\phi$ with $D,v$ independent of $\phi$. Its contraction with the magnetic covector is $v$. A finite two-term generator requires $v=C(s)$, which cannot vanish here since $D^i S_{a^i}=0$ and $G>0$ would imply $D=0$. Relabel by $ds_{\rm new}=ds/C(s)$ and divide the generator by $C$. Then $v_{\rm new}=1$, so $U^i S_{a^i}=-S_\phi$. The first equation of (10a) is precisely equality in the least-squares projection, and fixes $U$ uniquely. The flux equation is $ds_{\rm new}=\iota_U\omega$ by contraction of the volume form. Conversely the closed form is locally exact and nonzero. The constructed $U+\partial_\phi$ preserves $S$ and the volume because $U$ preserves $\omega$, and has covector contraction one. On a whole simply connected label disk the primitive is global when the data extend, and its level sets directly check the nested-axis requirement. Degeneracies of $G$ require separate treatment. This version uses first angular and label derivatives and complete waveforms, and can reconstruct a candidate label as well as reject one.

**Generic-domain theorem.** In an open dense set of parametrized smooth solid-torus domains, the nonzero vacuum field tangent to the boundary has $\mathcal D\ne0$ somewhere, and hence admits no QS on any open subset. The topology can be taken as $C^m$ with any integer $m\ge8$, or $C^\infty$. This holds in every knot type. The ambient space here consists of all domains. A relative result in an integrable family follows below. The explicit witness in the proof *does* have nested tori and only closed lines.

**Analytic dependence on the immersion.** Let $M=S^1\times\overline{\mathbb D}$ and let $F:M\to\mathbb R^3$ be a $C^m$ immersion, including at the boundary. The use of immersions for a continuation argument allows different sheets of the image to cross during the proof. The theorem concerns embedded physical domains. With pullback metric $g=(DF)^TDF$, the normalized magnetic covector is $\alpha=d\sigma+df$ where $\sigma$ is the first $2\pi$-periodic coordinate and $f$ is single-valued with zero reference mean. It uniquely minimizes $\int_M|d\sigma+df|_g^2\,dV_g$ among all such exact corrections. Coercivity on mean-zero $H^1$ gives the minimizer. Its weak equation gives zero divergence and the natural zero-normal boundary condition. The representation of $\alpha$ gives closedness. Conversely every closed covector is a multiple of $d\sigma$ plus an exact form because $H^1_{\rm dR}(M)=\mathbb R[d\sigma]$, and this solution is unique for the chosen period. In a physical domain the harmonic vector field is analytic in the interior, as its Cartesian components solve Laplace's equation.

Use the global product coordinates and reference measure $d\sigma\,dy^1dy^2$. Set $A^{ij}=\sqrt{\det g}\,g^{ij}$. On the open set of immersions $F\mapsto A$ is real analytic in $C^{m-1}$. The elliptic Neumann operator
\[
 f\longmapsto\big(-\partial_i(A^{ij}\partial_j f),\;
                      n_i A^{ij}\partial_j f|_{\partial M}\big)
\]
is an isomorphism from mean-zero $H^7$ to the compatible pairs in $H^5(M)\times H^{11/2}(\partial M)$ (the sum of the two integrals is zero). Here $n$ is the unit normal in the reference product metric. This follows from the variational inverse, the smooth boundary Neumann regularity estimate through order seven, and uniqueness up to constants. The image space is fixed independently of $F$. Substituting $-d\sigma$ as gradient forcing gives compatible data. The inverse is analytic locally by the Neumann series, hence so are $f$ in $H^7$ and the contravariant $\alpha^\sharp$ in $H^6$. In dimension three this controls all three classical derivatives needed in (9). Take the coefficient of (9) in reference volume, square it and integrate over $M$. The resulting real functional $\mathcal I(F)$ is analytic by the Sobolev product and embedding estimates, and $\mathcal I(F)>0$ exactly when (9) is nonzero somewhere. In particular this positivity is independent of the parametrization and sign of the period.

**A witness with complete closed lines.** In cylindrical coordinates $R,\phi,z$ consider the harmonic potential
\[
                 \Phi_\epsilon=\phi+\epsilon Rz\cos\phi .
\]
Only its differential must be single-valued. It is harmonic for $R>0$ since the second term is $\epsilon xz$ in Cartesian coordinates. Start with a small disk about $(R,z)=(2,1)$ in the $\phi=0$ section. The field $\mathbf B_\epsilon=\nabla\Phi_\epsilon$ has positive angular velocity for small $|\epsilon|$ on a fixed neighborhood of the swept disk. Indeed the line equations in $\phi$ reduce to the smooth nonautonomous system with independent variable $v=\sin\phi$,
\[
 \frac{dR}{dv}=\frac{\epsilon R^2 z}{1-\epsilon Rzv},\qquad
 \frac{dz}{dv}=\frac{\epsilon R^3}{1-\epsilon Rzv}.
\]
Solve with initial data in the disk at $v=0$. Compactness and continuous dependence give a smooth solution on $[-1,1]$ for small $|\epsilon|$, with disk embeddings at each $v$ by uniqueness. Composing with $\sin\phi$ gives an embedded solid torus, a full foliation by sweeping concentric circles, and identity first-return map. Its normalized tangent vacuum field is exactly $\nabla\Phi_\epsilon$. The boundary is among the invariant tori.

In the order $(R,\phi,z)$, $H_0=R^{-2}$ and $L_0=R^{-2}\partial_\phi$. To first order in $\epsilon$,
\[
 LH=-4\epsilon z R^{-3}\cos\phi+O(\epsilon^2),\qquad
 L^2H=4\epsilon zR^{-5}\sin\phi+O(\epsilon^2).
\]
For example the first coefficient is $\nabla(xz)\cdot\nabla H_0+L_0(2L_0(xz))$. Taking the wedge gives
\[
 \mathcal D=\big(-32\epsilon^2 z R^{-11}+O(\epsilon^3)\big)
                      dR\wedge d\phi\wedge dz .
\]
The expansion is an ordinary Taylor expansion of smooth explicit expressions on a compact set away from $R=0$. At $(2,0,1)$ its quadratic term is nonzero. This proves positivity for every sufficiently small nonzero $\epsilon$. The center and major radius can equally be chosen by translating and scaling the example, and the disk can be arbitrarily small.

**Why the witness suffices in every knot type.** An analytic functional on a connected open subset of a real Banach space which vanishes on an open ball vanishes everywhere in that component. For instance the set of points where all its Taylor coefficients vanish is both open, by analyticity, and relatively closed, by continuity of the derivatives. We verify that from every embedding one can reach a witness in the larger open set of immersions.

First shrink the transverse coordinates of $F$ by mapping $(\sigma,y)$ to $(\sigma,\delta y)$ with $\delta$ decreasing from $1$ to a small positive number. With $\gamma(\sigma)=F(\sigma,0)$ and $E_j=\partial_{y^j}F(\sigma,0)$ one can then interpolate to $\gamma+\delta\sum_j E_j y^j$ through immersions. After dividing its transverse derivative columns by $\delta$, the derivative of either endpoint is uniformly $O(\delta)$ from the invertible frame $(\gamma',E_1,E_2)$. Orthogonally project $E_1,E_2$ to the normal plane of $\gamma$ by continuously removing their tangent components while keeping the projections independent. Orthonormalize the two normal columns by deforming their positive definite Gram matrix inverse square root from the identity. For small $\delta$ all these tubes are immersions by the same uniform frame estimate.

Any smooth periodic regular core $\gamma$ can be joined through regular periodic curves to a round circle. Indeed rotate a parametrized round circle $\gamma_c$ by a rotation $O$ such that the unit tangents of $O\gamma_c$ and $\gamma$ are nowhere opposite at matched parameters. Such $O$ exist because for each $\sigma$ the forbidden rotations form a smooth circle in $SO(3)$, and their union is the smooth image of a compact two-dimensional circle bundle, of measure zero in $SO(3)$. The straight interpolation of the two curves now has nonzero derivative everywhere. Transport the orthonormal normal frame along this homotopy, for example by the rotation ODE with angular velocity $T\times\partial_t T$ for its unit tangent $T$. It stays smooth and periodic. A sufficiently thin tube is an immersion for the entire path by compactness, irrespective of core self-intersections. At the last circle the orthonormal frame may twist, but the image is the ordinary round tubular domain. The witness deformation of this domain, applied with the same parametrization, reaches $\mathcal I>0$. All arguments for this path can be made with smooth starting embeddings since any $C^m$ embedding can first be approximated in $C^m$ by a smooth one and joined by a short line segment of embeddings. This avoids loss of a derivative when forming a frame from $F$.

It follows that the zero set of $\mathcal I$ has empty interior near every embedding. Embeddings of the compact manifold with boundary are open in $C^1$, so positivity is open dense among embeddings. For the smooth topology, use the same argument in $C^m$ with $m$ as large as the prescribed finite set of seminorms, then approximate a positive embedding by a smooth one. This also proves the statement for the corresponding quotient topology of unparametrized domains. 


**A generic exclusion inside an integrable vacuum class.** There is also a class in which *every* field has nested tori and closed lines and failure of QS is open dense. Start with the round tube in the witness construction and restrict to nearby embeddings equivariant under the domain reflection $\sigma\mapsto\pi-\sigma$ and the physical reflection $(x,y,z)\mapsto(-x,y,z)$. Take a connected ball in this closed linear subspace of maps, small enough that all maps are embeddings and the $\sigma$ velocity of the normalized harmonic field is positive. The latter is open by the Neumann estimates above. The reference round embedding has $\sigma$ equal to cylindrical azimuth. Every field in this ball reverses under the reflection because its pulled-back metric is invariant and the reflection negates the normalized period, so uniqueness gives the negative covector and hence the negative vector field. Each orbit goes from one pointwise fixed meridional disk ($\sigma=\pi/2$) to the other ($\sigma=3\pi/2$). Its reflected time-reversal is precisely the continuation from there back to the initial point by ODE uniqueness. Positivity of the angular velocity makes this the full first return. Sweeping concentric circles on the first disk gives nested smooth tori around a closed core. The witness embeddings above are equivariant because their section coordinates depend on $\sin\phi$, and occur arbitrarily close to the round embedding. Restricting the same analytic $\mathcal I$ to this ball now proves open density of $\mathcal I>0$ *relative to this class*. Thus destroying the flux surfaces is unnecessary for the generic obstruction to act.

There is a stronger global obstruction in the one-turn closed-line setting. The *period* $T(a)$ of $\dot x=\mathbf B(x)$ on the line through a meridional disk point $a$ is invariant under any transverse commuting symmetry $u$ because the $u$-flow conjugates the time-parametrized magnetic orbits, preserving their minimal periods. Thus $T$ is constant on every connected torus tangent to the independent fields $\mathbf B,u$. If $T$ has no critical point on the label disk, such a torus cannot exist because its transverse disk intersection would contain a closed regular contour of $T$. A closed contour in a disk bounds a subdisk on which $T$ either is constant or has an interior extremum, contradicting nonvanishing differential.

At the round domain $T(R,z)=2\pi R^2$, a submersion. For any sufficiently small perturbation with positive $\sigma$ velocity and identity one-turn return, $T$ stays a submersion on the material disk. Indeed solve $da/d\sigma=B^a/B^\sigma$ and integrate $1/B^\sigma$ over one turn. Smooth ODE dependence and the Neumann estimate give $C^1$ closeness of this function of initial data to $2\pi R^2$. In particular **every** field in a sufficiently small reflection-equivariant ball above is excluded for a regular transverse weak generator on compact tori, independent of how the tori are chosen. The generic three-form result additionally excludes local generators and covers parallel helical generators. The exactly round field itself has the familiar parallel rotational generator in its resonant Boozer chart.

## 6. Fourier tests for closed-line pressure equilibria

Suppose that in coordinates consisting of two line labels and an angle $\zeta$, $\mathbf B=\omega(p)\partial_\zeta$ for nonzero $\omega$. A weak generator tangent to pressure levels commutes with $\partial_\zeta$ and annihilates $H$. Its coefficients therefore depend only on the labels. If its component on the label space is $D$, then $D$ is nonzero and tangent to a pressure contour, and
\[
                    D\,|\widehat H_j|^2=0\qquad(j\in\mathbb Z).         \tag{11}
\]
This follows by taking Fourier coefficients of $uH=0$ as in section 3. In particular each power must be constant around each connected regular pressure contour. A parallel Boozer generator would require $H_\zeta=0$. The nonzero harmonics below exclude this alternative on an open region. The magnetic *time* angle in this test matters. Arbitrary reparametrizations of individual closed orbits need not preserve their Fourier powers.

**Stretched Solov'ev families.** In Landreman's integer-$\iota$ family and the vertically asymmetric extension by Issan et al., the horizontal position has only frequency one and
\[
 z=z_c+\Omega^{-2}\big(v\cos(2\zeta+\gamma)-u\sin(2\zeta+\gamma)\big),
 \qquad \mathbf B=\Omega X_\zeta .
\]
Here $u,v$ in this display are the authors' line labels, $\Omega>0$ is constant, and Landreman's case has $\Omega=1,\gamma=z_c=0$. The pressure contours are $(u-u_a)^2+v^2=\mathrm{const}$ with $u_a=-\Omega^2\epsilon/2$. Only $B_z^2$ contributes to mode four in $H$, giving $|\widehat H_4|=(u^2+v^2)/\Omega^2$. This is nonconstant on every positive-radius pressure circle if $\epsilon\ne0$. Thus these exact finite-pressure equilibria fail even the weak condition on regular pressure shells. [Landreman, field-line map and pressure](refs/analytic_3d_equilibrium.tex) · [Issan et al., asymmetric extension](refs/equilibria_without_stellarator_symmetry.tex)

**All three arbitrary-field-period families.** Use the notation $m_i,C_i,N,\rho,\eta$ of Issan et al.'s field-aligned map, for which $\mathbf B=X_\zeta$. Write $a=m_1 C_1$, $b=m_3 C_3$, $d=m_2 C_2$ and $e=m_2\eta C_4$, all real. Then
\[
 B_x+iB_y=i e^{im_2\zeta}\big(a e^{-iN\zeta}+d+ie-b e^{iN\zeta}\big),
 \qquad B_z=NC_5\cos(N\zeta).
\]
Their formulas give $a,b>0$, $N^2 C_5^2/4=ab$, and $E=(a+b)^2+d^2+e^2$ is an affine function of pressure with nonzero slope. Direct multiplication of $H$ gives $\widehat H_{2N}=0$, $\widehat H_0=E$, and
\[
 \widehat H_N=(a-b)d+i(a+b)e,\qquad
 |\widehat H_N|^2=(a+b)^2 E-(a+b)^4-4ab\,d^2 .
\]
Thus in coordinates $(\rho,E)$, valid at $\eta\ne0$ since $m_2C_4\ne0$ on the regular domains in question, the slope of the Fourier power with respect to $E$ is $(a+b)^2$. If (11) held on an open set, the power would be a function of $E$ alone, forcing this slope to be independent of $\rho$ there. But $a$ and $b$ are positive multiples of $\rho^{m_1}$ and $\rho^{-m_3}$ respectively, with both exponents nonzero. Their sum cannot be constant on an interval (even equal exponents would add with the same sign). This rules out weak QS on every open pressure shell in all three families, for every allowed field period and branch. [Issan et al., field and pressure formulas](refs/equilibria_arbitrary_field_periods.tex)

**The straight elliptical seed and its toroidal perturbation.** The supplied Gómez-Serrano–Liehr–Taylor construction uses the straight-cell seed
\[
 X=L\zeta e_y+\iota R_{\alpha(\zeta)}
       \begin{pmatrix}a&0\\0&b\end{pmatrix}
       r\binom{\cos(\theta-\alpha(\zeta))}{\sin(\theta-\alpha(\zeta))},
 \quad \mathbf B=X_\theta,\quad p=p_a-r^2,
\]
where $\iota$ includes the displayed plane into the $xz$-plane, $a=\sqrt{1+\rho_*}$, $b=\sqrt{1-\rho_*}$ and $0<\rho_*<1/4$. Put $t=\theta-\alpha$. With the orientation $(p,\theta,\zeta)$ the volume density is $\nu=L ab/2$. The speed is $H=r^2(1-\rho_*\cos 2t)$. A generator normalized by $\mathbf B\times u=\nabla p$ must have $u^\zeta=1/\nu$. At $H_\theta\ne0$, $uH=0$ fixes $u^\theta=\alpha'/\nu$ uniquely. These components extend through the extrema and give a divergence-free weak generator. Its magnetic covector contraction is
\[
       \mathbf B\cdot u
       =\nu^{-1}X_\theta\cdot(X_\zeta+\alpha' X_\theta)
       =\frac{2r^2}{L}\alpha'(\zeta).
\]
The inner product follows by differentiating the ellipse with $t$ held fixed. The physical rotation term supplies the entire inner product, and its contraction with $X_\theta$ is $ab r^2\alpha'$. Thus the straight nonuniformly twisting seed is weakly QS, and fails the finite two-term condition unless its rotation rate is constant. The straight cell is not the compact Euclidean solid torus in the question.

There is a consequence on the bent branch that needs only the stated $C^2$ asymptotic estimate of the construction. In any such cell, wherever $H_\theta\ne0$ the only possible value of the two-term coefficient at a point is
\[
      C_{\rm req}=\nu^{-1}\big(g_{\theta\zeta}-H H_\zeta/H_\theta\big).
\]
This is just the same cross-product normalization and $uH=0$ before specializing to the ellipse. Here $\zeta$ is the local cell angle and $\nu=\det(X_p,X_\theta,X_\zeta)$ uses that angle. Fix any regular $r>0$ in the common seed disk. Compare two points on that surface having $t=\pi/4$ and $\zeta=\pi/2,\ 3\pi/2$. For $\alpha=\alpha_0+\delta_*(\cos\zeta+\lambda\sin2\zeta)$ their straight-limit coefficients differ in absolute value by $4r^2|\delta_*|/L$, uniformly in $\lambda$, while $H_\theta=2r^2\rho_*$ at both points. The paper's $C^2$ estimate on the periodic part of the bent map yields convergence of $H,H_\theta,H_\zeta,g_{\theta\zeta},\nu$ on the regular cell. After rotating the vectors back, the longitudinal derivative is $L e_y+v_\zeta+N^{-1}e_z\times v$ and the transverse derivatives are those of $v$. The two denominators stay away from zero. Consequently every such family with that estimate fails the two-term condition for all sufficiently large $N$, uniformly on the stated compact parameter interval. This implication does not require an inverse estimate for the QS equations, nor does it decide weak QS of the bent solutions. [Gómez-Serrano, Liehr and Taylor, seed, cell derivatives and $C^2$ estimate](refs/grad_conjecture_counterexamples.tex)


## 7. Vacuum rigidity when a harmonic conjugate exists

The preceding vacuum family has an intrinsic extension. Let $\mathbf B$ be a nonvanishing vacuum field with a regular closed magnetic axis on a smoothly nested solid torus. A local potential $\Phi$ has $d\Phi=\mathbf B^\flat$ and nonzero circulation along the axis. Suppose on a neighborhood of this entire axis there exists a **single-valued** real harmonic function $r$ satisfying
\[
                   \nabla r\cdot\nabla\Phi=0,\qquad
                   |\nabla r|=|\nabla\Phi| .                         \tag{12}
\]
If the field is weakly QS on the regular tori, or satisfies helical Boozer QS there, then the physical field is an ordinary azimuthal field up to rigid motion and constant scaling. In particular it cannot solve the nonsymmetric problem. Condition (12) is an additional hypothesis. Vacuum Maxwell equations by themselves do not supply $r$. The use of “harmonic conjugate” here means exactly (12) and harmonicity in three dimensions.

**Holomorphic data near the axis.** Scale both potentials by the same nonzero constant so that $\phi=\Phi\bmod 2\pi$ winds once along the axis. This is possible since the integral of $\mathbf B^\flat$ in the flow direction is strictly positive. Put $\zeta=\exp(r+i\phi)$. The complex function $\zeta$ is harmonic, its gradient $V$ is nowhere zero, and $V\cdot V=0$ bilinearly, by (12) and the chain rule. Its differential has real rank two. Its complex projective direction $[V]$ is locally a holomorphic function of $\zeta$. To see this, the complex Hessian $T$ of $\zeta$ is symmetric, has trace zero and $TV=0$. In a real orthonormal frame at a point $V$ is a scalar multiple of $(1,i,0)$. The kernel of $d\zeta$ in the complexified tangent space is spanned by $V,e_3$. The equations on $T$ imply $T_{33}=0$ and $T_{23}=iT_{13}$, so $Te_3$ is a multiple of $V$. The differential of $[V]$ therefore vanishes on that kernel. In coordinates $(\operatorname{Re}\zeta,\operatorname{Im}\zeta,\xi)$ this is independence of $\xi$ and the Cauchy–Riemann equation for a projective chart of $[V]$.

The normal $n$ of the two independent gradients, with the sign of section 3, is the stereographic unit vector of
\[
 h=\frac{V_3}{V_1-iV_2},\quad
 N(h)=(1-h^2,i(1+h^2),2h),\quad V\parallel N(h).
\]
A physical rotation may place the projection pole off the compact smooth curve of normals along the axis. Near this curve $h$ is holomorphic as a function of $\zeta$. The function $g=N(h)\cdot\mathbf x$ is holomorphic because its differential is $N(h)\cdot d\mathbf x+(N'(h)\cdot\mathbf x)\,dh$, a complex multiple of $d\zeta$. These are single-valued as data on a whole thin circular annulus of $\zeta$. In detail, $r$ is constant on the axis, which $\phi$ parametrizes once. Flowing a small distance from the axis by $\nabla r/|\nabla r|^2$ gives a periodic section for $(r,\phi)$ with $r$ increasing at unit rate. Restrict the physical expressions for $h,g$ to this section. The local holomorphic fact and compactness then extend this same data throughout a neighborhood of the axis. Fibres at fixed $(r,\phi)$ are portions of the straight line $N(h)\cdot\mathbf x=g$.

**The varying normal.** First take $h$ nonconstant. Let $Y_0(r,\phi)$ be the point of the straight line closest to the origin. Writing $X=Y_0+\xi n$, the magnetic lines are characterized by $r$ fixed and $X_\phi\cdot n=0$, hence $\xi_\phi=-Y_{0,\phi}\cdot n$. The right side is periodic and independent of $\xi$. Its mean vanishes for each $r$ sufficiently near its axis value. A line started on the small section inside an invariant compact tube stays bounded and winds through indefinitely many $\phi$-periods. Thus a periodic choice of primitive gives $X=E(r,\phi)+\beta n(r,\phi)$, with $\beta$ constant on magnetic lines. In these coordinates
\[
   \mathbf B/H=\partial_\phi,\qquad
   S=H^{-1}=|X_\phi|^2=\beta^2 A(r,\phi)+O(\beta),\qquad A=|n_\phi|^2 .
\]
The expression for $S$ is an exact quadratic polynomial. The same formulas hold for any fixed nonzero normalization of the field after normalizing $\Phi$ consistently.

As before, a nonzero commuting generator gives linear dependence as functions of $\phi$ of $S_r,S_\beta,S_\phi$ for each pair of labels in an open set. Evaluate at any three phases. The resulting three-row determinant vanishes as a polynomial in $\beta$, so its highest possible coefficient gives linear dependence of $A_r,A,A_\phi$ on each circle. Indeed it is twice the evaluation determinant of these three functions. Periodic analytic continuation in $\phi$ justifies evaluating at arbitrary phases. Since $h$ is holomorphic and nonconstant, pass to a smaller open radial band free of critical points ($h'$ has only isolated zeros on compact subannuli). Its stereographic normal map pulls the round unit sphere metric back to $A(dr^2+d\phi^2)$, so the curvature equation reads
\[
                (\partial_r^2+\partial_\phi^2)\log A=-2A.            \tag{13}
\]

We claim $A$ is independent of $\phi$. Otherwise on an open radial interval $A$ and $A_\phi$ are independent as real functions of $\phi$ (a positive periodic function cannot be a nonconstant real exponential). There $A_r=c(r) A+d(r) A_\phi$, with smooth coefficients obtained, for example, by inverting their two-by-two Gram matrix. Integration gives $\log A=F(r)+V(\phi+\theta(r))$ with $V$ nonconstant and periodic. Substitution into (13) yields
\[
 F''+\theta''V'+(1+\theta'^2)V''+2e^Fe^V=0 .
\]
Multiply by $V'$ and integrate over a period. Every term vanishes except $\theta''\int(V')^2$, so $\theta'$ is constant. Subtract the equation at two radii, at the same translated phase. Since $e^V$ is nonconstant, $e^F$ must be the same at both radii. But for constant $F$ the integral of the equation over a period is strictly positive. This contradiction proves the claim.

Hence $\partial_\phi$ is Killing for the pulled-back sphere metric. On a spherical patch its pushforward is a nonzero round-sphere Killing field, necessarily the restriction of a rotation because values and skew derivatives of Killing fields at a point determine them along geodesics, and rotations span these three data on $S^2$. The same rotation gives $n_\phi$ on the connected band by continuation. Choose its axis as the vertical direction. In a stereographic chart this says $h_\phi=i d h$ with constant real $d\ne0$. Holomorphicity and periodicity give $h=C\zeta^d$ for a nonzero constant $C$ and an integer $d$ by solving the equation in $r+i\phi$. The identity extends toward the axial circle by holomorphic continuation in the rotated chart (meromorphically if a pole was initially possible). Reverse the vertical orientation by a rotation if necessary and adjust the additive constant of $r$ and the horizontal frame, so $d>0,\ h=\zeta^d$. In this frame the renormalized $g=N(h)\cdot\mathbf x$ is again holomorphic on a band and extends wherever this chart is finite.

**What the remaining Fourier powers force.** Repeat the derivation in section 3 with $e_R,e_\phi$ rotating through $d\phi$. If $\rho=e^r$ then
\[
 a=(1-\rho^{2d})/(1+\rho^{2d}),\quad b=2\rho^d/(1+\rho^{2d}),\quad
 K_k=c_{d+k}\rho^{d+k}/(1+\rho^{2d}),\qquad g=\sum_j c_j\zeta^j .
\]
The fibre drift is now $db V$, forcing $c_d$ real. More explicitly,
$m_\phi=da\,t,\ n_\phi=db\,t,\ t_\phi=-d(a m+b n)$, where $d$ in products is the positive integer. Use $\kappa=db\sum_{k\ne0}U_k/k$, shift $\beta=\xi+\kappa+aK_0/b$, and differentiate. The two sums in $X_\phi$ of section 3 now use $A_k=k+da$, $D_k=k+da-d^2b^2/k$, and constant term $db\beta$. Thus the same coefficient-of-$\beta^3$ argument proves constancy of $|D_jK_j+D_{-j}\bar K_{-j}|$ for every $j\ge1$ (or all nonzero Fourier coefficients vanish in the parallel case). Each expression extends rationally to $0<\rho<\infty$.

For $j>d$ the limits at infinity and zero exclude $c_{d+j}$ and $c_{d-j}$ respectively, with leading powers $\rho^{j-d}$ and $\rho^{d-j}$ and nonzero multipliers $j-d$ and $d-j$. For $0<j<d$ the expression tends to zero at zero and hence is identically zero. Its leading $\rho^{d-j}$ term forces $c_{d-j}=0$ and then $c_{d+j}=0$. At $j=d$ it is $d\,a(1-a)(c_{2d}+\bar c_0)/(1+\rho^{2d})$. Therefore $g=c_0+c_d\zeta^d-\bar c_0\zeta^{2d}$. Applying the translation calculation of section 3 to the root $h=\zeta^d$ gives $\mathbf B=d^{-1}\nabla\arg w'$ in the chosen normalization on an open physical set.

**Parallel fibres.** If $h$ is constant, $n$ is fixed. In a tube about the axis the potential and its conjugate are independent of the coordinate along $n$. In the plane perpendicular to $n$ their inverse is conformal. In a suitable orientation its complex position is $Z(r+i\phi)$, holomorphic with $Z'\ne0$. This follows directly from orthogonal equal gradients in the plane and the inverse function theorem. The inverse branch is periodic on a thin band by the axial section above, or just by using the horizontal component of that section. One has $X=Z+\beta n$, $S=|Z'|^2$, $\mathbf B/H=\partial_\phi$, and $\log S$ is harmonic in $(r,\phi)$. If $S_\phi=0$ on an open set, analyticity gives $\log S=c+2\ell r$ on the band. The holomorphic function $e^{-\ell(r+i\phi)} Z'$ has constant modulus and is constant. The case $\ell=0$ is incompatible with a periodic inverse $Z$ with nonzero derivative, so integration yields $Z=Z_0+C e^{\ell(r+i\phi)}$. This again gives an ordinary azimuthal field up to scale.

Otherwise a generator has components independent of $\phi$ and satisfies $u^r(\log S)_r+u^\phi(\log S)_\phi=0$. If $u^r\ne0$ on some patch, fix $\beta$ there and integrate in $r$ to obtain $\log S=V(\phi+\theta(r))$ on a band, by periodic analytic continuation in $\phi$. The equation $\Delta\log S=0$ and multiplication by $V'$ give $\theta''=0$ if $V$ is nonconstant, then $V''=0$, impossible for a nonconstant periodic $V$. Constant $V$ contradicts the present case as well. Consequently $u^r=0$, and $u^\phi=0$ wherever $S_\phi\ne0$, hence everywhere by continuity and analyticity of $S$. A nowhere-zero generator on a compact regular torus would be everywhere parallel to $n$. This is impossible at a maximum of the height $n\cdot X$ on the torus. We may use a sufficiently small regular torus inside the axial tube.

Finally, equality to the azimuthal field on an open subset extends throughout the connected domain away from its symmetry line by interior harmonic analyticity. Removing a straight line from a connected open three-dimensional domain leaves it path connected (perturb any path slightly in its interior). Smoothness precludes meeting the singular line. The magnetic lines are then entire circles on each compact invariant torus, so the domain and surfaces have the same rotational symmetry. This proves the assertion under (12).


## 8. An axis test for the sheared examples

Suppose a smooth flux label $s$ has nested compact regular tori collapsing to a nonzero regular closed magnetic axis $\Gamma$ at $s=s_a$. In either force balance with smooth pressure constant on the leaves or vacuum, the finite two-term condition on the punctured tube implies that **$H$ is constant along $\Gamma$**. The proof does not require a Morse–Bott extremum, a nonvanishing QS generator on the axis, or any endpoint bound on $C(s)$.

Choose $s$ increasing outwards, put $Z=\nabla H\times\mathbf B$, and let $V(s)$ be the volume inside $S_s$. The two-term equation gives $Zs=C(s)LH$. Coarea and the divergence theorem give the exact identity
\[
 C(s)\int_{S_s}(LH)^2\,\frac{dA}{q}
          =\int_{\Omega_s}\operatorname{div}\big((LH)Z\big)\,dV .    \tag{14}
\]
Suppose $H$ varies on $\Gamma$. The mean of $(LH)^2$ over one magnetic-flow period $T$ of $\Gamma$ is then some $\eta>0$ at every starting point on $\Gamma$. The finite-time averaging operator $T^{-1}\int_0^T f\circ\mathrm{Fl}^{\mathbf B}_t\,dt$ takes continuous functions to continuous functions, so its value for $f=(LH)^2$ is at least $\eta/2$ throughout sufficiently small subtori. The measure $dA/q$ on each $S_s$ is invariant under $\mathbf B$ by the divergence equation in section 1. Integrating the time average thus bounds the left integral in (14) from below by $(\eta/2)V'(s)$. The right side in absolute value is at most $K V(s)$ for a fixed bound $K$ on the divergence. We conclude $|C(s)|V'(s)\le 2K V(s)/\eta$.

Extend enclosed volume to the continuous function $v=V(s(\mathbf x))$, zero on $\Gamma$. On the regular region $|Zv|=|V' C LH|\le K_1 v$. A trajectory of the smooth $Z$ cannot leave $\Gamma$ or reach it from positive $v$ in finite time because on each positive interval $|d\log v/dt|\le K_1$, incompatible with $v$ tending to zero at a finite endpoint. Thus $Z$ is tangent to $\Gamma$. It is also perpendicular to its nonzero tangent $\mathbf B$, so $Z=0$ on the entire axis. Force balance gives $\nabla_{\mathbf B}\mathbf B=\tfrac12\nabla H+\nabla p$. To see that $\nabla p=0$ on the core, cut by a small transverse disk at a core point. On the component inside each sufficiently small enclosing torus the restriction of $p$ is constant on the boundary. It is therefore constant throughout that component or has an interior critical point there. As the components shrink to the core point, this gives zero transverse derivative there, and $\mathbf Bp=0$ gives the remaining direction. Hence $Z=0$ forces zero curvature of $\Gamma$ everywhere, impossible for a regular closed curve. This proves the assertion. In a Boozer chart a parallel helical generator on an entire leaf would force $LH=0$ there. When $LH\ne0$ at an axial point this alternative is excluded on all sufficiently small leaves by continuity, so the proof applies there.

**The zero-parallel-current branch.** More generally, $C(s)=0$ on any sequence of regular leaves shrinking to $\Gamma$ is impossible for this normalization and a nonzero closed axis. On those leaves $Z$ is tangent by the two-term equation. Its smooth local flow preserves each enclosed subtorus, hence preserves their intersection $\Gamma$, giving the same straight-axis contradiction. Also, if $C$ has fixed nonzero sign near the axis, $\int_{s_a}^{s_0} ds/|C(s)|$ must be finite. A divergent integral together with $Zs=C(s)LH$ and bounded $LH$ would prohibit crossing between positive radius and the core in finite time. In the pressure branch with regular nested pressure levels, $J\cdot\mathbf B=0$ identically implies $J=(\mathbf B\times\nabla p)/H$. Taking the divergence and using $J\cdot\nabla p=0$ gives $Zp=0$. Thus this ostensibly degenerate pressure route is excluded for a regular nonzero closed magnetic axis. This last argument does not apply to $p$ constant, or to a null-field axis.

* In the sheared Landreman pressure family and its complex-phase generalization, the provided flux label is one half the sum of the squares of two smooth transverse coordinates. On the axial ellipse, at $\zeta=0,\pi/2$, $H$ takes the values $\cosh^2(\tau_1)/(4b_c^2)$ and $\cosh^2(\tau_1)/(4a_c^2)$, respectively, since $B_z=0$, $\sin\Xi=\cosh(\tau_1)$ there and $|K|=b_c,a_c$. The semiaxes differ for $\epsilon>0$. Thus the sheared members also fail two-term QS. [Landreman, sheared family](refs/analytic_3d_equilibrium.tex) · [Issan et al., complex-phase equilibrium](refs/equilibria_without_stellarator_symmetry.tex)
* For the supplied Sengupta et al. vacuum families with the displayed foliation, the axis is $u=u_0,\ v=v_0$. The axial strength is $H=A(\zeta)^2/D(\zeta)$ in their notation because the transverse potential derivatives vanish there. Their base label has positive definite transverse Hessian on the section $\tau_f=0$, since it is $[k\,\mathrm{cd}(y|m)]^{-1}-\mathrm{cd}(x|m)$ near $x=y=0$ and $\mathrm{cd}(x|m)=1-(1-m)x^2/2+O(x^4)$. Invariance under the nonsingular flow transports that Hessian rank around the axis. The axial $A$ is meromorphic as a function of complex $\zeta$ because the two Jacobi $\mathrm{sn}$ profiles are real on the axial real-$\zeta$ line, so their sum supplies the meromorphic continuation. For instance $\mathrm{sn}(K+i t|m)=1/\mathrm{dn}(t|1-m)$. The two profiles have a common period lattice in complex $\zeta$. [Sengupta et al., potential, label and explicit fields](refs/vacuum_nested_surfaces.tex)
* In the paraboloidal case $D=P^2-(\sinh u_0\sinh v_0-\sin 2\zeta)^2$ is nonconstant entire. If $A^2=cD$ on the real axis for constant $c>0$, meromorphic continuation makes $A^2$ an entire doubly periodic function, hence constant, a contradiction. In the nondegenerate ellipsoidal case $D=(\mu-\nu_0)(\lambda_0-\mu)/4$, where $\lambda_0>1$, $\nu_0<1$ and $\mu=\mathrm{dn}^2(\tau_g|1-m_g)$ with $\tau_g$ affine in $\zeta$. The nonconstant elliptic function $\mu$ takes $\lambda_0$ (its map on its compact period torus is onto the sphere). At that value $(\partial_{\tau_g}\mu)^2=4\mu(1-\mu)(\mu-m_g)\ne0$. Thus $D$ has a simple complex zero, incompatible with $A^2=cD$ since a meromorphic square has only even-order zeros. This proves nonconstant axial strength in both geometries and excludes two-term QS on their displayed Morse–Bott foliations. The meromorphic-square argument also applies to any profile deformation preserving the stated meromorphic and axial hypotheses. Where irrational surfaces are dense, any continuous alternative first integral is constant on those surfaces by density of their field lines, and by continuity on all intermediate surfaces. A regular relabeling does not change the two-term test. [Sengupta et al., metric and domains](refs/vacuum_nested_surfaces.tex)


## 9. Vacuum rigidity near an axisymmetric solid torus

Let $\Omega_0$ be an axisymmetric solid torus obtained by revolving a smooth bounded meridional disk $D\Subset\{R>0\}$. Normalize vacuum circulation to $2\pi$. The tangent vacuum field of $\Omega_0$ is $B_0=\nabla\phi$, by uniqueness in section 5. Consider embeddings of $\overline\Omega_0$ near the identity in $C^m$, $m\ge8$. Require QS throughout the volume with the outer boundary a regular flux torus.

1. In any **finite-dimensional real-analytic family of embeddings** through the reference domain there is a neighborhood of the reference parameter in which every such QS vacuum field is azimuthal about a possibly shifted and tilted axis. Its domain is rotationally invariant. For example this applies to any fixed finite Fourier parametrization of the boundary with an analytic extension as embeddings.
2. In the infinite-dimensional space of domains, suppose non-axisymmetric QS embeddings converge to the reference one. Subtract the best nearby azimuthal field as specified below and normalize the difference to have unit $L^2$ norm. The $H^5$ norms of these differences, pulled back to the reference domain, **must diverge**. Thus any such sequence must lose spatial compactness after normalization.

Neither assertion requires convergence of flux labels, helical indices or generators. The physical-field calculation below recovers the shift/tilt modes found by Plunk and Helander in their first-order expansion for quasiaxisymmetry. Here it follows from two necessary identities without imposing quasiaxisymmetry on any prior choice of magnetic coordinates. [Plunk and Helander, appendix F](https://www.cambridge.org/core/journals/journal-of-plasma-physics/article/quasiaxisymmetric-magnetic-fields-weakly-nonaxisymmetric-case-in-a-vacuum/FC953752C14FFBC1854B7025C907CC49)

**Remove rigid motions.** Denote the unit-circulation-normalized azimuthal fields (period $2\pi$) about nearby oriented lines by $K_p$, with four real parameters for line offset and direction. Equivalently apply two translations and two tilts to $B_0$. This is real analytic in $p$ and the spatial variables throughout a common collar of $\overline\Omega_0$. Fit $p$ by the four equations
\[
        \int_\Omega (\mathbf B-K_p)\cdot\partial_{p_i}K_p\,dV=0 .
\]
At the reference field their derivative in $p$ is the negative Gram matrix of four independent fields. In fact the infinitesimal variations are the gradients of $\cos\phi/R,\sin\phi/R,z\cos\phi/R,z\sin\phi/R$, up to signs and permutation, by differentiating the translated and tilted potential $\phi$. Analytic dependence of the normalized vacuum field in material coordinates was proved in section 5. The implicit function theorem supplies a locally unique analytic $p$ and a strict local least-squares minimum. Apply the inverse fitted rigid motion to each domain and field. Now the residual is $\mathbf B-B_0$, orthogonal in physical $L^2(\Omega)$ to all four infinitesimal variations of $B_0$. Indeed the inverse motion maps the tangent space of the azimuthal-field family at $K_p$ to the same tangent space at $B_0$.

**Limits of normalized residuals.** Write $F_j:\overline\Omega_0\to\overline\Omega_j$ for the fitted embeddings and suppose the nonzero residual divided by its physical $L^2$ norm $\epsilon_j$ converges in $C^3$ in material coordinates. The fitted embeddings tend to the identity, so $\epsilon_j\to0$ and the limit $b$ has reference $L^2$ norm one. It is solenoidal and curl free since both exact fields are, by the derivative chain rule and $DF_j\to I$. It has zero period since $B_0$ has the same circulation on each nearby generator by its winding number about the vertical line. Passing to the limit in the pulled-back normalized residual covector gives $b=\nabla h$ for a single-valued harmonic $h$ on $\Omega_0$.

Two coordinate-free necessary conditions are
\[
 dH\wedge d(LH)\wedge d(L^2H)=0\quad\text{in }\Omega,\qquad
 d_{\partial}H\wedge d_{\partial}(LH)=0\quad\text{on }\partial\Omega .
                                                                    \tag{15}
\]
The second follows because the two surface differentials annihilate the same nonzero tangential generator. Both hold also for weak generators. We will only use (15) on the sequence. Put $L_0=R^{-2}\partial_\phi,\ H_0=R^{-2}$ and
\[
 K=b\cdot\nabla H_0+L_0(2B_0\cdot b)
   =-2R^{-3}h_R+2R^{-4}h_{\phi\phi}.
\]
In material coordinates $LH=\epsilon_j K+o(\epsilon_j)$ and $L^2H=\epsilon_j L_0 K+o(\epsilon_j)$, including their first derivatives. For precision, expand the physical expressions in $\mathbf B=B_0+(\mathbf B-B_0)$ *before* composing with $F_j$. The base terms $L_0 H_0$ and $L_0^2H_0$ vanish on an ambient open set, and $C^3$ convergence of the normalized residual and $DF_j\to I$ gives these expansions. Terms from motion of $H_0\circ F_j$ cause no additional first-order condition since its differential is only needed at order zero. Divide the interior identity in (15) by $\epsilon_j^2$ and the boundary identity by $\epsilon_j$. The limits are
\[
 dH_0\wedge dK\wedge d(L_0K)=0,\qquad d_\partial H_0\wedge d_\partial K=0 .
\]

At fixed $R$, the first equation says $K_z K_{\phi\phi}-K_\phi K_{z\phi}=0$. Wherever the profile $K(R,z,\cdot)$ is nonconstant, this implies $K_z=c(R,z)K_\phi$ on the whole circle because the ratio is constant on a subinterval where $K_\phi\ne0$, and interior harmonic analyticity continues the equality. Thus the variance in $\phi$ of $K$ has zero $z$ derivative, by integration by parts. Its derivative also vanishes when $K$ is constant in $\phi$, by the formula for the derivative of variance. The variance is constant on every vertical chord of $D$. At a regular value of the radial projection $R|_{\partial D}$, each endpoint has $d_\partial H_0$ nonzero in the meridional direction. The boundary identity forces $K_\phi=0$ on its whole azimuthal circle. Hence the chord variance is zero. Regular values of this projection are dense by Sard's theorem, so continuity gives $K_\phi=0$ throughout the domain.

Expand $h$ in toroidal Fourier modes $h_n(R,z)$. For $n\ne0$ the last conclusion reads $R\partial_R h_n+n^2h_n=0$. Locally $h_n=R^{-n^2}a_n(z)$. The harmonic equation for mode $n$ then gives
\[
             R^2 a_n''(z)+(n^4-n^2)a_n(z)=0 .
\]
It follows on any interior rectangle that $a_n=0$ for $|n|\ge2$ and $a_n$ is affine in $z$ for $|n|=1$. Analytic continuation gives the same conclusion on the connected meridional disk. Thus all nonzero modes belong to the four-dimensional space already removed. For the mean mode, take any smooth axisymmetric test $v(R,z)$. Tangency and solenoidality give $\int_{\Omega_j}\mathbf B_j\cdot\nabla v=0$, while $B_0\cdot\nabla v=0$ pointwise. Divide the difference by $\epsilon_j$ and pass to the limit. Testing against the azimuthal average of $h$ (by smooth extension or density on $D$) gives zero energy for that average. Finally the four fitting orthogonalities pass to the limit, so $b=0$, contradicting its unit norm. A bounded $H^5$ subsequence would be precompact in $C^3$ in dimension three, proving assertion 2.

**Analytic families.** Along a real-analytic parameter arc through the reference, the fitted residual in material coordinates is analytic as an $H^6$-valued function by section 5 and the analytic fitting equations. If it is not identically zero its Taylor series has a first nonzero coefficient. Dividing by the physical $L^2$ norm then gives a convergent nonzero $C^3$ profile along the positive side of the arc. The preceding contradiction applies even if (15) is known only along a sequence on the arc tending to the reference.

For finitely many parameters, form the two real-analytic nonnegative functionals given by integrating the squared pulled-back interior and boundary forms in (15) against fixed reference metrics and measures. The squared $L^2$ norm of the fitted residual is a third analytic function. If non-axisymmetric QS parameters accumulated at the reference, that reference parameter would lie in the closure of the semianalytic set where the first two functions are zero and the third is strictly positive. The real-analytic curve selection lemma for semianalytic subsets of finite-dimensional Euclidean space gives an analytic arc starting at the reference and lying in this set for small positive parameter. For example the lemma follows from simultaneous real-analytic resolution of the three functions. On a normal-crossings chart above a limiting point each nonzero pullback is a monomial times a unit, and a coordinate arc in the stratum of the accumulating sign pattern gives the desired arc under the resolution map. The analytic-arc conclusion rules this out. Thus all nearby parameters obeying (15) have vanishing fitted residual, proving assertion 1. Section 12 handles unbounded normalized derivatives under stronger smooth closeness of the original shapes.


**A quantitative consequence in a fixed finite-dimensional vacuum family.** Let $\mathcal I,\mathcal J$ denote the integrated squares of the interior and boundary forms in (15), respectively, and $E=\int_\Omega|\mathbf B-K_p|^2dV$ at the fitted axis. With the reference norms fixed, some neighborhood and constant $c>0$ satisfy
\[
                        \mathcal I+\mathcal J^2\ \ge\ c\,E^2 .          \tag{15a}
\]
Otherwise the semianalytic graph $z E^2=\mathcal I+\mathcal J^2,\ E>0$ accumulates at $(0,0)$ in parameter and $z$. Curve selection gives an analytic arc with $z\to0$. On this arc the normalized fitted residual has a nonzero $C^3$ limit as above. But (15a) failing with ratio tending to zero gives $\mathcal I/E^2\to0$ and $\mathcal J/E\to0$. Dividing the forms by $E$ in the interior and $\sqrt E$ on the boundary therefore gives exactly the two zero limit identities already proved impossible. The same contradiction gives (15a) for unrestricted nearby embeddings if one fixes an upper bound on the normalized $H^5$ norm. The constant is family or bound dependent. These norms are continuum norms of the two differential tests. This argument supplies no universal numerical tolerance for a finite sampling of a different residual.

## 10. Pressure branches out of the same toroidal vacuum field

There is a pressure analogue of the analytic-arc conclusion. Here the equilibrium is additional data. Assume $B(t,x),p(t,x)$ are **jointly real analytic** on a common neighborhood of $\{0\}\times\overline\Omega_0$, that $\Omega_t$ are smooth solid tori tending smoothly to $\Omega_0$, and that $B(0,x)=B_0=\nabla\phi$. On these domains impose magnetostatic equilibrium and boundary tangency. If exact QS holds throughout the volume and on the regular boundary flux torus for parameters tending to zero, the family of fields is axisymmetric for all sufficiently small $t$, up to a parameter-dependent rigid motion. In particular, if the boundary is a regular pressure level, it shares this rotation. The pressure need not vanish, and axisymmetric poloidal fields and pressure profiles are allowed to arise at orders lower than the first putative nonsymmetric mode. The reference field in this statement is specifically the toroidal vacuum. A general axisymmetric equilibrium with nonzero reference poloidal field is a different linearization. For background on finite-pressure expansions about axisymmetry see [Plunk, *Perturbing an axisymmetric magnetic equilibrium to obtain a quasi-axisymmetric stellarator*](https://www.cambridge.org/core/journals/journal-of-plasma-physics/article/perturbing-an-axisymmetric-magnetic-equilibrium-to-obtain-a-quasiaxisymmetric-stellarator/0F65888C4D22D83C7F0FBBF280EA3A14).

**Choose the axes on a fixed observation set.** Use a fixed smaller torus of revolution compactly contained in $\Omega_0$. Pull $B(t)$ back by a four-parameter rigid motion and make its difference from $B_0$ orthogonal on this fixed set to the four infinitesimal fields of section 9. Joint analyticity ensures the fitting equations are analytic in motion and $t$. Their motion derivative at the reference is, up to sign, the same nonsingular Gram matrix now on the smaller torus. This chooses an analytic motion. Work in this frame, and use ordinary Taylor coefficients in the physical coordinates of the common neighborhood. On the fixed observation set each coefficient is orthogonal to the four infinitesimal fields.

Suppose $k\ge1$ is the first order at which the cylindrical vector components have a nonaxisymmetric part. Write the coefficients as $b_j$, and denote toroidal averaging of the cylindrical components by a bar. All lower magnetic coefficients are axisymmetric. From $\nabla p=(\operatorname{curl}B)\times B$, all lower pressure gradients are axisymmetric too, and $p_0$ is constant. The nonzero azimuthal modes of the order-$k$ force equation therefore read
\[
   \big(\operatorname{curl}(b_k-\bar b_k)\big)\times B_0
                           =\nabla (p_k-\bar p_k).
\]
The right side has zero component along $B_0$, hence $p_k-\bar p_k=0$ by periodicity. Thus the curl on the left is a multiple of $B_0$. Its divergence is zero, forcing the multiplier to be independent of $\phi$. Its mean is zero, so the curl vanishes. The nonaxisymmetric part is also divergence free, and its period is zero (integrate its mean-zero azimuthal component on a circle). It follows that $b_k-\bar b_k=\nabla h$ for a single-valued harmonic $h$ with zero angular mean up to an additive constant. All coefficient identities obtained in the interiors extend throughout $\Omega_0$ by analytic continuation, or by taking the Taylor coefficients on each compact interior set.

Write $K(t)=L_t H_t$ and $J_2(t)=L_t K(t)$. Since all lower coefficients are axisymmetric, the nonaxisymmetric part of $K_k$ is exactly
\[
            K_k-\bar K_k=-2R^{-3}h_R+2R^{-4}h_{\phi\phi}.             \tag{16}
\]
If no poloidal field appears before order $k$, the order-$<k$ coefficients of $K$ and $J_2$ all vanish because a purely toroidal axisymmetric field differentiates its strength to zero. The first possible coefficients are $K_k$ and $L_0 K_k$, including any mean of $K_k$. Dividing the two QS identities (15) by $t^{2k}$ and $t^k$ respectively gives precisely the interior and boundary equations of section 9 with $K_k$ in place of $K$. The variance-on-chords proof gives $\partial_\phi K_k=0$. Smooth convergence of the boundary suffices to take these leading traces.

It remains to allow an earlier poloidal coefficient. Let $l<k$ be the first order where $(b_{l,R},b_{l,z})\ne0$. It is axisymmetric. Then $K$ starts at order at least $l$, with $K_l=-2R^{-3}b_{l,R}$. We claim $\partial_z K_l$ is nonzero on some open set. For every smooth axisymmetric test $v$, $\int_{\Omega_t} B(t)\cdot\nabla v=0$. All preceding coefficients, including $B_0$, are purely toroidal and give zero pointwise. Taking the leading limit gives $\int_{\Omega_0} b_l\cdot\nabla v=0$, so its axisymmetric poloidal part is divergence free with measure $R\,dR\,dz$ and tangent to $\partial D$. On the disk $D$ there is a stream function $P$ with $P_z=R b_{l,R}$ and $P_R=-R b_{l,z}$, constant on the connected boundary. If $\partial_z K_l=0$ throughout, $P$ is affine along each vertical chord with equal endpoint values, hence constant. This contradicts the choice of $l$.

Apply the interior identity $dH\wedge dK\wedge dJ_2=0$ at order $l+k$. The mean of $J_2$ has no terms below order $2l$ through the orders relevant here, since it takes a poloidal derivative to act on an axisymmetric $K$, and products of two nonaxisymmetric coefficients start at $2k$. Its first possible nonaxisymmetric coefficient is $(J_2)_k-\overline{(J_2)_k}=L_0(K_k-\bar K_k)$. Every wedge of three axisymmetric differentials vanishes. A nonaxisymmetric $dH$ or $dK$ costs order at least $k$, and pairing it with a mean $dJ_2$ costs at least $2l$ more. Two nonaxisymmetric factors cost at least $2k>l+k$. Thus the entire order-$l+k$ identity reduces to
\[
 dH_0\wedge dK_l\wedge d\big(L_0(K_k-\bar K_k)\big)=0 .
\]
Where $\partial_z K_l\ne0$ this forces $\partial_{\phi\phi}K_k=0$. By periodicity and analyticity of (16) the nonaxisymmetric part vanishes everywhere. These Taylor identities follow even along a sequence of exact QS parameters by the identity theorem in the interior.

In both cases (16) vanishes. The harmonic Fourier calculation in section 9 leaves only the four shift/tilt gradients for $b_k-\bar b_k$. On the fixed axisymmetric observation set $\bar b_k$ is orthogonal to them, and so is the whole $b_k$ by the fitting equations. Their Gram matrix is positive definite. This contradicts a first nonaxisymmetric coefficient at order $k$. Analyticity in $t$ now gives actual rotational symmetry on an open set, and spatial analyticity extends the symmetry equation to the domain. The pressure shares it because its gradient is equivariant by force balance, so its rotational derivative is a constant, zero by periodicity on the interior observation set. A regular pressure boundary is consequently preserved by this rotation.


**Smooth branches and their Taylor coefficients.** For a jointly $C^\infty$ pressure branch on the same common collar, all Taylor coefficients of the field in the fitted frame are axisymmetric on $\overline\Omega_0$. The fitting implicit function theorem now gives a smooth motion. If there were a first nonaxisymmetric coefficient, every finite-order argument above would still apply. The harmonic gradient representing $b_k-\bar b_k$ is spatially analytic in the interior by harmonicity alone. When there is no earlier poloidal field, azimuthal integration of $K_{k,z}K_{k,\phi\phi}-K_{k,\phi}K_{k,z\phi}=0$ gives $\partial_z\int |K_{k,\phi}|^2\,d\phi=0$, so the boundary argument also works with a merely smooth mean coefficient. When there is an earlier poloidal field, spatial analyticity is needed only for (16), which already follows from harmonicity. This proves the Taylor assertion even for a sequence of QS parameters accumulating at zero.

If the boundaries move smoothly in $t$, the rotational Lie derivative of the fitted field on the actual domains is consequently $O_{C^j}(|t|^N)$ for every fixed $j,N$. Indeed its Taylor coefficients vanish with all spatial derivatives on $\overline\Omega_0$. At exterior points a distance $O(|t|)$ from $\overline\Omega_0$, each fixed coefficient is $O_{C^j}(|t|^N)$ by spatial Taylor expansion from the boundary. A uniform finite Taylor expansion in $t$ on the common collar gives the stated bound. Smooth dependence alone allows functions flat to every order at zero, which is the remaining possibility for such a nonsymmetric branch.

There is a simpler conclusion for an exactly fixed boundary $\Omega_t=\Omega_0$. Every smooth family of equilibria with tangent field through $B_0$ has axisymmetric Taylor coefficients in the original frame, even without QS. In fact if $b_k$ were its first coefficient with a nonzero angular mode, the order-$k$ force equation above would again make $b_k-\bar b_k$ curl free and solenoidal. On the fixed torus it is also tangent to the boundary, since tangency is linear and commutes with rotations of this domain. By the vacuum uniqueness of section 5 it must be a multiple of $B_0$, and its zero angular mean makes that multiple zero. For an equilibrium branch analytic just in the parameter with values in $C^1(\overline\Omega_0)$, convergence of its Taylor series therefore gives actual axisymmetry near zero. Spatial analyticity is unnecessary in this fixed-domain statement.

The finite-dimensional curve-selection conclusion also holds here if the ambient equilibrium fields and embeddings depend real analytically on finitely many parameters and the equilibria and tangency hold throughout the parameter family. In the fitted frame use the squared norm of the rotational Lie derivative on the fixed observation torus as the third analytic function. Its positivity detects failure of that rotation. Vanishing extends by spatial analyticity. An arc with the first two identities zero and this function positive is ruled out by the proof above, which used only (15), equilibrium and tangency. This formulation requires analytic dependence of the pressure equilibria as input. In vacuum the dependence follows from the Neumann problem.


For this finite-dimensional pressure family (15a) also holds with $E$ equal to the squared $L^2$ norm of the fitted rotational Lie derivative on the fixed observation set. To check the exponent, on a putative analytic arc with $(\mathcal I+\mathcal J^2)/E^2\to0$ let $k$ be the first nonaxisymmetric coefficient in the fitted frame. Then $E$ has order exactly $2k$. In the absence of an earlier poloidal coefficient, the limits of the interior form divided by $t^{2k}$ and the boundary form divided by $t^k$ have zero norm. With an earlier order $l<k$, the interior coefficient at $l+k<2k$ has zero norm as well. These are exactly the contradictions used in the two cases above. Curve selection on the same graph proves the estimate.


## 11. Why the finite-family estimate has no uniform constant over all shapes

There are exact vacuum domains arbitrarily close to one circular torus for which $(\mathcal I+\mathcal J^2)/E^2$ is arbitrarily small and $E>0$. Here $\mathcal I,\mathcal J,E$ are precisely the three functionals in section 9. This shows an actual limitation of (15a) independent of the compactness proof. The domains in this construction are not asserted to have QS or a nested vacuum foliation.

Take the meridional disk of minor radius $a$ and innermost cylindrical radius $R_*>0$. For integers $m\ge2$ set $k=m^2/R_*$ and consider the real single-valued potential perturbation
\[
 h_m=w(R)\cos(m\phi+kz),\qquad
 w(R)=\frac{K_m(kR)}{K_m(kR_*)},\qquad
 K_m(x)=\int_0^\infty e^{-x\cosh u}\cosh(mu)\,du .
\]
Two integrations by parts in $u$ give $x^2K_m''+xK_m'-(x^2+m^2)K_m=0$ by differentiating $e^{-x\cosh u}$ twice in $u$. Thus $h_m$ is harmonic. For $x\ge m^2$ the integral also gives
\[
               1\le -K_m'(x)/K_m(x)\le 1+C/x
\]
with an absolute $C$. After factoring out $e^{-x}$, the denominator is at least $c/\sqrt x$ by integrating $0\le u\le1/\sqrt x$. The numerator for the excess over one contains $y=\cosh u-1$. Apply $y e^{-xy}\le C x^{-1}e^{-xy/2}$, $y\ge u^2/2$ and $\cosh(mu)\le e^{\sqrt x\,u}$. The resulting Gaussian integral is at most $C x^{-3/2}$. With $\delta=R-R_*$ this proves
\[
 e^{-(k+C/R_*)\delta}\le w(R)\le e^{-k\delta},\qquad
 |Rw'+m^2 w|\le (k\delta+C)e^{-k\delta}.                            \tag{17}
\]

The first variation of $LH$ from section 9 is $K=-2R^{-4}(Rw'+m^2w)\cos(m\phi+kz)$. On a cylinder of fixed $R$, both $K$ and $L_0 K$ depend on $(\phi,z)$ through just $m\phi+kz$. Therefore the interior limiting form $dH_0\wedge dK\wedge d(L_0K)$ is **identically zero**. The boundary limiting form is small. Parametrize the boundary by $R=R_*+a(1-\cos\theta)$, $z=a\sin\theta$, $|\theta|\le\pi$. Its area and the norms in these coordinates are uniformly equivalent to the flat product ones. Since $\delta\asymp\theta^2$ and $|R_\theta|\le a|\theta|$, (17) gives
\[
 \mathcal B_m:=\|d_\partial H_0\wedge d_\partial K\|_2^2
 \ \le C m^2\int_{-\pi}^{\pi}\theta^2(1+k\theta^2)^2 e^{-c k\theta^2}\,d\theta
 \ \le C m^2 k^{-3/2}.
\]
Meanwhile $\|\nabla h_m\|_2^2\ge\|\partial_z h_m\|_2^2\ge c k^{1/2}$ for large $m$. In fact $\sin^2(m\phi+kz)$ averages to $1/2$, and on $1/(2k)<\delta<1/k$ the vertical chord has length comparable to $\sqrt\delta$ and $w$ is bounded below. This gives $\mathcal B_m/\|\nabla h_m\|_2^2=O(k^{-1})$.

To realize each mode as a derivative of an exact Neumann vacuum field, displace the boundary normally by $t f_m$ with
\[
                      \partial_\phi f_m=R^2\partial_n h_m .
\]
This has a smooth periodic solution since the data have only modes $\pm m$. Extend the normal displacement smoothly to a collar and take the identity plus $t$ times that displacement as the embedding. For small $t$ it is an analytic parameter arc of smooth embeddings. The first Eulerian variation of the normalized harmonic field is curl free, divergence free and has zero period as in section 9. Differentiating tangency at the moving boundary gives its normal component as $B_0\cdot\nabla_\partial f_m-f_m n\cdot\partial_n B_0=R^{-2}\partial_\phi f_m$, since $n$ is meridional and $\partial_n B_0$ is azimuthal. Neumann uniqueness therefore gives $\nabla h_m$. The fitting derivative is zero by Fourier orthogonality with the four mode-one variations. The exact field has $E(t)=t^2\|\nabla h_m\|_2^2+o(t^2)>0$ for small nonzero $t$. The form expansions of section 9 yield
\[
 \lim_{t\to0}\frac{\mathcal I(t)+\mathcal J(t)^2}{E(t)^2}
    =\frac{\mathcal B_m^2}{\|\nabla h_m\|_2^4}=O(k^{-2}).
\]
First choose $m$, then choose $t$ small. The embeddings can be taken as close in any prescribed finite list of smooth seminorms as desired. Thus one cannot promote (15a) to an unrestricted, bandwidth-independent inequality with these residual norms. The loss occurs in modes concentrated at the inboard side of the torus with radial thickness $O(k^{-1})$.


## 12. Nonlinear local rigidity for unrestricted smooth vacuum shapes

**Theorem.** Around **every** reference solid torus of revolution $\Omega_0$ as in section 9 there is a $C^{80}$ neighborhood of embeddings with the following property. If its normalized harmonic field satisfies the two identities (15), it is an azimuthal vacuum field about a straight line and the domain is rotationally symmetric. This rules out every non-axisymmetric Boozer QS vacuum field filling a torus in this neighborhood with regular outer flux surface. It also rules out a transverse weak generator under the same boundary hypothesis whenever the field is nonsymmetric. No analyticity of the shape or parameter path, Fourier cutoff, prior flux coordinates or a priori bound on a *normalized* perturbation is required. The number of derivatives here is a convenient sufficient bound.

Section 11 prevents an unrestricted proof by the particular quadratic residual gap (15a). The following argument instead gains a power of a low norm of the unnormalized perturbation, then uses Sobolev interpolation. All constants below can be chosen uniformly near the fixed reference embedding. Volume measures on the meridional disk times the angular circle can be compared to product measure since $R$ is bounded above and away from zero.

**Separate the axisymmetric boundary displacement.** Fit the axis by the four equations of section 9 and rotate and translate the domain back, so $b=\mathbf B-B_0$ is orthogonal on the physical domain $\Omega$ to the four derivatives of the azimuthal field. Write the boundary in meridional normal coordinates of $\partial D$ as
\[
                    d=f(y,\phi),
\]
where $d$ is signed normal distance and $y$ is the arclength coordinate of the normal projection to $\partial D$. Such a graph exists for all sufficiently close embeddings by the tubular neighborhood theorem. Let $\Omega_*$ be the torus of revolution with boundary $d=\bar f(y)$, where the bar averages in $\phi$. Write $D_*$ for its meridional disk. There is a diffeomorphism $F:\Omega_*\to\Omega$ preserving $\phi$, equal to the identity away from a meridional collar and replacing $d$ in the collar by $d+\chi(d)(f-\bar f)$ for a fixed cutoff equal to one near the boundary. Put
\[
             b^\#=b\circ F,\qquad \delta=\|b^\#\|_{C^8(\Omega_*)}.
\]
These vector components can be measured in a Cartesian frame. In particular,
\[
                   \|F-\mathrm{id}\|_{C^8}\ \le C\delta .             \tag{18}
\]
To prove the estimate, differentiate the boundary defining function along $\mathbf B$. In physical cylindrical coordinates $\mathbf B^\phi=d\phi(\mathbf B)$ is bounded away from zero and
\[
 \mathbf B^\phi f_\phi
       =b_{\rm mer}\cdot(\nabla_{\rm mer}d-f_y\nabla_{\rm mer}y)
                     \quad\hbox{on the graph}.
\]
The meridional component of $B_0$ is zero. All graph parametrizations and $F,F^{-1}$ have uniformly bounded derivatives through the needed order by initial closeness of the domains. Differentiating the formula gives $\|f_\phi\|_{C^8}\le C\delta$, using the uniform $C^9$ bound for $f$. The mean-zero primitive in $\phi$ is bounded in $C^8$ by this norm, including its $y$ derivatives. This proves (18). The possibly much larger *axisymmetric* shape change causes no error in (18), since it is already in $\Omega_*$.

**Harmonic comparison on $\Omega_*$.** The residual is the gradient of a single-valued harmonic potential on $\Omega$ by zero circulation. Compose that potential with $F$ to obtain $h$, subtracting a constant there to fix its mean. The chain rule and (18) give
\[
 \|h\|_{H^7}\le C\delta,\quad \|\Delta h\|_{H^5}\le C\delta^2,\quad
 \|\nabla h-b^\#\|_{C^3}\le C\delta^2 .
\]
For the middle estimate the Hessian of the physical potential contracts with $DF\,DF^T-I$, and its gradient contracts with $\Delta F$. The identity part gives zero by physical harmonicity. The products and their derivatives through order five have the stated bounds. Solve $\Delta e=\Delta h$ on $\Omega_*$ with zero Dirichlet data and set $u=h-e$. Uniform Dirichlet elliptic regularity gives $\|e\|_{H^7}\le C\delta^2$. Thus $u$ is harmonic, $\|u\|_{H^7}\le C\delta$ and $\|\nabla u-b^\#\|_{C^3}\le C\delta^2$. Here $u$ is a scalar comparison potential.

Use $K=-2R^{-3}u_R+2R^{-4}u_{\phi\phi}$ as in section 9. Expand the physical field-strength expressions about $B_0$ and then pull them back by $F$. Because $L_0H_0=0$ identically,
\[
 H\circ F=H_0+O_{C^1}(\delta),\quad
 (LH)\circ F=K+O_{C^2}(\delta^2),\quad
 (L^2H)\circ F=L_0K+O_{C^1}(\delta^2).
\]
Indeed the linear part of $LH$ is $b\cdot\nabla H_0+L_0(2B_0\cdot b)$. Pullback of each fixed smooth coefficient changes it by $O(\delta)$ and derivative conversion uses $DF^{-1}=I+O(\delta)$. The factors multiplying these errors are $O(\delta)$. Applying $L$ once more gives the third estimate with one fewer derivative. Hence (15) implies
\[
 \|dH_0\wedge dK\wedge d(L_0K)\|_\infty\le C\delta^3,\qquad
 \|d_\partial H_0\wedge d_\partial K\|_\infty\le C\delta^2
                                     \quad\text{on }\Omega_*,\partial\Omega_* . \tag{19}
\]

**Integrate the interior error to the boundary.** Set $T(R,z)=\int_0^{2\pi}|K_\phi|^2\,d\phi$. The interior form in (19) controls $K_z K_{\phi\phi}-K_\phi K_{z\phi}$ up to factors of $R$ bounded in both directions. The integral of this expression in $\phi$ is exactly $-\partial_z T$, by integration by parts. Hence $|T_z|\le C\delta^3$. At the boundary, using arclength $s$ of $\partial D_*$, (19) gives $|R_s K_\phi|\le C\delta^2$. Also $|K_\phi|\le C\delta$ everywhere.

At a regular value of $R|_{\partial D_*}$, integrate $T$ along each vertical chord from one endpoint. The integrated derivative error over all chords and radii is $O(\delta^3)$ since each chord has bounded length and their total area is bounded. The contributions from endpoint values are at most a constant times $\int_{\partial D_*}|R_s|T\,ds$, by the one-dimensional coarea formula and the same chord length bound. Critical radial values have measure zero. Cauchy–Schwarz bounds this boundary integral by
\[
 \Big(\int_{\partial D_*} R_s^2 T\,ds\Big)^{1/2}
 \Big(\int_{\partial D_*} T\,ds\Big)^{1/2}\le C\delta^2\delta .
\]
This works also for disconnected vertical sections of a nonconvex meridional disk. We have proved
\[
                        \|K_\phi\|_{L^2(\Omega_*)}\le C\delta^{3/2}. \tag{20}
\]

**Recover the potential with a finite derivative loss.** Let $g$ be the nonzero-mode part of $Ru_R-u_{\phi\phi}$. The angular Poincaré inequality and (20) give $\|g\|_2\le C\delta^{3/2}$ because $g=-\tfrac12 R^4(K-\bar K)$. Also $\|g\|_{H^5}\le C\|u\|_{H^7}\le C\delta$. Ordinary Sobolev interpolation now gives
\[
                  \|g\|_{H^3}\le C\|g\|_2^{2/5}\|g\|_{H^5}^{3/5}
                              \le C\delta^{6/5}.                    \tag{21}
\]
For toroidal mode $n\ne0$ let $D_R=R\partial_R$ and $L_n=D_R^2-n^2+R^2\partial_z^2$. Harmonicity reads $L_n u_n=0$ and $g_n=(D_R+n^2)u_n$. Commuting these operators gives the exact identity
\[
     2(n^4-n^2)u_n=(D_R^2-2D_R+R^2\partial_z^2+n^2)g_n .           \tag{22}
\]
Indeed $[L_n,D_R]=-2R^2\partial_z^2$ and $(D_R^2-n^2)u_n=(D_R-n^2)g_n+(n^4-n^2)u_n$. For $|n|\ge2$, the inverse multipliers $1/(2(n^4-n^2))$ are bounded. Apply that Fourier multiplier followed by the second-order operator in (22), writing $n^2=-\partial_\phi^2$ in the latter. The multiplier commutes with all cylindrical coordinate derivatives on the product domain. This proves $\|\nabla u_{|n|\ge2}\|_2\le C\|g\|_{H^3}$.

For $n=1$ put $v=Ru_1$. Then $v_R=g_1$ and $v_{zz}=-\partial_R g_1+g_1/R$, by the harmonic equation. All second derivatives of $v$ in $(R,z)$ are therefore bounded in $L^2$ by $C\|g_1\|_{H^1}$. Subtract first the mean of $v_z$ times $z$ and then a constant, using Poincaré first on $v_z$ and then on $v$ with these terms removed. This makes $v$ within $C\|g_1\|_{H^1}$ in $H^1$ of $a_1+b_1 z$. The conjugate mode behaves identically. Consequently the gradient in modes $\pm1$ is within $C\delta^{6/5}$ in $L^2$ of the span of the four rigid variations. Its inner products with each rigid variation on $\Omega_*$ are $O(\delta^2)$, by the exact fit on $\Omega$, (18), the comparison of $\nabla u$ with $b^\#$ and change of variables. The other modes are orthogonal to these variations on the axisymmetric domain. The four-by-four Gram matrix stays uniformly invertible, so the gradient in modes $\pm1$ is itself $O(\delta^{6/5})$ in $L^2$.

For the mean mode extend $\bar u$ as an axisymmetric $C^2$ test function across the meridional collar with norm $O(\delta)$, using the $H^7$ bound. Then $\int_\Omega b\cdot\nabla\bar u=0$ by tangency of $\mathbf B$, solenoidality, and $B_0\cdot\nabla\bar u=0$. On changing variables to $\Omega_*$, the difference from $\int_{\Omega_*}\nabla u\cdot\nabla\bar u$ is $O(\delta^3)$. The vector error $O(\delta^2)$ is tested against an $O(\delta)$ gradient. Evaluation of the test gradient at $F$ instead of the identity costs $O(\delta^2)$ against an $O(\delta)$ vector, and the Jacobian error $O(\delta)$ multiplies their $O(\delta^2)$ product. Thus $\|\nabla\bar u\|_2^2\le C\delta^3$. Combining all modes and the comparison error gives
\[
                         A:=\|b^\#\|_2\le C\delta^{6/5}.
\]

**Close the estimate.** Set $M=\|b^\#\|_{H^{60}(\Omega_*)}$. The uniform Sobolev embedding $H^{10}\hookrightarrow C^8$ in three dimensions and interpolation give $\delta\le C A^{5/6}M^{1/6}$. Consequently $A\le C A M^{1/5}$. Taking the original neighborhood small makes $C M^{1/5}<1$, so $A=0$. To justify uniformity, the domains $\Omega_*$ are uniformly smoothly charted up to the orders used here by maps close to the reference one in $C^{80}$. Sobolev extension, interpolation, Poincaré and the scalar Dirichlet estimates used above have uniform bounds in these charts. For example the elliptic estimate follows by pulling back the Dirichlet operator and using a small perturbation of its reference inverse. The Neumann argument of section 5 with $H^{64}$ in place of $H^7$ gives convergence of the physical normalized field to $B_0$ in material $H^{63}$ as the embedding converges in $C^{80}$. Subtraction of the fitted azimuthal field and composition with the uniformly controlled collar charts give $M\to0$. The exact field must therefore be $B_0$ in the fitted frame. Its boundary, tangent to complete circular field lines, is rotationally invariant. This proves the theorem.


**A single flux torus suffices.** Suppose the full vacuum domain is larger, and one regular flux torus bounds a solid subtorus in the neighborhood of this theorem. It suffices to know QS on an interior collar of that flux torus with the prescribed torus as a leaf. The boundary identity in (15) holds there. The interior three-form is real analytic in physical coordinates by vacuum harmonicity, so vanishing on the collar implies vanishing throughout the bounded subtorus. Its field is the normalized tangent Neumann field up to a constant multiple, with nonzero period by uniqueness and nonvanishing. The theorem therefore gives an azimuthal field on the entire subtorus. Harmonic continuation as in section 7 gives that same field throughout the connected vacuum region. Thus a nonsymmetric globally QS vacuum configuration must avoid these neighborhoods on every enclosing regular flux torus. If the prescribed flux torus is *exactly* a surface of revolution, Neumann uniqueness on its interior already gives this conclusion for the vacuum field without using QS.

**A quantitative bound over unrestricted shapes.** The argument also gives a uniform residual estimate in this neighborhood. Use the integrated squares $\mathcal I,\mathcal J$ and physical squared distance $E$ of section 9. For every exact normalized tangent vacuum field with $E>0$,
\[
     \mathcal I+\mathcal J^2\ \ge\ c\, E^{10/3} M^{-8/3}.            \tag{22a}
\]
If the reference meridional boundary has strictly positive curvature, the stronger lower bound $c E^{5/2} M^{-1}$ holds. The constants depend on the reference domain and the choice of norms. In particular a fixed bound on $M$ gives a quantitative estimate even when the Fourier bandwidth is unrestricted. Section 11 explains why the exponent of $E$ in (15a) cannot hold uniformly.

To prove this, denote the $L^1$ norm of the actual interior three-form in (15) by $r_i$ and the $L^2$ norm of the boundary two-form by $r_b$, both after pullback to $\Omega_*$. All material norms used for $\mathcal I,\mathcal J$ are uniformly equivalent in the indicated charts, so $r_i\le C\sqrt{\mathcal I}$ and $r_b\le C\sqrt{\mathcal J}$. The physical field expansions preceding (19) still hold. The interior expansion now gives $\int_{D_*}|T_z|\,dR\,dz\le C(r_i+\delta^3)$, and the boundary expansion gives $\int_{\partial D_*}R_s^2 T\,ds\le C(r_b+\delta^2)^2$. Integrate along chords as in (20), using the bound $\|K_\phi\|_\infty\le C\delta$ at the endpoints. This yields
\[
 \|g\|_2^2\le C\big(r_i+\delta r_b+\delta^3\big).
\]
The interpolation and mode estimates through (22), with the same treatment of the mean and the fitted modes, give
\[
       A\le C\delta^{6/5}+C\delta^{3/5}(r_i+\delta r_b)^{1/5}.
\]
The first term is absorbed exactly as before. Using $\delta\le C A^{5/6}M^{1/6}$ in the remaining inequality gives
\[
       r_i+C A^{5/6}M^{1/6}r_b\ \ge\ c A^{5/2}M^{-1/2}.
\]
Either its first or its second term is at least half the right side. The first alternative gives $\mathcal I\ge cA^5/M$, the second gives $\mathcal J^2\ge c A^{20/3}/M^{8/3}$. Since $A\le M$ and $E$ is comparable to $A^2$, both imply (22a).

For a strictly positively curved reference cross-section the nearby $D_*$ have vertical chord length at most $C|R_s|$ at each of the two endpoints. In fact the radial projection has two nondegenerate extrema. Near either of them the chord length is $O(\sqrt{|R-R_{\rm ext}|})$ and $|R_s|$ is bounded below by a constant times the same square root, by Taylor's theorem and the curvature bounds. Away from these points $|R_s|$ is bounded below uniformly. The chord integration therefore weights the boundary values by at most $C R_s^2$ after coarea. This improves the estimate to $\|g\|_2^2\le C(r_i+r_b^2+\delta^3)$, and the same absorption gives $r_i+r_b^2\ge c A^{5/2}M^{-1/2}$. Squaring and using $E\asymp A^2$ proves the claimed improvement.

## 13. Which pressure perturbation can lead near a toroidal vacuum?

For pressure, an axisymmetric poloidal field is a genuine degree of freedom. The estimates of section 12 identify how it must enter even without analytic parameter dependence. Suppose a smooth QS equilibrium and its domain are sufficiently close in high smooth norms to $(B_0,\Omega_0)$ of section 9. The boundary is a regular pressure surface. Allow the circulation amplitude as a fifth parameter when fitting the reference azimuthal field. Its derivative is $B_0$ and is independent of the four mode-one fields. Move the fitted axis to the vertical and scale the field and pressure together by constant factors so that the fitted field is again $B_0$. Thus $b=\mathbf B-B_0$ is orthogonal on the physical domain to $B_0$ as well as the four rigid variations. Define $F,\Omega_*,b^\#,\delta,A,M$ just as in section 12. Bars here average cylindrical vector components in $\phi$ on $\Omega_*$. Then
\[
 \big\|b^\#-\big(\bar b^\#_R e_R+\bar b^\#_z e_z\big)\big\|_2
                                  \ \le C A M^{1/5}.                \tag{23}
\]
Thus for a sequence actually tending to the reference in these norms with $A>0$, the *relative* contribution of everything except the axisymmetric poloidal perturbation tends to zero. A family constrained to have zero mean poloidal perturbation in these coordinates has only the fitted azimuthal field in this neighborhood. This is a restriction on the ordering of pressure perturbations. An unrestricted nonzero axisymmetric poloidal perturbation is compatible with the estimate.

**Nonzero toroidal modes.** Estimate (18) follows from boundary tangency alone. Put $P=p\circ F$ and $j=\operatorname{curl} b^\#$, where these Euclidean derivatives act on $\Omega_*$. The derivative chain rule, (18), and physical equilibrium give
\[
 \operatorname{div} b^\#=O_{C^6}(\delta^2),\qquad
             \nabla P=j\times B_0+O_{C^6}(\delta^2).
\]
Indeed the physical curl of $B_0$ is zero. Converting derivatives of $b$ costs $O(\delta)$ times an $O(\delta)$ field derivative, the quadratic force costs $O(\delta^2)$, and multiplying the physical pressure gradient by $DF^T-I$ costs the same. All coefficients have the indicated derivatives. In the azimuthal direction this shows $\partial_\phi P=O_{C^6}(\delta^2)$. Consequently $P-\bar P=O_{C^6}(\delta^2)$ by the angular mean-zero primitive. The nonzero modes of the meridional components of $j$ are $O_{C^5}(\delta^2)$ by the force equation. Since $\operatorname{div} j=0$ exactly, the cylindrical divergence formula bounds $\partial_\phi j_\phi$ by the meridional divergence of $Rj_{\rm mer}$ with its zero mode removed. This gives $j-\bar j=O_{C^4}(\delta^2)$, where toroidal averaging of cylindrical components commutes with the Euclidean curl and divergence.

Let $v=b^\#-\bar b^\#$ and take the single-valued harmonic potential $u$ on $\Omega_*$ with normal derivative $v\cdot n$. The Neumann data have mean zero by their azimuthal modes. The normalization of $u$ to have zero volume mean then gives zero toroidal mean. Smooth Neumann estimates give $\|u\|_{H^7}\le C\delta$. The tangential error $w=v-\nabla u$ has divergence and curl $O_{H^4}(\delta^2)$. It is orthogonal to the tangent harmonic kernel, which is spanned by $B_0$, by angular orthogonality. The div–curl estimate with zero normal trace gives $\|w\|_{H^5}\le C\delta^2$ and hence $\|w\|_{C^3}\le C\delta^2$. To recall its hypotheses, the first-order Hodge estimate bounds $H^1$ by the two derivative norms and $L^2$ for a field of zero normal trace. Rellich compactness removes $L^2$ on the orthogonal complement of the harmonic kernel. Higher regularity follows from the absolute-boundary Hodge Laplacian. Its interior equation is $-\Delta w=\operatorname{curl}\operatorname{curl}w-\nabla\operatorname{div}w$, and the boundary data are the zero normal component and the tangential curl trace. In boundary normal charts these give Dirichlet data for the normal component and Neumann data, with lower-order curvature terms, for the tangential components. Applying the elliptic estimate through order five gives the asserted bound. Constants are uniform on the nearby $D_*$ as in section 12, including the first-order kernel gap by compactness.

Use the comparison field $\bar b^\#+\nabla u$ in the expansions leading to (19). Its first variation of $LH$ is now $K=-2R^{-3}\bar b^\#_R-2R^{-3}u_R+2R^{-4}u_{\phi\phi}$. The error is still $O_{C^2}(\delta^2)$ for $LH$ and $O_{C^1}(\delta^2)$ for $L^2H$. The additional mean term disappears when computing $K_\phi$. The angular integration, chord estimate and harmonic mode inversion (20)–(22) therefore give $\|v\|_2\le C\delta^{6/5}$, with the mode-one fit on $\Omega$ transferred at a cost $O(\delta^2)$ as before.

**The mean azimuthal field.** Write $I=R\bar b^\#_\phi$. Averaging the meridional force equation gives
\[
             \nabla_{R,z}\bar P=-R^{-2}\nabla_{R,z}I+O_{C^1}(\delta^2).
\]
Taking the two-dimensional curl gives $I_z=O(\delta^2)$ since $(R^{-2})_R$ is bounded away from zero on the disk. Hence $\bar P_z=O(\delta^2)$. The boundary value of $\bar P$ is the single pressure value $p_b$. Integration from an endpoint of each vertical chord gives $\|\bar P-p_b\|_2\le C\delta^2$. Its $H^5$ norm is $O(\delta)$ by the force equation and the bound on its value. Interpolation now gives $\|\nabla\bar P\|_2\le C\delta^{9/5}$, hence $\|\nabla I\|_2\le C\delta^{9/5}$. Poincaré bounds $I$ modulo a constant. The fit against $B_0$ fixes the constant up to the same error, since changing variables in $\int_\Omega b\cdot B_0=0$ changes $\int_{\Omega_*} b^\#\cdot B_0$ by $O(\delta^2)$. Thus $\|\bar b^\#_\phi\|_2\le C\delta^{9/5}$. Combining the two parts and $\delta\le C A^{5/6}M^{1/6}$ proves (23).


## Algebra checks

Run the companion script from this directory using Python 3 and Singular on the executable search path.

```sh
python check_identities.py
```

It returned `Eleven polynomial identities verified over the rationals.` The reductions check the determinant for the generic-domain witness, the round-tube force equation, the Fourier coefficients and powers, the surface-spacing equation, and the mode operator in (22). The existence, regularity, compactness and rigidity arguments are given in the text. [Companion script](check_identities.py)

## What remains open and what to try next

No field satisfying all four requirements of the problem has been constructed here. Vacuum remains open on exceptional domains away from the neighborhoods in section 12. For pressure, the geometry of an exact equilibrium couples the leaf and its spacing. Generic exclusion when that spacing varies independently leaves open the possibility of an equilibrium selecting exceptional spacings on every leaf. In particular the pressure results near a purely azimuthal vacuum leave open bifurcation from an equilibrium with a nonzero reference poloidal field. The field-only necessary identities need regularity and global extension conditions before they can certify a nested solution.

1. **Pressure with nonzero reference transform.** Linearize (3), (4) and the two-term equation simultaneously about a fixed Grad–Shafranov equilibrium, varying both the embedding and the two periods. A first target is the kernel after removal of rigid motions on a shell where the transform varies. Section 10 uses the invertibility of $\partial_\phi$ on nonzero toroidal modes of the purely toroidal field. For a field with transform $\iota$, the corresponding magnetic derivative on a Fourier mode has divisor $n+m\iota(s)$. At a rational surface one must retain the solvability condition on the resonant mode. I did not obtain an estimate uniform through those surfaces.
2. **Continuation of the vacuum estimate.** The constants in (22a) depend on the reference domain. A concrete next problem is to track them for round tori as the minor radius tends to zero, after rescaling the cross-section. Section 11 identifies an inboard boundary layer that such an estimate must control. Uniform control together with a classification of the rescaled axial limit would be needed to extend the local exclusion by shrinking the flux volume. I did not establish either step.
3. **Reconstruction on an exceptional vacuum domain.** If (9) and (10) vanish identically, test the exactness of $\eta$ in section 5, first away from the rank drops of $(H,LH)$. At an extremum of strength along a magnetic line, compare the limits of the recovered one-form from both adjacent regions. Global existence requires smooth matching, compatible periods, and compact regular levels shrinking to a single core. No general extension theorem at the rank drops is supplied here.
4. **Certification for a specified pressure geometry.** The two scalar solves (3), the binary Gram determinant and the explicit bound following (8a) reduce a leaf exclusion to computable quantities. A validated implementation could enclose the harmonic forms, bound the polynomial on the period ellipse and propagate the elliptic error to an explicit positive lower bound. I did not compute such a numerical certificate for an optimized stellarator or vary a three-dimensional equilibrium to enforce vanishing of those bounds across a full foliation.
