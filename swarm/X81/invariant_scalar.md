# Two scalar second-order equations for the full zero angular sector

Written characteristic-zero argument. This covers the unrestricted class-T axis, including a tilted ellipse, asymmetric Cauchy data and both angular Jordan sources. All coefficients below are analytic at the circular magnetic axis.

Use physical flux psi. Write q=psi_R, r=psi_z, I=I(psi), P=P(psi), and set

    X_f=(f_z ∂R−f_R ∂z)/R,     F=(I²+q²+r²)/R²,     G=X_psi F.

The area form is omega=R dR∧dz, with i_(X_f) omega=df. In class T (F,G) is a local meridional coordinate system at the axis: F_R=−2I0²/R0³, F_z=0 and G_z=−2I0² psi_zz/R0⁴ there. Shrink the patch to keep its Jacobian nonzero. Primes below differentiate physical profiles in psi.

Let alpha,beta be constants. An angular first Jordan displacement has source alpha ∂phi+beta ∂z. Write its components at phi=0 as (A,R eta,Z) and its meridional vector as xi=A∂R+Z∂z. For the strict invariant sector take both constants zero. The scalar unknown is the displaced flux u=xi(psi). Define two linear differential expressions in u and alpha,

    a[u]=2[I I' u + grad psi · grad u]/R² + 2 alpha F,
    b[u]=X_u F + alpha G + X_psi a[u].

Then the following are the entire sector equations after eliminating the displacement:

    a[u] psi_F + b[u] psi_G = u,
    Δ_*u + [(I I')'+R² P'']u = 2 alpha R² P' + 2 beta I/R².                (1)

The partial derivatives in the first equation use the (F,G) coordinates. The scalar system involves only first and second derivatives of u. Once a solution is known, the meridional displacement is exactly xi=a[u]∂F+b[u]∂G. One integration recovers its twist eta, up to the axial rotation. Axial translation corresponds to u=psi_z with zero sources. Thus an additional solution modulo this strict translation, or any solution with a nonzero source, detects an extra displacement. All statements also hold for formal series at the axis.

## Derivation and converse

The divergence and toroidal contraction at phi=0 give

    div_omega xi=−alpha,
    r² A_R−qr(A_z+Z_R)+q² Z_z=I²(A/R+alpha).

Let D=grad psi · grad. Differentiate u=Aq+Zr. The sum of the transverse planar strain (the left side just displayed) and the longitudinal expression q² A_R+qr(A_z+Z_R)+r² Z_z is (q²+r²)(A_R+Z_z). Thus

    D u=A(Dq−RF)+Z Dr−alpha R² F.

Differentiating F gives xi F=a[u]. Conversely, provided xi psi=u, this scalar identity and the divergence recover the toroidal contraction without division by q,r or G. Cartan's identity with omega gives the meridional bracket

    [xi,X_psi]=X_(xi psi)−(div_omega xi) X_psi.

Apply it to F to obtain xi G=b[u]. This yields the first equation in (1) and the reconstruction. In the other direction define xi by its two components in the (F,G) coordinates and suppose the first equation holds. The same bracket identity now gives (div_omega xi+alpha)G=0. Since G is a genuine coordinate, this forces div_omega xi=−alpha analytically and formally, also on G=0. Hence the reconstruction satisfies both divergence and the toroidal equation.

For the two remaining contractions put T=q(A_z+Z_R)−2r A_R and U=−r(A_z+Z_R)+2q Z_z. The prescribed twist derivatives are eta_R=T/(I R) and eta_z=U/(I R)−beta/R². Their closure equals the second equation in (1). More explicitly differentiation and the preceding two identities give

    I R [∂z(T/(I R))−∂R(U/(I R)−beta/R²)]
      = Δ_*u + [(I I')'+R² P'']u −2 alpha R²P'−2 beta I/R².

The derivatives of I in the left side contribute 2I I'(A/R+alpha) by the toroidal contraction. Use Z_z=−A_R−A/R−alpha and its derivatives in the remaining terms. After using the derivatives of GS to expand the operator on u, the difference of the two sides is 2(A/R+alpha)[Δ_*psi+I I'+R²P']. A closed one-form integrates on a simply connected patch or in the formal power-series ring. The phi coefficient of the displacement is a Killing field, so higher phi coefficients of the equations vanish as well. invariant_check.py checks these identities with all unconstrained ordinary jet entries symbolic.

Away from G=0 one can equivalently recover xi from the two simpler scalar values xi psi=u and xi F=a[u], then impose divergence. The second-order symbol of that divergence equation is a nonzero multiple of (r ξ_R−q ξ_z)(q ξ_R+r ξ_z) there. Its common characteristic with the scalar Laplacian is empty at a real regular meridional point. Consequently the two scalar equations have one free second-order symbol and zero third-order symbol, giving a connection on at most four scalar jet coordinates at ordinary centres, in addition to the constant source amplitudes. The equations in (1) supply an analytic continuation of the scalar formulation to the axis.
