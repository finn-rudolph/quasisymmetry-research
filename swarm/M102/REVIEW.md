Last updated 2026-11-26 14:15 by the batched short referee of M101 and M102 (Claude Opus 5.5)

# M102 review: certificate denominators and the norm of det S (R11 I86), prior-art check without a lane

Refereed: `PRIOR_ART.md` (Sec. 0, 4, 6), `MISSION.md` (the candidate records) and `prior/`. The user decided on
26 Nov that no lane is launched. Evidence words: `rules/COMMON.md`. My scripts and logs: `review/`; every run through
`swarm/sw run M102` on cores 12-15, at most two heavy runs at a time (about 20 core-minutes).

Summary: the answer "no" stands, and it rests on the gcd data of X38's own sections (verdict 1). I recomputed that
data from M69's committed files with my own code, and it reproduces exactly. The direct test (verdict 2) reproduces
too. Its sections are the pipeline's sections at small primes, which differ from X38's more than the check says
(Errors 2), so it is supporting evidence only. One sentence of the tally is wrong (Errors 3). Records: K65 (two
items), an attempts line, IDEAS I86. No graph change.

## Verdicts

1. **The gcd data** (Sec. 0 item 1, Sec. 4 (a)): on M69's lines the three sections' denominators (degree 1583-1643)
   pairwise share only powers of h, s, g, g - 2h, g + 4h, plus Fq for (degasc, degasc_r7) and one more g for
   (degasc_r7, degasc_rev); the triple gcd is s^9 g^5 (g - 2h)^2 (g + 4h) (degree 17) on the lines with h fixed, times
   h^9 on the lines where h moves (26), and h^9 (g - 2h)^2 (g + 4h) on the h-only line (12). **CLAIM** (mod p, two
   primes, sample lines); the numbers reproduce exactly.
   - `review/ref_gcd.py`, `.txt` (65 s; python-flint `nmod_poly`, no `m69util`): all 24 files of M69 (6 lines, 8
     (line, prime) pairs; sha256 of each file printed). Every irreducible factor of every pairwise and triple gcd is
     matched by exact divisibility against the six loci restricted to the line; none is unmatched.
   - The triple gcd is 0.7-1.6 % of each denominator ("at least 98 %" is right: at least 98.4 %). New here: after
     division by it, each denominator is a product of 5-13 irreducible factors, the largest of degree 590-1532, and no
     two sections share any of them. A shared structural factor of any degree would have shown in the pairwise gcds.
   - The step to "N_H divides at most one of the three": **accepted in outline.** If N_H divided two, the points of
     pi(H) on each line would lie on h s g (g - 2h)(g + 4h) Fq = 0. pi(H) is not contained in that union at the four
     primes where H points are known (`prior/h_planes.txt`: 16 of 20 off the planes, 13 of 20 off Fq as well; I
     checked the residues). That this transports to P1, P2 is heuristic, as the check says.
