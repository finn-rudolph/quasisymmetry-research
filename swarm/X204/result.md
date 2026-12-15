# X204 · Local transverse kernel invariants, companion 13

No mathematical GAP identified. I propose no change to the frozen statements.
The exact targets from M231 are used in
`lean-pressure/QS/Proofs/RankTransverseOpen.lean`. Module names below omit
the prefix `QS.Proofs.TransverseInv`. See [ROUTE.md](ROUTE.md) for the
mathematics and reproduction commands.

## Fixed curvature

**`QS.RankTransverse.constantInvariants` is proved.** The implementation
takes the entire original interval for the subinterval. At every Taylor center the
formal derivative of T vanishes. This uses no period or analytic
continuation.

The main departure from X157 is `Correct.constant` in `Constant`.
Take a pole of T over the kernel of the derivation. Scale by 1/T and use
the Q equation to solve for the second derivative. C, M, their scaled
derivatives and N give five polynomial equations. The projective and two
finite calculations in `Local` and `Residues` exclude every residue.
There is no algebraicity or power-rule assumption in this proof. The
argument works in a characteristic-zero differential field over the reals.
It only uses the corrected Q, C, M, N equations after the reduction.
In particular the two extra degree-four raw rows play no role here.

## Moving curvature

**`QS.RankTransverse.movingInvariants` is conditional** on seven
named lemmas in `QS.RankTransverse.V`. Each open lemma is a whole
theorem with `:= sorry`. The source arguments for those steps still require
formalization.

### Generic curvature, in Path

* `Path.norm_algebraic` asks for algebraicity of G over the field generated
  by the reals, i and K. Open because the test of a pole on a
  higher-dimensional differential orbit in X157/algebraic needs the
  compact charts and their differentiated polynomial eliminations. The
  ordinary power rule requires the curve reduction first.
* `Path.tilt_algebraic` asks for algebraicity of X once G is algebraic.
  The remaining transverse charts and exceptional signed cancellations
  of X157/algebraic, section “From algebraic G to the state”, still need
  to be formalized. Only X is needed here. The conic argument in
  `Conic` then recovers p,T, and `Curve` gives the algebraic curve and
  power rule.

### Local tests on the curve, in Tests

* `Path.zero_bounds` asks for G regular at K = 0 and either the
  residue of KX to precision K with the speed bound, or e = 0 and G
  of strictly positive order. The outstanding work is the signed
  dominant balances, the slow case and the vanishing KT case of
  X157/poles and X151/zero_places. `Drift` obtains the needed component
  bounds from the first alternative. `Ends` eliminates the second
  globally by regularity of G.
* `Path.bounded_decay` asks for X and p−X to have order at least
  −ord(K)/2 when K has a pole and both are bounded. The leading cones,
  the 8/7 tie and the matched powers in X157/bounded are open. The
  latter require the extra R42 and R40 rows in `h.system` and the
  extremum implication of `h.system.gauge`. The decay estimates already
  imply T regular by Riccati and H22 = e/4 by `Decay`.
* `Path.fast_test` concerns X regular and p−X unbounded at a pole of K.
  It asks for e equal to 2 or 23/8, T regular, θ = −ord(K)/2, and X
  vanishing. The speed and signed comparisons in X157/poles and
  the exceptional resonances in X157/fast remain. The stronger
  tilt estimate then follows by `Drift`.
* `Path.linear_test` concerns X unbounded at a pole of K. It requires
  the two possible values of the residue y of X²/K and their real
  profile equalities in `LinearEnd`. The outstanding computations
  are the exclusions of non-linear exponents in X157/poles and the
  mixed leading spin case in X157/linear. `Ends` uses the equalities
  to prove that if one pole is linear, all are linear with the same y.
