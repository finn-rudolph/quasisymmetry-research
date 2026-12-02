# A positivity test from the closing of the binormal

There are noncircular planar reference curves with an open $H^4$ neighbourhood in which **every closed level-3 axis with $W_0\ne0$ has $h_F>0$**, with no bound on the field, sextupole, or Taylor constants. One explicit reference is the strictly convex plane curve with radius of curvature
$$
     \rho(\theta)=1+\tfrac14\cos 2\theta+\tfrac18\cos 3\theta
$$
in the angle of the outward normal. The neighbourhood contains nonplanar axes which allow ellipticity at level 2.

Periodicity of the binormal and its pairing with the position vector gives three moments of torsion. In the level-3 equation they determine a limiting weighted mean, even when the field constants diverge. Reality bounds that mean from one side, yielding a sign test on the reference curve alone. Metric averaging also gives a strict relative area excess on shrinking elliptic flux tori. A curved model shows how much geometry remains free even under the exact scalar Bochner identity. The general Euclidean conjecture (N) remains open.

## The planar moment test

Let $\gamma$ be an analytic, closed, embedded plane curve of positive curvature. Choose an origin in its plane $P$, put $n=T'/\kappa$, and use primes for arclength derivatives and a bar for arclength mean. Define
$$
 y=\kappa^{-2},\qquad E=(\kappa'/\kappa)^2+\kappa^2/4,\qquad A_*=2(yE')',
 \qquad
 {\cal M}(f)=\left(\overline{f n},\ \overline{f\,n\cdot\gamma}\right)\in P\oplus\mathbb R.
