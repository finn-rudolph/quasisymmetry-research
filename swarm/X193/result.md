# X193 · Companion 38

**Proved.** [QS.BinormalKernelRotation.proof](../../lean-pressure/QS/Proofs/BinormalKernelRotation.lean)
has the exact frozen type `QS.BinormalKernelRotation`. The final Lean commit is
`8ddca8c` on X193. There are no remaining named holes in its dependency
closure. The proof covers the rank-one hypothesis at every point of the
circle, both signs, and globally constant pressure. It places no condition
on the mixed cubic or the order of the degenerate minimum.

**GAPs and statement changes.** None. I corrected an overly broad degree
range in an inherited Lean comment. The scalar symbol argument works in
homogeneous degree at least four. The source uses degrees five and six.

## Verification

The capped build of `QS.Proofs.BinormalKernelRotation` passed.
`#print axioms QS.BinormalKernelRotation.proof` returned exactly
`propext`, `Classical.choice` and `Quot.sound`.

The full package check passed with exit 0 on this commit.

```bash
SW_MEM_GB=4 LEAN_NUM_THREADS=1 SW_TIMEOUT=3200 PYTHONUNBUFFERED=1 swarm/sw lean-pressure X193 check.sh
```

The register
had 136 frozen files, the forbidden scan found zero hits, and the audit
checked 15,078 declarations. It marked both 38 and its unchanged witness
`frozen proved`. The package still has 51 declarations using `sorry`
elsewhere. None enter the proof of 38.

These are internal Lean checks. The frozen files, witness, shared variation
modules, other branches of the rotation argument and vacuum package are
unchanged.

## Proof and departures from [X154](../X154/rank_one.md)

I kept M256's core frame, flatness, supremum contradiction and period
argument. All module names below have prefix `QS.Proofs.CoreBinormal`.
The two variations are denoted by `U,V`, the fixed axis by `e`, the
unit inward normal on the core by `n`, the magnetic derivative by `D`
and the total pressure by `H`.

1. **Local estimates (14).** `Scan`, `Symbols` and `Uniform` take limits of
   pairs of a point and a real multiplier. Compactness and an ultrafilter give
   simultaneous limits for bounded scalar derivatives. The real tensor
   recurrence in `Harmonic` and `Scalar` eliminates the common kernel of
   the magnetic, trace and shear rows in every degree at least four.
   `Cross` resolves the derivative along `B×∇H` by the divergence row
   and a differentiated determinant identity. `jet_estimate` in `Estimate`
   packages (14). The subsequent proof uses the scalar estimate and the
   transverse row directly for moving directions.
2. **Uniform lower jets.** Use 06's signed primitive `h`. `Barrier`,
   `Descent`, `Valley`, `Compare` and `Paths` replace a short-path
   construction by two compact maxima. First compare with the zero set
   of the radial derivative of `h`, then with a critical point of `h`
   on that set using axial height. The magnetic direction supplies the
   remaining derivative. All critical points in the small tube are on
   the core. This proves exactly the oscillation estimate needed by
   `Lower`, with no rate assumption in the flat direction.
3. **Limiting form (15).** `Tube` passes between normalized tests and
   uniform estimates on all sufficiently small sublevels. The U tensor
   is vertical by the two scalar contractions. For any fixed projection
   perpendicular to `e`, let `f,g` be the same fifth derivative of the two projected variations. Then `f=o(1)`,
   `Df=g+o(1)`, and `Dg=O(1)`. Maximize `|f + δg|` on the compact
   sublevel. A local magnetic curve suffices at the maximum. Letting
   δ decrease proves `g=o(1)` and hence verticality of V. This replaces
   the use of rows (5) and (6) in this step. The divergence and transport
   rows remove all but the normal slots. `Form`, `Evaluate`, `Moving`
   and `Limit` recover the original uniform contraction statement.
4. **Transport (16).** `Words` and `Bracket` commute moving derivatives
   by inserting Lie brackets. Use the smooth radial field `N(y)=(o-y)/r`.
   Put `E=N^5(e·U)` and use a skew correction to `N^5(e·V)`, subtracting
   the contraction with `N` of the axial derivative of `N^4 V`.
   This correction tends to zero.
   `Skew` proves that the two sixth derivatives of the pressure variation
   cancel by symmetry. The same maximum argument, this time with large δ,
   proves that the V coefficient and `DE` are small. No small error
   term is differentiated.
5. **Periodicity (17).** The comparison with height in direction `B×∇H`
   reduces E to `DH=0` in `Reduction`. On these circles K is a bounded
   multiple of B plus a small multiple of `B×∇H`, so E varies little
   over one period. To find a small value, use `e·U=a(e·K)`, with `a`
   smooth and equal to one on the core. Differentiate the height of the
   action five times in a fixed initial normal direction and apply Rolle
   in time. `Pull` and `Chain` prove the leading chain rule with the
   time chosen separately for each sample after differentiation. Invariance
   of H gives normal component one for the transported direction at the
   limit. `Return` and `Motion` therefore give smallness of E everywhere.
   This avoids estimating the tangential correction q through winding.

## Overlap with 37 and reusable steps

The overlap is the freezing and uniform-bound argument around (8)–(9)
of [X154/continuation](../X154/continuation.md), using the shared variation identities (2), (4),
(7) and their differential orders from M247. The shear symbol here uses
(13). The nonzero binormal entry needed for 37's trace inversion fails
in this branch. The proof of 38 uses neither that inversion nor the
Carleman estimate (12). In particular it does not depend on 37's proof.

`tiny_drift` in `Maximum` needs only local curves in compact sets.
`Chain` allows a varying parameter while taking derivatives at fixed
parameter. Both arguments may be useful elsewhere. The original
`CoreBinormalDrift` magnetic-line lemma is not needed.
