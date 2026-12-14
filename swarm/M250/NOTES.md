STATUS 19:55 | now: reducing the zero-mode lemma to an orbit comparison | since last: 34 assembled in Lean, check PASS at 97260ad, proof depends only on 3 named sorry lemmas (X155 §§1,3,4) | next: zero-mean identity, then result.md

# M250 notes · 34 ZeroPairingJoin

Run Lean with `../swarm/sw lean-pressure M250 ...` from `lean-pressure/` (the sandbox scope caps at 4 GB;
env-var prefixes on the command line are refused by the permission layer). Deadline 22:58 EST.

## State at 97260ad

`QS.ZeroPairingJoin.proof` (in `QS/Proofs/ZeroPairingJoin.lean`) depends on exactly
`QS.zeroJoin_mean_mode`, `QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes`
(`QS/Proofs/ZeroJoinEstimates.lean`). Everything else is proved:

| File | Content |
|---|---|
| `ZeroJoinLeaves` | leaf continuity: open W ⊇ S_{t0} contains S_t for t near t0 |
| `ZeroJoinTorus` | K = R on S (order 0), Φ = rotation on S, S rotation invariant, rotation group law, isometry, thickenings invariant |
| `ZeroJoinFourier` | Fourier inversion at 0 with summable coefficients, weight 1/(1+n²) |
| `ZeroJoinSlab` | rotatingPullback, azimuthalMode, orbitMean ψ, joinSlab D_ε; invariance, ψ continuous, both slabs ⇒ open nbhd, global halving estimate |
| `ZeroJoinEstimates` | setting structure; the three open estimates |
| `ZeroJoinLocal` | global estimate on one slab from the three; K = R on an open W ⊇ S |
| `ZeroPairingJoin` | collar interval E ⊆ D from W |

Helper lemmas imported from M235's `QS/Proofs/PropagateFlow.lean` (rotation flow); 35 itself is not used.

## Design

Slabs are X155's: D_ε = {x ∈ cthickening r S : 0 ≤ τ(ψ - c) ≤ ε}, ψ the rotation average of Ψ, c = Ψ|S.
Modes: Cartesian components of the Fourier coefficients of φ ↦ Q_{-φ} v(T_φ x). Estimates are stated
for any componentwise bound M of v on D_ε (so F_ε ≤ √3 M), unconditionally (F_ε = 0 case trivial).
