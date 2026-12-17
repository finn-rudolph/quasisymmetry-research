# Independent inputs for X293

[The Lean interface](../../lean-pressure/QS/Lib/AlgLargeTiltFrame.lean)
and [raw chart](../../lean-pressure/QS/Lib/AlgLargeTiltChart.lean) are self-contained,
pending a first Lean check. I verified the three expanded polynomials against
X153 H by running `swarm/sw run X293 swarm/X293/frame.py`. The output gives
zero differences for the 8, 26, 101 terms. Use the unsigned chart, and
`w = Π c K² / (n G)` with the H normalization. Lowercase `l` is ℓ=1/K.
Only the reduced pressure equation and polar accelerations on c=l=0
are needed for the origin. Any extra normal information for H2 will be kept
separate. I will provide those requirements once the endpoint test is complete.

## X304

For 20 in namespace QS.ParticularAlg.Fast.Branch, same variables and imports
as AlgFastBranchPoleTests plus QS.Lib.AlgLargeTiltChart. For 13 in namespace
QS.RankTransverse.V, same variables as TransverseInvPath, import its PathBase
and Projective rather than the file itself. Supply these two theorems.

```lean
theorem largeTiltReady (h : Chart d J s) (hx : (polar h).X ≠ 0) :
    let w := polar h
    QS.LargeTilt.Ready (QS.LargeTilt.chart w.X w.p w.T w.α w.β
      (LaurentSeries.derivative ℂ w.β) (w.k^2) w.G)

theorem Path.largeTiltReady (h : Path z) (hx : z.X ≠ 0) :
    let a := z.D z.G/(2*z.G)
    let b := (z.p*z.D z.T-z.T*z.D z.p)/z.G
    QS.LargeTilt.Ready (QS.LargeTilt.chart z.X z.p z.T a b (z.D b) z.K z.G)
```

X293 supplies nonzero c, generation, ℓ axis and both signed H1 exclusions.
In the linear coefficient in w use -3/4, hence -12 in 16R. Both w=0 and
w≠0 are allowed. The profile h is h_X, not h_p.

## X305

```lean
theorem QS.LargeTilt.classification : QS.LargeTilt.Classification
```

This starts with a single ordinary power series arc over an extension of ℂ
in arbitrary dimension. Its Euler derivative is -2δ, so coefficients are
indexed in half-units. It is already restricted to ℓ=c=0. Include the
constant solution in H2. For H1 the s equation follows from (1+4u)a+u=0.
The X153 H proof via a formal coordinate change is unnecessary once this
Euler arc is available. The recurrence and finite classification in H apply.
X293 supplies the existence of a nonconstant Euler arc.
