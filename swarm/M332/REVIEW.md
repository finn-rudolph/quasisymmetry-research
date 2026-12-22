# M332 proof review at `e6f2163542b1e8cf5d15aa158c0b32ad2cf018af`

**ACCEPTED for the four proof cleanups.** The seven-pivot arguments give the same eight
arithmetic inputs as at int-end. The shape substitution is justified, and the deleted evaluators
have no surviving proof consumer. I found no mathematical GAP, new trust mechanism, named
`sorry` obligation (new or inherited at these roots), or change proposed to a frozen statement.
The statement and definition trees are unchanged.

**The Jacobian cutoff is sound at the library level.** The four roots passed on the tree
immediately before the cutoff. Their rebuild with it remains open for ORCH. There is also a
reproducibility issue in eight older table headers, detailed below.

## What ran

- `fb9f5b2` and `4f6e39f` have identical `lean-pressure` trees. I compared the changes with this
  base and checked the driver and both logs on `swarm` under `rounds/R25/cluster_out/`.
  The 14 changed surviving Lean modules before the cutoff have exactly the 37 modules of
  [after_targets.txt](cluster/after_targets.txt) in their reverse closure, including themselves.
- `M332_build/build_33952899.txt` at `4d6f6cc` shows **both Lake stages passed**. The first
  rebuilt 40 modules in 2,143.24 s with peak 82,174,704 KiB and the second 37 in 1,473.13 s
  with peak 21,469,620 KiB. These are command peaks. All 40 module times in [result.md](result.md)
  match ORCH's [INBOX](INBOX.md) table. The log shows totals and the last build lines.
  The job itself exited 1 after reporting standard axioms for the four roots and two implications.
  Its probe lacked imports for 12 auxiliary names.
- The driver at `37eaa6b` imports the missing modules. `M332_axioms/build_33966991.txt` shows
  zero rebuilds, 18 distinct successful axiom reports and exit 0. Both jobs and the parent of `d6ff0a5` share
  `lean-pressure/QS` tree `610b6c45c7cb4ea4ef9b4ee8010e5553572c122c`.
  The four roots below, `FullSpeedTest_of`, `HalfSpeedTest_of`, `Conic.p5Rows` and
  `Conic.eval_unitPoint` use `propext`, `Classical.choice` and `Quot.sound`.
  `ThirdSpeed.{checks4,rawR_check,rawS_check}` and
  `HalfSpeed.{checks2,checks3,checks4,rawQ_check,rawM_check,rawP_check,Breg_check}` use only `propext`.

Targeted cluster evidence before the cutoff

~~~text
Lean: QS.ThirdSpeedExclusion.proof, commit 37eaa6bb7858aa6e13cad4c5e3a50bbcb34fd090, check passed
Lean: QS.FullSpeedTest.proof, commit 37eaa6bb7858aa6e13cad4c5e3a50bbcb34fd090, check passed
Lean: QS.HalfSpeedTest.proof, commit 37eaa6bb7858aa6e13cad4c5e3a50bbcb34fd090, check passed
Lean: QS.ConicFifthSlots.proof, commit 37eaa6bb7858aa6e13cad4c5e3a50bbcb34fd090, check passed
~~~

At the **review tip** I ran the following cached build on cores 8–9 with 4 GiB.

~~~sh
SW_MEM_GB=4 LEAN_NUM_THREADS=1 swarm/sw lean-pressure M332 lake build \
  QS.Lib.PressureInputShape QS.Lib.PressureInputEqv QS.Lib.ConicSlots QS.Lib.ConicFifth
~~~

