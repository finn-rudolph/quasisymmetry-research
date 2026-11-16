# The a=0 parameter line: inequivalence and a full-line certificate plan

No computation in this note establishes a new exclusion. The proposed
certificate concerns the complete saved polynomial model, including
the inverse relation s*iv_s=1, rather than just its generic fiber.

## Standard equivalences do not remove s

The physical line is

    a=0, h=k=1, r=2, t=2s-2, s!=0, W=-4.

Let H=D B, S=sym(D u), and F=|B|^2 at the base point. The scalar

    I = F tr(S H) / tr(H^2)

is defined here because tr(H^2)=4. It is unchanged by orthogonal
coordinate transformations, constant spatial rescaling, and reciprocal
field/witness normalization B -> alpha B, u -> alpha^-1 u. In fact,
under a spatial dilation with derivative factor lambda,

    F -> alpha^2 F,
    H -> alpha lambda R^T H R,
    S -> lambda/alpha R^T S R,

so all factors cancel in I. The harmonic potential can be rescaled
accordingly, preserving the normalized vacuum witness system.

On this line H_xy=H_xz=1, while S_xy=s and its other entries vanish.
Therefore tr(S H)=2s and I=s/2. Distinct s values are inequivalent under
these standard exact transformations. In particular the fixed
s=3/2 proof cannot be transported to all s by Euclidean similarity or
constant field normalization.

There is also no independent witness normalization at fixed B on the
rank-two stratum: the vacuum equations give u(F)=u(G)=0, u.B=1,
where G=B(F). When W=B.(grad F cross grad G)!=0 these three scalar
conditions determine

    u=(grad F cross grad G)/W

uniquely. This does not rule out some presently unknown special
nonisometric transformation of solutions; no such universal symmetry
of the harmonic system was identified.

## Full-line certificate workflow

The rational input `runs/a0_s_Q_L11_compact.json` has seven variables:
s, its inverse, and five higher coordinates. It retains the true whole
line with s!=0. Its 33 equations have about 1.8 MB of exact rational
text in two chunks. Both recorded finite-prime Groebner runs completed
in about 5.5 seconds, but that is no estimate or guarantee for a lift.

1. Obtain one exact modular Bezout support, bounded at 60 seconds:

```
SW_TIMEOUT=80 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/modular_bezout.py \
  swarm/X29/runs/a0_s_Q_L11_compact.json \
  --tag restart_cert_a0_line_lift --primes 32003 --min-primes 2 \
  --per-prime-seconds 60 --total-seconds 65 \
  > swarm/X29/runs/restart_cert_a0_line_lift_driver.txt 2>&1
```

`--min-primes 2` deliberately prevents any one-prime rational recovery.
The existing tool independently verifies the modular identity before
saving its support. A timeout has no mathematical implication.

2. If a verified lift exists, perform a sparse census with no matrix:

```
SW_TIMEOUT=45 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/restart_cert_support.py \
  swarm/X29/runs/restart_cert_a0_line_lift.json \
  --tag restart_cert_a0_line_support \
  > swarm/X29/runs/restart_cert_a0_line_support.txt 2>&1
```

This tool aborts if the product/row/column census exceeds explicit
caps. It estimates dense working storage conservatively as
64*rows*columns + 256*product_nnz + 128 MiB. The estimate is a scheduling
heuristic, not a guarantee. Do not launch the dense routine unless its
`permits_bounded_dense_rank_attempt_under_4GB` field is true; retain the
hard runner memory cap even then.

3. Only after that gate, compute a nonzero rational minor through a
modular rank calculation on the rational input support:

```
SW_TIMEOUT=90 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/fixed_support_rank.py \
  swarm/X29/runs/restart_cert_a0_line_lift.json \
  --prime 32003 --tag restart_cert_a0_line_rank \
  > swarm/X29/runs/restart_cert_a0_line_rank.txt 2>&1
```

Full row rank would directly prove a rational Bezout identity exists.
Otherwise the result is only a rank lower bound. If the left nullity
and selected block are manageable, `dual_certificate.py` can recover a
normalized rational left basis exactly as for the prior fixed fiber.
It must annihilate every rational column and the constant target, with
independence and the nonzero minor independently verified. Modular
agreement alone never proves the rational statement.

The full-line support size cannot be inferred from the fixed-fiber
2765-by-3457 matrix. The new s variable and inverse relation can create
many more monomials and syzygies. This is why the sparse gate precedes
any dense allocation.

Stage ten is a cheaper alternative: run the same modular-lift pipeline
on its constant-compacted model, retaining s*iv_s-1. The proved empty
fiber at s=3/2 does not itself imply generic or full-line emptiness:
solutions can escape to infinity in a nonproper parameter projection.
The stage-eleven full-line two-prime unit results are the currently
available reason to prefer its model for the first bounded lift.
