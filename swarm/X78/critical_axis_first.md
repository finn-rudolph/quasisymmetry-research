# Axial intersections in the critical bounded-center stratum

Keep the hypotheses and the velocity notation of critical_faces.md. Here $r=d/c$ is transcendental over the profile field, and $c,d$ are algebraically independent. The critical component crosses the branch $F=G'=0$ at two stationary positions. At $g=d$, the residue velocities satisfy
$$
 U=(1+r)/(8r),\qquad V=0,\qquad cZ=(1+r)/(64r^2).
$$
At $g=-c$, they satisfy $U=0,V=(1+r)/8,Z=0$.

At $g=d$, every genuine lift requires $x=-6d$. At $g=-c$, it requires $x=-6c$. The computation takes polynomial syzygies of the rescaled level-five leading rows over $\mathbb Q(r)[U,V,cZ]$ before evaluating on the intersection. Thus it imposes no integer-order hypothesis on displacements from the intersection.

Indeed, for each row use its normalized expansion $P_i+tQ_i+O(t^2)$ in the actual valuation ring. Rescale by the powers of $c$ listed by critical_syzygy.py. A syzygy of the $P_i$ is an identity as a polynomial in the actual velocities. Applying it to the rescaled full equations, dividing the result by $t$ and taking residues makes the corresponding linear combination of the $Q_i$ vanish. At the first intersection one such combination equals
$$
 -g(6g+x)(5r+4)/(96r^3).
$$
At the second it equals $g(x-6g)(4r+5)/96$. The position factors are units at the generic positions. Substitute $g=d$ and $g=-c$ respectively. All first-order syzygies of the undifferentiated polarized level-six rows tested at $g=d$ impose the same center relation.

The first coefficient of the extra quartic compatibility vanishes at both resulting centers. The script critical_axis_psi.py verifies the saved polynomial multipliers of critical_psi_syz.py against the leading level-five rows as exact polynomial identities. It applies them to the first coefficients and finds that the two parts denoted $L$ and $M$ both have zero defect separately at each center. This is a test of the first transverse coefficient only.

Run critical_syzygy.py axial, critical_syzygy.py reflected, critical_syzygy.py axial --six, and critical_axis_psi.py through the lane runner. The corresponding common transcript is critical_axis_first.txt. These restrictions are internally checked CLAIMs.
