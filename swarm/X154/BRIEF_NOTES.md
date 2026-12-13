# X154 · Launch recommendation

**Launch.** This is the local gap in R22 between formal and actual
rotation, even if X151–153 succeed on the axis. The brief takes the
precise output $K-R$ flat from [Q5 §6c](../../rounds/R22/strategy/REVIEW.md#L141)
and prioritizes the definite primitive. It leaves the method open
and separates the regular $A=0$ transition as requested.

**Closest work.** [X82](../../knowledge/graph/256043c4.md) proves
analytic rigidity given two constant axis functions in the full-profile
case. [S6 Appendix A](../../rounds/R22/strategy/strategy.tex#L486),
[Q5 §5](../../rounds/R22/strategy/REVIEW.md#L111) give smooth
continuation there and propagation from an actual shell with angular
defects for $A\ne0$. [S6 Appendix D](../../rounds/R22/strategy/strategy.tex#L839)
gives all jets with the angular defect allowed. The new step is to
rule out a defect invisible in those jets, including plateaus
accumulating at the axis.

**First test, by hand, internally checked CLAIM.** The
[oscillator pilot](brief/pilot.md) bounds a disk gradient in
$L^2(r^{-2t})$ uniformly for $t\ge2$ using one component and only
the frequencies of the other separated from magnetic resonance.
Neighboring Fourier coefficients and radial integration by parts
recover the missing frequencies. Taking a disk curl in S6's actual
geometry puts the transported defect precisely at resonance to leading
order. This yields a proposed bound for $\partial_{x,y}U$ and
$\partial_\theta h_\psi$ by $\partial_{x,y}(U(p+|B|^2/2))$ plus
cutoff errors, including variable $w$ away from zero. No cluster run.

**Likely failure point.** The remaining scalar Laplacian estimate must
handle derivatives of $BU$. The magnetic flow preserves the disk
radius, whose level sets in the physical normal plane can be ellipses.
A circular logarithmic weight need not respect both operators. A
proof for circular sections at leading order with arbitrary flat
defects would already cut down the smooth exception. Slow phase loses
the frequency separation used in the pilot.
