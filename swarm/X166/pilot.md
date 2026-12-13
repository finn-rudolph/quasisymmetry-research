# Radial prediction on archived harmonic fields

**Numerical CLAIM.** Float64, two numerical resolutions, no interval bounds. [Scalar evidence and matrices](pilot.json), [full run log](pilot.txt), [summary program](pilot.py), [surface reconstruction](trace.py), [field evaluator](sources.c). The quantity under test is the dimensionless [two-term RMS $E$](diagnostics.md#1-what-the-two-term-objective-measures). This is a test of a proposed **diagnostic**. The fields were already available before this test.

## What improved and what did not

Test the [degree-five fit](diagnostics.md#2-a-possible-diagnostic-for-a-missed-peak) with exactly three input surfaces at the Gauss points in $t=\psi/\psi_c$. With $x=\sqrt t$, hold out $x=0,0.12,0.5,0.8,0.9,1$ and separately $1.1,1.2$. The axis is evaluated as a limit. For comparison use the same samples for (i) a quadratic vector fit in $x$ with no regularity constraint, (ii) a scalar quadratic interpolant to $E$ in $t$ clipped below at zero and (iii) linear interpolation in $x$ with constant extrapolation.

In the table, $S$ is the largest **sampled** $E$ at $x\le1$, including the three inputs. $T$ is the largest of the three inputs, $F$ the maximum of the fitted norm over the whole core. The last three columns give $\|\widehat E-E\|_{\ell^2}/\|E\|_{\ell^2}$ in **percent** on the indicated controls, from the finer resolution. The vector and linear comparators and the coarser resolution are in the evidence files.

| Field | $S$ | $S/T$ | $F/T$ | Disk fit, inside | Scalar, inside | Disk fit, outside |
|---|---:|---:|---:|---:|---:|---:|
| QA0 | $2.341\,10^{-4}$ | 1.026 | 1.026 | 0.01 | <0.01 | 0.13 |
| B2 | $1.289\,10^{-6}$ | 1.289 | 1.206 | 5.30 | 11.67 | 17.81 |
| W15 | $1.254\,10^{-7}$ | 1.208 | 1.202 | 0.42 | 8.83 | 2.84 |
| W075 | $9.487\,10^{-9}$ | 1.179 | 1.178 | 0.07 | 6.07 | 0.43 |
| W0375 | $2.022\,10^{-9}$ | 1.060 | 1.060 | <0.01 | 0.74 | 0.03 |
| QH0 | $1.832\,10^{-3}$ | 1.004 | 1.004 | <0.01 | <0.01 | <0.01 |
| H1 | $6.874\,10^{-5}$ | 1.042 | 1.042 | 0.01 | 1.05 | 0.05 |
| QW | $3.180\,10^{-6}$ | 1.275 | 1.275 | 0.06 | 23.12 | 0.08 |

* The fit caught a rise missed by the three samples, notably for QW. Its estimate of $S$ was within 0.5% for seven cases, low by 6.47% for B2. Simply extrapolating the scalar can be competitive on the smooth QA0 and QH0 controls.
* **All eight sampled peaks were at an endpoint.** Just evaluating the axis and core edge found all of them. No guarantee covers peaks between samples. The usual Landreman–Paul radial set already includes the magnetic axis and the outer boundary. A selected internal core boundary may fall between those surfaces.
* The fit is less trustworthy further out. On B2 the error at the two larger radii grows to 17.8%. The small-error fields also give a warning about angular resolution. The derivative weights amplify high toroidal modes. For W0375, at $x=0.3357$, restricting $U$ to $m\le8,\ |n|/P\le12$ discards about 98.6% of its **squared norm**. The missing fraction for B2 at $x=0.9$ is about 48.6%. This restriction is a test filter, not the angular grid of a named study. These extreme fractions concern two tiny residuals from one family of source fits. No general fraction is inferred for coils or a VMEC equilibrium.

## Inputs

[CASES](trace.py#L24) gives the exact files, [M13](../M13/result.md) their history and [L1](../L1/NOTES.md#L64) the field model. The QA0 and QH0 controls are Neumann source **fits** to boundaries of precise QA and QH configurations. B2, W15, W075 and W0375 are descended from the QA fit and H1, QW from the QH fit. These six were optimized in other lanes using field-line strength objectives. They are not the published equilibria of Landreman & Paul. There are only two related groups here, without an independent blind test. Each source array has its SHA-256 in [pilot.json](pilot.json).

The reference surface is fixed separately for each field, by an outboard distance at cylindrical longitude zero of $\rho_{\rm ref}\Delta$ from the actual axis. $\Delta$ is the archived reference distance. The QA choices are 0.30, 0.30, 0.15, 0.075, 0.0375 respectively, with 0.125 for all three QH controls. H1 was optimized over a larger region. Compute $\psi_c$ from that surface. The sampling coordinate $x$ subsequently used here is a **flux radius**. The original launch coordinate $\rho$ is geometric. Do not identify their powers or compare these fields as a fixed-equilibrium series. M13's reoptimization, integration errors and residual norms differ from this experiment.

## Numerical method

The scalar potential is $\Phi=G\varphi+\sum_j c_j/|\mathbf x-\mathbf y_j|$ with the archived signs and rotations, $G=1$, geometric longitude $\varphi$, period count $P=2$ or 4. It is harmonic away from the sources and the singular vertical line. Evaluate the orthonormal cylindrical components and their $R,Z$ derivatives analytically.

1. Solve the symmetric half return for the axis. Integrate $d(R,Z)/d\varphi=R(B_R,B_Z)/B_\varphi$ together with its two first variations by DOP853 on $[0,\pi/P]$. Use the branch $0<\iota<P/2$ of the elliptic return. Parameterize the section at zero by $R$ even and $Z$ odd Fourier series in $\theta_0$. Solve for their coefficients and $\iota$ by Newton iteration. Impose the same parity at $\pi/P$ in the shifted angle $\theta_0+\iota\pi/P$, with the launch or flux constraint. By reflection, exact such parity gives a full period with rigid angular advance. Solve for the first $M$ angular orders on $2M+1$ section nodes and recheck on $4M+3$. This method can fit a single irrational or rational surface without relying on ergodicity of one line.
2. Compute $2\pi\psi$ by integrating $B_\varphi\,dR\,dZ$ over the star-shaped section using a polar fan about the magnetic axis. Use the signed boundary variation of this integral as the Newton derivative. Differentiate the final truncated surface solve in $\psi$ to check $B_\varphi(Z_\psi R_{\theta_0}-R_\psi Z_{\theta_0})=1$ on the section. This constraint is required for the straight-line angular coordinate to be a flux angle. Its numerical error is reported as Jerr.
3. Use $\phi=\Phi/G$, $\theta=\theta_0+\iota\phi$ as Boozer angles. The potential has constant periodic part zero on the symmetry section **only at the symmetry crossings**. Away from these, $\phi$ need not be zero at $\varphi=0$. The construction labels lines with $\theta-\iota\phi=\theta_0$, so it does not require that equality. In vacuum $\mathbf B^\flat=G\,d\phi$. The derivative along a line in $\phi$ is $L=G\mathbf B\cdot\nabla b/b^2$ when applied to $b$. Evaluate
$$
 Kb=L+(N-\iota)(b_{\theta_0}-L\phi_{\theta_0}),\qquad
 \frac{d\phi}{d\varphi}\bigg|_{\theta_0}=\frac{R b^2}{G B_\varphi}.
$$
The $\theta_0$ derivatives on the right are at fixed geometric longitude and come from the variational equations. The second formula supplies the integration weight on the shifted domain. The determinant from $(\theta_0,\varphi)$ to $(\theta,\phi)$ is exactly that derivative. The half-period integral of even products gives the full flat angular average by symmetry. For $x=0$ use the axis alone with $K b=L$ and the limiting measure.
4. Compute $E$ from $U=-Kb/(b^2\|1/b\|_2)$ directly, with no Fourier truncation of the derivative. Separately project $U$ on the orthonormal sine basis up to $m=14$, $|n|/P=72$ off the target line. The handedness is the one in the archived metadata, $N=0$ or $+4$. Check it against the Fourier derivative of $1/b$. For comparison with [M13's convention](../M13/spec3.py#L85), lowB uses the norm of the off-target cosine amplitudes of $b/B_{00}$ up to $(8,5)$ in period units, omitting the usual $1/\sqrt2$.


## Checks and limits

The two resolutions use $M=18,24$, toroidal panels per half period 144, 200, flux quadrature orders 9, 14, DOP853 relative tolerances $5\,10^{-13}$ and $4\,10^{-14}$, absolute tolerances 0.02 times those, and stopping thresholds for the largest Newton residual $5\,10^{-13}$ and $1.5\,10^{-13}$. All numbers are numerical. The thresholds and the following observed changes are **not** error bounds.

* Across the axis and 80 nonzero surfaces the largest relative change in $E$ is $8.0\,10^{-6}$ rounded up. For the projected coefficient vector the largest change relative to $E$ is $3.12\,10^{-4}$. Largest change in fitted surface transform is below $8\,10^{-12}$. The fine section area check is within $1.11\,10^{-8}$, dense midpoint parity indicator below $2.3\,10^{-12}$, and integrated weight within $10^{-13}$ of one. The maximum discrepancy between direct and spectral derivatives is below $3.85\,10^{-4}$ relative to $E$. Absolute deviations of the projected fraction of $E^2$ from one are below $6.4\,10^{-7}$. See the per-field [log](pilot.txt) for resolution differences, especially W0375. The earlier smaller [smoke test](smoke.txt) used a shorter angular box and missed as much as 9% of the derivative energy on its nine checks, motivating the increased truncation.
* [Winding checks](winding.txt) use both resolutions at $x=0.12,0.5,1$. Reconstruct the first poloidal harmonic of $v$ with $|n|\le72P$ on 1024 panels per period. The column minloop is the lower estimate of its modulus normalized by $\|v\|$, including the longitude interpolation guard for the truncated series in [the winding test](helicity.md#1-a-test-on-one-resolved-torus). It does not bound Fourier truncation. The winding is 0 for the QA cases and $-4$ for the QH cases. On the 24 checks $E_N/(P H_1/2)\le0.519$ for the matched target. Switch from $N=0$ to $+2$ for QA or from $+4$ to 0 for QH. Recomputing the two-term RMS directly gives ratios between 2.000 and 2.067 for this deliberately wrong target, consistent with (W). Maximum relative change in the wrong-target value and $H_1$ across resolutions is below $1.3\,10^{-9}$. This checks units, periods and diagnostic behavior in well-separated cases, with no test near a phase change.
* No proof of invariant tori, nested filling, convergence, optimality or machine realizability is implied. The two resolutions share software and inputs. Oscillations between check points, angular aliases and roundoff are possible. A small residual here says nothing quantitative about losses, currents, coils or stability. In particular, estimates at fields optimized for changing radii cannot establish the existence or value of a universal minimum error.
* A different numerical method, M13's long-line fit, has five matching launches. Restrict the archived amplitudes to the same $(8,5)$ box. For B2, W15, W075, W0375 and QW at $x=1$, the largest relative difference in lowB is 1.16% rounded up, the largest absolute transform difference below $1.6\,10^{-9}$. See [comparison](winding.txt#L1). H1 has no record at $\rho=0.125$, and the two original sources are different fields from the archived optimizations.

## Reproduction

From the repository root run one command at a time. The first two write the JSON evidence and print the corresponding text records. The third reprints the summary. The optional fourth command replays the initial short angular box in [smoke.json](smoke.json) and [smoke.txt](smoke.txt). It is superseded for all quantitative conclusions by the paired study.

~~~sh
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/pilot.py
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/winding.py
SW_THREADS=1 swarm/sw run X166 swarm/X166/pilot.py --show
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/trace.py B2 W15 QW --preliminary --radii 1.2 1 0.5
~~~

The script compiles [sources.c](sources.c) with GCC, OpenMP and native optimization in a temporary directory here. Floating-point summaries can vary with the build. In the [data](pilot.json), weighted_gram is the Gram matrix of the six rows of fitted coefficients in the angular norm, before flux integration. coefficient_norms additionally divides row $j$ by $\sqrt{1+j}$ for the integrated contribution in isolation. Peak always denotes the sampled peak unless marked predicted. The exact target and field metadata are in [trace.py](trace.py).


## Replaying the fields without the original optimizer archives

The swarm directory ignores NPZ files. [source_tables.json](source_tables.json) is a record of the input **fields**, keeping just the locations, strengths and circulation needed here. This avoids requiring the full archived optimizations for a clean checkout. [trace.py](trace.py) reads these inputs automatically when an NPZ is absent. Metadata such as axis guesses and handedness still come from the M13 text records named in CASES.

[source_tables.py](source_tables.py) stores the archive ID from the pilot as provenance and also checks the SHA-256 of the concatenated unexpanded locations, weights and circulation in row-major little-endian binary64. [Verification](source_tables.txt) gave identical input arrays, expanded sources, axis and transform when both formats were present. The numerical base edge $E$ values were reproduced with zero reported relative difference for all eight fields. The comparisons do not verify any equilibrium outside this model.

~~~sh
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/source_tables.py
~~~

To regenerate this input table from all eight original M13 archives on the workstation, append the switch --capture. This will also check the input archive hashes against the pilot. Without that switch the program tests the table without changing it.

