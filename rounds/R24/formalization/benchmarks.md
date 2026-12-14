# What the first pressure certificates cost

The three pressure rows C, M and N now share a proof by clearing denominators.
On these rows the largest kernel check takes about 12 seconds. All six
replay kernels accept the combined export under a 4 GiB address-space limit.
The measurements cover specific computations on the workstation. The
[whole-project estimate](implementation.md#cost-acceptance-and-recalibration)
remains provisional.

## Pressure identities in the constant-transform case

The equations use two inverse variables with relations $k k_i=1$ and
$\nu\nu_i=1$. The first proof used two extra polynomials to account for
these relations. In [M193](../../../swarm/M193/result.md) the proof substitutes
the inverses and clears denominators, for row N by $k^{12}\nu^2$. This
removes two large polynomials and reduces the number of product terms for N
from 52,499 to 23,489. The hypotheses on inverses stay in the theorem.

[M200](../../../swarm/M200/result.md) moved the multipliers needed to state
each identity into their own module. This change lets the build omit the
old auxiliary polynomials. The comparison used the three original row
proofs at `ac420cd` and the replacement at `c12abef`, integrated at `731507e`.
The measurements include the supporting Laurent proof.

| Measurement | Original | Replacement |
|---|---:|---:|
| [Kernel time for the largest check](../../../swarm/M200/measure/parts.txt) | 19.5–20.1 s | 11.3–12.4 s |
| [Sequential build of the changed modules](../../../swarm/M200/measure/build.txt), wall time | 57.4–60.0 s | 39.9–41.1 s |
| Peak resident memory for these modules | 2.81–2.86 GB | 2.12–2.17 GB |
| All three rows with the 19 shared modules, wall time | 132.1–137.3 s | 115.9–127.9 s |
| [Successful replays of the combined export](../../../swarm/M200/measure/replay_CMN.txt) under 4 GiB of virtual address space | 2 of 6 | 6 of 6 |

The build ranges cover two runs with cached Mathlib. The replay harness
limits virtual address space, which includes reserved memory. The four
failed replays ran out of address space. Treat them as incomplete. C alone
is close to break-even on build time and its export grows by about 0.6 MB.
Generating the new certificates took 5.24–5.29 CPU seconds. The original
generator alone took 3.57 seconds in its [recorded run](../../../swarm/M200/measure/gen.txt).

## What stays fixed

* The [comparison of exported types](../../../swarm/M200/measure/compare_CMN.txt)
  found 898 matching declarations among the inputs to the six row statements.
  The comparison includes the defining data and the hypotheses. Lean checked
  the new proofs, and the [corruption tests](../../../swarm/M200/measure/tamper.txt)
  exercise their sensitivity to changed inputs.
* The paper statements import mathematical definitions and exclude proof and generated data modules.
  `python3 lean-pressure/interfaces.py --files` lists the imported project files
  and fingerprints their contents. The 17 paper statements present at integration
  had identical fingerprints. Changes in a physical assumption, sign convention
  or conclusion require separate mathematical scrutiny.
* [Companion 19](../../../lean-pressure/statements/PressureRows.md) requires
  deriving the equations from the physical disk. The pilot concerns reductions
  on four inputs in one regime. It does not establish the derivation or the
  six other rows. See [X175's obligations](../../../swarm/X175/result.md#proof-and-certificate-obligations).

## The angular determinant

[M191](../../../swarm/M191/result.md) proved a general formula for the first
factor. [M197](../../../swarm/M197/result.md) checked one nontrivial set of
Taylor coefficients for the full eight-row problem. A direct Laplace expansion
hit the 4 GB cap. Reusing checked minors made the full determinant feasible.
For the degree and top coefficient alone, a weighted calculation used 34
leading coefficients. Its largest check took 1.3–1.6 seconds, compared
with 7.6–7.8 seconds for the full table.

The [sandboxed comparator](../../../swarm/M197/replay/verified.txt) accepted
both challenges with all six kernels and rejected the wrong sign. They check
different conclusions. The full challenge also includes the link to the
specified input jet and divisibility by the rigid factor. The general
determinant argument and its use in continuation remain open in Lean.

## Connecting the identities to smooth fields

[M201](../../../swarm/M201/result.md) constructs the differential ring and
proves the required rates and inverse relations from the smooth data of 19.
The argument applies to an open set in arclength. At this stage two steps
remain. One must derive those data from a physical disk and identify the four
table inputs with the mathematical rows. The latter step is a proof lemma
called `QS.PressureRowModel.InputIdentification`. Its type names a specific
encoding of the inputs, so it stays outside the 44 paper statements.
