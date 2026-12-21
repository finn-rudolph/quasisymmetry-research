# Affine images of rotational flux surfaces

**Theorem. CLAIM for review.** Let a smooth nowhere-zero MHS field have a smooth submersion by compact toroidal flux surfaces on a connected interval, with pressure constant on each. Suppose **each torus individually** is an invertible affine image of some Euclidean surface of revolution. The meridian, map and axis can all vary with the label. If the tori are rotational about one fixed line on any open subinterval, they and the field are rotational about that same line throughout. It even suffices for the infinitesimal affine symmetry, defined below, to agree to first order at one label with the fixed rotation.

In particular a departure as in the brief cannot keep all the tori rotational about moving axes or give them independent translations, tilts, stretches and shears. No closed lines, analyticity, nonzero shear or nonzero pressure derivative are assumed. The argument allows arbitrary angular dependence of the field subject to the equilibrium equations.

The idea is to differentiate the weighted harmonic representative of the field on each torus. Radial force controls the second derivatives of the affine parameters unless a nonaxial affine motion has normal flux derivative constant on individual lines. Two integrals around a meridian exclude that possibility.

## 1. Choosing a moving frame

An embedded compact torus as above has a unique one-dimensional space of tangent affine vector fields. Indeed the affine maps preserving the torus preserve its convex hull. They therefore preserve its volume centroid and its positive definite covariance matrix, by change of variables. In coordinates centering and whitening this ellipsoid of second moments they act by orthogonal transformations. The affine fields tangent to the torus generate such maps by their complete flows. Two independent infinitesimal rotations in three dimensions generate all rotations by taking their bracket, which would give a sphere. There is at least one such field by the assumed affine representation.

This symmetry line depends smoothly on the label $s$. For a unit normal $n$ it is the kernel on the twelve-dimensional space of affine fields $W$ of the smooth quadratic form
$$
                         \int_{S_s} (W\cdot n)^2\,dA .
$$
The rank is constant. Normalize the field locally by requiring the linear part $M$ to have $\operatorname{tr}(M^2)=-2$, choosing the sign continuously. It is then an affine conjugate of the unit vertical rotation generator $\mathscr R$.

Work near a label with this generator equal to $\mathscr R$ in fixed physical Euclidean coordinates and its derivative zero. The centralizer among infinitesimal affine maps consists of axial translation, axial rotation, horizontal scalar dilation and vertical dilation. A complementary real space of dimension eight consists of the fields $W_w$ with horizontal translation, symmetric traceless horizontal linear part and the two off-diagonal blocks between horizontal and vertical directions. For short we write $w$ for the eight real parameters. Near the given label one can choose affine maps $F_w(x)=x+W_w(x)$ smoothly so that the generator is $(F_w)_*\mathscr R$, with $w=w'=0$ at the given label. To see the local choice directly, let $c$ be the constant term of the normalized generator. Since $c$ lies in the range of $M$ and $M^2=-1$ there, $M c$ is a nearby fixed point. Take the horizontal first basis vector projected by $-M^2$, its image under $M$, and the vertical basis vector projected by $1+M^2$. They form a conjugating basis close to the standard one. Together with the fixed point this gives a smooth conjugator near the identity. Factor it as $F_w$ followed on the **right** by a map commuting with $\mathscr R$. The derivative of this product in the two factors at identity is the direct sum just described, so the ordinary inverse function theorem applies. This also proves the first-derivative assertion.

Parametrize the actual field domain locally by $X=F_{w(s)}(x)$ with
$$
       x=(\rho(s,\theta)\cos\phi,\rho(s,\theta)\sin\phi,z(s,\theta)).
$$
The meridians of the transformed tori are smooth embedded circles in the half-plane of positive cylindrical radius, since intersection with the axis would give sphere topology. Their smooth parametrization exists locally in $s$ by transverse section and the implicit function theorem. At $w=w'=0$ the determinant $J_0=\det(x_s,x_\theta,x_\phi)$ is strictly positive by choice of orientation, and remains so near the chosen label. The actual volume density $J=\det(X_s,X_\theta,X_\phi)$ depends smoothly on $w,w'$, while the angular metric $g_{ij}=X_i\cdot X_j$ depends on $w$ only. At fixed rotational data let $\xi$ be a variation of $w'$ at $w=w'=0$. The normalized determinant variation there is
$$
       \lambda_\xi=\frac{W_\xi\cdot(x_\theta\times x_\phi)}{J_0}
       =-\frac{\rho}{J_0}\operatorname{Re}\left(
             e^{i\phi}\{(A+Bz)z_\theta+C\rho\rho_\theta\}
                            +e^{2i\phi}D\rho z_\theta\right),             \tag{1}
$$
where $A,B,C,D$ are four complex constants encoding $\xi$ bijectively. This follows by taking the radial and vertical components of the affine field. The horizontal linear part gives only the second harmonic, and the sign of the vertical component is absorbed in $C$.

## 2. A normal motion cannot be a first integral

On any such rotational torus put
$$
                 V_0=\frac{L}{J_0}\partial_\theta+
                        \frac{I}{\rho^2}\partial_\phi
$$
for real constants $L,I$ not both zero. Then $V_0\lambda_\xi=0$ implies $\xi=0$.

For $L=0$ invariance kills all nonzero harmonics. For $L\ne0$ the modulus of each invariant complex Fourier coefficient is constant along the meridian, since it is transported by a phase. The second coefficient has a zero where height is extremal, so $D=0$. If $I=0$ the first coefficient must be constant in $\theta$, but has zero mean with positive weight $J_0/\rho$ by (1).

