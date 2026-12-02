STATUS 13:45 | now: writing the audit of M35 Prop. 1 (engine_audit.md), the hand derivation of levels 1-2 (line_formulas.md), M26 transfers | since last: footing items listed; 3 symbolic checks ALL OK (c1 transcription of pline.eqs for arbitrary fields, c2 vector identities, c3 levels 1-2 by hand = engine) | next: route (a) restatement of (AX_p) and A_p's hypotheses; result.md

# M134 notes (review lane: footing of Theorem A_p)

## Footing items (what A_p's proof uses)
1. M35 Sec. 0: (S) and its identities (u.B = 1, B x u = grad psi, div u = 0 [needs P != 0], [u,B] = 0,
   S_u B = -(l/2) grad psi, u(F) = 0; v = c(psi) u in V(B)). Hand-checked; identities c2_identities.py.
2. M35 Sec. 0: (1.1_p), (E0_p): hand derivation from levels 1-2 (b_01, psi_20); matches engine (c3_level2.py).
   S_v on l has one component s^ (parity + S_v B = 0); v|_l = m_v.
3. M35 Prop. 1 necessity (all levels): audit of pline.py: eqs() transcription proved for arbitrary fields
   (c1_transcription.py, sympy, with control); gauge = change of variables (product rule, no symmetry needed);
   pivots read off; beta_{0n} enters Q at degree n-1 only in the (n-1,0)/(0,n-1) slots; parity.
   Qn = F u(F) = 0 needs P != 0 (div u = 0 comes from div curl B = -P div u).
4. M26 l. 1768: Prop. base with (L'): its proof uses only B != 0, B perp l on I, v anti-invariant, S_v B = 0,
   div v = 0. Sound.
5. M26 Lemma 1G: re-read; identity (I2) symbolic; sound for any smooth div-free B with (L').
6. M26 Cor. 3P: induction + analyticity + Killing => affine. Sound.
7. M26 l. 1777 (axis): A_p needs only Lemma A with pressure (F' != 0 at crossing) + Q definite => Lap_perp p != 0.
   W and Lemmas B, N not needed if A_p's hypothesis W(x0) != 0 is replaced by Lap_perp p(x0) != 0 (M35 REVIEW E6).
8. (AX_p) is stated through the engine => A_p uses the engine at all levels <= L. Route (a): engine-free form.

## Dead ends
- (none yet)
