# X299 proof review · witnesses 20 and 26

**ACCEPTED** at `26c4d6fe8210e18999f727337d15016b1bccb340`.
The [20](../../lean-pressure/QS/Proofs/ParticularAlgebraicity_witness.lean)
and [26](../../lean-pressure/QS/Proofs/CubicFirstExclusion_witness.lean)
witness proofs are unconditional. Both applications of the grouped recurrence
work before P5, including the path used by witnesses 21 and 22. I found
no mathematical gap, new or inherited open lemma in these roots, change
of meaning or proposed change to a frozen statement.

## Revision and evidence

I compared the launch base `ee514ba` (same pressure tree as `521fc1d`)
with `14c193a` and `b25cf5d`. The former replaces the two witness
admissions. The latter adds lane evidence with the same pressure tree.
[The preliminary check](pending.sh) assumes the six-row equality. Its
[output](pending.txt) alone would leave that obligation open.

Across the intervening integration, the only changes to the X299 Lean
files were the two imports moved to `QS.Data`. The half-speed raw file
is byte-identical across its move. I compared `a5e4a00..b59fccc`
separately. Only the two application files below changed in the package,
and [audit.lean](audit.lean) gained two queries. The tested pressure tree
`e8270c37117e0bdde80f78bf09829cf614c92bc5` and audit file are identical
at `b59fccc` and the review head. I matched the four frozen witness
SHA-256 values and the draft input digest to the [register](../../lean-pressure/STATEMENTS.md).

I checked the complete stripped logs on `swarm`, the separate error
extract and the target drivers at `c27c5e5d3` and `abe1160b6`.

```sh
git show swarm:rounds/R24/cluster_out/X299_witnesses/witnesses_33436240.txt
git show swarm:rounds/R24/cluster_out/X299_witnesses/errors_33436240.txt
git show swarm:rounds/R24/cluster_out/X299_application/application_33527830.txt
```

- Job 33436240 attempt 1 built `QS.Proofs.CubicExampleRows` at
  `a5e4a0063900ea4dce7ebc86c2bf7eada1887775` in 29,084.59 s
  (28,858.18 user, 85.25 system). The largest process used 49,516,860 KiB.
  The batch reached 110,259,068 KiB with two cores and 160 GiB reserved.
  The next build hit retired names including `x2`, `Three` and `Ready`
  in the old half-speed application. The job was cancelled. I count only
  the completed row build here. The earlier 33409625 timed out.
- Job 33527830 attempt 0 passed at
  `b59fccc3b2d17a37c44df6f8af1105ca8cc0877f` with Lean 4.36.0.
  On cache 33459110 the driver overlaid only arithmetic, input, substitution
  and rows from the above attempt after source comparison. Lake confirmed
  freshness with `lake build --no-build QS.Proofs.CubicExampleRows`.
  The corrected application, both witnesses, eight test modules and both
  downstream witnesses built. Exit 0 in 43 min 32 s on two cores. The
  20/26 build's largest process used 15,259,748 KiB. The batch reached
  30,049,116 KiB against a reservation of 224 GiB.

I matched all 16 queries in the audit and both downstream queries to
the log. `QS.CubicExample.inverse` and `rows` use only `propext`.
The other 16 use exactly `propext`, `Classical.choice`, `Quot.sound`,
including `QS.ParticularAlgebraicity_witness.proof` (20),
`QS.ParticularPlaces_witness.proof` (21), `QS.ParticularConics_witness.proof`
(22) and `QS.CubicFirstExclusion_witness.proof` (26). Neither the
conditional scratch proof nor any `sorryAx` appears in these results.

Graph evidence from the targeted pressure checks in job 33527830

```text
Lean: QS.ParticularAlgebraicity_witness.proof, commit b59fccc3b2d17a37c44df6f8af1105ca8cc0877f, check passed
Lean: QS.CubicFirstExclusion_witness.proof, commit b59fccc3b2d17a37c44df6f8af1105ca8cc0877f, check passed
```

## From the conic to the six rows

