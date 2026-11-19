Last updated 2026-11-19 04:24 by M47 (Claude Opus 5.5)

# M47 result: (AX_p) with symbolic parameters ((ii-b) and chart B of (ii-a), stage 10)

**Status (draft, in progress).** See NOTES.md for the running state.

## 1. Results with evidence levels

| # | Statement (stage 10, s0 = 0) | Domain | Level | Where |
|---|---|---|---|---|
| 1 | (ii-b): s1 = 0, nr3 = ni3 = 0 on n2 = 0 | slice (hh, g0, c0, p0) = (13/12, 6, 1/6, 1/2) | CLAIM (65521; Singular agrees) | NOTES |
| 2 | chart B of (ii-a): nr2 = 0 => ni2 = 0 | same slice | CLAIM (65521; Singular agrees) | NOTES |
| 3 | (ii-b) | lines c0, p0 through it; whole (c0, p0)-plane at (13/12, 6) | CLAIM (65521) | NOTES |
| 4 | chart B | lines c0, p0; whole (c0, p0)-plane at (13/12, 6) | CLAIM (65521; Singular on the p0-line) | NOTES |
| 5 | (ii-b) | hp p0-line through (h0, g0, p0, l0) = (1, 6, 1/2, -1/3) off 16hh+g0, hh, 32hh+g0 | CLAIM (65521) | NOTES |

## 2. Methods

`theorem.md` Sec. 1-2 (coordinates; Lemma C (charts); Lemma E (elimination)). Tools: `pgen.py`, `pcross2.py`,
`interp.py`, `sing.py`, `wcheck.py`, `selftest_hc.py`; cluster scripts in `cluster/`.

## 3. Failures

- Native chart B with h0, g0 fixed and p0 symbolic (hp coordinates): degree growth (27) from parameter pivots;
  msolve > 300 s / 2 GB; without parameter pivots SIGSEGV at 2.2 GB. Cause: in hp coordinates every structural
  pivot depends on p0. In hc coordinates the same line is trivial.

## 4. Open ends / pending cluster requests

- G4 (registered 04:18): four-parameter export by interpolation and the derived systems.
- I11: part (i) on lines at stage 11 (not registered yet).
