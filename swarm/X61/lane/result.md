# Search for a closed noncircular axis

**No full noncircular solution was found in either case.** Both reduced systems produced noncircular curves which closed in space. The real equation rejected them, including a Case B orbit without stellarator symmetry. At a Case B cusp, direct substitution also gives an exact restriction on the initial jets and a higher coefficient with a consistent numerical sign. The finite search leaves the global question open. [Figure of the two quarter-turn returns](rejected_returns.pdf).

## Count on regular arcs

Write $w=1/u$, $p=x+iy$, $R=x^2+y^2$, $E=R+w/4$, $q=m^2+u^2$, $a=a_F$, $d=d_{FG}$, $g=d_{GG}$ and $f=a_{FFF}$. The following shooting system incorporates the first equation and the imaginary equation. There is still a real equation to test along the entire trajectory. Treating it as a condition at just one point gives a misleading dimension count.

| Regular intrinsic returns | Shape parameters after normalization | After zero drift and a prescribed nonzero rational rotation |
|---|---:|---:|
| A, symmetric | 3 | 1 |
| B, $g\ne0$ | 2 | 0 |
| B, $g=0$, $d\ne0$ | 1 | $-1$ |

A negative count means a generic transverse intersection is absent. Each row still has to satisfy the remaining real law as a function of arclength.

Use the state $(w,m,x,y,S,A)$ with $A=S'$, the constant $c=J$, and on $R>0$ put
$$
 b=(S-wy/2)/R,\qquad \lambda=wam/(2R).
$$
The evolution is
$$
 w'=2xw,\quad m'=2uy,\quad
 p'=[\lambda+i(b-2y)]p-w/4,\quad S'=A,
