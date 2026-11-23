Last updated 2026-11-22 20:43 by X41 (Codex), independent assistant

# Independent cubic offset-module audit

The exact Singular replay `check_scaled_module.py` passes for
`runs/scaled_offset_module_cubic.json.gz`:1.307seconds,59MB peak RSS,
without a Groebner computation. Its manifest is
`runs/check_scaled_offset_module_cubic.json`.

The checker validates source hashes and independently traces each of
the22 initial rows through the inverse weighted coordinate map to the
unconditional affine11 source. It verifies every full offset substitution,
the12r denominator and each removed row content. The19 coefficient
columns are exactly the cubic, quadratic and linear monomials in U,V,W.
Every initial vector reconstructs its complete source polynomial; no
constant term or nonlinear term is omitted. No product rows are added.

All52 subsequent row operations are checked as polynomial identities
of the form m*row-n*pivot=unit*new_row. Each multiplier is an ordinary
polynomial. Every removed unit is independently divided by the listed
factors r,z,r+8,r+16,r-2,r-8 until a nonzero rational constant remains.
There are74 unit checks including the22 original shift normalizations.
In particular no C, K or other background-dependent factor is inverted.
All retained pivot snapshots and all14 final linear rows match the
replayed states. A nonzero constant fault is rejected.

On the original chart z*r*(r+8)*(r+16)*(r-2)*(r-8)!=0, all initial
equations vanish at any original normalized solution. Induction through
the checked polynomial identities and invertibility of each removed
unit shows that every derived row vanishes there. Thus all14 displayed
linear consequences are necessary, including at C=0 and K=0.

This proves validity of the linear consequences. It does not assert
their sufficiency, a global rank, equality of the transformed row module,
or finiteness of any parameter projection. Further minors or properness
arguments must retain their own exact hypotheses. The upstream original-J
triangular elimination is used through the unconditional affine source,
not independently reimplemented here.
