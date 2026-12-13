STATUS 13:06 | now: auditing continuation proof and weakening hypotheses | since last: nonlinear extension under local shear, transform shear for force-free | next: pressure with changing local shear

# X167 working record

Time budget 12:54–17:54 EST. Problem, reading and deliverables in [BRIEF](BRIEF.md).
No inbox file at startup or 13:01. All math written in this lane is CLAIM pending referee review unless noted.

[Independent cylinder proof](cylinder.md) and [exact check](cylinder_check.txt) via [cylinder_check.py](cylinder_check.py). The two replacements work with a smooth label variation. Taking the first threshold gives a positive interior mode and hence a strict energy obstruction to all higher multiples. In the first symbolic draft I used the wrong sign of Q in the differentiated flux equation. Fixed from the product rule and checked directly in physical components. No reliance on the rejected numerical examples.

I distinguish inward from outward departure. An outward local construction on a filled rotational base would already suffice for 2.a, so a count of conditions at the magnetic axis cannot by itself obstruct 2.a. For rigidity the nonlinear rotation defect linearizes at the actual (possibly 3D) field, so a first-variation theorem at a symmetric base alone will not do.

Promising continuation strategy. For force-free and nonzero transform derivative, take straight angles and use one-dimensional Hardy on each simple divisor, with the exponential weight INSIDE the derivative. Weighted divergence bounds that derivative by the angular frequency times the tangential defect. Thus the label defect costs no derivative. A first-order div-curl Carleman estimate should finish.

With pressure use N=grad s/|grad s|^2, B,T commuting fields with volume (N,B,T)=1, and require c=vol(N,B,[N,B]) of one strict sign. For R=uN+rT+qB and [N,B]=aB+cT the Lie defect has components -Bu, cu-Br, au-Bq. Integration by parts gives 2 integral (NBf)(Tf) = integral c(Tf)^2 plus lower terms bounded by Bf. The divergence of R replaces Tr with -Nu plus lower terms of a favourable sign. Use high weighted normal derivatives to make the resulting inverse estimate small at top order. Then separate low and high angular frequencies, and remove the pressure gradient by adding p' u B/|B|^2 to the Lie defect. Proof in development.

[Continuation theorem](continuation.md), first complete draft, CLAIM. This is exact nonlinear extension from either side in a Euclidean collar. The force-free argument in §§1–3 works for nonzero transform derivative. For arbitrary pressure assume the pointwise local shear vol(N,B,[N,B]) is nowhere zero. In §§4–6 choose T perpendicular to B. Then [B,T]=(div T)B, whose contribution cancels the adjoint error. Combining the tangential components Q=p' q+lambda r avoids division by p'. The high normal derivative estimate and angular smoothing close at O(tau^(1/3)) against a square-root Carleman gain. Need audit, determine how much local shear can be weakened, and test adverse cases.
