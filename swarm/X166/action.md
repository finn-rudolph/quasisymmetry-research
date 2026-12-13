# Replacing pair winding with a return-map integral

**X166 CLAIM.** The pair estimator in [target §5](target.md#5-paired-numerical-controls) made the correction too noisy for very small errors. Here is an alternative with smooth integrands on a known section. It uses just the boundary curve and the field, with no interior surfaces as inputs. The action construction is classical. Compare [Hutchings, *Mean action and the Calabi invariant*, (1.1)–(1.3)](https://arxiv.org/pdf/1509.02183#page=2), for a disk map rotating near the boundary, and [Bechara Senior, *Asymptotic action and asymptotic winding number*, §1](https://arxiv.org/pdf/2003.05225#page=1) for relations with winding for maps supported in the interior. We give a direct argument here with the actual boundary return, units and winding lift.

Take [the section setting of the target correction](target.md#1-formula). Write $\omega=d\lambda$, $\Phi_c=2\pi\psi_c$. Assume a smooth return on the disk, regular nested tori to the boundary and bounded transform smooth off the axis. Let $P$ here denote the physical section **return map** after $h$ full geometric turns. On the oriented boundary take
$$
 A(x)=\int_{x}^{Px}\lambda
$$
along the boundary in the lift defined by the actual trajectory. Use angular winding about the moving axis in the periodic frame fixing the marking. Include all signed turns. Do not replace the arc by the shortest one or integrate along a chord. The formula is
$$
 \boxed{\displaystyle
 \bar\iota=\frac{\oint_{\partial\Sigma} A\,\lambda -
                         \int_\Sigma P^*\lambda\wedge\lambda}
                        {h\Phi_c^2}.}
 \tag{1}
$$
Only $P$, its first derivative and one boundary lift are needed in addition to the section and flux density. The derivative with respect to the starting point is the **fixed geometric end-section** derivative. These data already occur in a physical trajectory calculation. The result is unchanged by adding an exact differential to $\lambda$. Using this number in [target (2)](target.md#1-formula) yields a bound with explicit dependence on the requested $N$.

## Proof

The return preserves $\omega$. On the disk take $dS=P^*\lambda-\lambda$, possible by closedness and simple connectivity. On the boundary $dA$ is the same differential, so choose the additive constant to make $S=A$ there. Stokes gives
$$
 \int_\Sigma S\omega
 =\oint_{\partial\Sigma}A\,\lambda-\int_\Sigma P^*\lambda\wedge\lambda .
$$
In the flux coordinates $(\psi,u)$ of [target §2](target.md#2-why-the-correction-is-valid) one has $P(\psi,u)=(\psi,u+2\pi h\iota(\psi))$. On the punctured disk $\lambda=\psi\,du+df$ since the difference is closed and has zero integral around each level. On the boundary the lifted arc in this angle goes from $u$ to $u+2\pi h\iota(\psi_c)$ by the marking. The formula
$$
 S=2\pi h\left[\psi\iota(\psi)+\int_{\psi}^{\psi_c}\iota(s)\,ds\right]+f\circ P-f
$$
has the right differential and boundary values. On every circle the last two terms have zero mean when summed. Integrate on $\psi\ge\epsilon$ and let $\epsilon\downarrow0$ using boundedness of $S$ and $\iota$. The result is $8\pi^2 h\int_0^{\psi_c}\psi\,\iota(\psi)\,d\psi=h\Phi_c^2\bar\iota$. This also proves gauge independence. The two terms in (1) are separately gauge dependent. A useful check is rigid rotation in circular flux coordinates with $\lambda=\psi\,du$. The area term then vanishes and the answer is the signed number of turns per toroidal circuit.

## Test from a boundary curve

[Implementation](action.py). Use the same eight reference fluxes as [the flux moment controls](target.md#5-paired-numerical-controls). Prepare a test boundary by converting only the fitted **outer** section to a table of radial distances $\rho(\xi)$ at uniform scaled polar angles. Define $\xi=\arg((R-R_0)+i Z/k)$, where $R_0$ is the axis position and $k<0$ the signed ratio of the linear ellipse. These parameters set a coordinate system. The input to the numerical bound is the physical field and that table. No transform, boundary angle labels, prescribed flux, interior surface or interior Boozer data enter this calculation.

1. Use the star-shaped section $R-R_0=t\rho(\xi)\cos\xi,\ Z=k t\rho(\xi)\sin\xi,\ 0\le t\le1$. The positive area weight is $|k|t\rho^2\,dt\,d\xi$ and the flux weight includes $B_\varphi$. Use Gauss quadrature in $t$. Compare section flux with boundary circulation of [the radial primitive](target.md#1-formula). For this primitive the boundary density $\lambda(\partial_\xi)$ uses no angular derivative of $\rho$. Take $\psi_c$ from this boundary mean.
2. Trace two full turns, including the boundary points and the axis. Lift the boundary displacement relative to the axis, cross-check decimation, and check consistency of the ending radius with the boundary interpolant. Fourier integrate the boundary density along each arc including its mean term. For the area integrand use $[(P^*\lambda)_Z\lambda_R-(P^*\lambda)_R\lambda_Z]\,dZ\wedge dR$, with positive $dZ\wedge dR$ in this frame. Repeat (1) after adding $(\psi_c/(2\langle\rho\rangle))\,dR$ to the primitive. Keep the original primitive for the actual cost correction.
3. Use the same interior quadrature and trajectories for the [target-specific volume estimate](target.md#1-formula). Then independently evaluate the reference by fitting **six** interior Gauss tori in flux, using the same source field and the angular calculation of [the pilot](pilot.md). Test the correct and deliberately wrong helicity. As before this does not certify the existence of tori or exclude numerical integration error.


## Results and checks

**Numerical CLAIM, float64.** [First two grids](action.json), [log](action.txt) and [summary](action_summary.txt). [Third grid](action_check.json), [log](action_check.txt) and [summary](action_check_summary.txt). The target-specific score here is the square root of the right side of [target (2)](target.md#1-formula), with $\bar\iota$ supplied by (1) on the boundary and geometric section. The table gives maxima of absolute differences or ranges across the eight cores. All digits are empirical and the last few are sensitive to roundoff.

| Angles × radial nodes, panels per period | Max $\bar\iota$ error vs 6 tori | Max change of gauge | Max relative boundary return defect | Score / true matched RMS | Score / wrong-target RMS, testing that target |
|---|---:|---:|---:|---:|---:|
| 16 × 6, 256 | $1.95\,10^{-5}$ | $2.29\,10^{-5}$ | 0.00678 | 0.991–1.147 | 0.972–0.997 |
| 32 × 9, 448 | $2.95\,10^{-7}$ | $4.86\,10^{-8}$ | 0.000302 | 0.991–1.000 | 0.971–0.997 |
| 72 × 10, 512 | $6.99\,10^{-11}$ | $2.74\,10^{-12}$ | $3.10\,10^{-7}$ | 0.991–1.000 | 0.971–0.997 |

On the third grid the estimated $\widehat N$ was within $6.29\,10^{-5}$ of the intended integer. The estimate of section flux was within $3.8\,10^{-12}$ relative of its input to the boundary generator. The minimum relative squared norm retained in the second column after projection was 0.561. The largest winding increment was 0.883 radians or less. Decimating these increments by two changed the lifted totals by less than $2.5\,10^{-14}$. The normalized area term in (1) had absolute size $6.26\,10^{-6}$ to $0.000361$ to rounding. Dropping it would give the wrong transform weight even with a well-resolved boundary.

The first grid violated the expected inequality on a matched example. Refinement corrected the discrepancy and improved the weighted transform over the [pair calculation](target.md#5-paired-numerical-controls). Part of the reason is the use of a smooth geometric area quadrature instead of pairing three rings. These data make the return-map formula a promising check, without establishing a trustworthy bound for an inaccurate boundary, a generic coil field or a section with islands.

~~~sh
SW_THREADS=4 SW_TIMEOUT=2100 swarm/sw run X166 -u swarm/X166/action.py
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/action.py --summary
SW_THREADS=4 SW_TIMEOUT=2400 swarm/sw run X166 -u swarm/X166/action.py --grid 1 72 10 512 --out action_check.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/action.py --summary --out action_check.json
~~~

