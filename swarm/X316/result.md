# X316 · Bridges to the frozen QS.Rigidity

## Split chosen before encoding

I adopt [P1 §1](../../rounds/R25/rigidity_formalization/plan.md) for the public
interfaces. Use the same $U,\Gamma,B,p,s$ throughout, $V=U\setminus\Gamma$ and
$J=s(V)$. The sources are [45](../../lean-pressure/statements/Rigidity.md),
[X186 §1](../X186/proof.md), [its review](../X186/REVIEW.md),
[M274's review](../M274/REVIEW.md) and [M273's review, item 9](../M273/REVIEW.md).
The five new statements and their witnesses are all careful.

1. **B1, QS.FillingBand.** From the given quasisymmetric filling obtain the
   equilibrium on $U$, smoothness of every joint chart, tangency of curl on
   $V$, $J=(0,c)$ for some $c>0$, the regular band on $V$ (including leafwise
   pressure) and joint charts. Use M274 review items 4, 6 and 7.
2. **B2, QS.InnerVariation.** Use P1's two-ray version of
   [df0ad718](../../knowledge/graph/df0ad718.md) with a nonvanishing
   equilibrium, a magnetic axis, the flux label of 45 and leafwise pressure.
   No phase hypothesis. Get an attained cutoff with variation up to and
   including it.
3. **B3, QS.InnerFilling.** At any attained cutoff with variation strictly
   below it, the strict sublevel with the core is an angular filling for
   $J\cap(-\infty,t_1)$. Supply the missing solid-torus argument in the
   English statement using normal flow, which avoids choosing a global atlas.
   Apply frozen [41](../../lean-pressure/statements/AngularRigidity.md) here.
4. **B4, QS.IsodynamicContinuation.** Use the regular-band version of
   [cb833b77](../../knowledge/graph/cb833b77.md) with 45's leafwise
   hypothesis. Continue the given rotation of field and leaves from any
   nonempty open subinterval. Join the full band with the inner solid from 41.
5. **B5, QS.QuasisymmetricMarking.** Under the circle and full symmetry
   just obtained, take conclusions 4 and 5 of 45 for that same circle.
   Use [fc0f10e6](../../knowledge/graph/fc0f10e6.md) and M274 review items 5 and 8.

Keep B6, the union and assembly internal as proposed. For B6 the proof of
`QS.ProfileForceFree.of_rotation` reads equilibrium and regular-label fields,
and uses `hF.angular` just once to obtain a chart. B1 supplies those fields
and charts. Neither 42 nor 43 can be applied directly on the whole filling.
The proof of 44 is unnecessary. No changes to frozen rows or files.
