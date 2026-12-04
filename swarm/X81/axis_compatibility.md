# Two strain amplitudes suffice in every angular sector

Evidence level: written and exact symbol calculation, internally checked. This treats the strict and Jordan sectors together without divisions by lambda, including at the magnetic axis.

The strain of a first Jordan representative is a pure eigenstrain, since its source is Killing. Conversely a compatible symmetric tensor of angular weight lambda has a local displacement on a simply connected Euclidean patch. This is the Saint–Venant theorem: curl curl S=0 integrates the compatible derivatives of the skew gradient and then the displacement gradient by the Poincaré lemma twice. The Lie derivative of the displacement minus lambda times the displacement has zero strain, hence is Killing. Correction by an affine Killing field removes the nonresonant part of its source. Only necessity of compatibility is needed for the exclusions below.

Take unit major radius, let d=s_zz at the axis and scale W=s/d, with W_zz=1. Put g=d², l=lambda/d, q=W_x, t=W_y, R=1+x, y=z. Use the following strain amplitudes in the orthonormal frame (R,phi,z):

    S_RR=u,    S_Rz=w,    S_zz=v=[-(1+g t²)u+2gqt w]/(1+g q²),
    S_Rphi=d X=d(-t u+q w),      S_zphi=d Z=d(-t w+q v),
    S_phiphi=Y=-u-v.

They solve trace S=0 and S (dt,1,-dq)^T=0 identically. Omit the common exp(lambda phi). Let H=curl curl S, H_ij=eps_ikl eps_jmn ∇k∇m S_ln with Euclidean covariant derivatives. Using the rotating orthonormal frame, a phi derivative has numerator T S=lambda S+[J,S], J rotating e_R to e_phi and e_phi to -e_R. The second derivatives are H_Rphi(S)=(T S_R)/R-(T S)/R², H_zphi(S)=(T S_z)/R and H_phiphi(S)=(T² S)/R²+S_R/R, with ordinary meridional derivatives. In these expressions H_ij(S) denotes a Hessian of the tensor. The six entries of its contracted compatibility tensor are

    H_zz =Y_xx+(-u_x+2Y_x-2g l X_x)/R+g(l²u-2lX)/R²,
    H_Rz =-Y_xy+[g l(Z_x+X_y)+u_y-Y_y]/R+g(lZ-l²w)/R²,
    H_RR =Y_yy+(v_x-2w_y-2g l Z_y)/R+g l²v/R²,
    H_Rphi/d=Z_xy-X_yy+(-l v_x+l w_y-Z_y)/R+l v/R²,
    H_phiz/d=-Z_xx+X_xy+(l w_x-Z_x-l u_y+2X_y)/R-(l w-Z)/R²,
    H_phiphi=v_xx-2w_xy+u_yy.

strain_check.py checks these formulas symbolically on the strain of an arbitrary cylindrical angular displacement. It also checks the inverse recurrence on the positive finite-shear example of X79.

At any critical axis with d≠0, given u,w below homogeneous degree j≥1, the degree j-1 contributions of the unknown u_j,w_j to the first three rows are -∂x u_j, ∂y u_j and -∂x u_j-2∂y w_j. Indeed Y=O(2)(u,w), X,Z=O(1)(u,w). Integrate u_j using the second row and the radial slice of the first. Then the third gives w_j up to h x^j. In H_Rphi/d the change due to this remaining term, at x^(j-1)y^0, is -j h. Its only such contribution is from Z_xy=-∂xy(t h x^j)+higher, since t_y(0)=1. Consequently this last coefficient determines h for every j≥1, independently of the Hessian tilt or lambda. Only for the meridional H_phiphi row is the fresh order j-2. All unused coefficients must vanish. Conversely if all residuals vanish this constructs a compatible formal eigenstrain. In particular a nonzero eigenstrain has (u(0),w(0))≠(0,0). This is a two-scalar reconstruction including the Killing exponents; it neither divides by an angular spectral factor nor needs displacement values and a separately chosen Jordan source.

For the coupled problem at an elliptic magnetic axis, straight_continuation.md completes the domain of the finite-data argument of X79/inverse/axis.md: in every class-T case the candidate profiles and flux are fixed above flux degree seven by finitely many lower data, if consistent. One can also see the higher coefficient mechanism here: the fresh W_(j+2) enters the one-phi compatibility rows through the second derivatives of X,Z, with the constant axis amplitudes. The displayed order-eight moving-centre test in sectors.md and this finite-data recursion answer different order questions; a uniform final inverse-consistency degree for all class-T parameters has not been computed here.

