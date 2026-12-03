# Two prolongations of the strain symbol and finite-type equivalence

Evidence level: written characteristic-zero argument, internally checked, awaiting referee.

Let B be any nonvanishing real analytic vector field in Euclidean three-space. Let
V_n be the degree-n jets of v satisfying div v=0 and (Dv+Dv^T)B=0 through degree n−1.
The calculation here uses ordinary Cartesian coordinates, independently of the equilibrium equations.
At the point under consideration choose a Cartesian longitudinal coordinate s parallel to B(0)
and two transverse coordinates X=(x,y). Write B/B_s=(t,1). At the centre t=0. Set

    k=t_s,   M=D_X t,   c=t_ss/2

at the centre. Assume k is nonzero. Choose the x-coordinate in the direction of k, so k=(κ,0),
κ>0, and write e2=(0,1). In these coordinates the other two conditions are

    M11−M22 or M12+M21 is nonzero,
    Γ = e2·(2c + (M+M^T) k) ≠ 0.                                   (1)

These are open conditions. Orientation changes of the transverse basis preserve the nonvanishing.
The first condition says that the symmetric transverse derivative of the magnetic direction has
nonzero trace-free part. The choice of scale of B does not matter.

**Proposition.** Under these conditions, for every m≥4 a homogeneous initial term v_m of a strain
jet with all lower terms zero that extends through degree m+2 is zero. At degree m≥2 the symbol
has dimension m+4. For m≥2 the subspace extending at least one further degree has dimension five.
As a consequence, for every n≥6,

    dim V_n = n+9 + dim (image of V_n in jets of degree 3).          (2)

## First prolongation

Let v=(W,h), with W a two-component column. For a column U set S(U)=D_X U + (D_X U)^T and put Δ=Δ_X.
Write contractions of matrices as E:F=Σ E_ij F_ij, with (D U)_ij=∂_j U_i.
The strain equations and divergence read exactly

    W_s=−∇h−S(W)t,    h_s=t^T(D W)t,    div_X W+h_s=0.             (3)

For a nonzero initial homogeneous term of degree m≥2 these equations integrate to

    h_m=H(X),   W_m=U(X)−s∇H,   ΔH=0,   div U=0.

Thus H is a two-dimensional harmonic choice, and U=J∇f for a homogeneous f of degree m+1
with J(u,v)=(v,−u), giving m+2 choices. Expand t to its second degree as t=t_1+t_2+... with

    t_1=P+k s,   P=M X,    t_2=T(X)+s N X+c s².

Put L=Hess H and E=S(U). At the next degree h_(m+1)=H1(X). Integrating (3) gives

    W_(m+1) = U1 − s(∇H1 + E P) + s²(L P−E k/2) + (2/3)s³ L k.   (4)

The divergence equation at this stage is div W_(m+1)=0. Its coefficients say
div U1=0, ΔH1=−div(E P), and

    k·ΔU = 2 M:L.                                                    (5)

The cubic coefficient vanishes by harmonicity. Thus (5) suffices for extension by one degree:
the homogeneous two-dimensional Poisson problem for H1 is onto. On the stream f, the map
k·ΔJ∇f=κ∂yΔf surjects onto all homogeneous polynomials of degree m−2. Consequently the
first extension has m−1 independent homogeneous obstructions and leaves five directions.

## Second prolongation

In degree m+1 the third equation of (3), differentiated in s after substituting the first two, gives

    −Δ h_(m+2) − div[S(W_(m+1)) t_1 + S(W_m) t_2]
            + ∂s[t_1^T (D W_m)t_1]=0,                              (6)
    ∂s h_(m+2)=t_1^T(D W_m)t_1.

In the following coefficient extractions the undetermined U1,H1 enter only by the equations already given.
The coefficient of s³ in (6) is

    −(2/3) (k·∇)(M:L).                                               (7)

Indeed its first term is −Δ(k^T(D U)k−2k^T L P)/3. In the div term,
div[S((2/3)Lk)P]=(4/3)(k·∇)(M:L), cancelling the term from Δ(k^T L P).
The remaining div[S(LP−E k/2)k] vanishes: its argument LP−E k/2 has zero divergence by
(5), while k·Δ(LP−E k/2)=2(k·∇)(M:L)−(k·∇)(k·ΔU)=0. The t_2 term
contributes div(2Lc)=0 and the final differentiated term has degree at most two in s.
The result is −(k·∇)(k·ΔU)/3, which is (7).

Use complexification for evaluating real linear maps. Write ζ=x+i y, ℓ=(1,i).
The two choices for H are ζ^m and its conjugate. On the first, (7) is a nonzero
integer factor times κ (ℓ^T M ℓ) ζ^(m−3). The conjugate gives the conjugate polynomial.
Here ℓ^T M ℓ = M11−M22+i(M12+M21). For real data satisfying (1), and m≥4, the two
polynomials are independent. Hence H=0. Equations (5) and div U=0 now restrict U to
the complex span of

    U=ℓ ζ^m,     conjugate,      U=e2 x^m.                           (8)

Indeed each lies in the kernel and they are independent. The stream operator κ∂yΔ has
a three-dimensional kernel by surjectivity. This exhausts the possibilities.

For H=0 the coefficient of s² in (6) becomes

    −(1/2)Δ(k·E P) + div[S(E k/2) P + S(∇H1+E P)k − E c].         (9)

