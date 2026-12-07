STATUS 01:33 | now: review fixes done | since last: REVIEW.md errors 1-5 fixed (GB IV A.3 p.2827 for (F3)(a); converse = CLAIM conditional; X28/M23 in graph [5b666e97]; instances hand-picked, tau polynomial; c3_vs_q2.py, degrees.py on tracked inputs, outputs identical); Gabrielov 2.8e42; nsimplify removed from jsl_converse.py, output identical | next: none
# M151 notes

Start 2026-12-06 23:39, limit 02:39. Writing from 02:20.

## Done
- Groups 0-5 searched and written up in result.md (00:15). Group 4 settled at two levels (definition, coefficients).

## Dead ends
- Marker MSRI 39 download was the model-theory introduction, not differential fields. NY's p.570 remark is NOT the
  stopping rule (it contrasts first equality vs complete stabilization); the stopping rule is elementary.

## Next
- Optional: term-by-term comparison with LS19's printed second-order ODEs (1-2 h), not needed after Results A, C.

## Group 0 (done 00:05)
- NONE: no published statement implies (N). Closest: Plunk-Helander 2018 (arXiv:1801.02990, JPP 84 905840205):
  linearized about B=e_phi/R in vacuum, QA only: "Global QAS is thereby proved impossible for vacuum fields" (eq. 34,
  l.459 of txt). Dai-Zhang-Wu, arXiv:2612.03976 (2 Dec 2026): QA near circular axis, local rigidity; Thm 2 toroidal
  vacuum: "exact quasi-axisymmetry through degree three forces F = G = 0 at first order". Both RELATED (perturbative).
  Also noted: Burby-Duignan-Meiss, Boozer coords near nondegenerate elliptic axis [their Thm 2.3] (for group 4/5).
## Group 1 (in progress)
- Full texts: Novikov-Yakovenko 1999 (AIF 49, Thm 4 chain length), Gabrielov 1997/99 (arXiv:math/9702229 Thm 3).
- checks/degrees.py: in C^10 (t,c,d,ti,ci,di,a,u,v,e) D has degree 7, rows degree <= 14. Gabrielov bound
  ~ 2^19 * sum_k [14+6(k-1)]^20 ~ 2.8e42 prolongations (corrected after review): form (b) with explicit order, useless numerically.
## Group 2 (first pass 23:50)
- Llibre-Valls 2017 RCD 22:543 (UAB preprint, full text): Thm 1, 2 (Darboux polynomials = codim 1; Thm 2 needs
  Z- or N-independent K-exponents). Our exponents -1,0,0,1,1,2,2,3,4: silent. RELATED.
- Chiba arXiv:1407.1511 (full text): (A1) positive integer weights, f_i, g_i polynomial; Lemma 2.3 (-1 always;
  0 iff balance not isolated), Thm 2.5 (invariance under weighted coordinate changes), Thm 2.9 convergence.
  X75 arclength.md: field rational (denominators K,Kb,Q,Qb units at balance): polynomiality fails formally; proofs
  local. PART.
- X73 curvature_ends.md is a Newton-polygon face analysis: framework of Grigoriev-Singer TAMS 327 (1991) 329-351
  (abstract only). RELATED/method.
## Group 3 (23:55)
- (P3.1) X75 orbit_closure.md l.191-197: uses saturation + invariant-or-generically-transverse + flow-box disc.
  Brunella survey arXiv:math/0212082 Sec. 2 (full text): tang(F,C,p)=dim O_p/<f,v(f)>, 0 iff transverse, finite sum;
  K_F.C = -C.C + tang(F,C); K_F.C = -chi(C) + Z(F,C) (invariant C); Camacho-Sad C.C = sum CS. CITE (surfaces).
- Index count: CS for a component E of div(t) is the residue theorem for (Dt/t)|_E dsigma_E (heuristic, mine);
  automatically satisfied given local data; would need Zariski-lemma sign info (E_i^2<0 for reducible fibres)
  against signs of CS indices = residues of ell at singular points on E. RELATED.
- (P3.2) X83 wall.md, X78 stationary_wall.md: residue derivation dX=1-X^2 (h_F scaled to 1), Taylor flow in
  q=e^v with Euler exponents, resonance/log terms: Briot-Bouquet / Poincare-Dulac type. D-regular place = valued
  differential field with small derivation (ADH terminology). RELATED, no theorem replaces.
