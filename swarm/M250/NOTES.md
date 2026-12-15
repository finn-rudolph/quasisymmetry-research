STATUS 19:41 | now: wrapping up; optional extras only | since last: frame bridge (modes in equivariant frames; R, grad psi, cross products equivariant), psi smooth and close to Psi to first order, strain error for any reference; check PASS at 73c7ff5; result.md current | next: final check, sync

# M250 notes · 34 ZeroPairingJoin

Run Lean with `../swarm/sw lean-pressure M250 ...` from `lean-pressure/` (the sandbox scope caps at 4 GB;
env-var prefixes on the command line are refused by the permission layer). Deadline 22:58 EST.

## State at 73c7ff5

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

| `ZeroJoinDecay` | Fourier decay `|ĝ(n)| ≤ C/|n|^k` from `k` derivatives |
| `ZeroJoinAverage` | `|Ψ - ψ| ≤ 2π sup|∇Ψ| sup|v|` on a rotation orbit |
| `ZeroJoinStrain` | exact strain eqs for v (from 03, proved): div v = 0, (L_v g)(B,·) = -h dΨ, Bh = 0, h ≤ C|Dv|; error for any reference; |K|²B = K×∇Ψ + AK |

| `ZeroJoinReference` | rotation jointly smooth; psi smooth on every collar; ‖dΨ - dψ‖ ≤ 2πL |
| `ZeroJoinFrame` | modes of Σ f_k W_k for equivariant W_k; R, ∇ψ, cross products, invariant multiples equivariant |

These are inputs of the open lemmas (all sorry-free, checked with #print axioms); `check.sh` builds every file under `QS/`.
`result.md` (draft, committed) has the full account; keep it in sync.
| `ZeroJoinLocal` | global estimate on one slab from the three; K = R on an open W ⊇ S |
| `ZeroPairingJoin` | collar interval E ⊆ D from W |

Helper lemmas imported from M235's `QS/Proofs/PropagateFlow.lean` (rotation flow); 35 itself is not used.

## Design

Slabs are X155's: D_ε = {x ∈ cthickening r S : 0 ≤ τ(ψ - c) ≤ ε}, ψ the rotation average of Ψ, c = Ψ|S.
Modes: Cartesian components of the Fourier coefficients of φ ↦ Q_{-φ} v(T_φ x). Estimates are stated
for any componentwise bound M of v on D_ε (so F_ε ≤ √3 M), unconditionally (F_ε = 0 case trivial).
