# X227 · Moving transverse kernel, statement 13

**All five assigned lemmas are proved and passed the targeted Lean axiom audit at `15b93956cb982c1c25da8c6de093bde30a0992b2`.** No mathematical GAP, new open lemma or inherited `sorry` in these five dependency closures. No frozen changes proposed. This supersedes the two provisional reports.

## Results and route

The roots are in [TransverseInvTests.lean](../../lean-pressure/QS/Proofs/TransverseInvTests.lean), namespace `QS.RankTransverse.V.Path`. [ROUTE.md](ROUTE.md) maps the arguments to the source cases. Short module names below have prefix `QS.Proofs.TransverseEnd`.

| Root | Status | Proof and departures from the source |
| --- | --- | --- |
| [`zero_bounds`](../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L38) | Proved | `PlaceData.zeroLimit` in `SlowFinal` gets $θ ≤ o(K)$ before splitting. At the repeated root use $S=X-Ir$, $V=DS-S^2$ and signed Q to eliminate $DV$ and higher derivatives. The exceptional $e=0$ branch gives the stronger bound `OrdGe` on $G$ at $3o(K)/2$. |
| [`bounded_decay`](../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L51) | Proved | `PlaceData.boundedLimit` in `Bounded` shifts spin to $T-r/2$ and projects the actual R40 and R42 recurrences. The spin tie at $-2/7$ is separate. At $-2/3$ an extra N term can enter, so use Q, M, both raw rows and the common C coefficient. At $-1/2$ use all six equations, including the zero pivot case. |
| [`fast_test`](../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L63) | Proved | `PlaceData.fastLocal` in `FastLocal` works at the given place. For $W=p-X$, $F=DW+K/4$, use $D(K+4W^2)=8WF$. Two differentiated combinations give $60Y^4(e-2)(8e-23)=0$ with $Y$ nonzero. |
| [`linear_test`](../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L70) | Proved | `PlaceData.linearLimit` in `Linear` excludes the mixed branch. The second-order M and N equations force both real coefficients $I,j$ to vanish, contradicting third-order M. The pure ratios are $-1/9$ and $5/583$. |
| [`lift_test`](../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L84) | Proved | `Path.lifted` in `Lift` uses `Moving.finite` via `Finite.algebraic` in `Pure`. Fix one real trial in $1/X$ using a pole and second-order M and N. Transport that same trial to every pole and every oriented root, with first spin coefficient $U_2/y$. |

The first four applications need only `Correct` once the place and branch hypotheses are given. Reusable tools include the angular normalization in `Angular`, leading terms allowing a zero coefficient in `Top` and `Rows`, the truncation rules `Weight` and `Trim` in `Budget`, and the trial comparison in `Series` and `Scaled`.

At this pin [TransverseInvPath.lean](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L44) still has two inherited obligations outside the assignment. `Path.norm_algebraic` needs algebraicity of the norm at generic curvature. `Path.tilt_algebraic` needs algebraicity of the tilt given that norm result. They supply `Path.place` and `Path.at_end` for arbitrary places. The separate `FastGlobal` proof of the stronger $e=2$ uses them. Its successful build does not certify that stronger conclusion or all of statement 13.

## Verification record

