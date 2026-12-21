# Evaluating the actual Taylor sums

**Evidence. Numerical, internally checked.** The prescription and qualitative convergence proof are in [quartic](quartic.md) and [its verification](quartic_proof.md). Here the computer follows the coefficient recursion. The [stronger-pressure figure](pressure_numeric.md) and [first quartic figure](quartic_numeric.md) instead solve the equations at a finite parameter. That distinction matters. In particular **degree twelve of the rotational series is inaccurate at the plotted thickness**. We do not know a certified radius containing any of these numerical parameters.

## Computation

Use $d=1/48$, $\delta=d\epsilon$, and the constants $a=24,\ c=2400,\ \kappa=-1/4,\ m=6,\ A_b=64$ of the first quartic example. The variable $v$ is the normalized radial variable of the formula. The code stores ordinary Taylor coefficients in $\epsilon$, with no factorials.

* [Taylor algebra](power.py) implements truncated polynomial multiplication, elementary functions and surface operators. The time grid uses Fourier differentiation and integration. The rotational scalar directional derivatives use integration by parts on the metric variation.
* [Reference](rot_coefficients.py) solves $t=\theta+e\sin\theta$ in the finite Taylor ring. At each degree $j$ the velocity from that ring supplies degree $j+1$ of the surface by the cumulative Chebyshev quadrature in (1). Products $b^2\zeta$ are taken before integration. No radial ODE is required for these steps.
* [Exterior](coefficients.py) uses the leading term in closed form. At later orders it forms exactly the sources of (2) on lower coefficients. Products and inverses here also use Taylor arithmetic. The only differential system left for each coefficient is the **linear** Green kernel in the recipe. It is evaluated numerically through its equivalent pair of linear integral equations below. This makes high-frequency growing exponentials unnecessary. The comparison at the end of the script separately solves the nonlinear equations for the given positive $\epsilon$.

In the code the unknowns are $U=d^2 u,\ H=d^2 h,\ Z=d^7 z$, and we write $P=d\,\epsilon^{-3}\zeta(\delta v) A(X_0)$. Thus
$$
   s=\delta(v+\epsilon^2 U),\qquad
   X=X_0+\epsilon^6 P U+\epsilon^7 Z.
$$
The two source coefficients are extracted with the last one and two formal powers retained before division. In detail let $Z_r=\epsilon^{-3}\zeta(\delta v)$ and $Q_r=Q(X_0)$, with $Z_s,Q_s$ those same functions at $v+\epsilon^2 U$. Write $dQ=(Q_s-Q_r)/\epsilon^2$ and $\Delta D,\Delta Q,\Delta n,\Delta E$ for the **surface** increments divided by $\epsilon^6$ at fixed $v$. Put $V_s=1+\epsilon^2 H$, $a_\alpha=d U_\alpha$, $F_*=c d^5$, $F_s=F_*(v+\epsilon^2 U)^4$, $\gamma=\gamma_0+\epsilon^5 g_\gamma$. The code extracts
$$
 \begin{split}
 f_j&=[\epsilon^{j+1}]\left\{
 d\left[\epsilon(\Delta n+\Delta E\,\gamma)+E_0 g_\gamma\right]-P_v U-P H\right\},\\
 g_j&=[\epsilon^{j+2}]\left\{\epsilon\Delta D-F_s V_s+F_*v^4+
    Z_s\left[(\epsilon^4\Delta Q-dQ)V_s-
                    \epsilon a_\alpha\overline{V^t J\gamma}\right]\right\}.
 \end{split}
$$
This avoids subtracting nearly equal floating point values before dividing by small powers. Each substitution of the unknown part of $\gamma$ in its own right side costs at least six further powers. The reference coefficients on $v\ge0$ are polynomials in $v$, of degree at most the order in $\epsilon$ before division. This follows inductively from (1), using $\chi=1$ there and the unit power of $\epsilon$ accompanying radial integration. Derivatives for shifting the profiles use the corresponding Chebyshev polynomials. The coefficients of $\zeta$ through degree two vanish on this interval, and its degree-three coefficient is taken from the [certified constants](shear_signs.txt), with the numerically extracted values reported separately.

For the scalar integral solve let $C=d^5\mathcal C,\ L=\mathcal L$ and let $\mathcal V$ denote integration from zero to $v$. Solve mode by mode for $H_j$:
$$
 \left(F_* v^4+4 F_*v^3\mathcal V-(LC)_k\mathcal V^2\right)H_j
                     =g_j+\mathcal V L f_j,\qquad
 U_j=\mathcal V H_j,\quad Z_j=\mathcal V(C U_j+f_j).
