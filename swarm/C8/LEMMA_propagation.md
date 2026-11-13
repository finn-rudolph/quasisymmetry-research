# Propagation lemma: from "symmetric jet at every point" to one symmetry, without analyticity

Purpose: local rigidity results (P1 Theorem A, the jet computations of `reports/quasisymmetry.tex`) give, at
each point, a Killing field leaving the solution invariant near that point or to infinite order at that point.
For analytic solutions one Killing field then works everywhere. This note says what remains true for C^inf
solutions, and where a smooth non-analytic solution can change its symmetry.

## Statement

Let B be a C^inf vector field on a connected open set W of R^3 (no equation is needed). For y in W let

    s_y = { xi in e(3) :  all derivatives of L_xi B vanish at y }     (symmetry algebra of the jet at y),

a linear subspace of the 6-dimensional space e(3) of Killing fields.

1. y -> dim s_y is upper semicontinuous. If dim s_y = d for all y in W, then s_y = s_0 does not depend on y,
   and L_xi B = 0 on W for every xi in s_0.
2. In general, let W_0 be the open dense set where dim s_y is locally constant. On each connected component of
   W_0 the field has a fixed symmetry algebra. The algebra can change only across the closed nowhere dense set
   Z = W \ W_0, and at every point of Z the jet of B is invariant under strictly more Killing fields than on at
   least one adjacent component.

In particular: if the jet of B at every point of W is invariant under some Killing field and at no point under
two independent ones, then a single Killing field xi_0 satisfies L_{xi_0} B = 0 on W.

## Proof

For fixed xi in e(3), multi-index alpha and component i put  l_{alpha,i}(y)(xi) = d^alpha (L_xi B)_i (y); it is
linear in xi and smooth in y, and  d_k [ l_{alpha,i}(y)(xi) ] = l_{alpha+e_k,i}(y)(xi).  s_y is the common kernel
of the countable family { l_{alpha,i}(y) }, so its codimension is the rank of the family; rank is lower
semicontinuous, which gives the semicontinuity of dim s_y.

Let dim s_y = d near y_0. Choose 6-d functionals of the family that are independent at y_0; they stay
independent near y_0, their common kernel has dimension d and contains s_y, hence equals s_y. So s_y is a
smooth field of d-planes in e(3) near y_0 and has smooth local frames xi^1_y, ..., xi^d_y. For each frame
element and each (alpha, i):  l_{alpha,i}(y)(xi^j_y) = 0 identically in y. Differentiating in y_k:

    l_{alpha+e_k,i}(y)(xi^j_y) + l_{alpha,i}(y)(d_k xi^j_y) = 0.

The first term vanishes because xi^j_y lies in s_y. Hence d_k xi^j_y lies in s_y for all k, j: the derivative of
the plane field vanishes in the Grassmannian, so s_y is locally constant, hence constant on connected sets
where d is constant. For xi in s_0 the 0-jet condition gives L_xi B = 0 at every point. This proves 1, and 2
follows by applying 1 on the components of W_0 (at a point z of Z the dimension is, by semicontinuity, at
least the limsup of the neighbouring values and is not locally constant, so it exceeds the value on some
adjacent component; by continuity of the jets, s_z contains the limits of the algebras of the adjacent
components). QED

## Consequences for the quasisymmetry problem

(i) Combined with a local rigidity theorem ("every C^inf quasisymmetric equilibrium is Killing-symmetric near
each point of an open dense set"), a smooth solution is piecewise Killing-symmetric, and the symmetry can
change only across points whose jets are invariant under a Lie algebra g of dimension >= 2. Flat contact with a
symmetric solution along a surface where the jet is singly symmetric gives nothing new: mission question 2
("agrees with a symmetric one to infinite order on a surface and leaves it beyond") is answered in the negative
whenever local rigidity holds on both sides.

(ii) Doubly symmetric jets. For a toroidal region the symmetric pieces can only be rotation-symmetric
(invariant compact tori), and two rotations about different axes generate so(3), e(2) or e(3); a
divergence-free field with such a jet is, to infinite order, a monopole field c r/|r|^3, a uniform field, or
zero. The first two cannot be tangent to a compact flux torus, and a transversal junction is excluded as well
(LEMMA_junction.md, Remark 4). So in a torus in R^3 the symmetry can change only where B vanishes to infinite
order, and for shell decompositions only across an open set with B = 0 (LEMMA_junction.md).

(iii) The periodic cylinder is different (heuristic remark, not needed above). There g = span{rotation about
the axis, translation along it} has nontrivial invariant equilibria: all screw pinches B_theta(r), B_z(r). A
helically symmetric equilibrium (pitch h, helical flux psi_h) can leave the cylindrical class only where the
2D helical Grad-Shafranov equation loses unique continuation, i.e. at the boundary of a plateau psi_h = const,
on which the field is the force-free constant-twist (Gold-Hoyle) field C xi_h/|xi_h|^2, xi_h = e_z + h r e_theta,
and which is necessarily cylindrical (B = f xi_h is an equilibrium only if f = f(r)). So a C^inf field of the form
  helical(h) core | Gold-Hoyle(h) plateau | sheared screw pinch | Gold-Hoyle(h') plateau | helical(h') exterior
would be a smooth equilibrium with B != 0 everywhere, nested surfaces, quasisymmetric in every region, and no
global continuous symmetry, provided the two free-boundary problems (helical equilibrium with a psi_h-plateau,
the analogue of the compact-support problem of torus_fb.py) have solutions; for pitch h -> infinity (translation
symmetry, plateau = uniform field) these are the smooth nonradial compactly supported planar Euler flows whose
existence is known (Enciso, Fernandez, Ruiz). It is not toroidal in R^3. It shows that "locally symmetric
everywhere" does not imply "one global symmetry" for smooth solutions unless the doubly symmetric jets are
controlled, which is exactly what (ii) does for a torus.