It rebuilt 11 modules successfully. My `#print axioms` probe found just the standard three for
`PressureInput.{rep_bf,rep_row,repT_eqv}` and
`Conic.{four_ok,p5Rows,eval_unitPoint,eval_fifthPoly,consequence}`.
In separate scratch modules I included the committed rows, pivots, actual half displacement
and proof applications through `excluded` or `nonzero`. All 41 pivot checks and all three
`checks2` passed with `propext` alone. Both private `inputs` lemmas passed with the standard
three. Only the applications took the unbuilt `checks3`, `checks4` and, at half speed,
`eqvT (four .half) HalfShape.displacement = true` as explicit extra premises. I also used the
`rawF_below` simplification below in the full-speed scratch application. These conditional
checks do not close the post-cutoff roots. No package audit or comparator was run.

## Independent check of the eliminations

I decoded the Lean integer lists and flattened chunks in SymPy, independently of `Pivots`.
I extracted digits 5 and 6 at $(10+e,b)$, removed these powers and undid the integer scales
checked against the column multipliers. In order $Q_2,Q_3,C_{32},Q_4,C_{42},C_{43}$ these are
$(243,8748,23328,393660,524880,131220)$ for 26C and $(3,12,48,60,120,90)$ for 23H.
I expanded the 15 and 16 original sums and both sets of 11 new sums, including the guard
multipliers, as polynomial identities. All 53 differences were zero. I also solved the raw
slots successively over the rationals, back-substituted and compared the two reductions
with the unchanged M330 polynomials. This checks the interpretation of the weights as well
as the stored sums.

**26C.** With $j_2=0$, the slopes for $B_{11},B_{02},B_{20},B_{12},pp,I_4,B_{30}$ are
$32\omega^2/9,-32\omega^2/9,\omega/6,-64\omega^2/3,-2/3,-1,-160A\omega^2/9$.
Write $C_i=C_{42}[i,0]$, $r=C_{43}[0,1]$, omitting a final zero slot index elsewhere.
The four combinations, in order `rawQ2, rawQ, rawR, rawS`, are

$$
\begin{aligned}
&243Q_2[-1],\quad 3645Q_3[-1],\\
&7873200\big(Q_4[-1]-4A\omega C_2-2\omega r-\tfrac43\omega C_1\big),\\
&492075\big(Q_4[0]+(20A^2+\tfrac{16}3)\omega C_2+18A\omega r-4\omega C_0+4A\omega C_1\big).
\end{aligned}
$$

These give exactly the old 6, 20, 35 and 29 terms after dropping the solves for
$V,B_{04},pp_2,B_{22}$. Neither $B_{03}=0$ nor a nonzero wave is needed.
The 16-solve Python diagnostic never enters the Lean argument.

**23H.** The slopes for $B_{11},B_{02},j_2,B_{12},B_{20},pp,B_{30}$ are
$8\omega^2,-8\omega^2,-1/2,-48\omega^2,16\omega^2/3,-2/3,16\omega^2$.
Set $q=Q_4[-1], c=C_0, s=C_1, t=Q_4[1], u=Q_4[0]$ and let $N$ be the remapped
`coeffB` numerator, $60B$ before elimination. I checked the 22-coordinate move, including
$(V,U)\mapsto(8,7)$. In order `rawQ, rawM, rawP, Breg` the sums reduce to

$$
\begin{aligned}
&Q_3[0]-4\omega C_{32}[0],\\
&30\omega c-20Aq-30A\omega r+40A\omega s-5u,\\
&5j_2(q-6\omega r-4\omega s)+8\omega(j_2V),\\
&24N+480\omega(t+3\omega r+2\omega s).
\end{aligned}
$$

They reproduce the old 25, 55, 87 and 6 terms without solving for $I_4,B_{04},B_{22},B_{40},pp_2$.
The corrected $q-6\omega r-4\omega s$ has $V$ slope $-8\omega/5$. The last term of `rawP`
therefore has the required plus sign. `Arc.selected` supplies $j_2V=0$ on either compatibility
branch. The assumed zero of the actual fifth test supplies $N=0$ via `eval_fifthPoly` and $60\ne0$.

