# X289 · Ordinary zeros of curvature in statement 25

Both assigned lemmas in [ClockCurveExclusionLocal](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean)
are proved at `477267b`. Neither has an open proof dependency. I found
no mathematical gap and propose no change to the frozen statements.

- **`Curve.finite_zero` proved.** Absence of the first pair excludes the
  exceptional profile. The result retains both choices in `ZeroOrd`.
  For a sign $j$ with $j^2=-1$, the shift and $Kp$ are regular, and
  either $(p-jY)/K$ is regular or all of $p,Y,G/K$ are regular.
- **`Curve.first_zero` proved.** The proof gives regular $Kp,A,G$ and
  either regular $F$ or `IrregularAt`. At a zero of curvature the latter
  requires the first pair, $B=I_2=0$ and $d_0=33/16$. The hypothesis
  `ha : u.present 1 1` is unnecessary for this conclusion. I kept its
  name and the original statement, so Lean reports an unused binder.

## Argument and reuse

[ZeroPlace.ordinary](../../lean-pressure/QS/Lib/ClockZeroPlaceWitness.lean)
uses just `v.o u.z = 0` and `0 < v.o u.k`. It gives either `∃ j, ZeroOrd u v j`
or regular $Kp,A,G$ together with `IrregularAt`. The two deductions
[`ZeroPlace.finite` and `ZeroPlace.first`](../../lean-pressure/QS/Lib/ClockZeroPlaceConclusion.lean)
are separate from the classification. The second can be reused without
any activity assumption.

[The calculation](route.md) gives the order conventions, equations and
module map. The main change from X151 D and X152 J §1 and M part 1 is to
keep the oscillator terms in one comparison of the actual $Q_2,C,M,N$
rows for both systems. [ZeroPlace.iter_scaled](../../lean-pressure/QS/Lib/ClockZeroPlaceJets.lean)
applies X290's ramified order rule to weighted derivatives even when the
scaled limit vanishes.

The steep case reduces to a quadratic with no rational root. The second
residue with nonzero speed and spin contradicts the four rows at loss
six. At zero spin, comparing both signed factors preserves the weak
choice in `ZeroOrd`. Only the opposing tilt at exponent one needs the
full $120C_{42}$ from statement 21. That substitution allows an arbitrary
nonzero scale ratio and includes both seventh derivatives. At zero speed
one differential combination of $Q_3$ and $Q_2$ yields a linear system
whose solution forces the first cosine to be nonzero and $d_0=33/16$.

The arithmetic lemmas use `decide +kernel` on the existing inputs.
No new generated data, intermediates or register entries are needed.
All 37 `ClockZeroPlace*` modules are reachable from the witness.

## Verification

The cluster ran the following cached builds in `lean-pressure/`.

```sh
# cde1051, job 33402585
lake build QS.Lib.ClockZeroPlaceInitialChecks QS.Lib.ClockZeroPlaceSteepChecks \
  QS.Lib.ClockZeroPlaceSmallChecks QS.Lib.ClockZeroPlaceSlowChecks QS.Lib.ClockZeroPlaceSigned
# 477267b, job 33416267, with the matching cache from 33409367
lake build QS.Lib.ClockZeroPlaceConclusion
```

The four arithmetic modules passed in 33402585. ORCH checked
`Code.initial`, `Code.losses`, `Code.Fast.checks`, `Code.Fast.second`,
`Code.Small.verified`, `Code.Small.quartic` and `Code.Slow.verified`.
Each uses only `propext` and `Quot.sound`. The separate Signed target
failed in that job. Its repair passed in 33403686. The slow substitution
passed in 33409367. The final disk substitution uses the signed identities
and recovers the seventh $Y$ derivative from those of $p$ and $p-jY$.
The three previously timed-out disk lemmas passed individually at the
default budget. In 33416267 the combined target passed and both
`ZeroPlace.all_rows` and `ZeroPlace.classify` had just the permitted axioms.

The caches differ across these builds. Times below are in seconds and
RSS is the largest process peak in KiB.

| Job | Last issue or result | Wall | User | System | RSS |
|---|---|---:|---:|---:|---:|
| 33402585 | Signed recursion | 2985.84 | 3617.62 | 466.06 | 190931264 |
| 33403686 | Slow and disk substitutions | 244.22 | 259.41 | 21.39 | 10282804 |
| 33409367 | Three disk lemmas | 311.87 | 430.67 | 13.14 | 14883360 |
| 33416267 | Classification passed | 53.91 | 19.52 | 4.42 | 1967620 |

With the same Lean sources as `477267b`, Lake's `build --no-build`
preflight confirmed all dependencies current. From the worktree root
the following commands passed. Only the witness and local application
rebuilt, in 7.0 and 2.3 seconds respectively.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X289 lake build QS.Lib.ClockZeroPlaceWitness QS.Proofs.ClockCurveExclusionLocal
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X289 lake lean scratch/X289.lean
```

The scratch query was

```lean
module
import QS.Proofs.ClockCurveExclusionLocal

#print axioms QS.ClockCurve.Curve.ZeroPlace.ordinary
#print axioms QS.ClockCurve.Curve.finite_zero
#print axioms QS.ClockCurve.Curve.first_zero
```

Each returned exactly `[propext, Classical.choice, Quot.sound]`.
There are no new admissions. The four inherited admissions in this
checkout are the two units and two poles listed below. None enters
the three queried proofs. Verification here covers the X289 targets.

## Integration with X290 and X291

Merge the imports and six bodies in
[ClockCurveExclusionLocal.lean](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean).
Keep a single copy of `ClockUnitPlaceOrder` and `ClockUnitPlaceJets` from
X290 at `81bd74a`. Both files are byte-identical across the three lanes.

| Order of $k$ | Lane and imports under `QS.Lib` | Bodies to retain |
|---|---|---|
| Positive | X289, `public import QS.Lib.ClockZeroPlaceWitness` | `finite_zero`, `first_zero` |
| Zero | X290, `ClockUnitPlaceEnd`, `ClockUnitPlaceChecks`, `ClockUnitPlaceLiftChecks` | `finite_unit`, `first_unit` |
| Negative | X291, `public import QS.Lib.ClockOrdinaryPoleComparison` | `ordinary_table`, `ordinary_partner` |

The X289 bodies are `ZeroPlace.finite (ZeroPlace.ordinary hv hk) ha` and
`ZeroPlace.first (ZeroPlace.ordinary hv hk)`. The existing `finite_ord`
and `finite_bounds` join the zero and unit proofs. `ClockCurveExclusionBranch`
also uses the bounds on $Kp$ and $A$ directly. `ordinary_table` supplies
`small_regular` and `no_second_regular`, and `ordinary_partner` feeds
`ClockCurveExclusionMixed`. The combined revision is for ORCH to verify.
The frozen files and main JOBS register are unchanged.

For the orchestrator at session start and after every context compaction,
follow [AGENTS.md](../../AGENTS.md) and [the restart instructions](../ORCH/WORKING_MEM.md).
Reread the repository rules and the full `lean/README.md`, including memory
and generated data. For pressure also read `lean-pressure/README.md` and
the current user decisions in working memory. Carry this instruction
into every handoff.
