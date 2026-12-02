STATUS 13:18 | now: DONE (result.md written) | since last: Prop. 1 audit (engine_audit.md), symbolic Cartesian identity at levels 4, 6 ALL OK (c4), g = W/(2k b^6) symbolic (c5), M26 transfers written out, A_p assembled (theorem_Ap.md) | next: none; cluster CART8 (level-8 confirmation) pending, not blocking

# M134 notes (review lane: footing of Theorem A_p)

Verdict: the footing of Theorem A_p is complete; no error found; A_p can be graded ACCEPTED (see result.md).

## Done (files in swarm/M134/)
- c1_transcription.py: pline.eqs() complex transcription = Cartesian (S) for ARBITRARY fields (sympy; control). ALL OK.
- c2_identities.py: vector identities (I1)-(I5) for arbitrary fields. ALL OK.
- c3_level2.py: hand levels 1-2 and s_u (E0_p) = engine, symbolic. ALL OK.
- c4_cart_symbolic.py <L>: symbolic Cartesian identity at a general point; L = 6 ALL OK in 11 s, 0.62 GB (c4_L6.txt).
  L = 8 killed locally above 6 GB (c4_L8_local_killed.txt) -> cluster CART8 (cluster/README.md), confirmation only.
- c5_W.py: M26's W = B.(grad F x grad G) equals 2 k g b^6 with M35's g, symbolic. ALL OK.
- line_formulas.md (M35 Sec. 0 by hand), engine_audit.md (Prop. 1 necessity, all levels; needs P != 0),
  m26_transfers.md (T0-T4), theorem_Ap.md (assembled proof; optional (AX_p)^jet), result.md.

## Corrections found (statements only)
- Prop. 1 needs P != 0 (or P not identically 0) for Qn = 0 (div u = 0 comes from div curl B = -P div u).
- Scaling to K(x0) = 1 at levels > 6: by dilation + half-turn about the y-axis (geometric), not homogeneity.

## Dead ends
- Level-8 symbolic check on the workstation: engine alone > 6 GB. Not reformulated (not needed for the proof).

## If continued
- Read CART8's c4_L8.txt when it returns (expect ALL OK).
- Optional: exact order bookkeeping for (AX_p)^jet (engine stage L -> jet order L'), ~1 h.