2. **The direct test** (Sec. 4 (b)): fresh sections of the X38 pipeline at p = 11, 13, 43, 53 are regular at 20 of 60
   (section, H point) pairs, at 9 of 20 H points, at the rate of the controls. **CLAIM.**
   - Reproduction: `prior/h_fresh_lines.py 13 ... 9,2,3,7,10,1` (M102's line through (9, 2, 3) mod 13) gives the same
     support (1856 columns), the same zero sets of all three D and regularity at the H point
     (`review/fresh_p13_rerun.txt`, first line; 125 s).
   - New lines (other random directions; same file and `review/fresh_p53_rerun.txt`, 537 s):
     - through (9, 2, 3) mod 13: the support has 1361 columns, and all three sections are singular at the H point;
     - through (11, 8, 8) mod 13: degasc is singular, degasc_r7 and degasc_rev are regular;
     - through the E_T point (1, 3, 39) mod 53: support of 1905 columns, all three regular at the H point; 17-18 of 50
       controls singular.
   - On the three p = 13 lines of the rerun, 18-20 of 29 controls are singular. In all, 5 of 9 new (section, H point)
     pairs are regular. Whether a section is regular at a given H point depends on the line, and H points look like
     controls. Each regular case refutes "this section's denominator contains N_H" for that section.
   - Scope: these are not X38's sections (Errors 2). Verdict 1 carries the answer for X38's own sections. This test
     adds that the pipeline's sections at other primes show no H factor either.
3. **The reading** (Sec. 0 items 2-4, 6). **Accepted in outline**, with one part heuristic.
   - A fixed-support denominator is forced only at the eliminant (K65's calibration) or at V(J_S) (X38 `theorem.md`
     Sec. 4). H points off E_T carry no solution at stage 10 (dd5bb762), hence none at stage 11. That the bulk is the
     section's own minor follows from verdict 1 (CLAIM). "Nothing structural for M93 to strip" follows.
   - "Off pi(E_T) the certificates re-prove dd5bb762 and 2755f7f2": right. A line certificate's new content is at the
     line's points of pi(E_T); the check does not claim otherwise.
   - "1583-1643 is about 3 x 536, 3376 about 6.3 x 536": **heuristic**, as labelled; nothing rests on it.
   - "The Cramer identity is no smaller certificate": heuristic; "none is needed off pi(E_T)": right (dd5bb762).
4. **Recommendation** (no lane; I86 answered no, not carried over; the deg pi(H) lane of `MISSION.md` not run):
   agreed. No decision depends on deg pi(H).

## Errors and overstatements

1. `PRIOR_ART.md` Sec. 0 item 1 and `MISSION.md`: "on five lines at two primes". M69's files cover six lines (8
   (line, prime) pairs); the table lists them correctly.
2. `PRIOR_ART.md` Sec. 4 (b) calls the small-prime sections X38's pipeline "rerun". They differ from X38's in kind:
   supports of 912-1987 columns at one point (X38: 1206), square sections of 843-1429 (X38: 1000), and they do not
   carry the factor g + 4h that all three of X38's sections carry on every line: at (11, 8, 8) mod 13, which lies on
   g + 4h = 0, all three are regular on M102's line and two on mine. The check names the transport as its weak point;
   the tally should be read as evidence about the pipeline at small primes, not about X38's sections.
3. `PRIOR_ART.md` Sec. 0 item 1: "each order is regular at some H point at every prime" is false at p = 43, where
   degasc is singular at the only H point (`prior/fresh_p43.txt`). It holds at 11, 13 and 53.

## Graph changes

None. No fact states anything about these denominators: X38's plane (97c10cc1) and the certificate tools are
unaffected, and I86 had no fact. The lesson goes to K65.

## Knowledge changes

- **K65** (methods.md; index line): two items. (1) What a denominator contains: on (i)'s lines only linear forms
  and one order artefact are shared; no locus of the stage-9 cover (pi(H) divides at most one); intrinsic only at the
  eliminant or V(J_S); nothing structural to strip (M93). (2) The pitfall of root tests at small primes: sections
  singular at 18-72 % of points, line-dependent supports, prime-dependent `core60.py` cores, X38's g + 4h absent:
  only "regular at the point" carries information. Evidence CLAIM (verdicts 1-2).
- `attempts.md`, (AX)(i): a line for M102 (I86: answered no, where it stopped, scope).
- `review_log.md`: rows for K65 and the attempts line (section "Short referee of M101 and M102").

## Ideas and unexplained observations

- `rounds/R11/IDEAS.md` **I86**: answered no by M102's check (verdicts 1-2); not to be carried over.
- Nothing new raised. The numerology "about 3 x 536" is not worth an entry, since no decision depends on it.

## Open ends

- None needed. If deg pi(H) is ever wanted, `MISSION.md` describes the measurement (a cluster array); no decision
  depends on it.
