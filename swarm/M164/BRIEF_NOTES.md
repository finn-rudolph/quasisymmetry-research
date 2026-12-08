# M164 brief notes (brief writer, 7 Dec)

**Closest earlier work.**
- X84 (`swarm/X84/algebraic_centre.md` l. 22-30, `position_samples.py`, `.txt`) proved (G) by the census: 2198
  integer fibres of length 2 and the Bezout bound 13^3 = 2197. Its direct basis over Q(r) "timed out after 105 s"
  (`position_infinity.py`, `.txt`): a 5-variable ring with i = 1/(1-r^2) and the uncleared rows, char p. The X84
  referee accepted the census (`swarm/X84/REVIEW.md` l. 67-70).
- M160 reran the census without H40 (`swarm/M160/dom/census9.py`, 188 s).
- M154 kept entry A as it is (its brief asked for that). It names it "the one place where one chart at t = 0 fails"
  (`swarm/M154/result.md` §2.1).
- M153 noted that nothing of the census is stored (`swarm/M153/result.md` l. 59).
- Nobody has tried entry A over t = 0.

**What is new.**
- Part 1: nothing mathematically. The Q(r) basis that X84 abandoned works in 84-155 s once it is set up in the natural
  ring. What remains is a stored certificate and the text.
- Part 2: new. It has a precise setting: which ACCEPTED facts already cover which primes over t = 0 of an entry-A
  surface, and what is left.

**First test** (scripts and transcripts in `brief/`; exact unless marked mod p; one engine, Singular 4.4.1, internally
checked):
- `export.py`: the eight polynomials from X84's own `inputs()`, which asserts that the conic lies on them, written to
  `census8.txt` (sha256 1564fa69...907d).
- `qr_basis.py`:
  - `q_param`: over Q(r), the reduced basis is 3 elements with vdim 2 and equals the conic ideal. 84 s, and 155 s in
    the saved rerun.
  - `q_block`: block order (dp(3), dp(1)) over Q[r] gives 18 elements, r-degree <= 21, in 14 s (27 s in the saved
    rerun). Passed to Q(r), it is the conic ideal again.
  - `p_param`: F_32003(r), 2 s.
- `jacobian.py`: rank 3 of the 8x3 Jacobian on the conic at j = 3, 5/7, 11. This gives rank 3 over Q(j). Rank 2 for
  H30, W31, W30. S3's suggested first test is therefore positive, but it is not sufficient: rank 3 makes the two points
  simple and says nothing about other points. The census already used this rank as its IFT step.
- `tops.py`, `one_fibre.py`: every top form contains (v^2-u^2)(rv-(r+2)u)(rv+(r-2)u), so the naive and the
  (1,1,2)-weighted closures have a curve at infinity in every fibre. A one-fibre semicontinuity argument therefore
  needs a better compactification. Not pursued.
- `subsets.py` (mod p, over F_32003(r); stopped by its 900 s limit): no pair or triple gives the conic ideal. The
  triples have fibre lengths 30 to 72. Two 4-subsets do: {H30, W30, H40, H44} and {H30, W30, H41, H42}; the second
  is H40-free.
- `lift.py param` (Singular `lift` over Q(r), all eight rows) did not finish: timeout at 840 s, peak 0.88 GB
  (`lift_param_timeout.txt`). `subset_q.py H30,W30,H41,H42` (std and lift over Q(r)) did not finish in 600 s either
  (`subset_q_..._timeout.txt`). A cofactor certificate therefore needs a lighter route than plain `lift`.
- Not done: the exact Q(r) basis of the 4-subsets (mod p only), and any computation for Part 2.

**Likely failure point.**
- Part 1: the certificate format, not the mathematics. Plain cofactor lifts did not finish in 10-14 min. Options: a
  multi-modular lift with reconstruction (F_p(r) runs take seconds), the cluster with more memory, or the Q(r) basis
  re-derived in a second engine (the referee's usual standard for an exact computation).
- Part 2, structurally. Every prime over t = 0 of an entry-A surface has a constant X. The D-regular ones are
  covered only by the full [0d12eb98]: C8 and 5(b)'s constant-X sub-wall, the about 210 lines that M153 and M154
  pruned from the minimal route. Entry A after Part 1 is `algebraic_centre.md` l. 1-61 without l. 28-30, plus
  [5dc10038] and two 3x3 determinants.
- Part 2, case (i), the tangent irregular prime with constant X. Ds carries a pole of order lambda, and y has a simple
  pole through g ~ (X^2-h_F)/(2 beta t). D^j g ~ t^(-1-(j-1)lambda) competes with f D^j s ~ t^(-j lambda). That gives
  a crossover at lambda = 1, a separate case X^2 = h_F, and ramified places where f = x_t/beta has a pole. Case (ii),
  x-poles, comes on top.
- I expect more leaves than entry A has after Part 1 (one-slope, constant ratio, conic, one transverse layer). The
  likeliest outcome of Part 2 is a reasoned "no" or a partial map. That is useful for S3's route 1, but it is not a
  shortening.

**Recommendation.** Launch, as set up (2 h is ample; 1.5 h would do).
- Part 1 is near-certain. It removes the only census and its Bezout/IFT/infinity paragraph from the surface half
  and from M160's rows-0-8 version, in favour of one exact basis over Q(r) or three identities.
- Part 2 is the honest test of whether S1 is an artifact. It is timeboxed (about 45 min), with a stop rule. My own
  answer is "probably not shorter, because of the constant-X re-import and two new cases". It rests on readings, not
  on a computation, so the lane should confirm it or refute it rather than take it.
- Changes against the problem as given:
  - The Jacobian-rank route is dropped as a replacement, because it is insufficient alone (shown above).
  - The basis over Q(r) is confirmed feasible, so Part 1 asks for a certificate and a text, not a search.
  - M160's 7-row set is added.
  - Part 2 gets an explicit setting (the coverage by [1acb4528], [0d12eb98], [b400eeac]), the two uncovered cases,
    and the stop rule "not longer than entry A".
- Neither part moves where a counterexample could live.