For both proofs `Row.zero` uses conic independence on the given connected arc. Each
`consequence` uses `checkSum_sound`, a nonzero leading integer and already vanishing inputs.
The reciprocal guards follow from $A>1,\omega\ne0$. All eight output polynomials use just the
first five coordinates. `eval_unitPoint` transfers their zeros to one point per arithmetic chain.
23F keeps its 14 solves and five consequences, including the pole order and the sixth coordinate
for the tests involving $V$.

## Shape, replay and retirement

- In [ConicSlots](../../lean-pressure/QS/Lib/ConicSlots.lean#L85), `hY` represents
  `Pressure.shape d 4` at the same chart, interval and bound $B=64$. Restriction to degree
  five supplies the derivative margin of `rep_terminal` at four. All three fourth columns use
  that same table. Full and third speed pass `four_ok h`. At half speed `repT_eqv` uses the
  chart guards and `HalfShape.check` in the correct direction, including the free solve.
  Only the import and the three fourth-column table arguments changed in `HalfSpeedLowerJets`.
  The row and quotient literals are identical. The 798 → 246 s jet timing excludes the shared
  707 s shape already needed by 19π.
- I ran the X313 JSON producer and all 16 generator commands of [replay.sh](replay.sh)
  with `--m330` coverage individually via `swarm/sw run M332` into a fresh output directory,
  checking each exit status. The JSON hash is `736e4158…d5f9d`. All **32** generated Lean files
  matched byte for byte. I checked their register digests and those of the four statements,
  `PressureConic`, `PressureFifthSlots` and `PressureShape`. Expanding the 407 and 452 numerator
  aliases in `FifthInputs1/2` reconstructed the complete base files byte for byte, including
  denominators and factor references.
- At the base only `ConicFifthSlotsEval` imported the two regular evaluator tables. Neither
  contraction theorem had a caller. The current import graph has no missing module and the
  live generators replay without `projected_eval.py`. 19π uses `Fifth.from_shapes` with both
  checked bridges. In 23F and 23H `fifth_unique` transfers the resulting values to **any**
  supplied triple. The conversions, pole step and arithmetic chains remain. The two obsolete
  register rows are gone. Historical `swarm/M330/{replay.sh,compare_m279.sh,c03_probe.py}`
  still expect retired artifacts and need the old revision for those steps.

## Jacobian cutoff and remaining work for ORCH

I applied [X328's patch](../X328/cluster/jac.patch) with `git apply --no-index` to the parent
file and compared bytes. It exactly reproduces `d6ff0a5040199373213842ff868fa9267cac900e`,
the last change under `lean-pressure/` and the sole source change since the cluster checks.
For $1\le m\le n$, $k=\max(1,m-1)$ satisfies $1\le k\le n$ and $m-1\le k$.
`InsOk.mono` is valid even at $m=1$. `rep_jac` still receives the shape through $k+1$
and `rep_hc` extracts the requested degree. `rep_bf` has the same statement.
I also changed only that cutoff in a temporary Python mirror. Both fourth shapes and all three
jet modules regenerated identically. X328/jac 33935235 tested the third-speed columns in
scratch on `ba5dd32` (713.07 s, 61,743,892 KiB). It did not build this revision.

I recomputed the reverse imports, removed X313's eleven edges in the three specified files
and joined the result with the [census](../../rounds/R25/lean_redundancy_census/module_costs.txt).
There are **2,162** modules including `PressureInputShape`, 2,130 with costs totaling 159,625.2
module-seconds. Of the 101 planned deletions, 90 fall here (58,512 s), leaving **2,072** on
this graph. None of the changed modules imports the cut. These sums of historical timings
measure work across modules. I agree with scheduling the cutoff after the deletion.

Heavy modules at the [writer's threshold](jac_rebuild.txt) of 600 s or 50 GB, grouped by
namespace. My list agrees with all 31 census entries and their cut flags.

| Group | Modules |
|---|---|
| Kept `QS.Proofs` | CubicExampleRows, PlaceMixtureJCheck, ClockProfileIdentity, ClockProfileSteps, AlgStarDirect, PlaceSpinLiftDropVerify, QuarticExampleRows, ClockQuadraticExampleChecks, PlaceMixtureHalfCheck, ClockLinearExampleChecks, PlaceZeroSignedQuarticCheck |
| Kept `QS.Lib` | ClockOrdinaryPoleDivergentCheck, ClockZeroPlaceSlowChecks, ClockDivergentCheck, HorizonSectionCheck, ClockZeroPlaceSmallChecks, ShellCutCheck |
| Kept `QS.Data` | ClockSylvesterTests, QuarticRigidityBoundQ4 |
| Cut `QS.Lib` | ClockDiskInputFiveShape, ClockDiskInputFiveCompare, ClockBoundedCheck, ClockDiskInputQ4Compare |
| Cut `QS.Data` | ClockHarmonicMatchedLast, QuarticRigidityFullFifth, QuarticRigidityHalfY5, QuarticRigidityHalfSplitWind, QuarticRigidityHalfLowerJets, ClockHarmonicHalfFive, QuarticRigidityHalfSplitOUTU, QuarticRigidityHalfSplitBinormal |
| Kept `QS.Data` outside the census, known heavy | ThirdSpeedLowerJets (810 s in int-end), FifthShapeHalf (707 s in X333/shape) |

Of the 32 without census costs, also plan for `FifthShapeFull`, `FullSpeedLowerJets` and
`HalfSpeedLowerJets`. Contrary to the wording in [result.md](result.md#L161), `FifthSlots1/2`
are **outside** this reverse closure. `cut.py` prints only the first 30 missing costs, omitting
`QS.Proofs.PressureP5Assembly` and `QS.Proofs.ThirdSpeedExclusion`. ORCH still needs the
combined rebuild and axiom checks, including the heavy shapes, jets and four roots.

## Replay issues and smaller cleanups

1. **Eight source hashes need attention when taking the cutoff.** I separately ran
   `gen/pressure_input_tables.py --emit` and `gen/pressure_quartic_tables.py --emit` in scratch.
   The only difference in `PressureInputRow3Data{,W,X}` and `PressureQuarticData{A,B,Wv,S,E}`
   is the embedded `PressureInputShape.lean` SHA-256, `d8ff8f6d…` → `b54f08b1…`. The committed
   files still match the register. To restore byte-for-byte replay at the new tip, refresh
   those eight draft headers and register digests together or pin those replays to the parent.
   Refreshing adds just the eight data modules to the reverse closure above.
2. [replay.sh line 10](replay.sh#L10) ends the whole pipeline in `|| true`, masking generator
   failure even with `pipefail`. Old files can then pass the final comparison. Dropping the
   filter and `|| true` lets producer errors propagate. Compare with `HEAD` to cover staged
   changes too. The arithmetic replay requires `--m330`.
3. [half_speed_pivots.py lines 44 and 51](../../lean-pressure/gen/half_speed_pivots.py#L44)
   should label the left sides `rawP` and `Breg` to distinguish regular values from the actual
   slots before the late solves. Even at $V=0$, the early $q$ still has $B_{40}$ coefficient
   $192\omega^2/5$, and $N$ has coefficient $-576\omega^3$. The checked combinations and
   the Lean docstring are correct. `CertProducts.lean` lines 12–13 and `projected_common.py`
   still describe the retired evaluators as consumers.
4. I tested two optional simplifications in scratch. `FullSpeedTest.lean` line 162 can pass
   `rawF_below` directly. `ConicFifth` compiles without its separate `CertLayout` import because
   `ConicSlots` now exports it. I would keep the explicit 23F solves and the seven-solve
   interfaces in 26C and 23H. They use the existing checker and need no extra elimination code.
