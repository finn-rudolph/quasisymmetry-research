# X127 surface proof lane

**GAP in the inherited, unfrozen `scaledLogPole_rows`.** In Lean, $0<\nu(w)$ also holds for $w=0$, while the source divides by $w$. I added $w\ne0$ to the local lemma. The frozen caller supplies it from $\nu(w)=\uparrow(-s)$, a finite value. This closes the hypothesis gap. I found no counterexample to the old lemma and propose no edit to any frozen statement.

| Frozen statement | Kernel status |
| --- | --- |
| `GermTypeIIFirst` | **Proved**, including the assigned `typeII_canonical_chart`. The frozen W12 row gives $2x_0^2=h_F$. The proof commit is `4b1b6a4`. |
| `NoLogPoleTX` | **Proved except for `QS.logPole_normalized_rows`.** The assigned `scaledLogPole_rows` now constructs the bounded chart in Lean. The remaining admission is its weighted exclusion. A written derivation and internally checked exact arithmetic are available. The chart and reduction are in `44bcca6`. |
| `NoSurfaceAlgCentre` | **Proved except for `QS.algebraicCentre_positionPole`.** The existing reduction supplies a generic place and an affine decomposition of the position difference. The speed bound, constant- and varying-ratio branches, and first transverse obstruction still need formal proofs. This lane did not advance that admission. |

## Canonical type-(ii) chart

For the arclength order $n>0$, choose a leading coefficient $c$ with $c^n=\operatorname{lc}(s)$. The balance $4\operatorname{lc}(t)=-\operatorname{lc}(s)^2$ lets us construct a uniformizer $q$ with $q^{2n}=-4t$ and leading coefficient $c$. The unit part has a binomial-series root, and inversion of substitution gives an ordinary Laurent coordinate change and its chain rule. With $p=q^n$, the speed $Dp$ has constant term one. This normalization also preserves both bounded residues.

Suppose a normalized chart letter or the speed has a first term of degree $d$ with $n\nmid d$. Taking its coefficient in the seven scaled field equations gives linear equations at $r=d/n$. A kernel computation of the top faces of the frozen field words and elimination force the variations to vanish whenever $r\notin\{1,2,3,4\}$. The inverse letters follow from the unit identities. This contradicts the choice of $d$. The normalized series therefore lie in $K[[q^n]]$. Descent of the whole localized chart and its derivation through $p\mapsto q^n$ gives $t=-p^2/4$ with the required speed and centre coefficient. X121's W12 identities then close the frozen statement.

This implements the nonresonance step of M176 §3 directly in the frozen seven-component field. It avoids an ambient Puiseux field. The canonical-chart construction itself uses the two leading-balance equalities without using its arclength-derivative hypothesis. The upstream proof of those equalities still uses arclength. Reusable results include Laurent substitution and its derivative rule, ramification and reflection of bounded residues, and `TypeIIJets.descend_chart`, which preserves the residue of the position difference as well as that of the centre.

## Logarithmic pole

The kernel checks integrality of the normalized logarithmic velocities, the formulas for all original chart letters, and their required differential identities. The remaining calculation uses three frozen rows. Their ordinary residues force four positive valuations. The scaled third-jet equation then shows $w/t^2$ has positive valuation. Giving $a,b,h,z,w/t^2$ weights $1,1,2,3,4$, the same rows and two derivatives of the first row strictly improve every valuation in a minimum that must be attained. This works directly over the given value group. It bypasses the source's two trace-difference cases, tame extension, and raw-row dictionary.

The exact word substitutions and support inequalities still need a sound Lean check, together with the weighted valuation argument. See the [derivation](log_pole.md), [reproducible exact computation](log_pole.py), and [transcript](log_pole.txt). The transcript's SHA-256 is `2be5717e300e06ed1f9385cb59090eb7dc7ddcbd1bb16d516d9dc0b1cddfdcb8`. This computation retains all fourteen profile parameters and is internal evidence for the formalization.

## Ideas not pursued

For the log pole, evaluate the frozen word polynomials in successive quotients of the valuation ring, with a sound rule discarding terms certified to have value above the target. For the algebraic centre, isolate the estimate $Ds=O(s^2)$ at the generic position pole before importing the two residue-ratio branches. The varying-ratio branch needs a bridge to the extra rows using `EightRowsAreFour`, as described in X111's review §3.2.

I stopped at the lane's context limit. The exact arithmetic has not received independent review.

## Verification

`swarm/sw lean X127 lean/check.sh` passed on the proof tree at `44bcca6`. It verified 200 frozen hashes, found zero forbidden constructs, and audited 14,394 declarations. The [audit excerpt](check.txt) gives the transitive dependencies for the three assigned statements. The sync wrapper reported a read-only Git index after explicit Git commits had recorded the files on branch X127.
