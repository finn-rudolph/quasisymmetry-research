# Referee check of the many-period calculation

[Result 10](../result.md#L204) concerns a **reduced boundary problem**. Below I derive its equations under specified limiting hypotheses and compute its Fourier blocks without using the collocation residual. Extensions beyond the submitted work are **CLAIM for a fresh check**. They include an all-radius dipole obstruction and six failures of the translation-only kernel between the samples. No step rules out all nearby nonlinear solutions.

## One cell

Use fixed length $L$ (or rescale to that length), $z=R_0\phi$, $a=(x,y)$, $x=R-R_0$, $1/R_0=\eta^2\kappa$. The number of periods $2\pi R_0/L$ must be integral. Take a sequence with a common transverse disk and collar, a uniform smooth expansion
$\Phi=z+\eta U+\eta^2 V+O(\eta^3)$ there in $C^4$, $L$-periodic corrections including the remainder, and $\langle U\rangle=0$. Smooth parameter dependence beyond the expansion is unnecessary. Both $U,V$ are flat harmonic, since the metric perturbation is order two and $z$ is exactly harmonic. The section map $T_\eta$ from potential 0 to potential $L$, identifying successive cells, is
$$
 T_\eta=1+L\eta^2 X+O(\eta^3),\qquad X=(\psi_y,-\psi_x),\qquad
 \psi=\psi_2+h,\quad (h_y,-h_x)=\nabla_a\langle V\rangle .
$$
Here $1$ denotes the identity map. The flat return computation gives this on $z=0$ since the metric correction multiplies a velocity of order $\eta$. The change to the potential section is conjugation by a map $1+O(\eta)$ in $C^1$. The time over all cells in the limiting $X$ flow is $2\pi/\kappa$ if $\kappa$ is fixed and positive. This limit on compact trajectories alone gives no invariant disk of closed contours.

For the average, use $t=\Phi$ from the start. The spatial point at time $t$ has coordinates
$$
 (a+\eta D(t), t-\eta U(a,t))+O(\eta^2),\qquad D(t)=\int_0^t\nabla_a U(a,s)\,ds .
$$
As $D(L)=D(0)=0$, the order-two coefficient of the strength squared, averaged in $t$, is
$$
 \langle |\nabla_a U|^2+U_t^2+2V_t-2\kappa x
       +2D\cdot\nabla_a U_t-2U U_{tt}\rangle
 =3\langle U_t^2\rangle-\langle|\nabla_a U|^2\rangle-2\kappa x.       \tag{A}
$$
This reproduces (4) of [the lane reduction](../proof.md#L411) without changing integration weights.

Here is a sufficient set of assumptions to pass from exact QS to the four equations. Suppose the section circles converge in $C^1$ to a smooth Jordan curve $\Gamma$ bounding $\Omega$ within the disk. Use phase at time zero $b_\eta$ converging in $C^1$ to a covering $b$ of nonzero degree, $b_\tau\ne0$. On the torus write $F= f_\eta(b_\eta+\omega_\eta t)$, with $\omega_\eta\to k>0$ and $(f_\eta-1)/\eta\to A\cos$ in $C^1$ on the phase circle, $A\ne0$, after phase and sign choices. For a higher profile harmonic absorb its integer multiplier into both phase and frequency. These are extra assumptions on the limiting family.

Let $H_\eta(a,t)$ be $F$ on the line from $a$ on the initial potential section. Then $H_\eta=1+2\eta U_t+O(\eta^2)$ in $C^1$ for bounded times. On $\Gamma$ comparison gives $2U_t=A\cos(b+kt)$, so $kL=2\pi l$, $l$ a positive integer. Fourier uniqueness on $\Omega$ leaves only
$U=2\operatorname{Re}(\varphi e^{ikt})$, $(\Delta-k^2)\varphi=0$, $\varphi=C e^{i\beta}$ on $\Gamma$ with $C>0$, $\beta=b+\text{constant}$. This gives condition 1, $\psi_2=2J/k$, and $\partial_\nu |\varphi|^2>0$ by Hopf.

The phase advance needs a rate. By the period symmetry of the **field**,
$$
 H_\eta(a,t+L)-H_\eta(a,t)
 =H_\eta(T_\eta a,t)-H_\eta(a,t)
 =2L\eta^3 X\cdot\nabla_a U_t(a,t)+O(\eta^4).                   \tag{B}
$$
At $t=0$ vary $a$ on the section circle. The left side runs through all differences $f_\eta(s+\delta_\eta)-f_\eta(s)$ with $\delta_\eta=\omega_\eta L-2\pi l$. Its first Fourier coefficient has modulus comparable to $\eta|\delta_\eta|$. Thus $\delta_\eta=O(\eta^2)$. The mean over one cell on any such line differs from the phase mean by $O(\eta^3)$. Equation (A) gives condition 4, $|\nabla_a\varphi|^2+\kappa x$ constant on $\Gamma$.

Take a subsequence with $\delta_\eta/(L\eta^2)\to d$. Divide (B) by $L\eta^3$ and compare the $k$ harmonics on $\Gamma$ to get
$$
 X\cdot\nabla_a\varphi=i d\,\varphi .
$$
Hopf now forces $X$ tangent to $\Gamma$, hence $\psi$ constant there. With positive boundary orientation $X\cdot\tau=-\partial_\nu\psi$, so $\beta_\tau\partial_\nu\psi=-d$. These are 2 and 3. This proof works **even for finite return** under the stated regular limits. It avoids inferring that one cell fixes the torus from full-turn invariance. It does not ensure $X$ is nonzero, shear, exact integrability, or existence of a family with the assumed limits.

## Independent linearization

In the reduced equations put $k=C=1$ by units, use degree $m\ge1$ (complex conjugation reverses the sign with $h\mapsto-h$), and set
$$
 F_n(r)=I_{|n|}(r)/I_{|n|}(R),\quad f=F_m,\quad
 \varphi_0=f(r)e^{im\theta},\quad J_0=mff'/r,\quad G_0=f'^2+m^2 f^2/r^2.
$$
Here $R=kr_0$ in the original length units. The helical reference has $\kappa=0$, constant $h$, $\beta=m\theta$. For an integer $p\ge1$ use coefficients of the two real sideband amplitudes $F_n e^{in\theta}$ with $n=m-p,m+p$, the harmonic $(r/R)^p\cos p\theta$, the radial boundary perturbation $\cos p\theta$, and the phase perturbation $\sin p\theta$. This parity block and its rotation exhaust that mode. Regularity at the origin and the modified Bessel equation give exactly this interior extension. The first two residual rows are the complex Fourier coefficients at $m-p,m+p$. Rows 3–5 are cosine amplitudes in conditions 2–4. Derivatives of the free constants have no projection here.

From $J=\operatorname{Im}(\bar\varphi_r\varphi_\theta)/r$ and $G=|\varphi_r|^2+|\varphi_\theta|^2/r^2$, the two sideband variations have amplitudes
$$
 j_n=(mf F_n'+nf'F_n)/r,\qquad g_n=2(f'F_n'+mn f F_n/r^2).
$$
All entries below are evaluated at $R$, with $a=f'(R)$. The change of normal direction pairs to zero against the base radial gradient, and the arc density varies by the radial displacement. Thus the block is
$$
 \begin{pmatrix}
 1&0&0&a/2&1/2\\
 0&1&0&a/2&-1/2\\
 2j_-&2j_+&1&2J_0'&0\\
 2mj_-'/R&2mj_+'/R&mp/R^2&(2m/R)(J_0''-J_0'/R)&2pJ_0'/R\\
 g_-&g_+&0&G_0'&0
 \end{pmatrix}.                                                    \tag{C}
$$
All operations are shape derivatives at fixed polar angle. A shape derivative of the interior field here means the Eulerian derivative at fixed position. Variable radius, amplitude and phase origin add only mode zero. The two unit sidebands have mean squared norm 1, real cosines $1/2$. This explains the row scaling in [polar.py](polar.py), and the $h$ column immediately gives $c_3=-R^2c_2/m$ at $p=1$.

## The dipole for every positive radius

At $p=1$ an infinitesimal translation removes the radial displacement without changing the residual. Set the displacement to zero. The first two rows then fix the two amplitudes to $(-1/2,1/2)$ times the phase coefficient, and the third fixes $h$. Put $j=(j_+-j_-)/2$. The fourth row per unit phase becomes
$$
 B=\frac2R\left[m(j'-j/R)+J_0'\right].
$$
Write $A=Ra$, $w=R^2$, $Y=w/(A^2-m^2)$. The radial equation gives $R^2f''=w+m^2-A$ and the [modified Bessel recurrences](https://dlmf.nist.gov/10.29) give
$R F_{m\pm1}'=w/(A\mp m)\mp(m\pm1)$ at $R$. Substituting in $B$ yields
$$
 \frac{R^4}{m}B=4w+4(A^2-3A+2m^2)+2[A^2+m^2(2A-3)] (Y-1).        \tag{D}
$$
Indeed, writing $D=R(F_{m+1}'-F_{m-1}')$ and $S=R(F_{m+1}'+F_{m-1}')$, the intermediate expression is $4w+8m^2+2A^2-10A+AS+m(2A-3)D$.

The positive series for $I_m$ gives $A>m$ and $RA'>0$ since the derivative of the mean power with respect to $\log R$ is the variance. Thus $w+m^2-A^2>0$ by the radial equation and $Y>1$. For $m\ge2$ positivity in (D) follows termwise. For $m=1$ the last bracket is $(A-1)(A+3)$, and $(A-1)(A-2)>-w/4$ follows from $A-1=R I_2/I_1<w/4$ by termwise comparison. Therefore $B>0$ always.

It follows that the homogeneous dipole is exactly translation. Curvature forces only the last row by $R\cos\theta$. The preceding rows force the remaining phase coefficient to vanish, leaving this forcing uncancelled. **There is no differentiable family of solutions through the circular helix with curvature as parameter** in the reduced problem, provided the fields and boundary can be differentiated as above. This holds independently of any kernels at other modes. It does not exclude singular branches or sequences, and says nothing by itself about QS outside the reduction.

## Additional zero modes between the grid points

[polar.py](polar.py) evaluates (C) with 192-bit Arb balls including $I_n$ and rational decimal radii, checking determinant signs before converting to floating point. The final lines of [polar.txt](polar.txt) bracket a sign change each. The determinant is continuous for $R>0$, so there is a genuine kernel in each open interval.

| $m$ | $p$ | negative at | positive at |
|---|---|---:|---:|
| 2 | 2 | 3.3902521 | 3.3902522 |
| 2 | 3 | 2.8705829 | 2.8705830 |
| 2 | 4 | 2.4211593 | 2.4211594 |
| 3 | 2 | 4.9100238 | 4.9100239 |
| 3 | 3 | 4.7020193 | 4.7020194 |
| 3 | 4 | 4.3566394 | 4.3566395 |

The script also separates the signs at all 36 printed radii for $p=2,3,4$ and checks the higher modes in the three full-Jacobian examples. It confirms the reported projections at the retained points. At $m=2,R=0.05$ and $m=3,R=0.05,0.1$ the finite-difference least-squares cutoff produces $0.7071$ in the discarded rows, while the polar projections are approximately $0.000245$, $0.000118$, $0.000471$. No uniqueness or simplicity of a root, bifurcation or absence of other kernels is claimed.
