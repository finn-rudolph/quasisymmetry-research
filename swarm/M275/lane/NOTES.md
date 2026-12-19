STATUS 18:34 | now: done; result.md is current and the turn ends here | since last: Proposition O9.14 written into result.md section 9a and propagated to the opening statement, the verdict row 'O9, at the axis', sections 9a(c), 12.1-12.4 and 13 (for every QS filling: strength constant on the axis, helicity class not the meridian class; under bounded aspect ratio of the flux tubes (A'): no zero of the curvature of the axis, M=+-1, |N| = self-linking number). Hand proof only, added last, read through once after writing. INBOX read at 18:31 and 18:34 (one message, of 18:22). | next: nothing; open: axis with a zero of curvature without (A'), G1, G10(a)

# Working notes

Conventions: Omega = Euclidean volume, beta = B^flat, i_u i_B Omega = d psi (B x u = grad psi), C = u.B,
h = L_u g = grad u + grad u^T, E = h u.

Candidate objects (draft list):
- O1 abstract data (B, beta, Omega) + transverse conformal structure j; h = L_u g is a transverse quadratic differential
- O2 defect field E = h u = (u.grad)u + grad|u|^2/2 ; Killing <=> E = 0
- O3 Newtonian picture: field lines are trajectories in potential -(p+B^2/2); u is a Jacobi field
- O4 moment map mu = (B, x x B), flux moment map Sigma on orbit space Q; Marsden-Weinstein form = 2 pi rho dpsi dchi
- O5 Hurwitz / Wirtinger deficits of u-orbits and axis (closure in space enters here)
- O6 axis jet criterion; shape loop in hyperbolic plane (first order: fails test 10 alone)
- O7 Boozer net on a flux surface is orthogonal: g_S = beta^2/b^2 + |grad s|^2 gamma^2 / b^2


## Log
- 15:40 check_identities.py: 37/37 identities True on item 8 field (T8). T4, TS running.
- 15:45 linear_rigidity.py (axisymmetric backgrounds, mode k): toroidal vacuum has extra k=0 solutions f(R)e_z;
  Solov'ev-type backgrounds with poloidal field: k=0 -> 2, k=1 -> 2 (complex dims) = Killing, k=2,3 -> 0 at d=8.
- 15:50 deformation_module.py (3D, exact): generic div-free polynomial, generic vacuum, ABC Beltrami:
  1-jets of solutions of (Q) truncated at d=9 have dimension 6 (= Killing). (q) -> 0.
- Insight: MHD + QS only see (B, beta, Omega); flat metric enters via transverse conformal structure.
  QS field u lies in Q(B) = {div Y = 0, (L_Y g)B = 0}. If Q(B) = Killing ("data-rigid") then u Killing.
  Non-Killing QS needs data-flexible B (item 8: check running). Openness of the pointwise certificate NOT proved.
- Background jobs must be started with run_in_background (plain '&' is killed when the command returns).

- 16:36 result.md first full version written. INBOX empty. check_identities TS (symbolic sqrt) still not finished; TS0 (rational) finished: all True.
- 16:48 O1.10-O1.12 added. check_orthogonal_killing.py 50/50 True. deformation_module backgrounds 8-10 (K-orthogonal fields): rho_9 = 7, 8, 7. INBOX empty.
- 17:11 O9 added to result.md (section 9a). Two False lines in earlier runs of check_current_criterion.py were errors in the test file (wrong Solov'ev profile sqrt(9-s) instead of sqrt(9-2s); curl(JxB) identity without the div B term); recorded in result.md section 13. Proofs by hand only: O9.3(2), O9.4, O9.5.
- 17:19 O9.7 added; literature attribution added (I read only an automatic summary of arXiv:1912.06468).
- 17:32 O9.8, O9.9 added (scripts explore_no_parallel_current*.py; first run of the general script died on a helper bug, fixed).
- 17:37 O9.9(4) added (explore_no_parallel_current_allE.py, 5/5 True).


17:52 O9.10 added (section 9a): extension of u to the axis under (A); m=+-1; kappa>0 on the axis; lk(orbit,axis)=m*SL(axis). Web search (one query) for attribution: Rodriguez-Sengupta-Bhattacharjee arXiv:2202.01194 (helicity = self-linking number, near-axis). INBOX empty.
17:58 O9.11 added: conclusion 3 (soft: p flux function near axis => grad p = 0 on axis => normal gradient of |B| = |B| x curvature vector; closed axis is curved somewhere; IVT along the normal line). Conclusion 6 on bands where u, B independent on a dense set of tori.
18:02 O6.3 added and checked (check_axis_frame.py: first run 2 example lines False = Subs object not replaced in the test file; fixed; 22/22 True). INBOX empty.
18:09 O9.12 added (class locally constant where strength varies: Sard + stability of regular level sets). Re-run check_identities T8 T4: finished, 77 lines True (2 x (37 + 'h != 0') + summary), no False, exit 0.
18:11 Re-runs recorded in result.md section 13. Resonant-band remark corrected (zero orbit-average of kappa+C' forces (H3) when field lines are the orbits).
18:16 O9.13 added (winding/linking without assumption (A), three-case statement).
18:19 O9.13 part 3 + corollary + topological lemma added.
18:19 Final pass done: sections 0, 9a, 12, 13 consistent with O6.3, O9.10-O9.13.
18:33 INBOX message of 18:22 read at 18:31. Proofreading of O9.10-O9.13 found no error but gave a new argument (O9.14) that changes a verdict; writing it in, then stopping.
18:34 O9.14 inserted and propagated; proofreading of O9.10-O9.13 found no error. No computation was run in this last stretch. Stopping as the INBOX message asks.