# Two lower coordinates suffice at every elliptic Hessian

**Evidence level.** Characteristic-zero argument with exact rational and finite-field matrix checks, internally checked. This concerns unrestricted strict invariant shear. Both profile functions and all Cauchy coefficients are variables. The two-prime exclusions for specific Hessian strata are separate.

Use X79's six normalized coordinates f3,v0,f4,s1,v1,s2 of weights 1,1,2,2,3,3 with ell,g fixed. Put c=s2/g. At every ell,g≠0 in characteristic zero, every fibre of the nine necessary equations through flux degree thirteen is finite over two specified coordinates:

* For ell≠7/96 take f3 and c−v0³.
* At ell=7/96 take v0 and c−f3³.

Precisely, fixing the indicated pair leaves finitely many six-tuples, possibly none. The full formal recurrence is unique on each such six-tuple, so this bounds the number of formal pairs as well. It gives dimension at most two uniformly at *every* physical Hessian and strength. X79 had three uniform coordinates and a dimension-at-most-one result on the generic Hessian fibre.

## Reduction to two finite polynomial matrices

The nine highest weighted forms after s2=g c have a common scalar g and are otherwise independent of the strength (X79/axis/projective.md). On the first section f3=0,c=v0³ set x=v0, and on the second set v0=0,c=f3³ and x=f3. In both sections the other three coordinates are y=f4,u=s1,v=v1. At x=0 the sections coincide. X79's exact computations on the three weighted projective charts at x=0 exclude every nonzero solution for ell≠0 (X79/axis/boundary_uniform.txt). Therefore any nonzero solution of either homogeneous section has x≠0 and can be scaled to x=1.

At x=1 write the nine polynomials as elements of Q[ell][y,u,v]. Form the matrix M(ell) of their monomial multiples of weighted degree at most 13 in (y,u,v) with weights (2,2,3). It has 75 rows and 66 columns, including the constant monomial. A solution forces column rank less than 66. Multiplying by powers of ell to normalize the originals changes nothing off ell=0. bound_two.py obtains the two sections from the universal rational coefficient data, and section_module.py constructs their polynomial matrices.

## Finite residues, zero and infinity

Let p=40009. For each section choose four 66-row minors, independent at ell=2 modulo p. The sum of the row degree bounds gives an upper bound on each determinant degree. Evaluate the determinant at consecutive points spanning that bound and interpolate it over F_p. The script also checks it at two more points. The gcd of the four determinants of the first section is a unit multiple of ell^66(ell−7085). For the second it is ell^163(ell+8506). The residue 7085 is 7/96. This bounds rank drops of the actual rational polynomial matrices at every nonzero finite residue where the relevant gcd is nonzero.

Here is the additional check needed in characteristic zero. At ell=0 write out the coefficient matrices of M over Q. With local parameter s=1/ell at infinity, first multiply each row by s to its own ell-degree to obtain polynomial entries, preserving rank for ell≠0. At the point 7/96 use s=ell−7/96 with rational coefficients. In each case all entries are integral at p.

For the first section select pivot rows and columns of the constant matrix modulo p. Solve in the selected nonsingular rational square block for the coordinates of every remaining column. Verify **over Q on every row** that these coordinates give exactly the constant columns. The change of columns subtracting their pivot combinations is invertible, and its coefficients have denominators prime to p. Each changed column now has zero constant coefficient over Q, so divide it by s. Repeat. These operations preserve rank over every field at s≠0. The normalization has full column rank modulo p at s=0 after the finite sequences recorded in section_exact.txt and section_special.txt. In particular neither parameter-degree changes nor coefficients accidentally vanishing at p can conceal an escaping root. At s=ell−7/96 the rank is 65 initially and one rationally verified column division suffices.

If the first section had a nonzero solution at some ell≠0,7/96 in characteristic zero, the algebraic incidence equations and guards would have one over the algebraic closure of Q. Choose a place over 40009 and consider ell in the resulting valued field. If it has positive or negative valuation, the normalized matrix at zero or infinity specializes to full rank. If ell is a unit reducing to 7085, the matrix normalized at 7/96 specializes to full rank (and ell−7/96≠0 by assumption). At every other unit residue the minor gcd of the first matrix precludes a rank drop. Each alternative contradicts a solution. At exactly 7/96 the second matrix has full rank modulo p, and hence over Q. This proves the two claimed projective exclusions.

Finally, in the weighted homogeneous coordinate ring of each fixed ell,g fibre, further quotienting by the two chosen coordinates is finite dimensional. Lift a homogeneous vector basis and induct on weight to obtain module-finiteness over the polynomial algebra in those two coordinates. The associated graded of the actual necessary-equation quotient is a quotient of this highest-form ring. Filtered lifting gives the same finiteness for the actual affine quotient and every specified pair of values. No affine solution or convergence is inferred.

Reproduction from the repository root, prefixing each command with `SW_MEM_GB=2 swarm/sw run X81`

    swarm/X81/section_exact.py
    swarm/X81/section_exact.py --part endpoints --endpoint special

The input is regenerable. If the X79 scratch file is absent, first create swarm/X81/scratch and run

    SW_MEM_GB=2 swarm/sw run X81 swarm/X79/axis/universal.py --n 13 --prime 0 --guards none --msolve-input swarm/X81/scratch/shear_universal_q.in

The initial rational four-variable standard-basis attempt hit 30 seconds. The univariate matrix argument supplies the exact conclusion.
