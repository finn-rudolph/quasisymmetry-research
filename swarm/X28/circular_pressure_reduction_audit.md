# Audit of pressure pseudo-remainder reduction

**PASS: exact independent computation and ideal-equivalence proof.** The files audited are `circular_parametric_reduce_pressure.py`, `runs/circular_parametric_reduced_pressure.json`, and the corresponding `.sing` input. This audit does not claim the bounded Singular run finishes or yields a unit ideal.

`circular_pressure_reduction_audit.py` independently recomputes all20 remainders by sparse coefficient arithmetic, without calling the original `Poly.prem` routine. It checks every exported reduced polynomial, every factor removed, all20 row labels, and the exact Singular input. The successful log is `runs/circular_pressure_reduction_audit.txt`; elapsed computation was1.6seconds, and no process remains running.

## Proof that the ideal is unchanged after the stated saturation

Work in `A=Q[x,P,w]` and let `g=x*w*(w-1)`. The first-order compatibility polynomial F has degree3 in P and leading coefficient

```
a=9w^3.
```

This equality is checked exactly, not merely up to generic specialization. In the localized ring `A[g^(-1)]`, x, w, and w-1 are units, and therefore a is a unit.

For an original augmented minor M of P-degree m>=3, polynomial pseudo-division gives

```
a^(m-2) M = Q_M F + R_M,    degree_P R_M < 3,
```

where `Q_M,R_M` belong to `A`. One can verify this identity by the following elementary iteration. Start with `R=M` and `Q=0`. For k=m,m-1,...,3, let `c_k` be the coefficient of `P^k` in the current R and replace

```
R <- a R-c_k P^(k-3)F,
Q <- a Q+c_k P^(k-3).
```

After the iteration, the displayed identity follows by induction and the P-degree is at most2. The independent audit uses this iteration directly. It covers all20 minors, whose original P-degrees range from4 through8.

Because F is retained among the ideal generators and a is a unit after localization,

```
(F,M)=(F,R_M)  in A[g^(-1)].
```

Indeed the pseudo-division identity expresses R_M in `(F,M)`, and multiplication by the inverse of `a^(m-2)` expresses M in `(F,R_M)`. This is equality of ideals, not just a statement about points on an unspecified generic set.

The cleaning operation replaces R_M by an exported polynomial `Rtilde_M` satisfying

```
R_M = c x^i w^j (w-1)^k Rtilde_M,
```

with `c` a nonzero rational and `i,j,k` nonnegative integers. The audit verifies this factorization for every minor by exact polynomial division. It then removes only the three listed factors from the quotient and requires the remaining quotient to be a nonzero rational constant. In the actual output all i are zero; the larger powers of w and w-1 are consequences of pseudo-division. No additional factor, pressure-dependent expression, or second-order pivot H is removed. These cleaning multipliers are units in the same localization, hence

```
(F,M_1,...,M_20)=(F,Rtilde_1,...,Rtilde_20)
                                  in A[g^(-1)].
```

Equivalently, introducing the single variable `sat` and the relation `sat*g-1` presents the localization. Modulo this relation each factor of g is invertible: for example `w^(-1)=sat*x*(w-1)`. Consequently the original and reduced ideals with this saturation equation are equal in the quotient ring, and they have identical unit-ideal status in `Q[sat,x,P,w]`.

## Export checks and scope

The audit verifies that the reduced JSON retains the same F and all20 labeled minors. Its recorded method is pseudo-remainder reduction in P. It verifies byte-for-byte that the Singular file contains precisely F, the20 cleaned remainders, and `sat*x*w*(w-1)-1`, in characteristic zero, followed by `slimgb(I)` and the output commands. The only pressure leading coefficient used is `9w^3`, which is nonzero everywhere on the already declared generic branch. There is no unsupported division and no extra saturation beyond `x*w*(w-1)`.

Thus a characteristic-zero unit ideal from the reduced input would have exactly the exclusion implication proved in `circular_normalization_audit.md`: no generic-branch second-order extension, including points where the optional two-column pivot H vanishes. The separate exceptional-divisor analyses and all physical/formal hypotheses remain necessary. An unfinished computation or a modular result alone does not establish this characteristic-zero unit-ideal claim.
