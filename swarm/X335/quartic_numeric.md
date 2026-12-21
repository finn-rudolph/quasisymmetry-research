# Physical illustration of the single-parameter series

**Numerical, internally checked.** This is a finite-parameter realization of the equations in [the paper recipe](quartic.md). The [proof](quartic_proof.md) establishes the claims for sufficiently small $\delta$. Its radius bound is qualitative. The finite parameters here illustrate a continuation. The plots and diagnostics are separate from the proof.

![Cutaway, pressure and transform, sections, and variation of both radius and line average](quartic_surfaces.png)

[PDF with vector sections and type](quartic_surfaces.pdf) · [plot](plot_shear.py) · [generator](quartic_example.py) · [sampling](leaves.py) · [qslib check](check_volume.py).

**Suggested caption.** Smooth loss of rotation symmetry outside a sheared axisymmetric equilibrium, evaluated numerically. Lengths are in units of the magnetic axis radius. (a) True-scale cutaway of three magnetic surfaces with white magnetic field lines. (b) Pressure relative to the edge and magnitude of the rotational transform. Shading marks the active rotational interval and the exterior. The dashed line marks the join. (c) Sections at three physical azimuths show the axis and surfaces with $\psi/\psi_1=1/9,4/9,7/9,1,1.12,1.18,1.225$. (d) For the three exterior tori, radius and magnetic-time average $\mathcal W$ of $|B|^4$ on the line crossing the outboard midplane at azimuth $\phi$. Each $\Delta$ subtracts the mean over $\phi$ on that torus. The line average would be independent of $\phi$ under angular quasisymmetry for these varying-strength lines.

## Parameters

Use $L=\psi_1=1/12,\ \delta=L/4,\ a=24,\ c=2400,\ \kappa=-1/4,\ m=6,\ A_b=64$. In unscaled radial coordinates $r=\delta v$, this amounts to
$$
   Y=-\chi'(v)/96,\quad D_T=50 r^4\chi(v)+Y(HD)(X_K(r))-Y^2/4,
   \qquad s(\delta,\alpha)-\langle s(\delta,\cdot)\rangle_\alpha
                                     =\cos(6\alpha)/1728.
$$
Here the last argument pair is $(r,\alpha)$. The domain stops at $s=0.9\delta=0.01875$, below the minimum terminal label $0.020189$. Pressure drops by $0.00038491$ from the axis, and the peak $|\iota|$ is $1.02762$. This is a low-pressure example, with an arbitrary additive pressure offset. The small departure has six periods. The last surface has a peak-to-peak outboard radius change of $0.00154489$, and the time average of $|B|^4$ varies over a range of $0.00284732$ around a mean of $1.30440$. The angle for displaying both quantities is obtained separately for each closed line by locating its outboard midplane crossing. [Plot log and hashes](plot_quartic.txt).

## Reproduction and checks

From the repository root run

    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/quartic_example.py --level compare
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/quartic_example.py --level compare --check
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/plot_shear.py --quartic --level compare

The last command alone also generates the grid if absent. For the other discretization and the cross-check use

    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/quartic_example.py
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/quartic_example.py --check
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/quartic_example.py --compare

The grid method evaluates the equilibrium equations directly. It does not truncate a Taylor series in $\delta$. It uses the [rotational graph](shear_numeric.md#changes-in-the-graph-equations) and the [exterior volume equations](volume.md), with $F=50r^4$ and the scalar preconditioner using $\nu=-F'+\zeta QF$. The code's independent variable named v on the exterior is the **unscaled** $r$ in the recipe. In particular its label shift, radial derivative of the shift and embedding remainder equal $\delta^3u,\delta^2 h,\delta^7z$ in the recipe. The [plotted grid](quartic_compare.txt) uses nine geometric panels with fourteen Gauss nodes each, 32 angular samples per field period through harmonic $11\times 6$, and 192 time samples through mode 64. The [other grid](quartic_example.txt) uses eight panels with twelve nodes, 30 samples through harmonic $10\times6$, and 176 times through mode 68. These logs include sha256 for the scratch arrays. The radial grid stops short of the join, setting the flat data below it to zero. The tiny numerical harmonics near that end cannot establish or refute the analytic statement on all leaves.

The [check on the plotted grid](quartic_check_fine.txt) uses local Cartesian differentiation via qslib on 17 flux tori with 5760 points each. The largest absolute errors are $1.37\cdot10^{-13}$ for divergence, $1.18\cdot10^{-13}$ for force components and $4.08\cdot10^{-16}$ for tangency. The relative force error against the small pressure gradient reaches $4.93\cdot10^{-11}$. On the outer torus the two-term QS residual is $0.0587$ and the triple-product residual is $0.00462$. The joint Killing defect is $0.00056994$ and the field-only defect is $1.9461\cdot10^{-6}$. The [other qslib run](quartic_check.txt) has maximum absolute divergence and force errors of $1.57\cdot10^{-12}$ and $6.22\cdot10^{-13}$, respectively. See [the method](shear_numeric.md#checks) for the time oversampling and transverse jets.

The [comparison](compare_quartic.txt) evaluates both at the same $(s,t,\alpha)$, including intermediate radii. Maximum differences in Cartesian components of $X,B,X_s$ are below $5.86\cdot10^{-12},1.05\cdot10^{-11},2.05\cdot10^{-8}$, respectively. The selected waveform coefficient differs in absolute magnitude by less than $3.47\cdot10^{-14}$. Both sampled maps have angular Jacobian above $0.730$, cylindrical radius above $0.620$, volume determinant in true label coordinates above $0.940$, and eccentric radius derivative at fixed angles above $1.70$ in the [shape test](shear_numeric.md#resolution-and-shape-checks). The maximum positive pressure increment on the plotting grid was below $7\cdot10^{-21}$, within numerical noise near the flat entrance. Strict monotonicity in the analytic theorem uses a weighted estimate there.

