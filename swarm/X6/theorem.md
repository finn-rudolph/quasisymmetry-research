# X6: the saturated top-block image

Status: Sections 1–3 are proved, using exact polynomial identities with every normalized direction-field 2-jet coefficient symbolic. The intersection with the lower obstruction image and weak G1 are still under investigation. No global rigidity theorem is claimed.

## 1. A small polynomial matrix equivalent to the top block

Use M11's Cartesian form of V(B), at N=6. Normalize B=(B_x,B_y,1) near 0 and B(0)=e_z. This loses no information because V(fB)=V(B). In a fixed orthonormal transverse frame write

    B^1=(p x+q y+a z, r x+t y+b z,0),
    B^2=(sum c_j m_j, sum d_j m_j,0),
    (m_0,...,m_5)=(x^2,xy,y^2,xz,yz,z^2).

All 18 coefficients are independent. Put u=p-t, v=q+r, s2=u^2+v^2. Curvature zero is a=b=0; transverse shear zero is u=v=0.

Let L0, K be M11 Lemma 1. For a homogeneous vector k of degree N in ker L0, use the basis

    k=(-z f_x+chi_y,-z f_y-chi_x,f),
    chi=x^j y^(N+1-j), j=0,...,N+1; f=Re/Im (x+iy)^N.

There are N+4 vectors. Let E(k,B)=(Dk+Dk^T)B and R(k)=K(E(k,B^1),0). Direct differentiation gives

    R(k)=(a partial_y-b partial_x) Delta chi-2 Hess(f):M,
    M=[[p,q],[r,t]],

which is independent of z. Define the polynomial pseudo-lift

    w=(-integral_0^z E_0(k,B^1) dz,-integral_0^z E_1(k,B^1) dz,0),
    f1=Delta^{-1}([partial_z div w]_(z=0)),
    ell(k)=w+(-z partial_x f1,-z partial_y f1,f1).

Here Delta^{-1} is any fixed right inverse on binary homogeneous polynomials; the certificate uses sum_j (-1)^j integral_x^(2j+2) partial_y^(2j). Then

    E(ell(k),e_z)=-E(k,B^1),  div ell(k)=-z^2 R(k)/2.

Thus, when R(k)=0, all degree-(N+1) lifts are ell(k)+k1 with k1 in ker L0 at degree N+1. The remaining compatibility is

    H(k)+R(k1)=0, H(k)=K(E(ell(k),B^1)+E(k,B^2),0).

The map T:(k,k1)->(R(k),H(k)+R(k1)) is therefore kernel-equivalent to M11's top block. At N=6 it is 26 x 21: the upper block is binary degree 4 (5 rows), the lower block ternary degree 5 (21 rows). The frozen degree-8 freedom in the unreduced A8 adds exactly 12 kernel dimensions. The pseudo-lift and equivalence use row/column changes analytic in B's 2-jet, with constant invertible frozen pivots.

The lower polynomial H has z-degree at most 2. Its z^0 coefficients occupy 6 rows; its z^1 and z^2 coefficients occupy respectively 5 and 4 rows, ordered by increasing x-degree. Write R (5 x 10), H1 (5 x 10), H2 (4 x 10) for the degree-6 input k. The degree-7 input k1 enters only the six z^0 rows.

`reduced_top.py` checks all identities over Q in all 18 symbols. `check_reduced.py` independently compares kernel dimensions with the unreduced M8 A8 top block over finite fields; those sample comparisons are cross-checks, not the proof.

## 2. Polynomial graph identity across curvature zero

**Lemma X6.1.** Wherever s2!=0, the image of T is contained in an analytic rank-16 vector bundle Ehat. On the dense generic rank-16 locus it equals Ehat. This bundle extends across a=b=0, and no hypothesis on B^2 or the accident scalar is needed.

Proof. The six lower z^0 rows are included freely in Ehat. In the other active rows, write an output as (rho,eta,zeta) of dimensions 5,5,4. An exact identity is

    H2=F_R R+F_H H1,

where all entries of F_R,F_H have denominator a nonzero rational constant times s2. No curvature denominator remains. Explicitly, F_H has first two rows

    1/s2 [-a v, (a u+b v)/4, -(a v+b u)/6, (a u+b v)/4, -b u],
    1/s2 [-3a u, 3(-a v+b u)/4, -(a u-b v)/2, 3(-a v+b u)/4, 3b v],

