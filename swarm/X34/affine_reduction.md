# Constant directional pivots preserve every algebraic branch

Let K be a characteristic-zero field, f_1,...,f_m in K[x_1,...,x_n],
and v in K^n be nonzero with each directional derivative
sum_j v_j partial_j f_i a constant d_i. Choose k with v_k!=0 and
normalize v_k=1. Set x_k=t and x_j=y_j+v_j*t for j!=k.
This is a polynomial automorphism, with inverse t=x_k and
y_j=x_j-v_j*x_k. Its Jacobian determinant is1.

By the chain rule, every transformed polynomial g_i satisfies
partial_t g_i=d_i. Since the characteristic is zero, coefficient
comparison gives g_i=d_i*t+h_i(y).

If some d_p!=0, the equation g_p=0 solves t=-h_p/d_p globally.
The zero set of all the f_i is therefore polynomially isomorphic to
the zero set of

    h_i - (d_i/d_p)*h_p = 0, i!=p.

Indeed every solution necessarily has that value of t, and substituting
it proves the converse. This is also a quotient-ring isomorphism:
the invertible shear and elimination of the monic linear polynomial
t+h_p/d_p identify the two coordinate rings. No variable-dependent
factor or guard is inverted.

If all d_i vanish, all g_i are independent of t. The full zero set is
the product of the reduced zero set and the affine line. Forgetting t
preserves emptiness over every field, but is not an isomorphism without
that free factor.

The code `x33_affine_reduce.py` finds such v by rational linear algebra
on all nonconstant derivative coefficients. Row labels include both
the input polynomial index and monomial, so coefficients from distinct
equations are never conflated. It checks each directional derivative
after the shear and records each shear, pivot, constant and substitution.
It drops no special parameter locus. Multiplication of an input equation
by a nonzero rational to make it primitive does not change its ideal.

This is a preprocessing theorem. It is not an exclusion until an exact
certificate proves that the resulting ideal is the unit ideal.
