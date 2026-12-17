# X286 · Secondary equilibria for 20

**PAUSED at 197a444 for the two cluster checks.** No GAP found, no
change proposed to a frozen statement, no new named admission. ORCH
owns the cluster runs and will provide the caches. The two assigned
lemmas are in [AlgFastBranchSecondary](../../lean-pressure/QS/Proofs/AlgFastBranchSecondary.lean).
Only imports and those two proofs changed there.

- `Path.middle_series` is proved. Lean reports only `propext`,
  `Classical.choice` and `Quot.sound`. The stronger `middle_impossible`
  rules out the entire site.
- `Path.right_coefficients` has a complete source application.
  `Path.right_of_checks` proves its exact conclusion under the two
  explicit Boolean equalities below and has only the same three axioms.
  The unconditional build and axiom check await the two kernel results.
  No use of X272's open lemmas in TransverseCenterResidual or
  TransverseCenterProducts is needed.

## How to read the proof

In [AlgSecondarySection](../../lean-pressure/QS/Proofs/AlgSecondarySection.lean),
`angleChart` identifies all eight generators with the chart in 13.
On the section with $c=\ell=0$ take $e=2-D$, $k=(13D^2-53D+58-16H)/48$
and the unused coefficient of $c^2$ equal to zero. The mixed row in
20 gives the angular polynomial of 13 equal to $-W$ on the path.
The logarithmic equation follows by stability of the kernel.

At either side site the constant term of $Y$ is $-4$. If tilt and
angle both vary, $cW=\Pi x^3Y^2(1-t^2)$ forces the scalar $\Pi$ to be
zero, so $W$ vanishes even in the original field. This is
`Path.side_pole`. At the middle site the tilt at index one and the
angle at index four are nonzero by X272. With $W=0$ the sixth and
seventh pressure slots contradict each other. This gives
`middle_series` by elimination of False, bypassing the two identities
at orders three and four in [X158](../X158/algebraicity.md#secondary-equilibria)
and the old introductory comment. At the right site with zero
second tilt, the M-only cubic in 13 suffices even without the factor 51.

For $X=[z^2]x\ne0$, put $Y_*=[z^2]Y/X$ and $v=[z^6]t/X^3$.
[AlgSecondaryTransport](../../lean-pressure/QS/Proofs/AlgSecondaryTransport.lean)
uses the two Euler laws. With rates $m,n$ of constant terms 10 and 8,
respectively, we get
$$
 M_6=0,\qquad 2M_{12}=m_2 M_{10},\qquad
 2N_{10}=n_2N_8,\qquad 4N_{12}=n_2N_{10}+n_4N_8.
$$
The resonance $N_8$ stays free. The correction to $N_{12}$ in X272
vanishes by the second equation. For $v\ne0$, the pole argument gives
$M=0$. Consequently $2M_{12}+(X-m_2)M_{10}$ vanishes in this case.
The combination cancels the second profile in the trial. This saves
the extension through order eight in X158.

[AlgSecondaryExtra](../../lean-pressure/QS/Proofs/AlgSecondaryExtra.lean)
tests that combination, scaled by $7200/X^6$, and the two rate
coefficients $2n_2/X$ and $24n_4/X^2$ on the same six even slots as
13. [AlgSecondaryCompare](../../lean-pressure/QS/Proofs/AlgSecondaryCompare.lean)
uses the shared uniqueness proof and the two checks to recover
`Relations` on the actual path. In
[AlgSecondaryEliminate](../../lean-pressure/QS/Proofs/AlgSecondaryEliminate.lean)
write $y=Y_*-2$. The cubic determines $(64y+12)D$ and excludes
$16y+3=0$. The other three rows become linear in $v$. A determinant
of degree 12 must vanish. If $v=0$, a degree 7 constant term must
also vanish. Otherwise a second determinant of degree 13 must
vanish. Direct Bézout identities exclude both possibilities without
dividing by a slope. [projection.py](projection.py) reproduces these
small identities with `swarm/sw run X286 swarm/X286/projection.py`.
Lean checks them by ring operations. No generated table is needed.

## Verification and restart

[Targeted commands and axiom output](axioms.txt) cover the cached
build with the middle proof, the added wrapper at 4782211, and a
successful scratch test of 197a444. The scratch test passes the two
equalities as hypotheses to `right_coefficients` and `second`. Their
axiom lists then contain only the three standard axioms. The scratch
hypotheses need public access to the Boolean definitions. The committed
applications use those definitions only in proofs.

The pending theorems are in
`QS.RankTransverse.V.Fast.Angle.Right.Compute`. Both have
`by decide +kernel` bodies. ORCH reported them queued at 23:15 EST.

| Input | ORCH job | Revision | Cached command in lean-pressure |
|---|---|---|---|
| X272 `direct : check = true` | 33359854 | 9f19ad1 | `lake build QS.Proofs.TransverseCenterRightDirect` |
| X286 `extra_checked : extra = true` | 33360212 | 7181fbe | `lake build QS.Proofs.AlgSecondaryDirect` |

Once ORCH has returned matching caches, use the commands below from
the checkout root. The first scratch file is given in [axioms.txt](axioms.txt).
Check `middle_series`, `right_coefficients` and `second` in the real module.

```sh
SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X286 lake build QS.Proofs.AlgFastBranchSecondary QS.Proofs.AlgFastBranchSelection
sed -e '2a import QS.Proofs.AlgSecondaryDirect\nimport QS.Proofs.TransverseCenterRightDirect' lean-pressure/scratch/X286_Axioms.lean > lean-pressure/scratch/X286_Final.lean
printf '\n#print axioms direct\n#print axioms extra_checked\n' >> lean-pressure/scratch/X286_Final.lean
SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X286 lake lean scratch/X286_Final.lean
```

The worktree index is read-only to the sync wrapper. Named commits
used the approved Git command separately, followed by lane sync.
