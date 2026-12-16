# Statement 20 · The angular branch

## From the actual caller to the contradiction

[Surface](../../lean-pressure/QS/Proofs/ParticularAlgSurface.lean) keeps
`fast_branch` and its call to X223's `Fast.Branch.construct` unchanged.
The new `norm_algebraic` uses that branch and
[`Fast.Rows.exclusion`](../../lean-pressure/QS/Proofs/AlgFastRowsFinish.lean).
[Positive](../../lean-pressure/QS/Proofs/ParticularAlgPositive.lean)
obtains `PoleBound` from the Fourier condition as before. This gives
`Regular (w.expansion h).n` on the frame and is enough for the new
argument. The radial and tilt steps are unchanged.

The old chain was `fast_early` and `fast_pair` through `fast_tests`,
`Tests.force` and `fast_of_transcendental_norm` to the sole caller
`regular_algebraic`. I checked references on the lane and integration
branches. This removes the need to exhibit a fast place for a second
spectral test. The two former open lemmas are superseded. Their full
statements, in particular the pair involving the constant coefficient,
are not claimed here. The other fast and resonance modules remain
available.

### Residual on the frame

Use the normalized series of X250 (`git show 61b343a:swarm/X250/fast.md`) with
$k=\kappa/z$, $\kappa^2=-4$, $(X,V,U)=z(x,p-x,T)$, and
$D=-V(z\partial_z+L)/z$. Write $A=X_1$, $t=U_1$, $Z=V_2$,
$R=U_3$, $H=U_4$ and $P=LZ$. Scalar means in the image of
$\mathbb C$ in the coefficient field. All uses of local nilpotence
come from the frame or from closure of this property under the operations
on coefficients.

[`Bridge.source_germ`](../../lean-pressure/QS/Proofs/AlgFastRowsSource.lean)
uses X218's `Lift.n_residual` on `d.without 3`. The
[lower equations](../../lean-pressure/QS/Proofs/AlgFastRowsWithout.lean)
remain valid there. Slots 31–34 hold the actual auxiliary data, slots
44–47 the extra strengths. The comparison keeps both `nLeading` and
the entire remainder in the identity $360C_{43}=\mathrm{pilot}+\mathrm{nLeading}-\mathrm{remainder}$. X218's `Lift.fast_degree` assigns weight zero
to tilt and spin, one to speed and one for each differentiation.
[`Flat`](../../lean-pressure/QS/Proofs/AlgFastRowsFlat.lean)
gives regularity after multiplying each correction by $z^4$.
When $U_2=LX_2=0$, $L$ kills its first two coefficients.
Consequently [`Bridge.projections`](../../lean-pressure/QS/Proofs/AlgFastRowsProjection.lean)
uses only orders 1, 2 and 4 of $360z^7 C_{43}$. These are negative
Laurent coefficients before scaling. For the normalized pilot N it
gives $N_1=N_2=0$ and, after that horizontal condition, $LN_4=0$.
There is no assumption on the constant coefficient of the residual.

### Low orders

Here $Q,C,M,N$ include the packed factors $3,24,12,360$ and the
powers $z^4,z^5,z^5,z^7$ respectively. The compiler's additional
common factor 4096 cancels. [The low jet](../../lean-pressure/QS/Proofs/AlgFastRowsLow.lean)
stores $L$-derivatives as successive blocks of nine variables. The
normalized differentiation rule for a jet of weight $j$ is
$f\mapsto V(j-z\partial_z-L)f$. It preserves truncation through
a fixed order. The checks include carry and support guards.
[Vanishing](../../lean-pressure/QS/Proofs/AlgFastRowsVanishing.lean)
cancels the nonresonant factors $m+L$ on elements killed by a power
of $L$. This avoids any assumption on the initial logarithmic degrees.

1. $N_1=-360\cdot32 V_1$ forces $V_1=0$. Riccati and C give
   $X_2=-n^2-A^2$ and $U_2=0$. Q gives $L^2Z=0$.
   [The second residual comparison](../../lean-pressure/QS/Proofs/AlgFastRowsPressure.lean)
   then gives $P=2A^2+n^2$.
2. Subtract $(96-960nI_2-192b_{02}-96\,\mathrm{pp})Q_4$ from $N_4$.
   Its second $L$-derivative is $18432P^2$. Thus $P=0$, and $A$ is
   scalar and nonzero since $2A^2=-n^2$ and $n\ne 0$. The first
   derivative now gives $(t+3I_2-\mathrm{pp}/n)LR=0$.
3. [The spin comparison](../../lean-pressure/QS/Proofs/AlgFastRowsSpin.lean)
   uses $C_3-18tQ_2$ to give $LR=n^2t/4+c$ for scalar $c$.
   Either factor in the product suffices to make $t$ and $LR$ scalar.
   This avoids specializing a profile parameter or using reality.
4. [The last pivots](../../lean-pressure/QS/Proofs/AlgFastRowsSeed.lean)
   use Riccati at order three and $2M_4-3Q_3=480AZ+\text{scalar}$
   to make $Z$ scalar. This replaces X250's use of $N_3$.
   Back substitution in $Q_3,C_4$ gives scalar $V_3,LH$.

### High orders

[The table](../../lean-pressure/QS/Proofs/AlgFastRowsTable.lean) uses
$R=2310r$ for integer entries. Give $z^i R^a H^b$ weight $i-3(a+b)$.
Since $LR,LH$ are scalar, differentiation by $L$ of such a coefficient
gains three in weight or gives zero. [Model.unique](../../lean-pressure/QS/Proofs/AlgFastRowsUnique.lean)
compares the actual solution with the two weights 0 and 1 of the table
through order 14. It uses the [indicial system](../../lean-pressure/QS/Proofs/AlgFastRowsMatrix.lean)
from X153 and X199, with the resonant slots $X_1$, $V_1,V_2$ and $U_1,U_3,U_4$
supplied separately. The comparison uses evaluated polynomials. It allows
algebraic relations between $R$ and $H$.

[Transfer](../../lean-pressure/QS/Proofs/AlgFastRowsTransfer.lean)
gains one more weight in M. Every summand with no explicit power of
$z$ contains at least two tilt factors. [The orders 8 and 14](../../lean-pressure/QS/Proofs/AlgFastRowsHigh.lean)
therefore give expressions $36AR^2-12RH$ and $-34AR^4+14R^3H$
of evaluated degree at most one and three respectively.
[Elimination](../../lean-pressure/QS/Proofs/AlgFastRowsEliminate.lean)
adds seven times $R^2$ times the first to six times the second, giving
$48AR^4$. Thus $R^4$ has a representative of degree at most three.
The first relation writes $(R+b/12)H$ as a polynomial of degree at
most two in $R$ alone. Multiplying by $(R+b/12)^3$ clears all powers
of $H$ without dividing. Transcendental $R$ would identify a monic
polynomial of degree seven with one of degree at most six. Hence $R$
is scalar. Together with scalar $t$ this contradicts `Angular.excludes`
using zero slope. The exclusion needs no `DegreeOne` hypothesis.
