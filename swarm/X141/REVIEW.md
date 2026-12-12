# Referee report on X141

12 Dec 2026. Reviewed the submission through `69bb6f1`. This is a repository lane with its own brief. No dictionary translation is needed.

## Important

**ACCEPTED for Question 2 of [OPEN_QUESTIONS.md](../../OPEN_QUESTIONS.md) as written.** The field itself breaks every continuous Euclidean symmetry. The chosen torus is an interior regular leaf of a smooth filled vacuum. The QA is resonant, with $(M,N)=(1,0)$ and $\iota=0$. Record both the positive angular result and the failure of finite $C$ on that very leaf. The equivalence shorthand in [PROBLEM_STATEMENT.md](../../PROBLEM_STATEMENT.md) needs a resonance qualification when applied to a single torus. I found no accepted graph fact overturned by X141.

**ACCEPTED also for isolation** in the thin examples of §9, allowing the enlargement to depend on the example. This leaves Questions 2.a and 2.b in general open.

I propose a separate [extension to Question 3.a](review/parameters.md), **CLAIM**, for a fresh referee. Its extra normalization is unnecessary for either verdict above.

## Verdicts

I read [proof.md](proof.md) and [elliptic.md](elliptic.md) in full. The checks below rederive the decisive steps starting with the physical boundary problem. The numerical results play no role in these proof grades.

| Item | Grade | Scope and evidence |
|---|---|---|
| 1. Shape equation, fixed modes and seed | ACCEPTED | `proof.md` 15–150. For each fixed $0<a<1$ and $n=2,4,\ldots$, even meridional parity, the reference trace map has a one-dimensional real kernel and a right inverse gaining one meridional derivative on sufficiently small strips. Includes a zero forward coefficient. The shape derivative at nearby aligned charts is (3)–(4). |
| 2. Interior estimates | ACCEPTED | `elliptic.md` 5–125. Near the reference in the stated $K=20$ strip norm, the Neumann traces have the Taylor bounds and the Dirichlet-to-Neumann remainder has (E1) at the same width. Orthogonality gives (E4). |
| 3. Moving right inverse | ACCEPTED | `proof.md` 152–286. Under (2), (6), the three symmetries and the smallness at 93–99, (7) holds for all data of the indicated parity. Uniform in $W\le w\le2W$ for fixed $a,W$. The choice may vary with $w,k$. |
| 4. Nonlinear existence | ACCEPTED | `proof.md` 288–389. For every fixed $0<a<1$ and all sufficiently small nonzero real $\epsilon$, the mode-two seed gives a real analytic spatial boundary, exact $G=0$ there, nonconstant strength and the stated first variation on an interior core. No explicit threshold or analytic dependence on $\epsilon$ asserted. |
| 5. Physical realization | ACCEPTED | `proof.md` 391–418. No nonzero local Killing field of $B$. Harmonic extension, nonvanishing field, smooth nested filling around a closed line, identity return, interior resonant angular QA, failure of both finite two-term and transverse strength-preserving conditions. Constant pressure. |
| 6. Isolation | ACCEPTED | `proof.md` 420–448. For every sufficiently small fixed $a>0$, then sufficiently small nonzero $\epsilon$, the §9 choice and a sufficiently small enlargement give exactly one possible QS torus, even across choices of flux labels. |
| 7. Frozen numerical solve | CLAIM, numerical, reproduced | `result.md` 21–41, `branch.py`, `branch.txt`. Float64 samples at $a=0.2$, seeds $0.004$ and $0.02$, including deterioration in the latter run. An exact statement at a given printed amplitude would need a validated solve with a specified normalization and error bounds. |
| 8. Preliminary conditioning test | CLAIM, numerical, reproduced | `brief/oblique_svd.py` and `.txt`. Selected frequencies and truncations only. A singular-value asymptotic in physical arclength norms would need operator and truncation estimates beyond that experiment. |

