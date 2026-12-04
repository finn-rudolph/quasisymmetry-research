# Unrestricted magnetic data at generic angular and axis parameters

Written proof with exact finite-field rank minors. For a Zariski-open dense set of parameters (ell,b,g,L,w), the non-Killing angular ED equations have **no complex solution even through flux degree ten**. Here ell,b,g describe the entire definite axis Hessian, L=lambda/d is the scaled exponent, u=1 is the normalized diagonal strain, and w is its off-diagonal component. All Cauchy and profile data are free. A separate minor proves the same exclusion on a dense open set of (ell,b,g,w) on the whole rotational Jordan sector L=0. These are characteristic-zero generic statements, with complex exponents and strain ratios allowed where the complexified recurrence has full pivots. They give at most finitely many possible axis strain directions for a generic Hessian and specified generic exponent, and for a generic Hessian in the rotational Jordan case. One direction u=0 is extra to the affine w chart. The exceptional algebraic locus in the joint parameters has not been excluded by this argument.

## One set of equations including zero exponent

Write normalized direction flux as dW, W₂=Q=(ell x²+2bxy+y²)/2, g=d², R=1+x, y=z. Set rho=1+gL² and M=((L+2b)w+(ell−1)u)/rho. Allow u,w to be general when rho and u²+w² are nonzero. Let A,Z be the meridional displacement amplitudes, subtracting the constant axis value from the vertical amplitude. Use T=W_x(A_y+Z_x)−2W_y A_x, U=2W_x Z_y−W_y(A_y+Z_x), N=W_y²A_x−W_xW_y(A_y+Z_x)+W_x² Z_y. From X79 inverse/axis.md (2), after eliminating the angular twist, the equations are

    A_x=rho A/R−gL T+gR N_x,
    A_y=gL(LZ+M)/R−gL U+gR N_y,
    Z_y=−A_x−gN,
    0=T_y−U_x+rho U/R−gL N_y+L Z_x/R−(2+gL²)(LZ+M)/R².

The initial values are A=u/rho, Z=0, and the first derivatives are A_x=u, A_y=gLM, Z_x=2w−gLM, Z_y=−u. At nonzero L the unsubtracted vertical axis value is M/L. This form extends without a pole to L=0. There the first two equations integrate to A=R(u+gN) and the last is the twist curl for sources alpha=−u, beta/d=M. In particular u≠0 covers every rotational Jordan source, including its vertical translation component. The normalized GS equation is the one in X79 modes/tilted_shear.md.

At flux degree m, integrate the two derivatives of A and the divergence as in inverse/axis.md, leaving only the pure x^(m−1) coefficient of Z. Add the zero-Cauchy Poisson term for GS, both harmonics and the one profile coefficient. Row-reduce the four fresh columns in the twist equation. The columns only depend on the axis parameters. On the generic chart the two free parameters at m=3 are H=[x²]Z and pressure V=V_0. At m=4 choose S=S_1 free. Above m=4 all fresh data are uniquely determined, and the numbers of residuals at m=6,7,8,9,10 are 1,2,3,4,5. The row choices can be made uniformly over a rational function field by using the nonzero witness pivots. In the untilted rotational chart the degree-four free coordinate is instead K=[x³]Z. real_exponent.py implements the recurrence and checks GS, divergence, the integrated derivatives and every retained twist coefficient.

## The double point at projective infinity

The weights of (H,V,S) are (1,1,2). Introduce epsilon, set x=epsilon X, y=epsilon Y, W=epsilon² F, and take the leading equations while scaling each free parameter by the inverse power of epsilon for its weight. In a finite truncation this is algebraic homogenization. In particular the weight of a flux coefficient of degree m is at most m−2. The weight of a new profile at that degree is at most m−2; this follows from GS, where the leading rescaled profiles are functions S_hat(F) and 2X V_hat(F). In the three displacement equations T has a gradient of W and N two of them. Consequently A starts with the fixed affine jet and every coefficient of A at degree l≥2 has weight at most l−2. The same bound applies to all non-pure-x terms of Z at l≥2. Only its free pure-x coefficients can have weight l−1. These bounds follow inductively since the four fresh columns have no dependence on the free magnetic data. They bound each obstruction at m by m−2.

At epsilon=0 let z(X) denote the non-affine leading vertical displacement after the overall factor epsilon is removed, and D=u(∂XX−∂YY)+2w∂XY. The two coupled leading equations are exactly

    ΔF+S_hat(F)+2X V_hat(F)=0,
    2D(F−Q)+2z' F_XY+z'' F_Y+Lz'=0.

Indeed the last equation is the leading part of the displayed twist curl with the constant axis equation subtracted. The other displacement derivatives have already fixed the leading affine terms. The point (H,V,S)=(0,1,0) occurs in the weighted hyperplane at infinity for every axis: take z=0, F=Q+C with C cubic, ΔC=−2X, DC=0, S_hat=−ell−1 and V_hat=1.

There is a universal **first-order tangent in that hyperplane**. Put dq=DQ, a=4C_XXY=4uw/(u²+w²). Use the perturbations delta z=dq X², delta S_hat(F)=a F, delta V_hat=0. They require

    D delta F=−dq [2X F_XY+F_Y+LX],          Δ delta F=−a F.

The compatibility identity follows by applying Δ to the first equation and D to the second. It is precisely −4dq C_XXY=−a DQ. Commutation suffices: on homogeneous polynomials of degree m≥3, the two relatively prime quadratic operators Δ and D have zero joint kernel, and the map to their two images has cokernel exactly the one mixed-derivative compatibility. Indeed in dual polynomial coordinates the syzygies of the two symbols are all multiples of their Koszul relation. Thus a real perturbation exists at real nondegenerate parameters; its degrees are three, four and five. If a=dq=0, take delta z=X² and delta S_hat=0. In the (H,V,S) coordinates this tangent is (dq,0,a); in the (H,V,K) coordinates it is (dq,0,0) since delta z has no cubic term. Use a chart where the indicated tangent is nonzero.

## Two missing ranks force a rational-function unit

Homogenize the free-variable rows and their monomial multiples to weighted degree nine. The 125 affine monomials of weight ≤9 are the columns. The necessary rows through flux degree ten give 160 multiples when each row has its universal bound m−2. The point and its tangent just constructed give **two independent linear functionals killing every row** and also the augmented constant target, whose homogenization is epsilon^9. This proves an upper bound 123 on the augmented rank over the rational function field of the complete geometry, angle and strain chart. It also holds on each subfamily where the same two functionals and pivots are available.

At a witness with denominators prime to 40009, a finite-field rank 123 for the original matrix is a nonzero rational minor, both at that geometry and generically. The target lies in its row space over the rational function field. After dehomogenizing, a combination of the necessary equations is one. This proves the generic characteristic-zero statements and also exclusion of every lower magnetic input at each successful rational witness. It addresses the escape of lower parameters to infinity which an affine finite-field unit on a slice could not by itself rule out. generic_ed.txt records the ranks. exp_tangent.txt and rot_tangent.txt also verify the pressure-boundary point and its first tangent directly over Q at the full-strain and rotational samples.

Reproduce from the repository root with SW_MEM_GB=2 swarm/sw run X81 swarm/X81/generic_ed.py. The calculation is exact and internally checked. A failed rank threshold for a chart is recorded in the output and gives no exclusion on that chart.
