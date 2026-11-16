# X33 exact-certificate support plan

The no-span a=0 input has19 equations in8variables:6cubics,9quartics,
4quintics, with maximum coefficient height213bits. The saved span-RREF
input has921-bit coefficients. These are exact inspection results,
not solver or exclusion results (`runs/x29_x33_light.txt`).

The common-direction derivative test on all rows has full rank8 even
when all derivative monomials of degree>=2 are retained. Thus merely
looking for a direction in which **all** rows have constant derivatives
cannot remove a variable from this input. The highest-degree rows hide
the useful simpler pivot.

For the single first cubic row, v=(0,0,0,0,0,1,0,1) in variable order
(k4_2,k4_3,k4_4,k4_5,k4_6,k4_9,k4_10,k5_1) gives

    D_v f_0 = 252407942439726393216000.

The next five cubic rows also have nonzero constant directional
derivatives. Shearing k4_9=y+k5_1 and solving f_0=0 for k5_1 gives a
polynomial of degree3 with70terms. Substitution into the remaining
18equations leaves their degrees3,4,5 unchanged and removes onevariable.
Their measured term counts are in `runs/x29_x33_one_pivot.txt`.
This step is a polynomial quotient-ring isomorphism, proved in
`pivot_reduction.md`; it is not a new geometric restriction.

After that step the anticipated total-degree Macaulay support has
5cubics,9quartics,4quintics in7variables. Its combinatorial upper bounds:

| total degree D | columns | all possible row monomials |
|---|---:|---:|
| 7 | 5*330+9*120+4*36 = 2874 | C(14,7)=3432 |
| 8 | 5*792+9*330+4*120 = 7410 | C(15,7)=6435 |

The D8 native matrix alone is at most~382MB; this is **not** a bound
on peak solver memory. The copied `x33_macaulay.py` retains its separate
preallocation gates, including sparse-product and peak-memory estimates.
Root must schedule any rank run as the lane's sole heavy job under4GB.
Census is cheap and rank is explicitly opt-in.

If a modular augmented RREF yields a consistent constant target, the
script recovers a sparse modular Bezout identity and checks its literal
product before saving. That actual support can be smaller than the full
Macaulay support. Root's fixed-support/dual tools can then recover a
normalized complete rational left kernel and exact rank certificate.
A full-row-rank rational map can alternatively be certified by one
nonzero modular maximal minor. Neither deficient modular rank nor modular
consistency alone proves anything about rational ideal membership.

An inconsistent D8 rank is only a failure of that support over that prime;
unit-ideal identities may require a higher degree. The subsequent choice
must use actual measured ranks/supports rather than repeat a solver blindly.
