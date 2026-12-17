# X292 · Finite isotropic directions in 20 and 13

PAUSED for ORCH's cluster check 33367166. No mathematical GAP found. No change to a frozen file or statement. No new named `sorry`. The two assigned proofs are written at `fab002e`. I cannot yet report them unconditionally checked.

- **20** — `QS.ParticularAlg.Fast.Branch.Isotropic.tilt` follows from `Isotropic.limit` and the checked coefficient implication. The place argument through `QS.Proofs.AlgIsotropicLimit` builds.
- **13** — `QS.RankTransverse.V.Path.iso_limit` follows from `Fast.Angle.limit` and the same implication. The place argument through `QS.Proofs.TransverseIsotropicLimit` builds. It does not use `hg`, `hs`, `dv` or `Path.no_other`.

## Common proof

`QS.Isotropic.System.exclusion` works on any prime in the signed eight-coordinate image closure containing X281's `Frame.tilt`. Then x belongs to that prime. The two specializations are named `Signed.tilted_prime` in the respective namespaces. They take the common series hypothesis `Rigid`. Supply `QS.Isotropic.Check.rigid QS.Isotropic.Check.direct`. Neither the dimension of the image nor genericity of the curvature along the tilted locus is required. This is available at a fixed vertical landing too, once the stated six ideal generators vanish.

`AlgIsotropicPlace` constructs the small prime of a finite chart and checks the signed equations. The two signs are arbitrary throughout. In 13, `scalar_base` identifies the complex constant field inside the real base with J. The factor of two in the last face equation is harmless in characteristic zero.

The proof departs from X153 P and L at the equilibrium. `AlgIsotropicApproach` uses X281's signed laws and the stability of the tilted ideal. On a differential component under the prime with x nonzero, (x+2)/x and ℓ/x² have weights 2 and 6 for −D. Taking constant terms sends the eight generators to (−2,1,1,3,−6,0,0,0), even when x already equals −2. At this point c has positive logarithmic rate 2 and is nonzero in the domain. The positive spectral quotient must contain a nonconstant arc. The moving H1 projection at x=1 from X281 is unnecessary because the positive arc gives a contradiction already at x=−2. The signed `Frame.Core` is used directly from that interface.

`AlgIsotropicTangent` detects all positive tangent eigenvectors by the multiplicative coordinates c, t−1, Y, using the pressure row and the four-dimensional block on x,a,b,s. `Fixed.multiplicative_arc` in `QS.Lib.AlgIsotropicEuler` removes the surface assumption in this case. A first defect in the Euler equations kills the square of the maximal ideal. The last nonzero nilpotent iterate gives a tangent eigenvector invisible on every multiplicative coordinate, a contradiction. On this positive arc ℓ vanishes by its negative rate, and the norm gives c=0. This reaches the section carrying X271's signed field and full corrected pressure polynomial. The two systems supply the required rows via `AlgIsotropicBranch` and `TransverseIsotropicSystem`.

`AlgIsotropicSeries` proves that U=[z⁴]Y and V=[z⁶]t determine the arc. At positive integral order n the remaining block has determinant (n+2)(n³−6n²−n+24)≠0. `AlgIsotropicCheck` proposes a jet by integer adjugate and verifies all six field equations through order 18 and four coefficients of the pressure defect. It uses no generated tables. `AlgIsotropicRead` interprets the checks over every characteristic-zero field. Order 4 gives U(4d+9)=0. For U nonzero this forces d=−9/4, where order 10 forces V=0 and order 16 gives a contradiction. With U=0, order 18 gives V=0 for all remaining profiles. Uniqueness forces the constant arc.

## Verification

The outstanding computation is `QS.Isotropic.Check.direct : test = true` by `decide +kernel`. Workstation cap 5 GB, exit 137 after 77 s. The direct calculation, with a zero-coefficient cleanup after that attempt, is pinned at `a05f818`. ORCH submitted the unsplit build with 128 GiB, two cores and two hours. ORCH reported it running at 00:15. As of the 03:27 INBOX update the cluster login had expired. No result or artifact reported yet. The local targets above passed with `SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X292 lake build` and the named module. The two workstation clock jumps interrupted the hourly status cadence. No further local attempt at the large calculation.

After installing the matching cluster artifact, run from this worktree with the same environment.

```
swarm/sw lean-pressure X292 lake build QS.Proofs.AlgIsotropicCheck QS.Proofs.AlgIsotropicRead QS.Proofs.AlgFastBranchPoleTests QS.Proofs.TransverseInvPath
swarm/sw lean-pressure X292 lake lean scratch/X292axioms.lean
```

The latter checks `#print axioms` on both assigned roots, `Check.direct`, `Check.rigid`, the shared lemmas, both signed prime exclusions and both place consequences. Only the standard three axioms are expected. The existing other pole tests and `Path.no_other` remain separate obligations.

## Conditional audit completed at 03:31

The conditional file combines the exact definitions of the check through `test`, the body of the readout from `AlgIsotropicRead`, and the two applications with `test = true` as an explicit premise. The first attempt used private imports for the public scratch wrappers. With those scratch imports corrected the command exited 0. All eleven checks in [axioms.txt](axioms.txt) report only `propext`, `Classical.choice`, `Quot.sound`. In particular neither application inherits a named open lemma. This does not certify the premise. No local computation of the direct identity was retried.

```
bash swarm/X292/audit-inputs.sh
SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X292 lake lean scratch/X292conditional.lean
```

The script also restores the pending final audit file. SHA-256 values reproduced from the committed inputs follow.

```
ba5da9cc414b953e25409bd2900749ac3797f93ecff129563ebd606ae392c3a5  lean-pressure/scratch/X292conditional.lean
371a7108abe5a648af2e1844a1f49018008f876396ba0e220409bd01d73bff9e  lean-pressure/scratch/X292axioms.lean
```
