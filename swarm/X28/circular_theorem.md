# An exact nearly-circular exclusion at one regular pressure slice

**Evidence: LEMMA, with an exact finite algebra certificate.** The recurrence is proved in `vacuum_reduction.md`, `pressure_terminal.md`, and `higher_order_reduction.md`; its implementation and modular certificate were independently audited in `audit_reduction.md`. No floating-point residual is used in the exclusion below. Approximate root values are only descriptive.

This is a fixed-parameter result and a local branch factorisation, not a closed formula for M10's obstruction on its entire bifurcation locus. It concerns smooth finite formal near-axis series. It neither constructs fields nor rules out all regular-axis quasisymmetric equilibria.

## The statement

Use P2's normalization `B0=1`, `psi=r^2/2`, a positively oriented Frenet frame, and a circular base axis of radius and speed `g=1`. Fix the base first-order data

```
eta=-1,    nu=iota0=1/4,    P=p_psi(0)=1/8,    sigma0=0.
```

Assume stellarator symmetry. Take a nonzero first axis variation in the radial toroidal mode `n=2`, normalized by its curvature variation. Its curvature and torsion can be written

```
kappa(phi,epsilon)=1+epsilon cos(2phi)+O(epsilon^2),
tau(phi,epsilon)=epsilon z cos(2phi)+O(epsilon^2).
```

The first variation has no other nontrivial axis Fourier modes. This includes a circle plus a radial `cos(2phi)` displacement and a vertical `sin(2phi)` displacement, with the tangential correction making speed constant to first order. Euclidean motions are immaterial. The two displayed first-order functions fix the geometric normalization used here; an amplitude rescaling converts it to M10's radial-axis normalization.

Then:

1. The necessary base and first-variation equations for the formal tower `P5` reduce exactly to eight algebraic branches in the torsion ratio `z`, four real. All their lower geometric/scalar data are rational functions of `z`, given below. The real branches are actual solutions of the reduced base/first-variation equations, verified over `Q`, not just modulo a prime.
2. None of these branches extends to second order in `epsilon`, even allowing arbitrary second-order axis corrections and the otherwise free higher scalar profiles. In particular there is no `C^2` family of `P5` solutions with this base data and the indicated pure first axis mode.
3. Near each of the four real branches, the lower data on the bifurcation locus are locally analytic functions of `(eta,nu,P)`. The reduced second-order obstruction therefore factors through these three numbers **on each such local branch**. It is nonzero at the specified parameter value and remains nonzero on a sufficiently small neighborhood of that branch. No common/global factorisation across different branches is asserted.

Only the nonresonant beta branch through degree3 is needed: for `nu=1/4`, none of the homogeneous magnetic differential equations with poloidal modes `1,2,3` has a nonzero periodic homogeneous solution on the `2pi` toroidal circle. The possible degree4 resonance does not enter `C5`, which uses beta only through degree3; it cannot repair the exhibited incompatibility. Flux-function beta means are fixed by the usual Boozer gauge.

## 1. Exact reduced problem

Let `q=u^2+v^2`. The constant QS data through radial order4 are

```
b1=eta u,
b2=b20 q+b2c(u^2-v^2),
b3=b31 u q+b33(u^3-3u v^2),
b4=b40 q^2+b42(u^2-v^2)q+b44(u^4-6u^2v^2+v^4).
```

Write `j=iota2`, `P2=[p_psi]_(r^2)`, and `I4=[I]_(r^4)`. The first-order sigma equation and the first two mean pressure equations determine

```
I2=nu(1+eta^4)/(2 eta^2),
G2=-nu I2-P/2,
G4=-nu I4-j I2/2-P(3eta^2/2-2b20-P/2)/4-P2/4.
```

The pressure reconstruction and the universal last-function elimination give one scalar axis equation at physical order2, two at order3, and three at order4. This is an exact elimination of all lower-order shape functions. Evaluating their constant Fourier coefficients at `epsilon=0` gives five nontrivial scalar equations; evaluating their `epsilon exp(2i phi)` coefficients gives six more. Thus the reduced algebraic unknowns are precisely

```
z,b20,b2c,b31,b33,b40,b42,b44,j,P2,I4.
```

There are no unretained lower-order geometric functions. The higher parameters `iota4`, `[p_psi]_(r^4)`, `I6`, the prescribed `B5`, and the terminal geometric kernel are absent from these equations and from the second-order mode4 compatibility. They are the harmless high-order fibres that otherwise obscure this reduction. In particular **I4 is determined below**; it is not an additional free column in the final high-profile system.

`circular_reduced.py` evaluates the proved recurrence in the exact coefficient ring

```
Q(i)[z,b20,b2c,b31,b33,b40,b42,b44,j,P2,I4,k2,t2].
```

