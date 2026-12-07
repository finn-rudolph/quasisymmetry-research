STATUS 09:40 | now: checker M155/1 (copy of M152 check.py: items 1-3, formal denominators c,d,t + twisted jets, first-exponent step) | since last: read brief, M152 lemma/format/checker/review | next: row 1 bounded spin certificates (R=1,2)

# M155 notes

## Plan (09:40)
- Checker `check.py` (format "M155/1"; still reads "M152/1"): (a) items 1-3 of M152 REVIEW 2nd addendum;
  (b) chart option `jets: twisted` -- the checker itself builds c_[j], d_[j], u, v, r_j, s_j, eta, ci, di, ti from
  c, d, t with formal denominators (no division by a series with symbolic/zero leading coefficient);
  (c) a first-exponent chart (dual part t^rho) and a step that recomputes k x k minors and checks a stored lift of
  g(rho) plus "no root of g in Q_{>0} minus Z".
- Certificates for row 1, bounded spin R=1, R=2 (w0 free): first exponent + finite test (N=3).
- A fork computes compact closing data for the finite systems from the brief's fin_*.txt (cores 9-11).

## Facts found
- R=2 with w0 FREE: the first-exponent elimination also gives rho(rho-1)(2rho+1) (0.6 s; work/ind_R2w.*).
