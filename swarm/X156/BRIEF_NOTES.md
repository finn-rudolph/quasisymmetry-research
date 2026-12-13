# X156 · Launch recommendation

**Launch.** This would finish the local zero-Hessian case for R22.
The problem and scope are unchanged. I added a second candidate
constraint and left the method open.

**Closest work.** [Q5 §3c](../../rounds/R22/strategy/REVIEW.md#L52)
accepted S6's slow-axis reduction including the mean subtraction.
[X154](../X154/REVIEW.md#relation-to-the-graph) proves symmetry from
a circle and roundness at finite slow order. In vacuum,
[X140 §2](../X140/degenerate.md#2-the-companion-moment-when-the-hessian-vanishes)
gets two moments and applies [X62](../../knowledge/graph/409e2084.md).
The current and pressure terms outside that theorem matter here.

**First test and new information.** [By hand](brief/pilot.md) I applied
the second conserved transverse derivative to Q5's first moment. It
gives another pointwise equation with explicit current terms.
The affine averaged current restricts both means, excluding $e_4=0$
and fixing the tilt of a definite square in a centered gauge.
[Exact algebra check](brief/companion.py) passed
[all 14 tests](brief/companion.txt) with arbitrary axial jets where
indicated. These are internally checked claims. The trace check led
to the correction at `ddbb475` from 12 to 24 in S6 line 909 and Q5.
The simple-zero formula and earlier circle conclusions stand.

**Likely difficulty.** The second equation retains X62's cubic
dependence on shear, but the linear current terms can enter after
the highest pole terms cancel. The two mean tests alone allow
nonsquares and fourth powers of tilted linear forms. A result on
definite squares alone would leave those branches open.
