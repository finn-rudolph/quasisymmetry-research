# X139 result

No mathematical GAP found. No changes to frozen statements proposed.

| Assigned statement | Result |
| --- | --- |
| `QS.no_threefold_over_position_surface` | Proved. The valuation and field arguments exclude all five boundary directions. |
| `QS.TStar.Grading.lineFactor_coefficients` | Proved. The centered row coefficients and the imaginary coefficient determine both factors through degree six on both lines. |
| `QS.TStar.Grading.lineFactor_axis` | Proved. All nine real parts vanish and all nine imaginary parts are explicit rational multiples of one polynomial. |

## Surface-fibre exclusion

The projective boundary calculation uses the frozen velocity-boundary theorem. On a conic chart the derivation scaled by a reciprocal maximal velocity preserves the chart and the prime defining its centre. The residue field is algebraic over the positions. Descent of its tangent field and a logarithmic-derivative argument leave the antidiagonal and the two coordinate axes. [Main theorem](../../lean/QS/Proofs/ThreefoldDominance.lean), [boundary classification](../../lean/QS/Proofs/ThreefoldFibreBoundary.lean).

**Antidiagonal, M148 Prop. 2.** The velocity trace gives a quadratic normal form. In weights $(1,1,2,3)$ for $(a,u+v,u-v,\eta)$, row zero controls $\eta$ at a new pole of $a$. Its first-order specialization over dual numbers gives $-8M^4t^2cd(c+d)=0$, where $M$ is nonzero. The original tangent field excludes $c+d=0$. This replaces the nine-row membership step of M160 §3. [Pole argument](../../lean/QS/Lib/ThreefoldFibreAntidiagonalPole.lean).

**Axes, M148 Prop. 3.** Put $x=1/v$ and $q=a/v$ for the polar velocity $v$, interchanging $u,v$ on the other axis. Compare $q$ with a square root of $x$ in the algebraic closure. When $q/\sqrt{x}$ lies in the maximal ideal, the quadratic coefficient forces the exceptional slope. Otherwise $W=x/q^2$ is regular. The quadratic row and the cubic combination of the two frozen seed rows give a single cubic differential equation for the nonpolar slope, including at residue $W=0$. The logarithmic-derivative obstruction excludes it. This calculation handles all three Newton bands. The six M152 reductions also have a separately checked differential consequence. At the exceptional slope, $t$ times the square of the nonpolar position is constant. If $a$ were algebraic over the positions, the field equations would force time constant. At a pole of $a$, the isolated-direction equations or the coefficient $58t^2cd$ then give a contradiction. [Two-row argument](../../lean/QS/Lib/ThreefoldFibreAxisPole.lean), [exceptional case](../../lean/QS/Lib/ThreefoldFibreAxisExceptionalPole.lean).

**Affine lines, M148 Props. 4–6.** The corrected velocity sum is regular at every pole, hence algebraic over the positions. The position tangent equations give a line and the frozen boundary roots determine its two possible slopes. Let $p=cd$, $\kappa=(\omega_F-4)/12$, $z=p-\kappa/(2t)$, and let $s_0$ be the sum of the two intercepts. Linear projection onto the constant and linear coefficients in $a$ gives two derivations $\zeta,\xi$ on the relative algebraic closure of the positions. The coefficient of $a$ in the frozen velocity trace gives $\xi(ps_0)=-ps_0/2+b$. For nonconstant $z$, the forcing $b$ is quadratic in $1/t$ over the algebraic $z$-curve. Subtracting a quadratic particular solution leaves $B$ with $\xi(B^4/t)=0$. At a pole of time this bounds the two logarithmic velocities and the derivative of their sum. Multiplying the order-zero velocity trace by $t^{-3}$ leaves the nonzero residue of $4\delta^2cd$. This scalar argument replaces the coupled system (5.1) and its Puiseux growth analysis. [Scalar equation](../../lean/QS/Lib/ThreefoldFibreLineExpansion.lean), [time-pole argument](../../lean/QS/Lib/ThreefoldFibreLineExclusion.lean).

**Constant $z$.** The $\zeta$-equation determines $ps_0$. Substituting into the scalar $\xi$-equation gives a quadratic in the free position. The middle coefficient forces $h_F\omega_G=\pm\delta\kappa t$. Time transcendence gives $\kappa=\omega_G=0$. An outer coefficient then gives $8tcd+3=0$ although $cd=z$ is a nonzero constant. [Constant-product argument](../../lean/QS/Lib/ThreefoldFibreLineConstant.lean).

## Collision factors

The proof specializes X125’s formal pivot and centered-row comparisons. The imaginary jet separates the two factors. The degree-six calculation works for every $K$. On $g=K=0$, the common imaginary factor at $t=1$ is

$$4(c-d)X^3-6(\ell_{GG}+\omega_G^2)X^4.$$

The axis-series theorem applies to any nonzero $c,d$. On the first prescribed line it gives the requested cubic coefficient $18$. [Assigned statements](../../lean/QS/Lib/CollisionLineFactors.lean), [axis-series theorem](../../lean/QS/Lib/CollisionLineFactorsAxis.lean).

## Checks

The cubic comparison submitted at `a251643` failed. Its expected coefficient omitted one factor of time. The corrected prefactor is $t^2cd$ on both axes. The complete corrected comparison passed locally using kernel-checked lists filtered from the frozen source words.

At `f4d654d` the full project built and Lean audited 95,439 declarations. Each of the three assigned statements depends only on `propext`, `Classical.choice`, and `Quot.sound`. The checker classified both `QS.ThreefoldDominance.proof` and `QS.CollisionBoundaryOrders.proof` as proved. For `QS.N.proof`, it listed the other lanes’ three open dependencies, `CurveNoPoleI`, `CurveNoPoleII`, and `NineRowsGenericFibre`.

The sole failure in that run was the missing comment explaining the cubic comparison’s heartbeat allowance. The final commit adds the comment. Reproduce the full check with `swarm/sw lean X139 lean/check.sh` from the worktree root, setting `SW_TIMEOUT=3600` for the axiom scan.
