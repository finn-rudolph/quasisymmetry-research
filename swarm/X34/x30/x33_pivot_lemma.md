# Constant directional pivot lemma and application to X33's two slices

**LEMMA (exact polynomial argument; finite applications independently
replayed over Q).** Let I=(f_1,...,f_m) in K[x_1,...,x_N], where K is any
characteristic-zero field. Suppose v in K^N and a pivot index p satisfy
v_k=1 and v·grad f_p=c in K\{0}. Define the invertible linear shear

    x_k = y_k,  x_j = y_j+v_j*y_k for j!=k.

It has determinant one and inverse y_k=x_k,
y_j=x_j-v_j*x_k. By the chain rule the transformed pivot has constant
y_k derivative c. Characteristic zero therefore gives
f_p(x(y))=c*y_k+g(y_without_k), since a polynomial with zero y_k
derivative is independent of y_k. Put rhs=-g/c. Then the coordinate
ring quotient K[y]/(f_p(x(y))) is isomorphic to K[y_without_k] by
substitution y_k=rhs. Under this isomorphism the full ideal becomes

    ( f_i(x(y))|_{y_k=rhs} : i!=p ).

Consequently the common zero sets are isomorphic by the explicit graph
map and inverse shear, over K and any extension field. The other
f_i may have any degree in y_k; no condition on their directional
derivatives is required. The only division is by the nonzero scalar c,
so no parameter-dependent guard or chart restriction is introduced.
Multiplying each surviving polynomial by a nonzero scalar and deleting
zeros does not alter its ideal. Iteration proves the same claim for a
finite sequence of such recorded pivots. QED.

The independent script `swarm/X34/x30/x33_affine_audit.py` imports no
producer functions. For each saved step it verifies v_k=1, the chain
rule after the shear, the pivot derivative and literal identity
f_p=c*(y_k-rhs), exact substitution into every other polynomial, and
final equations up to rational associates. It also verifies that every
omitted coordinate is absent and that fixed-jet and W metadata agree.

Both applications passed on 2026-11-16:

| Artifact | Exact pivot steps | Final equations | Final variables | W |
|---|---:|---:|---:|---:|
| `runs/x33_a0_pivot.json` | 1 | 18 | 7 | 216 |
| `runs/x33_a42_pivot.json` | 3 | 21 | 9 | -120 |

The source models fix all k3_j to zero except k3_6=a, at X24's generic
second jet, with a=0 or 42. They represent X33's specified stage-ten
slices, and W is already a nonzero constant in both. This lemma proves
only the soundness/equivalence of the new reduction. It does not assert
that either final ideal is (1), and it does not establish a field.
The source model's finite-jet interpretation relies on the accepted
M19/X24/X33 compatibility construction, as scoped in
`x33_generation_audit.md`.

Saved exact replay records:
`x30/runs/x33_a0_pivot_affine_audit.{json,txt}` and
`x30/runs/x33_a42_pivot_affine_audit.{json,txt}`. Replay with
`swarm/sw run X34 swarm/X34/x30/x33_affine_audit.py MODEL`.
