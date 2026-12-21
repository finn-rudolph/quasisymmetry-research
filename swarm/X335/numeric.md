# Numerical evaluation

All calculations described here are numerical. They illustrate the [volume-coordinate construction](volume.md), with explicit parameters chosen for visualization. The [convergence proof](series_proof.md) establishes the construction for sufficiently small parameters. It does not certify the particular sizes used for the figure.

## Rotational part

The simple implementation [meridian.py](meridian.py) integrates (1) in magnetic time after subtracting the Kepler map. This works at moderate resolution. Higher modes amplify small floating-point errors in this elliptic Cauchy problem. For the figure and best checks I therefore use [eccentric.py](eccentric.py). It computes the **same** reference in a meridian graph chart, via the cylindrical force equation. The Fourier coefficients of the graph perturbation are evolved, so the exact Kepler solution needs only two constant terms. This also supplies a check of the angular surface formulas in coordinates where no tangential constraint is numerically evolved.

Write $r=|X|$ and physical height $Z$. Use
$$
     r=1+e\cos\theta,\quad Z=-e\sin\theta,\quad q=e^2/2,
     \qquad q=f(s,\theta),\quad g=f_s,\quad m=f_\theta .
$$
Let $R=r^2-Z^2$, $W=r g$, $M=\langle W/R\rangle$ where the average is in $\theta$. The volume determinant one and magnetic-time convention mean $t_\theta=W$, $\phi_\theta=W/(MR)$. Both phases start at zero on the outer equator except for the line label added to $\phi$. For any function of $r,Z$ we have $\Delta^*=\partial_r^2+\partial_Z^2+2(Z/r)\partial_r\partial_Z$. Thus in $q,\theta$ it is
$$
 a\partial_q^2+2b_m\partial_q\partial_\theta+c_m\partial_\theta^2
       +2\partial_q+j\partial_\theta,
$$
$$
 a=e^2(1+2e C S^2/r),\quad b_m=e S(C^2-S^2)/r,\quad
 c_m=(1-2e C S^2/r)/e^2,\quad j=-2b_m/e^2