$$
Suppose the three columns
$$
 C_0={\cal M}(1/y),\qquad C_1={\cal M}((y^2)'/y),\qquad C_2={\cal M}(A_*/y)                       \tag{1}
$$
are independent. Define $c_0$ by the unique decomposition
$$
                      {\cal M}(y)=c_0 C_0+c_1 C_1+c_2 C_2.
$$
If the reference curve is an $H^4$ limit of closed axes with $W_0\ne0$ satisfying levels 2 and 3 and $h_F\le0$, then
$$
                                  3c_0\ \le\ \overline{y^2}.                                      \tag{2}
$$
Consequently the strict reverse inequality gives the neighbourhood claimed above, with length normalized and arclength parametrization as in the attached spherical theorem. Changing the origin in the plane adds a combination of the first two moment rows to the last, so the test is intrinsic. Reversing arclength changes the sign of $C_1$ and preserves $c_0$.

**The closure identities.** On any closed space curve of positive curvature, write $b_{\rm Fr}=T\times n$ for its Frenet binormal. For every constant vector $e$ and for the position vector,
$$
            \overline{\tau\,n\cdot e}=0,\qquad \overline{\tau\,n\cdot\gamma}=0.                  \tag{3}
$$
The first identity integrates $b_{\rm Fr}'=-\tau n$. The second integrates $(b_{\rm Fr}\cdot\gamma)'=-\tau n\cdot\gamma$, since $b_{\rm Fr}\cdot T=0$. In the planar limit we use two fixed vectors spanning $P$ and the position vector. These annihilate the *actual torsion on each approximating curve*. No differentiability of a family of axes with respect to a perturbation parameter is required.

**Proof of (2).** Consider a sequence as in the hypothesis. We use the arclength loop reduction (8)–(12). [X60 result, Section 2](X60_result.md)

Symbols on an approximating curve carry no index when there is no ambiguity. Let $k$ be the curvature vector, $D$ the normal connection from level 2, and $J$ the positive right-angle rotation of the normal plane. Put $b=h_F$, $w=W_0/4$, and write $Dk=p k+w y Jk$ in the oriented normal plane. Level 2 and the assumption $b\le0$ give
$$
 p'=b-p^2-w^2y^2+2wy\tau,\qquad
 |b|+\overline{p^2}+w^2\overline{y^2}=2w\overline{y\tau}.                                       \tag{4}
$$
In particular $w\to0$, since torsion tends to zero and $y$ stays bounded above and below. This use of positive squares holds for arbitrarily large field multipoles.

Set $P_0=\bar p$ and $v=(p-P_0)/w$. Both $P_0$ and $v$ tend to zero uniformly. For the latter, (4) gives $\int|p'|\,ds=O(|w|\,\|\tau\|_\infty)$, and $v$ has mean zero. In the regularized basis of the attached result, level 3 is
$$
 \begin{aligned}
 A&=a+cU+dV,\\
 U&=4y\tau-3wy^2+2P_0v+wv^2,\\
 V&=(y^2)'+2\frac{b-P_0^2}{w}v+4vy\tau+P_0(3y^2-v^2).
 \end{aligned}\tag{5}
$$
Here $A$ is the constant-free level-3 trace in (9)–(10a) of the attached result, and $a,c,d$ are real constants on each curve, with no boundedness assumption. Indeed the original two functions multiplying the free constants are $U_0=p^2-3w^2 y^2+4wy\tau$ and $V_0=2bp+4pwy\tau+w^2(y^2)'$. Take $U=(U_0-P_0^2)/w$ and $V=(V_0-P_0 U_0-2bP_0+P_0^3)/w^2$. Taking the mean in (4) gives $(b-P_0^2)/w=w\overline{v^2+y^2}-2\overline{y\tau}$. Thus $V\to(y^2)'$ in $L^2$ with the right side evaluated on the reference curve.

The known trace limit is $A\to A_*$ in $H^{-1}$ on the fixed arclength circle. For precision about the norm, $H^4$ convergence of the curves gives $y,n$ convergence in $H^2$ and torsion convergence in $H^1$. The Riccati equation gives $p\to0$ in $H^2$ by substitution in its right hand side, first in $L^2$ and then in $H^1$. In formula (10a) of the attached result the traces and the matrices of the quadratic terms converge in $L^2$, and $M$ converges in $H^1$. The differentiated trace therefore converges strongly in $H^{-1}$. Multiplication by the converging $H^2$ factor $y$ preserves this convergence. Formula (10) there identifies the limit stated here.

To pass (3) through (5), normalize by $N=\max(1,|a|,|d|,|cw|)$. The coefficient $c/N$ can still diverge. What is needed is
$$
                               \|cv/N\|_{L^2}=O(1).                                               \tag{6}
$$
Write $[f]_0=f-\bar f$. Substituting $2y\tau$ from $U/2$ into the equation for $v'$ gives
$$
 (cv)'=\tfrac12[cU+cw y^2]_0-3P_0 cv-\tfrac32 w[(cv)v]_0 .
$$
Here $cU=A-a-dV$ is bounded by $O(N)$ in $H^{-1}$. For a periodic mean-zero function $f$, $\|f\|_{L^2}\le C\|f'\|_{H^{-1}}$, by the nonzero Fourier modes on the fixed period. The last two terms consequently contribute at most $o(1)\|cv\|_{L^2}$ in the estimate and can be absorbed. This proves (6), so $c(2P_0v+wv^2)/N\to0$ in $L^2$.

Pass to a subsequence with
$$
                 (1,a,d,cw)/N\longrightarrow(\lambda,\alpha,\delta,r),
                 \qquad \max(|\lambda|,|\alpha|,|\delta|,|r|)=1 .
$$
Equation (5) now gives strong $H^{-1}$ convergence of $c\tau/N$ to a smooth function $T_*$ on the reference curve, determined by
$$
                    4y T_* = \lambda A_*-\alpha-\delta(y^2)'+3r y^2.                             \tag{7}
$$
Division by $y$ is continuous here since its reciprocals converge in $H^2$. The tests in (3) converge in $H^2$, hence ${\cal M}(T_*)=0$. Applying this to (7) gives
$$
                       \alpha C_0+\delta C_1-\lambda C_2=3r\,{\cal M}(y).
$$
Independence in (1) implies $r\ne0$, since otherwise every normalized limit would vanish. It also gives $\alpha=3r c_0$.

Since $cw/N\to r\ne0$, (7) gives $\overline{y\tau}/w\to(-3c_0+3\overline{y^2})/4$ on the subsequence. Dividing the full mean identity (4) by $w^2$ therefore gives the sharper limit
$$
              \lim_{j\to\infty}\frac{|b_j|+\overline{p_j^2}}{w_j^2}
                        =\frac{\overline{y^2}-3c_0}{2}.
$$
The right side is determined by the reference curve, so the same limit holds for the full sequence by subsequence extraction. The numerator on the left is nonnegative for the real data under consideration. This proves (2). ∎

## A reference curve that passes the test

Use outward normal $e(\theta)=(\cos\theta,\sin\theta)$, counterclockwise tangent $e_\theta$, and the support function
$$
              H(\theta)=1-\tfrac1{12}\cos 2\theta-\tfrac1{64}\cos 3\theta .
$$
Then $\gamma=H e+H_\theta e_\theta$ has $\gamma_\theta=(H+H_{\theta\theta})e_\theta=\rho e_\theta$ and $\rho\ge5/8$. It is analytic, periodic and strictly convex embedded. Indeed its projection onto any fixed unit vector has a unique maximum over the parameter circle, at the point with that outward normal. Its length is $2\pi$. Using the outward normal changes the common sign of the moment rows. Up to that sign they are tests against $\cos\theta,\sin\theta,H$, integrated with $ds=\rho\,d\theta$.

Write $\langle\cdot\rangle_\theta$ for uniform angular mean. For either even test $Z$, the three entries in the table are the moments of $1/y,y,A_*/y$, in that order.

| $Z$ | $\langle Z/\rho\rangle_\theta$ | $\langle Z\rho^3\rangle_\theta$ | $\langle ZA_*/\rho\rangle_\theta$ |
|---|---:|---:|---:|
| $\cos\theta$ | $(0.014,0.015)$ | $(0.049,0.051)$ | $(-0.582,-0.580)$ |
| $H$ | $(1.054,1.055)$ | $(1.082,1.083)$ | $(-0.630,-0.627)$ |

The odd test has just one nonzero entry, the moment of $(y^2)'/y=2y'$, equal to $-2\langle \cos\theta\,\rho^2\rangle_\theta=-1/32$. The even tests annihilate this odd column. The table gives an invertible matrix in (1) and $c_0>9/10$ by the two-by-two determinant formula. Also $\overline{y^2}=\langle\rho^5\rangle_\theta=11517/8192<3/2$. Thus $3c_0>\overline{y^2}$, proving the asserted strict sign in a whole neighbourhood.

**Exact check.** Run the following from this directory.

```sh
taskset -c 8 ~/Code/lanes/.venv/bin/python -B check_moments.py
```

The check uses only polynomial arithmetic over the rationals. On this curve $E=\rho_\theta^2/\rho^4+1/(4\rho^2)$. Twice integrating by parts gives
$$
 \langle ZA_*/\rho\rangle_\theta
   =2\big\langle E\,\partial_\theta\big(\rho\,\partial_\theta(Z/\rho^2)\big)\big\rangle_\theta .
$$
The resulting integrands have the form $P(\cos\theta)/\rho^m$ with $m\le7$. The polynomial $I=(1-(1-\rho)^{32})/\rho$ satisfies $1-(3/8)^{32}\le\rho I\le1$. Thus replacing $\rho^{-m}$ by $I^m$ costs at most $m(3/8)^{32}(8/5)^m$ times a bound on $|P|$. The script uses the sum of absolute monomial coefficients and evaluates the polynomial means exactly. This supplies enclosures for the integrals themselves.

**Nearby axes can pass level 2 with the opposite sign.** For a normal-to-plane height variation $\epsilon f(s)$, the derivative of $\int y\tau\,ds$ is $\int C f'\,ds$ with $C=\rho+(2\rho^2\rho')'$, by the closed-curve variation formula in Section 4 of the attached result. At $\theta=0,\pi$ one has $\rho_\theta=0$ and $C=\rho+2\rho_{\theta\theta}$, with distinct values because the third harmonic is nonzero. Choose the periodic analytic height with $f'=C-\bar C$. The derivative is strictly positive. Thus there are embedded curves arbitrarily close to this reference with $\overline{y\tau}\ne0$ (also after length normalization). Known result 3 allows elliptic level-2 data on them. The obstruction in (2) uses an additional quasisymmetry equation. [Background brief](X60_BRIEF.md)