For 1–6 I find no missing proof step under the stated hypotheses. The preliminary thin-coordinate plan in `NOTES.md` 6–8 was superseded at line 10. I use the Möbius coordinate of the submitted proof throughout.

## Independent checks

### 1. Derivative and reference problem

Take any fixed, single-valued smooth ambient test function $v$. Differentiate $\int_\Omega B\cdot\nabla v=0$ under normal speed $\rho$. Fixed period makes the Eulerian perturbation an exact gradient. Thus
\[
 \int_\Omega \nabla h\cdot\nabla v
 =-\int_{\partial\Omega}\rho B\cdot\nabla_S v
 =\int_{\partial\Omega}v\,\operatorname{div}_S(\rho B).
\]
This gives the sign in (3) independently of normal differentiation. In the aligned chart it says $\partial_t(J\beta\rho)=J\Lambda_X h$. Oddness gives zero mean for each $s$ and fixes the potential constant by symmetry. The chosen primitive yields an admissible even displacement. For the second equation start from $G=2\nabla^2\chi(B,B)$. Keeping the point fixed gives
\[
 \delta G=2\nabla^2 h(B,B)+4\nabla h\cdot\nabla_B B
 =2\beta^2(h_{tt}+X_{tt}\cdot\nabla h)+4\beta\beta_t h_t .
\]
Adding $\rho\partial_\nu G$ and resolving $\nabla h$ in the orthogonal frame gives every term of (4). At the reference $X_{tt}=-R e_R$, $L=aR/d$, so $D_0=-d e^{-i\alpha}$ and $\delta G=2R^{-4}(h_{tt}-Rh_R)$. The inward and outward signs matter below.

For $u=\sqrt R\,h_n$, substitution in the cylindrical Laplacian gives $R^2\Delta_{R,z}u=(n^2-1/4)u$. The Cayley disk has $dq/dr=a/d$ at 1 and $(\cos\alpha,\sin\alpha)=(\cos s-a,d\sin s)/(1-a\cos s)$. Resolving $R\partial_R$ yields (8), including $P=n^2-1/2$. The disk energy minimum at trace 1 strictly increases with $m$ by testing the higher minimizer at the lower index. Testing $r^m$ and dropping the potential bound $y_m'(1)-m$ between 0 and $\|V_0\|_\infty/(2m+2)$.

Expanding $\sin s\sin(ms)$ gives the **plus** $d^2m/a$ in $2B_m$. At $m=0$ both off-diagonals go to row 1. If $B_j=0$, all earlier columns have negative off-diagonals and full sum $(1-a)(P+\kappa_m)>0$. Dropping the bottom off-block entry only improves strict column dominance. Exactly one free coefficient remains also in this case. The limiting homogeneous recurrence divided by $dm/(2a)$ has polynomial $(1+d)z^2-2az+1-d$. The defective double root $b$ causes no loss since $b e^{3W}<1$. A scaled Jordan basis gives a strict contraction on the tail after weighting, with square-summable forcing because $B_{m+1}$ grows linearly. This proves the asserted strip gain. The harmonic filling of the kernel has nonzero Neumann data by energy uniqueness at nonzero $n$.

