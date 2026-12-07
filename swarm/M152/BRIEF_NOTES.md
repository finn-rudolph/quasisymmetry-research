# M152 brief notes

## Closest earlier work

- **M148** (`lane/result.md` Sec. 1, Props. 2-3; REVIEW verdict 1, ACCEPTED).
  - (L) is the static clause of the lemma: weighted leading forms at a valuation.
  - Prop. 3 is the next order: two rows compared below a common leading factor.
  - No derivation clause, no ramification, no log terms.
- **M146** (`lane/result.md` Sec. 1, Remark 2.3, Lemma 4.1, Prop. C, §6.2a; REVIEW verdicts 2, 3, 5, 8).
  - The transversality order $k$ and Facts 1-2.
  - The split of surface divisors into transversal ones and ones tangent to the flow (in outline).
  - "Finishing modulo $p$", a cheap exact certificate type.
- **X89** (REVIEW, "Tools and techniques"). The referee calls its collision lemma "a concrete instance of S2-5's
  valuation lemma and certificate format". `verify.py` is the closest existing pair of certificate and checker: exact,
  54 s, with explicit syzygies in `lifts.json`. Its format is specific to N = 0.
- **X78** `bounded_speed_divisor.md`: the only use of log terms (Taylor flow, polynomial-log jets). X78 5(b) and
  [a5f03b8f] use residue relations without a lift.
- **M151**: ADH Lemma 4.4.2 is our "D-regular" (ACCEPTED).
- **M137**: a parametric faces engine that recomputed X73's pole table in a symmetric Frenet section. It is the
  nearest thing to "one engine for the curve places", but it does not use the canonical chart and stores no cofactors.
- The graph's older certificate checkers (M53, M57, M59, M120, M123, X38) serve other, earlier problems. Nothing to
  reuse.

## What is new

- The lemma as one statement covering transversal places of any order, tangent (D-regular) divisors, any
  ramification, the recursion with resonances, and log terms. It does not exist yet.
- One certificate format and one checker over the canonical rows. Today about six engines and charts are in use (X73
  section $K=1$, X75 Frenet/Bishop, X78 v5, X83, X84, M137, plus the canonical chart of X88/M146/M148/X89).
- Exact regeneration in the canonical chart. For the curve leaves of [c398917b] this would be the first exact second
  derivation: their referee engines ran mod 65521 and 65519 (graph note of [c398917b]; proof map, soft spot 2).

## First test

Two measurements, about 45 minutes in all, on cores 0-7 (`SW_CORES=0-7`). Files are in `swarm/M152/brief/`.

1. **A curve leaf in the canonical chart** (`curve_pole_ii.py`, transcript `curve_pole_ii.txt`). The engine has about 240
   lines (flint, exact): truncated Laurent series in a uniformizer $p$, with $t=-p^2/4$ and $D=V(p)\,d/dp$, built
   from `swarm/M146/attach/rows/`.
   - X73's pole type (ii) is set up from the field alone, with all jets symbolic.
   - The script checks three of X75's identities (`alt2.md`) exactly: $[p^{-4}]R_1=-60v_1$;
     $12(h_F-2x_0^2)$ at $v_1=0$; $h_{FF}=x_0^2(\tfrac{29}2-\omega_F-4x_0\omega_G)$ at $h_F=2x_0^2$.
   - Cost: 1.5 s at relative order 3; 15 s at order 7 for $R_5$ (8720 terms, 26 jet unknowns and 5 constants symbolic).
   - What it shows: X73/X75's Frenet-section leaf moves to the canonical chart with no surprise and a small engine.
     The place is order 0 with ramification 2 in M146's sense. Internally checked.
2. **Size of stored cofactors** (`cofactor_sizes_alt2.py`, transcript `cofactor_sizes_alt2.txt`). This runs X75's
   `alt2_certificate.py` unchanged, with its `certify_unit` replaced by a measuring one.
   - Singular's `lift` cofactors of the six unit identities are 29 KB to 861 KB each, about 3 MB for this one leaf.
     The inputs are 7-92 KB.
   - The size is mostly large rational coefficients.
   - The same leaf needs resultants of degree 386-556. Storing their Bézout cofactors is impractical, so
     deterministic recomputation has to be an allowed step type.

## Likely failure point

1. **Scope.** The surviving place-type leaves are about ten nodes with about 25 sub-leaves:
   - [c398917b] alone has alternatives 1-3 with about 10 unit identities;
   - [0d12eb98] has 5(a), 5(b) and C8.

   In 4 h, expect the lemma, the format, the checker and 3-5 regenerated leaves, not all of them. The coverage table
   makes the rest a well-defined follow-up.
2. **The log clause.** X78's Taylor flow is the most delicate device in the surface half. Whether the graded ring of
   the valuation can replace it, as X78 5(b) and [a5f03b8f] suggest, is open. If not, the lemma needs a second
   clause, which is harder to formalize.
3. **Case coverage.** A checker checks each stratum's certificate. The argument that the strata cover a node is hand
   reasoning that the format must record but cannot check:
   - dilation to $X\in\{0,1\}$;
   - the $\beta$ parity;
   - splits by the factors of a gcd.

   Errors there would pass the checker.
4. **Size.** Storing cofactors raw would put tens of MB in git for the curve half. The lane will have to choose
   smaller certificates.

## Recommendation

**Launch after changes (made in the brief).** Setup: Opus xhigh, cores 0-7, 4 GB, 4 h, in the repository.

Changes against the problem as given:
- **"Regenerate the certificates of the nodes that survive" is ordered.** Pilots come first, one per clause of the
  lemma; then curves; then the rest. A coverage table is the deliverable for whatever is not done. A full
  regeneration in 4 h is not realistic, and the list of surviving nodes is now known (X89 replaces the threefold
  tree; M146 leaves curves and surfaces in place).
- **Deterministic recomputations are allowed** in the certificates, besides stored cofactors, and each step is
  marked as one or the other. Reason: first test 2.
- **"Log terms" is posed as a question** (are they needed?), not only as a requirement. Only one leaf uses them.

Ordering against other candidates: run this before M146-a, M148-a and X89-a. All three would write certificates, and
M148's referee asks for "follow-up 5's format" explicitly. The lane's certificates of the curve places at $t=0$ are
also the "one table" that M146's referee wants M146-a to start from, so this work is not lost if M146-a later
replaces the curve and surface nodes.

Something outside the task, a heuristic from the first test: X73's three pole types of curves appear to be M146's
transversality classes. Types (ii) and (iii) are order 0 with $\nu(t)=2$; type (i) is order 1. If that holds, the
$t=0$ table for M146-a is indexed by $(k,$ weights$)$, as are the surface primes of X84 (D-regular, or which of $Dt/t$
and $Dx$ has the larger pole).
