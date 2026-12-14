# 26. Excluding a first cubic

**Exact source.** [Companion 26](../../rounds/R24/formalization/companions.md#the-definite-disk),
[dca0c785](../../knowledge/graph/dca0c785.md),
[X152, V and its smooth consequence](../../swarm/X152/cubic.md#5-from-the-cubic-equation-to-the-actual-angular-problem),
[review of V](../../swarm/X152/REVIEW.md#v-and-its-consequence) and
[X162, review item 7](../../swarm/X162/REVIEW.md#L26).

> P6 with no degrees one and two excludes a first cubic.

## Theorem

Use [20's smooth real arclength data](ParticularAlgebraicity.md)
on a nonempty connected open interval $J$ with
[19's selection rule](PressureRows.md#the-data-and-source-polynomials).
Thus $g>0$, $B_{03}=0$, and if any pair through degree four is
present then $gn=p_*/h\ne0$ in lowest terms, $h>0$, $j_2=j_4=0$,
and only harmonics divisible by $h$ occur. The pressure coefficients
may all vanish. Assume that degrees one and two are particular
throughout $J$ and that Riccati and the ten P6 rows of 19 hold
identically on $J$.

Then the data are particular through degree three on $J$. In other
words both $(a_{31},b_{31})$ and $(a_{33},b_{33})$ vanish throughout.
Both cubic pairs may be tested at once for $h=1$, and index three
alone for $h=3$. Keep both phases of the permitted quartic additions
in P6, including indices two and four together for $h=1$.

In this convention the cubic contribution to $C_{43}$ is
$(3a_{33}-a_{31})/5$. Hence the particular residual obtained by
deleting precisely the cubic pairs is
$$
 C_{43}^{\rm part}=(a_{31}-3a_{33})/5 .
$$
This is a real trigonometric polynomial with signed lattice unit $n$
as in [20](ParticularAlgebraicity.md). A cubic pair present anywhere
has positive squared amplitude throughout $J$, and the two frequencies
are distinct. On a plateau $\zeta=e^{inl}$ satisfies $\zeta^h=u^{p_*}$
for [24's clock](ActiveClockField.md). No analyticity of the given
data, spatial closure or motion of curvature is assumed.

## Witnesses

All three tests are on the real line with 19's selection rule.

1. The [X87 helical control](../../swarm/X87/helix.txt) gives
   particular P6 data with $k=\tau=n=1$, $\sigma=0$ and $j_2j_4\ne0$.
2. [X158 S](../../swarm/X158/sharpness.md#existence-and-uniqueness-at-p5)
   gives moving analytic P5 data with $n>0$, $gn=1$,
   $\mathrm{pp}>0$, particular degrees one and two, and just
   the index-one cubic active among the cubic pairs. Its particular
   residual is the nonconstant function $a_{31}/5$.
3. There are moving P4 data with $gn=1$, degrees one and two
   particular and both cubic and both quartic pairs of squared
   amplitude one throughout. Use the second test through P4 with
   $a_{jm}+ib_{jm}=e^{imnl}$ in all four later slots. Their first
   appearances are at P5 and P6 respectively.
