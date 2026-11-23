Last updated 2026-11-22 22:02 by X41 (Codex), structural assistant

# On-support finite algebra and the remaining exact degree-drop factors

Evidence: exact rational source identities, exact finite-algebra modular traces, and the finite/properness argument below. The new certificates await independent replay. The degree-drop factors require the separate exact calculation of `guard_boundary_empty.md`; no all-parameter emptiness is claimed from an incomplete projective fibre.

The off-support proof `guard_off_finite.md` places every nonzero-offset original solution on the exact line-specific support L_r(A,z)=0. The zero-offset case is excluded for all parameters by the independently replayed `guard_zero_finite.md`. Write L_r=D(z)A+C(z). The exact Bezout identity gcd(D,C)=1 shows that D cannot vanish at an affine point of L_r. Hence A=-C/D everywhere on this support, without dropping a parameter fibre.

## 1. A universal compatibility which needs no cofactor-pivot guard

Let N be any n-1 selected rows of the necessary linear offset matrix, with cofactor vector w. For two ORIGINAL zero-constant quadratic rows write

    f_i(e)=l_i(e)+q_i(e),

where l_i and q_i are homogeneous of degrees one and two. Every nonzero-offset solution satisfies

    H=l_1(w)*q_2(w)-l_2(w)*q_1(w)=0.

If w=0, this identity is immediate. If w!=0, N has rank n-1 and its kernel is the line spanned by w. Thus e=delta*w with delta!=0, and the two original equations give l_i(w)+delta*q_i(w)=0. Their determinant is H=0. This argument covers every degeneration of the selected cofactor; no component is discarded by inverting a coordinate of w.

`guard_on_finite.py` uses the RAW cofactor vector of the A-cleared selected rows, before dividing any B-cover content or kernel-pivot norm. The only substitution denominator is D, which has already been excluded as impossible on L. It computes H directly from the two original rows and stores their coefficients, clearing powers and exact polynomial H. For r=-16,-8,8, H has degrees(9,45) in(B,z); at r=2 these are(9,69).

## 2. Finite background models

The earlier explicit core product contains every on-L parameter, including all denominator and leading-pivot exceptions. Its squarefree factorization over Q is verified by multiplication in `guard_on_factor.py`. After removing the impossible D-root, its factors have degrees

| r | Factor degrees |
|---|---|
| -16 | 4,19,24,38,68 |
| -8 | 4,19,22,38,68 |
| 2 | 4,19,28,37,66 |
| 8 | 4,19,22,38,68 |

No factor is asserted to contain an actual solution. Let W be any retained product of these monic factors and work over O=Z_(65521). All rational coefficient denominators are p-units. A is regular on the finite parameter algebra O[z]/W because D is a unit. The necessary background equations, together with the universal H, supply B-cover polynomials. The same leading-ideal argument as `guard_off_finite.md` makes B integral: their leading coefficients generate the unit ideal after reduction on each rational parameter piece, and Nakayama lifts this ideal to the unit ideal. Any rational leading degeneration is split and retained before using this argument.

The modular Euclidean traces use the entire finite parameter algebra, splitting every nonunit coefficient by coprime factors rather than dividing it. The degree4 and degree24/22/28 factors have unit B ideals. On the remaining degree125 (122 at r=2) algebra, B is a linear graph B0(z). Evaluating all actual module minors either excludes a component or supplies a kernel line with a verified unit pivot over the finite rank-drop quotient.

## 3. The scalar compactification and its limitation

Substitute e=delta*w_normalized into the ORIGINAL shifted rows, preserving each row's offset degree before modular reduction. Their individual homogenizations in P^1 have no point at infinity when the top scalar coefficients generate the unit ideal of the finite residue algebra. The affine scalar Euclidean traces and this leading-ideal witness together exclude the entire geometric special fibre. Properness over O then excludes the generic fibre; this is the finite/properness argument of `guard_generic_finiteness.md`, now over a finite parameter algebra rather than a rational function field.

This succeeds on the exact degree19 and68 factors (degree19 and66 at r=2). The commands with `--exclude-degree 38` or `--exclude-degree 37` explicitly remove the ONE named rational factor before replay, so there is no inference from merely selecting a convenient mod-p component. Files with suffix `_sans38` or `_sans37` are the closed finite models for the complement of that exact rational factor.

On the remaining degree38/37 factor, every original scalar polynomial loses one degree modulo p. The projective special fibre therefore has a point at infinity, and the properness argument does not exclude it. An original row becomes linear modulo p, but dropping its quadratic term only for that reason would be invalid. `guard_on_exact_exception.py` performs exact rational finite-algebra reduction to establish the cancellation before using the reduced-degree equation. It has completed successfully on all four lines; see `guard_boundary_empty.md` for the full conclusion and exact forcing rows.

## 4. Current consequences and resource correction

All four `_sans38`/`_sans37` computations have finished. They first confine the full original parameter projection to the explicit degree38/37 factor of `guard_on_factor_<line>.json.gz`. The additional exact cancellation now excludes each of those factors as well. Thus the earlier finite bounds of76/74 possible nonzero h-values have been sharpened to emptiness on all four lines; see `guard_boundary_empty.md`.

The first complete r=2 arithmetic traversal exceeded the200MB light-work boundary while serializing the retained tree; all completed leaves were saved, and no conclusion was based on the stop. The serializer now streams JSON and bounded compressed chunks. The required complement rerun completed in38.7 seconds at122MB; the separate `--only-degree 37` diagnostic completed in9.4 seconds at63MB. This was a storage issue, not a mathematical obstruction.