The four dictionary indices are homogeneous powers of `u,v`, the integer Fourier multiplier of `2phi`, and the epsilon degree. All products are truncated only above the degrees that cannot affect the requested coefficient. The `X4` reconstruction includes the necessary shear term `j q Ttheta Z2`. Every division by `q` is checked to have zero polynomial remainder. Every last-function elimination is checked to remove its designated coefficient exactly.

## 2. Solving the base and first-mode equations

The order2 equations give

```
b20=5/32,
b2c=(4z+19)/(4(4z-1)).
```

For `z(4z-1)!=0`, the four order3 equations give

```
I4=(4480z^4-10656z^3+5592z^2+2762z+20709)/(512z(4z-1)^2),
b31=-(752z^2-1656z+1967)/(64(4z-1)^2),
b33=(4480z^4+7776z^3-105672z^2+22298z-20709)/(1536z(4z-1)^2),
j=(4480z^4-12064z^3+10136z^2-17486z+20709)/(512z(4z-1)^2).
```

The first four of the five remaining equations, in the reproducible order in the saved exact data, have coefficient determinant `-768(2z+1)/125` in `(b40,b42,b44,P2)`. Solving them gives

```
b40=-(8529920z^7-52565504z^6+81495936z^5-19404896z^4
      -186805168z^3+226990932z^2-74443785z+230263371)
      /(32768z(2z+1)(4z-1)^3),

b42=(1505280z^7-9012736z^6+12251264z^5-2233120z^4
      -30960368z^3+51613456z^2-15363935z+36737766)
      /(9216z(2z+1)(4z-1)^3),

b44=-(3010560z^6+1166848z^5+3471872z^4-164990208z^3
      +51266624z^2-62203070z-56514861)
      /(368640z(4z-1)^3),

P2=(501760z^7-2299392z^6+2234240z^5-421984z^4
     -4300848z^3+18232660z^2-977769z+14724099)
     /(8192z(2z+1)(4z-1)^3).
```

The final compatibility is a nonzero rational prefactor times

```
F(z)=2007040z^8-14716928z^7+22092288z^6-21671296z^5
     +24883392z^4+7916760z^3+16486200z^2+43395287z-4307472.
```

More precisely the left-null compatibility in `circular_compat.py` is
`-F(z)/(61440z(2z+1)(4z-1)^3)`.

No singular denominator branch was discarded:

* At `z=1/4`, the order2 equations with `b20=5/32` include the contradiction `5=0`.
* At `z=0`, after `b2c=-19/4`, the four order3 linear equations have coefficient rank3 and augmented rank4. The left null vector `(1,-1,1,1)` pairs with the right side to give `20709/128 !=0`.
* At `z=-1/2`, the five high-profile equations have coefficient rank4 and augmented rank5. The left null vector `(1,-1,1,1,0)` gives `-298855/1536 !=0`.

These rational row checks are in `circular_certificate_audit.py`. The temporary `2z-1` denominator produced by one elimination order is removable: the final formulas above have none. The code additionally verifies inconsistency at `z=1/2`, but this extra check is not needed to justify the final denominators.

`circular_exact_verify.py` substitutes the displayed rational formulas into all eleven equations over `Q`, reduces their numerators modulo `F`, and verifies zero remainders and denominators coprime to `F`. Thus the description of the first-order branches is an equality of algebraic solution sets, not merely a necessary finite-field test. The exact Sturm count gives four real roots, in the disjoint rational intervals

```
(-81809/97546,-88801/105883),
(10985/114922,9718/101667),
(377651/192867,168852/86233),
(1443888/255679,226399/40090).
```

Their approximate values are `-0.838671, 0.0955866, 1.95809, 5.64727`; these decimals play no role in the proof.

## 3. The quadratic obstruction

For the second-order Fourier mode4 write

```
kappa=1+epsilon cos(2phi)+epsilon^2 k2 cos(4phi)+...,
tau=epsilon z cos(2phi)+epsilon^2 t2 cos(4phi)+... .
```

The dots allow arbitrary other second-order Fourier modes. They cannot contribute to the order-`epsilon^2`, mode4 equations. Similarly, variations of scalar profile constants have toroidal mode0 and cannot repair this mode. The Riccati equation fixes the required sigma coefficients:

```
sigma=epsilon s1 sin(2phi)+epsilon^2 s2 sin(4phi)+...,
s1=[2nu(eta^4-1)-2eta^2 z]/2,
s2=[nu(3-7eta^4+s1^2)/2+2eta^2z
     +2nu(eta^4-1)k2-2eta^2t2]/4.
```

