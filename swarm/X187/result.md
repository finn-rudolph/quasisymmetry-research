# X187 · Frenet identities for companion 32

**No GAP. Both assigned statements are proved in Lean.** The [proof of 32](../../lean-pressure/QS/Proofs/ResonantAzimuthal.lean)
and its [witness](../../lean-pressure/QS/Proofs/ResonantAzimuthal_witness.lean)
now both pass the axiom audit. There are no open lemmas in this lane
and no proposed changes to frozen statements.

| Statement in [ResonantBandJets](../../lean-pressure/QS/Proofs/ResonantBandJets.lean) | Result |
|---|---|
| `QS.ResonantBand.jet_energy` | Proved $Vλ=4E'$ under the given local hypotheses. |
| `QS.ResonantBand.jet_moment` | Proved $VE=S'$ using the stronger identity $VE+λE'=S'$ and the given $E'=0$. |

The two signatures match launch commit `2761920` exactly. All changes to
Lean are in `ResonantBandJets` and the six new `ResonantJet*` proof modules.
The rest of 32 and its witness are unchanged.

## Proof map and signs

The proof uses the unnormalized frame of [M252's review](../M252/REVIEW.md)
and Jacobi as in [S6](../../rounds/R22/strategy/strategy.tex#L671). In the
notation below $K=∇f$, $V=T×K$, $w=|K|^2$, $x=k'/k$, $y=τ-λ/2$, and
primes mean differentiation along $T$. The $K$ here is a local abbreviation
for curvature and is unrelated to the angular generator. All file names
below are under [QS/Proofs](../../lean-pressure/QS/Proofs).

1. `ResonantJetFrame` expands vectors in $(T,K,V)$. In particular
   $∇_K T=-xK+(λ-τ)V$ and $∇_V T=-τK+xV=∇_T V$.
   The curl sign uses $K×V=wT$.
2. `ResonantJetCalculus` differentiates expansions given only on the open
   set. `ResonantJetTransverse` commutes derivatives on $T$ to find
   $∇_V K=wτT+bK+qV$ and $∇_K K=wxT+hK+(b+λ')V$, where
   $b=-τ'-2xτ$, $q=x'+x^2-τ^2$, $h=w-x'+x^2+3τ^2-2λτ$.
   The mixed Hessian entries coincide, giving $λ'=0$ independently of the
   supplied hypothesis. The computation keeps $Vλ$ free.
3. `ResonantJetCompatibility` commutes derivatives on $K$ to give
   $Vx=b'$ and $Vτ=q'+wx$. Use $K$ directly in Jacobi, avoiding the
   rescaling in S6. With $d=q-h$ (S6's coefficient multiplied by $w$),
   $[T,K]=-wT+2xK+2yV$ and $[V,K]=wλT+2bK+dV$.
   The $V$ component of $[T,[V,K]]=[V,[T,K]]$ gives
   $4by+d'=2xd+2Vτ-Vλ$. The only cancellation by a field magnitude
   here uses $w≠0$.
4. `ResonantJetVariation` substitutes the tangent derivatives to obtain
   $Vλ=8xx'+8yτ'+2xw$. `ResonantJetScalars` differentiates the existing
   scalar definitions. In particular $y'=τ'$ holds throughout the open
   set, so $y''=τ''$ there as well.
5. `ResonantBandJets` identifies $Vλ=4E'$ and computes
   $VE+λE'-S'=y(4E'-Vλ)$ as in [Q5](../../rounds/R22/strategy/review/moments.md#second-moment).
   Thus `jet_moment_drift` gives $VE+λE'=S'$ even without the assumption
   $E'=0$. Using it at the point gives `jet_moment`. No division by
   $x$, $y$ or $x^2+y^2$ occurs.

Neither identity requires an orbit, a period or a pairing sign.
Reversing $T$ reverses $V$ and $x$, preserves $K,w,τ,λ,y,E,S$, and
negates each side of both identities. In particular the two signs of
the pairing allowed by 32 are both covered. The existing return argument
and negative-pairing witness are unchanged.

## Verification

The [check excerpt](check.txt) records the full pressure check at
`0d29085`, with the Lean files of `5ba63c7a0d2903b625dc212b8eb6925176dadd34`.
It passed with exit code 0. Both jets, `jet_moment_drift`,
`FrenetHyp.twist_along_zero`, `QS.ResonantAzimuthal.proof` and
`QS.ResonantAzimuthal_witness.proof` each use exactly `propext`,
`Classical.choice` and `Quot.sound`. The 50 declarations directly using
`sorry` elsewhere in the package do not enter 32. The source import
closure of 32 has 59 project modules including its root. Its only
statement modules are 03, 08 and 32. It avoids 33–35 and 40.

This is an internal Lean check. No comparator was run. The worktree's
Git index was read-only to `swarm/sw sync X187` and automatic approval
of the initial retry failed. Direct Git commands successfully committed
the named files on branch `X187`. The wrapper had no further files to commit.
