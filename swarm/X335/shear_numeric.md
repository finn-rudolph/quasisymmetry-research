# Finite example with shear, pressure and exterior signal

**Numerical, internally checked.** This uses the [monotone first series](shear.md), [fixed-volume second series](volume.md), and their [numerical evaluation method](numeric.md). The analytic theorem gives sufficiently small parameters, with no numerical lower bound on the permitted thickness or amplitude. This calculation illustrates a continuation of that prescription at specific parameters. Neither existence at those exact values nor non-QS on a continuum of numerical surfaces follows from sampling.

![Flux surfaces at true scale, pressure, rotational transform and variation of the midplane radius](shear_surfaces.png)

[PDF with vector sections and text](shear_surfaces.pdf) and [plot script](plot_shear.py).

**Suggested caption.** Numerical equilibrium with a rotational core and four field periods outside it. (a) A cutaway shows three flux surfaces at true scale, with white field lines and the circular axis in black. (b) Pressure relative to the edge and magnitude of the rotational transform. Shading indicates the active rotational interval and the exterior. The dashed line marks the joining torus. (c) Sections at three physical toroidal angles. The three inner surfaces have normalized labels $1/9,4/9,7/9$, the join has label one and the three exterior surfaces have labels $1.09,1.18,1.27$. (d) Small azimuthal variation of the outboard midplane radius relative to its own angular mean. Lengths are in units of the magnetic axis radius.

## Parameters and reproduction

Use $k_0=3/2$, $\psi_1=L=1/12$, $\delta=L/4$, $a=24$, $c=144000$, $\kappa=-1/4$. Equivalently, the amplitude of the squared momentum correction is $Y=-\chi'(s/\delta)/96$ and
$$
      D_T=\frac{125}{96}s^3\chi(s/\delta)+Y(H_c D)(X_K(s))-Y^2/4.
$$
The last term is the option at the end of [shear.md](shear.md). Take $m=4$, $b_+=3L/10=0.025$, $U_b=L/100$ in [volume (11)](volume.md). In the plotted domain $-L\le s\le0.0225$. The terminal minimum recovered $s$ is about $0.02410$. The pressure drop is $0.00040904$ and the peak $|\iota|$ is $1.02762$. The absolute pressure offset is arbitrary. The small pressure scale is a limitation of this near-force-free example. The outboard midplane span at the last plotted torus is $0.0027242$. The exterior effect is easier to see in (d) than in the physical sections. The waveform test for QS uses a line average of $|B|^4$ and is independent of the midplane variation.

Run from repository root. The plotting command alone also works, generating the grid if absent.

    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/sheared_example.py
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/sheared_example.py --check
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/plot_shear.py

The [generator](sheared_example.py) and [run](sheared_example.txt) specify the grid and the sha256 of scratch/data_shear_stable.npz. The [plot log](plot_shear.txt) records both figure hashes. The main grid uses 9 panels with 12 Gauss nodes each, 30 samples per field period through harmonic $10\times4$, and 176 samples in magnetic time with modes through 68. The graph solve uses a separate cosine basis through mode 68 with 256 angular points for products and quadratures. Only fixed spectral truncations are used. Experiments with an additional mode-dependent radial cutoff increased the error in the middle panels.

## Checks