[QuarticExampleLower](../../lean-pressure/QS/Proofs/QuarticExampleLower.lean)
defines `Given` by regularity, particularity through 3 and the conic
with $n=a w$. These give $k>0$, $w\ne0$ and $n\ne0$ even at turns.
`terminals` advances the leading shape through 2, 3 and 4
using those inputs and the pivot, without a prior row equation or
quartic absence. `lower` at $a=1$ and
[`half`](../../lean-pressure/QS/Proofs/CubicExampleLower.lean) at $a=2$
select the corresponding grouped checks $Q_2$, $(Q_3,C_{32})$ and
$((Q_4,C_{42}),C_{43})$. I matched the column indices, order and
transfer scales against both sets of lower jets and basis checks.
The scale $L$ is 1, 1, 5 by degree. The Q jet includes $a(m-1)w$,
the C jet uses column $(m-1-i,i)$, and each transfer cancels the same
nonzero $L$. Both yield [Raw.Formula](../../lean-pressure/QS/Proofs/QuarticRigidityRaw.lean)
with exactly $2160K^{10}$ multiplying the actual row.

[Full speed](../../lean-pressure/QS/Proofs/QuarticExampleMoving.lean)
uses this to prove P5 for 20(a) and 22(a). The zero slope, $G_c=0$,
analyticity through the turns and absence of both cubics give 20(a).
[HalfSpeedExample](../../lean-pressure/QS/Proofs/HalfSpeedExample.lean)
uses the same weak half-speed premise for its own particular data in
21(a) and 22(b). For the active example the premise is applied to the
zero-mode base **before** inserting the cubic. No branch imports P5 as
a mathematical hypothesis of the row calculation.

## Arithmetic and reproduction

I reran the read-only [generator](../../lean-pressure/gen/cubic_example.py)
comparison and the [rational replay](replay.py). Both matched, including
the [recorded output](replay.txt).

```sh
swarm/sw run X299 lean-pressure/gen/cubic_example.py
swarm/sw run X299 swarm/X299/replay.py
```

The [generated input](../../lean-pressure/QS/Data/CubicExample.lean)
contains one degree-14 polynomial in $X=n^4$ and 15 profiles
$n^r f(X)/d$. The [root proof](../../lean-pressure/QS/Proofs/CubicExampleRoot.lean)
uses the endpoint signs on $[4462,4463]/10000$ and bounds positive
terms at the left endpoint and negative terms at the right. This gives
one $n>0$ with $A>1$, $\mathrm{pp}>0$ and $b_C>0$ simultaneously.
The other profiles supply actual row inputs, including a candidate
inverse. All are used. The two equal lists for `b02` and `b20` fill
distinct slots. Keeping one uniform generator is reasonable. No
intermediate remainders or elimination tables need to be generated.
Lean does not rely on uniqueness or on the X158 elimination.

In [the arithmetic](../../lean-pressure/QS/Lib/CubicExampleArithmetic.lean)
the byte removal checks reconstruction and no carry. Products add
exponents, and normalization implements $n^s=n^{s\bmod4}X^{\lfloor s/4\rfloor}$.
Collection matches both free powers of $K,\eta$ **and** the residue.
It rescales by exact LCM quotients. The representation is a
cross-multiplied equality, so `bad_ok` by itself says nothing about a
value. A zero denominator survives multiplication and LCM and fails
the final check. Dividing by $c+XH$ requires $qc$ equal to the current
constant coefficient before recursing on the adjusted tail. Exhausted
fuel with a nonempty list fails. `subst_ok` and `check_ok` therefore
give vanishing at a root without truncation or an irreducibility assumption.

[Substitution](../../lean-pressure/QS/Proofs/CubicExampleSubstitution.lean)
and [`assignment`](../../lean-pressure/QS/Proofs/CubicExampleMoving.lean)
match slots 0, 1, 2, 4, 5, 6 to $A,w,I_2,w^{-1},K,\eta$.
The inverse check first proves $w\,\mathrm{invw}=1$. Slots 13, 14,
16, 17 are $I_4,0,\mathrm{pp},\mathrm{pp2}$, and the strengths use
$20+6i+j$ with the same zero defaults as the realized profile.
[The two kernel checks](../../lean-pressure/QS/Proofs/CubicExampleRows.lean)
are supplied explicitly to both witness proofs.

I separately decoded the base-256 digits of the six
[raw rows](../../lean-pressure/QS/Data/QuarticRigidityHalfRaw.lean),
following each `List.flatten` in the source. The maximum digit sum was
22 (fuel 32). I summed $r+4\deg f$ over the factors of each nonzero
product. A single exponent byte would overflow in four rows. Of the 70
raw $(K,\eta)$ power pairs across 2,268 terms, 37 retain a nonzero
summand after substitution. Each of those groups has a single residue
modulo four, also respected by its corrections.

