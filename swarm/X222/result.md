# X222 · Signed limits on the pressure conic

**Statement 20, assigned lemma `QS.ParticularAlg.signed_limits` — proved in Lean.**
The [proof](../../lean-pressure/QS/Proofs/ParticularAlgRadial.lean)
and its `AlgSignedLimit*` dependencies introduce no holes. No GAP found.
The project audit still reports `QS.ParticularAlg.fast_branch`,
`QS.ParticularAlg.fast_early` and `QS.ParticularAlg.fast_pair` for
`QS.ParticularAlgebraicity.proof`. These lie outside the assignment.
All frozen statements, witnesses, existing generators and other targets
are unchanged. No frozen change proposed.

## Argument and departure from X153 G and X158 §2

The [proof guide](route.md) gives the scalings, the field constructions
and the identities used in each case. The main simplification is that
the first variation of the three rows Q, C and M eliminates the last
exceptional directions. This avoids both the higher N row and X158's
modified residual bound. The existing signature keeps `hv`. The same
proof with `clear hv` deleted establishes the stronger local statement

```lean
theorem signed_limits (h : Chart d J s) (w : Conic d s) : Signed.limit d s
```

Write $E=D/(p-X)$, $G=p^2+T^2$ and $A=4EG+2k^2$. If $A=0$, the
coefficient for the **reverse** derivation is zero. Then $G+k^2/4$
is constant, and $w=0$ works at a place with $1/k$ small. The
eigenvector rule for $1/k$ and closure of `Res` give the limits for
all derivative orders in `Signed.End`.

For $A≠0$, `ConicEnd.extract` projects the equations at a pole of $p$
and equips the resulting algebraic function field with the Euler
derivation and an order at infinity of $k$. The two weight bounds
from X199 and the substitutions for all jet slots are checked in Lean.
`ConicEnd.impossible` rules out every resulting system. At the exceptional
roots take a leading deviation among $G/k^2-g_0$, $X/p-x$ and
$(I^2+3tB)/k^2$. Reality excludes identically constant $G/k^2=g_0$.
With $L$ the negative order of the deviation, the last column can
contribute only at $L=-2$. Modulo the exceptional quartic,
`ConicEnd.full_rank` uses a three-column inverse there and a two-column
polynomial left inverse for arbitrary $L$. This forces every leading
coefficient to vanish.

Reusable parts include `ConicEnd.core_prime` and `ConicEnd.project`
for differential specialization inside a bounded stable algebra,
`ConicEnd.Curve.clock` for transporting the Euler estimates and
`ConicEnd.scale_three` for choosing and normalizing the first variation.

## Internal checks on source commit `7b454e3`

The incremental build of `QS.Proofs.ParticularAlgRadial` passed.
After a linter cleanup the full pressure check passed, including the
register and hashes, zero forbidden hits, a successful build of all
2,628 project files and an axiom audit of 76,223 declarations. There
are 51 declarations using `sorry` across the project.

```sh
SW_MEM_GB=5 LEAN_NUM_THREADS=1 SW_TIMEOUT=3600 swarm/sw lean-pressure X222 check.sh
```

Each of the four direct checks below reported exactly `propext`,
`Classical.choice` and `Quot.sound`, with no `sorryAx`. Reproduce with
`SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X222 lake lean scratch/X222Audit.lean`
using this scratch file in the pressure project.

```lean
import QS.Proofs.ParticularAlgRadial
#print axioms QS.ParticularAlg.signed_limits
#print axioms QS.ParticularAlg.ConicEnd.impossible
#print axioms QS.ParticularAlg.ConicEnd.extract
#print axioms QS.ParticularAlg.ConicEnd.full_rank
```

The two commands in [Reproduction](route.md#reproduction) passed.
`forms.py` compared the C and M forms with X199. `certify.py` regenerated
the following Lean sources. The kernel checks their polynomial identities
independently of the scripts.

```text
50d4e90e42d5df73e816c66c8a450699e3413b6b698e1901170f14dbe3122670  AlgSignedLimitRoots.lean
cedffbd70e248219f12746244cc4fa4fb9df430a7bdb29da077f141c5cbd06cf  AlgSignedLimitDiff.lean
6f8ee7e878a672dd7dfab5463c451cddc02c611a7b19554e9a8012b6a0bdbd70  AlgSignedLimitMatrix.lean
c954947261eadbb4f5cc69aefeab0a007483f923b46a4dd8786473473abda06b  AlgSignedLimitRank.lean
```
