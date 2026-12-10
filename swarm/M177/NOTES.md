STATUS 19:47 | now: review of the statements, English update, result.md | since last: Defs (CertModArith, CertElim, CertMinor), 4 soundness statements, 8 witnesses proved (decide +kernel), generator + data, check.sh PASS | next: reread statements, fix English (7b eliminants, residue 1036), result.md

# M177 notes (kinds 7 and 8: resultants, gcds, integer determinants)

Plan (forms; all light):
- 7a resultant: inputs f, g = lists of CPoly (coefficients in U, ascending; Cert.eval meaning), eliminant in r
  variables as sparse terms with exponent lists (degrees may exceed 255), content; checked at the grid
  prod_j [1, D_j + 1] (D_j = n deg_j f + m deg_j g) by Euclid mod M = 2^K - 1 (M173's resAtE), range check
  N! c^N + |R(w)| < M, gcd(F, M) = 1; head: lengths, variables < r, eliminant degrees <= D_j (referee E5).
- 7b coprime/gcd: P_i = G_i S_i (dense, exact), p prime (kernel trial division), p does not divide lc(S1),
  gcd(S1, S2) = 1 mod p (M173's coprimeModP) => IsCoprime over Q (referee verdict 6: nontrivial gcd g^2).
- 8a nonzero minor mod p: full sparse matrix + row/col selection, salted packed elimination (M173 nonsingModPkR),
  segments with stored checkpoints => det(minor) != 0 over Z and rank over Q >= N.
- 8b small exact determinant: dense matrix, d, elimination mod M with unit pivots and pivot search => det = d.
Witnesses: X89 C8 (resultant (1,3,5); gcd g^2 of the two full guards), M173's C3 minor 161 (1,3,5) in 2 segments,
C6 3x3 (det -90720, from M165 n0.tex l. 258).
