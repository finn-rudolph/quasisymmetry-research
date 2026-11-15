# Exact structure of the two lower all-eta exceptional divisors

Evidence: exact symbolic linear algebra, with the proofs below. This is
a reduction and branch map, **not an exclusion**. Use the normalized
variables and all physical/formal hypotheses in `scope_audit.md`, Section7;
the physical domain has x>0,y>0. Every statement below is algebraic with
xy!=0 unless an extra guard is explicitly stated.

The source is the11 normalized base/first-order equations in
`runs/scope_eta_mode2_e1.json`. The blocks involve (c20,c2c), then
(c31,c33,J,K), then (c40,c42,c44,Q). Their determinants vanish at the
moving divisors

    w=2y-1,     w=2y-2,

respectively. The shifted variable W=w-2y+2 puts these at W=1 and W=0,
matching X28's eta=-1 chart. The isolated high-profile rank-drop point
y=3,w=2 is excluded in `scope_rankdrop_theorem.md` and is on neither
of these lower divisors.

## 1. The order2 exceptional divisor w=2y-1

The two-by-two coefficient matrix has rows

    2x(y-3, 3(y-1)),
    2xy(y-3, 3(y-1)).

It has rank1 for every xy!=0: both components could vanish only if
y=3 and y=1 simultaneously. Its sole compatibility is

    -2p y^2+3x^2 y-3x^2+2xy^2-10xy+8x+4y=0.

Therefore

    p=[2xy^2+(3x^2-10x+4)y+8x-3x^2]/(2y^2).

No additional nonzero-y divisor occurs. One lower-strength variable
remains free. A global affine coordinate for it is q=c20+3c2c. If b0 is
the right side of the first order2 row after the pressure substitution,
then

    c2c=[b0/(2x)-(y-3)q]/6,   c20=q-3c2c.

This avoids spuriously dividing by y-1 or y-3. It follows by inserting
c20=q-3c2c in the displayed coefficient row.

On the same divisor, the next two determinants are

    det order3=-7962624x^4 y^7,
    det(first four order4 rows)=-955514880x^3 y^12.

Both are nonzero throughout the domain. Hence all eight remaining
profile/strength constants are unique rational functions of (x,y,q),
with denominators supported only on x,y and numerical constants. The
one unused order4 equation is a single algebraic compatibility in
(x,y,q), obtained by those reversible solves. Its coefficients have not
yet been expanded in this subtask. The quadratic mode4 equations remain
to be decided on that compatibility set; eta=-1's special certificate
does not settle them at other y.

## 2. The order3 exceptional divisor w=2y-2

The order2 block is invertible. Its two rational solutions appear in
`runs/scope_lower_exceptions.json`, under `2/substitutions2`. The
order3 block has rank3 throughout xy!=0. Its first three rows and first
three columns have determinant

    -331776x^3 y^5.

Its left-null vector is (-y,-1,y,1). Multiplying the right side by this
vector gives6C(x,y,p)/x, where the full polynomial C is recorded under
`2/compatibility3` in that JSON after division by6/x. It is quadratic in
p, with leading coefficient

    3y^4(y-1).

At y=1 it drops to the linear pressure compatibility used by X28's
z=0 proof. Thus generic quadratic solving must explicitly preserve y=1.
The present calculation does not discard that case.

A global homogeneous kernel, normalized so its last component is1, is

    k=((y-1)^2/(8y),
       -(y^2-8y+3)/(48y),
       -(y^2-4y-1)/(4y),
       1).

Because the first-three-row minor above never vanishes, all solutions of
the order3 equations with C=0 are a particular rational solution plus
K times this kernel. The last coordinate K is a legitimate global free
parameter; no division by y^2-4y-1 or another kernel component is needed.

The order4 equations are linear in the four new high-profile variables
and this remaining free K. Their five-by-five coefficient determinant is

    -45864714240x^3 y^13 D(x,y,p),

where

    D=-10p y^2(y-1)^2
      +x^2(40y^3-105y^2+112y-47)
      +x(10y^4-110y^3+154y^2-118y+24)
      +20y^3-26y^2+2y.

Proof: differentiate the five original order4 equations with respect to
(c31,c33,J,K), pair each row with k, and adjoin this as the fifth column
to the original four high-profile columns. Substitute the already unique
order2 values. The exact determinant gives the displayed expression.
This construction uses only coefficient matrices and does not introduce
a pressure-root choice. It is implemented by
`scope_exception2_structure.py`, which also records all sixteen nonzero
three-by-three minors of the order3 block.

Where D!=0, all remaining constants are uniquely rational in (x,y,p),
subject only to C=0 at first order. Where D=0, another rank/compatibility
analysis is necessary: this divisor is not silently removed. At y=1,
D=-4(10x+1), so it cannot vanish for real x>0, agreeing with X28's old
z=0 high-profile determinant. For other positive y no such exclusion
has been proved here. The resultant of C,D in p is saved in
`runs/scope_exception2_structure.json`; its factors alone do not decide
real solvability or quadratic extension.

## Reproduction and evidence boundaries

    SW_TIMEOUT=20 swarm/sw run X30 swarm/X30/scope_lower_exceptions.py
    SW_TIMEOUT=20 swarm/sw run X30 swarm/X30/scope_exception2_structure.py

