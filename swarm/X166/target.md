# A target-specific correction to the trajectory test

**X166 CLAIM.** The [least-squares trajectory test](tracing.md#1-field-line-data-without-a-fitted-surface) drops all information about the integer $N$ in a vacuum $(1,N)$ objective. A single constraint restores a quantitative penalty for using the wrong integer. The inputs for a genuine bound on the volume RMS are the **plasma section**, the vacuum field and its derivatives along field lines. No interior angle maps are needed as inputs. As with the original bound this is a necessary condition on a filling, not a test of its existence.

The correction has two parts. Average signed rotation of the fitted vectors on a section estimates $N-\bar\iota$. Average winding of pairs of field lines estimates the **same** weighted $\bar\iota$. Their sum should be close to the requested integer when the true error is small. Instead of measuring pair winding one can impose a design interval for transform. The estimates are useful even when the tori are unknown, provided the necessary spatial integration is reliable. A trial on a guessed region has **no** exclusion guarantee.

## 1. Formula

Use the setting and normalization of [the one-section bound](prescreen.md#a-one-section-bound). Take the whole toroidal section $\Sigma$, a disk with flux form $\omega$ and positive area measure $d\Psi$. Its total flux is $2\pi\psi_c$. Require smooth Boozer angles on the nested tori, transverse magnetic lines, and a single enclosing simple section curve per torus. Work in coordinates $z=(z_1,z_2)$ on the section with positive flux orientation. For instance use $z=(R,-Z)$ in cylindrical sections if $B_\varphi>0$. Section coordinates vary periodically around the machine. Use the angle marking for which the longitude has zero winding relative to this frame. Use the same marking for $N$ and $\iota$.

Let $\lambda$ be any primitive of $\omega$ on the section. For a star-shaped domain about the section axis point, writing $\omega=\rho(z)\,dz_1\wedge dz_2$ and translating that point to zero gives an explicit choice
$$
 \lambda=(z_1 dz_2-z_2 dz_1)\int_0^1 t\rho(tz)\,dt.
 \tag{1}
$$
Differentiating in the two coordinates gives $d\lambda=\omega$.

At each point on $\Sigma$ parameterize the admissible trial vectors by
$$
 a=Y+Pp,\qquad Pp=p-Y\,\mathbf B^\flat(p)/G,\qquad p\in T\Sigma.
$$
The projection $P$ along the magnetic line is invertible onto the potential section plane. In the notation of [tracing (1)](tracing.md#1-field-line-data-without-a-fitted-surface) set
$$
 y_s=\ell_s Y,\quad g_s=\ell_s P,\quad H=\int_0^{S_h} g_s^Tg_s\,ds,\quad
 p_*=-H^{-1}\int_0^{S_h}g_s^T y_s\,ds.
$$
Assume $H$ is positive definite and the following integrals are finite. In a computation solve by QR or SVD. The integration limit is the potential increment after $h$ full geometric turns. With $R_h$ the minimized integrated square and $v=1/b$, put
$$
 J=\int_\Sigma\int_0^{S_h}v_s^2\,ds\,d\Psi=\frac{h|\mathcal V|}{G},\qquad
 L^2=\frac{\int_\Sigma R_h\,d\Psi}{J},\qquad
 Q=\int_\Sigma\lambda H^{-1}\lambda^T\,d\Psi.
$$
Define
$$
 \widehat d=\frac{\int_\Sigma\lambda(p_*)\,d\Psi}{\pi\psi_c^2},
 \qquad \bar\iota=\frac{2}{\psi_c^2}\int_0^{\psi_c}\psi\,\iota(\psi)\,d\psi,
 \qquad \widehat N=\widehat d+\bar\iota,\qquad
 \sigma=\frac{\pi\psi_c^2}{\sqrt{J Q}}.
$$
Here $\sigma$ is a sensitivity, not a statistical uncertainty. Then
$$
 \boxed{\displaystyle
 E_{\rm vol,N}^2:=\frac{1}{|\mathcal V|}\int_{\mathcal V}E_{1,N}^2\,dV
 \ \ge\ L^2+\sigma^2(N-\widehat N)^2 .}
 \tag{2}
$$
If all we know is $\bar\iota\in I$ for a closed design interval $I$, use $\operatorname{dist}(N-\widehat d,I)$ in place of $|N-\widehat N|$. A pointwise bound on $\iota$ over the core suffices. No statement that the transform equals its axial value is needed.

## 2. Why the correction is valid

At each fixed geometric longitude $\varphi$ label the section by
$$
 u=\theta-\iota(\psi)(\phi-\varphi),
$$
where $\phi$ is vacuum potential longitude with a periodic difference from $\varphi$. The flux form on the section is $d\psi\wedge du$. This follows from $\iota_{\mathbf B}dV=d\psi\wedge(d\theta-\iota d\phi)$, with the outward flux convention. Along a magnetic line, $u$ advances by $\iota\,\Delta\varphi$. On each section curve $u$ is a positive once-around angle by the flux identity, transversality and marking.

In these coordinates the section vector representing $K_N=\partial_\phi+N\partial_\theta$ is
$$
 p_N=(N-\iota)\,\partial_u z.
$$
Indeed $K_N-Y=(N-\iota)\partial_\theta$ at fixed potential. Project $\partial_u z$ back to fixed potential along $Y$ and one obtains $\partial_\theta$. Stokes' theorem on each enclosed disk gives
$$
 \int_\Sigma \lambda(p_N)\,d\Psi
 =\int_0^{\psi_c}(N-\iota)\,2\pi\psi\,d\psi
 =\pi\psi_c^2(N-\bar\iota).
 \tag{3}
$$
Thus the single constraint holds regardless of the choices of angular origins. At each $x$ the integrated square at $p_N$ is $R_h+(p_N-p_*)^TH(p_N-p_*)$ by the normal equations. The section integral of the former trial cost is exactly $J E_{\rm vol,N}^2$ by the [sweep argument](prescreen.md#a-one-section-bound), now with no restriction of the section. Apply Cauchy–Schwarz with the positive form $H$ to the difference of (3) and the measured $\int\lambda(p_*)$. This proves (2). Equivalently (2) gives the minimum subject to (3) alone, since a correction proportional to $H^{-1}\lambda^T$ gives equality in the Cauchy–Schwarz step.

Changing the primitive by an exact differential leaves (3) unchanged, but usually changes the measured $\widehat d$ and $Q$. One may take the strongest lower bound over several such choices. Additional tests $\int_\Sigma dq(p_N)\,d\Psi=0$ hold by integration around each section curve, for any single-valued smooth $q$. Multiple simultaneous linear constraints require the **joint** Gram matrix, not summation of their separate penalties.

## 3. Measuring the weighted transform without estimating each surface

For each pair of distinct initial points let $\Delta_h(x,x')$ be the continuous net change of $\arg(z_x-z_{x'})$ while the two lines are traced at **equal geometric longitude** through $h$ full turns. Use a common periodic chart on each section and its stated orientation. Then
$$
 \boxed{\displaystyle
 \bar\iota=
 \frac{1}{(2\pi\psi_c)^2}\int_{\Sigma^2}
 \frac{\Delta_h(x,x')}{2\pi h}\,d\Psi(x)d\Psi(x').}
 \tag{4}
$$
For context, flux-weighted pair winding is a classical helicity construction. Compare [Prior & Yeates, *On the Helicity of Open Magnetic Fields*, §4.1, Eqs. (34)–(37)](https://arxiv.org/pdf/1404.3897#page=12). Here the frame, matching weights in (3)–(4), and the least-squares penalty are important. No claim of priority is intended.

**Proof.** Almost every pair has distinct fluxes. Call the two radii $o$ (outer) and $i$ (inner). For fixed fluxes consider $\arg(z_o-z_i)$ as a function of $(u_o,u_i,\varphi)$. Its degrees on the three basic cycles are $1,0,0$. The first two are the winding numbers of simple nested curves with the chosen orientation. For the last cycle contract the inner point to the axis inside each outer section and use the zero-winding longitude marking for the outer point. Equivalently, one can specify this last degree as the definition of the angle marking. Consequently the argument has a lift $u_o+g(u_o,u_i,\varphi)$ with $g$ periodic in all three variables. Reversing the pair adds a constant modulo $2\pi$ and changes no increment. After $h$ full turns the periodic term has zero **mean change** for independent uniform $u_o,u_i$ since each undergoes a translation. The mean change of the other term is $2\pi h\iota_o$. The outer of two independent uniform fluxes in $[0,\psi_c]$ has density $2\psi/\psi_c^2$. This gives (4). The diagonal has zero measure. For a smooth transverse flow on a compact disk the instantaneous rotation of any distinct pair is bounded by a section velocity Lipschitz constant, so the integral is finite.

For implementation, include continuous winding, not just the two endpoint positions. Resolve increments and compare with finer traces. The pair integral or random-pair approximation also needs spatial resolution. A diagonal of positive weight in a finite discretization needs a prescription or an error estimate. A mismatch in framing changes the inferred integer. No irrationality, shear or stellarator symmetry was used in (2)–(4).

## 4. How to use it

* With an equilibrium and a target, calculate the actual two-term and spectral errors directly. Equations (2)–(4) offer a consistency check, including for the helicity marking and the signs of $G$, $N$ and poloidal angle. In particular $|N-\widehat N|\le E_{\rm vol,N}/\sigma$ when the formula applies.
* For a trial vacuum field with known plasma section, (2) can reject too optimistic a volume tolerance or identify a wrong helicity. Without a verified boundary and filling, use the result as a screen only. A fit may be rank deficient, projection can lose most of the true residual, or a small score may coexist with destroyed flux surfaces. Test the target, the surfaces and transport separately.
* The asymptotic obstruction uses the particular P5 equations. The finite-data inequalities in this note instead follow from flux geometry and least squares. Their numerical value need not come from that obstruction. Deliberately minimizing only the lower bound could reward degeneration of the fit or the omission of the worst part of a plasma.


## 5. Paired numerical controls

**Numerical CLAIM, float64.** [Code](moment.py), [data](moment.json), [log](moment.txt), [summary](moment_summary.txt). Test the eight [pilot fields](pilot.md) at their reference fluxes. Compare three Gauss nodes in flux with 16 angles per ring, 256 time panels per field period, then 32 angles and 448 panels. As in [the field-only trial](prescreen.md), integrate for two full geometric turns. Here use Simpson weights for the time integrals. Evaluate (1) by radial Gauss quadrature. For (4) take pairs between the even and odd angle grids, thus avoiding identical points. Track the lifted angle at 32 steps per field period, with a 16-step cross-check. Compare both calculations to the three-ring angular reference with volume weights. This uses measured transforms of the fitted tori and $J$ evaluated independently using $\langle v^2\rangle_{\rm flat}$. The three-point radial rule is common to these tests. It has no certified error.

Use the correct $N$ and a deliberately different $N$ (2 instead of 0 for QA, 0 instead of 4 for QH). Try (a) $\bar\iota$ from the weighted transforms, (b) the pair estimate in (4), (c) an illustrative interval $[\iota_0-0.05,\iota_0+0.05]$. The largest absolute difference from axial transform at the sampled radii is $0.000719$ rounded up. An interval at every radius was not verified. Table entries are ranges of the **square root** of the estimated right side of (2) divided by the reference $E_{\rm vol,N}$ at the same target, rounded, on the refined grid.

| Inputs on fitted rings | Matched target | Wrong target |
|---|---:|---:|
| No correction | 0.991–1.000 | $3.67\,10^{-7}$–0.0429 |
| Transform profile | 0.991–1.000 | 0.971–0.997 |
| Pair winding estimate | 0.991–1.890 | 0.971–0.997 |
| Interval | 0.991–1.000 | 0.947–0.985 |

* **Identities.** Using the actual tangent in the integrated square and comparing to $E_{\rm vol,N}$ for the correct target gave relative errors up to 0.00101, then $4.57\,10^{-8}$. Equation (3) in units of $\pi\psi_c^2$ had maximum error on the two targets $8.32\,10^{-9}$, then $2.12\,10^{-12}$. The normal-equation decomposition agreed within $10^{-13}$ relative on both grids. No numerical evaluation with that actual moment exceeded its corresponding integrated cost. All checks share the model and numerical solver.
* **Winding failure.** The maximum discrepancy of the pair estimate from the transform profile went from $1.03\,10^{-4}$ to $1.03\,10^{-5}$. Decimating the winding time grid barely changed the result, and the largest angular increment was below 0.195 radians on the denser grid. The radial and spatial pair integrals are the problem. At W0375 the estimated helicity error of $1.19\,10^{-6}$ suffices to give 1.890 in the table. This violates the proposed inequality if **estimated** inputs are treated as exact. A small error in a quantity of order unity can swamp a tiny symmetry residual. Use uncertainty intervals or improve the quadrature before imposing a penalty.
* **Placement failure.** Repeating on just the nominal launch ellipses, the correct integer was still the nearest integer to $\widehat N$ for all eight examples, within 0.081. But using the transform profile alone as if geometry were exact gave ratios up to **622** for the matched objective. The interval version instead gave ratios 0.990–1.082 for the matched target and 0.917–0.984 for the wrong target. This is encouraging for identifying a grossly wrong helicity. It is not evidence for adding a hard penalty at that precision on guessed geometry.

~~~sh
SW_THREADS=4 SW_TIMEOUT=1800 swarm/sw run X166 -u swarm/X166/moment.py
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/moment.py --summary
~~~

