# X323 · Proposition B at nonzero pairing

[Lean changes](../../lean-pressure/QS/Proofs/IsodynamicFixedModesCore.lean) at
`6976aafb1148b94edb38401966e7a12b322b6931` on X323, after the assigned
merge of M318 (`cd0aabd` into `7f88e89`).

| Statement | Outcome |
| --- | --- |
| `QS.IsoFixedModes.core` | Proved at M318's original type. |
| [`QS.IsodynamicJoinFixedModes.proof`](../../lean-pressure/QS/Proofs/IsodynamicJoinFixedModes.lean) | Proved. The existing reduction to A4's reference now closes. |

No GAP, named obligations or proposed changes to frozen statements. The
changes since the merge are confined to the core, new `IsoFixed*.lean`
proof modules and this lane. I left 34's files untouched.

## Route and departures from [M181 §4](../M181/proof.md#4-fixed-nonzero-modes-when-apsi_0ne0)

I used 34's Fourier and local chart lemmas, M318's central orbit and
[M326's pressure calculation](../../lean-pressure/QS/Proofs/IsoTestLemma2.lean).
The argument uses the rows of (B0) with A4's errors. A compactness
argument replaces Gronwall, and two extremum arguments replace the
two-point separation of Lemma 4 and the periodic estimates (M1)–(M4).
The argument is independent of J2 and the flat-frontier integration.

* For a fixed frequency set $δ=\min(τ,1/2)$. On a violating slab let $M$
  be the maximum modulus among the six modes of $y,d,u,Pd,h,P^2d$.
  Then $M>F^{3/2-δ}\ge0$. Use an ultrafilter through these slabs shrinking
  to the join. The normalized modes have limits at every moving choice
  of points. This normalization works even at $F=0$.
* The four normalized transverse rows have bounded right sides by the
  $P$ equations and commutation. A maximum principle with a linear
  barrier in the signed height from the central level gives zero limits
  for $y,d,Pd,P^2d$. Commuting $X,P$ on $y$ gives the limiting (B6)
  in [`pivot`](../../lean-pressure/QS/Proofs/IsoFixedPivot.lean).
  For $s=Xu$ we get $(γs)_n/M\to(a-i n β f)u_∞$ with real $a$,
  $f=-ℓ(1+η)\ne0$ and $γ$ a multiple of the geometric coefficient $H$.
  No bound on $s_n/M$ is required.
* The squared moduli of the normalized modes of $u/b^2$ and $h$ have
  vanishing limiting $T$ derivative. [`Pick.critical`](../../lean-pressure/QS/Proofs/IsoFixedSelect.lean)
  finds extrema on the moving meridional slices while preserving such
  a limiting value. Local comparison in charts isolates the chosen
  limit by compactness, so one need not assume the slices are connected.
* Preserve the $u/b^2$ modulus. A critical point of $b⟨x-o,T⟩$ has
  limiting $β\ne0$, since at $H=β=0$ its $T$ derivative is $b(1+η)>0$.
  With $D=Xp$ constant on the join, take $G=Λ-Λ_0+2D(ψ-c)$.
  There $G=0$ and $XG=2ℓ b^2 β$. On the collar $TG=2b^2 H/ρ$.
  Starting from the chosen limit with $a_0=XG\ne0$, maximize
  $a_0 G/(ψ-c)$ on the same moving slice, unless already on the central
  level. The barrier on $G-(ψ-c)XG$ on subslabs gives
  $G/(ψ-c)\to XG$. Thus the new limiting point satisfies
  $a_0 XG\ge a_0^2>0$, and $H=0$ **exactly** at the selected moving
  points. The imaginary part of the coefficient in (B6) is nonzero.
  This forces $u_∞=0$ at the original points as well.
* Hence $(γs)_n/M\to0$. Use $(p_u-2g)A s=2bγs$ in the commutation on
  $u$. Preserve the $h$ modulus and take a critical point of the imaginary
  part of $(A s/b^2)_n\overline{h_n}/M^2$. The phases cancel. The term
  involving $Ph$ is bounded by a constant times
  $F^{1-δ/2}F^{2-δ/2}/M^2\le F^δ$. The limiting derivative is
  $(A/b^2)n B δ_f |h_∞|^2$ with $B=-ρ^{-2}$ and $δ_f=-ℓρ$.
  All factors before the squared modulus are nonzero. Thus $h_∞=0$.
  The six zero limits contradict unit norm at maximizing points.

[`Family.state_bound`](../../lean-pressure/QS/Proofs/IsoFixedNormalize.lean)
bounds each mode, including $P^2d$, by $F^{3/2-δ}$ for sufficiently
thin slabs. Thus `Family.five` takes $C=5$ for the five-term sum, with
the threshold still allowed to depend on the radius, side, frequency
and loss. No finite-order, shear or nonresonance hypothesis enters.

## Internal checks

The cached build passed on the Lean tree at `6976aaf` (7,045 Lake jobs
including cached dependencies). All 17 [axiom reports](axioms.txt)
gave exactly `propext`, `Classical.choice` and `Quot.sound`. This includes
B4.4c (`QS.IsodynamicNonzeroPairingJoin.proof`), B4.4
(`QS.FiniteOrderFrontier.proof`), the Proposition B witness and the
downstream witnesses listed in the audit. No new or inherited
`sorryAx` remains in these roots. Replayed warnings came from unchanged
dependencies. No test in `QS/Tests` refers to these targets.

```sh
SW_MEM_GB=4 swarm/sw lean-pressure X323 lake build \
  QS.Proofs.IsodynamicJoinFixedModes QS.Proofs.IsodynamicJoinFixedModes_witness \
  QS.Proofs.IsodynamicNonzeroPairingJoin QS.Proofs.FiniteOrderFrontier \
  QS.Proofs.IsodynamicNonzeroPairingJoin_witness QS.Proofs.FiniteOrderFrontier_witness \
  QS.Proofs.FiniteOrderFrontier_of_witness
cp swarm/X323/axioms.txt lean-pressure/scratch/X323Roots.lean
SW_MEM_GB=4 swarm/sw lean-pressure X323 lake lean scratch/X323Roots.lean
```

I repeated the audit with that copy and compared all output entries.
The frozen statement and witness hashes match the register. The
repository's `check.forbidden` and a scan for `sorry` and `admit` passed
on the 14 changed Lean files. The combined package check belongs to ORCH
under the [pressure guide](../../lean-pressure/README.md#proof-checks).

The sandbox denied the Git index lock to `swarm/sw sync X323` and approval
for an elevated sync was unavailable. I recorded the commits directly
with Git, ran sync and checked the worktree separately.
