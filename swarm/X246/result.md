# X246 · Rational elimination for statement 25

Both assigned theorems are **proved in Lean** in
[ClockCurveExclusionElimination.lean](../../lean-pressure/QS/Proofs/ClockCurveExclusionElimination.lean).
The checks are internal, with independent review left to the referee.

| Theorem in `QS.ClockCurve.Rational` | Result | Axioms printed for the unconditional theorem |
|---|---|---|
| `complex_elimination` | Proved | `propext`, `Classical.choice`, `Quot.sound` |
| `real_elimination` | Proved | `propext`, `Classical.choice`, `Quot.sound` |

Neither theorem has a new or inherited open lemma. I found no mathematical
gap and propose no change to any frozen statement. These results cover the
two rational projections, items 23 and 24 of the [X211 review](../X211/REVIEW.md).
The other obligations of statement 25 are outside this lane.

## Verification

ORCH job **33302597** built revision
`b83f103926f85a10c10283251111225c26ecf6eb` with Lean 4.36.0 and cache
33291942. The command in `lean-pressure/` was

```sh
LEAN_NUM_THREADS=1 lake build QS.Proofs.ClockCurveExclusionElimination
```

The build and both `#print axioms` checks passed, exit 0. The job took
15m02s, with batch peak 34,559,916 KiB. I verified the stripped log in
`swarm/X246/scratch/roots-33302597.txt`. The main checkout records the same
job in `rounds/R24/JOBS.md` and `rounds/R24/cluster_out/X246_roots/roots_33302597.txt`.
Attempts 33295924 and 33299290 stopped at storage quotas. The successful run
used the same proof revision. ORCH installed the matching cache and confirmed
Lake freshness. No duplicate build, package audit or comparator was run here.

The first workstation attempt at the direct window bounds exceeded its
5 GB allocation. The cluster verified the full direct identities, first in
33291942 and then under the final Data path in 33302597. No calculation was
split for workstation memory or file size.

## From the actual rows to the two projections

The local coordinate at infinity is $y=1/X$. At zero use $y=X/H$, exchange
$g,t$, and change $j=i$ to $-i$. Here $H\ne0$ makes the second coordinate
transcendental as well. In either chart $U=y^2 n^2 K$ is polynomial with
nonzero constant term $g$ or $t$. Thus $y,U,n$ are nonzero before any negative
powers enter the calculation.

[Exact.advance_flow](../../lean-pressure/QS/Lib/ClockRationalProjectionJets.lean)
differentiates the exact jet numerators by the Euler derivation. After
differentiation, [pull_zero](../../lean-pressure/QS/Lib/ClockRationalProjectionScale.lean)
multiplies the scaled terms of the imported packed rows modulo $y^5$ for
$Q,M$ and $y^4$ for $C$. Each cleared term has nonnegative exponents and its
$n$ exponent is divisible by four. Transcendence converts vanishing of the
rational row into vanishing of the retained coefficients. The common
[profile substitutions](../../lean-pressure/QS/Lib/ClockRationalProjectionProfiles.lean)
give coefficients 2 and 3 of $Q,C$ at each end. The quadratic projection
also takes coefficient 4 of $Q$ and coefficients 2 through 4 of $M$.

Two reusable steps connect the coefficients to the contradictions.
`Change.Models.zero` transports a vanishing equation across a chart with a
common denominator. [derive](../../lean-pressure/QS/Lib/ClockRationalProjectionCombination.lean)
checks an integer identity $\sum_i p_i f_i=cGf$ and deduces $f=0$ from
$f_i=0$, a nonzero integer $c$, and explicit nonzero factors of $G$.
The generators select square minors modulo a prime, solve exactly over the
rationals and clear denominators. Lean checks the resulting products and
every cancellation. The modular rank is never a proof premise.

## Departures from [X152 O](../X152/regular.md)

### Complex chart

[Projection.nonreal](../../lean-pressure/QS/Lib/ClockRationalProjectionNonreal.lean)
uses just $Q,C$ at both ends. Write $T=gt$ and $\Sigma=g+t$. The common
cancellation factor is $T^6(g-t)$, nonzero by the hypotheses. The $Q$
difference gives $81D-36RHT-6RT+6R+\Sigma-73=0$. Eliminating $D$ gives