## Group 4 (00:05)
- checks/boozer_level3.py, .txt (exact, sympy, mine): in vacuum Boozer coords W=F(F_xG_y-F_yG_x), B.grad=(F/G0)(d_phi+iota d_theta).
  Level 2 <=> QS1 (B1 = etabar cos(theta-N'phi)) with h_F=-lam^2, lam=(iota0-N)/G0, w0=-4 etabar^2 lam.
  Level 3 given QS1 <=> 5 linear eqs; (W-w)_1 = 2 eqs; (H-h)_2 [xy],[y^2] follow; [x^2] remains (C_3 analogue,
  rank-one form x_n^2 confirmed). Constants: M150 dictionary confirmed exactly.
  Constant b's (QS2) satisfy level 3. B2c,B2s constant (LS19 gauge): (W-w)_1[x] forces B20 = const.
  General: deviations from constants form a 4-dim space, mu^2+1, mu^2+9: exp(+-i(iota0-N)phi), exp(+-3i(iota0-N)phi).
  Uniqueness of C (sextupole relation) => modes are not differences of two completions of the same first-order
  data. Closed axis + nonresonance (iota0-N, 3(iota0-N) not in Z) => modes not periodic => level 3 <=> QS2.
  Locally (arcs) level 3 may be weaker (heuristic: defect in a 4-dim family). LS19 l.494-520: X20,Y20 from a
  periodic linear ODE system: QS2 is nonlocal there; C_3 is local.
- GB 1991 (refs/garren-boozer.pdf): counts only (2nd order: 12 functions vs 11 constraints; 3rd: 14 vs 15).
  JSL 2020 (arXiv:2003.06388) Sec. 3.3-3.4: explicit 2nd order (eqs 32-35, potential eq 30), 3rd order counted only.
  Also GB Sec IV A: "curvature must never vanish" (first order), "constant torsion and curvature ... straight
  helix ... cannot form a closed curve" (for group 5).
- 00:05 checks/boozer_gauge.py/.txt (exact, mine): the 4 modes are EXACTLY the change of local flux label
  psi -> psi + a r^3 cos(chi-beta), a r^3 cos(3chi-3beta) (homogeneous solutions of (d_phi+iota0 d_theta)dpsi=0) with
  the induced Boozer-angle change (area preservation; phi_B = potential/G0 fixed). Eigenvectors match by hand.
  => Level 3 <=> "exists a flux label in which |B| is QS through r^2" = GB/LS second-order QS, with exact constant
  dictionary; on a closed axis the flux label is unique at this order iff iota0-N, 3(iota0-N) not in Z (cf. JSL 2020:
  psi_3 needs iota0 not a multiple of 1/3). Definition-level check; NOT a coefficient check of C3.txt.
## Group 5 (00:10)
- BKM 2020 (refs tex, full): Thm 3.2 (QS iff L_u|B|=0, L_u beta=0, L_u b-flat=0), Thm 3.3 (=> L_u B-flat=0,
  div u=0, [u,B]=0), Thm alt (iii) (L_u Omega=0, L_uB=0, L_uB-flat=0); Thm add (L_u(u.B)=0, ...); Thm killingqs
  (QS u Killing iff L_u u-flat=0); l.449 "conjecture of GB is equivalent to u being a Killing field".
  => (F1)(a) u(F)=0: CITE (vacuum: L_uB-flat=d(u.B)=0, so the pair is a QS in BKM's sense). u(G),u(H): one line.
- RHB 2020 (refs/quasisymmetry_conditions.tex l.218-239): triple product (grad psi x grad B).grad(B.grad B)=0,
  u = grad psi x grad B/(B.grad B): RELATED to (F1)(b) W u = grad F x grad G and (F2) H=h(F,G).
- Burby et al. 2024 (refs/admissible_quasisymmetries.tex l.480): "well-known that u is parallel to B along a
  magnetic axis".
- GB 1991 Sec IV A.1 and IV A.3 (refs pdf, p.2827): curvature never vanishes (QS1, IV A.1); constant kappa,tau =>
  straight helix, not closed (IV A.3). (F3)(a): CITE (classical + GB Sec. IV A.3, p.2827; corrected 01:35 after review). (F1)(b) kappa>0: PART (GB, Boozer setting).
- (F3)(b), (L6), (F1)(c), (F2) ellipticity criterion: NONE found.

## Group 4, coefficient check (00:05)
- checks/c3_vs_q2.py (exact, sympy): with K = kappa, Q = -(P+iT)/2 (Bishop angle 0 at the point, alpha' = tau),
  g = nu(kappa sigma - i/kappa), and the Boozer constants hF = -nu^2, omF = 3+B20+3B2c, omG = -3B2s/nu,
  hFF = -nu^2(9/2+3B2c-B20), B20 = (b20+b02)/2, B2c = (b20-b02)/2, B2s = b11/2 (eta = g = G0 = 1):
  C3.txt = (3/2) kappa^2 * Q2 of M23 Theorem 2, identically. Fails with b11 -> -b11 (orientation is sharp).
  M23/X28 are the round-3 re-derivation of the GB expansion (refereed, not in the graph).
## Extra reading (00:00-00:08)
- ADH (arXiv:1509.02588, book, Ann. Math. Stud. 195, 2017) Lemma 4.4.2 p.188-189: d(maximal ideal) in maximal ideal
  implies d(O) in O; definition of small derivation and differential residue field. => our "D-regular" = small.
- OPV (arXiv:1610.04022, Ovchinnikov-Pogudin-Vo) Thms 1-3: elimination bounds for DAEs, RELATED to group 1.
- Llibre-Tian 2021 survey (JMAA 504, 125576) Thm 22: Darboux polynomials vs Z-/N-independent exponents; silent.

## Level 2 refinement (00:16)
- (H-h)_1 is L^2 B1 = hF B1; W0 automatically constant. Two rotating modes; in the helicity frame where one is
  stationary, the other is r cos(chi - 2 beta) = the order-r^2 flux relabeling psi -> psi + a r^2 cos(2chi-2beta)
  (boozer_gauge.py, added). Level 2 <=> QS1 in some label; closed axis: unique iff 2 iota0 not in Z.
  Overall closed-axis condition through level 3: iota0 not in (1/2)Z or (1/3)Z (formal first integral unique).
- GB pdf page headers: third-order count and Sec IV A on p.2826; circular-axis count p.2825.

## Group 0 extension (00:22-00:28)
- RSB22 arXiv:2110.13703 (abstract+intro read): weak QS solvable to all orders, "does not consider force balance";
  needs toroidal current / iota profile choice. RELATED (vacuum is the decisive hypothesis of (N)).
- SPWB21 arXiv:2011.08149 (abstract via fetch summary): exact vacuum QS near a flux surface. RELATED.
- arXiv API sweep (plasm-ph, QS in abstract, 50 newest back to Jan 2024): only DZW26 is rigidity/non-existence.
  RJB24 arXiv:2411.04352: vacuum near-axis expansion ill-posed/divergent (abstract).
- JSL20b eqs (12)-(17), (31)-(34) are the printed 2nd order in potential-multipole variables; pdftotext garbles them;
  a check against C3.txt needs the LaTeX source and ~2 h. Not done.


## Result D: JSL20b printed local second order (00:30-00:57)

- Parsed JSL eqs. (32)-(36) and App. A from the arXiv LaTeX source (`checks/jsl_parse.py`).
- Test (`checks/jsl_vs_c3.py`): level-3 Taylor solution ($Q_2=0$, random rationals) -> $\psi_{31}^s$ from (34),
  integrate rows 1, 3, 4 of (35), row 2 is the compatibility on 3 initial values.
  - As printed: inconsistent, level-3 and control alike.
  - With $M_3[4,3]$ $\sigma\to\sigma'$: consistent (level 3), inconsistent (control). Two instances.
- Own derivation in Mercier coordinates (`checks/jsl_derive.py`): Laplace, $\nabla\phi\cdot\nabla\psi$, QS ratio. The
  first order holds identically. The second-order system is consistent on level 3 and fails on the controls.
- `checks/jsl_compare.py`: derived = printed (32)-(35), App. A, on the constraint (34), except $M_3[4,3]$. The second
  typo is the cos coefficient of $\phi_{31}$ in eq. (30) ($\pi B_0F_0\to\pi B_0F_0\sigma$). It is display only:
  (34) matches the corrected value.
- URGENT-type pitfall, mine and fixed: `sp.lambdify` (8/3) and `sp.sstr` (a constant 1/7) give Python floats. With
  Fractions this silently produced near-zero but nonzero residuals of about 1e-15, so everything read "inconsistent".
  The exact printer `xl` in `jsl_vs_c3.py` fixes it. Results A-C do not use lambdify.

- 00:58 converse (`checks/jsl_converse.py`): changing only kappa_6 first breaks the corrected JSL condition at order 3
  (affine, slope != 0); changing kappa_7 first breaks it at order 4; det d(kappa''',kappa'''',kappa^(5))/d(b) != 0 at
  both instances. So near the instances, JSL-QS2 = level 3.