At this parameter value these simplify to `s1=-z` and
`s2=(z^2/8-1/2+2z-2t2)/4`. The zero-Fourier second-order Riccati condition has deliberately not been imposed. Allowing extra scalar/mean corrections can satisfy it, but those corrections have no effect on the mode4 test. Dropping it weakens a necessary system and therefore cannot create a false exclusion.

The six remaining reduced axis equations yield six affine equations

```
M(z) (k2,t2)^T + q(z)=0
```

with rational coefficients after the substitutions above. Four independent consistency conditions would remain if the two geometry columns had rank2. For exclusion it is enough to exhibit one nonzero `3x3` minor of the augmented matrix `[M|q]`.

The exact certificate uses the prime107. The monic reduction of `F` is

```
f(z)=z^8+106z^7+13z^6+64z^5+8z^4+35z^3+93z^2+22z+92
     in F_107[z].
```

It is irreducible. For an explicit Rabin certificate, `z^(107^8)=z mod f`; the residue
`h=z^(107^4)-z mod f` and its inverse have ascending coefficient arrays

```
h       = (48,37,65,71,51,11,71,77),
h^(-1)  = (36,39,40,36,11,47,52,53).
```

Multiplication modulo `f` gives1. Since2 is the only prime divisor of degree8, these two checks are the irreducibility criterion. Gauss's lemma then proves `F` irreducible over `Q`.

In the field `F_107[z]/(f)`, the `2x2` geometry-column minor of rows0,1 has ascending coefficient array

```
(50,96,93,91,74,37,46,43),
```

and the augmented `3x3` minor of rows0,1,2 is

```
63+3z+3z^2+81z^3+44z^4+86z^5+48z^6+53z^7 !=0.
```

The row order is the mode4 coefficient of `u` at physical order2, then `v^2` and `u^2` at physical order3; the remaining rows come from physical order4. Thus this particular minor already fails in the third-order subset **after imposing the first-variation P5 equations**. It does not say that every P4 bifurcation at this lambda is obstructed.

All nine entries of this minor, all six rows of the full augmented matrix, and their exact reductions are in `runs/circular_certificate.json`; `circular_certificate.py` recomputes them directly from the proved recurrence. No numerical tolerances enter. All denominators encountered reduce to nonzero elements of the irreducible field, so reduction is legitimate. Nonzero reduction implies the corresponding rational minor is nonzero in `Q[z]/(F)`. Since `F` is irreducible, this nonzero field element remains nonzero under every embedding of that number field into `C`, including each of its four real embeddings. Therefore the affine equations for `(k2,t2)` are inconsistent on every first-order branch. This proves item2.

## 4. Local factorisation and the limit of the result

Every denominator above is nonzero on the roots of `F`, and `gcd(F,F')=1`. The successive rational linear eliminations and the simple final root show that the eleven base/first-mode equations have nonsingular Jacobian in their eleven reduced unknowns at every branch. The analytic implicit function theorem therefore determines the eleven lower data as analytic functions of `(eta,nu,P)` near each real root. The quadratic obstruction matrix then depends only on those three parameters on that branch, and its exhibited nonzero minor persists locally.

This proves a **local branchwise** factorisation in an explicitly certified part of the stellarator-symmetric `n=2` bifurcation locus. Four real branches already lie above this same lambda, so a globally single-valued formula requires additional branch information. The calculation does not prove that the physical norm of M10's orthogonal residual is globally a common function of lambda, nor does it classify obstruction zeros at other lambda, other toroidal modes, asymmetric first variations, resonant `nu=0`, or vanishing eta/curvature. Those are still open.

## 5. Reproduction and rejected numerical attempt

Run from the repository, in the following order; all output paths in these scripts remain within X28:

```
PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/circular_reduced.py -1 1/4 1/8 1
PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/circular_solve_reduced.py
PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/circular_compat.py
PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/circular_reduced.py -1 1/4 1/8 2
PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/circular_certificate.py
PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/circular_certificate_audit.py
PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/circular_exact_verify.py
```

The source equations and outputs are small and committed; `.pkl` files are convenient generated caches rather than the sole evidence. `runs/circular_branch.txt` contains the exact rational branch formulas in plain text.

Before the reduced recurrence was available, `circular_rational_seed.py` and `circular_rational_seed2.py` tried to move M10's floating-point bordered seed to rational first-order parameters. They did not converge and are not evidence for exclusion. The latter verifies the exact similarity scaling to `G0=1` at numerical residual `2.8e-14`, but a parameter change of size `.00167` had a Newton coefficient step of size18.4. This is a conditioning failure, not nonexistence. `circular_projection_audit.py` also checks a distinction between the raw derivative of an orthogonal least-squares residual and its covariant cokernel derivative: it found no resolved violation of the numerical local factorisation, and supplies no proof of it. The exact result above supersedes those failed attempts for the stated slice.
