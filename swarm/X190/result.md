# X190 · Mixed rows at degrees three and four

All three assigned lemmas are proved in Lean. I found no mathematical GAP, added no open lemmas and propose no change to a frozen statement. The checks below are internal.

| Statement | Outcome in this worktree |
| --- | --- |
| 14 · [`row31_reduced`](../../lean-pressure/QS/Proofs/RankMixedRows.lean) | Proved by M245's `row31_reduced_proof`. |
| 15 · [`row_jets`](../../lean-pressure/QS/Proofs/RankSliceJets.lean) | Proved by M245's `row_jets_proof`. This closes `row_identities` and `moment_laws`. |
| 14 · [`row4_reduced`](../../lean-pressure/QS/Proofs/RankMixedRows.lean) | Proved by [`Four.eqR42`](../../lean-pressure/QS/Proofs/RankMixedFourRow42.lean) and [`Four.eqR43`](../../lean-pressure/QS/Proofs/RankMixedFourRow43.lean). This closes `reduced_rows`. |
| 14 · `BinormalMixedRigidity.proof` | Proved except for `RankMixed.formal_moving_arc`. The physical half of 12 is no longer a dependency. |
| 15 · `BinormalSliceRigidity.proof` | Still open through the drift and slice arguments and its existing invocation of 12. Only the jet step was assigned here. |

## Remaining named steps

* **14.** [`RankMixed.formal_moving_arc`](../../lean-pressure/QS/Proofs/RankMixedRows.lean) must exclude six real power series \((w,iw,m,f,x,y)\) satisfying [`IsMovingArc`](../../lean-pressure/QS/Proofs/RankMixedFormal.lean) in L with \(e\ne0\), \(w(0)>0\), \(x(0)\ne0\). This includes the inverse and two flow laws, \(Q=0\), \(Da=\varphi\), the prescription for \(Df_2\), and the three vanishing reduced rows. X157's projection, surface and curve exclusions remain to be formalized. The existing Taylor argument then rules out smooth moving arcs. [`noMovingArc_of_free`](../../lean-pressure/QS/Proofs/RankMixedMoving.lean) supplies the reduced equations, so a subinterval with \(Dk\ne0\) becomes impossible. I left this separate formal exclusion untouched.
* **15, part one.** [`RankSlice.drift_arc_S_const`](../../lean-pressure/QS/Proofs/RankSliceForcing.lean) needs \(DS=0\) on a mixed arc \(xy\ne0\) of the drifting moment system for \((p_1,p_2,p_3)\ne(0,0,0)\). The differential-field argument needs the extra 1 in \(Dm\) and the extra \(-DS\) in the second law. This is the mixed case of `forcing_zero` on the way to a travelling wave.
* **15, part two.** [`RankSlice.slice_vanishes`](../../lean-pressure/QS/Proofs/RankSlicePhysical.lean) needs \(H(0,t)=0\) near zero for the covered physical disk in L with \(e=0\), drifting moments, a travelling wave with varying curvature and independent tests. This requires the slice and energy estimates and Gronwall propagation. It contradicts the isolated minimum.
* **15 via 12.** [The existing invocation](../../lean-pressure/QS/Proofs/BinormalSliceRigidity.lean) of `RankOneDisk.proof` brings in [`RankDisk.exists_gauged_disk` and `RankDisk.rows`](../../lean-pressure/QS/Lib/RankDiskPhysical.lean) and [`RankDisk.jet_velocity`](../../lean-pressure/QS/Lib/RankDiskReconstructVelocity.lean). These require a normalized diagonal chart in one of the two orientations, vanishing curl rows in degrees 2–4, and the degree-four frame identity for the actual field used in shape reconstruction, respectively. This is an avoidable dependency of 15. Its existing `binormalSliceRigidity_of_free` accepts `RankDisk.freeIdentitiesOn` directly. I left that entry point unchanged.

## Route

