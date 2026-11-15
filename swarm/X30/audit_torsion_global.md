# Independent audit of the all-eta pure-torsion obstruction

Status: **PASS, exact arithmetic.** `runs/audit_torsion_global.json` records
`verified: true` and the log ends in `EXACT_ALL_ETA_TORSION_AUDIT_PASS`.
The initial complete replay took 0.100 seconds. The strengthened replay,
adding direct exact Sylvester determinants, also passed in under one second.

The target theorem is `scope_torsion_global_theorem.md`: on the circular,
stellarator-symmetric, particular-beta formal branch with nonzero eta and nu,
a pure mode2 first variation with zero curvature and nonzero torsion cannot
extend to second order in axis amplitude. The algebraic conclusion is stronger:
the retained normalized coefficient system has no complex solution with
`x*y != 0`, where physically `x=nu^2>0` and `y=eta^4>0`. This does not assert
nonexistence for the other all-eta first-curvature charts or for general fields.

## Scope and independent implementation

`audit_torsion_global.py` imports none of the producer scripts or their
prescribed-guard rational algebra. It performs the following exact checks.

1. Starting from `scope_eta_mode2_e2.json`, it verifies the amplitude-degree
   support and extracts all seventeen pure-torsion equations. It restores
   each recorded scalar and x,y monomial to check the full exact identity
   with `scope_torsion_all_eta_system.json`, including the equation labels
   and both string and sparse-coefficient representations.
2. Using the recorded scalar-profile rational functions, it evaluates all
   eleven first-order and all six quadratic original equations. It forms
   ordinary polynomial common denominators by gcd/lcm, independently of
   the producer's factor-vector arithmetic. The first eleven vanish and
   the other six equal the exported reduced rows with their recorded
   scalar and denominator restored. Every denominator is a monomial in
   the known nonzero x,y.
3. It extracts the six rows `(A_i,B_i,C_i)` from the actual reduced source
   equations, checking their linearity in the two geometry unknowns. It
   computes the four selected three-by-three augmented determinants by
   their six signed products. It restores and checks every removed x,y
   monomial and nonzero rational content.
4. It recomputes each of the three exact Q resultants using FLINT's
   multivariate resultant backend; the producer used SymPy's Q[y]
   polynomial resultant. It additionally assembles each fixed-size
   Sylvester matrix and computes its exact determinant by fraction-free
   Bareiss elimination over Q[y], independently of both resultant routines.
   Complete exact polynomials are compared up to an explicitly checked
   sign; no sampled y values are used. The initial strict equality test
   exposed a sign difference for the odd-degree pairs02 and04. A nonzero
   constant has no effect on resultant vanishing or this proof; both
   backend and direct-determinant signs are saved in the audit JSON.
5. It checks the complete quotient identities, all five univariate degree
   preservation claims modulo101, both explicit modular Bezout identities,
   and the exact y=1 specialization, including every removed factor.

The source first-order classification uses the nonzero determinants proved
in `scope_chart_cover.md`, Section3: `-48*x*y`,
`-331776*x^2*y^5`, and `642105999360*x^2*y^13`, together with the pressure
compatibility and the displayed one-dimensional kernel. This audit freshly
checks all equations at the unique substitutions but does not independently
recompute that complete determinant/classification chain. Its logical use is
explicit: uniqueness makes every original solution use the same scalar data,
so inconsistency of the six reduced rows excludes the original chart.

## Proof that the checked data imply the obstruction

Consistency of `A_i*K2+B_i*T+C_i=0` means the augmented matrix has a nonzero
kernel vector `(K2,T,1)`, so every three-by-three minor vanishes. This remains
necessary when the two geometry columns lose rank. Removing only x,y
monomials and nonzero constants preserves necessary vanishing on `xy!=0`.
Let f0,f1,f2,f4 be the checked normalized minors for rows
`012,013,014,023`.

An original solution forces the three fixed-degree Sylvester determinants

    R01=Res_x(f0,f1), R02=Res_x(f0,f2), R04=Res_x(f0,f4)

to vanish at its y coordinate. This necessary implication holds even if a
leading x coefficient vanishes there. The exact checked identities are

    R_ij = c_ij * y^18*(y-1)^4 * H_ij,

where each c_ij is a nonzero rational number and the integer H_ij have
degrees94,88,93. The checker verifies their coefficient arrays rather than
trusting a reported gcd. Their degrees survive modulo101, where the supplied
polynomial multipliers give a literal three-way Bezout identity equal to1.

Here is why that modular identity is a characteristic-zero proof. If the
three integer H's had a positive-degree common Q factor, choose a primitive
integer representative. Gauss's lemma makes it divide each H over Z. Since
the leading coefficients of the H's survive modulo101, the leading
coefficient of the common factor must also survive. It would therefore
remain a positive-degree common modular factor, contradicting the verified
identity1. Thus gcd_Q(H01,H02,H04)=1. In one variable this means they have no
common root over any extension of Q. All three R's can consequently vanish
only when `y^18*(y-1)^4=0`. With y nonzero this forces y=1.

The checked specializations of f0,f1 at y=1, after nonzero rational content,
are integer polynomials of degrees5,6. No x power is discarded in the actual
certificate. Both degrees survive modulo101 and their verified two-way
Bezout identity equals1. The same Gauss-lemma argument excludes every common
complex x root. This contradicts the necessary minors at y=1 and completes
the exclusion on xy!=0. No other divisor was removed and no geometry rank
assumption was added. QED.

## Reproduction

    SW_TIMEOUT=10 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/audit_torsion_global.py > swarm/X30/runs/audit_torsion_global.txt 2>&1

The script writes only its audit JSON under X30. The complete source,
minors, resultants and modular coefficient arrays are the files named in
`scope_torsion_global_theorem.md`.