$$
with $C=\cos\theta,S=\sin\theta$. Inverting the graph gives $s_q=1/g$, $s_\theta=-m/g$ at fixed $q$. Substitute into the Grad–Shafranov equation of [constants §1](constants.md#1-scalar-derivatives-in-a-chart-without-primitives). With $I=b/M$ and $\beta=b'/b$ the result is
$$
 g_s=L+T(2+I I'/b^2+\zeta R)+\beta g,\qquad
 H=a-2b_m m+c_m m^2,\quad T=g^3/H ,
$$
$$
 L=\frac{(-2(g-1)-j m-c_m m_\theta)g^2-2(b_m-c_m m)g g_\theta}{H}.
$$
The added 2 in the first equation cancels that subtracted in $L$, making $L=0$ on Kepler. From $I I'/b^2=(\beta M-M')/M^3$,
$$
 2+I I'/b^2=J_0+\zeta J_1,\qquad E=M^3+\langle (r/R) T\rangle ,
$$
$$
 J_0=(2M^3-\langle(r/R)L+(r/R)_q g^2\rangle)/E,\qquad
 J_1=-\langle r T\rangle/E .
$$
Use $\langle W\rangle'=0$ to obtain
$$
 D=\langle r(L+J_0 T)+r_q g^2\rangle,\qquad Q=\langle r T(R+J_1)\rangle .
$$
In this chart $G=(g,L+J_0 T-Dg)$, $A=(0,(R+J_1)T-Qg)$. Differentiate the two means along $G$ directly and use $AD=GQ+DQ$. Hence (1) is evaluated using just the graph and its angular derivatives. The solver advances the small cosine coefficients of $f-(s+1/18)$ and $g-1$ with DOP853. The angular calculation in this part uses long double where available. To reconstruct the surface use the sine primitives of $W-1$ and $W/(M R)-1$ and Newton inversion of the monotone time. The radial derivatives of $X,T$ are obtained by differentiating these quadratures and holding $t$ fixed. The surface operators of the two-series recipe are only needed again on the exterior.

## Exterior

[volume.py](volume.py) discretizes (10) of [volume.md](volume.md), using real Fourier grids in $t,\alpha$ and piecewise Gauss–Legendre integration in the volume variable. A finite inward cutoff replaces zero for numerical purposes. The panels grow geometrically from the inside. In the following description $I_v$ denotes the matrix of radial integration from the cutoff. The unknowns are $h$ and $z$, with $u=I_v h$. The surface operators are evaluated by exact finite-increment formulas, i.e. for example a quotient uses $\Delta(A/B)=(\Delta A-(A/B)\Delta B)/(B+\Delta B)$, avoiding a subtraction of nearly equal surface means. The feedback profiles are evaluated through Chebyshev interpolation and the first eight Taylor increments. The short geometric series for the shift in (V) is truncated after four corrections. All these are numerical choices, separate from the analytic construction.

Each step computes $z^+$ by radial integration in (10). For $h$ form the zero-equation residual of (V), updated to first order for $z^+-z$. At each frequency solve for a correction using
$$
 F-\nu I_v-I_v\omega_k I_v,\qquad
 \omega_k=(-\ell C_v)_k .
$$
Here products with scalar functions mean diagonal matrices. This choice follows by retaining just the $C_v u$ term when integrating the leading equation for $-\ell z$. For nonzero modes add a free integration constant and prescribe (11) in the last row. This is equivalent to taking zero $u$ at the inner cutoff and a free initial value of the second scalar variable. The latter should be tiny and is monitored as the jump in the log. At zero frequency both variables integrate forward from the cutoff. Damping both corrections allows for the terms omitted in this approximate inverse. The residual is evaluated with the nonlinear terms retained.

## Figure and sample parameters

![Four-period numerical realization](surfaces.png)

[PDF with vector labels and planar curves](surfaces.pdf). The core, join and exterior in the cutaway are shown at true scale. The three angular sections use the **physical** toroidal angle, found at each magnetic time by inverting the change from line label to azimuth. The white curves are pieces of actual lines at fixed line labels. The magnetic axis has radius one. The displacement panel plots the deviation of the outboard midplane radius on each surface from its own toroidal mean, in thousandths of the axis radius. This allows comparison at true scale without visually amplifying the surface shapes.

In units of the joining flux $L=1/18$ take $\delta=L/4$, $a=3$, $c=a/L^4$. Thus $d=27/32$ and
$$
          F(s)=3\delta^2\left[(\delta/L)(s/L)^3\chi(s/\delta)-\chi'(s/\delta)\right].
$$
Use four periods, terminal volume coordinate $b_+=2L/5$ and $U_b=L/40$ in (11) of [volume](volume.md). The last plotted physical flux label is $s=9L/25=0.020$, below the minimum terminal label of about $0.020665$. The three core labels in the sections have $\psi/L=1/9,4/9,7/9$. The join is $s=0$, and the exterior labels are $0.006,0.014,0.020$. On the outermost plotted surface the outboard midplane radius goes from $1.38647$ to $1.39258$. Pressure is constant on the Kepler fill, rises then falls on the interior transition, and decreases across the join and plotted exterior. The pressure offset is arbitrary.

Run from the root with the workstation lane runner.

    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/example.py --level stable
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/check_volume.py --level stable
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/plot.py

The third command also works from scratch. Add the option --fresh to force regeneration of the grid. The code uses Fourier time modes through 64 on 192 points, line-label modes through $14\times4$ on 40 points per period, and 10 panels with 13 Gauss nodes each. The actual residuals fluctuate near the precision limit of this Cauchy integration. The angular reference solve uses a separate cosine grid. [Generator](example.py) and [run](example.txt) give the parameters and sha256 of scratch/data_stable.npz. The [plot script](plot.py) uses [sampling](leaves.py) and [rendering](render.py). Its [log](plot.txt) records both figure hashes.

## What was checked

The [sampling script](check_volume.py) and [log](check_volume.txt) use 12 constant-label surfaces and 3840 points each in the qslib pass. They evaluate the reconstructed functions between radial grid nodes. For fixed $s$ and $\alpha$ we invert $s=v+u(v,\alpha)$ by Newton. The Gaussian integration polynomials give $z$ and the derivative $z_v$, and angular interpolation gives the derivatives in line label. We then differentiate the graph reconstruction and the change to $s$ as independent coordinate. The first transverse jets of $X$ and the full trigonometric dependence on $t$ determine all inputs to qslib.acceptance.make_diag_map. In particular $B\cdot\nabla=b\partial_t$ on the interpolated local chart, so even the gradient of $B\cdot\nabla |B|$ needs only these first transverse jets and time derivatives. The qslib sample times are offset from the underlying grid. Neither force balance nor divergence is imposed on the differentiated local chart.

For this run the largest sample divergence is below $9\cdot10^{-14}$, the largest absolute force component error below $1.1\cdot10^{-13}$ and absolute tangency error below $4\cdot10^{-16}$. The qslib relative force error reaches $2.0\cdot10^{-10}$ against a small pressure force. The pair Killing defect is $0.0021103$, with a **field-only** defect of $2.318\cdot10^{-6}$ by omitting the label rows. At the last plotted surface the two-term and triple-product residuals are $0.0955$ and $0.00954$. The numerical errors do not meet the relative $10^{-12}$ closed-form standard everywhere. These are diagnostics of the approximate realization. The mathematical argument for the analytic family uses the written proof with ball signs, independent of the plot.