The [qslib log](sheared_check.txt) reports 17 flux surfaces with 3840 points each. The largest absolute errors are $2.46\cdot10^{-13}$ for divergence, $5.98\cdot10^{-13}$ for force components and $4.10\cdot10^{-16}$ for tangency. The relative force error against the small pressure gradient reaches $2.48\cdot10^{-10}$. At $s=0.0225$ the two-term QS residual is $0.03311$ and the triple-product residual is $0.005466$. The joint Killing defect is $0.00092885$ and the field-only defect is $3.323\cdot10^{-6}$. The largest sampled positive pressure increment is below $6\cdot10^{-21}$, within numerical noise at the flat entrance. The two-series proof of the strict sign at sufficiently small parameters needs the weighted estimate in [shear §2](shear.md#2-a-sign-estimate-uniform-through-the-flat-entrance).

For [check_volume.py](check_volume.py) the local map is differentiated in physical Cartesian space via qslib. Only the small exterior correction is interpolated from the solver grid in magnetic time. The background and its tangent column are evaluated again from the graph on a finer grid with 320 times. A check at the 176 solver times showed a loss in the differentiated Fourier interpolation of the background on the last surfaces. On the finer grid the angular derivative discrepancies are below $10^{-14}$. Both passes gave the same field-only Killing defect to the printed six significant digits. On the rotational shear interval the local field includes $b(s)C_p(s) U/R$, with $C_p=\sqrt{M^{-2}+Y}-M^{-1}$ and $U$ the physical rotation. Its azimuthal dependence is exact. The derivative of $C_p$ uses the radial graph and the derivative of the meridian quadrature for $M$. The indicated force and divergence errors are measured after the coordinate change to actual magnetic surfaces, between radial and time nodes.

## Changes in the graph equations

In the [graph chart](numeric.md#rotational-part) use $Z=-k_0 e\sin\theta$, $q=k_0 e^2/2$, $r=1+e\cos\theta$, $R=r^2-Z^2$. The constant $\Delta^*q$ is now $k_0+1/k_0$. With $h=k_0^{-2}-1$ the coefficients $a,b_m,c_m,j$ become
$$
 \begin{split}
 a&=2q k_0(1+h S^2+2e C S^2/r),\\
 b_m&=k_0(h C S+e S(C^2-S^2)/r),\\
 c_m&=k_0(1+h C^2-2e C S^2/r)/(2q),\qquad j=-b_m/q .
 \end{split}
$$
Replace the constant two coming from $\Delta^*q$ throughout the graph formulas. The density $W=r g$ is unchanged. For the third velocity use $H_c f=0$, $H_c g=(T-g\langle rT\rangle)/(2\Theta)$, $\Theta=1+\langle(r/R)T\rangle/M^3$. This is precisely the time-density change in [shear §1](shear.md#1-interpretation-of-the-pulse). The [graph implementation](eccentric.py) differentiates $D$ along that velocity. [elongated.py](elongated.py) implements the two scalar solves and computes the physical momentum correction. The exterior algorithm itself is unchanged.

## Resolution and shape checks

The [second run](sheared_compare.txt) uses 10 panels with 14 nodes, 32 angular samples per field period through harmonic $11\times4$, and 192 time samples through mode 64. This is a separate discretization, using a lower time cutoff and higher radial and azimuthal resolutions. Its largest grid divergence and force errors are about $9.4\cdot10^{-13}$ and $6.5\cdot10^{-13}$. Roundoff in the highest retained modes prevents monotonic convergence of those residuals. The [comparison](compare_shear.py) evaluates both grids at common times on extra intermediate radii. See [log](compare_shear.txt). The maximum differences between grid solutions at matched $(s,t,\alpha)$ are below $8.8\cdot10^{-12}$ for Cartesian positions and $1.6\cdot10^{-11}$ for velocity components. The maximum difference of radial position derivatives is $3.7\cdot10^{-8}$ or less. The last three figures are absolute errors between the two approximations.

For the shape test use polar coordinates $(e,\theta)$ of $(|X|-1,-Z/k_0)$ and physical azimuth $\phi$. Both sampled maps have angular Jacobian $J=\partial(\theta,\phi)/\partial(t,\alpha)$ above $0.727$, volume determinant above $0.954$, cylindrical radius above $0.610$ and radial derivative $e_s$ at fixed $\theta,\phi$ above $1.72$ on the tested tori. Here $e_s=\det(X_s,X_t,X_\alpha)/(k_0 e |X| J)$ follows by the cylindrical volume element. This checks regularity and nesting at the sample points. The rigorous small-parameter embedding argument is [§9 of the proof](series_proof.md#9-global-geometry-and-euclidean-symmetry).

    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/sheared_example.py --level compare
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/compare_shear.py
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/elongated.py

The third command varies the angular cutoff in just the [rotational reference](elongated.txt). Both generated grids are regenerable from the indicated commands. Their digests appear next to the file names in the logs.
