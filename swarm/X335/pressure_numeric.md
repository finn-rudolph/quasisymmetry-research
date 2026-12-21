# Higher-pressure illustration of the same one-series formula

**Numerical, internally checked.** This is the suggested physical illustration. It keeps all the geometry, angle conventions, last surface, domain and caption of [the first quartic example](quartic_numeric.md). The pressure drop increases by a factor of about eight and the measured field-only Killing defect by a factor of about twenty. The first example retains slightly higher absolute accuracy. The qualitative [theorem](quartic.md) applies to all sufficiently small $\delta$ with fixed constants. We have no certified radius encompassing either plotted value. Both numerical examples solve the equations directly by collocation.

![Physical surfaces and field lines, pressure and transform, sections, and line averages](pressure_surfaces.png)

[PDF](pressure_surfaces.pdf) · [plot](plot_shear.py) · [generator](pressure_example.py) · [analytic recipe](quartic.md) · [analytic proof](quartic_proof.md).

Use $\delta=1/48$, $a=72,\ c=48000,\ \kappa=-1/5,\ m=6,\ A_b=96$. In the physical volume variable $r$ the only changed prescriptions are
$$
          Y=-\chi'(v)/32,\qquad
          D_T=1000 r^4\chi(v)+Y(HD)(X_K(r))-Y^2/5,\qquad
          s(\delta,\alpha)-\langle s(\delta,\cdot)\rangle_\alpha
                                      =\cos(6\alpha)/1152 .
$$
Here $v=r/\delta$ in the first two equations and the last uses $(r,\alpha)$ as arguments. The minimum terminal label exceeds $0.01987$. The domain stops at $s=0.01875$ as before. In units where both axis radius and field there equal one, the pressure drop is $0.0030210$. The peak transform magnitude is $1.08966$. The departure remains small. The last surface has a peak-to-peak outboard radius variation $0.00263008$ and a line-average variation $0.00493916$ about a mean of $1.31788$. See [plot log and hashes](plot_pressure.txt).

## Reproduction

From the repository root run

    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/pressure_example.py
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/pressure_example.py --check
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/plot_shear.py --pressure
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/pressure_example.py --level compare
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/pressure_example.py --compare

The plot command generates its grid if absent. For the [plotted grid](pressure_example.txt) use eight panels of twelve radial nodes, 30 samples through harmonic $11\times 6$ per period, and 176 times through mode 68. The [comparison grid](pressure_compare.txt) uses eight panels of fourteen nodes with a different geometric ratio, 34 samples through harmonic $12\times 6$ per period and 192 times through mode 72. Both logs give the sha256 of the cached grids. At high harmonics the radial Cauchy calculation amplifies roundoff. In particular the maximum absolute force error at all collocation points including the final panel reaches $2.48\cdot10^{-11}$ on the finer grid, compared to $5.16\cdot10^{-12}$ on the plotted grid.

The [comparison on true leaves](compare_pressure.txt) gives maximum differences below $2.36\cdot10^{-12},4.41\cdot10^{-12},4.52\cdot10^{-9}$ for Cartesian components of $X,B,X_s$ and $6.0\cdot10^{-15}$ for the magnitude of the selected waveform coefficient. The sampled geometric minima of cylindrical radius, angular Jacobian, determinant and eccentric radial derivative exceed $0.618,0.736,0.936,1.687$, respectively. Both grids sample the same rotational reference. See [the method](shear_numeric.md) for the radial graph and tests.

The [qslib pass](pressure_check.txt) on 17 flux tori, each with 5760 points, gives maximum absolute divergence $2.36\cdot10^{-12}$, force component $2.15\cdot10^{-12}$, tangency error $3.75\cdot10^{-16}$, and maximum relative force error against the pressure gradient $5.62\cdot10^{-11}$, rounded up. On the outer torus the two-term QS residual is $0.0647$ and the triple-product residual $0.00804$. The joint Killing defect is $0.0010616$ and the field-only defect $4.0172\cdot10^{-5}$. The monotonicity and non-QS claims on all leaves of the analytic family come from the proof. Neither is inferred from sampling.

