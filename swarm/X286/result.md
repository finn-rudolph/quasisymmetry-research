# X286 · Secondary equilibria for 20

**Both assigned lemmas are proved at 6480b3f.** No GAP found. There
are no remaining named obligations, inherited or new, in either proof.
No frozen files changed and no statement changes are proposed.

In [AlgFastBranchSecondary](../../lean-pressure/QS/Proofs/AlgFastBranchSecondary.lean)
only the imports and the two assigned proofs changed.

- `Path.middle_series` follows from the stronger `Path.middle_impossible`,
  which excludes the entire middle site using pressure alone.
- `Path.right_coefficients` follows from `Path.right_of_checks` applied
  to both verified kernel results. The pole equation reduces the right
  comparison to six even slots while leaving the resonant coefficient
  of the differentiated residual free.

## Final verification

ORCH ran the cached targeted build and all 13 axiom checks at
`6480b3f` with both matching artifacts. The [verification log](../../rounds/R24/cluster_out/X286_secondary/local_6480b3f.txt)
in the main checkout matches the lane copy byte for byte. The build
succeeded for `AlgFastBranchSecondary`, `AlgFastBranchSelection`,
`AlgSecondaryEliminate`, `AlgSecondaryDirect` and `TransverseCenterRightDirect`
under `QS.Proofs` (8,615 Lake jobs).

Lean reports only `propext`, `Classical.choice` and `Quot.sound` for
`Path.middle_series`, `Path.right_coefficients`, their consumer `Path.second`
and the eight other proof lemmas checked. Both direct checks use only
`propext`. The final run checks the actual declarations and supersedes
the [earlier conditional test](axioms.txt).

Both cluster inputs passed with `decide +kernel` in
`QS.RankTransverse.V.Fast.Angle.Right.Compute`.

| Input | ORCH job | Revision | Cached command in lean-pressure |
|---|---|---|---|
| X272 `direct : check = true` | 33359854 | 9f19ad1 | `lake build QS.Proofs.TransverseCenterRightDirect` |
| X286 `extra_checked : extra = true` | 33360212 | 7181fbe | `lake build QS.Proofs.AlgSecondaryDirect` |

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