and rows 3,4 are minus 3 times row 1 and minus one third of row 2. The following finite algebraic definition specifies F_R unambiguously and supplies a reproducible symbolic proof, rather than a sampled formula. For each binary degree-4 monomial g=x^j y^(4-j), set

    h=sum_(l=0)^j b^l/a^(l+1) integral_y^(l+1) partial_x^l g,
    chi=Delta^{-1} h,

and let I_R be the 10 x 5 matrix of these chi-modes (f=0). Then R I_R=Id and

    F_R=(H2-F_H H1) I_R.

Although this definition starts on a!=0, expanding the explicit degree-6 polynomials proves both (i) every entry of s2 F_R is polynomial, with rational coefficients and degree at most 3, and (ii) H2-F_R R-F_H H1 is the zero polynomial matrix. `saturate_top.py` performs these two exact algebraic checks in ALL 18 background symbols, and compares the a-aligned result with an independent symbolic 10 x 10 inverse (`graph_top.py aligned`). It uses no floating point or modular identity inference. Thus the identity extends to a=0 by polynomial continuity.

Define Ehat by the six free z^0 rows and the graph zeta=F_R rho+F_H eta, with all inactive rows zero. Its dimension is 6+10=16, analytically everywhere s2!=0, and it contains im T. M11's top-block rank formula (or any nonzero generic 16-minor of T) gives equality on a dense open subset. This proves the assertion. QED

## 3. Polynomial annihilator across shear zero

**Lemma X6.2.** Wherever (a,b)!=0, the same generic image extends as an analytic rank-16 bundle, including u=v=0 and including the accident locus.

Proof. Rotate the transverse frame smoothly near the point so b=0 and a!=0. Form the polynomial four-row annihilator

    C=[-s2 F_R | -s2 F_H | s2 I_4].

Using row labels C0,...,C3, define

    D0=(C2+3 C0)/s2,
    D1=(C3+C1/3)/s2,
    D2=(v C0+u C1/3)/s2,
    D3=(-u C0+v C1/3)/s2.

All entries simplify to polynomials, even at s2=0. Exact expansion gives D [R;H1;H2]=0. The determinant in columns (zeta_2,zeta_3,eta_0,eta_1) is a^2/4, identically. Consequently D has rank 4 everywhere a!=0, including u=v=0. Set Ehat to have free lower z^0 coefficients and (rho,eta,zeta) in ker D. Its rank is 6+(14-4)=16. It contains im T and agrees with the preceding Ehat on the dense overlap s2!=0, by dimension. `shear_saturation.py` proves all divisibilities, the annihilation identity and the displayed minor with all remaining coefficients symbolic. QED

**Corollary X6.3 (curve-independent containing space).** At any normalized real direction-field 2-jet where curvature and shear do not BOTH vanish, let Q be the unreduced top block, Q0 its value, and Ehat_Q the bundle obtained by undoing the analytic frozen row reductions above. Then every curve-limit image of the Schur complement is contained in the single space

    E=Ehat_Q(0)/im Q0  in coker Q0.

For curves of generic top rank the limit is exactly E. At a generic curvature-zero point dim E=6; at a generic shear-zero point dim E=2. Curves contained in a lower-rank locus can have smaller limit image; equality for literally every curve (including constant curves) is not asserted or needed.

Proof. The top block can be reduced by invertible analytic row/column operations to constant frozen pivots plus T and zero blocks. Lemmas X6.1–2 give a constant-rank analytic bundle containing its image; undo these operations. In bases adapted to Q0, eliminate Q11. This maps Ehat_Q analytically to a rank-(rank Ehat_Q-rank Q0) bundle in the fixed cokernel, containing im G. At 0 the fibre is E as stated. Limits of subspaces contained in this continuous bundle remain in its fibre. Generic-rank curves attain its full dimension, hence equality. The dimension differences 6 and 2 follow from the critical/shear top ranks; deeper intersections may have larger E. QED

This proves the curve-containment part of M11's proposed criterion for both separate degeneracies, including curves within or tangent to the accident locus. It does NOT prove E cap im O=0 or exclude simultaneous curvature and shear zero.
