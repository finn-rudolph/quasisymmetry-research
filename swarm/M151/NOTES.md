STATUS 23:50 | now: group 2 done in part, going to group 3 | since last: group 0 NONE (closest: Plunk-Helander 2018 linearized QA; Dai-Zhang-Wu arXiv:2612.03976, QA near circular axis); group 1 Gabrielov/NY bounds ~1e43 | next: group 3 foliations, then group 4 computation
# M151 notes

Start 2026-12-06 23:39, limit 02:39. Writing from 02:20.

## Done

## Dead ends

## Next

## Group 0 (done 00:05)
- NONE: no published statement implies (N). Closest: Plunk-Helander 2018 (arXiv:1801.02990, JPP 84 905840205):
  linearized about B=e_phi/R in vacuum, QA only: "Global QAS is thereby proved impossible for vacuum fields" (eq. 34,
  l.459 of txt). Dai-Zhang-Wu, arXiv:2612.03976 (2 Dec 2026): QA near circular axis, local rigidity; Thm 2 toroidal
  vacuum: "exact quasi-axisymmetry through degree three forces F = G = 0 at first order". Both RELATED (perturbative).
  Also noted: Burby-Duignan-Meiss, Boozer coords near nondegenerate elliptic axis [their Thm 2.3] (for group 4/5).
## Group 1 (in progress)
- Full texts: Novikov-Yakovenko 1999 (AIF 49, Thm 4 chain length), Gabrielov 1997/99 (arXiv:math/9702229 Thm 3).
- checks/degrees.py: in C^10 (t,c,d,ti,ci,di,a,u,v,e) D has degree 7, rows degree <= 14. Gabrielov bound
  ~ 2^19 * sum_k [14+6(k-1)]^20 ~ 1e43 prolongations: form (b) with explicit order, useless numerically.
## Group 2 (first pass 23:50)
- Llibre-Valls 2017 RCD 22:543 (UAB preprint, full text): Thm 1, 2 (Darboux polynomials = codim 1; Thm 2 needs
  Z- or N-independent K-exponents). Our exponents -1,0,0,1,1,2,2,3,4: silent. RELATED.
- Chiba arXiv:1407.1511 (full text): (A1) positive integer weights, f_i, g_i polynomial; Lemma 2.3 (-1 always;
  0 iff balance not isolated), Thm 2.5 (invariance under weighted coordinate changes), Thm 2.9 convergence.
  X75 arclength.md: field rational (denominators K,Kb,Q,Qb units at balance): polynomiality fails formally; proofs
  local. PART.
- X73 curvature_ends.md is a Newton-polygon face analysis: framework of Grigoriev-Singer TAMS 327 (1991) 329-351
  (abstract only). RELATED/method.
