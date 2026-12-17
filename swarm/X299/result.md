# X299 · Witnesses for 20 and 26

**PAUSED at [ORCH’s request](INBOX.md).** ORCH submitted and monitors
X299/rows, job 33409625 at `40597a5`, for the direct kernel calculation
[`QS.CubicExample.rows`](../../lean-pressure/QS/Proofs/CubicExampleRows.lean).
All my local commands have ended. The Lean sources at `14c193a` contain
both proof terms with no admissions. The two unconditional witness builds
and their final axiom reports await the matching cache.

- [20](../../lean-pressure/QS/Proofs/ParticularAlgebraicity_witness.lean).
  The full-speed clause uses already checked X264 data. The active-cubic
  clause has passed with the six-row equality as an explicit hypothesis.
- [26](../../lean-pressure/QS/Proofs/CubicFirstExclusion_witness.lean).
  The helix uses X264. Both moving examples have passed with the same
  equality as an explicit hypothesis. The proof that late modes preserve
  P4 is unconditional.

No mathematical gap, new named `sorry`, inherited hole in the checked
dependencies or proposed change of statement. All frozen files are untouched.

## Route

[20(a)](../../lean-pressure/QS/Proofs/ParticularAlgebraicity_witness.lean)
uses `QuarticExample.fullSpeed` from X264. It already gives P5. The conic
form gives $G_c=0$ and [analyticity](../../lean-pressure/QS/Proofs/CubicExampleGeometry.lean)
on the entire line. Both cubic pairs are absent, so the residual vanishes
by `P5.cubic_residual`. The same X264 helix as in 23(a) gives 26(a).

[20(b) and 26(b)](../../lean-pressure/QS/Proofs/CubicExample.lean)
share one realization of [X158 S](../X158/sharpness.md) with $c_{03}=0$.
I use $t=n=2w$ and represent each profile by $t^r f(t^4)/d$. The
[generator](../../lean-pressure/gen/cubic_example.py) changes basis from
X158's lift in $A,v,w$ using the fact that $w^4$ generates the even
power basis. Lean only needs the printed inputs. It proves existence by
[opposite signs and monomial bounds](../../lean-pressure/QS/Proofs/CubicExampleRoot.lean)
on $[4462,4463]/10000$, with $A>1$, $b_C>0$, $\mathrm{pp}>0$. Uniqueness,
the elimination argument and spatial closure are unnecessary.

* [`QuarticExample.Lower.half`](../../lean-pressure/QS/Proofs/CubicExampleLower.lean)
  reuses X264's `Given` with the existing half-speed recurrence and basis
  change. It supplies the six unforced formulas **before** assuming P5.
  X300 has this and the conic analyticity lemma.
* The [substitution](../../lean-pressure/QS/Proofs/CubicExampleSubstitution.lean)
  leaves $K=k^2$ and $\eta=-kDk/w$ free. Powers of $t$ in intermediate
  products exceed the byte range of a single CPoly variable. The
  [arithmetic](../../lean-pressure/QS/Lib/CubicExampleArithmetic.lean)
  groups by $K,\eta$ and the exponent of $t$ modulo four. It uses dense
  integer polynomials in $t^4$, checks the denominators and cancels lowest
  powers by exact division. The [application](../../lean-pressure/QS/Proofs/CubicExampleMoving.lean)
  verifies the inverse and each input slot. It cancels $2160K^{10}$ for
  five rows and $2160K^9$ for the last.
* [`force_P5`](../../lean-pressure/QS/Proofs/CubicExampleTransport.lean)
  uses 19's `DiskRows.increments`. For $(a_{31},b_{31})=b_C(-\eta,K-A)$
  the increments of $C_{42}$ and $C_{43}$ are $b_C(K-A)/5$ and
  $b_C\eta/5$. Using $Kp_D=w\eta$ and $\eta^2=2AK-K^2-1$ gives
  $K\Delta Q_4=b_Cw(10K^2-12AK+2)/5$. Consequently the **particular**
  residual is $a_{31}/5$. Its derivative is nonzero at the initial turn
  since $\xi(0)=\sqrt{A^2-1}$. The pair stays active by the circle identity.
* [26(c)](../../lean-pressure/QS/Proofs/CubicExampleModes.lean) changes
  all four late pairs on the same conic to unit oscillators. `column_eq`
  proves that suppressing any tested degree $j$ leaves every column with
  $1\le m\le j$ unchanged. It uses the shape and curl order estimates
  of 19. No regularity or vanishing of previous pairs is needed for this
  identity or for `lower_P4`.

## Checks and resumption

The [pending check](pending.sh) derives the exact two proof bodies from
the sources with just `rows : allRows = true` as a hypothesis. At
`14c193a` [all thirteen axiom queries](pending.txt) use only the permitted
three axioms. The inverse check, the first row separately and all five
arithmetic controls passed in the kernel. The six-row Boolean evaluated
to true locally. The [internal replay](replay.py) gave
[70 zero remainders](replay.txt) by ordinary division in $\mathbb Q[n]$
and rejected the opposite residual sign. The generator reproduced the
registered digest. Eight relevant tests passed with 6927 cached jobs.

```sh
swarm/sw run X299 lean-pressure/gen/cubic_example.py
swarm/sw run X299 swarm/X299/replay.py
bash swarm/X299/pending.sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X299 lake lean scratch/X299pending.lean
```

With the matching `QS.Proofs.CubicExampleRows` cache from ORCH, finish with
the following checks and save the final axiom output.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X299 lake build \
  QS.Proofs.ParticularAlgebraicity_witness QS.Proofs.CubicFirstExclusion_witness \
  QS.Tests.ParticularInterfaces QS.Tests.ClockInterfaces QS.Tests.PressureP6Interfaces \
  QS.Tests.PressureInterfaces QS.Tests.PressureInputControls QS.Tests.PressureQuarticControls \
  QS.Tests.PressureQuarticKeyControls QS.Tests.PressureRowModelControls
cp swarm/X299/audit.lean lean-pressure/scratch/X299.lean
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X299 lake lean scratch/X299.lean
```

For ORCH integration follow [AGENTS.md](../../AGENTS.md) and
[the restart instructions](../ORCH/WORKING_MEM.md), including current user
decisions and both full guides [Lean](../../lean/README.md) and
[pressure](../../lean-pressure/README.md). Preserve the main JOBS register.

## Calculation index text for ORCH

**20 and 26, witnesses.** The [generator](../../lean-pressure/gen/cubic_example.py)
supplies only [the defining polynomial and profiles](../../lean-pressure/QS/Data/CubicExample.lean)
of the half-speed example with an active cubic. To compare the 84,940 input
bytes run `swarm/sw run X299 lean-pressure/gen/cubic_example.py`. The
[root bounds](../../lean-pressure/QS/Proofs/CubicExampleRoot.lean) give positive
frequency, pressure slope and amplitude. [Direct substitution](../../lean-pressure/QS/Proofs/CubicExampleRows.lean)
combines all six [unforced formulas](../../lean-pressure/QS/Proofs/CubicExampleLower.lean)
with [19's cubic increments](../../lean-pressure/QS/Proofs/CubicExampleTransport.lean).
The calculation stores no intermediate coefficient tables.