Here ΔH1=−div(E P), div(E k)=k·ΔU=0 and div U=0. Expanding products reduces (9) to

    D(E k) : (3M+M^T)/2 − ((k·∇) E) : M − (M k+c)·ΔU.              (10)

For example div(E P)=P·ΔU+E:M and (ΔE)k=(k·∇)ΔU.
These identities cancel the terms containing P times a third derivative of U in (9).
The degree-two coefficient of t_2 that remains is c; (10) is independent of T,N.

Substituting the three fields in (8) into (10) gives, respectively,

    2m(m−1) κ (ℓ^T M ℓ) ζ^(m−2),     its conjugate,
    −m(m−1) Γ x^(m−2)/2.

For m≥4 the powers of the three distinct linear forms ζ, conjugate ζ, and x are linearly
independent in degree m−2. For instance compare their coefficients at y-degrees 0,1,2.
Equation (1) therefore forces U=0. This completes the two-prolongation calculation.

For (2), a jet mapping to zero at degree three cannot have its first nonzero term in degrees
4 through n−2. The remaining initial terms of degrees n−1 and n provide five once-prolongable
directions and n+4 pure symbols. Every one-step-solvable direction by construction has a
degree-n lift. Thus the kernel of the indicated projection has dimension n+9.

## From finite rank to analytic germs

On an open neighbourhood with (1) and k≠0, consistency of the order-six equations
determines each fourth derivative of v linearly from its 3-jet. The coefficient maps for
the homogeneous unknowns of degrees four through six have constant kernel dimension 15
by (2), and their kernel has zero degree-four component. Choose a nonvanishing maximal
minor on a smaller neighbourhood to recover degree four by analytic linear functions
of the 3-jet whenever consistent. Passing to derivative coordinates gives a linear
system ∂_i Y = A_i(x)Y for the 3-jet Y of every solution, with analytic matrix coefficients.
A formal solution converges: along segments from the centre, solve
dY(τx)/dτ = Σ_i x_i A_i(τx)Y(τx) with its given initial value. The ODE has an analytic
solution in x,τ near {x=0,0≤τ≤1} by power series or successive approximation. Its Taylor
coefficients agree with the formal solution by uniqueness degree by degree. Thus the
analytic reconstruction recovers the full formal v and it satisfies the strain equations.

The projected spaces in (2) decrease with n in a fixed finite-dimensional space, so they
eventually stabilize. Their intersection is the image of the formal solution space:
given a stable 3-jet, choose a lift at every n. Any two lifts at levels ≥j+2 have identical
j-jets for j≥4 because a difference with zero 3-jet cannot start in degrees 4 through j.
These compatible j-jets define a formal solution. Conversely every formal solution
lies in each projected space. The projection is injective on such solutions.

In particular, if d is the dimension of the analytic solution germ space, then
dim V_n = n+9+d for every sufficiently large n at this centre. At a symmetric
equilibrium with the X18 guards, the finite lifting formula of axis/reduction.md gives

    dim ker J_L = 5L+13+(d−6)       for all sufficiently large L.    (11)

The six affine Killing fields are independent in three-jets. A regular stage therefore
exists at this centre precisely when every formal or analytic germ there is Killing.
For the implication from any one regular stage use X25 Theorem P, or at L≥7 use (2);
X18 already excludes stages below nine. Equation (11) does not give a uniform stage bound.

## Application near elliptic circular axes

At the axis choose longitudinal s in the toroidal direction, transverse X=(δR,δz)
in fixed Cartesian unit vectors e_R,e_z at the centre, and let ρ denote the major radius.
With this orientation (before choosing k along the positive x-axis) one has

    k=(−1/ρ,0),  M=(1/I0)[[b,d], [−a,−b]],  (t_ss)_2=M21/ρ.

Indeed the cylindrical radius at Cartesian coordinates (ρ+x,s,y) is
sqrt((ρ+x)²+s²) and its change at x=0 is s²/(2ρ)+O(s⁴). At the axis the vertical
field vanishes, so in t its component through order s² comes just from the radial
derivative of that component divided by B_s(0). Thus in this orientation the
second component of 2c+(M+M^T)k is −M12/ρ=−d/(ρ I0)≠0.
Nonzero curvature and Γ persist on an open axis neighbourhood. For a non-round Hessian
the transverse shear already satisfies (1) on the axis. For every member of T, including
round axes, the shear is nonzero on a dense open subset next to the axis by
round/shear_free.md. The scalar equations defining zero shear are analytic, and the
X26 guards (H) hold on a dense open subset of every sufficiently small axis neighbourhood.
Intersect these open dense subsets. Their points satisfy the hypotheses of (11).

Consequently within T, failure of X18's regularity at every centre and stage is
equivalent to existence of an actual analytic non-Killing strain germ at an ordinary
centre of this intersection. In fact every centre of the intersection then has such
a germ. One non-Killing germ anywhere in the connected regular tube suffices in the
other direction by X25 Theorem P. If the axis is non-round, (2) and its stabilization
also apply on the axis itself: absence of a non-Killing axis germ makes the axis rank
regular at high stage, hence gives guarded regular points arbitrarily close by the
vertical-ray argument. These statements establish a finite-type reduction of E_all.
The dimension d itself has not been universally evaluated.
