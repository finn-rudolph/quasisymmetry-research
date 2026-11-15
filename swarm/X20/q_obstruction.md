# X20: characteristic-zero second-order obstruction at pressure exceptions

Evidence: **exact rational linear algebra plus the written argument below**.
The calculation concerns all of M19's stage-10 variables and profile
coefficients; it imposes no symmetry on the correction.

## Equation map and independent arithmetic

Use the polynomial stage equations

    E=(F E1,E2,E3,F Q), F=B.B,

with exactly M19's row and column conventions. Since F(0)!=0, multiplication
by F is an invertible triangular operation on the retained Taylor
coefficients. Thus its zero set is the original stage zero set. At a zero,
its Jacobian has the same kernel as the original Jacobian. On two tangent
vectors, its second derivative differs only by that invertible row
operation, because the terms differentiating F multiply a zero first
variation. Second-order consistency is therefore unchanged by clearing
the denominators.

`q_arithmetic.py` independently constructs the rational seed series and
performs first and mixed second automatic differentiation of this
polynomial map, using only `flint.fmpq` and `flint.fmpq_mat` arithmetic.
The only imported `Cart` functionality is the monomial/variable/equation
index layout. The seed series, coefficient products, derivatives and
polynomial equations are evaluated over Q afresh. The first rotation
run independently compared every rational Jacobian and base-strain entry
with the modular implementation at both 32003 and 32009. The current
script additionally compares every mixed/pure Hessian column at those
two primes, after reducing its independently computed rational tangent
basis.

At both the rotation pressure seed of `pressure_exception.md` and the
Gaussian translation pressure seed of `translation_pressure.md`, the
completed exact-Q runs give

    rank A=900, dim ker A=64,
    rank(normalized base strain | ker A)=1,
    dim T=63,
    rank[A,H(e,T)]=916,
    rank[A,H(e,T),H(e,e)]=917.                      (1)

Here A=DE and H=D^2E. The matrix T is constructed as the entire rational
kernel of the base-strain map on ker A; e is a rational kernel vector
with nonzero normalized base strain. In particular no numerical rank or
modular rank upper bound is used for (1). Rational reduced-row-echelon
forms determine both augmented ranks over Q directly. The initial
completed rotation output is `runs/q_mixed_L10.json` and `.txt`
(91.5 seconds). The final full audits, including every mixed-Hessian
column at two primes, both passed:

| seed | exact-Q rank triple | completed output | seconds |
|---|---|---|---:|
| rotation | 900 / 916 / 917 | `runs/q_mixed_rotation_L10.json` and `.txt` | 62.4 |
| translation | 900 / 916 / 917 | `runs/q_mixed_translation_L10.json` and `.txt` | 48.7 |

## Why these ranks exclude every transverse first tangent

**Proposition.** At any seed satisfying (1), no twice-differentiable
parameter family of stage-10 zeros has a tangent of nonzero normalized
base strain. The same holds for a formal parameter family whose first
coefficient has that property. This permits arbitrary symmetric tangent
changes and arbitrary correction coefficients in the second-order term.

**Proof.** X18's exact symmetric-low-jet manifold N_10 has dimension63,
is contained in the zero set, and its tangent has zero normalized base
strain. Thus `T_s N_10` is a 63-dimensional subspace of the matrix-defined
T. The dimensions in (1) show equality. As N_10 consists of exact zeros,
differentiating any curve in N_10 twice shows

    H(t,t) belongs to im A for every t in T.        (2)

Polarization gives the same statement for H(t1,t2).

Every tangent w in ker A of nonzero base strain is uniquely of the form
`w=a e+t`, with a!=0 and t in T. Modulo im A,

    H(w,w)=a^2 H(e,e)+2a H(e,t),                    (3)

by (2). The final rank increase in (1) says precisely that H(e,e)
does not belong to `im A+span H(e,T)`. Hence (3) cannot vanish in the
cokernel of A. But a second-order correction z would require
`A z+H(w,w)/2=0` (for the coefficient convention x=s+epsilon w+
epsilon^2 z+...). This is impossible. QED.

The conclusion is invariant under replacing e by a nonzero multiple plus
any vector in T, since (2) absorbs its additional terms into the displayed
mixed space. Thus choosing e through exact rational row reduction does
not restrict which analytic exceptional mode is covered.

## Scope

This is a second-order obstruction for **every transverse first tangent**,
not a proof of local nonlinear rigidity. A branch can first move along
the symmetric locus and acquire a nonsymmetric component at a later
parameter order. Excluding all such higher-contact branches requires a
separate divided-equation or ideal-membership argument. No nonlinear
branch or actual nonsymmetric equilibrium is established here.

Reproduction (one process at a time, all output kept inside X20):

    SW_TIMEOUT=900 SW_MEM_GB=4 swarm/sw run X20 swarm/X20/q_mixed.py --level 10 --case rotation
    SW_TIMEOUT=900 SW_MEM_GB=4 swarm/sw run X20 swarm/X20/q_mixed.py --level 10 --case translation

Redirect each long run into its case-specific text output and poll until
completion. Each script checks its entire residual and tangent equations
exactly before computing the augmented ranks.