Both recorded runs finish in about2s. They prove the stated rank and
reversible-elimination claims, not ideal emptiness. The all-eta quadratic
polynomial input in `runs/scope_eta_mode2_e2.json` retains both divisors
and the additional D=0 subset because it saturates only x*y. Future
elimination must either use that full input or separately handle all
branches identified here.

## 3. Complete smaller quadratic inputs, with no D exclusion

`scope_exceptional_export.py` now performs the exact solves described
above using sparse Laurent polynomials. Every denominator is explicitly
checked to be a nonzero constant times powers of x,y. All selected
first-order equations are substituted back to zero before export. The
six original quadratic mode4 equations are then substituted without
dropping any additional factor. Only common powers of the already
invertible x,y and nonzero rational content are removed from rows.

For w=2y-1 the output has variables

    (sat,T,K2,q,y,x)

and eight equations: the one remaining first-order compatibility, the
six quadratic equations, and sat*x*y-1. All ten scalar constants and p
have been reconstructed from (x,y,q). The precise input is
`runs/scope_exception1_system.ms` (also `.sing` and `.json.gz`), about27KB.

For w=2y-2 there is a useful improvement over dividing by D. Retain K as
a variable after solving the first three order3 equations for
(c31,c33,J). Solve the **last four** order4 equations for
(c40,c42,c44,Q); their determinant is

    +3822059520x^3 y^12,

which never vanishes on the domain. Keep the unused order4 row as a
second compatibility, instead of using it to solve for K. This row
contains the same potential D=0 degeneracy, but no division by D is
made. Thus the output is exactly equivalent to the retained equations
over the entire divisor, including C=D=0. It has variables

    (sat,T,K2,K,p,y,x)

and nine equations: the unused order3 row (C), the unused order4 row,
the six quadratic equations, and sat*x*y-1. Its input is
`runs/scope_exception2_system.ms` (also `.sing` and `.json.gz`), about27KB.

The proof of equivalence is the successive nonzero-determinant argument:
every original solution gives the unique displayed substitutions; and
conversely the substitutions solve all chosen rows identically, while
the exported remaining rows are precisely the unsolved necessary and
sufficient equations. Every reconstruction is rational with only the
declared xy guard. This is equality of the retained formal solution
sets after a rational coordinate change, not a claim that these sets
are empty or that their points give convergent fields.

`scope_exceptional_audit.py` independently evaluates every original
selected equation and all exported rows using python-flint ordinary
polynomials multiplied by monomials x^a y^b. It does not use the producer's
SymPy Laurent evaluator. Both audits verify every exact equality and the
expanded solver input with its sole saturation. Passing logs are
`runs/scope_exception1_audit.txt` and `runs/scope_exception2_audit.txt`;
the matching JSON records the evidence. The two producers took1.4s and
1.3s, and the independent audits2.6s and2.7s.

    SW_TIMEOUT=60 swarm/sw run X30 swarm/X30/scope_exceptional_export.py 1
    SW_TIMEOUT=60 swarm/sw run X30 swarm/X30/scope_exceptional_export.py 2
    SW_TIMEOUT=30 swarm/sw run X30 swarm/X30/scope_exceptional_audit.py 1
    SW_TIMEOUT=30 swarm/sw run X30 swarm/X30/scope_exceptional_audit.py 2

## 4. The optional high-profile pivot divisor and complete parameter cover

A generic implementation that solves the first four order4 rows also
introduces the divisor w=y-1. This is usually only a pivot failure, not
a true rank loss. On that divisor the two lower determinants are

    48x^2 y^2,
    7962624x^4 y^7(y-1),

and the last four order4 rows have determinant

    -1911029760x^3 y^12(y-3).

Consequently, with xy(y-1)(y-3)!=0, solve the two lower blocks and these
last four high rows; the unused order4 row and six quadratic equations
give another six-variable input in (x,y,p,K2,T,sat). At y=1,w=0 this
divisor meets the already retained order3 exceptional divisor. At
y=3,w=2 it is precisely the point excluded in
`scope_rankdrop_theorem.md`. No additional positive-y point is lost.

This proves the following finite chart cover of the curvature-nonzero
first-mode problem. For every x,y>0 and real w, either (i) all three
generic pivots are nonzero, (ii) w=2y-1, (iii) w=2y-2, or (iv) w=y-1
with y different from1,3, or the point is the separately excluded
(y,w)=(3,2). Indeed if either lower divisor vanishes choose (ii) or
(iii); otherwise the only optional high pivot is w=y-1. On that line
y=1 already gives (iii), and y=3 is the excluded rank-drop point.
This is an exhaustive algebraic partition, not an assertion that all
four systems are inconsistent.

The third-chart producer/checker are `scope_pivotchart_export.py` and
`scope_pivotchart_audit.py`. The completed producer exported
`runs/scope_pivotchart_system.ms` (also `.sing` and `.json.gz`), about28KB,
with six variables and eight equations. It uses the guard exactly as
sat*x*y*(y-1)*(y-3)-1, expanded before passing to msolve. The producer
completed in8.3s and the independent audit in0.07s. The audit re-evaluates
all original sparse coefficients with a single common denominator per
row, without importing the producer's guarded arithmetic. All selected
first-order identities, all seven retained equations, and the expanded
solver input pass exactly. Logs are `runs/scope_pivotchart_export.txt`
and `runs/scope_pivotchart_audit.txt`. The determinant/cover proof does
not depend on a solver returning emptiness.