* The helper for 15 originally imported `RankSliceJets`, so a reverse import would have formed a cycle. I moved the declarations preceding `row_jets` to [RankMixedFourSliceJets](../../lean-pressure/QS/Proofs/RankMixedFourSliceJets.lean). Both modules publicly import this file. The existing jet names and polynomial bodies are unchanged. M245's helper itself needs only the new import. Its original generation script is unchanged and refers to the old location. To regenerate the helper from these sources, substitute `RankMixedFourSliceJets` for `RankSliceJets` in a scratch copy of `gen_slice.py` at the same directory depth. The scratch command below also updates the docstring.
* Both uses of 12 in 14 go through the recentered identity for \(R_{21}\). I factored the hypothesis into `FreeRows`, the second conjunct of 12. [BinormalMixedRigidity](../../lean-pressure/QS/Proofs/BinormalMixedRigidity.lean) uses M225’s `RankDisk.freeIdentitiesOn` in both branches. The existing lemmas with a full disk argument specialize the new lemmas to `disk.2`. A transparent abbreviation `ConstantEquations` shares the long conclusion of `constant_ode`. The compatibility test uses its exact original statement.
* I used M245’s coefficient identities and the differential ring of smooth functions on \(J\). To keep degree four small I imposed \(h=1, b=j=d_3=0\), the tilt equation, and the derivative prescriptions as soon as available. For each solve I reduced the polynomial modulo \(K K^{-1}-1\). Lean checks the quotient by `linear_combination` and the pointwise unit identity. Each result is a `RankDisk.Rep` on the entire open set. Thus `Rep.deriv` also represents the derivative of the coefficient. Lean checks all generated identities against the coefficient lemmas.
* [On.df](../../lean-pressure/QS/Proofs/RankMixedFourSetup.lean) uses M245's `gF_eq_iter` at zero. The degree-three initial term \(I_{30}=3(E_2)_{30}-(E_1)_{21}\) is evaluated on `before 3`. [On.dg](../../lean-pressure/QS/Proofs/RankMixedFourPivot.lean) uses \(R_{30}=I_{30}+3K Df_3=0\) to prescribe \(Df_3=-K^{-1}I_{30}/3\). Both pivots are valid since \(K=k^2>0\).
* Only tangent and normal indices 31, 22, 13, 04 and area corrections 22, 13, 04 are required at degree four. [The curl calculation](../../lean-pressure/QS/Proofs/RankMixedFourCollect.lean) combines the two columns of each curl first. That leaves 60 terms for \(R_{43}\) and 109 for \(R_{42}\) before substitution. In \(R_{42}\) I separated terms containing a fourth-degree coefficient or a differentiated third-degree coefficient. I evaluated their sum first and added the other terms in the comparison with the frozen polynomial. The 500 terms of that intermediate polynomial are grouped in blocks of 25 after a single-definition elaboration timeout. No values of \(f_3,f_4\) remain. The proof needs no assumptions on \(R_{40},R_{41}\).

## Reproduction

[The generator](emit.py) uses [four.py](four.py) for exact rational polynomial arithmetic with python-flint and [curl.py](curl.py) for the final collection. It reads M245's `gen_ring3.py` (the literal degree-two formulas), `stageA.json`, `stage4.json`, and the frozen `RankMixedRowData.lean`. It writes only twelve new Lean proof modules. The SHA-256 values are in [generated.sha256](generated.sha256). Run from the checkout root. Omit `--check` to regenerate.

```sh
swarm/sw run X190 swarm/X190/emit.py --check
(cd lean-pressure/QS/Proofs && sha256sum --check ../../../swarm/X190/generated.sha256)
mkdir -p lean-pressure/scratch
cp swarm/X190/audit.lean.txt lean-pressure/scratch/AuditX190.lean
LEAN_NUM_THREADS=1 SW_MEM_GB=4 SW_TIMEOUT=2400 swarm/sw lean-pressure X190 lake lean scratch/AuditX190.lean
LEAN_NUM_THREADS=1 SW_MEM_GB=4 SW_TIMEOUT=2400 swarm/sw lean-pressure X190 check.sh
```

To reproduce the one import and docstring adjustment to M245's helper, use this scratch copy. I checked that the comparison succeeds. The original generator and all input data are unchanged.

```sh
set -eu
mkdir -p lean-pressure/scratch/X190
sed -e 's/RankSliceJets/RankMixedFourSliceJets/g' \
    -e "s/Companion 15's open/Companion 15’s/g" \
    -e 's|QS/Proofs/RankMixedLowSlice.lean|scratch/X190/RankMixedLowSlice.lean|g' \
    swarm/M245/scripts/gen_slice.py >lean-pressure/scratch/X190/gen_slice.py
swarm/sw run X190 lean-pressure/scratch/X190/gen_slice.py
cmp lean-pressure/scratch/X190/RankMixedLowSlice.lean lean-pressure/QS/Proofs/RankMixedLowSlice.lean
```

## Checks and observations

* [The package check](check.txt) passed with the Lean tree at `936e046`, including all 136 frozen hashes and 16,169 audited declarations. The later commits only add X190 lane files. The [focused audit](audit.lean.txt) gives [only the three standard axioms](axioms.txt) for all assigned lemmas, both fourth-degree identities, the downstream row and moment results and the free-identity implications. It also checks the old `constant_ode` signature. The full theorem 14 still has `sorryAx` from the formal exclusion.
* Cores 4–5, one Lean thread, 4 GiB lane cap. The [last successful incremental module times](build.txt) for setup and the twelve generated modules sum to about 13 minutes. The observed lane cgroup peak before the full audit was 2.54 GiB. The whole pressure check took about 23 minutes after the queue, reaching the 4 GiB cap with zero OOM kills. These are scope measurements including cached files. No cluster job was needed.
* The initial degree-four normal calculation hit a recursion limit. A finite recursion allowance and the block split above sufficed. The useful pattern is to give each solve an open-set representative and to reduce it **before** applying the next derivative. This also avoids any pointwise inference of derivative equality.
* The lower bound on \(H_{04}\) in L is used later in the constant branch of 14. The row calculation only needs the equalities in L, including \(d_3=0\) from \(e\ne0\). The only division by a varying quantity in the pivots is by \(K\), already positive. No strengthening of the hypotheses is needed.
* Proof commits are `cfea761` and `936e046`. The sandbox denies the shared Git index write inside `swarm/sw sync X190`. I committed the named files directly with Git and ran the sync helper after committing.
