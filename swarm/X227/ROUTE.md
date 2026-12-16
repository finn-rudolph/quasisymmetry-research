# Guide to the end calculations

The five entry points are in `lean-pressure/QS/Proofs/TransverseInvTests.lean`.
Below, a short file name such as `Chart` denotes
`lean-pressure/QS/Proofs/TransverseEndChart.lean`. The new proofs use
X204's corrected equations and the raw fourth-degree rows supplied by
`Correct.system`. All real constants are mapped into the relevant field.

## Common coordinates

Write \(m=|o(K)|/2\). A bound at weight \(a\) means order at least
\(-ma\). The order of the zero element is never used for this comparison.
`Angular`, `Top` and `Chart` give a leading coefficient in a field of
characteristic zero with coefficient 1 for \(K\). Extend residue on units
multiplicatively, prescribing the value on \(K\), in the algebraic closure
of the residue field. This works also when \(o(K)\) is negative.
`Top` allows a zero coefficient. Thus a vanishing leading equation yields
a strict improvement, including when the element itself is zero.

The derivative raises weight by at most \(b=θ/m\) and acts on a
coefficient \(A\) at weight \(a\) by \(aYA\). At infinity \(Y\)
is the coefficient of \(p-X\), at zero that of \(X-p\).
One can increase the bound on differentiation and put \(Y=0\).
`Rows` iterates this rule. `LayersQ` through `LayersN` group the
polynomials by the five degrees of \(K,X,D,p,T\), counting \(r=K^{-1}\)
negatively. Each use of a leading equation checks both the retained and
the dropped groups. The derivative rule requires membership in the
curve. In particular neither the angular normalization nor the oriented
square root at a pole is differentiated.

## At zero

Start with `SlowFinal` and follow `restrictZero` to the signed leading
equations. The square root \(I\) of \(-1\) here is a field element,
distinct in meaning from the real coefficient named `z.c.I`.
`ZeroCases` reduces to the following alternatives.

* `Active` treats the two branches with normalized spin different from
  zero and one. On the second branch the initial tests give vanishing
  real coefficients. The signed correction equations then exclude it.
* `Exception` also tests the opposite sign when the normalized spin
  vanishes. Its exceptional exponent is 1. Here \(e=0\) and
  \(o(G)\ge 3m\), in the sense of `OrdGe`.
* At normalized spin one, use \(S=X-Ir\), \(L=p-X\) and
  \(V=DS-S^2\). See `SlowDefs` for the exact identities.
  Use the signed Q equation to replace \(DV\), and its derivatives
  for the higher jets. In the M calculation first subtract the
  corresponding multiple of the signed C equation. `SlowEq*` records
  the exact reductions. The final bounds on \(S,V\) give the regular
  alternative.

The speed bound \(θ\le o(K)\) precedes this split in `zeroLimit`.

## Bounded infinity

`boundedLimit` in `Bounded` chooses the dominant weight of \(X,p-X\).
It suffices to exclude \(-1<b\le0\). For \(b>-1/2\), the excess-spin
tie uses \(Dp+2p^2/7\), \(DT-8pT/7\) and the derivative of the
cancelling leading terms of M. See `TieLast` for the final correction
at \(-2/7\). On the other side test whether the leading spin
\(X(bY-X)/2\) vanishes, where \(X,Y\) now stand for amplitudes.
For nonzero spin normalize by \(U=Y/X\).

* `InteriorAlg` handles \(-1<b<-1/2\) off \(-2/3\).
* At \(-2/3\) an additional term can enter N. Use Q, M, R40 and R42
  with the already known common C coefficient. See `ThirdAlg`.
* At \(-1/2\) use all six equations. `CornerAlg` separates the zero
  pivot case, eliminates the gauge coefficients and reduces polynomials
  in \(X^4\) to univariate identities.

For the two raw rows put \(T'=T-r/2\), so \(DX=X^2+2rT'\).
In half units the weights of \(K,r,X,p,T'\) are \(4,-4,-1,-1,2\).
Differentiation lowers the bound by one half unit, also valid by
weakening at \(-2/3\). `Budget` defines `Weight` and `Trim`.
`matched.py` propagates the required cutoffs backwards from R40 and R42.
The `Slice*` files then prove those approximations forwards, checking
the unit cofactor in each retained degree. The discarded terms have
weights at most \(1/2,3/2\) respectively. `MeetingR40` and
`MeetingR42` evaluate the remaining terms with the actual exponents.

## Fast infinity

`FastPole` uses \(W=p-X\), \(DW-W^2\), and \(B=K+4W^2\).
The Q and N tests bound both defects by weight zero and force the
tilt coefficient to vanish. `FastProfile` uses the sharper tilt bound,
obtains weight at most \(-1\) on \(DT\), and gives
\(8 H_{22}=9e-14\) and \(H_{40}=0\).

For a calculation at this place alone, put \(F=DW+K/4\).
Then \(DB=8WF\), and `ForceBound` uses Q to obtain weight at most
\(-2\) for \(F\). In `ForceRaw*` replace \(p\) and all required jets
by differentiating \(p=W+X\). Reduce \(rW^2\) by \((rB-1)/4\).
The highest weights in Q, C, M and N are \(0,2,0,3\) respectively.
Retain each through a loss of two. The discarded sums stay controlled
under subsequent differentiation.

`localfast.py` lists the differential combinations in `calc()`.
The first starts with \(WN-16W^4 M\), the second with \(W^3DM\).
Subtract multiples of Q, C and their derivatives to remove the highest
jets. The first branch then uses \(D-3W\) and \(D-8W\), the second
\(D-3W\), again correcting with the known equations. In the last
combination include \(20BW^4 M\). The weight-four coefficient modulo
leading Q, \(-3YX=2T\) and \(4Y^2=-1\) is
\(60Y^4(e-2)(8e-23)\). See `ForceFinal`.

A separate argument in `FastGlobal` uses all places and the two
algebraicity results in `TransverseInvPath`. If \(e\ne 2\), the
\(H_{22}\) equation excludes bounded and linear ends. Thus \(KX\)
is regular everywhere and vanishes at infinity. Its identically
vanishing contradicts the signed zero calculation.

## Linear infinity and the uniform lift

`Roots` gives the pure values \(-1/9,5/583\) for \(X^2/K\) and one
mixed pair. In the mixed calculation the leading spin divided by the
leading tilt has square \(-119795/3711\). `Complex` embeds the complex
coefficients compatibly with the selected sign and residue. Solve the
trial equations through third order and test possible discrepancies
through loss \(13/4\). In `MixRemove` the second-order combination
of N and M forces both real coefficients \(I,j\) to vanish. The
third-order M equation then contradicts the nonzero mixed spin.

For a pure end use \(t=1/X\). The scaled variables include
\(Kt^2,tp,tT\). `Series`, `Euler` and `Scaled` handle polynomials
through fourth order with one discrepancy of arbitrary rational order.
`Solutions` supplies both real trials. The indicial equations force the
same approximation at every pole. `Pure` obtains the needed power rule
from the finiteness in `Moving`. `Lift` fixes one trial using one pole
and the degree-two M and N tests. Only then does it quantify over all
poles and all oriented roots. `Convert` and `Transport` change the
coordinate to the given root, including the factor \(1/y\) in the
first spin coefficient.