## Every straight-isotropic member is regular

The Goursat solution and continuation across its axis are proved in straight_continuation.md. Its normalized W is even in y and vanishes on x±iy=0. At each degree N its Poisson right side is known when the next profile coefficient is supplied. A zero-radial-Cauchy particular solution is corrected by a multiple of Re(x+iy)^N, which takes the nonzero value 2^(N-1) at (1,i). This determines the homogeneous term uniquely. The normalized profiles are S,V defined by

    ΔW=q/R-S(W)[1+g(q²+t²)]-V(W)[R²-1-g(q²+t²)].

The fresh coefficient is v0,s1,v1,s2,... in degrees 3,4,5,6,..., with S(0)=-2 and v0≠0. axis_strain.py implements this Poisson recurrence and the six compatibility rows above, in exact polynomial arithmetic. straight_sectors.py substitutes the following projective charts:

* If u(0)≠0, scale it to one and put t0=w(0). For l≠0 use L=l² and h=l t0. The first residual gives L=h(v0-1/2)-v0-1/2. All rows have parity in l,t0, so removing powers of the unit l leaves polynomials. For l=0 the first residual gives v0=-1/2. In both charts the next profiles can be eliminated with nonzero numerical pivots: for j=2 the y slot of H_Rphi/d has s1 coefficient -1/2; at j=3 subtract l times its y² slot from the axial slice of H_phiz/d to obtain coefficient -2 for v1. At j=4 the y³ slot of H_Rphi/d has s2 coefficient -2/3 and at j=5 the y⁴ slot of H_phiz/d has v2 coefficient 1/8. The residual ideals through j=5 contain 1 over Q in both charts.
* If u(0)=0 normalize w(0)=1. For l≠0 the first residual gives v0=1/2. Leave s1 free. Numerical pivots in the remaining fresh coefficients are found directly by differentiating the residuals. Through j=5 their characteristic-zero ideal contains l, impossible in this chart.
* For u(0)=l=0 a Jordan source has form alpha ∂phi+beta ∂z. The toroidal strain equation at zero angle gives a+alpha R=R (s_z,-s_x) S_mer (s_z,-s_x)^T, so u(0)=a_x(0)=-alpha. Hence alpha=0. The mixed derivative condition for b/R is the curl of ((q_phys(a_y+c_x)-2t_phys a_x)/R, (-t_phys(a_y+c_x)+2q_phys c_y)/R-beta/R²). At a round axis its constant term is -2beta: the terms involving the mixed Hessian and the Hessian difference vanish. Thus beta=0. The remaining strict shear admits the separate three-variable unit certificate below.

For the strict shear normalize a=c=b=0 and c_x=1 at the axis. The displacement recursion (X79/axis/design.md) gives a_m and c_m up to h_m x^m. Its twist curl of degree m-1 has fresh columns 2∂xy W_(m+1) and m(m-1)h_m x^(m-2)y in the normalized variables. Restricting W to the zero-data Poisson solution as above leaves only one fresh profile coefficient (and the shear integration constant). At m=2,3 keep v0,s1 free and solve the y slot for h_m. At 4≤m≤11 the y³ slot has nonzero numerical coefficient on the fresh profile, checked exactly before division, and the y slot fixes h_m. This leaves twelve polynomial conditions in g,v0,s1 through flux degree 12. At weighted degree 12 with weights (1,1,2), 292 monomial multiples on 248 monomials have 1 in their rational span. The verifier selects a modular submatrix and solves over Q. It then multiplies the actual rational multipliers by the original coefficient rows and checks every monomial coefficient against 1. No genericity or real-root qualification is required.

Thus every nonzero eigenstrain chart is excluded. The angular-orbit reduction, continuation, and the class-T regularity equivalence imply regularity of every straight-isotropic member, with both profile functions arbitrary. The computer-assisted pieces apply at the circular axis; extension from ordinary centres is still needed to use them.

Reproduction (each with SW_MEM_GB=2 before swarm/sw run X81):

    swarm/X81/strain_check.py
    swarm/X81/straight_sectors.py u+ 5 --basis
    swarm/X81/straight_sectors.py u0 5 --basis
    swarm/X81/straight_sectors.py w+ 5 --basis
    swarm/X81/straight_unit.py

The matching logs are strain_check.txt, straight_uplus.txt, straight_uzero.txt, straight_wplus.txt and straight_unit.txt. The direct unguarded rational standard basis of the last chart hit a 40-second limit (straight_wzero.txt); the verified degree-12 linear identity supplies its replacement.
