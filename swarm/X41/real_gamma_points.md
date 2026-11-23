Last updated 2026-11-22 21:50 by X41 (Codex)

# Real points in the normalized stage-11 failure projection

Evidence: exact rational interval certificates and the proof below; independent
Python Fraction replay passed, including source mapping and guard/K/sign checks
(`check_real_gamma.py`, `runs/check_real_gamma.json` and `.txt`). These are five distinct sign orbits of actual constructed
solutions. They are not a complete real point list or a full Gamma11 count.

For each listed positive h there is a real normalized stage-11 failure at the
displayed (h,g), and at its simultaneous negative (-h,-g). Decimal entries are
rounded for orientation; the exact locations are the contraction boxes in
`runs/real_gamma_interval.json` and the equations specified below.

| h approximately | g approximately | g(g-4h)>0 |
|---:|---:|:---:|
| 0.293058478023475729 | 1.491789592472409259 | yes |
| 0.734929482286432999 | 0.699776231607004824 | no |
| 2.272680223742204833 | 1.589995951101844853 | no |
| 0.863226323983170570 | 0.559909051971914632 | no |
| 1.829186194747056612 | -0.257147439003049881 | yes |

The numerical discovery used only the real stage-10 roots on the eighteen
previously studied parameter fibres. It tested seventy seeds in5.34 seconds,
then refined the five candidates with110-digit arithmetic. Neither discovery
nor convergence is used as an existence proof. No failed seed is evidence
for absence, and no claim that these points lie in the already lifted806
sign orbits is needed.

## Exact existence, isolation and source interpretation

Let f=(F,G,H1,H2) be rows0,1,6,12 of the audited scaled conditional source
`runs/scaled_conditional.json`, in coordinates x=(A,B,r,z). These are the
equivalent h!=0 four-core equations. The original-forward sufficiency maps
and relation to H1new,H2new are in `regular_reconstruction.md`; no low-normal
necessity assumption is needed to construct an original normalized solution.

Each certificate specifies a rational center c, positive rational radii b_i,
and a rational4-by4 matrix C with nonzero determinant. Let X be the closed
rectangle |x_i-c_i|<=b_i. Exact interval evaluation, using rational arithmetic
only, gives an enclosure J(X) of the derivative matrix and bounds

    q_i = sum_j sup |(I-C*J(X))_ij| * b_j/b_i < 1,
    e_i = |(C*f(c))_i|/b_i + q_i < 1.

Consequently T(x)=x-C*f(x) maps X strictly into itself and is a contraction in
the weighted sup norm. Banach's theorem gives a unique fixed point x* in X.
Since C is invertible, f(x*)=0; conversely every zero in X is fixed. The same
derivative bound implies J(x*) is invertible, so this zero is simple. The
largest certified self-map bound is less than4*10^-37; substantial margins
remain. These claims are exact rational inequalities, not float tolerances.

All boxes have z>0. Their exact rational intervals also separate r from
0,-8,-16,2,8 and separate r(r-4) from zero. Therefore each root gives two
real parameter lifts

    h=+/-1/sqrt(z), g=r*h, a2=A*h^3, a3=B*h^5.

The scaled original guard is nonzero and the original-forward construction
gives J11*v=0,v_s0=1. The five boxes have disjoint z intervals, so their h
coordinates and all ten parameter pairs are distinct. Two boxes have
r(r-4)>0, producing four elliptic real parameter pairs.

The exact K polynomial of `scaled_offset_necessity.md` is also bounded away
from zero on every box. Thus the independently checked C-free low-normal
necessity theorem applies locally to the full incidence at each located
background. The four-core Jacobian is invertible and the only free stage-11
background is a8: the full local normalized incidence is a smooth a8-line.
This does not exclude a different background over the same parameter pair,
nor prove any nonlinear branch leaves the symmetric locus.

## Reproduction

`swarm/sw run X41 swarm/X41/real_gamma_interval.py` reads the discovery seeds,
refines them, writes the exact rational centers, radii, matrices and bounds,
and checks all source guard/K/sign inequalities. The5-box run uses about38MB.
`real_gamma_probe.py` is the separate float64 discovery script. Exact files
retain source hashes, source row indices and all data needed for an independent
checker without repeating the numerical discovery or refinement.
