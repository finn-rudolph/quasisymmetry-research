# X336 · Witnesses for 29′

**Both witnesses passed Lean.** The helix satisfies P5 and Π. The
moving example satisfies every hypothesis except Π on the whole
line and has nonconstant curvature. Both arguments are unconditional and
use only the three standard axioms. The statement awaits careful review.
The import restriction holds for 29′, 27 and 28. Witnesses 20–22 still
need separate work before deletion.

## Statement and reading

[QS.PressureP5Rigidity_witness](../../lean-pressure/QS/Statements/PressureP5Rigidity_witness.lean)
and [QS.PressureP5Rigidity_witness.proof](../../lean-pressure/QS/Proofs/PressureP5Rigidity_witness.lean)
are at `0936ddd` on X336. The register row is `draft X336`.
The statement SHA-256 is `9ca64434dcac7a78d16c9d8e15550dc74fb9a9ce1dff374f03f6ea0dcea8b784`.

The source is [29′, Witnesses](../../lean-pressure/statements/PressureP5Rigidity.md#witnesses),
as assigned in the [brief](BRIEF.md). I expanded the reference to
[29's two controls](../../lean-pressure/statements/PressureP6Rigidity.md#witnesses)
to spell out the signs, amplitudes and common hypotheses, and identified 19π
as the source of existence of the fifth-row representation. I read
“particular” as absence of all six pairs through degree four and “active”
pointwise as in 29. I found no ambiguity that changes the claim and
could state all of it. Both examples concern arclength data on all of ℝ.
Neither claims a spatial realization or a closed axis.

1. [X87](../X87/helix.txt). The particular helix has zero pairs through
   degree four, unit curvature, torsion, g, n and pp, zero tilt, I₂ = 2
   and j₂j₄ ≠ 0. `QuarticExample.helical` supplies P6. Its first projection
   gives P5, and `Pressure.P6.pi` gives Π. The witness states both
   explicitly. Constancy of k alone excludes a tested conic on any open
   interval, but the proof works directly from the rows.
2. [X164](../X164/controls.md#the-two-tests-on-one-conic). Using the actual
   `ClockQuadraticExample.exampleData t` keeps the clock, amplitudes and
   geometry on the same datum. For its positive root t, the type 1
   parameters are A(t), ω = n = t, ℓ₀ = 0, U = 0, V = V(t). Thus the
   quadratic pair is (−Vη, Vξ) even at the turn. Both quartics have unit
   squared amplitude. The matched speed is gn = 1/2, pp = 0, pp2 ≠ 0.
   The checked recurrence gives P5. `ConicFifthSlots.proof` supplies a
   representation on ℝ, so the universal test has an instance.
   `FullSpeedTest.proof` rules out H = L = 0 there. This proves ¬Π directly
   without using 29′. Two different curvature values separately disprove
   `ConstantOn`. The two consequences are stated explicitly.

`RegularOn` gives k > 0, n ≠ 0 and smoothness for the geometry and all
tested pairs. `CompatibleOn` includes g > 0, the gauge and the selection rule.
The whole line is nonempty, open and preconnected. The conic guards give
A > 1 and ω ≠ 0, so A² − 1 is positive. All derivatives here are ordinary
derivatives at interior points. The finite shape recursion differentiates
smooth coefficient functions, with m = 2,…,5, i < m, positive integer
divisors and nonzero k and n. The sums have j ≤ m in the strength expansion
and m ≤ j of matching parity in the transported terms. No natural
subtraction saturates there. The speed denominator 2 is nonzero in ℝ.
No extension off the domain, unstated choice of an expansion or new
generated data is needed.

## Retirement check

The full project import lists, including private imports and each root, are
in [imports.txt](imports.txt). [imports.py](imports.py) reconstructs the
[plan's cut](../../rounds/R25/X313_ending/static.py) at `258c293` and also
checks all 16 statement, proof and witness roots for 23, 25, 26 and 29.
It cross-checks the six witness closures with the project's comment-stripping
import parser. These are exact, internally checked source results.

| Witness | Statement closure | Proof closure | Of 101 | Of 16 |
|---|---:|---:|---:|---:|
| 29′ PressureP5Rigidity | 10 | 149 | 0 | 0 |
| 27 IndependentClockDimension | 11 | 64 | 0 | 0 |
| 28 IndependentClockExclusion | 11 | 70 | 0 | 0 |

I moved the mean and angular inverse on fourth-degree tables to
`QS.Lib.PressureInputFourth`, the shared chart to `QS.Lib.QuarticExampleChart`
and the chart proof before imposing P5 to `QS.Proofs.QuarticExampleInputs`.
The original users import the extracted code. The same change frees both
clock witnesses as requested in [INBOX.md](INBOX.md).
**Keep all three helpers.** Rerunning the theorem-only difference at
`0936ddd` gives 103 modules. The extra two are the new Lib modules,
which are used by both the old proof and surviving witnesses.

### Remaining witnesses for separate work

Each of 20, 21 and 22 reaches these 17 members of the original 101.
The names below complete the indicated module prefixes.

* `QS.Proofs.QuarticRigidity` followed by Chart, Coefficients, Columns,
  Fifth, FullLower, Inputs, Raw, Recode, Recurrence, Tests and Top.
* `QS.Data.QuarticRigidity` followed by FullBasis, FullLowerJets, FullRaw,
  HalfBasis, HalfLowerJets and HalfRaw.

21 and 22 also reach `QS.Data.QuarticRigidityHalfPivots` and
`QS.Data.QuarticRigidityHalfTests`. The first edges into the 101 are
listed per witness below, with the common prefix `QS.Proofs.` omitted on
the left. The complete paths start at the corresponding witness proof.

| Witness | Imports of Proofs.QuarticRigidityFullLower | Imports of Data.QuarticRigidityHalfBasis | Imports of Data.QuarticRigidityHalfRaw | Imports of Data.QuarticRigidityHalfTests |
|---|---|---|---|---|
| 20 ParticularAlgebraicity (17) | QuarticExampleLower, QuarticExampleRows | CubicExampleLower | CubicExampleSubstitution | — |
| 21 ParticularPlaces (19) | QuarticExampleLower | CubicExampleLower | — | HalfSpeedExampleRoot, HalfSpeedExampleRows |
| 22 ParticularConics (19) | QuarticExampleLower, QuarticExampleRows | CubicExampleLower | — | HalfSpeedExampleRoot, HalfSpeedExampleRows |

* **20.** The full-speed particular example and the half-speed example
  with cubic transport need sufficient row identities. Keep the unforced
  half-speed rows and their normalizations if retaining the current cubic
  corrections and substitution certificate. The cubic residual lemma in
  `CubicFirstExclusionArc` is outside the 101 and still used.
* **21.** The half-speed particular example shares `terminals` with the
  full-speed proof, hence the indirect full-speed imports. Separate that
  generic calculation. Preserve or regenerate the half-speed profile
  pivots and the three scalar polynomials testQ3, testQ4 and testC42 used by
  the Newton and substitution checks. The constant-tilt example is clear.
* **22.** Reuse the full-speed particular example from 20 and the
  half-speed one from 21, including the original frequency signs.
  The matched quadratic of 29′ has an active lower pair and cannot
  supply either particular-through-three example.

A possible shared replacement is to derive sufficient column tests from
`PressureInput.finalCheck_sound` in the new conic chart. `Conic.p5Rows`
already assumes P5. Reversing the calculation requires cancelling each
nonzero scale and the k²⁰ or k²⁰ω factor, then relating the slot numbering
and normalization to each example's substitution. This is a suggestion
for the separate work, with no change to 20–22 here.

## Checks

**Cluster.** [Job 33964391](../../rounds/R25/cluster_out/X336_witness/witness_33964391.txt)
on `swarm` at `f5058ab` passed, exit 0. Slurm cancelled the conditional rerun.
The [driver](cluster/build.sh) ran the following cached build on a private
copy at `0936ddd3d4e4de0c3b6ebf52b09f203a784b616a`.

```sh
LEAN_NUM_THREADS=3 lake build \
  QS.Proofs.PressureP5Rigidity_witness \
  QS.Proofs.IndependentClockDimension_witness \
  QS.Proofs.IndependentClockExclusion_witness \
  QS.Proofs.QuarticExampleLower QS.Proofs.QuarticRigidityFifth \
  QS.Proofs.PressureP6Rigidity_witness
```

Lake finished all 7,283 jobs in 4,204 s. The command peak was
43,753,504 KiB. For all six roots Lean printed exactly `propext`,
`Classical.choice`, `Quot.sound`. These are the four witness proofs,
`QS.QuarticExample.Lower.lower` and `QS.Quartic.Ellipse.fifth_ok`.
No new or inherited proof obligations in these targets. The separate
main theorem `QS.PressureP5Rigidity.proof` is a stub at this revision.
It is outside the witness imports. The package-wide audit on the
integrated revision belongs to ORCH under the pressure guide.

**Local.**

* At `0936ddd`, `bash swarm/X336/cluster/build.sh --small` built the
  local subset, printed the standard axioms for five roots and typechecked
  the proof with the two quadratic checks, 19π and 23F as arguments
  ([local.txt](local.txt)).
* At `1736cc9`, `SW_MEM_GB=4 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X336 lake build QS.Tests.PressureP5Interfaces`
  passed. The [examples](../../lean-pressure/QS/Tests/PressureP5Interfaces.lean)
  apply 29′ to the first witness and refute exactly the weakening that drops Π.
  `swarm/sw run X336 swarm/X336/imports.py` on this branch reproduces
  the import report, including the follow-up timing comparison.
  `swarm/sw run X336 swarm/X336/source_audit.py` checks the register,
  frozen hashes and forbidden constructs. All 205 frozen hashes agreed,
  with no forbidden constructs in 4,875 files ([sources.txt](sources.txt)).
  The blind packet of the statement had ten files.

### Time in ClockQuadraticExampleChecks

The quadratic check took 4,082 s here and the linear one took 593 s.
[M273](../M273/modules.tsv) recorded 1,143.3 and 917.2 s of own time,
respectively, or 1,162.7 and 924.7 s including imports. I found no
change to the calculation and could not identify the cause of the
slowdown. The runs used different nodes and degrees of concurrency.

I compared the sources in the [M273 cache](../../rounds/pressure-verification/JOBS.md)
at `621db2e` with the lane base. Every project module in each check's
closure was identical. X336 reduced these closures from 47 to 38 modules
and from 48 to 39. In both, only the import of the chart changed in
`QS.Lib.ClockQuadraticExample`. Neither check imports
`QS.Proofs.ClockQuadraticExampleInputs`, even indirectly.
`bash swarm/X336/cluster/chart_check.sh` confirms all four moved inputs
are [exposed](chart.txt) and equal the original definitions by `rfl`.
The inverse and degree-two terminal checks passed by `decide +kernel`.

Finally `bash swarm/X336/cluster/definitions.sh` follows project constants
in the body of `QS.ClockQuadraticExample.check` recursively. It loads the
old chart and example sources together in one scratch module and the
current example through its real import in another. The first comparison
showed different generated binder names because of the module names.
After removing macro scopes only on binders, the [comparison](definitions.txt)
shows that the printed Lean expressions
for all 235 types and all 225 available bodies agree byte for byte
(1,294,785 bytes per sorted listing). The ten declarations without
bodies are five structure types and their constructors. This checks
what can unfold. It does not measure how often the kernel unfolds it.
