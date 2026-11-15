# Scope review of the late parametric runs

## Generic nonzero-a strain line

The saved `generic_s_p32003_L3.json` through `L9.json` agree on the physical
map

    a=h=k=1, r=t=s, omega=0,

with independent protected coordinate s and explicit relations

    s*iv_s=1, W*iv_W=1.

Every logged affine pivot through L9 divides only by a nonzero scalar or
a monomial in these two declared units. No polynomial such as s-c is
inverted. Thus the intended scope is the **whole s!=0, W!=0 part of
this line over F32003**, not a generic s fiber and not a characteristic-zero
statement. It is not the earlier raw-r line with t held fixed. The first
jet is u0=(0,1,1), while the separate a=0 line has u0=B0.

At the time of this review L9 was complete (five residual equations,
ten active variables, 7474 equation terms, 611771 reconstruction terms)
and no L10 or L11 artifact existed. This note does not infer a final
stage or a solver outcome from the lower-stage exports. The exporter
protects s and, by construction, accepts only the declared monomial-unit
pivots at later stages too; final metadata should still be inspected.

## Best route to extend the exact a=0 fixed-fiber certificate

`a0_s_Q_L10.json` is the exact-Q model on

    a=0, h=k=1, r=2, t=2s-2, s!=0, W=-4.

It has nine ring variables and thirteen exported equations. Removing the
literal rank/inverse-rank variables by reversible constant pivots leaves
seven variables (s,iv_s and five kernel coordinates) and eleven equations.
Over Q(s), substituting iv_s=1/s leaves **five kernel variables and ten
nonlinear equations**. This is a substantially smaller generic-fiber
problem than rebuilding higher jets.

The immediate recommendation is a bounded exact generic-field run:

    parameter_eliminate.py a0_s_Q_L10.json --parameters s --mode generic

initially over F32003 with `--prime 32003 --certificate`, using its saved
exact-Q input. A completed lift certificate over F32003(s) supplies an
explicit product D(s) of multiplier denominators. Clearing them shows
D(s) lies in the polynomial ideal; every potential parameter value then
lies among its roots, with s=0 already excluded. Factor D(s) and examine
its remaining factors separately. This is a finite-field necessary-locus
result, not a real or rational exclusion. Over Q(s), an independently
verified analogous identity would give a characteristic-zero necessary
restriction. A generic unit result without a completed lift does not
locate its exceptional fibers.

## Why the fixed-support dual certificate does not automatically extend

The successful rational certificate is the fiber s=3/2. Its fixed
multiplier support gives a 2765-by-3457 matrix at that value, rank2614
with a 151-dimensional verified left kernel. Keeping the same multiplier
monomials and restoring s makes matrix entries Laurent polynomials in s.
It can introduce monomial rows whose coefficients happened to vanish at
s=3/2, and its rank can increase. Accordingly the old 151 normalized
relations are not automatically the generic left kernel.

For a sound symbolic dual extension one must form the **union** of
monomial rows before specializing, determine the generic rank and fixed
nonzero minor, recover rational-function left relations, and verify all
columns and the constant RHS exactly in Q(s) (or the stated finite-field
function field). Rational-function interpolation needs degree bounds and
an exact final verification; sample agreement alone is insufficient.
This is feasible in principle, but not automatically cheap for the current
2614-size pivot block. Testing the smaller five-variable ideal first is
preferable.

A unit special fiber alone need not imply an empty generic fiber or even
an open set of excluded parameter values: `(s-s0)*x-1` is unit at s=s0
and solvable for every other s. Nor does the dual certificate furnish
explicit primal multipliers that can simply be reused symbolically.
No continuation in s is justified solely by the fixed rational result.

Update: the generic line reached L10. Its metadata preserves exactly the
same physical map and guards, and all seven newly recorded pivots divide
only by nonzero constants, s, or W. The saved L10 model has ten residual
polynomials in ten active variables, 39176 equation terms and 1877665
reconstruction terms. This is a completed stage-ten export, still without
a solver decision or a stage-eleven conclusion at this review point.

Final generic-line status: the root confirmed the 600-second wrapper
expired while L11 was being constructed. There is **no L11 artifact**.
The last complete result is the audited L10 model just described (ten
residual polynomials plus the two explicit inverse relations). No unit
ideal, finite-stage exclusion, or extension-existence result follows
from this timeout. The physical scope and localizations of the completed
L10 model remain exactly a=h=k=1,r=t=s,s*W!=0 over F32003.

This helper launched no computation during this final scope review and
has no running process. The root is scheduling the subsequent generic-
field and separate-chart computations; their outcomes are outside this
review's completed evidence.
