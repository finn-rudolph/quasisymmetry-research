# X25: invariant strain modes at an elliptic circular magnetic axis

Evidence: **LEMMA, complete analytic/formal proof** for the axis theorem
below. The theorem concerns modes that extend to the magnetic axis.
It does not prove that an arbitrary local off-axis germ extends there.

## 1. A two- or three-dimensional invariant space at an elliptic axis

Let a real analytic axisymmetric divergence-free field on a neighborhood
of the circle `R=R0>0,z=z0` have the flux representation

    B=(psi_z e_R+I(psi)e_phi-psi_R e_z)/R,
    I(psi0)!=0,
    grad psi(R0,z0)=0,
    Hess psi(R0,z0)=[[a,b],[b,d]] definite.

The definite Hessian supplies locally nested compact toroidal flux
surfaces. No force balance is needed for the following assertion.

**Theorem 1.** The analytic rotation-invariant solution space

    V0(B)={v: [partial_phi,v]=0, div v=0, S_v B=0}

on a connected neighborhood of this magnetic axis has dimension at most
three. It always contains the two axial Euclidean Killing fields
`partial_z,partial_phi`. Modulo these two fields it has dimension at
most one, and the functional

    v -> partial_R v_z(R0,z0)

is injective on the normalized quotient. If `b=psi_Rz(R0,z0)!=0`, the
space consists exactly of the two axial Killing fields. The same
statements hold for formal meridional germs at the axis point.

**Proof.** Write `x=R-R0,y=z-z0` and

    v=A(R,z)e_R+R eta(R,z)e_phi+Z(R,z)e_z,
    q=psi_R, r=psi_z.

The full divergence and strain equations, with denominators cleared,
are

    R A_R+A+R Z_z=0,
    2r A_R+I R eta_R-q(A_z+Z_R)=0,
    r(A_z+Z_R)+I R eta_z-2q Z_z=0,
    R^2(r eta_R-q eta_z)+2 I A=0.                 (1)

At the axis q=r=0. The last equation gives A(0)=0; the middle two give
grad eta(0)=0. Subtract the axial Killing field
`Z(0) partial_z+eta(0) partial_phi`, so A,Z,eta all vanish at the base.
If A=Z=0 identically, the middle equations give grad eta=0, hence the
normalized v is zero. Otherwise let m>=1 be the least total degree of
a nonzero homogeneous term in (A,Z).

The middle two equations determine grad eta as products of q,r (order
one) with first derivatives of A,Z. Since I R is a unit,
`grad eta=O(m)`. The final equation then gives `A=O(m+1)`.
The first equation at degree m-1 consequently gives
`partial_y Z_m=0`, so `Z_m=alpha x^m` with alpha!=0.

Use q=a x+b y+O(2), r=b x+d y+O(2) in the middle two equations. Their
degree-m terms are

    (eta_R)_m=alpha m x^(m-1)(a x+b y)/(I0 R0),
    (eta_z)_m=-alpha m x^(m-1)(b x+d y)/(I0 R0).

Equality of mixed derivatives gives, for m>=2,

    (m+1)b x^(m-1)+(m-1)d x^(m-2)y=0.             (2)

Since definiteness implies d!=0, this is impossible. For m=1 the
same derivative equality gives 2b=0. Thus the only possible nonzero
normalized mode starts with `Z_1=alpha x`, and requires b=0.

If b!=0, no nonzero normalized mode exists. If b=0, two normalized
modes with equal partial_R Z(0) have a difference whose meridional
part either vanishes identically or has order m>=2, already excluded.
Their difference therefore vanishes. This proves the dimension bound
and injectivity. Analyticity identifies a field with its Taylor germ;
for formal germs the same lowest-degree argument works directly. QED.

The coordinate axes R,z are the physical cylindrical axes. A rotation
of the meridional coordinate plane is not being used to diagonalize the
Hessian: the condition b!=0 has actual geometric content. An off-axis
exceptional germ may fail to extend regularly to the axis, so Theorem 1
cannot by itself establish the local X18 rank criterion on U.

## 2. Relation to global periodic linearization

Theorem 2 and Corollary 3 of `pressure_modes.md` prove a complementary
statement: an invariant V(B) mode tangent to psi is a constant multiple
of the axial rotation when I!=0 and G=B(|B|^2)!=0 on an open patch.
The average of every globally periodic full linearized MHS witness
variation is tangent to psi, because averaging

    partial_phi(delta psi)=-delta k(psi)

annihilates the left side. Consequently no invariant non-Killing mode
is the zero angular component of an actual globally periodic full
linearization. This conclusion does not require extension across the
axis. Conversely Theorem 1 concerns V(B) itself and does not assume
the extra global lifting compatibility.

The complete Fourier equations and their single-valuedness limitations
are in `pressure_modes.md`. Nonzero angular modes and local-to-global
continuation of arbitrary V(B) germs remain outside Theorem 1.