## A strict area inequality on shrinking flux tori

Let $\bar g$ be the mean of the pullbacks of the Euclidean metric by the circle action of $u$, using uniform flow time. If the core is elliptic and $T_r$ are its shrinking regular flux tori, then
$$
                   \lim_{r\downarrow0}
                   \frac{\operatorname{area}_{\bar g}(T_r)}
                        {\operatorname{area}_{g}(T_r)}>1 .                                      \tag{8}
$$
Thus a relative area excess tending to zero, even on a subsequence, rules out an elliptic core. In particular (N) holds for germs in which $u$ runs at constant Euclidean speed on each of its orbits. More generally an elliptic core precludes an area-preserving restriction of the circle action to a sequence of enclosing tori shrinking to it.

**Proof.** On the quotient disk take Morse coordinates $q=(q^1,q^2)$ for the definite critical point, so that $\psi=\pm |q|^2/2$. Put $s=\chi$ and write the volume as $m(q)\,ds\,dq^1\,dq^2$ with $m>0$. Invariance under $u=\partial_s$ makes $m$ independent of $s$. In polar coordinates $q=r e(\theta)$ the projected Hamiltonian equation for $X=B-Fu$ gives $X=\pm m(q)^{-1}\partial_\theta$. This follows by contracting $m\,dq^1\wedge dq^2$ with $X$ to obtain $\pm d\psi$.

