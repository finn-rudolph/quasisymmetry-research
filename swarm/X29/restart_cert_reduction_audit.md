# Independent code review of the restarted representation reductions

This review is by the X29 certificate helper. It is a code-and-algebra
audit, not an independently executed high-stage computation.

## Project before expanding

`restart_projected.py` uses precisely the old augmented symbol matrix
`M`, with the same row and column selection. Let the raw residual vector
before solving the new level be b(X), let T denote the right block of M,
and let A be the current-level symbol. The old code computes each b_j
and then the rows of T b. The new code combines coefficients of each
linear monomial X_c and each commutative quadratic monomial X_c X_u
under the same T first, then evaluates the resulting polynomials.
Distributivity proves these two operations identical. Sorting (c,u)
before combining is valid because all coefficient rings are commutative.

The implementation evaluates these combinations before assigning any
current-level free or pivot coefficient. At that time all current-level
entries of X are still zero, exactly as in the old `residual` call.
Afterward the pivot solve subtracts the same free-column contribution,
with the same signs and Laurent reduction. In compatibility-only mode,
only the left-null rows of T are needed. Its removal of higher X entries
after compatibility evaluation agrees with the old code. The absent
level-one constant term causes no issue: this `step` is used only at
levels at least three.

Therefore the projected evaluator introduces no new equation,
localization, specialization, or symbol assumption.

## Dynamic polynomial contexts

`restart_compact.py` removes a variable only if it is absent from every
reconstructed coefficient X, every residual equation, and the stored
coefficient a, and is not protected. All selected low coordinates and
all inverse-pair variables are protected by the parent exporter. The
conversion asserts exponent zero in each omitted coordinate and copies
all remaining coefficients without arithmetic. It preserves the
relative variable order from `master_names`; this also preserves the
relative degree-reverse-lexicographic order of represented monomials.

The implementation reindexes each pair, each protected index, and each
remaining symbol coordinate. The complete next-level symbol kernel is
reinserted before the next step, in the original order. Dropping an
unused future variable and later reinserting it with exponent zero in
all existing polynomials therefore changes representation only.

The saved checkpoints retain X, equations, a, names, inverse pairs,
protection, symbol-kernel indices, and the constructor parameters. The
constructor rebuilds the same constant raw assembly and complete master
name lists; the rest is replaced by the saved exact state. The
checkpoint path used by the driver is only after full steps, before the
final compatibility-only step. This matters: after the latter the
intentional removal of high X coefficients would not permit another
prolongation.

No mathematical defect was found in either reduction. Actual stage-11
results still require successful complete runs and the same source and
scope checks as the original exporter. A bounded low-stage equality test
does not by itself certify a later solver answer.

## Fixed-W and generic-field helpers

`restart_cert_h0.py` starts without a W/inverse-W coordinate and adds
`ranktwo()+2=0` after the full stage-three solve. Constant-affine
elimination solves this *additional true-fiber equation*. It checks
`ranktwo()=-2` afterward and at all later exports. Thus W is nonzero
without any polynomial localization. This covers only the W=-2 part of
the fixed second jet (a,h,k,r,t)=(1,0,1,1,1).

`restart_cert_generic.py` first uses the already audited constant
compactor on the a=0 line, then replaces each s^a iv_s^b by s^(a-b).
For each row it clears negative powers and optionally removes a common
s power. It checks the resulting identity modulo s*iv_s-1 with the
existing exact Laurent normal form. Its output is equivalent only in
Q[s,s^-1,...], and is intended for a Q(s) calculation. A plain
polynomial calculation on that output would retain extra s=0 points;
the s inverse relation must be restored for full-line use.

These helpers have no claim of a new exclusion until their source
builds and ensuing exact certificates complete.
