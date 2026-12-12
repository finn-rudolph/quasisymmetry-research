# X144 result

## Primary answer to Question 2

**CLAIM, written existence proof, internally checked.** For every sufficiently large positive integer $m$ I obtain a smooth nonvanishing force-free field in a filled solid torus in Euclidean space. On one interior regular torus its nonconstant field strength is exactly a function of
\[
             \vartheta_B-2m\varphi_B,\qquad
 (M,N)=(1,2m),\quad\iota=m,\quad M\iota-N=-m .
\]
Thus the phase is transverse and genuinely quasi-helical simultaneously. The field itself breaks every continuous rotation. There is a smooth closed magnetic axis, a disk of nested regular flux tori off that axis, and an exterior collar beyond the design torus. Pressure is constant. Every field line closes and **the shear is zero**. This is a one-surface result. It does not meet the whole-volume QS objective in PROBLEM_STATEMENT.md.

[transverse.md](transverse.md) is the main proof. Read [spin-inverse.md](spin-inverse.md) and [spin-iteration.md](spin-iteration.md) for the analytic estimates. The only auxiliary steps shared with the other construction are the variation identities, the extension and smoothing in [iteration.md §3](iteration.md), and the radial analytic evolution in [collar.md](collar.md), with the changes in transverse.md §4. The checks and explicit leading solution are in [spin-checks.md](spin-checks.md). [bending.md §6](bending.md) recovers the exceptional Fourier conditions by stress integrals.

The marking is geometric. At a fixed lifted azimuth the section is close in scaled $C^1$ on the **whole Cartesian disk** to $R(m\phi)y$, controlling even differences from the central label. The positively linking meridian increases the disk angle, and a line has linking $+m$ with the core. The zero-linking longitude is the line cycle minus $m$ meridians. The magnetic covector periods divided by $2\pi$ are $(I,1-mI)$, the action period is $2\pi$ and the magnetic period is $\int h\,d\tau$. The finite two-term coefficient in toroidal flux divided by $2\pi$ is $-(1+mI)/m$. The angular spacing is realized by a smooth change in the neighboring **flux levels**, supported away from the axis inside the continued chart. The symmetry proof uses the field's magnetic period to detect the selected torus before invoking any foliation. No choice of skew marking creates the helicity.

The proof is existential. I do not give an effective threshold for $m$ or a numerically evaluated nonlinear solution. The main place to prioritize for independent review is the uniform inverse, including the weak and actual tangential traces and recovery of Cartesian regularity at the core in spin-inverse.md §§3–4. The convergence proof uses a fixed reserve of derivatives and shrinking angular strips with positive limit.

## Shear follow-up

I have **no exact equilibrium with nonzero shear**. The following results address different steps of this question. All analytic statements are CLAIMs for review.