I checked [Plunk and Helander, equations (31) and (34), §§3.2.2–4](https://arxiv.org/pdf/1801.02990#page=6). Substitution of $P_1=Rh_n$ gives the same homogeneous PDE and trace equation. Their higher-order discussion concerns formal solvability. [Appendix F](https://arxiv.org/pdf/1801.02990#page=16) imposes the first-order constraint throughout the volume, which is stronger than the one trace here. The recurrence and convergence here require no appeal to an index theorem or formal continuation. The physical formulation agrees with [S5](../../rounds/R21/strategy/strategy.tex) 669–697 and 771–779.

### 2. Uniform elliptic estimates

The disk rotation can be complexified even at the center. In the rational formula use $r e^{\pm i s}$ as the two Cartesian linear combinations and multiply them by $e^{\pm i\gamma_1}$. The cutoff kills all deformations near the center. The full shifted chart differential stays close to the corresponding real shifted differential uniformly by compactness and the $K$ bound. Using bilinear products and the continued volume density leaves a uniformly positive Hermitian part in the divergence form. At the boundary $Y_r=H_0\nu_X$ exactly. The normal in the extension and one chart derivative cost two derivatives in total. The remaining 18 cover the ten differentiations of the weak problem, including recovery of normal derivatives by division by $A^{rr}$. The zero-mean constraint is invariant under real rotations and time translations. Perturbing the coefficients gives the convergent inverse series on $H^{11}$ with divergence data in $H^{10}$. Three physical derivatives of the potential and four further derivatives of the trace fit inside the Sobolev bound. This also gives differentiability of the pulled-back $G$ into $C^1$ on the closed solid.

For (E1), write $H=H_0$, $J=\sqrt{\det g_S}$, $p=p_\xi$, $y=1-r$. The boundary coefficients in the collar are $A^{yy}=J/H$, $A^{yi}=0$, $A^{ij}=JH g_S^{ij}$. Thus for phase $i x\cdot\xi-yHp$ both the leading cancellation $(J/H)(Hp)^2-JH p^2=0$ and the exterior conormal $Jp$ hold for shifted data. The residual amplitude is bounded by a constant times
$(1+|\xi|+y|\xi|^2)e^{-c y|\xi|}$
after decreasing $c$, including four tangential amplitude derivatives. This uses the cancellation differentiated as an identity at $y=0$. The cutoff handles $\xi=0$. A shift $\ell$ of the output Fourier index then costs $O(\langle\ell\rangle^{-4+1/2})$ after moving the half-derivative weight. This is summable in two variables. For each shift both terms of (E3) reduce to integrating $\langle\xi\rangle e^{-2c y\langle\xi\rangle}$ in $y$ on the collar.

For adjoint boundary data $g$, correct the conjugate-coefficient lifting by a zero-trace solution. Its $H^1$ norm costs $C\|g\|_2$ since the residual is bounded in $L_y^2 H_x^{-1/2}\subset H^{-1}$ on the collar. Testing with the resulting adjoint solution kills the zero-trace difference of the primal solution and lifting. The remaining pairing for $J(\Lambda_X-P_X)$ is minus the volume residual paired with that adjoint solution. This verifies the sign and the order-zero bound, with division by $J$ harmless. Holomorphic dependence uses the primal weak form with fixed test extensions, so conjugation in the adjoint estimate creates no antiholomorphic parameter dependence. Cauchy's estimate on a uniform complex chart ball gives the Lipschitz bound. For polynomial data each output Fourier coefficient at real translations has the corresponding phase. Uniqueness continues that identity to complex translations, and the four edge norms and density give (E1) without shrinking. In an orthogonal chart rationalizing $p-|m|/L$ gives exactly the symbol in (E4), with denominator bounded below by $c(|m|+|n|)$ away from the origin. The same summable-shift argument applies to it and its length variation.

### 3. High modes and coupling

On the lower meridian edge each backward Fourier displacement $j$ carries $(-e^{-w})^j$ in the signed coefficients. Substitution in $-kd(z-b)/(1-bz)$ gives $P(S)$ of §4. The constant mode from $j=m$ has the full cosine coefficient. The omitted $j=m+l$, $l>0$, have square-summable matrix bound $C m(b e^{-w})^m(b e^w)^l$. Clearing $1+brS$ gives the stated $p_{m+1},-q_m$ including the index shift on the $M$ term.

For a separate check of (11) put $x_m=|p_m|-|q_m|$ and $\Delta u_m=u_{m+1}-u_m$. Completing absolute-value squares with $u_{-1}=0$ gives exactly
\[
 \|T^*u\|^2=
 \sum_{m\ge0}|p_m q_m|\,|u_m-\operatorname{sgn}(p_m q_m)u_{m-1}|^2+
 \sum_{m\ge0}\big[x_m^2+\Delta(|p|x)_m\big]|u_m|^2 .
\]
In $|m-\mu|\le c_1\lambda$ the difference term is
$D_*(r+b)p_{m+1}+rD_* x_m$.
At the crossing $p=q=r(1-b^2)\lambda/(r+b)>0$. Choosing $c_1$ small gives a **positive** lower bound $c\lambda$ for that term. Outside, $|x_m|=\min(|p_m-q_m|,|p_m+q_m|)\ge c(m+\lambda)$ because $r>b$, and the difference costs at most $C(m+\lambda+1)$. This proves (12) for finite tests. Riesz representation on their image closure gives a linear solution of each row, including row zero. At fixed $n$ the recurrence for $m v_m$ contracts eventually with limiting multiplier $-b/r$, so finite truncation in the graph norm is valid.

For $T$ the analogous diagonal at $m\ge1$ differs from $x_m^2$ by at most $C(m+\lambda+1)$. At zero it is $q_0^2-|p_1q_0|=(1-rb)\lambda^2+O(\lambda)$. Since $|x_m|\ge c|m-\mu|$ everywhere, completing the square gives (13). Combining with (12) controls $(M-\mu)v$. The identity for $P(S)-P(1)$ then controls $(I-S)Mv$, with all constants uniform on the specified compact ranges.

The coupled estimate needs this last difference. On $s=x-iw$, $D-kD_0$ vanishes at $x=\pi$ for every complex $t$ in the strip. Its first derivative bound permits division in absolute value by $|1+e^{-ix}|$. Multiplying the positive-frequency derivative by this factor before taking the norm yields $[m v_m-(m+1)v_{m+1}]/2$ up to sign and toroidal weights, including the $m=0$ output. Negative modes on this edge cost at most $\sup_{m>0}m e^{-2Wm}$. Even output gives the other edge. Thus no estimate of $Mv$ by itself uniform in $n$ was used.

In (3) move the time primitive past $J/L$ by the product rule, retaining the zero-mode subtraction. This costs one coefficient derivative and $m/n\le C n+|m-\mu|/n$. For (E4) on high inputs, $n^2/(m+n)$ is bounded at $m\ge\mu/2$ and bounded by $C|m-\mu|/n$ below. Thus the remainder costs $O(N^{-1})$ relative to (10), and $U h_t,V\rho$ cost $O(\eta)$. On low inputs the full difference estimate at the end of `elliptic.md` applies. These are input splits with **no discarded outputs**. Taking $N$ large before reducing $\eta$ makes the Neumann series valid. Truncate in $n$ first for density. All identities with separate unbounded edge derivatives hold on smaller strips.

### 4. Width and convergence

After $P_Z(s,T)=p(t)$ is solved, $\|Y-X\|_\infty=O(l)$ on width $w-\delta/4$. Orthogonality of the old chart gives $f=O(l/\delta)$ after the next margin. The complex ODE for $S$ has bounded path lengths and Lipschitz cost $O(l/\delta^2)$ inside the spare margin, so the Picard ball fits. Oddness and half-period give $f(s,\pi-t)=-f(s,t)$, hence the real return $S(s,\pi)=s$ and the periodic holomorphic extension. This verifies that alignment introduces no return-map defect. The aligned difference is $O(l/\delta)$ in sup. Two derivatives for $D$ and $K$ further Cauchy derivatives cost at most $O(l\delta^{-K-3})$ with the margins used.

Put $M_0=\mathcal M_w$. Moving only the evaluation point from $s_w$ to $s_{w'}$ costs $C\delta M_0$ through $K-1$ time derivatives by integrating $\partial_s(D-kD_0)$, including $(1-k)\partial_s D_0$. The normalized square-root integral and inversion therefore give $q-\mathrm{id}$ of order $\delta M_0+l\delta^{-K-5}$ through $K$ derivatives. The $q''X_t$ part of the new acceleration pairs to zero with both normal and meridional tangent. Consequently $\partial_s D$ transforms by composition and $q'^2$, costing at most $K$ derivatives of $q$. Products with lower-order terms of the chain rule cost the size of $q-\mathrm{id}$ and the top term has factor $1+O(\|q'-1\|)$. This proves both bounds of (17), the difference bound using the one spare derivative. No fixed fraction of width is lost merely by restoring the normalization.

With $K=20$, $l\le C\delta^{-22}e$. The fit condition $l\delta^{-25}/\delta$ costs $\delta^{-48}e$, and the Taylor remainder costs $\delta^{-44}e^2$. Thus exponent 50 covers both tests. The linear cancellation is before reparametrization. The potential gauge is preserved because $t=0$ stays fixed and the potential is odd there. The rescaling $A_1 L_1^{j+1}e_j$ in §7 squares at each step. The summable errors from the $O(\epsilon^2)$ start and $\prod(1+C\delta_j)\le e^{CW}$ close the induction and give convergence on positive width. Reparametrizations change no physical field, and the fixed inner chart gives total subsequent $C^1$ field change $O(\epsilon^2)$. This proves the physical first variation without parameter differentiability of the chosen inverses.

### 5. Field alone, filling and angular test

For $K=v+\omega\times x$,
\[
 K\phi=\omega_z+\frac{v_y\cos\phi-v_x\sin\phi-z(\omega_x\cos\phi+\omega_y\sin\phi)}{R}.
\]
Thus the reference kernel of $K\mapsto[K,\nabla\phi]=\nabla(K\phi)$ consists of axial translation and rotation. The reference bracket for *any* $K$ has no second harmonic in cylindrical components. A unit limiting generator along a sequence would act on the first variation by $2c h_2\cos(2\phi)+f h_{2,z}\sin(2\phi)$ with vanishing gradient. Hence $c=0$ and $f h_{2,z}=0$. Independence of $z$ would give radial powers $R^{\pm2}$, incompatible with $Rh_{2,R}+4h_2=0$ on the whole radial interval for nonzero $h_2$. Analytic continuation from a local equality to the common core is valid for harmonic fields and affine Killing fields.

The analytic Cauchy data are actually available, since both $X$ and $p$ converge on a positive strip. The Laplacian is noncharacteristic on the real analytic surface. Zero extension of the difference across a patch has no distributional boundary source because both Cauchy traces vanish. This proves matching of the interior and the analytic continuation. Compactness allows a collar. Reflection reverses the field and fixes the two physical meridional disks. Positive azimuthal speed and uniqueness give identity first return and extend it to a slightly enlarged disk by continuous dependence. Sweeping a smooth radial chart gives a regular filling, including the center in disk Cartesian coordinates.

On the first disk $d\psi/dr_*=(2\pi)^{-1}\int j\,d\alpha_*$, so the proposed angular derivative gives $d\psi\wedge d\vartheta_B=\iota_B d\mathrm{Vol}$. The circular average of the Cartesian flux density is smooth in squared radius at zero. Both two-forms annihilate $B$ and are closed, hence invariant under transport. Each line has one positive turn, $\oint d\chi=2\pi$ and $B\chi=F>0$. This proves a global angle pair off the center with both required Boozer representations. Nonconstancy persists from the two different values $(1\pm a)^{-2}$. At a point with $d_S F\ne0$ its kernel is exactly the field direction. This excludes a transverse strength-preserving $u$ and any finite two-term coefficient using the regular flux label.

### 6. Isolation

For $p=n^2$, $W=(R\partial_R+p)h$, direct commutation gives
\[
 (\partial_{RR}-R^{-1}\partial_R+\partial_{zz}+p/R^2)W
 =(R\partial_R+p)\mathcal L_n h+2p(p-1)h/R^2 ,
\]
with $\mathcal L_n$ the cylindrical mode Laplacian. For $p=4$ the source is $24h/R^2$. At small $a$ the energy bound gives $\kappa_m=dm/a+O(a/(m+1))$. In the recurrence $B_m\gtrsim m/a$ for $m\ge1$, while $C_m=O(a(m+1))$, including the combined order-$a$ term from column zero. With $u_0=1$, induction gives the claimed geometric majorant and positive boundary data, hence $h_2>0$. The operator on the left applied to $1-3((R-1)^2+z^2)$ equals $-8$ at the center, so the positive barrier has negative image on a small disk. Division, the maximum principle and Hopf give the strict interior sign and simple boundary zero for $W_2$.

For (20) bounded scaled chart differences on a fixed strip give precompactness in real $C^K$. For any converging subsequence the Eulerian variation is specified on the core by item 4 and throughout by harmonic uniqueness. Transport contributes zero because $G_0$ vanishes identically. Differentiability into $C^1$ up to the boundary from item 2 identifies the same limit on the closed solid for all subsequences. On the **chart** section $t=\pi/4$ the scaled trace therefore has just the boundary circle of zeros, also a little beyond it by the strict radial derivative. Positivity of chart time speed forces every invariant torus to meet this section in closed curves. For a resonant QS torus the intersection must be that circle, determining the entire torus by its sweep.

For a transverse profile the constant symmetry direction in Boozer angles commutes with $B$, so the least period is constant on the torus. In the **physical** initial section the period has differential $4\pi R\,dR+o(1)$ by the field and trajectory $C^1$ estimates, hence remains a submersion on a small enlargement. A constant-period closed curve bounds a disk and forces a critical point. This also checks [X72 §5](../X72/lane/result.md) 325–329 independently, with the reflection plane rotated. The period argument applies for each fixed $a$. Thinness enters through the sign argument.

## Reproduction and numerical scope

All runs used cores 4–7 and the 3 GB workstation cap. From the root I copied `branch.py` and `brief/oblique_svd.py` to `swarm/X141/review/branch_copy.py` and `oblique_copy.py`. I compared outputs with `cmp` and discarded the identical temporary copies. For reproduction, after making those copies, set `d=swarm/X141/review`. The first two commands' stdout was concatenated, and the third ran separately.

```bash
SW_THREADS=1 swarm/sw run X141 "$d/branch_copy.py"
SW_THREADS=1 swarm/sw run X141 "$d/branch_copy.py" --amp 0.02 --steps 25 --sizes 8 2 16 5 24 8 32 10 40 12 48 14
swarm/sw run X141 "$d/oblique_copy.py" --validate 0.3 1 60 0.1 2 60 0.1 4 80 0.1 8 120 0.1 16 200 0.1 32 400 0.1 32 800 0.1 64 900 0.3 2 60 0.3 8 120 0.3 16 250 0.3 32 800 0.2 48 1200 | sed '/^\[sw\] /d'
PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 swarm/sw run X141 "$d/cartesian_check.py"
```

* The first two runs took 1.672 s and 1.074 s. The combined output matched `branch.txt` byte for byte, SHA-256 `2d0abe3c8caa3f76c22f5ace6ddf3e7a94fd3509598b806805f781ecfe415cc6`. The pilot took 9.309 s and matched `brief/oblique_svd.txt`, SHA-256 `296320265109196d20e6d5b47cdfa8902c64b47e3fbbf4037e4affc43afe45e6`.
* I checked the frozen equations. The variation of the scaled tangency residual is $h_r+n(a/d)^2\rho$ in a sine mode and the physical $G$ variation is the one in item 1. These give the two projected matrices at `branch.py` 140–175. The metric scales are $(|w_r|,r|w_r|,R)$. Subtracting $B\cdot x_{ij}$ before dividing by scale products gives the ambient Hessian. Cartesian bracket columns are $H e_i$ and $H(e_i\times x)-e_i\times B$. No label rows enter.
* My [Cartesian check](review/cartesian_check.py) took 6.789 s ([output](review/cartesian_check.txt)). It takes the lane's fitted coefficients and independently evaluates the potential using a Gauss hypergeometric radial solution, then Cartesian differences at 65 decimal digits. At the sampled peak nodes of the coarse and fine $0.004$ runs and the last $0.02$ run it recovers the observed scales. At the fine peak of $|G|$ it gives $2.39\,10^{-17}$ versus $2.95\,10^{-17}$, confirming the lack of relative precision there. At the last larger seed it gives $5.26\,10^{-10}$. Differentiating the six scalar functions $K\chi$ at three distinct inner points gives a separate rank screen of $5.37\,10^{-4}$ on that small sample. The lane's full-grid ratio is $1.33\,10^{-3}$. Neither test certifies an exact solution.

I verified the submitted evidence, the brief and pilot, the cited local strategy and X72 files, project statements and graph entries with `git ls-files --error-unmatch`. The new review files are left uncommitted per the referee rules. No cluster work was required.

## Errors and overstatements

* No consequential error found in `proof.md` or `elliptic.md`. In `result.md` 13 read “every fixed toroidal frequency” within the stated even $s$, odd $t$, $\pi$-periodic $t$ space. Line 25's linear maximum uses a 1025-point normalization (`branch.py` 173–175). The radial functions in the program are finite truncations for solving and checking. No continuum maximum or exact harmonicity of the truncated code output is certified.
* `BRIEF.md` 71–81 and `BRIEF_NOTES.md` 37–44 overstate the pilot. The distinct $(a,n)$ in `brief/oblique_svd.txt` 51–129 use $n=2,4,8,16,32,64$ at $0.1$, $48$ at $0.2$, and $1,2,8,16,32$ at $0.3$. Doubling is recorded at $(0.1,32)$ only. The tall sampled matrices estimate small right singular values. They cannot prove absence of a cokernel or a uniform inverse. The frequency formula predicts the center at high frequency, with nearby peaks for the excited vectors. The two rigid residuals are $4.5$ and $4.1$ times $10^{-16}$. The hash in `BRIEF_NOTES.md` 32–33 belongs to the script. For arclength frequency $\xi$, the mixed symbol in `BRIEF.md` 79 needs $R$ multiplying both spatial derivative terms, giving $n^2+R(\kappa\cos\alpha-i\xi\sin\alpha)$. The stated crossing $\kappa=n^2/R$ uses this corrected version.
* `BRIEF.md` 91–95 needs care on scope. [3a5d9eb7] applies at a nearby torus with an inner QS collar. An arbitrary QS interval in the small reflection class is excluded instead by the period argument followed by [edee85c6] on the resulting open set with $G=0$. Also [bde114cd] cites an open-region proof in [C3](../C3/lemma_resonant_isodynamic.md). On **one** active pressure torus use the separate argument in S5 lines 84–88. The commuting independent $J,B$ flows give equal periods of closed lines, and closedness of $B^\flat$ on the torus gives equal circulations. For $G=0$ the quotient is the line value of $F$, hence constant across the torus. This requires $\nabla p\ne0$ there.
* `BRIEF_NOTES.md` 9 should say a second-order transform **can** occur. Complex amplitudes alone do not force it. The submitted proof uses exact return by reflection.

## Relation to the graph

**Proposed text for the merge**

> **One resonant angular QA leaf in a nonsymmetric filled vacuum (X141). Proved, ACCEPTED.** For each fixed round torus of major radius 1 and minor radius $0<a<1$, every sufficiently small nonzero real amplitude of an even-in-$z$ mode-two seed yields a nearby analytic torus invariant under azimuth reflection, half-turn and $z$ reflection. Its tangent period-$2\pi$ vacuum field extends to a slightly larger solid with constant pressure, no nulls, closed lines and smooth nested flux tori around a closed axis. No nonzero Euclidean Killing field preserves the field even locally. On the selected interior regular torus $G=B\cdot\nabla |B|^2=0$ and strength varies. In Boozer angles this gives $(M,N)=(1,0)$, $\iota=0$. Finite two-term QS with a regular flux label and transverse strength-preserving symmetry both fail there. This answers Question 2 in the angular sense. Evidence in `swarm/X141/proof.md` §§1–8 and `swarm/X141/elliptic.md`, review items 1–5.
>
> **Isolation in thin examples (X141). Proved, ACCEPTED.** For every sufficiently small fixed $a>0$, with the normalized mode-two seed and amplitude sufficiently small and nonzero, the enlargement can be chosen so the selected torus is the only embedded regular flux torus admitting angular QS for any nested labeling or helicity. Evidence in `swarm/X141/proof.md` §9 with §§1–8, `swarm/X141/elliptic.md`, review item 6.
>
> **Analytic inverse for one trace (X141). Proved, ACCEPTED.** In the three-symmetry space above, fix sufficiently small $W>0$ depending on $a$. For aligned orthogonal charts satisfying (2), (6) of `swarm/X141/proof.md` and sufficiently close to the reference in the indicated $C^{20}$ strip norm at $W\le w\le2W$, the scaled shape derivative (4) with displacement (3) has a right inverse on even meridional, odd half-turn-periodic time data. Both potential trace and displacement obey (7) at that width. At the reference each allowed fixed nonzero frequency has one kernel dimension in this parity and a right inverse gaining one meridional derivative. Evidence in §§1–5 and `swarm/X141/elliptic.md`, review items 1–3.

Items 1–4 give new graph evidence for the one-surface problem. The fixed-mode PDE is classical, and the recurrence also overlaps the concurrent [X142 submission](../X142/result.md), which I do not grade here. The analytic inverse at a moving chart and nonlinear realization are the decisive additions. For item 5 the return and period mechanism already occurs in [d67d502a]. The intrinsic symmetry and interior leaf conclusions for this construction are new. Item 6 is new. Items 7–8 are optional supporting evidence only. If recorded, use **CLAIM, numerical**, `swarm/X141/branch.py`, `branch.txt` and `brief/oblique_svd.py`, `brief/oblique_svd.txt`, restricted to the samples above. At $a=0.2$ and seed $0.004$ the sampled maximum of $|G|$ fell from $2.42\,10^{-7}$ to $2.95\,10^{-17}$ over the reported resolutions. At $0.02$ it rose from $2.61\,10^{-10}$ to $5.26\,10^{-10}$ in the last step.

There is no conflict with generic failure on open sets [d67d502a], vacuum open-set rigidity [edee85c6], collar rigidity [3a5d9eb7], analytic families of regional pairs [eb26a91d], or the elliptic-axis theorem [2f15dd88]. The latter requires a normalized witness in a neighborhood. Field-topology regional rigidity [f9b10ec8] remains open. Constant pressure avoids the active pressure condition [bde114cd].

## What it answers

The brief chose the correct target for the [round aim](../../rounds/R21/aim.md) and the field-only requirement of Question 2. The free boundary solves the filling constraint, and continuation puts the leaf strictly inside. The result does not settle a transverse version of Question 2, the general shell or pair questions, or the whole-volume project goal. Keep the qualification $M\iota=N$ visible when applying `PROBLEM_STATEMENT.md` 25–29.

## Tools and techniques

The useful combination is a recurrence with a positive adjoint bound at the characteristic frequency, time normalization at a complex meridional point, and the mixed derivative in (16) for changing strip width. A separate useful isolation test is a strict sign for the first variation on a single transverse disk with simple vanishing on its boundary. It tolerates changing flux labels.

## Open questions and next steps

1. Can the right inverse be chosen to give smooth families of arbitrarily large rank through a common nonsymmetric equilibrium, modulo rigid motions? My [separate proposal](review/parameters.md) fixes $k$ by a meridional change fixing $s_w$ and prescribing its derivative there. Check it independently for Question 3.a before merging any such claim.
2. For a fixed thicker round reference, can an even mode-two kernel with sign-changing boundary data yield another closed zero curve of $W_2$ inside? Even if it can, the forced second harmonic must work on both traces. Compare X142 before starting a two-surface continuation.
3. For a transverse example in a reversible vacuum, first seek a critical point of the magnetic period and a closed level supporting a common waveform. The submersion test excludes the entire small class used here. Validating an explicit amplitude of the present branch is a separate computational task and would require bounds for the current moving inverse.