The squared area of the pair $(u,X)$ equals that of $(u,B)$, namely $P=F|u|^2-1=|\nabla\psi|^2$. In the averaged metric its squared area is exactly $\bar P$, where the bar here is the $s$-mean at fixed $q$. Indeed $u,B$ are invariant, $g(B,B)=F$ and $g(u,B)=1$ are constant on each orbit. Consequently the two area densities in $(s,\theta)$ are $m\sqrt P$ and $m\sqrt{\bar P}$. In particular the action preserves the original area form on a torus precisely when $P$ is orbitwise constant there. Orbitwise constant speed also gives that condition.

Let $L_s(q)$ be the two-by-two matrix with entries $g^{-1}(dq^i,dq^j)$ and put $L_s=L_s(0)$. Exactly $P=r^2 e^{\mathsf T}L_s(q)e$. After canceling $r$ the area ratio tends, by smoothness and positive definiteness, to
$$
 \frac{\displaystyle\int_0^{2\pi}\sqrt{e^{\mathsf T}\overline{L_s}e}\,d\theta}
      {\displaystyle\int_0^{2\pi}\overline{\sqrt{e^{\mathsf T}L_s e}}\,d\theta}.
$$
Concavity of the real square root makes this at least one. Equality requires $e^{\mathsf T}L_s e$ to be constant in $s$ for every $e$, by strict concavity and continuity. By polarization $L_s$ would be constant. Since $F,G$ are quotient coordinates, their gradients would then also have constant Gram matrix along the axis. These gradients equal $2k,2Dk$ there. It follows that $\kappa,p$ and $w y$ in (4) are constant, and the Riccati equation forces constant torsion. A closed curve of length $L$ with constant positive curvature and constant torsion has torsion zero, since the constant vector $(\tau/\kappa)T+b_{\rm Fr}$ paired with $\int T\,ds$ gives $(\tau/\kappa)L=0$. Equation (4) would give $b=p^2+w^2y^2>0$. This proves the strict inequality (8). ∎

## What a scalar Bochner or quotient argument can prove

There is a second, intrinsic obstruction to a general proof. Consider arguments valid under the following precise hypotheses.

1. The metric on the solid tube is positive definite and analytic. The harmonic potential, periodic circle symmetry, volume, flux, and $W\ne0$ satisfy the full strong quasisymmetry equations with respect to this metric.
2. Along the core the metric and its Levi-Civita connection agree with the Euclidean ones under an identification with a tube about a closed embedded curve. Throughout the tube, $\operatorname{Ric}(B,B)=0$. Thus the *exact* flat scalar Bochner formula $\Delta F=2|\nabla B|^2$ and all its scalar differential consequences are available.
3. One may use the Euclidean rigid-motion conclusion for a genuine isometric symmetry of the field. In the form needed here, a nonvanishing periodic Killing generator $K$ preserving $B$ and satisfying $d\chi(K)=1$ has closed normalized dual $K^\flat/|K|^2$.

These hypotheses allow quotient metrics, circle averaging, positivity of every real squared norm, and maximum principles on the quotient. They imply the usual sign in the Killing case. Indeed for Killing $u$ the quotient has a Riemannian metric $g_Q$ induced on $u^\perp$. Write $\ell=|u|$, $X$ for the projection of $B$, and $\alpha=u^\flat/\ell^2$. The horizontal form $d\chi-\alpha$ descends to the metric dual $X^\flat$ on the quotient. It is closed by hypothesis 3. The contraction defining $d\psi$ gives $d\psi=\pm\ell *_Q X^\flat$, with $*_Q$ the oriented Hodge star. Thus $d(\ell^{-1} *_Q d\psi)=0$. This is a scalar elliptic divergence equation near the core, and the strong maximum principle excludes a definite extremum there. For a Euclidean rotation, the closed form in hypothesis 3 is a constant multiple of the angular differential.

