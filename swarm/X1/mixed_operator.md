# Reconstructing the g4 mixed derivatives

This statement is restricted to the generic-point, reflection-planar S5
tower with its unit denominators nonzero. The residual rows are the
nonconstant Taylor coefficients of Phi_n. Fix lower data and consider a
derivative with respect to any lower coordinate. The dependence on g4 is
jointly affine, and its differential order is at most four, as proved in
`order4_affinity.md`. Hence its mixed derivative has the form

    M[h](s) = sum_{k=0}^4 a_k(s) h^(k)(s),

where every a_k is an ordinary power series. Fourier harmonics and lower
coordinate columns can be treated separately. For h=s^j the coefficient
at Taylor degree d is

    H_delta(j) = sum_{k=0}^4 a_k[delta+k] (j)_k, delta=d-j,

with negative coefficient indices interpreted as zero. At fixed delta
this is a polynomial in j of degree at most four. If delta<0, it is
divisible by (j)_t, where t=-delta. If delta<-4 it is identically zero.

For a target monomial j>=6 and any retained row d>=1, use the probes
q=max(1,1-delta),...,5 at row d_q=delta+q. These rows satisfy
1<=d_q<d, so are retained whenever the target row is retained. For
delta>=0 there are five probes, enough to interpolate H_delta. For
-4<=delta<0 there are 5-t probes, enough to interpolate the polynomial
H_delta(j)/(j)_t of degree at most 4-t. Its denominators (q)_t are
nonzero because q>=t+1. Thus

    H_delta(j) = sum_q H_delta(q) (j)_t/(q)_t
                   product_{u != q} (j-u)/(q-u).

This proves reconstruction of all g4 mixed columns from monomials1..5,
despite the omitted constant residual coefficient. The earlier Phi rows
are covered too (their coefficients are zero). The c4 and P3 mixed
columns are still evaluated directly. No assertion about inflection
regularization, periodic series, or nonlinear solvability is made.

`mixed_operator.py` implements these rational interpolation coefficients.
`check_mixed_operator.py` compares every reconstructed row with direct
exact mixed derivatives at two primes and K16/K30 in three independent
lower-coordinate directions. Test status is recorded separately; the
proof does not substitute for implementation validation.

The exact test passed all four prime/degree cases in7.16s, including all
8 active g4 coefficients at K16 and all22 at K30. Every retained row was
compared for three dense lower-coordinate directions; this is not a
claim that three directions exhaust every lower-coordinate column.
The log is `runs/check_mixed_operator.txt`. The separate high-precision
projected tower test checks the complete assembled derivative on actual
affinely refitted residuals; its status is recorded in NOTES.

That actual140-digit test also passed on the completed K16 physical trust
checkpoint, with three directional errors below4.2e-62. The normal
derivative term is nonzero (max3.55e-6); its objective-gradient contribution
is below8.6e-150. Files: `runs/check_projected_tower_fast.json/.txt`.
