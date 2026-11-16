# M25 result: the stellarator-symmetric vacuum problem as an ODE system on the symmetry line

Status (16 Nov 2026, draft; updated at the end of the lane): **the ODE system on the line is derived explicitly and
verified; its low-order structure is proved (exact identities over Q); on slices every branch that the chi-only system
covers is decided by exact computation mod p; the umbilic line is decided with parameters; the generic branch is NOT
decided for all second jets.** No non-symmetric field, formal solution or torus was constructed; no unconditional
non-existence theorem is claimed. Statements and proofs: `theorem.md`. Working history: `NOTES.md`.

Notation (theorem.md, Lemma 3): on the symmetry line l, at a point with |B0| = b: k = b'/b = F'/(2F), h = turning rate of B0,
u0 = (e_par - a e_perp)/b, W = 2 k g b^6, s = b * (strain of u on l); second jet of X27 / X29 / M22 / M24: (a, h, k, r, t) with
r, t given by Lemma 3 (c). Dilation normalisation k = 1. "Nominal stage" = X29's stage (order of the jets of chi used).

## 1. What is proved (LEMMA level: hand proofs and exact polynomial identities over Q)

| Statement | Where | Check |
|---|---|---|
| **Lemma 1.** On W != 0, E <=> {Delta chi = 0, T = det(grad F, grad G, grad H) = 0, D = grad W.(grad F x grad G) = 0}, u = grad F x grad G / W. T, D are sigma-odd. | theorem.md Sec. 1 | hand proof |
| **Proposition 2.** The line system: polynomial ODEs in lambda = c_1'/c_1, gamma_3, gamma_5, ...; (T)_{w^n} determines gamma_(n+4) with pivot -(n+4)(n+3)(n+2)(n+1) V00; the conditions are (Delta^k T)_{p,0}, (Delta^k D)_{p,0}, of stage p + 4 + k, linear in the top jets. (M24's Lemma S' made explicit.) | Sec. 2 | exact for all components of stage <= 9 (`tower.py`, `t27_pivots.py`); validated against a Cartesian computation (`t2_validate.py`) |
| **Lemma 3.** Real line functions (k, h, a, g) and the strain: 24 gamma_3 = (-5k^2-3h^2+3k'-2ga) + i(2g-6kh+h'); 4ks = 2(ka)' + 4kh - 4(k^2+h^2)a - (1+a^2)g. | Sec. 3 | `t10`, `t11`; exact solution check `t24_exact_check.py` |
| **Proposition 4.** Level 1 is ONE real ODE: 2k^2 g s' = S1 (48 terms, displayed). At zero strain: S1 = 2k^2(8kh+g) U_im - 4k^2(5k^2+4h^2+ga-4k') U_re, U = c_1 (u_c)''. | Sec. 4 | `t12`, `t15`, `t25_identity_S1.py`, `t28` |
| **Proposition 5.** Level 3 is: g''' determined (pivot s a), k'''' determined (pivot h a), and ONE ODE CA = 0 of stage 5 (911 terms, linear in k''', h''', g''); the second candidate condition is a multiple of CA. Generic phase space: 12-dimensional. | Sec. 5 | `t13`-`t16` |

Consequence of Proposition 4 for M24's statement (B): on a symmetry line with zero strain, (B) (u0'' = 0) is equivalent to
U_re = 0 wherever 8kh + g != 0.

## 2. What is decided by computation (CLAIM level: exact arithmetic mod p; msolve Groebner bases)

(to be completed)

## 3. What remains open

(to be completed)
