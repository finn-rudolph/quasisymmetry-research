# X245 · Harmonic exclusions for statement 25

**ACCEPTED** at `885e1763710b413a9c30d18197debbbbaeeb2f95`. I read both
applications at `95f28bbe45155cf6085d81273fcf40ec9ae2cc7c`. The two
revisions have the identical `lean-pressure` tree
`79e57f769283b80134fbd1429bf461d18c36de75`. The harmonic sources,
generator and filters match `06665a1`. The later integration supplies
the reviewed shared inputs and other branches.

Both named admissions in [the filters](../../lean-pressure/QS/Proofs/ClockCurveExclusionFilters.lean)
are closed with their original types. Both exclusions, the proof of 25
and its witness have only the permitted axioms. No new or inherited
admission remains in these roots. I found no mathematical GAP, change
of meaning or proposed frozen edit. The combined package check remains
with ORCH. I ran no local Lean build, package audit or comparator.

## Evidence checked

I checked the following archived outputs under `rounds/R24/cluster_out`
on `swarm` against [the writer's report](result.md). The three axiom
records also match `9c05552`. All three jobs ended successfully.

* `X245_harmonic/harmonic_33459018.txt`, attempt 0 at `95f28bb`. All 20
queries passed. The seven half and nine matched panel comparisons and
both unit checks use only `propext`. The two conditional conclusions
`Harmonic.half_end` and `Harmonic.matched_end` use `propext`,
`Classical.choice` and `Quot.sound`.
* `X270_clock/clock_33517375.txt`, attempt 2 at `95f28bb`. All 14
queries use just those three axioms. They cover `finite_zero`,
`first_zero`, `finite_unit`, `first_unit`, `ordinary_table`,
`ordinary_partner`, both filters, both corresponding exclusions,
`Full.exclude`, `Curve.exclude`, `QS.ClockCurveExclusion.proof` and
`QS.ClockCurveExclusion_witness.proof`.
* `X270_joint/joint_33458156.txt` and `X270_joint/axioms_33458156.txt`,
attempt 1 at `0b6cd0c`. All 32 queries are clean, including the four
shape checks, `checked_five`, their transfers, the two unconditional
fifth-order roots and the combined stationary classification. The
`ClockDiskInput*` sources and generators match `95f28bb` and X257
`a31068e`. Compared with the X257 input at `36ff150` accepted in
[the joint review](../X270/REVIEW.md), the only differences in those
files are the two requested heartbeat comments.

I verified the registered SHA-256 values of the eleven harmonic files,
the five shared disk data files and the two frozen statements. I found
no prohibited proof shortcut in the affected files.

## From the actual curve to the panels

Statement 24 supplies the moving curve at the chosen center. In
`Curve.exclude` the first two alternatives of `classification` give the
respective signatures, absent modes and bounds at **all** end places.
In both calls, `small_regular` rules out ordinary poles and absence of
$(1,1)$ removes the exception in `finite_bounds`. Thus `bounded_conic`
gives $b=1/2$ and $0$ respectively. `Conic.wave` gives $V=Uz^m$ with
$U\ne0$ and $m=2(1-b)$, hence $m=1$ at half speed and $m=2$ at
matched speed. `Conic.positive` gives $A=\mathrm{meanAt}>1$.
The [two end lemmas](../../lean-pressure/QS/Lib/ClockHarmonicFinish.lean)
already prove False. The filters therefore imply the requested
$A^2+9/4=0$ and $A^2+1=0$ by elimination, and the callers contradict
real arithmetic. The unused norm arguments are harmless. The separate
P5 witness uses `ClockQuadraticExample.moving` and supplies no P6 rows.

With $K=k^2$, $S=-x/n$ and $\omega=(1-b)n$, I get

$$
S^2=-1+2A/K-K^{-2},\quad Dk=\omega kS,\quad
DS=-\omega(1+S^2-K^{-2}),\quad p=-bnS,\quad Y=bn(K^{-1}-A).
$$

Regularity supplies $k,n\ne0$. The conic supplies $x\ne0$ as a series.
In [reflection](../../lean-pressure/QS/Lib/ClockHarmonicReflection.lean)
the two evaluations exchange $V$ and $V^*$ using $VV^*=A^2-1$.
They fix $K$ and negate $S$. Nonzero $DK$ excludes constant $V,V^*$
and makes $K$ transcendental over $\mathbb C$. Subtracting the two
identities and cancelling $2S$ separates the two polynomials. This
needs neither another center nor $S(s)\ne0$. After multiplying by
$K^{32}$ the checked degree equality in `valid` prevents underflow and
odd powers. `read_ok` extracts $[d,j]$ at $(32+d/2,j)$ for $j=0,1$.

I traced [the substitutions](../../lean-pressure/QS/Lib/ClockHarmonicRows.lean)
through `pilot_of_active`, the pilot equations, corrected torsion and
the 39, 48, 50 and 66 slot maps. The pilot polynomials omit slots
31–34. In the expanded variables the four pilot zeros are justified
and the displaced strengths are retained in 44–47. `inactive_zero`
uses the oscillator laws to obtain zero series. Resolving a surviving
pair by $2\,\mathrm{amp}/U$ keeps both real coordinates.

* At half speed both phases of $(3,1)$ remain. `Fits.last` applies
`base_five` to the input omitting only slots 61–64. By the exact
increment of 19 the omitted $C_{52}$ equals $4\sin_{44}$, which
vanishes. This leaves the required $(4,2)$ unrestricted.
* At matched speed `Setup.pre` first uses $360C_{43}$ with the cubic
slots omitted. Its value is $72\cos_{31}$ since $(3,3)$ is absent.
Only the verified support of this calculation is needed here. Under
$z\mapsto-z$ the expression in $K,S$ is fixed and $\cos_{31}$ changes
sign. Cancelling $72K^{32}$ and using $D\cos_{31}=-n\sin_{31}$ removes
both phases before using the full row. There is no circular assumption.
Both phases of $(2,2)$ and $(4,2)$ remain.

## Fifth degree and Taylor representatives

Both filters pass [X257's checked_five](../../lean-pressure/QS/Lib/ClockDiskInputFiveCompare.lean)
to the end lemmas. Along with `checked_long`, `checked_jac` and
`checked_support`, this gives the unrestricted $4320C_{52},8640C_{54}$
via `five_of_checks`. Half uses the first through `base_five`.
Matched uses both through `five_input_of_checks` on `diskVars10`.
The shared four corrections and two curl checks suffice because the
final free displacement affects only columns 0 and 1.

**Matched $Q_5$ needs the solved column 0.** Its kernel check evaluates
`Fifth.reduced` from `leadingO`, independently of the unrestricted
`Fifth.tab` route through `before5`. The extended environment preserves
the original 66 slots, adds the derivatives of slots 52 and 53 as
eleventh derivatives in 66 and 67, and supplies both oscillator rates
for each quartic pair. `more_ok` uses the corrected tenth jets and
`taylor_deriv`. This closes the earlier missing-rate issue.

I checked [trim_rep](../../lean-pressure/QS/Lib/ClockHarmonicTrim.lean)
and [solvedAt_rep](../../lean-pressure/QS/Lib/ClockHarmonicReduced.lean)
against `SameJet`, `TauChange` and `PressureInput.Rep`. The corrected
data obey the rates on the open set and agree with the original series
at the center. `slots_zero` verifies each deleted factor there. For a
table with scale $N>0$, replacing $q$ by
$q+(\mathrm{realize}(T')-\mathrm{realize}(T))/N$ gives the new table
identity on the open set through the same disk degree. The correction
has zero Taylor series coefficientwise. Hence differentiation preserves
the assertion even when the deleted terms are nonzero off center.

For each $m=2,\ldots,5$, `before_eq` and `rep_bf` give the first
representative, then `trim_triple` gives the one used for the free solve.
`free_eq` and `rep_free` use that same triple and coefficient $(m-2,1)$,
with $m(m-1)nk\ne0$. Adding the solved $u^m$ term to L and trimming
again preserves both assertions. The degree bound $B=64$ covers
$m+2$ and `rep_terminal` has the extra degree for differentiation.
After final trimming, `by_rep` transfers key $(4,0)$ and multiplies by
$4n$ as required by $Q_5$. Missing tables, zero scales, unsupported
slots and carries cannot supply a passing comparison. In particular
`Rep ... none` is vacuous, but `value none` has a false validity flag
and `denom none` is zero. `comparePanel` requires validity and a
strictly positive scale.

## Direct calculations and generated inputs

I checked [the generator](../../lean-pressure/gen/clock_harmonic.py)
against [the Lean checker](../../lean-pressure/QS/Lib/ClockHarmonicCheck.lean)
and [X152 A §§4–5](../X152/axis.md#4-the-forced-harmonic-filters).
`compare_ok` uses the actual zero series, verifies the packed support
and clears the change from $n/2$ to $n$ by $2^{32}$ after checking the
exponent bound. The scales for $Q_2,C_{32},Q_3,C_{42},C_{43},Q_4,C_{52},C_{54}$
are $3,24,12,120,360,60,4320,8640$. The solved $Q_5$ uses its computed
positive denominator. Each elimination checks an integer multiple of
the new equation plus multiples of earlier equations, with a nonzero
integer multiplier and final target exactly 1. The only Laurent inverse
pairs are $n,n^{-1}$ and $A,A^{-1}$. Matched uses $C_{54}[2,0]$ in
place of $C_{53}[2,1]$ and combines the two negative quartic powers.
No cancellation of $I_2$ or a possibly zero pivot occurs. Modular
pivot selection and the generator's auxiliary variables carry no proof
assumption.

I also did three small exact checks via `swarm/sw run X245` with one
thread and a 1 GB cap, independently of the generator.

1. I decoded the packed disk rows, including both summands of $C_{43}$,
   substituted the jets and compared all 43 selected entries from those
   eight rows across the two cases. All matched.
2. I reconstructed both recurrences directly from `PressureSources`,
   `PressureShape` and `PressureRows` over rational coefficients. I kept
   Laurent powers of $k,n$, reduced $S^2$ after products and used the
   displayed rates for axial derivatives. I kept disk degree five
   through the two products before taking the curl, solved column 1 at
   each degree and checked it vanished. At half speed I included a free
   $(4,2)$ pair using $(K-A-iKS)^2$. All 20 half and 26 matched entries
   agreed, including matched $Q_5[-4,0],[0,0],[2,0]$.
3. I decoded the emitted steps, subtracted inverse exponents and summed
   the signed products over the integers. All 21 half and 26 matched
   identities cancelled, with both last targets equal to 1.

**Optional simplification.** Every row family feeds its unit. Tracing
references backwards from the last step leaves these individual
projections and derived steps outside that dependency chain.

| Branch | Extra projections | Extra steps, numbered as generated |
|---|---|---|
| Half | $Q_3[2,1],C_{42}[2,1],C_{43}[0,0],C_{43}[2,0]$ | 6, 12, 13, 14 |
| Matched | $C_{43}[0,0],C_{43}[2,0],Q_5[2,0]$ | 14, 15, 20 |

These are valid additional comparisons. A future regeneration could
omit them and renumber indices. This would still require the same
solved fifth shape and both curl columns. Both coefficient and
elimination files and all nine small kernel check files have consumers.
I recommend keeping the verified revision. No separate harmonic
intermediate table or size-driven split is needed.

## Cluster assessment for ORCH

The unrestricted $Q_5$ attempt 33313838 exhausted its 800 GiB
reservation. I checked the trim and pretrim logs for jobs 33343084
and 33441961. The same three projections passed with largest process
RSS of 647,038,888 and 567,440,056 KiB respectively, on different
inputs and machines. The early substitution is already in the proof.
At the final pin, job 33459018's `MatchedLast` took 12,373.44 s wall,
4,771.98 s user and 7,406.54 s system, with largest process RSS
565,916,512 KiB (about 540 GiB). The batch peak was 567,735,236 KiB
against 768 GiB reserved. Job 33517375's filter build peaked at
27,109,716 KiB for its largest process. Its whole batch reached
251,696,696 KiB against 256 GiB reserved. X257's shared comparison
in job 33458156 was separate. The R24 job register records 706,121,184
KiB for its largest comparison process, with a batch peak of 718,107,904
KiB and 816 GiB reserved. I found no further simple change with a
demonstrated peak reduction. No optimization or repeat run is pending here.

## Targeted Lean evidence

Lean: QS.ClockCurveExclusion.proof, commit 95f28bbe45155cf6085d81273fcf40ec9ae2cc7c, check passed

Lean: QS.ClockCurveExclusion_witness.proof, commit 95f28bbe45155cf6085d81273fcf40ec9ae2cc7c, check passed