$$
(2RT-\Sigma)(45RHT-6RT+6R+\Sigma+8)=0.
$$

Each factor determines $\Sigma$. Four symmetric combinations suffice in each
branch, reducing the fourteen-equation source projection to the $C_5$
difference, corrected $Q_1$ difference, $Q_2$ mean and corrected $C_4$
difference. [Nonreal.excludes](../../lean-pressure/QS/Data/ClockRationalProjectionComplexCheck.lean)
uses a degree-ten certificate for 1 in $R,H,T$ in each branch. The
calculation allows $R=0$ and requires no pivot on $c_{12}$ or $nI_4$.

### Quadratic chart

[orbit_chart](../../lean-pressure/QS/Lib/ClockRationalProjectionShape.lean)
identifies the orbit with the first chart at $t=g$, $S=g(1-2v)$,
$H=4m+1$, with $D$ shifted by $3g$. Using the original orbit $D$, set

$$
u=1/g,\qquad \delta=u(1-2D),\qquad
w=(u nI_2+4v+8vm)/(4m).
$$

The hypotheses guard $g,m$. The $C$ rows eliminate $c_{12}u^2,nI_4u^3$
with constant pivots. A $Q$ combination has coefficient $v-1$ on $\delta$.
[Quad.projected](../../lean-pressure/QS/Data/ClockRationalProjectionRealCheck.lean)
eliminates $\delta$ and gives

$$
vA+mB=0,\qquad A=4v^2-5v+w^2-2w+2,\qquad B=4vA-w^2.
$$

* For $w=0$, cancel $v(4m+1)$ to get $4v^2-5v+2=0$.
  `Quad.w_unit` proves that this quadratic and the remaining specialized
  equations generate 1 in degree seven.
* For $w\ne0$, [Quad.patch](../../lean-pressure/QS/Lib/ClockRationalProjectionQuad.lean)
  proves $A,B\ne0$ from the pivot and $v,m\ne0$. Reduce the $M$ cubics
  by the $Q$ quadratic in $u$, whose leading coefficient is
  $-(v-1)(24v-7)$. Both factors are guarded. Substitute $m=-vA/B$ and
  simplify the linear equations in $u$. Two products by $u$, reduced by
  the quadratic, give five linear rows in all. Seven minors generate
  $w^6(v-1)^6v^4B^2$ in degree 29. This is a unit here, giving
  `Quad.excludes`.

The new pivot retains $4vm+v-m=0$ without a separate solve there and
avoids the four large univariate resultants. No first amplitude is divided
out, so the unforced application is preserved. The hypothesis $a\ne0$
is redundant since $a=n^2/(16g)$ and $n,g\ne0$. The two projections do
not invoke one another or assume extra reality conditions.

## Generated data and reproducibility

Commit `6cbb199` removed the only file-size assertion in these three
generators. The Lean sources are identical to the checked revision.
I ran all three generators in an empty temporary project with just the
three source jet files and the generator scripts. All six outputs matched
the checked files byte for byte and matched all six SHA-256 values in
[REGISTER.md](REGISTER.md) and `lean-pressure/STATEMENTS.md`.

| Generator under `lean-pressure/gen/` | Files after the `ClockRationalProjection` prefix | Why retained |
|---|---|---|
| `clock_rational_projection.py` | `Windows`, `WindowChecks` | Eight shared polynomial values let both charts use the same normalized inputs. Three direct checks compare them with the complete packed rows. |
| `clock_rational_scalar.py` | `Complex`, `ComplexCheck` | The two branches use 64 named polynomials in 12 checked combinations, including the two certificates for 1. |
| `clock_rational_real.py` | `Real`, `RealCheck` | The two cases use 150 named polynomials in 48 checked combinations, including the exceptional certificate and the seven-minor identity. |

Every named polynomial is referenced by its check file and every scalar
combination check is used by a derivation. The coefficient files contain
the witnesses and the check files connect them to their mathematical
inputs. The 100-term lists only group literals inside a single Lean
polynomial. They introduce no file boundary or separate polynomial check.
No resultant tables or search matrices are stored.
