# Full position-dependent generators on the guarded chart

Fix the seven lower constants, normalize $\delta=1$, and retain any or all of $t,c,d$. The script fibre_laurent.py constructs the four equations $G$ from fibre_four.md and optionally the mixed level-six obstruction $\Psi$. In every version the velocities $a,u,v,e$ stay free. In particular the choice “tcd” produces equations in seven geometric coordinates before adjoining a guard.

A coefficient is a sparse FLINT polynomial over $\mathbb F_p$ times an integral Laurent monomial in the free positions. Addition aligns that monomial and multiplication adds its exponent vectors. All inverses in the Bishop initial data and in the Taylor expansion of reciprocal units are position monomials or field units. This implements the raw Bishop flow before specialization of the free positions. Cramer's determinant divided by $g_ag_b$ and the H22 recovery pivot are checked to be Laurent units. The script checks that the reduced $\Psi$ denominator has only these guarded factors. It clears position monomials and factors of $g_a,g_b$ only. The output has the guard
$$
z^w\,\Big(\prod_{\text{free positions }s}s\Big)\,\operatorname{num}(g_ag_b)-1 .
$$
Eliminating this guard gives the entire guarded open chart over the algebraic closure. Weight $w$ in the msolve file leaves dimension invariant and multiplies the scheme length of a zero-dimensional chart by $w$ when the guard is the only weight.

As a control, specialize every free position at the prescribed nonzero sample value, compute all rows again in the four-variable ring, and remove the polynomial gcd between each pair of specialized equations. The residual quotients on both sides must divide powers of $g_ag_b$. This checks equality of the specialized principal ideals on the open chart. Further independent finite-field checks of the raw level-six evaluation belong to the level-six evaluation script.

For the sampled lower profiles at seed 781337, the full input at $p=65521$ has SHA-256 7a71bdafe21e7a3d928fc8df4814bd33bbecd3c7acddf036b3c1abcb0ba013bd. Run these commands from the repository root. A regenerated raw level-six file is required as in fibre_four.md.

    swarm/sw run X78 swarm/X78/fibre_laurent.py --prime 65521 --seed 781337 --free tcd --psi --weight 4
    swarm/sw run X78 swarm/X78/fibre_laurent.py --prime 65521 --seed 781337 --free c --psi --weight 1

The tuple returned by seven successive Python Random(781337).randrange(2,1001) calls is $(230,528,501,938,662,765,346)$. Three further such calls give $(654,22,329)$, used in the specialization controls and for positions that stay fixed. Pass --free cd for the six-geometric-variable family with $t=654$. Omit --psi for the corresponding four generators $G$. The full seven-variable input has 2,988,055 bytes and is regenerable scratch data. Its construction alone does not bound the dimension. See fibre_laurent.txt for logs.

At the seeded profile over 65521, a bounded workstation exact linear algebra run for the coordinate slice with $c$ free, $t=654,d=329$ and weight 1 stopped at 55 seconds, at 1.51 GB, entering F4 degree 17. Its dimension is unresolved by this run.