1. [shear.md](shear.md) proves a local obstruction stronger than the identity return map. For each fixed sufficiently large $m$ the primary field and torus cannot be approached in the stated $C^1$ sense by sheared equilibria with an exactly QS torus, even allowing pressure and other labels. A necessary linear dependence of $1,L,D$ at a rational surface fails. The proof uses a period derivative reconstructed from the ambient monodromy, so it needs no convergence of normal derivatives of Boozer coordinates. This is a neighborhood of the **specific** first phase, with no uniform size in $m$.
2. [phase.md](phase.md) and [phase-inverse.md](phase-inverse.md) change the phase to pass this condition exactly. They give a second **exact closed-line** QH example for sufficiently large odd $m$ with $(M,N)=(4,5m)$, $\iota=m$, $M\iota-N=-m$. Here $L+C D$ is constant with $C>0$, although $L,D$ are both nonconstant. This base still has zero shear.
3. [formal-shear.md](formal-shear.md) gives all orders in a shear parameter on the latter branch, including the Cartesian core and a common exterior collar. [radial-shear.md](radial-shear.md) and [surface-shear.md](surface-shear.md) separately solve all radial jets at **fixed** small negative shear. [flat.md](flat.md) combines them. The smooth realized fields have exact solenoidality, nesting, field-only asymmetry, the full transverse QH surface trace and $d\iota/d\psi=\gamma/C\ne0$, $dp/d\psi=\gamma$. The force error vanishes with every spatial derivative on the chosen leaf and is $O_{j,N}(|\gamma|^N)$ in every fixed $C^j$ throughout the tube. This is approximate MHD and gives no conclusion of exact force balance off that leaf.
4. [resonances.md](resonances.md) gives the exact range conditions and a sufficient interior estimate for the scalar transport subproblem at finite shear. Crossings of high meridional harmonics accumulate at the selected rational torus. The file also proves that in the periodic **cylinder** linearization, a smooth homogeneous perturbation at a simple crossing vanishes on the annulus unless an explicit indicial value equals $d(d+1)$ for some nonnegative integer $d$. Negative outward pressure derivative precludes this exception. This is a model test, without mode coupling or forcing from bending. It does not prove nonexistence in the curved tube.
5. [bending.md](bending.md) gives an exact solenoidal-test-field virial constraint on a bounding QH surface. For a smooth bending limit with concentric leading flux labels the first cosine harmonic of the strength squared divided by two is fixed by $\int_0^a (r^3 h^2-2r f^2)\,dr/a$ in the notation there. Its vanishing is necessary for QH. §5 checks the limiting amplitude of [X148's pressure QA branch](../X148/pressure.md) and explains why replacing QA by QH at the same size and leading angular spacing would fail. I found no shared issue with the action or spacing identities in that comparison. This is not a review of X148's analytic existence proof.
6. [bending-series.md](bending-series.md) exploits the simple zero of this energy balance at larger pitch. For any prescribed finite bending order there are jets in a cylinder with **nonzero shear already at leading order**, with the permitted amount depending on the order. There is also an all-orders formal version with cylindrical shear scaling like the bend and nonzero limiting physical $d\iota/d\psi$. The physical pair for $R_0$ cells is $(1,R_0)$, with $\iota=R_0 b(a_*)\ne R_0$. This construction has concentric leading labels. Neither conclusion is convergence at fixed bend.

## Separate resonant example

**CLAIM, written proof.** [construction.md](construction.md), [bulk.md](bulk.md), [inverse.md](inverse.md), [iteration.md](iteration.md) and [collar.md](collar.md) give a two-strand cable in a different thin limit. It has a filled smooth force-free tube, $(M,N)=(1,3)$, $\iota=3$ with the same physical marking convention, action period $4\pi$ and covector periods divided by $2\pi$ equal to $(I,2-3I)$. Its nonconstant Boozer trace is resonant and has no finite two-term coefficient. The leading core current multiplier is $-105\epsilon^2$. The period is a submersion on the label disk, excluding transverse QS on this branch even with other flux levels. [checks.md](checks.md) contains the finite check details. The transverse theorem does not use this cable's existence.

## Reproduction and evidence

From the repository root run

~~~sh
swarm/sw run X144 swarm/X144/spin_check.py
swarm/sw run X144 swarm/X144/identities.py
swarm/sw run X144 swarm/X144/shear_check.py
swarm/sw run X144 swarm/X144/bending_check.py
swarm/sw run X144 swarm/X144/cable.py 5
~~~

All five finished and reproduced the saved outputs byte for byte. These are **exact finite computations, internally checked**.

| Output | Scope |
|---|---|
| [spin_check.txt](spin_check.txt) | Cartesian geometry, phase, generating function for the full first trace, inverse factors, physical coframe |
| [identities.txt](identities.txt) | General variation and radial identities, cable current coefficient |
| [shear_check.txt](shear_check.txt) | General point jets for the drift equation, contraction and mean sign, radial multiplier, phase expansion terms and eigenvalue, cylindrical singular coefficients |
| [bending_check.txt](bending_check.txt) | Virial derivative, Lagrangian linearization and elimination, forced bending moment and energy primitive |
| [cable.txt](cable.txt) | Exact fifth-order projected cable calculation with retained derivative orders and digest |

The tests check algebra and finite recursions. The existence and regularity claims require the written arguments and independent review. There are no unfinished runs or pending cluster requests.

## Structure and what to try next

The key structural fact for the closed solution is that the forced meridional Fourier coefficient and the winding of a unit-modulus phase need not have the same sign. A pure reversed harmonic misses a forced row, while a nonuniform phase with the same winding can hit it. The normal spacing of nearby flux levels realizes this phase. A nonzero pressure gradient or shear can constrain that freedom. The exact stress identity explains the sensitivity to spacing and suggests the high-pitch escape independently of the analytic inverse.

**Heuristic for the outstanding shear problem.** The hard information at finite shear may be carried by modes invisible to every fixed-order expansion about the chosen torus. Flat data can violate the transport conditions. This is why further orders alone are a poor convergence test. A next lane could start with (2) of bending-series.md and add the inhomogeneous forcing of the first sideband that crosses $n+j b=0$. For fixed small nonzero cylindrical shear choose a narrow interval of slopes and a low-order crossing. Solve from the regular singular point, compare the implied strength trace with the target, and test whether profiles or phase can supply the missing scalar. A value of the profile for which the indicial condition is exceptional merits a separate calculation. This is a concrete way to reject or improve that perturbative branch before attempting coupled high-frequency estimates.

I would allocate one four-hour analytic lane to the forced crossing and one to independent re-derivation of the primary inverse and nonlinear convergence. The first tests need only symbolic or interval arithmetic on a workstation with a few GB. I see no current reason for a cluster census. I did not pursue two distinct QS leaves or an interval of QS in the exact fields. Those would introduce additional trace conditions outside this lane's one-leaf target.