**Insufficiency theorem.** Hypotheses 1–3 together admit a non-Killing example with $h_F<0$. In fact one can prescribe *any real analytic elliptic level-2 datum on a closed embedded Euclidean axis*, retaining its Euclidean metric and connection along the entire axis. On the nearby nonplanar axes singled out above, the planar moment theorem excludes a Euclidean realization of these data.

**Construction.** Write $b<0$ and $w_0\ne0$ for the prescribed $h_F$ and $W_0$. On a circle of the prescribed arclength period with coordinate $s$ modulo that period, take transverse variables $x,y$ and set
$$
 \chi=s,\qquad F=1+x,\qquad X=y\partial_x+b x\partial_y,\qquad
 B=F\partial_s+X,\qquad u=\partial_s .
$$
Here $y$ is a disk coordinate, independent of the earlier curvature notation. For a positive two-dimensional metric $K$ on the transverse directions, use the tube metric
$$
 g=F^{-1}ds^2+K_{ij}\big(dq^i-X^i ds/F\big)\big(dq^j-X^j ds/F\big),\qquad
 (q^1,q^2)=(x,y),
$$
where the transverse *inverse* metric is
$$
 (K^{ij})=\begin{pmatrix} A&C\\ C&(C^2+w_0^2/F)/A\end{pmatrix},\qquad A>0.                  \tag{9}
$$
Directly $g(B,\cdot)=ds$ and the oriented volume can be chosen as $ds\wedge dx\wedge dy/w_0$. The coordinate divergence of $B$ is zero, so $s$ is harmonic. The fields commute, $u$ preserves volume, $g(u,B)=1$, and $G=y$, $H=bx$, $W=w_0$. The reduced system is a center with $h_F=b$ for every such metric.

It remains to enforce the scalar Bochner equality *everywhere*. Prescribe $C=C_0(s)$ arbitrarily and prescribe $A=A_0(s)>0$ on the initial surface $x=0$. Both data are analytic and periodic. The volume density is constant. The inverse metric has $g^{si}=X^i$ and $g^{ij}=K^{ij}+X^i X^j/F$, hence
$$
                     \Delta F=A_x+C_y+b x/F-y^2/F^2 .
$$
Since $\nabla^2s=\frac12{\cal L}_B g$, all first derivatives of $A$ in $2|\nabla^2s|^2$ occur through $B(A)=F A_s+y A_x+b x A_y$. At $x=y=0$ the equation $\Delta F=2|\nabla^2s|^2$ has coefficient one on $A_x$ on the left and no dependence on $A_x$ on the right. The analytic implicit function theorem therefore puts it in the form $A_x=\Phi(s,x,y,A,A_s,A_y)$ near the indicated initial data. The analytic noncharacteristic Cauchy theorem gives a solution around each point of the initial core circle. Uniqueness glues these solutions, with the periodic data, on a smaller tube about the compact circle. Shrinking keeps $A,F$ positive. The Riemannian Bochner identity for the harmonic potential now gives $\operatorname{Ric}(B,B)=0$.

**Matching the closed axis.** For the prescribed datum write $k_1=k$, $k_2=Dk$. Take
$$
                 A_0(s)=4|k_1|^2,\qquad C_0(s)=4\langle k_1,k_2\rangle .
$$
On the constructed core let $p_1=\nabla F/2$, $p_2=\nabla G/2$. They are normal there. Equation (9) and $w_0=4\omega(k_1,k_2)$ show that their Gram matrix is exactly that of $k_1,k_2$. Also $T=B$ has unit speed on the core and $\nabla_T T=\nabla F/2=p_1$. Let $M_g$ be the symmetric normal part of $\nabla B$. For any $f$,
$\nabla_B\nabla f=\nabla(Bf)-(\nabla B)\nabla f$, since $B$ is a gradient. Projecting normally on the core gives
$$
       (\nabla^\perp+M_g)p_1=p_2,\qquad
       (\nabla^\perp+M_g)p_2=b p_1 .
