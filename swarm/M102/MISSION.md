Last updated 2026-11-26 13:36 by the M102 prior-art check (Claude Opus 5.5)

# M102: no brief. I86 is answered by the prior-art test; no lane is recommended

## The question (agreed 26 Nov; `rounds/R11/IDEAS.md` I86)

Do the denominators of (i)'s fixed-support certificates (X38, M69; degree about 1600 per parameter direction) contain
the norm of det S over the stage-9 cover, the equation of the image of M96's pitchfork surface H? Follow-ups for a
lane: why are the certificates so large; is the Cramer identity S v = L F (6cde18ab) a smaller certificate off H;
what remains on H and on E_T.

## Why there is no brief

The search and the first test answer it (`PRIOR_ART.md` Sec. 0, 4; CLAIM, mod p):
- No. X38's three sections pairwise share only linear factors (and one order artefact, Fq) on five lines at two
  primes, so the norm divides at most one of them; and rerun at the primes where H points are known, the sections are
  regular at H points (5 of 6 at the two E_T jets mod 43, 53, against 18-36 % singular controls; 15 of 54 at M96's
  H points mod 11, 13, against 58-72 %; `PRIOR_ART.md` Sec. 4).
- The follow-ups are answered by facts already in the graph: off pi(E_T) (i) is proved for all parameters in
  characteristic 0 (dd5bb762, 2755f7f2), so no certificate is needed there; on H off E_T layer 2 of 6cde18ab settles
  it; on E_T (i) is the open core (K71), walled by E_T's size (K63). A flat certificate's size is its support's (K65)
  and carries no locus of the cover.

A brief built around the question would ask a lane to re-derive this. Recommendation: no lane; a short referee for
`PRIOR_ART.md` (batchable with M100, M101); I86 closed, not carried over.

## If the user wants a lane anyway

The only follow-up with a measurable output, and why I would not run it:
- **Question:** deg pi(H) and N_H on one line mod 65521 (the size a Cramer-type certificate would have).
- **Method:** M96's `e2_cramer.py` engine at all orbits of the fibre (maxdeg 536), the product over all 536 jets of
  det S with a Galois-equivariant normalisation of the left kernel of C (e.g. its reduced echelon form on fixed
  pivot rows, whose minors then enter as known poles), at deg + 1 or more values of t, then rational interpolation;
  deg pi(H) is unknown (hundreds to thousands), so a cluster array of a few hundred core-hours (about 40 s a fibre
  at 65521, 1.7 GB, M96).
- **What we learn if it works:** one number (deg pi(H)) and a polynomial to compare with the denominators, which
  Sec. 4 of `PRIOR_ART.md` already compares at points. **If it fails:** nothing.
- **Kind:** target lane (named deliverable: N_H on one line, its degree, its gcd with M69's denominators; stop when
  they are in). **Model:** Opus (a measurement). **Cores:** any four; the array on the cluster. **Required reading:**
  `PRIOR_ART.md` Sec. 5. **Standards:** `rules/COMMON.md`; the normalisation's poles checked against an independent
  evaluation at two t values.
- **Why not:** no decision of the project depends on deg pi(H); the answer to I86 does not change with it.