ORCH job **33272449** finished `COMPLETED`, exit `0:0`, restart 0. The [driver and exact commands](cluster/README.md) used Lean 4.36.0, eight threads and a private copy of the build cache from 33144391. The driver checkout was `a2c029954`. The proof archive used the full pin above. The only pressure correction since the failed job was [Matching.chart](../../lean-pressure/QS/Proofs/TransverseEndBounded.lean#L68), rewriting $XU=Y$ for the adjusted spin jets.

| Successful cached command in `lean-pressure/` | Wall s | User s | System s | Largest process RSS KiB |
| --- | ---: | ---: | ---: | ---: |
| `lake build QS.Proofs.TransverseEndFastGlobal QS.Proofs.TransverseEndForceLast` | 89.90 | 13.02 | 6.09 | 1,755,596 |
| `lake build QS.Proofs.TransverseInvTests` | 2248.20 | 4772.31 | 75.27 | 6,366,276 |

Job elapsed time was 00:41:39 and batch MaxRSS was 25,179,708 KiB. After importing `QS.Proofs.TransverseInvTests`, each of the five `#print axioms` queries gave exactly `[propext, Classical.choice, Quot.sound]`.

The stripped log in `swarm/X227/scratch/targetsX227-33272449.txt` matches the integration archive byte for byte. Retrieve the committed record with

```sh
git show 60ce72b698b64c923e10a48b68c919b2a27e3c6e:rounds/R24/cluster_out/ORCH_targetsX227/targetsX227_33272449.txt
```

See lines 3–20 and 13266–13272. SHA-256 `1eb61e82c2b881534ccb192fa4275f76318d75e1762a4b849540570ae456e794`. The lane's `lean-pressure` tree still matches the checked tree `2410ae18ff93d96faa10dc8a6bcd4ebe805ad7aa`. This was a targeted writer check. ORCH retains the artifacts and JOBS register for the combined audit. I ran no rebuild, package check or comparator on this resumption.

## Pointers for a later data move

No checks or generators moved. Of 207 `TransverseEnd*.lean` modules, 142 carry the [rows.py](rows.py) generator header. All 142 match the earlier generation hashes. The largest is `ForceRawN` at 633,052 bytes. The [original reproduction command](result_1.md#checks-and-restart) runs `rows.py` from the repository root with `--check` and ordered `PYTHONPATH` entries X204 then X157. Keep Python assertions enabled for this comparison. The following digest includes file names and contents at the pin.

```sh
export LC_ALL=C
git grep -l -F 'Generated by swarm/X227/rows.py' -- 'lean-pressure/QS/Proofs/TransverseEnd*.lean' | sort | xargs sha256sum | sha256sum
# 2e1468b78ceff5fc48f55c0336c7b1b08886738336e47c5a8b46af02ae774d3e
```

| Use | Generator and first modules to inspect |
| --- | --- |
| Corrected rows and zero | [rows.py](rows.py), [slow_cert.py](slow_cert.py) for `Layers*`, `SlowRaw*`, `SlowEq*` → `SlowFinal` |
| Bounded | [tie.py](tie.py), [inside.py](inside.py), [matched.py](matched.py), [corner.py](corner.py) for `Tie*`, `Interior*`, `Slice*`, `Meeting*`, `ThirdAlg`, `CornerAlg` → `Bounded` |
| Fast | [fast_cert.py](fast_cert.py), [localfast.py](localfast.py) (`calc`) for `ForceRaw*`, `ForceCut*`, `ForceFinal` → `FastLocal` |
| Linear and lift | [mixed.py](mixed.py), [trial.py](trial.py) for `Mix*`, `Solutions`, `SecondM`, `SecondN` → `Linear`, `Lift` |

- Separate bulky tables and closed checks from their mathematical applications. For example, `LayersQ` interleaves `layerQ0` with `top_layerQ0` requiring `PairTop`. Keep named applications to actual jets and hypotheses in `QS/Proofs`. Check import direction and public exposure before placing closed data in `QS/Data`.
- [`rows.py:emit`](rows.py#L48) writes imports and declarations together. Helpers import from `__main__`. The `QS` path from X204's [gen.py](../X204/gen.py) is also an input to [`unroll`](rows.py#L143) and [`matched.py:getdefs`](matched.py#L157), which parse existing `TransverseInv*` declarations by name. Separate input discovery from the output path when porting to `gen/`.
- Preserve jet indexing, guards and sign choices. For `Slice*` retain the backward cutoffs, forward error bounds and $Kr-1$ cofactors. For `Force*` retain terms through loss two before differentiation. Compare the regenerated identities against the original rows. Record the new commands and hashes in `STATEMENTS.md`, update the five entries still marked open in `CALCULATIONS.md` §13, and repeat these targets and five axiom queries after the move.