| Row | Raw pairs | With nonzero summands | Max degree in $n$ | Powers needing correction |
|---|---:|---:|---:|---|
| $Q_2$ | 5 | 3 | 166 | none |
| $C_{32}$ | 7 | 4 | 221 | none |
| $Q_3$ | 11 | 6 | 276 | none |
| $C_{42}$ | 15 | 8 | 331 | $(11,0),(10,0)$ |
| $C_{43}$ | 13 | 6 | 277 | $(10,1)$ |
| $Q_4$ | 19 | 10 | 386 | $(11,0),(10,0),(9,0)$ |

I multiplied integer polynomials in $X$, aligned denominators by LCM
and tested divisibility with FLINT polynomial remainders. Exactly the
six positions listed had nonzero remainders before correction. All
cleared with the indicated signs. Reversing the sign failed at each.

The five kernel controls reject $w\,\mathrm{invw}-2$, unsupported
slot 3 and a zero denominator. They reject dividing $2+3X$ by itself
with one step and accept with two. This tests fuel exhaustion even for
the final zero tail. The replay separately tests the wrong $C_{43}$ sign
over $\mathbb Q[n]$. The four interface builds check composition with
explicit premises. The other four exercise the input, quartic, keyed
quartic and row model controls. The proof of the actual rows comes
from the kernel checks and their application.

## Active cubic and last modes

For [X158 S](../X158/sharpness.md), $K=k^2$, $\eta=-kDk/w$,
$n=2w$ and $(a_{31},b_{31})=b_C(-\eta,K-A)$. The index-three
pair vanishes. From [19's increments](../../lean-pressure/QS/Defs/PressureRows.lean)
I get

$$
\Delta C_{42}=b_C(K-A)/5,\qquad \Delta C_{43}=b_C\eta/5,\qquad
K\Delta Q_4=b_Cw[-2\eta^2+8K(K-A)]/5
=b_Cw(10K^2-12AK+2)/5.
$$

Here $Kp_D=w\eta$ and $\eta^2=2AK-K^2-1$. Scaling by $2160K^{10}$
gives the factor $432=2160/5$ in the corrections. `target` cancels $2160K^{10}$
for the first five rows and $2160K^9$ for the last.
[`force_P5`](../../lean-pressure/QS/Proofs/CubicExampleTransport.lean)
identifies deletion with the original base and cancels the remaining
$K>0$. Thus the particular residual is $-\Delta C_{43}=a_{31}/5$.
Its derivative at zero is $-n b_C\sqrt{A^2-1}/5\ne0$, and the squared
pair norm is $b_C^2(A^2-1)>0$ even at turns. The signed oscillator law,
trigonometric residual, $G_c=(A^2-1)w^2>0$ and compatibility with
$g=1/n$, zero shears and $b_{03}=0$ all hold on the same real line in
[`halfSpeed`](../../lean-pressure/QS/Proofs/CubicExample.lean), as needed
for 20(b) and 26(b).

26(a) uses [the P6 helix](../../lean-pressure/QS/Proofs/QuarticExampleHelix.lean)
with nonzero shear product. For 26(c),
[`column_eq`](../../lean-pressure/QS/Proofs/CubicExampleModes.lean)
uses unchanged shape and a curl difference of order at least $j$.
Every column tested has degree $m-1<j$ for $1\le m\le j\le4$.
Removing degrees 3 and 4 successively gives identical stripped data
before and after replacement. Riccati and all P4 rows survive. The four
slots $(3,1),(3,3),(4,2),(4,4)$ simultaneously carry unit oscillators
at $mn$. The first two degrees stay particular and denominator one
allows every slot. No P5 assertion is needed for this replacement.

## Remaining work

No X299 proof obligation remains. ORCH owns the combined incremental
check before merge and the final comparator. I ran no local Lean build,
package audit or comparator. For the calculation index I recommend adding
the `assignment → identify → target` link in CubicExampleMoving to the
[writer's proposed entry](result.md#calculation-index-text-for-orch).
It is the bridge from the generated coefficients to the actual six rows.