$$
Thus the fibre isometry $k_i\mapsto p_i$ intertwines the two $D$ connections. For a fixed bundle metric, the splitting of a connection into a metric connection and a self-adjoint part is unique, since a difference of metric connections is skew-adjoint. It follows that the ordinary normal connections and the two quadrupoles match. The Frenet frames have the same covariant derivatives along the two cores.

Use the normal exponential map for each metric to identify their tubes by this frame isometry. Along the axis their metrics agree. In the resulting normal coordinates the two normal lower slots of the Christoffel symbols vanish on the axis by the radial geodesic equation and polarization. The other slots are fixed by the derivatives of the Frenet frame and torsion freeness. Hence their Levi-Civita connections also agree there, as required in hypothesis 2. This records the closing of the embedded Euclidean axis, including the full frame on one traversal.

Finally, $u$ cannot be Killing for these data. Otherwise its flow preserves $\nabla F,\nabla G$ and their Gram matrix is constant along the core. The closed-axis argument in the proof of (8) would then give $b>0$ for the prescribed data. Moreover any Killing field $K$ preserving $B$ preserves $F,G$, so $K=f u$ by independence of $dF,dG$. It preserves $B^\flat=d\chi$, hence $d f=d(d\chi(K))=0$. There is no nonzero such Killing symmetry, and hypothesis 3 holds. This completes the construction. ∎

For an elliptic level-2 datum on one of the nearby axes excluded by (2), this model must have curvature arbitrarily near the core. Indeed, if flat on a smaller tube, its linear holonomy would be trivial, since its core generates the fundamental group and the connection matches the Euclidean one there. A parallel coframe matching the Euclidean coframe along the core is closed and has zero periods by the same matching. Integrating gives a Euclidean local isometry agreeing with the embedded core, hence an embedding after shrinking the tube. This would contradict the strict sign already proved.

The construction leaves the other curvature equations free. For example, it gives no conclusion about an argument that differentiates the vector field in Euclidean parallel directions throughout the tube, or uses full flatness of the transverse geometry. It also has the strict area excess (8), whose limiting ratio only uses the core Gram matrices. A reverse area estimate would require further geometric input.

## A pointwise signature test

There is a strengthening of the scalar subharmonicity test which distinguishes the attached complex solution even at the unit circle where its bilinear $\Delta F$ vanishes. Write $\nu=B/\sqrt F$ and let $M^\circ$ be the trace-free part of $\nabla^2\chi$ restricted to $\nu^\perp$. In the real Euclidean problem,
$$
                     \Delta\log F+\frac{G^2}{4F^3}
                         = \frac{2}{F}|M^\circ|^2\ \ge 0.                                        \tag{10}
$$
Indeed, put $t=\nabla^2\chi(\nu,\nu)=G/(2F)$ and let $v$ be the mixed normal component of $\nabla^2\chi(\nu,\cdot)$. Harmonicity makes the transverse trace $-t$. The squared norm of the Hessian is $3t^2/2+2|v|^2+|M^\circ|^2$, whereas $|\nabla F|^2=4F(t^2+|v|^2)$. Substitution in $\Delta\log F$ proves (10). The same inequality holds throughout the positive metric model by the scalar Bochner equality.

In the attached complex potential, set $R_0=1$. On the real circle, $F=1$, $G=0$, and the transverse Hessian in the radial and vertical directions has zero diagonal and off-diagonal entries $-i$. Its bilinear squared norm is $-2$, so the left side of (10) is $-4$. Since $|\nabla F|^2=4$ there, $\Delta F=0$. Thus checking just the sign of $\Delta F$ on this axis misses a strict failure of the real trace-free-square inequality. [Theorem 2](M126_Thm2_and_failed_attempts.md)

## Scope and next questions

The planar criterion settles the sign for the stated open class. At rank loss the closure moments can leave a free torsion profile, and even at full rank condition (2) is only necessary for a nonpositive sequence. In particular a centrally symmetric planar reference has its first two moment rows zero on the even-under-half-period columns in (1). The criterion supplies no neighbourhood theorem there. The quotient construction explains why the scalar Bochner equation alone cannot resolve these cases or the general conjecture.

I would next project the level-4 area trace against the surviving binormal moments at symmetric planar references. On the geometric side, the unprescribed transverse curvature of (9) gives a specific place to seek a further inequality from Euclidean flatness. Neither the higher-level projection nor a sign for that remaining curvature is established here.
