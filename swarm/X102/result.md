# X102 result

| Frozen statement | Outcome |
| --- | --- |
| `QS.ProfileRelation` | Proved. The defect vanishes throughout a neighbourhood of `(1,0)`. |
| `QS.LevelTwo` | Proved in both directions, including on an empty interval. |
| `QS.Level2OfLevels` | Proved from the two hypotheses in its frozen statement. |

All three proofs are free of `sorry` dependencies. I found no gap in the source proofs and propose no changes to the frozen statements.

## Proof routes

**Profile relation.** In Cartesian coordinates, symmetry of the second derivative and curl-freeness give
$D_B\nabla f=\nabla(Bf)-DB\,\nabla f$. Differentiating $W$ with this formula, using $\mathrm{tr}(DB)=0$ and $\nabla F=2 DB\,B$, gives $B(W)=(\nabla F\times\nabla H)\cdot B$. The chain rule for $H=h(F,G)$ turns the right side into $h_G W$, while $W=w(F,G)$ gives $B(W)=G w_F+h w_G$. At an arc point, $W\ne0$ supplies a right inverse to $D(F,G)$, so the submersion theorem carries the identity to a neighbourhood of $(1,0)$. Differentiating the resulting zero germ proves the statement. This uses first derivatives of $h,w$ on a common neighbourhood and works for either sign of $w(1,0)$. This gives a Cartesian derivation of the flow-box identity in M145 §1. [ProfileRelation.lean](../../lean/QS/Proofs/ProfileRelation.lean)

**Level two.** For $c_f=(\langle\nabla f,e_1\rangle+i\langle\nabla f,e_2\rangle)/2$, the linear fibre coefficients are $c_f$ and its conjugate. Where $Bf=0$ on the axis, differentiating in the Bishop frame gives $c_f'=c_{Bf}-2\overline{c_f}Q$. The identities $c_F=K$ and $G=H=0$ on the axis then give $c_G=g$ and $g'=c_H-2\bar g Q$. The determinant in the oriented frame gives $W=4\operatorname{Im}(\bar K g)$. The constant $H$ defect imposes $h(1,0)=0$, hence $h_G(1,0)=0$ by the profile relation. Its linear defect is therefore $c_H-h_FK$. These identities identify every degree tested by level two in both directions. This argument derives each required axis derivative as it is used. [LevelTwo.lean](../../lean/QS/Proofs/LevelTwo.lean)

**Composition.** A pair gives a vacuum arc. At each parameter in the interval, the profile relation applies and the existing `isLevel_of_isProfile` gives level two. On the arc $F=1$ and $G=0$, so the profile identifies $w(1,0)$ with the required field value $W$. [Level2OfLevels.lean](../../lean/QS/Proofs/Level2OfLevels.lean)

## Reusable results

- `profileDefect_eventually_zero` gives an actual neighbourhood identity, stronger than the requested vanishing of every mixed partial.
- `isLevel_two_iff_normalCoeff` characterizes the level solely by its two values and one complex transverse derivative. [FirstFibreCoefficients.lean](../../lean/QS/Proofs/FirstFibreCoefficients.lean)
- `IsVacuumArc.hasDerivAt_normalCoeff` takes smoothness of the scalar at the point and $Bf=0$ there. The public lemmas for $K'$, $g'$ and $W$ apply on any open parameter set. [BishopTransport.lean](../../lean/QS/Proofs/BishopTransport.lean)
- For level two, the formal profile is used only for differentiability of $h$ at $(1,0)$ and the implication $h(1,0)=0\Rightarrow h_G(1,0)=0$. The proof also covers $K=0$ without division.

I did not pursue the transport of higher fibre coefficients. That belongs to the higher levels in X103's brief.

## Verification

`SW_MEM_GB=2 swarm/sw lean X102 lean/check.sh` passed on proof commit `dc2426f`. The checker verified 189 frozen hashes, found zero forbidden constructs and audited 4,300 declarations. Its entries for the three assigned proofs each list exactly `propext`, `Classical.choice` and `Quot.sound`. The existing `QS.GenuineRows_witness.proof`, which calls `ProfileRelation.proof`, also now has status `proved`.

I committed the proofs and lane records with git on branch `X102`. The sandbox allowed the git commits. The lane sync wrapper reported a read-only index and found nothing left to commit.