* `Path.lift_test` asks for common real Laurent coefficients of
  K(T−t) and K(p−2X) through the reciprocal term at these oriented
  linear ends, and two specific coefficient identities. This requires
  the indicial exclusions and the simultaneous coefficient solves
  through order four in X157/linear. The signed square root of yK
  exists in the ambient Laurent field by `Root`, using positivity of
  the real formal constant term and Hensel lifting. Its sign is chosen
  separately at each order.

## Checked reductions and reuse

* `System`, `Taylor`, `Correct` carry all six actual V rows, including
  the three z pivots, through the smooth and formal algebras. The
  reductions to Q, C, M, N include the differential subtractions in
  X157/vcheck. The raw R42 and R40 remain available. `Orbit` closes
  the seven-state field using the signed projection of the second jet.
* `Falling` normalizes arbitrary jets with the single power-rule factor.
  The factor need not belong to the curve. `Place` and `Order` detect
  constants by finding poles over the kernel of the derivation.
* `Lift` uses K(T−t) or K(p−2X) as a global coordinate when one has
  nonzero slope. `Linear`, `Flat` and `FlatQ` then prove the repeated
  root alternative or exclude the flat case. `Bounds` proves regularity
  of the two conserved quantities. `Glue` and `Assemble` turn conclusions at
  all Taylor centers into conclusions on a smooth subinterval by
  uniqueness of the cubic coefficients.
* At finite nonzero K, the norm pole and the signed cancellation are
  distinct tests. `Small` uses one determinant of the two signed rows
  to handle all the spin orders when the tilt is bounded. The
  ordinary-jet rows and the signed rows in `Weight*` and `Signed*`
  were verified by homogenization of the same corrected equations.
  At resonance with a pole of G, the indicial test and C leave a
  nonzero term in N. With G regular the four signed tests force K
  to vanish in the residue field. Thus the entire finite nonzero
  curvature test holds from the power rule, with no further holes.
* In the oriented linear chart, write W = X²/K − y. Differentiating
  W gains one power from bounded T and the expansion of K(p−2X).
  The power rule yields W = O(1/v²), hence X−v = O(1/v). Differentiate
  W−yd/K, with d the coefficient of v in K(p−2X), to gain one more
  power. This recovers the needed X coefficient yd/2 without a
  separate series calculation. See `TiltLift`.

## Verification

The build of `QS.Proofs.RankTransverseOpen` passed on the sources of
proof commit `115577c`. See [checks.txt](checks.txt) for the build result,
the seven source locations and the per-theorem axiom tests. The axiom
sets for `constantInvariants`, `Flow.correct`, `Correct.constant` and
`Path.unit_test` contain only `propext`, `Classical.choice`, `Quot.sound`.
The test for `movingInvariants` also reports `sorryAx`. These are internal
Lean checks. No independent referee check is claimed.

The 141 generated files matched the generators with `--check`.
[ROUTE.md](ROUTE.md) contains the commands and aggregate hash.
The Lean modules are tracked in git and do not run the Python scripts.
Build with the lane wrapper from the worktree root, using one thread
for the large individual reductions.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=4 SW_TIMEOUT=3600 flock swarm/.state/pressure-slot-1.lock swarm/sw lean-pressure X204 lake build QS.Proofs.RankTransverseOpen
SW_MEM_GB=4 SW_TIMEOUT=3600 flock swarm/.state/pressure-slot-1.lock swarm/sw lean-pressure X204 check.sh
```

**Full check unfinished.** I ran the pressure `check.sh` on `115577c`.
The register and hash step reported 174 rows and 136 frozen files.
The forbidden-construct scan reported zero hits. The project-wide
Lake build passed all 9,648 jobs. The lane deadline cutoff interrupted
stage 4, the global axiom audit, at 03:07:55 EST, with outer timeout
exit 124. This is not a `check.sh` PASS. The earlier per-target
axiom run completed separately. I used the shared build lock from
the 01:15 INBOX message. Queuing for other pressure checks reduced
the time left for the last run. The final two files here and the
status update change no Lean source.
