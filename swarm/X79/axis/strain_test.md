# A complete two-row magnetic-axis test that ignores the spurious high tails

**Evidence level.** Written characteristic-zero proof, internally checked, awaiting referee. For a round axis the equivalence uses the singular continuation and analytic/formal comparison in `../modes/continuation.md`; for a non-round axis the ordinary-centre argument suffices.

Let M_n be the meridional coefficient matrix (4) of `reduction.md` at the magnetic axis, with columns the order-n Taylor coefficients of (A,Z,e). Append the two rows E extracting A_x and A_y+Z_x at the origin. For n≥1 define

    δ_n = rank([M_n; E]) − rank(M_n) ∈ {0,1,2}.

A class-T tokamak is regular if and only if δ_n=0 at its magnetic axis for some finite n. It is exceptional if and only if δ_n≥1 for every n. Either conclusion addresses existence of a guarded centre elsewhere; the magnetic axis itself need not satisfy (H). The test never needs the moving ray, and does not require that the full axis Jacobian have the ordinary rank. No common decisive n is asserted here.

## Proof

The difference is the dimension of the image of E on ker M_n, by elementary linear algebra. The finite angular evolution in `reduction.md` identifies this with the two axis strain entries of V_n. They determine the full strain at the point, since the magnetic direction is toroidal, SB=0 and divergence imposes zero trace. Images under E are nested as n increases. For formal strain germs the image is exactly their intersection. To justify the reverse inclusion, fix a strain value s in that intersection. In each jet space of fixed order k the images of order-n lifts with E=s are a nested sequence of nonempty finite-dimensional affine spaces, hence eventually constant. The stable images at consecutive k project surjectively onto each other, by choosing n large enough for both. Successively choose compatible jets from these images to obtain a single formal solution with strain s. Thus nonzero δ_n for all n gives a formal strain germ nonzero at the axis. The finite-dimensional nature of the two-coordinate space ensures its descending images have nonzero intersection in that case.

A non-Killing germ at the axis gives a germ with nonzero strain *at the axis point*. This need not mean that the original chosen field has nonzero strain there. Select an angular eigenvector modulo Killing, using `../modes/axis_spectrum.md` and the semisimple action on Killing fields. Its strain along the axis has pure exponential dependence on angle. If it were zero at the chosen point, it would vanish on the axis arc. The Killing prolongation and meridional one-jet uniqueness argument of `../inverse/axis.md` then makes the representative Killing, contradiction. Real or imaginary parts supply a nonzero real strain at the point. The formal solution reconstructed in the last paragraph conversely is itself non-Killing. A formal axis germ converges for the given analytic tokamak as proved in `../modes/continuation.md`. Existence of a non-Killing axis germ is equivalent to E_all by that paper and `../type/bound.md`. For a non-round axis one can instead use `../type/two_step.md` there directly, together with X25 Theorem P. This proves the equivalence.

## Rank-only sufficient conditions, including the round stratum

For a round axis at n=L−1≥6, the high symbols and the six Killing fields in `../type/round_ray.md` span a subspace of dimension at least n+17 in ker M_n, on which E vanishes: the three highest degrees all start at order at least four. Thus

    dim ker J_L(axis) ≥ 5L+15+δ_(L−1)       (round axis, L≥7).

Consequently **ordinary rank minus two is already enough on a round axis**: if dim ker J_L(axis)=5L+15 at even one L≥7, the member is stage-15 regular at a nearby guarded point. At stage nine this says rank 671 at the round magnetic axis suffices. An actual round exception would necessarily have rank ≤670 there, with at least one genuine axis-strain direction in addition to the two high tails. The two-row test can still succeed when the nullity is higher because the extra jets may have zero axis strain. On a non-round axis the highest two degrees and Killing fields give the analogous lower bound 5L+13+δ_(L−1).

For each specified equilibrium δ_n eventually equals the dimension of the axis-strain image of the actual germ space. One cannot infer this value from any fixed number of consecutive equalities at intermediate n. If an exceptional T member exists, there cannot be a uniform bound for deciding all nonexceptional members by this axis test: for any proposed bound preserve all flux and profile coefficients entering it at an exceptional member, and use `../inverse/one_coefficient.md` at a strictly higher degree to produce a regular member with the same test outcomes. This is compatible with the fixed moving-centre stage bound 15.

## Reproduce and apply the test

`query.py` evaluates the two ranks over Q for original (unscaled) rational class-T Cauchy and profile coefficients at any positive rational R₀. Pass a JSON object with keys `R0,f,g,I,P`; use lists of ordinary power coefficients in the variables of the brief, and strings for exact fractions. Higher missing coefficients of the supplied representatives are treated as zero. The code uses GS in length-normalized coordinates and forms W=∫dψ/I divided by R₀. A positive δ reports the stage as undecided. The default example is round Solov'ev c=4, for which δ_(L−1) at L=7,8,9 is 2,1,0, while the corresponding axis nullities are 55,57,60.

    swarm/sw run X79 swarm/X79/axis/query.py --stages 7 8 9
    swarm/sw run X79 swarm/X79/axis/query.py <data.json> --stages 9 10
    swarm/sw run X79 swarm/X79/axis/strain_test.py

`query.txt` and `strain_test.txt` give exact outputs, including a radius-two negative-I example checked against its explicit normalized flux.
