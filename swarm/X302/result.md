# X302 · Witness 24 proved

[`QS.ActiveClockField_witness.proof`](../../lean-pressure/QS/Proofs/ActiveClockField_witness.lean)
proves [the frozen statement](../../lean-pressure/QS/Statements/ActiveClockField_witness.lean)
in full. No mathematical GAP, new or inherited `sorry`, or proposed change
to any frozen file. No cluster calculation or new generated data.

## Argument and reuse

[ClockTurnExample](../../lean-pressure/QS/Proofs/ClockTurnExample.lean)
takes the full-speed conic of [X164](../X164/controls.md#the-two-tests-on-one-conic)
with $A=2$, $n=-\sqrt8$, $g=-1/(2n)$, $I_2=n/6$ and $I_4=-n/72$.
The strengths come from [X179's solve](../X179/review/witness_check.txt).
X264's `conic_form` and `conic_riccati` give the geometry. ORCH supplied
X299's `CubicExample.analytic` and `full_zero` at `89cff81`, identical to
the module at `17c4cc3`. Keep one copy at integration.

* Write $K=k^2$, $\xi=K-2$, $\eta=-kk'/n$, $V=n/36$. The orbit of
  companion 23 gives $\xi'=-2n\eta$, $\eta'=2n\xi$ and
  $\xi^2+\eta^2=3$. Hence $(-V\eta,V\xi)$ obeys both signed transport
  equations with squared amplitude $1/54$. Compatibility uses $(-1,2)$
  in lowest terms and zero shear. At zero, $\sigma=0$ gives $k'=0$
  and $a_{22}=0$. Since $\eta'=2n\xi\ne0$ there, $k''\ne0$.
* As in [X296](../X296/result.md), recover $k^2=2+b_{22}/V$.
  `ActiveClock.modes_mem` places both phases in the actual arclength
  clock field. Thus `square_mem` and `algebraic` hold at **every**
  center. This avoids expanding the exponential and handles negative
  speed directly. The proof uses no X296-specific positive root.

[ClockTurnExampleRows](../../lean-pressure/QS/Proofs/ClockTurnExampleRows.lean)
uses M205's proved `q2_input`, `c32_input` and `q3_input` to identify
the reconstructed rows with their scaled jets. This avoids solving
for the shapes again. Since $G_c=0$ everywhere, $p_d,Y_c$ and all
their derivatives vanish. With $x=-n\sigma$, substitute
$36a_{22}=-k^2x$ and $36b_{22}=n(k^2-2)$. The amplitude then gives
$x^2=32k^{-2}-8(1+k^{-4})$. The existing `Packed.rewriteAll` checks
all three jets directly, using these identities, the profiles,
$n^2=8$ and $k k^{-1}=1$. Each rewrite is justified on the actual
data, and the final check requires zero remainders. There are no
intermediate tables or splits.

## Verification

Lean sources at `dc0d5aa`, [audit](audit.lean) and cached verification
at `3592100`. The [build and nine axiom queries](checked.txt) passed
with only `propext`, `Classical.choice` and `Quot.sound`. The two
replayed unused-variable warnings belong to `PressureInputPilot`.
Holding the profiles fixed, the audit checks that $C_{32}$ reduces to
zero for $V=n/36$ and that both $-n/36$ and $n/35$ leave nonempty
remainders with passing guards. These controls test the implementation
and do not assert uniqueness of the solution.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X302 lake build QS.Proofs.ClockTurnExample \
  QS.Proofs.ClockTurnExampleRows QS.Proofs.ActiveClockField_witness \
  QS.Tests.ClockInterfaces QS.Tests.PressureInterfaces QS.Tests.PressureInputControls \
  QS.Tests.PressureRowModelControls
cp swarm/X302/audit.lean lean-pressure/scratch/X302audit.lean
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X302 lake lean scratch/X302audit.lean
```

The sandbox mounts the worktree Git index read-only for `swarm/sw sync X302`.
The escalated sync request failed approval. Named Git commits succeeded
directly before calling the sandboxed sync wrapper. No lane-wide audit
or comparator per the pressure guide.

ORCH resumes via [AGENTS.md](../../AGENTS.md) and the
[restart instructions](../ORCH/WORKING_MEM.md), including the current
user decisions, repository rules and full [Lean](../../lean/README.md)
and [pressure](../../lean-pressure/README.md) guides at session start
and after compaction.
