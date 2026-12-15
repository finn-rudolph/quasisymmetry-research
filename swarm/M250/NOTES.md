STATUS 19:07 | now: further general inputs of the open mode lemmas | since last: zero mode closed (00e5eef); proved inputs of §§3-4: interpolation (1) in one variable, return/period lemma, nonzero curvature point, node lemma; check PASS at 5ce448a; result.md drafted | next: refine result.md, final check by 22:30

# M250 notes · 34 ZeroPairingJoin

Run Lean with `../swarm/sw lean-pressure M250 ...` from `lean-pressure/` (the sandbox scope caps at 4 GB;
env-var prefixes on the command line are refused by the permission layer). Deadline 22:58 EST.

## State at 5ce448a

`QS.ZeroPairingJoin.proof` (in `QS/Proofs/ZeroPairingJoin.lean`) depends on exactly
`QS.zeroJoin_fixed_mode`, `QS.zeroJoin_high_modes` (`QS/Proofs/ZeroJoinEstimates.lean`).
Everything else is proved:

| File | Content |
|---|---|
| `ZeroJoinLeaves` | leaf continuity: open W ⊇ S_{t0} contains S_t for t near t0 |
| `ZeroJoinTorus` | K = R on S (order 0), Φ = rotation on S, S rotation invariant, rotation group law, isometry, thickenings invariant |
| `ZeroJoinFourier` | Fourier inversion at 0 with summable coefficients, weight 1/(1+n²) |
| `ZeroJoinSlab` | rotatingPullback, azimuthalMode, orbitMean ψ, joinSlab D_ε; invariance, ψ continuous, both slabs ⇒ open nbhd, global halving estimate |
| `ZeroJoinEstimates` | setting structure; the two open estimates (fixed, high modes) |
| `ZeroJoinFacts` | v = K - R smooth, Dv = 0 on S, v and Dv small on an open nbhd of S |
| `ZeroJoinShrink` | ψ is a function of s injective near t0; ψ = c only on S near S; D_ε ⊆ U for small ε |
| `ZeroJoinCompare` | orbit comparison: Grönwall on a compact collar + mean value inequality |
| `ZeroJoinMean` | exact zero-mean identity on the K-orbit; zero mode proved |
| `ZeroJoinDifference` | forward-difference node lemma (X155 §4), not yet used by the chain |
| `ZeroJoinInterpolate` | estimate (1) in one variable: `|g^(j)| ≤ K (1+C) F^(1-j/m)` (grid of mesh `F^(1/m)`), both ends |
| `ZeroJoinReturn` | periodic linear ODE: `|e^Λ - 1| |y(0)| ≤ ϱ ε P`; pure phase form (§3 period conditions, X186 §4) |
| `ZeroJoinCurve` | a closed regular C² plane curve has a point with `x'y'' - y'x'' ≠ 0` (§3 last step) |

The last four are general and are inputs of the open lemmas; `check.sh` builds every file under `QS/`.
`result.md` (draft, committed) has the full account; keep it in sync.
| `ZeroJoinLocal` | global estimate on one slab from the three; K = R on an open W ⊇ S |
| `ZeroPairingJoin` | collar interval E ⊆ D from W |

Helper lemmas imported from M235's `QS/Proofs/PropagateFlow.lean` (rotation flow); 35 itself is not used.

## Design

Slabs are X155's: D_ε = {x ∈ cthickening r S : 0 ≤ τ(ψ - c) ≤ ε}, ψ the rotation average of Ψ, c = Ψ|S.
Modes: Cartesian components of the Fourier coefficients of φ ↦ Q_{-φ} v(T_φ x). Estimates are stated
for any componentwise bound M of v on D_ε (so F_ε ≤ √3 M), unconditionally (F_ε = 0 case trivial).