$$
$$
 A'=w\left[c-dm-gq/2+3am(y'+2xy)
             -au\left(3x'+(x^2-11y^2)/2\right)\right].
$$
Indeed the real and imaginary parts of $\bar p p'$ are fixed by $E'=wam$ and $S=\operatorname{Im}(\bar p p')+(E+R)y$. The last equation is (5) in the [supplied reductions](X59_result.md). Here $I=0$ by symmetry in A and by periodicity in B. Equivalently, on $p\ne0$ the printed polynomial alone evolves $(w,m,p,p',p'',p''')$ via $p^{(4)}=-\hat P|_{p_4=0}/(8u^2\bar p)$, with the first law required along the arc. The lower-order system above is the one used for the search.

**A.** Set $a_G=d=0$. The reversing involution sends $(m,x,A)$ to their negatives and fixes $(w,y,S)$. This follows by substitution in the vector field. Starting at $m=x=A=0$, reaching that same fixed set at a positive time $h$ produces a smooth $2h$-periodic orbit by reflection, provided the arc is regular. Three section data and one flight time minus three return conditions leave one dimension at fixed $(a,g,c)$ at a transverse return. Varying these three constants gives four dimensions. Similarity removes one. Explicitly, under dilation of lengths by $l$, $s\mapsto ls$, $(u,m)\mapsto l^2(u,m)$, $p\mapsto p/l$, and $(a,d,g,c,f)$ have length weights $(-3,-5,-7,-3,-2)$. The constants $\eta,a_{FF}$ are arbitrary labels of weights $4,1$ and contribute no shape dimensions. The free $f$ occurs only as $4f$ in the real polynomial. One evaluation fixes it. All the other evaluations must agree. Thus the count of three shape parameters is for the shooting subsystem. The full problem is formally overdetermined if these extra evaluations are independent. A positive dimension for the full system would require identities or exceptional branches.

**B.** Set $a=0$ in the same evolution. $E$ is conserved, so we can normalize $E=1$ by similarity and substitute $w=4(1-R)$. The regular chart has $0<R<1$. The five states are $(m,x,y,S,A)$. At fixed $(c,d,g)$ a nonsymmetric period-map zero has five initial data and a period, five return equations and a one-dimensional time-origin freedom. The generic count is zero. Varying $(c,d,g)$ and quotienting the horizontal translation of $m$ leaves two shape parameters when $g\ne0$. For the stratum $g=0$, $d\ne0$, the same count leaves one. Translation changes $d$ by a multiple of $g$. One may set $d=0$ when $g\ne0$, or use a centering condition in both strata. The full equations additionally require $f=0$ and
$$
 K=uT'-2cm+dq/2=k,\qquad
 T=u(2E^2-bS)-mA .
$$
One value fixes $k$ (weight $-1$). Constancy around the orbit supplies the remaining functional constraint. In the $d=0$ gauge the same reversal as in A applies. At fixed $E$ its fixed set has dimension two, with $m=x=A=0$. Two section data and a flight time meet three conditions. General periodic B orbits need not meet that fixed set. These counts assume generic ranks on regular arcs. Exceptional families and stops require separate analysis.

**Space closure.** Over a primitive invariant period the Frenet equations give a rotation $Q$ and displacement $v$. Since $\kappa>0$, smooth closure after $n$ repeats gives $Q^n=1$. For $Q\ne1$, the sum $\sum_{j=0}^{n-1}Q^jv$ then cancels on the perpendicular plane and equals $n v_\parallel$ on the rotation axis. Thus the two scalars are axial drift and a prescribed rational angle in turns. In A, the half-turn about the section normal sends the Frenet frame to $(-T,N,-B)$, the frame of the reversed curve. Uniqueness of Frenet reconstruction with even curvature and torsion identifies the half-turn with arclength reversal. The full motion is the product of the two section half-turns. For nonparallel normals $n_0,n_h$ its axis is parallel to $n_0\times n_h$. With origin $\gamma(0)$ the translation is $(1-R_h)\gamma(h)$, where $R_h$ is the linear half-turn. Its axial component is twice that of $\gamma(h)$, so intersection of the two normal lines gives zero drift. Their angle gives the rotation. At identity monodromy a general full-period transfer must satisfy $Q=1$ and $v=0$, six scalar conditions in $SE(3)$. In the symmetric half-period description the two normal lines must coincide. Parallel normals impose two conditions and zero transverse displacement imposes two more. These counts explain why the one-circuit trial shapes below impose closure geometrically. Thus before imposing the extra real equation, typical closed-orbit counts modulo similarity and phase would be one in A and zero in the main stratum of B, at a prescribed nonzero rational angle. The generic pure-$d$ count is already negative after the two closure conditions. Parameter counts alone give no such prediction after imposing the real equation.

## Numerical work

The two quarter-turn examples below were corrected with all spatial closure conditions in the Newton equations. They illustrate the failure of the remaining real law at different levels of symmetry.

### A closed return rejected at the midpoint

Normalize $w(0)=1$, $x(0)=m(0)=A(0)=0$, $d=0$. A six-variable shooting calculation used $y(0),h,S(0),g,c,a$ in that order. Its targets were the three fixed-set return conditions, $N(0)\cdot N(h)=-1/\sqrt 2$, $[\gamma(h)-\gamma(0)]\cdot[N(0)\times N(h)]=0$, and equality of the real polynomial at the two sections. Here $N$ denotes the Frenet normal. The two normal lines intersect at an angle giving a quarter turn per full invariant period, so four invariant periods give spatial closure in this test. Rounded data are
$$
(0.338408653464557,\ 3.580300686316898,\ 0.056430192036749,\
0.096744817695471,\ 0.058121570414066,\ -0.00392584319193349).
$$
The six fitted residuals had maximum below $1.2\,10^{-44}$ with the unrounded data. With $f=0$, the observed values of $\operatorname{Re}\hat P/4$ were

| Arclength | Value |
|---|---:|
| $0$ | $-0.569656636171441240587743323747$ |
| $h/2$ | $+0.184191287141274812835521013383$ |
| $h$ | $-0.569656636171441240587743323747$ |

Adding $f$ shifts the three entries equally. Fitting both endpoints leaves a real polynomial residual of about $3.01539$ at the midpoint. Even allowing arbitrary $f$, the two distinct values imply a sampled maximum of $|\operatorname{Re}\hat P|$ of at least 1.50769 to the displayed accuracy. The high-precision calculation used 66-decimal Taylor arithmetic for the coupled invariant and Frenet flows and 62-decimal mpmath arithmetic for the original polynomial and Newton correction. The last evaluation changed the integration from 112 steps of order 52 to 160 of order 54. These are numerical checks without interval bounds. The input and output are in [precision.py](precision.py) and [precision.json](runs/precision.json).

### A spatially closed asymmetric B return

Use $E=1$, $m(0)=0$, the $d=0$ gauge, and $w(0)=4(1-x(0)^2-y(0)^2)$. Here $m=0$ fixes phase, while the choice $d=0$ fixes horizontal translation. Write $P$ for the invariant period. The data $(x(0),y(0),S(0),A(0),g,c,P)$ are approximately
$$
(-0.253232461276709,\ 0.920612879797882,\ -0.975523337883095,\
 -0.796900732164369,\ -0.750195466197509,\ -1.178589654949242,\
 10.226071500075174).
$$
The centered value of $d$ is approximately $-0.163026$. To see its significance, translate to $\int mw\,ds=0$. If the orbit had stellarator symmetry about any section, $m$ would then be odd and $w,S,q$ even. Taking the odd part of $S''=w(c-dm-gq/2)$ gives $dwm=0$. On this orbit $m$ varies. The nonzero centered coefficient distinguishes the return from a symmetric orbit with a displaced arclength origin.

The seven shooting residuals were the five intrinsic return conditions, $(\operatorname{tr}Q-1)/2=0$ and $v\cdot\operatorname{vee}(Q-Q^t)/2=0$. At a quarter turn the last expression is the signed axial drift. A 70-decimal Taylor evaluation with 448 steps of order 62, after correction with 320 steps of order 58, gave a maximum residual below $1.1\,10^{-46}$. Composing the one-period motion four times gave a position gap $2.5\,10^{-47}$ or less and a Frobenius frame error below $1.4\,10^{-47}$. The maximum sampled $|E-1|$ was below $8.2\,10^{-64}$ and the maximum $|\operatorname{Im}\hat P|$ at eighth-period samples was below $2.9\,10^{-63}$.

The unfitted $K$ values were $0.125875875326322$ at $0$, $-40.103099771869277$ at $3P/8$ and $7.577664983766301$ at $P/2$. They exclude a common $k$ by a wide margin. The full-precision data, convergence history and eighth-period samples are in [precision_b.json](runs/precision_b.json). [precision_b.py](precision_b.py) repeats the correction. This example gives an independent failure of the real moment even when constant energy, the first moment, intrinsic periodicity and spatial closure agree to high precision.

A further check used the original polynomial at 65 equally spaced points on the A half-period and 65 on the full B period. Reflection supplies the other A half. Direct differentiation of $I$ gave maximum absolute values below $8\,10^{-66}$ and $1.9\,10^{-64}$ respectively. With $f$ fitted at the A section and $f=0$ in B, the corresponding maxima of $|\operatorname{Im}\hat P|$ were below $4\,10^{-59}$ and $9\,10^{-57}$. The sampled real parts ranged from $0$ to $3.98109$ in A and from $-843.446$ to $2096.967$ in B. [Pointwise checks](runs/point_checks.jsonl).

The [two curves and their residual profiles](rejected_returns.pdf) show one invariant period in teal. A separate Frenet integration through all four A periods gave a $3.6\,10^{-11}$ position gap. At 8,192 samples of each full curve the smallest measured separation for circular arclength separation at least $0.65$ was $0.33486$ in A and $0.07819$ in B. The 4,096-sample values were $0.33487$ and $0.07821$. These support numerical embeddedness of the rejected examples. For arclength separations above $0.65+\Delta$, where $\Delta=L/8192$, replacing two points by their nearest samples costs at most $\Delta$ in chord length by unit speed. A certificate would also need validated sample errors and a curvature upper bound. For local arcs, projection on the midpoint tangent is strictly monotone whenever the arc length times maximum curvature is below $\pi$, by the arclength bound on turning of the tangent.

### Shooting coverage

For the exact starting family in A use $v>0$, $C>v$, $B=C-v$, $D=C^2-v^2$ and $\theta=2\sqrt D s$. The supplied constant-speed family, with its phase chosen at maximum $w$, has
$$
 w=B(C+v\cos\theta)/D,\quad x=w'/(2w),\quad y=C-B/w,
 \quad m=-x/B,\quad a=-B/2 .
$$
Here $R=v^2$, $S=2Cv^2-B/4+Cw/4$. Substitution in (5) without its $gq/2$ term gives $-9Cv^2/4+(2C^2+v^2/4)y$, and $q=(C^2+v^2-2Cy)/B^2$. Thus the shooting equations hold identically for
$$
 g=B^2(2C^2+v^2/4)/C,\qquad c=-9Cv^2/4+g(C^2+v^2)/(2B^2).
$$
This verifies a periodic starting branch for the reduced equations. The known constant-speed rigidity result excludes full solutions on the starting branch. Continuation allows $R$ to vary.

For A the multiple-shooting endpoints were matched in all six components internally and in $(m,x,A)$ at the final section. For B the initial section had $m=x=0$, with $m$ fixed by translation, and all five independent components were matched cyclically. The chart $p=v/\sqrt{1+|v|^2}$ at interior B nodes maintains $E=1$ and $w>0$. Each shot used RK4. A Gauss–Newton trust-region solve used finite differences of the individual flow maps. The tests below count a reduced return if the largest rescaled matching error on finer shots was below $10^{-6}$ (component scales in `shooting.py`). All accepted basic-survey returns also had discrete residual norm below $10^{-7}$. Each reported range is the largest minus the smallest sampled value along the orbit. For A the tested quantity is $\operatorname{Re}\hat P|_{f=0}/4$. For B it is $K$. The shooting code uses arclength Taylor jets through fourth order and the polynomial from the statement for A. For B, differentiating $T=uH-mA$ using (19) gives the sampling formula $K=-2u^2[xH+(bR+Ey)A/R]-m(c-dm-gq/2)-2cm+dq/2$, $H=2E^2-bS$.

| Campaign | Trials or continuation records | Accepted reduced returns | Smallest sampled range on an accepted return |
|---|---:|---:|---:|
| A, parameter continuation with retries | 484 | 427 | 0.257498 |
| A, helices, independent random polygons, perturbed starting family | 150 | 61 | 3.02577 |
| B, ovals parametrized by the energy law | 160 | 65 | 8.57952 |
| B, continuation in period from those ovals | 216 | 216 | 9.82057 |

Records can revisit the same orbit. The A grid used $v=0.12,0.22,0.38,0.65,1,1.5$ and $C-v=0.07,0.15,0.3,0.6,1.2$. Holding $y(0)$ and $h$ fixed, the control $a/(-B/2)$ ran in two directions from 1, to $-1.6$ and 7 where continuation succeeded. Accepted grid records spanned $-4.2\le a\le0.96$, $-0.076<g<23.02$, $0.699<h<10.664$. Of 50 starts per random A type, 0 helical starts, 17 independent polygons and 44 perturbations gave accepted returns. In B the accepted oval/continuation records had periods $0.289$ to $6.119$ and approximately $-1924<g<485$. Their $|d|$ values in the $m(0)=0$ gauge were below $1.9\,10^{-5}$. These starts mostly sampled nearly symmetric returns. An additional 180 B starts included 36 exact local helices with their linear $m$, and 108 starts forcing $g=0$. None of those 180 passed the refined return test. This last search gives particularly limited information about nonsymmetric periodic dynamics at $g=0$.

The simultaneous searches fitted the real quantity at all shooting nodes together with continuity, eliminating its additive constant by subtracting its node mean. There were 72 starts per case and three successive real-residual weights $0.015,0.12,1$. Bounds included $y(0)\ge0.12$ in A and $y(0)\ge0.16$ in B. On a denser mesh, the smallest final sampled ranges were respectively $0.13459$ and $0.03849$. These approximate fits also had nonzero matching errors. Another test imposed equality of the real quantity at four selected nodes in A or three in B, which uses up the projected shape-parameter count. In 110 starts per case, 21 A and 18 B fits had both discrete residual norm and refined normalized matching error below $10^{-6}$. Even on those fits, the smallest held-out sampled ranges were $0.73379$ and $0.90633$. All ranges in these comparisons use the stated similarity gauges. The minima apply to the sampled records.

### Spatial continuation

For the spatial constraints the Frenet frame and position were integrated with the six-state shooting system. Continuing in the six scaled shooting variables with a pseudo-arclength condition permits turns in $a$. From constant-speed anchors, the runs gave 91 records each at rotation fractions $1/5,1/4,2/7,1/3$, and one at $3/8$. A DOP853 reintegration supplied the held-out polynomial and section checks. For these five targets the smallest observed half-period ranges of $\operatorname{Re}\hat P|_{f=0}/4$ were respectively $1.2853,0.7903,0.6930,0.4061,0.4132$. In B, using the A chart with $a=0$ and $w(0)=1$, 66 attempts starting from symmetric reduced returns gave two distinct closed reduced examples, each found twice. The $1/5$ and $1/4$ examples had sampled **half**-period $K$ ranges $0.76649$ and $0.26158$. Thus drift and rationality can both be met in either case before testing the real law.

### Periodic loop fits, including stops

The regular shooting chart divides by $R$. I also fitted the equations on closed loops without that division. In the following, $P_s F$ is the unique mean-zero periodic primitive of $F-\langle F\rangle_s$. With parameter $t$ and $ds=v\,dt$, this can be computed by taking a Fourier primitive of $v(F-\langle F\rangle_s)$ and subtracting its arclength mean. Integrating the residuals reduces the highest derivative of the trial curves in the objective. Derivatives of the fitted curves are checked separately on a finer grid.

* **A, arclength Fourier series.** Set $t=\omega s$ and use $\log w=\sum W_j(\cos jt-1)$, $m=\sum M_j\sin jt$. This enforces intrinsic periodicity and both reversals, even at stops. Fit $E-\langle E\rangle_s-P_s(wam)$ and $S-\langle S\rangle_s-P_s^2(\Phi)$, where $\Phi$ is the shooting right-hand side for $A'$ and $c$ makes its mean zero. For the real equation use the identity following (21) in X59. Set $V=am$, $F=3V^2+3a^2q/2+3au^2(S+2Ey)$, $B_0=u^2(H-2yS)$ and write X59's $\mathcal B=B_0'+B_1$ by the product rule. Then $f=2\langle F\rangle_s$ and the third residual is $B_0-\langle B_0\rangle_s+P_s B_1-P_s^2 F$. Differentiating recovers the real equation when the first two hold. The 72 starts were equally divided among the supplied geodesic oscillation, the constant-speed family and random coefficients. At orders 5, 10 and 16 the lower modes initialize the next solve. A signed lower bound of 0.075 on a designated height harmonic keeps a finite modulation. Across the 72 final trials the smallest $\max(\|I'\|_\infty,\|\operatorname{Re}\hat P\|_\infty,\|\operatorname{Im}\hat P\|_\infty)$ on 384 check nodes was 2.1400. Some small integrated residuals were poor approximations to the differentiated equations.
* **B, exact-energy traversal.** For a regular trial loop choose $ds/dt=\sqrt{m_t^2+u_t^2}/(2u\sqrt{1-1/(4u)})$, with $E=1$. In the first chart $u=u_{\min}\exp(\alpha(1+\cos t))$ and $m$ is a general real Fourier series up to translation. The second chart has **two exact stops**, $u=(1+Qe^{\beta\cos t}\cos^2t)/4$ and $m_t=\cos t\,n(t)$ with zero mean. Cancel the common $|\cos t|$ in $ds/dt$. With $\beta=0$, $r=(1+Q)/4$, the baseline $m=\sin t\sqrt{Q(r+u)/4}$ satisfies $m^2+u^2=r^2$ and starts the solver on the supplied geodesic family. Fourier perturbations of $n$ allow different paths through the two stops. Trials used the globally smooth $H=2E^2+w^2/16-|p'+2iyp|^2$.
* Translate to $\langle mw\rangle_s=0$, set $\rho^2=\langle qw\rangle_s/\langle w\rangle_s$, $X=mw$, $Y=(q-\rho^2)w/2$. Put $F_1=-dX-gY$, $F_2=-dY+g\rho^2X$ and $A_*=P_sF_1$. Both moment equations are equivalent to vanishing of the centered parts of $S-P_s A_*$ and $uH-mA_*-P_s F_2$. Indeed $F_1,F_2$ have mean zero and a periodic derivative has mean zero, so the first equality gives $S'=A_*$. Differentiation of the second then gives $T'=F_2$. Both residuals are affine in $(d,g)$, fitted by linear least squares at each shape. There were 48 starts per chart, equally divided among both constants free, $g=0$, and $d=0$ **in the centered gauge**. Modes 4, 8 and 14 were followed by a 512-node check. On the regular and two-stop charts respectively, the smallest final combined integrated norms were 0.21532 and 0.012181. These are $L^2(ds/L)$ norms combining the two residuals with the second divided by $\rho$. The smallest corresponding maxima of the two *differentiated* moment errors, over all final fits, were 15.019 and 7.7470.
* **B, signed-speed check.** With $E=1$, let $w=4\operatorname{sech}^2 z$ and $p=\tanh z\,e^{i\phi}$. The identities $w'=2xw$ and $m'=2uy$ follow from $z'=-\cos\phi$ and $m'=\sinh(2z)\sin\phi/4$. Thus a signed $z$ can pass smoothly through zero. With $t=2\pi s/L$, take $\phi=kt+$ a periodic Fourier series. For half-integer $k$, construct the antiperiodic $z$ by taking the mean-zero primitive on the double cover. For integer $k$, allow a height offset. The discarded mean derivatives of $z,m$ are explicit compatibility residuals. This tests more winding types and, on the double cover, an odd number of stops. There were 12 starts per $|k|=0,1/2,1,3/2,2,5/2$, continued through 4, 8 and 14 modes. The smallest combined final norm including the mean constraints and modulation bounds was 0.04040 on the denser grid. No such fit solved the full moments.

### Branch switching and additional tests

For B with $g\ne0$ use $d=0$ and the transverse section $m=0$ when $y\ne0$. Its coordinates split into $(y,S)$ fixed by reversal and $(x,A)$ negated by reversal. Let $B$ be the derivative of a half-return on the section and $D=\operatorname{diag}(1,1,-1,-1)$. Reversal gives the full derivative $D B^{-1}D B$. For an even perturbation to have multiplier $-1$, $B$ must send it into the odd plane. For an odd perturbation to have multiplier $+1$, $B$ must send it into the odd plane. Both statements follow by multiplying the eigenvalue equation by $BD$. Thus singularity of the even-to-even or odd-to-even block, respectively, gives a place to try a doubled or asymmetric branch. A sign change in a sampled determinant is only a starting guess.

* From 87 symmetric seeds, the scans in initial torsion and half-period recorded 8,390 half maps. No direct switch at the 15 initial odd-block sign changes yielded a refined asymmetric return. Of 64 attempts at even-block sign changes, 56 yielded doubled branches passing the return test. Continuation prescribed a nonzero difference in $y$ or $S$ between the ends of a doubled half-period to avoid landing back on the repeated seed. There were 324 accepted records, all with sampled $\max |K|\ge0.49388$. Here $K=0$ at a symmetry section.
* On the doubled branches, the odd-block search transported variational matrices shot by shot. From 17 sign-change brackets, 16 gave accepted asymmetric records, 60 records in all. The smallest sampled $K$ range among them was 21.755. The largest observed $|d_{\rm centered}|/\sqrt{d_{\rm centered}^2+g^2\rho^2}$ was 0.13904. These orbits supplied 16 further simultaneous real-equation fits and 32 three-point tests. No fit passed the dense full-equation check. Rotating the centered forcing and continuing $g$ toward zero also failed to produce a pure-$d$ return.
* For spatial shooting on these asymmetric seeds, each multiple-shooting arc supplied an $SE(3)$ transfer matrix. Multiplication gives $(Q,v)$ for the period. The two residuals were $(\operatorname{tr}Q-1)/2-\cos(2\pi j/n)$ and $v\cdot\operatorname{vee}(Q-Q^t)/(2P)$. At these targets $0<j/n<1/2$. Three nearby rationals per seed gave 48 attempts, with intermediate target values used in Newton continuation. Seven final records passed the refined tests, several returning to near symmetry. The nonsymmetric quarter-turn result above was corrected separately with the original Frenet flow.
* **Forced stops in A.** If $a\ne0$ and $p=0$, then $E'=0$ gives $m=0$, and differentiation gives $|p'|^2+wx'/4=0$ since $m'=w'=0$. At a symmetry section $y'=0$, so $x'=0$ or $-w/4$. A second arclength Fourier search imposed these jets exactly at one or both sections. For a pair of interior stops at $\pm\alpha$, it enforced $w_t=m=m_t=0$ there and included the quadratic jet relation in the objective. There were 24 starts of each kind, with truncations 5, 9 and 15, $|a|\ge0.012$, and a height contrast or horizontal harmonic held fixed. The smallest sampled maximum of $|I'|,|\operatorname{Re}\hat P|,|\operatorname{Im}\hat P|$ in the three final sets was respectively 6.193, 0.7206 and 0.1138.
* **Spatially closed trial shapes.** Independently, set $\gamma(t)=(r(t)\cos(jt/n),r(t)\sin(jt/n),Z(t))$, with $\log r$ and $Z$ periodic Fourier series. This guarantees spatial closure after $n$ parameter periods. A used cosine and sine series respectively. B allowed both parities. Compute curvature and torsion by $\kappa=|\dot\gamma\times\ddot\gamma|/|\dot\gamma|^3$, $\tau=\det(\dot\gamma,\ddot\gamma,\dddot\gamma)/|\dot\gamma\times\ddot\gamma|^2$ and $ds=|\dot\gamma|dt$. The objective used $\langle 2u\tau\rangle_s$ to enforce periodic $m$, plus the three integrated equations above. There were 32 starts per case, four each at $1/2,1/3,1/4,2/5,2/7,3/7,3/8,4/9$. Orders 3, 6 and 10 were used with a nonzero height harmonic fixed. On 384 check points the smallest maximum of the four unweighted residual norms was 0.6980 in A and 0.1663 in B. The B moment residual involving $uH$ is divided by $\rho$ as above.
* **Identity monodromy.** Taking $j=n=1$ in the spatial parametrization returns position and frame after one full parameter circuit. There were 12 additional starts in each case, four at each target $0.15,0.30,0.60$ for the arclength standard deviation of $\log w$. The objective also penalized root-mean-square torsion below $0.08$ to distinguish three-dimensional modulation from an inclined circle. With 10 modes and 384 check points, the smallest maximum of the four raw residual norms was $0.01593$ in A and $0.03879$ in B. Even the smallest sampled $\|E'-wam\|_\infty$ exceeded $0.0673$ and $0.1785$, respectively. The one-circuit closed trial curves therefore failed the intrinsic equations.
* **Local and pure-$d$ checks.** At $x=m=0,w=1$, use $S=y(2y^2+1/4-x')$. Successive Taylor coefficients of the unused real law can be evaluated by scalar series recurrences on the shooting ODE. There were 180 finite-jet Newton starts each for A (five even coefficients), symmetric B (four odd coefficients), B at $g=0$ (five successive coefficients) and general B (six). The sampling enforced $|x'|\ge0.025$ and a specified active forcing of magnitude at least 0.014. None met a $10^{-8}$ maximum coefficient tolerance in the unscaled arclength variable. The optimizer sometimes made coefficients in a rescaled short time very small. This was a poor proxy for accuracy over a period. There were also 72 pure-$d$ exact-energy shape fits to the first B moment alone, 36 on each of the regular and two-stop charts, with $d$ fixed in 48 of the 72 runs. None furnished a full solution. The resulting shapes supplied another 128 regular period-map shots, opening the stops first when needed. Eight additional seeds had normalized periods of 80.60 to 586.41, outside the initial period bounds. Sparse multiple shooting with up to 294 nodes tested those eight with two choices of fixed parameter. None passed the return test.

### Direct shooting from an ordinary B cusp

The shape fits also have a dynamical cross-check at a single stop. Take $E=1$, translate the stop to $m=0$ and put $s=0$ there. Write $H_0$ for X59's nonzero jet parameter $h$ at a stop and $\Phi_0=S''(0)\ne0$. Then $w(0)=4$, $c=\Phi_0/4+g/32$ and $k=H_0\Phi_0/8+d/32$ by (10) and the stop formula. On either side let $p=s(X+iY)$, $S=sQ$ and $\beta=(Q-wY/2)/(X^2+Y^2)$. The singular variables satisfy
$$
 s(X+iY)'=-(X+iY)+i\beta(X+iY)-2is^2Y(X+iY)-w/4,
 \qquad sQ'=A-Q .
$$
The other equations are $w'=2sXw$, $m'=2sY/w$, $A'=w(c-dm-gq/2)$. These follow directly from the regular shooting equations by substitution. The initial values are
$$
 X_0+iY_0=-(H_0^2+iH_0)/(1+H_0^2),\qquad Q_0=A_0=Y_0.
$$
The last equality follows from $S'=\operatorname{Im}(\bar p p'')+(E+R)y'+(E+R)'y$ at rest.

For clarity, the formal Taylor coefficients used for the launch are uniquely computable. At order $n\ge1$ use lower orders to obtain $w_n,m_n,A_n$ by integration and $Q_n=A_n/(n+1)$. The remaining linear system for $(X_n,Y_n)$ has matrix $(n+1)1-J$, where $J$ is the derivative of $i\beta(X+iY)$ with respect to $(X,Y)$ at the stop. At fixed $w_0,Q_0$ one has $\beta_0=1/H_0$ and $\nabla\beta=(2/H_0,-2)$. Thus $J$ is $1/H_0$ times the quarter-turn matrix plus the outer product $(-Y_0,X_0)^t\nabla\beta$. Its trace is 2, and its determinant is $1/H_0^2$ since $\nabla\beta\cdot(X_0,Y_0)=0$. The determinant of the coefficient system is $n^2-1+1/H_0^2>0$. This gives a division-free-in-$p$ launch through order 16. The numerical test does not require an existence theorem for arbitrary choices of stop data.

Launch at opposite small arclengths, then integrate the regular system until specified minima of $w$ ($x=0$). Agreement of $m,y,S,A$ gives agreement of $w$ by energy and joins the arcs by uniqueness at a regular minimum. The free flight times determine the period. The runs used the first minimum on one side and either the first or second on the other. The maximum time to locate each event was 11. Search variables were $H_0,\Phi_0,d,g$, including a pure-$d$ subset. Sampling, event cutoffs and Newton bounds are in [cusp_b.py](cusp_b.py). This search covers a loop whose other portions stay regular.

Of 2,600 single-cusp starts, 1,851 reached both eligible minima. The Newton search used 160, balanced between pure $d$ and mixed forcing and between the two event patterns. None passed both $10^{-7}$ in fitted norm and $10^{-6}$ in refined scaled gap. The smallest refined gap was $0.0039094$.

A second calculation placed a cusp at $m=M\ne0$ in the symmetric $d=0$ gauge. The translated launch uses $d_{\rm local}=gM$ and $c_{\rm global}=\Phi_0/4+g/32+gM^2/2$. The two endpoints of the arc through the cusp must satisfy $m=A=0$ at regular minima of $w$. Reflection gives a projected periodic loop with two cusps. On a full symmetric solution $K$ is odd in the symmetry section and constant, hence $k=0$. At the cusp this requires
$$
k=H_0\Phi_0/8-2c_{\rm global}M-M\Phi_0/4=0.
$$
Of 2,200 sampled starts, 1,532 reached eligible endpoint pairs. From 120 selected seeds the unconstrained solve gave two distinct projected hits after successive grid refinement. The final independent absolute section gaps were $1.42\,10^{-7}$ and $2.09\,10^{-7}$. Their cusp values of $k$ were $+2.03110$ and $-2.74230$. Both disagree with the symmetry sections. Enforcing $k=0$ at initialization and throughout the solve left 85 starts inside the orientation bounds. Their smallest refined scaled section gap was $0.015876$. [Cusp-pair refinement](runs/cusp_refine.jsonl).

There is also a necessary **local condition at every B cusp** which narrows the data for future searches. With $E=1$, the cusp translated to $m=0$, and $h=H_0$, it is
$$
\Phi_0^2(1+h^2)^2(1+4h^2)=6h^4.
$$
To derive it, use the recurrence above through $n=2$. The product $bS=\beta Q$ is smooth through the cusp. Form $H=2-\beta Q$, $T=uH-mA$ and $K=uT'-2cm+dq/2$. Direct substitution of the coefficients of $1,s,s^2$ gives
$$
K(0)=\frac{4\Phi_0 h+d}{32},\qquad
K'(0)=\frac{6h^4-\Phi_0^2(1+h^2)^2(1+4h^2)}
                  {8(1+h^2)(1+3h^2)} .
$$
Constancy of $K$ gives the condition. The printed complex polynomial at the cusp independently gives exactly $8K'(0)$, since the coefficient of the fourth derivative of $p$ vanishes there. [The symbolic substitution](cusp_jet_check.py) verifies both equalities in rational arithmetic.

Let $K_j=K^{(j)}(0)/j!$. The numerical evidence for a local obstruction goes beyond $K_1$. Using the two signs of $\Phi_0$ given by the exact condition, 360 Newton fits varied $h,d,g$ with $0.09\le |h|\le 8$. The 90 pure-$d$ fits all matched $K_2,K_3$ to $10^{-8}$ and led to $|h|\simeq0.12896843$. All had $|K_4|>2.50\,10^{-4}$. The 90 general fits to $K_2,K_3,K_4$ and 180 fits also including $K_5$ all missed the $10^{-8}$ coefficient tolerance.

The first three conditions actually leave a one-parameter problem, with two choices of sign for $\Phi_0$. Evaluating the same recurrence through $n=4$ gives that $(K_2,K_3)$ is affine in $(d,g)$ with
$$
\det\frac{\partial(K_2,K_3)}{\partial(d,g)}
=\frac{\Phi_0 h^2(240h^4+57h^2+5)}
       {1536(8h^2+1)(15h^2+1)}.
$$
The symbolic check above computes the four entries, verifies that they are independent of $d,g$, and verifies the displayed determinant. Since $h\Phi_0\ne0$, there is exactly one forcing pair fitting these two coefficients for each admissible $(h,\Phi_0)$.

For a better-conditioned continuation, fix $h$ and fit just $K_2,K_3$ by Newton in $(d,g)$. At 301 logarithmically spaced $|h|$ between $0.015$ and $40$, and all four sign pairs for $(h,\Phi_0)$, the fits had relative residual below $2.3\,10^{-14}$. At **all 1,204 points**, the withheld coefficient had sign
$$
\operatorname{sgn} K_4=-\operatorname{sgn}(h\Phi_0).
$$
Its smallest sampled magnitude was $6.16\,10^{-7}$. Rechecking positive $h,\Phi_0$ with 85-decimal arithmetic, the independent smooth formula $H=2+w^2/16-|p'+2iyp|^2$ and 41 logarithmic samples $10^{-4}\le h\le10^4$ gave $K_4<0$ throughout. For example, $h=1$, $\Phi_0=\sqrt{3/10}$ gave $d=-1.752893549101798$, $g=12.583109615797492$ and $K_4=-0.290380010718666$. The fourth coefficient tends numerically toward zero for small $h$, reaching $-1.84\,10^{-13}$ at $h=10^{-4}$. These samples suggest a sign obstruction to *any* full B cusp, independently of spatial closure. They do not establish the sign between samples or beyond the tested range. [Continuation code](cusp_continue.py) and [multiprecision results](runs/cusp_precision.jsonl).

## Reproduction

From this directory the following builds the C evaluators, checks the original polynomial against independent Taylor arithmetic, reintegrates both reported returns, checks the energy-law charts, and prints the search counts from the saved records.

```sh
taskset -c 8-15 ~/Code/lanes/.venv/bin/python reproduce.py check
```

To rerun the complete deterministic search, including random starts with their original seeds, high-precision corrections, cusp checks and the figure, use

```sh
taskset -c 8-15 ~/Code/lanes/.venv/bin/python reproduce.py all
```

The `precision` argument repeats the high-precision orbit and cusp calculations, geometry checks, figure and summary. The `all` run rewrites the campaign files under `runs/`. The driver uses individual CPU affinities and one BLAS thread per worker. It uses the supplied virtual environment for the mathematics and system Python with Matplotlib for the PDF.

A replay in a separate working directory reproduced all 106 JSON data files byte for byte, covering 16,128 records including continuation points and repeat visits. The [check output](runs/check.txt) records the residual tests. The command below verifies the saved data or a rerun on this workstation.

```sh
sha256sum --quiet -c runs/records.sha256
```

| Files | Role |
|---|---|
| `flow.c`, `make_poly.py`, `shooting.py` | Regular vector field, printed-polynomial evaluator, arclength jets, shooting coordinates and matching Jacobian |
| `survey.py`, `targeted.py`, `filters.py` | Basic grids, randomized shooting, all-node real fits and held-out point tests |
| `spatial.c`, `closure.py`, `bclosure.py`, `general_closure.py` | Frenet transfers and spatial return continuation |
| `geometry_a.py`, `stops_a.py`, `geometry_b.py`, `polar_b.py`, `closed_shapes.py`, `identity_shapes.py` | Independent spectral fits, forced stops, signed energy lifts and intrinsically closed spatial parametrizations |
| `bifurcation.py`, `switch.py`, `doubles.py`, `asym.py` | Half-map tests, doubled returns and general phase-section shooting |
| `asym_search.py`, `angle_search.py`, `pure_d.py`, `geoshot.py`, `long_b.py` | Centered-force continuation and investigations of $g=0$ |
| `local.c`, `local_search.py`, `cusp.c`, `cusp_b.py`, `cusp_pair.py`, `cusp_refine.py` | Finite local Taylor compatibility tests and ordinary B cusp boundary shots |
| `cusp_jet_check.py`, `cusp_local.py`, `cusp_continue.py`, `cusp_precision.py` | Exact cusp restriction, finite Taylor fits, coefficient continuation and 85-decimal checks |
| `precision.py`, `precision_b.py`, `point_checks.py`, `spatial_check.py`, `profiles.py`, `plot_profiles.py` | Independent correction, repeated-period reconstruction and figure |
| `check_search.py`, `summarize.py`, `runs/` | Checks, numerical summaries and machine-readable records |

The shooting component scales, bounds, step counts, Fourier resolutions, random seeds and continuation stops are in these scripts. Failing Newton steps and repeated points remain in the records. All conclusions about residual sizes and ranks are numerical unless an identity was derived above.

## What remains open

The search resolves a dimension-count ambiguity. Periodicity and screw closure both occur on the projected equations. Adding the real equation requires equality of a function at every point, and the measured failures persist under refinement. Nothing in the count forces that equality on an exceptional orbit. Whether any exceptional full orbit exists remains open in both cases. No branch of full solutions emerged for classification or continuation toward a circle.

Coverage is weakest for general $g=0$, $d\ne0$ in B and for trajectories near chart singularities. The forced-stop fits explore specified patterns, while the regular return maps require $R>0$. Large forcing, very long periods, further period doublings, other stop patterns and identity monodromy have not been exhausted. A small fitted residual on a short arc or at a coarse set of nodes was insufficient for acceptance.

The most specific conjecture from the search is the sign of $K_4$ once the first three cusp coefficients vanish. A proof of this sign for every nonzero $h$ and both admissible $\Phi_0$ would exclude stops throughout B. I did not establish that sign. A separate numerical direction would use several cusp centers whose positions are independent of any symmetry and join their outgoing and incoming branches pairwise. The horizontal positions and times of the stops would be variables, with a single common value of $k$ and both moment equations imposed on every intervening arc. For regular curves, another direction is interval Newton on compact boxes of symmetry-section data with several held-out real equations, starting with the quarter-turn branches above. That could turn a finite numerical rejection into an exclusion on an actual parameter neighborhood. I did not carry out either validation.
