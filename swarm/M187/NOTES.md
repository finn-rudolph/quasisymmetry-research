STATUS 22:00 | now: result.md written, syncing | since last: |alpha|=3 check ALL PASS; Lemma 5.1(iii) proved at all orders, strengthened to lower-side rule; Sec 6 rewritten with lag s=5 and explicit Lemma 6.2; X148 T-count derived from (7); no INBOX | next: final sync and return

# M187 notes

## Plan (decided 21:10)
1. Collar (brief item 2): confirm by reading collar.md §2 / pressure-collar.md §3.
2. Relabel X144 to analytic gauge: X~ = X o (G^{-1} x id), G(y)=y+zeta(r) y d(s). Time shift not needed
   (Pi Z = 0 already forces c = 0). t-strip analyticity preserved trivially.
3. A-posteriori interior theorem: smooth bulk solution + analytic gauge + t-analytic on a strip => jointly analytic.
   Key structural identity: b_i = A(X_t).X_i with the SAME covector A for i=1,2, so curl_y b = dA^dX has no
   second y-derivatives (only T d_yX). Hence the Faa di Bruno remainders of the curl-equation are of lower y-order.
   Linear part = spin-inverse.md (18),(19) div-curl with small operator B on L^2(D; B_w).
   Nested domains in y + nested strips in t; T costs a strip loss like a derivative.
4. X148: b~ = b + c(S) P d_y S, curl b~ = curl b + c(S) dP^dS: same structure. Mean coupling c(S)P grad(Pi dF)
   is first order with small coefficient after moving T off the unknown inside Pi.

## Dead ends / observations
- Radial CK alone (collar.md style) gives analyticity on annuli where the gauge is analytic in r, but cannot
  reach the core: uniform log-polar strips + smoothness at 0 do not imply analyticity
  (counterexample exp(-1/(y1^2+y2^2)) is bounded holomorphic on the log-polar cone domain). Core needs ellipticity.
- Relabeling does not preserve complex-rotation (s) analyticity (needs complex radius), so CK cannot fix the
  zeta-shell of X144; the a-posteriori theorem does not need s-analyticity, only t-analyticity.

## 21:45-22:00
- curl_check3 (|alpha|=3, exact polynomial arithmetic at random rational lower jets): ALL PASS; also curl commutes
  with linearization.
- Gap found in my own Sec 6 draft: T on a high-order factor in a Faa di Bruno term with weight binom(k,m) breaks
  factorial growth (ratio ~ k). Moving T only off order-k factors (old Lemma 5.1(iii)) is not enough (m=2 fails).
  Fix: curl b = sum_l a_l(Psi) T d_l X is LINEAR in grad X_t, so via T^{-1}Q[cTw]=Q[cw]-T^{-1}Q[(Tc)w] the T can
  always sit on the factor of at most half the order (lower-side rule). Lag s=5 absorbs Sobolev and the O(m) cost.
  Lemma 6.2 written: factor bounds, Case A, two-factor Case B; multi-factor Case B cited.
- X148: identity (7) holds for every embedding; T at most once per row; T in delta S, delta P moved inside the time
  operators; label derivatives of means only in the curl row with O(u) coefficients, absorbed.
