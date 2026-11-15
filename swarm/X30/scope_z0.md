# The zero set of the generic quadratic geometry pivot

This file proves an exact chart transformation. It asserts neither
emptiness nor a physical solution. All formal, symmetry, Fourier and
beta-branch hypotheses are those in `scope_chart_cover.md`.

The generic normalized system assumes x*y*D1*D2*D3!=0, with

    D1=2y-1-w, D2=2y-2-w, D3=y-1-w.

For the first of its six affine quadratic geometry equations
A0*K2+B0*T+C0=0, exact polynomial calculation gives

    A0+w*B0=96 D1 Z,
    Z=x(y-1)(3y-2w)-y.

This identity is recorded in `runs/generic_geometry_pivot.json`. Setting
h=T-w*K2 permits a useful division by Z where Z!=0, but its zero set
must be retained separately. The following chart does so exactly.

## Rational parameterization and transformed guards

Under x*y!=0, Z=0 implies y!=1: substituting y=1 would give Z=-1.
Consequently its unique solution for w is

    w=N/D,
    N=y(3x(y-1)-1),    D=2x(y-1).

Define

    G1=x(y-1)(y-2)+y,
    G2=x(y-1)(y-4)+y,
    G3=-x(y-1)(y+2)+y.

Direct expansion gives D*D1=G1, D*D2=G2 and D*D3=G3 after w=N/D.
Thus the generic guard together with Z=0 is equivalent to

    x*y*(y-1)*G1*G2*G3 != 0.

No additional open subset is being selected: y-1 is forced nonzero by
Z=0 itself. Conversely every point in this transformed domain gives
one and only one generic-domain point with Z=0 by the displayed w.

## Exact polynomial transformation

For each of the seven non-saturation rows f of the audited generic
input, write f=sum_(j=0)^d f_j w^j. Substitute w=N/D and clear its
known nonzero denominator to form

    F=sum_(j=0)^d f_j N^j D^(d-j)=D^d f(N/D).

The producer removes only powers of the six declared guard factors and
nonzero rational content from F, recording every removed factor. Such
factors are units on this chart, so this does not alter its solution
set. Adjoin the single equation

    sat*x*y*(y-1)*G1*G2*G3-1=0,

expanded in the solver input. The resulting system has six variables
(x,y,p,K2,T,sat) and eight equations. It is exactly equivalent to the
generic first-order and quadratic system restricted to Z=0.

`scope_z0_export.py` implements the coefficient sum using sparse FLINT
polynomials. Its independent checker `scope_z0_audit.py` obtains the
w-coefficients with a separate literal monomial parser using ordinary
Python integer arithmetic and uses the distinct homogeneous Horner
recurrence, then verifies every recorded factor-removal identity. It
also verifies Z=0 and the three transformed guard identities exactly.
The output has prefix `runs/scope_z0_system`, with six variables and
eight equations; the expanded msolve input is109KB. The producer completed
in0.05s. The final independent audit passed all seven rows in0.035s;
its log is `runs/scope_z0_audit_final.txt` and its JSON has passed=true.

Two prior checker implementations timed out at30s and20s while SymPy
parsed/canonicalized the large expressions; the latter verified rows1
through5 before stopping. Those logs are retained as
`runs/scope_z0_audit.txt` and `runs/scope_z0_audit_fast.txt`. They supplied
no exclusion or solve result. Replacing that parser with the independent
literal parser completed the same exact Horner verification above.

Together with the one-h formulation on Z!=0, this chart covers the
entire previously declared generic branch. The two lower exceptional
divisors and the optional high-profile pivot are still handled by the
other charts; they must not be inferred from this one.
