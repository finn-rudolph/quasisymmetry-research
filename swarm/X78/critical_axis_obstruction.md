# Both axial crossings are impossible at level five

At the generic curvature pole of a threefold with independent position residues $c,d$, assume the bounded-center critical scale of critical_faces.md. Neither $g=d$ nor $g=-c$ can lift to a solution over a valuation ring, with any ramification and any constant profile values. Only level-five equations are used. The grading is internally checked CLAIM, pending independent review.

Write $r=d/c$, $z=cZ$, $X=x/c$. The first divided syzygy in critical_axis_first.md forces the following residues.

| Crossing | $U$ | $V$ | $z$ | $X$ |
|---|---|---|---|---|
| $g=d$ | $(1+r)/(8r)$ | $0$ | $(1+r)/(64r^2)$ | $-6r$ |
| $g=-c$ | $0$ | $(1+r)/8$ | $0$ | $-6$ |

For the second division, take the six rows H30, W30, W31, H40, H41, H42 of critical_second.py. Set $\tau=tc^2$. Divide each normalized row by its leading power $c^{w_i}$, where the weights are $-2,-3,-3,-4,-4,-4$. Write the resulting row vector as
$$
 {\cal R}=P+\tau\sum_{j=0}^4 a_jQ_j+\tau^2 H+O(\tau^3),\qquad
 (a_0,a_1,a_2,a_3,a_4)
 =(1,\omega_F,h_F\omega_G/c,h_F/c^2,h_{FF}/c^2).
$$
Here $P,Q_j$ have coordinates in $\mathbb Q(r)[U,V,z,X]$. The checker verifies the position weight of every raw monomial in these six leading rows and their first transverse coefficients before using this formula. The second coefficient $H_i$ is obtained from the actual second Taylor coefficient by division by $c^{w_i+4}$. All these statements are made in the valuation ring before specializing the residues. The triangular solves of critical_second.py use the units $c,d$.

Let $v$ be the six-entry polynomial column in critical_axis_vector.txt. The checker verifies the following polynomial identities exactly over $\mathbb Q(r)[U,V,z,X]$.
$$
 P v=0,\qquad Q_j v=P B_j \quad(0\le j\le4).
$$
It computes each six-entry column $B_j$ by polynomial ideal membership and checks the displayed equality by multiplication. All rational functions of $r$ appearing here have invertible denominators at the generic position. Since the full rows vanish, so does
$$
 \tau^{-1}\left(\tau^{-1}{\cal R}v-{\cal R}\sum_j a_jB_j\right).
$$
The two identities give the residue of this expression as
$$
 H v-\left(\sum_j a_jQ_j\right)\left(\sum_j a_j B_j\right)=0.
$$
The $a_j$ and the polynomial multipliers are evaluated on the actual valuation-ring coordinates throughout the two divisions. Fractional transverse displacements therefore require no separate treatment.

Now substitute each row of the residue table and extract the coefficient of $c^0$ in this last identity, with $r$ held fixed. This coefficient must vanish because $c$ and $r$ are algebraically independent over the fixed profile constants. Put
$$
 Y=h_F(\ell_{GG}+\omega_G^2)+\ell_{FF}.
$$
In each case the weight-zero coefficient is a rational linear combination of $Y,\omega_F,1$ with coefficients in $\mathbb Q(r)$. Clearing their common denominator, removing their polynomial gcd and comparing powers of $r$ gives these three necessary equations in both cases.
$$
 8\omega_F-37=0,\qquad
 96Y+168\omega_F-313=0,\qquad
 384Y+728\omega_F-1473=0.
$$
The third left side minus four times the second minus seven times the first is $38$. This proves the exclusion, including all exceptional profile values.

Run swarm/X78/critical_axis_certificate.py through swarm/sw run X78. It verifies the six global identities and extracts the coefficient triples directly from the original second-order rows for each crossing. The transcript is critical_axis_certificate.txt.

The witness was found by multiplying a syzygy basis of $P$ by all velocity monomials of degree at most two. Reducing the five products $Q_jv$ modulo $P$ leaves 285 linear conditions on 75 coefficients over $\mathbb Q(r)$. A vector in their kernel with nonzero second residue gives the displayed file. The compact verifier uses the stored six polynomials directly.

To regenerate all four candidate columns from a fresh scratch directory, run swarm/X78/critical_axis_linear.py axial --degree 2 --export-witness through the lane runner. The fourth column in scratch/critical_axis_witness_candidates.txt, renumbered as column 1, is the committed witness. The first three candidates have identically zero weight-zero defect and the fourth gives rank three on both crossings.
