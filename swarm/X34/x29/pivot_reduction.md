# One-equation constant directional pivots

Let K be any field of characteristic zero, and let f_1,...,f_m belong to
K[x_1,...,x_n]. Suppose one polynomial f_p has a constant directional
derivative D_v f_p=c!=0 for a vector v in K^n. Normalize a nonzero entry
v_k to1 (adjusting c by the same nonzero scalar). Define the invertible
polynomial shear

    x_k=t, x_j=y_j+v_j*t for j!=k.

Its inverse is t=x_k, y_j=x_j-v_j*x_k and its Jacobian determinant is1.
After the shear, g_p(t,y)=f_p(x(t,y)) has derivative in t equal to c.
Characteristic zero implies g_p=c*t+h(y) by coefficient comparison.
Therefore g_p=0 if and only if t=-h(y)/c. Substitution into every other
g_i gives the reduced equations

    g_i(-h(y)/c,y)=0, i!=p.

These equations and their reconstructed t are mutually inverse polynomial
maps between the two zero sets, over every extension of K. More strongly,
substitution induces the quotient-ring isomorphism

    K[t,y]/(g_1,...,g_m) ~= K[y]/(g_i(-h/c,y):i!=p).

Indeed the kernel of evaluation t->-h/c is the principal ideal (t+h/c),
which equals (g_p) because c is a nonzero field constant. The image of
the original ideal is exactly the reduced ideal. No variable-dependent
guard is added or inverted, and **the other g_i need not be linear in t**.
This last point extends the common-direction preprocessing lemma used by
X34's first reducer. A nonzero constant pivot in one row is sufficient.

Multiplying each retained generator by a nonzero rational to make it
primitive integral preserves its ideal. Permuting equations at the end
also preserves the ideal. Therefore every accepted step of
`x33_pivot_reduce.py` preserves exact ideal membership of1, emptiness over
all characteristic-zero fields, and all algebraic branches of the source.
A computational term/degree cap merely stops before the next step and
exports the last completed equivalent ideal; it is never an exclusion.

The script obtains candidate directions from the rational kernel of the
coefficient matrix of the nonconstant monomials in partial_j f_p. It
then checks the polynomial derivative and the solved pivot explicitly.
The independent verifier `../x30/x33_affine_audit.py` checks the saved
shear, chain rule, pivot, reconstruction and output ideal generators.
No unit-ideal conclusion follows from preprocessing alone.
