# X330 · 23H, half speed

**No GAP.** No new open lemma. No proposed change to a frozen statement.

**23H, `QS.HalfSpeedTest`, proved from the assigned input 19π.**
At `3fb3df743aaa34aeab40c74276cbb524cd4dc738` the
[proof](../../lean-pressure/QS/Proofs/HalfSpeedTest.lean) gives
`QS.HalfSpeedTest_of : QS.ConicFifthSlots → QS.HalfSpeedTest`
with only `propext`, `Classical.choice` and `Quot.sound`.
The wrapper `QS.HalfSpeedTest.proof` applies this to
`QS.ConicFifthSlots.proof`. This is the sole inherited `sorryAx`
in the tested revision. The proof of 19π belongs to X333.
Recheck the wrapper when integrating that proof.

## Argument and simplification

For the given type 2 conic, use 19π once to get a representation.
The conic orbit has infinite image on the interval. Independence
there gives `Orbit.fifth_unique` and identifies the supplied triple
with that representation, as in [NL1a §4](../X324/NL1a.md).

X328's recurrence includes the (3,1) wave with both phases. Three
kernel checks give the six P5 rows in $K=k^2$ and $η=-kDk/ω$.
Extract slots by `Row.zero`. Twelve pivots suffice out of the
[sixteen](../X324/chain_check.txt) for type 2. Through cubic order
solve for $B_{11}, B_{02}, j_2, B_{12}, B_{20}, pp, B_{30}, I_4$.
At quartic order solve for $B_{04}, B_{22}, B_{40}, pp_2$.
This leaves $B_{21}, B_{13}, B_{31}, U$ unsolved. The elimination
also leaves $V$ and $B_{03}$ free. It uses only the reciprocal
relation for $ω$. Compatibility is passed to 19π and supplies
$j_2 V=0$ via `Arc.selected` and the nonzero conic radius.

With $q=Q_4[-1]$ and $c=C_{42}[0]$, the four inputs of M330's
`half_B_excluded` follow by checked polynomial combinations.

| Input | Expression modulo the pivots |
|---|---|
| `rawQ` | $Q_3[0]$ |
| `rawM` | $10(3ωc-2Aq)$ |
| `rawP` | $5j_2 q+8ω(j_2 V)$ |
| `Breg` | $24$ times the 19π numerator, hence $1440B$ |

The first three vanish at the parameters of the arc. If $B$ vanished too, all four
would vanish at the same point, contrary to the arithmetic theorem.
The argument needs no division by $I_2$, a wave amplitude or $j_2$.

## Reuse and integration

- I extended `Pivots.column` and `Pivots.combine` in
  [conic_pivots.py](../../lean-pressure/gen/conic_pivots.py) for
  several weighted inputs. X328's original third-speed data replay
  byte for byte with this extension.
- `conic_pivots.py`, `ConicSlots` and `ConicFifth` are shared with X329,
  including `fifth_poly`, `p5Rows`, `Arc.selected` and the uniqueness
  and evaluation lemmas. Keep X329's full-speed fix in `ConicChart`
  and X333's public `mono_remap` when combining branches.
- Pinned proof uses M330 at `668cc93`. The updated M330 at `b5c18c8`
  keeps the four inputs byte-identical. I checked the application
  against that revision locally with the two large reductions as
  premises. The combined build and audit remain with ORCH under
  the pressure guide.

## Internal checks

[Commands and revisions](cluster/README.md) for the cached Lake builds.
The first attempt 33926466 failed extracting files at the scratch file
quota, cancelling 33926880. ORCH freed space and resubmitted unchanged
sources. The logs on `swarm` at `dee2d0a` are
[jets 33932246](../../rounds/R25/cluster_out/X330_jets/jets_33932246.txt)
at `5f15a65` and
[proof 33932247](../../rounds/R25/cluster_out/X330_proof/proof_33932247.txt)
at `3fb3df7`. Both exited 0. With cache setup, dependencies, profiles
and audits, elapsed times were 46m41s and 9m32s. Each used two cores,
with 192 and 16 GiB reserved respectively.

| Lake build target or separate profile | Wall s | User s | System s | Peak KiB |
|---|---:|---:|---:|---:|
| QS.Lib.ConicColumns | 235.44 | 15.05 | 4.73 | 1339236 |
| QS.Data.HalfSpeedLowerJets | 955.12 | 771.61 | 18.67 | 82160104 |
| HalfSpeedLowerJets profile | 880.73 | 812.57 | 31.16 | 82247676 |
| QS.Lib.ConicFifth | 57.74 | 10.05 | 3.29 | 1323856 |
| QS.Proofs.HalfSpeedTestChain | 49.66 | 12.38 | 2.88 | 1574588 |
| QS.Data.HalfSpeedPivots | 30.44 | 9.20 | 1.67 | 1571188 |
| HalfSpeedPivots profile | 17.33 | 7.69 | 0.87 | 1714140 |
| QS.Proofs.HalfSpeedTest | 52.81 | 6.08 | 3.22 | 1321308 |

The table includes imports. Lake timed the three new or replaced modules
at 795 s, 11 s and 6.1 s. The profiles spent 841 s and 4.32 s in type
checking. `checks2` through `checks4` and `Breg_check` use only
`propext`. The arithmetic and conic lemmas use the standard three.

Both [registered](../../lean-pressure/STATEMENTS.md) generators replay
to the recorded hashes. See [CALCULATIONS](../../lean-pressure/CALCULATIONS.md)
for the commands. Generation took 3.32 s and 3.36 s with peaks 32868 and
32972 KiB. Local register, frozen hash and forbidden-source checks passed.
Of 55 modules including the root, none is among the 101 to be retired.

## Reusing X333's fourth shape

[Job 33935684](../../rounds/R25/cluster_out/X330_shared/shared_33935684.txt)
ran the [comparison](cluster/shared.sh) at `48b026c` in 5m45s on
two cores with 192 GiB reserved. All three checks again used only
`propext`. Compare with the **profile** row for HalfSpeedLowerJets.
Both runs used the same six rows, quotients, terminal inputs, imports,
single Lean worker and profile flags. The comparison replaced
`four .half` only in the three quartic columns by the literal displacement
from X333 at `de4a00a`. It includes parsing and elaborating that table.
The jobs ran on different nodes, so the exact speed ratio may vary.

| Profile | Type checking s | Wall s | User s | System s | Peak KiB |
|---|---:|---:|---:|---:|---:|
| Direct | 841 | 880.73 | 812.57 | 31.16 | 82247676 |
| With the table | 247 | 338.08 | 260.19 | 7.11 | 21844336 |

The second profile omits the proof that the table represents the
fourth shape. [Job 33932251](../../rounds/R25/cluster_out/X333_shape/shape_33932251.txt)
checked it for 19π in 707 s (Lake command 738.50 s, 73103240 KiB).
If that proof is already required, reuse saves about 576 CPU seconds
on the columns and reduces their peak by 73%. The shape itself still
sets a peak of at least 73103240 KiB. A fresh build would have to wait
for it before starting the columns. These timings do not establish a
wall-time saving for the whole project.

I kept the direct proof on this branch. For the joint build I recommend
reuse if X333's table remains required. Generalize `Conic.p5Rows`
to take a fourth table with its `RepT` proof. For half speed use
`repT_eqv (env h).guards (four_ok h) HalfShape.check`. The other speeds
can pass `four_ok h`. This interface worked in the conditional local
test. The benchmark checked the column decisions alone. Any switch
requires regenerating the jets module and rechecking the application.
