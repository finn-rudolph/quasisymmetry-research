# Independent audit of Theorem F and the finite-type certificate

Auditor: X24 strain subagent. Files audited: `theorem.md`, Section 3;
`finite_type_certificate.py`; `rational_lowjet.py`; the two saved certificate
and low-jet JSON files; and the structural tail result independently audited
in `relabel_audit.md`.

**Conclusion:** Theorem F is proved on its explicitly selected minor patch.
The pointwise modular lower bound is promoted to an open characteristic-zero
statement by a valid, independently audited structural upper bound.
The variable-base recurrence gives the claimed uniqueness and analyticity.
The finite jet used to certify nonemptiness is not asserted to extend to
a field. No gap was found in the stated local finite-type conclusion.

## 1. Independent exact computational verification

`audit_finite.py`, run through `swarm/sw run X24`, performs the following:

1. Loads every coefficient of `rational_generic_Z5.json` as a Fraction and
   re-evaluates all stage-five residuals over Q. Every row vanishes.
2. Verifies that the saved coefficient descriptors match the level-ordered
   descriptors of the stage-ten problem, including spatial monomials.
3. Constructs the entire 910x795 high block by 795 separate affine finite
   differences of the original residual evaluator, one for each column.
   Its polynomial convolution is replaced by integer `np.add.at`
   accumulation, so this check does not use floating-point convolution.
4. Compares every entry with the X18 analytic-Jacobian block and checks the
   saved matrix hash. All entries and the hash agree.
5. Checks that the selected block/global row and column indices coincide,
   the minor is 769x769, and all 93 level-six columns are included.
6. Recomputes the selected determinant with independent column-pivot Schur
   elimination from the bottom-right corner, rather than the certificate's
   top-left row-pivot elimination. The result is again **28933 modulo
   32003**, nonzero.

Every rational denominator is checked nonzero at that prime. The integer
bound recorded by the audit is 292900609144, well below signed-int64
capacity; no rank decision or convolution sum depends on roundoff.
`runs/finite_type_audit.json` and `.txt` record the complete check.
`runs/finite_type_guard_audit.txt` independently confirms over Q that

    G0=2, W0=-808/9,
    H=[[4,-1,0],[-1,-4,0],[0,0,0]].

The guard computations are also present in the reproducible audit script.
One independently verified modular minor already proves the required
rational lower bound; the second prime in the original certificate is
additional evidence, not a premise needed by this audit.

The audit also constructs a new 769 minor using the 800 equations retained
by the polynomial core exporter (omit E1_z rows whose monomial has positive
z exponent). Its independent determinant is **19223 modulo 32003**, and
all 93 level-six columns are selected. Complete global indices are saved
in `runs/core_retained_minor.json`; its 31 remaining rows specify a
concrete Schur-complement handoff. This is a separate minor patch from the
910-row certificate unless their intersection is imposed explicitly.

## 2. Affineness and the structural upper bound

The rows of levels 6 through 10 number
`96+133+176+225+280=910`; the corresponding unknown counts are
`93+122+155+192+233=795`. Two altered level-six-or-higher variables have
combined weight at least ten, while every retained row has weight at most
nine. Hence the whole block is exactly affine in these variables.

The tail columns of levels seven through ten number 702. The audited
three-generation lemma and the exact first transfer provide 26 linearly
independent kernel vectors at every relevant stage-four background:
17 start at level ten, seven at level nine, one at level eight, and one at
level seven. Lowest-level projections prove independence. These are
algebraic finite tails; no existence assumption for the background field
is used. Thus `rank A_tail<=676` on all of the relevant Z5 patch, not only
at the rational certificate point. Adding 93 level-six columns gives the
uniform bound `rank M<=769`.

At a point where the selected 769 minor is nonzero, both inequalities must
be equalities. The map from the 93 level-six columns to the quotient by
`im A_tail` is therefore injective. This proves zero level-six projection
of the full kernel. It also proves that **every** 769-column basis includes
all 93 level-six columns, independently of the explicit certificate check.
This structural argument is essential; a sampled projected-kernel count
would not suffice to prove an open patch.

## 3. Varying the first jet and moving the base point

The normal-form proof of the tail bound transports to general real first
jets satisfying B0.dp0=0 with both vectors nonzero. Explicitly, let
`b=|B0|`, `q=|dp0|`, choose a rotation R aligning B0 and dp0 with e_z and
e_x, and set

    mu=1/b, lambda=q/b^2,
    y=lambda R x,
    B_new(y)=mu R B(x), p_new(y)=mu^2 p(x).

Then B_new(0)=e_z and grad_y p_new(0)=e_x, and MHS is preserved with

    C_new(mu^2 p)=(mu^2/lambda) C(p),
    D_new(mu^2 p)=D(p)/lambda.

These transformations mix coefficients only within their spatial degree
and weighted level. They are invertible and therefore preserve the
relevant matrix ranks and tail dimensions. Locally the rotations and
positive scales may be selected smoothly; the pointwise rank bound itself
does not require a global choice. There is no missing fixed-normalization
hypothesis in the open-patch argument.

At a moving base point, subtract the pressure value there and shift the
arguments of C and D accordingly. The local profile coefficients are
`c_k=C^(k)(p(base))/k!` and similarly for D. Therefore their derivatives
are exactly

    partial_i c_k=(k+1)c_(k+1)p_i,
    partial_i d_k=(k+1)d_(k+1)p_i.

No pressure-argument term is omitted. The fifth-jet state contains p through
degree five (excluding its shifted constant), B through degree four,
c0 through c4, and d0 through d3. Level six supplies precisely p6,B5,c5,d4,
which are all and only the highest derivatives needed to close the
first-order variable-base recurrence. Lower derivatives use retained
coordinates already in the state.

## 4. Reconstruction, uniqueness, and analyticity

On the selected-minor patch, solve the selected rows for the selected
columns with the 26 omitted tail coordinates set to zero. This defines a
rational level-six function even when the remaining consistency equations
are not satisfied. For a genuine extension, kernel projection injectivity
shows that its level six equals this rational function. Hence every actual
solution state obeys `partial_i z=R_i(z)` with analytic R_i on an ambient
open set where F0 and the minor are nonzero.

To compare two solutions at the same initial state, restrict to the line
`t -> t x`. Both solve

    d z(t x)/dt=sum_i x_i R_i(z(t x)), z(0)=z0.

Ordinary ODE uniqueness proves local equality. Since the vector field is
analytic in both z and the parameter x, analytic dependence of its local
flow gives an analytic map x -> z(x). Compatibility of the three vector
fields away from the actual solution is not required for this argument:
the actual state is already a solution along every such radial line.
The pressure is recovered from its retained gradient with its fixed
initial value. If desired, analyticity of the physical profiles follows
from analyticity of c0(x),d0(x),p(x) and the nonzero pressure gradient.

For formal solutions the same first-order equations recursively determine
all coefficients. The minor is a unit at the base point, so the rational
right sides are well-defined formal series. This proves the stated formal
uniqueness without a convergence assumption.

The theorem makes no existence claim for the chosen fifth jet, no
classification of the complementary minor-zero stratum, and no claim
that the entire rank-two locus is finite type. Those limits are necessary
and are stated correctly.
