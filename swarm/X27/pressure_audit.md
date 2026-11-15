# X27 independent audit of pressure symmetry-line results

Auditor: degenerate-geometry helper. Read `pressure_analysis.md` P1--P4,
`pressure_transfer_check.py`, `pressure_beta0_jet.py`, the saved Z6 log,
X24's transfer proof, and the M19 residual / underlying ring methods.
No computation was rerun during the parent's Singular job.

Conclusion: the stated characteristic-zero formulas and rank split are
sound on the specified real chart B0=e_z, dp0=e_x, C0=c!=0. The beta=0
point is an exact finite Z6 certificate; no higher-stage or field-existence
claim follows from it.

## P1: direct checks

Parity gives exactly A12,A13,A21,A31 as possible first magnetic
derivatives, and p_xx,p_yy,p_yz,p_zz as possible pressure Hessian
entries. The zero-degree force equations give

    A13-A31=1,  A21-A12=-c-d.

The derivatives of B(p)=0 give p_yz=-A12 and p_zz=-A13. Differentiating
the algebraic witness directly gives the displayed Du matrix. Its xz
symmetric entry simplifies to (c1-d)/2, while its xy symmetric entry
acquires +(c1-d)/(2c) after subtracting the normalization term. Thus
the sole normalized strain component is precisely the stated t.

This also independently checks grad F=(2delta,0,0), the total-pressure
gradient (beta,0,0), and the specialized real degeneracy factor
4c^2(1+c^2)t^2. No division by beta or G appears.

## P2: parity counts

The odd parts of h_B and h_u each have one real dimension, with zero
intersection at n>=2. A compatible q0 can be chosen even by parity
averaging. The planar pressure stream has floor(n/2)+1 even-y monomials,
and both profile directions are invariant. Their sum is floor(n/2)+5.

For the genuine-condition space, Phi is odd under the involution.
Counting monomials with odd transverse degree k gives
sum_{k odd, 1<=k<=m}(k+1)=j(j+1), j=floor((m+1)/2), m=L-4.
The complete cokernel identification restricts to this representation
because characteristic-zero averaging is exact. The condition count is
therefore exact, not inferred from the finite-field samples.

## P3: the two independent contributions when beta=0

At beta!=0, the even-y planar Laplacian followed by d_y is onto the
odd-y degree-m planar polynomials, of dimension floor((m+1)/2).

At beta=0 this whole pressure-stream contribution is zero. The h_B
contribution is exactly -4(alpha+gamma) d_x d_y^2 h_B. For the generator
Im(x+iy)^n the derivative is nonzero for n>=5, so this contributes
one dimension precisely when alpha+gamma!=0.

The h_u generator is Re zeta^n for odd n and Im zeta^n for even n,
because I(zeta)=-conjugate(zeta). Its transferred coefficient is
8ic sqrt(1+c^2)t n(n-1)(n-2). For real c!=0 this vanishes exactly
when t=0. Its surviving real polynomial is not planar for m>=2:
its z derivative is a nonzero real combination of the independent
powers zeta^(m-1),conjugate(zeta)^(m-1). It is therefore independent
of the h_B direction, even on beta=0. Both profile directions have
zero transfer since A33=0. This proves the two rank formulas and
checks their integer counts at stages6 through12.

The extension of the transfer identity to G0=0 is justified: X24's
explicit derivation is algebraic at a second-jet solution, and uses no
division by G0 or beta. Its former G0!=0 hypothesis was needed for
surjectivity of the general stream map, not for the identity itself.

## P4: scope and arithmetic

The certificate constructs the third jet by an exact affine solve,
then levels4..6 by another affine solve. The weight bound is valid:
each level-four unknown has weight3, so a product of two of them has
weight6, above the maximal stage-six row weight5. The denominator
F has F0=1 and its exact truncated reciprocal respects the same bound.

The replacement ExactRing uses object arrays of SymPy integer/rational
entries, exact convolution, and an exact finite geometric inverse.
The inherited derivative operation calls the overridden exact zero
constructor and multiplies by integer monomial exponents. M19's
residual path does not introduce a float, and S.dt is set to object
before the actual residual operations. The final assertion checks
every original row, including the inactive parity rows and syzygy
rows, after the constructed coefficients are substituted.

The reported low fields give F=1-2x+O_2, hence grad F=(-2,0,0), and
G=4y+4z+O_2, hence grad G=(0,4,4). The normalized strain equals the
raw strain at this point since c1=d=0, and its xy entry is -1.
Consequently beta=0 is compatible with nonzero rank-two invariant
diagnostic and normalized strain already at Z6. This prevents a
generic beta!=0 count from silently eliminating the beta=0 stratum.
It does not establish a Z11 or Z12 point, a convergent formal series,
compact tori, or absence of continuous Euclidean symmetry.