Suppose therefore the first coefficient is nonzero and both $I,L$ are nonzero. Use a lifted azimuth $\phi$ on a line as independent variable, so
$d\phi/d\theta=I J_0/(L\rho^2)$ is nowhere zero. Invariance would give
$$
           (A+B z)z_\phi/\rho+C\rho_\phi=K e^{-i\phi},\qquad K\ne0.    \tag{2}
$$
Indeed the complex coefficient times $e^{i\phi}$ is constant. Over a meridian turn the advance of $\phi$ must be a nonzero integral multiple of $2\pi$. Integrate (2) over that turn. Green's theorem in the meridian disk $E$ gives
$$
        0=\oint \frac{A+Bz}{\rho}\,dz
         \quad\Longrightarrow\quad
                    \iint_E\frac{A+Bz}{\rho^2}\,d\rho\,dz=0 .
$$
Thus $A=-B z_c$ for a fixed real number $z_c$. Equation (2) now requires $B,C$ independent over the reals. In particular solving the two real equations gives $\rho_\phi$ a nonzero real linear combination of $\cos\phi,\sin\phi$. So $\int\rho e^{-i\phi}\,d\phi\ne0$ over this turn. But multiplying (2) by $\rho$ and integrating gives zero for that same integral since the left side becomes an exact derivative. This is impossible.

Finally vanishing of the first coefficient forces $A=B=C=0$. Indeed $Az+Bz^2/2+C\rho^2/2$ would be constant on the meridian. Taking two distinct radii at a common height first gives $C=0$, then variation of height gives the other two. This proves the claimed injectivity in all cases.

## 3. Force balance bounds the second derivatives

Use angular indices $i,j$ and let $q$ denote the angular one-form dual to the field, $V^i=g^{ij}q_j$ its angular components. Since the field never vanishes, $\iota_B dB^\flat=dp$ restricted to the surface gives $d_{\rm ang}q=0$. Divergence gives $\partial_i(J V^i)=0$. Write $g_0$ for the rotational angular metric, with diagonal entries $\rho_\theta^2+z_\theta^2,\rho^2$. Let $q_0$ be the angular dual in $g_0$ of $V_0$ in §2 with the same periods as $q$. The constants $I,L$ are uniquely determined and smooth in $s$, since the toroidal and meridional periods of $q_0$ are $2\pi I$ and $L\int (g_0)_{\theta\theta}/J_0\,d\theta$. They cannot both vanish. Otherwise $q$ is exact and vanishes at an extremum of its potential. We have
$$
     q=q_0+d_{\rm ang}h,\qquad
     \partial_i\!\left(Jg^{ij}\partial_j h\right)
                    =-\partial_i(Jg^{ij}(q_0)_j).                      \tag{3}
$$
Normalize $h$ to zero coordinate mean.

On a closed short interval, with the rotational data and periods held as the given smooth functions of $s$, equation (3) defines a smooth function $h(s,w,u)$ of independent small parameters $w,u=w'$ into any fixed finite spatial regularity. At $w=u=0$ the divergence-form operator on the compact torus is uniformly elliptic and invertible on zero-mean functions by the positive energy identity, Poincaré and elliptic regularity. Its inverse between zero-mean Sobolev spaces of orders $l$ and $l+2$ persists smoothly by the bounded inverse formula. The right side has zero mean by divergence. This works for arbitrarily large fixed $l$ and gives $h(s,0,0)=0$.

Write $h_1(s;\xi)=\partial_u h(s,0,0)\xi$. Since $g$ does not involve $u$, differentiation gives
$$
        \partial_i(J_0 g_0^{ij}\partial_j h_1)=-J_0 V_0\lambda_\xi.
$$
This has only nonzero azimuthal harmonics. The linear map $\xi\mapsto V_0 h_1(s;\xi)$ is injective. Indeed if it vanishes, multiplying the equation by $h_1$ and integrating by parts, using $\partial_i(J_0 V_0^i)=0$, gives $d_{\rm ang}h_1=0$. Thus $V_0\lambda_\xi=0$ and §2 forces $\xi=0$. By compactness the $L^2$ norm of the image is bounded below by $c|\xi|$ uniformly for some $c>0$.

The radial covariant component $q_s^{\rm cov}$ of the actual field is $V^i X_i\cdot X_s$, so it depends on $w,w'$ without $w''$. The remaining force equation is
$$
              V^i(\partial_i q_s^{\rm cov}-\partial_s q_i)=p'(s).
$$
All terms evaluated at $w=w'=0$ without $w''$ are independent of $\phi$. Along the given smooth path,
$$
  V=V_0+O(|w|+|w'|),\qquad \frac d{ds}h(s,w(s),w'(s))
                       =h_1(s;w'')+O(|w|+|w'|),
$$
including first angular derivatives. Here $w''$ is bounded and $\partial_s h(s,0,0)=0$. Projecting force away from the zero azimuthal harmonic gives $\|V_0h_1(s;w'')\|_2\le C(|w|+|w'|)$. It follows that $|w''|\le C'(|w|+|w'|)$. Gronwall with zero initial data gives $w=0$ locally.

Hence the set of labels where the generator agrees to first order with the fixed rotation (up to a local choice of sign) is open as well as closed. If nonempty it is the full interval. In that case the axis is fixed, $h=0$ by (3), and the field is rotational as claimed.

**Scope.** This includes arbitrary smooth angular data on every affinely transformed surface. It applies also if only an initial subinterval consists of such surfaces, with the corresponding local conclusion. It does not show that an interval with nowhere stationary affine symmetry is impossible. The [auxiliary foliation theorem](shells.md) concerns a different relaxation, fixed axis but pressure allowed to move independently of the auxiliary tori.

