# X263 · Mixed calculations in 14 and their uses in 15

**Proved.** The targeted builds and axiom checks pass on the Lean sources
at `60e75b2ca5cfcd5c435d75441525632205153051`. No GAP, new or inherited
open lemma in these roots, or proposed change to a frozen statement.
All checks here are internal.

| Frozen target | Result |
| --- | --- |
| [14 mixed rigidity](../../lean-pressure/QS/Proofs/BinormalMixedRigidity.lean) | Proved, including the actual quartic curls and the formal moving-arc exclusion |
| [14 witness](../../lean-pressure/QS/Proofs/BinormalMixedRigidity_witness.lean) | Proved |
| [15 slice rigidity](../../lean-pressure/QS/Proofs/BinormalSliceRigidity.lean) | Proved directly from the free identities of 12 and the slice argument |
| [15 witness](../../lean-pressure/QS/Proofs/BinormalSliceRigidity_witness.lean) | Proved |

See [selected output](checks.txt), [section 14](../../lean-pressure/CALCULATIONS.md#14-binormal-kernel-with-mixed-cubic)
and the [register handoff](REGISTER.md). ORCH should replace the draft
M232 data row and add fourteen rows. No edits to the register, frozen
sources, tests or old reports in this lane.

## From the disk to both companions

The [disk generator](../../lean-pressure/gen/rank_mixed_disk.py) uses the
same free jet recurrence as [the four rows](../../lean-pressure/gen/rank_mixed_rows.py).
Lean checks each solve from the defining disk operations and
`RankDisk.Rep.deriv` on earlier solves. This replaces the printed Lean
normal forms, stage JSON inputs, cofactors of $w w^{-1}-1$, separate
collected curls and the high part of $R_{42}$ with its twenty pieces.
The mathematical steps retained in [the proof](../../lean-pressure/QS/Proofs/RankMixedRows.lean)
are the open-set derivative prescriptions and their applications.

* The disk truncation is through total degree six. The potential uses
  $v-su$ through degree five before $\partial_u,\partial_v$. The
  longitudinal source runs through four, $\Lambda$ through three, and
  the inverse factor has coefficient $(-1)^i(i+1)$ at $u^i$, $0\le i<5$.
  The jet ring has indices through 12 and rejects differentiation at its
  top index. In the state ring $w=k^2$, $iw=w^{-1}$, $m=-s$,
  $x=Dk/k$, $y=\tau-I$, $f=f_2$. With $h=1$, $b=j=d_3=0$ the tilt law
  gives $Dm=1+2y/w$. The four final rows use the following largest indices.

| Expression | Terms | $x$ | $y$ |
| --- | ---: | ---: | ---: |
| $Df_2$ | 15 | 1 | 2 |
| $R_{31}$ | 55 | 3 | 3 |
| $R_{42}$ | 331 | 5 | 5 |
| $R_{43}$ | 239 | 5 | 5 |

* [The common cubic proof](../../lean-pressure/QS/Data/RankMixedCubic.lean)
  keeps $f_2,Df_2,D^2 f_2,D^3 f_2$ free. `RankRows.LFrame` needs
  $d_3=0$ directly and permits either value of the mixed coefficient.
  In 14, `InL` supplies $d_3=0$ using $e\ne0$. In 15, with $e=0$,
  the explicit $d_3=0$ hypothesis is still needed. The three
  [slice evaluations](../../lean-pressure/QS/Proofs/RankMixedLowSlice.lean)
  retain factors $w,3w,6w$ and require no row vanishing. Both 14 and 15
  now apply `RankDisk.freeIdentitiesOn` directly. The old interface
  `binormalSliceRigidity_of` accepting all of 12 is preserved.
* [The exact correction](../../lean-pressure/QS/Proofs/RankMixedLowThree.lean)
  is $R_{32}+4(Da-\varphi)+2I DQ+(2y DQ-(2xy-Dy)Q)/3=(w/6)D^2 R_{20}$.
  No division by $G=x^2+y^2$ occurs. The correction disappears because
  $R_{20}$ vanishes on an open set. The pivots $2w,3w$ are nonzero there.
  The $Df_2$ prescription can be differentiated twice. The $Df_3$
  prescription is used already in the fourth-degree tangent solve.
  The [two quartic curls](../../lean-pressure/QS/Data/RankMixedQuartic.lean)
  use eleven triangular slots. They contain neither $f_3$ nor $f_4$
  after substitution. Each final row is at most affine in $f_2$.
  The $R_{31}$ coefficient $-6we$ is used only in the mixed case.

## Remaining generated families

The inventory was 55 Proofs files (M245's three, X190's twelve, X201's
forty) and nine Lib helpers. There are 56 retired paths. The retained
eight now contain the three low-row proofs, the cubic pivot, three
short branch applications and the general inverse-factor lemma.
The 15 generated modules in Data group mathematical calculations.

* The source coefficients and smooth representatives are reused across
  derivatives, rows and both companions. The initial curl feeds the
  $3w$ pivot. The final row polynomials are evaluated over real numbers,
  series and fields, with the same addition tree for valuation proofs.
  Each comparison expands the entire relevant expression in Lean.
* [The pole generator](../../lean-pressure/gen/rank_mixed_orders.py)
  applies the common product, addition and order rules to every monomial.
  It keeps the distinct hypotheses on strict order, the two weights,
  and the regular pole's second coefficient. A single bound on the
  full sum would lose the cancellation of its leading coefficients.
* [Projection](../../lean-pressure/gen/rank_mixed_projection.py) checks
  the angular substitution, differentiated equation and scaling. The
  oriented polynomial is now an application of the scaled polynomial.
  Taylor comparison reduces $i^2=-1$ directly. The four jet calculations
  include the degree-three terms and the two deviations.
  [The leading equations](../../lean-pressure/gen/rank_mixed_face.py)
  require two differentiations and pseudo-division. The three roots are
  $(0,0),(-L/2,0),(-L/4,-L^2/16)$. Each has its own trial series,
  residuals and differentiated constraints in one file. Their determinant
  factors differ. Branch zero needs the pair test for
  $408 e^2+19(L+4)N$ with $L=w/G$, $N=G/m^2$. The other two retain the
  polynomial tests for $L^3-12L^2-144L-256$ and $7L^2-30L-48$.
  These tests use free residues and the nonzero mixed coefficient.
  Specializing away exceptional factors would change this argument.

## Reproduction and integration

1. `bash swarm/X263/recheck.sh generate` checks the free identities and
   reproduces all 15 files byte-for-byte. [compare.py](compare.py)
   reads the original inputs at `27814b6`, checks all 640 monomials,
   replays X190's solves modulo $w\,iw=1$, and checks M245's free cubic
   curls before imposing the pivots. It compares all 18 pole conclusions,
   the six sets of pole hypotheses, and the original projection,
   Taylor, face and matrix expressions. The extra command
   `swarm/sw run X263 swarm/M232/xcheck_disk.py` matched X157 at three
   rational jet inputs. Those samples are a cross-check only.
2. [Job 33321193](cluster/README.md#quartic) built the unsplit quartic
   module at `3aab0e3`. Its import closure is unchanged. The cached
   build took 1490.15 s wall, 3081.02 s user, 50.07 s system, largest
   process RSS 16033108 KiB. ORCH recorded a 21.5 GB batch peak. Both
   full curls reported the standard three axioms. Lake accepted the
   installed artifacts with `lake build --no-build QS.Data.RankMixedQuartic`.
3. `bash swarm/X263/recheck.sh roots` passed on the final pressure tree.
   It builds both proofs and both witnesses, `TransverseInvSource`,
   `RankOneInterfaces` and `RankSliceInterfaces`. All 28
   [axiom queries](axioms.lean.txt) report only `propext`,
   `Classical.choice` and `Quot.sound`. The remaining diagnostics were
   linter warnings. A targeted scan also checked all handoff digests,
   retired imports and section 14 links. No lane-wide audit or comparator.
4. **Downstream test assigned to ORCH.** `QS.Tests.OneCircleWitness`
   imports the proof of 16 and therefore 13. The local attempt timed out
   after 3500 s while rebuilding old transverse files, with 34 transverse
   modules built and no Lean error. Automatic approval rejected an early
   stop of my own timeout process. The run has ended. ORCH confirmed at
   17:52 that [this test](cluster/README.md#circle) will run with
   X261/targets on combined sources. At X261's `47b25b0`,
   `TransverseInvN` reaches `RankRowsSrc4` via `TransverseInvDegreeTwo`,
   `TransverseInvShape` and `TransverseInvSources`. Keep the X263
   `RankRowsSrc4` with unchanged inverse-coefficient signatures and let
   Lake recheck those consumers. No outstanding local job.