$$
This is (9) of the proof before changing to the two scalar variables. On geometric Gauss panels the forward integrals start at a positive cutoff and data below it are set to zero. At each nonzero harmonic include a constant residual and impose the prescribed terminal value. This residual should vanish with increased resolution. It is reported divided by $F_*$ in the column headed ‘mean jump’. The first harmonic of the homogeneous solve is tested against the explicit formula. At order $j$ the label Fourier cutoff is $(j+1)m$, by [the degree estimate](quartic_proof.md#4-convergence). Physical magnetic time has infinitely many harmonics and uses a separate numerical cutoff.

## Results and limitations

[Rotational comparison](rot_coefficients.txt) against the independent graph chart at 256 points in time, retaining through mode 96. Maximum absolute differences at the comparison nodes after order twelve are

| $\epsilon$ | position | $b$ | pressure | $\zeta$ |
|---:|---:|---:|---:|---:|
| $1/8$ | $2.3\cdot10^{-13}$ | $4.1\cdot10^{-13}$ | $2.1\cdot10^{-13}$ | $1.1\cdot10^{-10}$ |
| $1/4$ | $1.6\cdot10^{-9}$ | $2.8\cdot10^{-9}$ | $1.4\cdot10^{-9}$ | $7.3\cdot10^{-7}$ |
| $1/2$ | $9.3\cdot10^{-6}$ | $1.7\cdot10^{-5}$ | $8.2\cdot10^{-6}$ | $4.3\cdot10^{-3}$ |
| $1$ | $0.050$ | $0.087$ | $0.044$ | $22.2$ |

[Exterior comparison](coefficients.txt), through degree eight, using seven panels of twelve radial points, 176 time samples, retaining through time mode 64, and 24 labels per period. Here $\lambda_m=3.62114233$ and the lead kernel check on $H_0$ differs by $9.4\cdot10^{-12}$. At $\epsilon=1/8$ the maximum differences in $U,H,Z$ from the direct grid solve are $4.78\cdot10^{-7},3.25\cdot10^{-6},2.29\cdot10^{-11}$. At $\epsilon=1/16$ they drop to $1.08\cdot10^{-9},7.22\cdot10^{-9},5.09\cdot10^{-14}$. The errors in the physical label are $1.95\cdot10^{-11}$ and $5.45\cdot10^{-15}$. These two calculations share grid operations and are internal consistency checks.

[Direct qslib pass](check_coefficients.txt) on [Taylor sums](check_coefficients.py) with $\epsilon=1/10$ ($\delta=1/480$). Degrees 11 in the exterior unknowns, 16 in the rotational series, 13 in $P$. The reconstructed map uses the indicated products of these polynomials. This run uses extended precision on the reference, 240 time samples through mode 90, 28 labels per period and the same radial Gauss panels. In the rotational region the radial derivatives are taken by Chebyshev differentiation of the computed polynomials. Outside, invert the label on each line and use the analytic leading term and integrated higher coefficients to evaluate the first transverse derivatives. The [local qslib map](check_volume.py) differentiates in Cartesian coordinates at shifted time nodes. No finite-parameter nonlinear solve enters the test. On 14 tori with 3360 points each the maximum absolute divergence, force component and tangency errors are $1.33\cdot10^{-13}$, $2.00\cdot10^{-13}$, $3.68\cdot10^{-16}$. Relative force error against the tiny pressure gradient reaches $4.85\cdot10^{-8}$. On the outer torus the two-term QS residual is $2.10\cdot10^{-4}$ and triple-product residual $6.09\cdot10^{-6}$. The joint Killing defect is $9.72\cdot10^{-7}$ and the field-only measurement $1.25\cdot10^{-12}$. At this size the latter is particularly sensitive to noise. The proof of nonzero defect is analytical, and quantitative visualization is better on the [larger example](pressure_numeric.md).

## Commands from the repository root

    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/rot_coefficients.py --degree 12 --nt 256 --kt 96 --panels 7 --order 24 --eps .125 .25 .5 1.
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/coefficients.py --degree 8 --nt 176 --kt 64 --na 24 --panels 7 --order 12 --batch 3 --eps .125 .0625
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/check_coefficients.py --degree 11 --nt 240 --kt 90 --na 28 --batch 2 --inner-order 36 --precision --eps .10

