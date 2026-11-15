# Validated exclusion with every fourth/fifth-order datum free

Consider the planar generic-point S5 tower at K14, with sig0=1. Take its
axis and order1/2/3 data from the K14 projection of the certified S4 K75
center, allowing each of the 51 lower coordinates listed in
`runs/certificate_all_order4_failure.json` to vary by at most 1e-25 in raw
absolute value. Every choice of g4(s), c4, P3, lam4, c5 and j5 leaves at
least one of ten specified Phi5/Phi6 coefficients with absolute residual
greater than 6.93e5. If Phi5 vanishes, this lower bound occurs in Phi6.
The projected lower-data box of the S4 existence certificate lies inside
this neighborhood. Thus none of those lower data has a planar S5 extension,
even when all fourth/fifth-order data may change arbitrarily.

This is a validated computational CLAIM with the following proof argument.
It is a local exclusion of a particular lower-data neighborhood, not a
universal S5 obstruction. The separate certified S5 K14 zero has different
lower data and is consistent with this result.

## Reduction and certificate

`order4_affinity.md` proves joint affinity in g4,c4,P3,lam4, the exact
kernel directions delta g4=sig and (delta g4=s sig,delta lam4=-1), and the
irrelevance of the last eight g4 coefficients. The two local coordinate
gauges therefore set g4(0)=lam4=0 without changing the residuals. At K14
the remaining effective unknowns are g4_1,...,g4_6, the two c4 sine
coefficients, and P3: nine scalar unknowns. The c5 and j5 parameters do not
enter Phi6 (`planar_odd_constants.md`). No lower equation needs to hold
for these reductions or for the exclusion.

Write the twelve retained Phi5/Phi6 rows as F=b+A y. Choose the ten rows
recorded in the JSON file, and fixed positive diagonal row/column scalings
R,S. The augmented square matrix M=[R A S,R b] has dimension ten. Its
determinant is evaluated with 240-digit Arb arithmetic over the entire
lower-data box. At radius1e-25 its enclosure excludes zero; the center
value is approximately -6.5436436957e-14. Exact binary endpoints are saved.
Consequently no y can make all selected rows zero.

For an explicit raw residual bound, let ell_i be the signed cofactors of
the last column. Then ell^T R A S=0 and ell^T R b=det M, so

    max_i |F_i| >= |det M| / sum_i (|ell_i| R_i).

Interval lower/upper bounds and a downward-rounded final quotient give
693631.9797140734... throughout the box, independently of y. Row selection
and scaling can use approximate arithmetic; their resulting fixed values
are reevaluated in the rigorous certificate. The code also checks containment
of the prior certified S4 box with directed rounding.

`certify_all_order4_failure.py` reproduces the result; its log is
`runs/certificate_all_order4_failure.txt`. Radii1e-100 through1e-25 passed.
The enclosure at1e-20 includes zero, so that trial establishes nothing.
All claims concern retained finite Taylor coefficients, not an analytic
field, an infinite radial series, periodic closure, or a toroidal equilibrium.
