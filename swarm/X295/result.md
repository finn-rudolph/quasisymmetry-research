# X295 · Companion 13, angular conic with small p

**Proved in Lean** at `74359f86d3c45b4eec3f07a3f57b3f821c0380c6`.
[Path.small_conic](../../lean-pressure/QS/Proofs/TransverseSmallConic.lean)
excludes the first alternative of `Fast.Chart.exceptional` for the
witness chosen by `Fast.Other`. This proof has no new or inherited open
lemmas. I found no GAP and propose no change to any frozen statement.

## Integration

Import `QS.Proofs.TransverseSmallConic`. For `h : Path z`,
`q : Fast.Generic z J v` and `other : Fast.Other z v`, use

```lean
obtain ⟨W,hw,nw,lo,m,e⟩ := other
have rest := e.2.resolve_left (h.small_conic q hw nw lo m e.1)
```

[The application test](Axioms.lean) checks the exclusion with the
original witness, pole and bounds. The three remaining disjuncts
and assembly of `Path.no_other` belong to other work. I left
`TransverseInvPath.lean` untouched. Keep the main branch's JOBS
register on integration. It already contains this lane's request.

## Argument

I used [X267's fraction field observation](../X267/result.md#for-the-other-direction-tests)
to implement the moving point of [X153 P](../X153/directions.md#angular-directions-a)
for the [corrected equations](../X157/algebraic.md#transcendental-g).
The formal motion carries both the leading coordinates and their
first normal variation. This avoids a geometric flow on a surface and
the generic Jacobian calculation.

1. [Scale](../../lean-pressure/QS/Proofs/TransverseSmallConicScale.lean),
   `frame`. Write $α,β$ for radial and angular rates, $ℓ=Dβ+2pβ$
   and $c=(β+2T)^2-2G$. Since $p/W,X/W,α/W$ are small and one of
   $X,T,α,β$ equals $W$, the conic forces $T/W$ and $β/W$ to be
   units. Thus $G$ and $Tβ-2p^2$ both have order $2v(W)$. Choose
   $r$ of minimum order among nonzero members of
   $X/W,α/W,ℓ/W^2,c/W^2,(1/K)/W$. All are small, and the last
   gives $0<v(r)≤-v(W)$.
2. In [Rows](../../lean-pressure/QS/Proofs/TransverseSmallConicRows.lean),
   `Grade z n i f` guarantees order at least $n v(W)+i v(r)$
   for nonzero $f$. Here $n$ counts weight and $i$ normal degree.
   `radial_row` uses the existing Q identity. `angular_row` checks
   the full corrected C equation to first order. Together they
   prove `Grade.diff`, raising weight by one with normal degree
   preserved. In `pressure_row` the difference between M and
   $G(1/K)$ times the displayed homogeneous `linearM` has normal
   degree at least two at weight six. Division by G and multiplication
   by K give the required estimate at weight four. These are direct
   Lean polynomial checks. No generated files or split data are needed.
3. `Frame.jets` and [Lift.system](../../lean-pressure/QS/Proofs/TransverseSmallConic.lean)
   use [Spin.Lead](../../lean-pressure/QS/Lib/AlgIsolatedSeries.lean).
   The coefficient of order $j$ is the residue of
   $D^j f/(r^i W^{n+j})$ divided by $j!$, for $i=0,1$. Both scales
   are external. Only the Taylor variable is differentiated after
   taking residues. Terms of higher normal degree vanish at every
   order, and the chosen pivot has nonzero constant term.
4. [Rank](../../lean-pressure/QS/Proofs/TransverseSmallConicRank.lean),
   `System.free` and `System.chart`. Write $u,t,b$ for the leading
   series of $p,T,β$. Although $u(0)=0$, its derivative $-tb$ has
   nonzero constant term. In Laurent series the derivative of $b/u$
   is $b(tb-2u^2)/u^2$, nonzero by step 1. Thus $b/u$ is transcendental
   over the residue field in characteristic zero. Change the
   derivation to $D/u$ and divide $t,b$ and the weight-two variations
   by $u$. This is precisely companion 20's normal system with
   $μ=tb/u^2$. [Normal.angular_rank](../../lean-pressure/QS/Lib/IndependentClockDimensionAngularRank.lean)
   with the identity map kills the variations of $1/K$ and $X$.
   Since $I=(IK)(1/K)$ with $IK$ bounded, the variation of $I$
   vanishes as well. The same rank theorem now kills all remaining
   normals, contradicting the pivot.

`Correct.small_conic` works over any characteristic-zero field of
type `Type` with a real algebra structure. It uses `Generic.unit`
only for K and its inverse. Neither `Generic.pole`, the equation for
$J^2$, transcendence of G, a surface bound, nor any extra field
of `Path` is needed. The first-variation calculation uses Q, C and M
without N.

## Verification

[Commands and filtered output](checks.txt) record the targeted cached
Lake build of `QS.Proofs.TransverseSmallConic` and the separate
`lake lean ../swarm/X295/Axioms.lean` test. Both exited 0 on the
revision above. `pressure_row`, `System.vanish`, `Correct.small_conic`
and `Path.small_conic` each report only `propext`, `Classical.choice`
and `Quot.sound`. These are internal checks. No package check or
comparator was run. The two superseded cluster jobs were cancelled.
The local checks fixed the original Grade binder, simplifications
and conversions between the place and series order bounds.
