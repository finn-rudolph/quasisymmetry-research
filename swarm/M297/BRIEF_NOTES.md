# M297 brief notes

- **Closest earlier work.** X312 ([sheets.md](../X312/sheets.md), [mixedends.md](../X312/mixedends.md),
  [onephase.md](../X312/onephase.md), [shared.txt](../X312/shared.txt); all ACCEPTED in
  [REVIEW 152–168](../X312/REVIEW.md#L152)): a product lemma for 25 P at $g_*=-1$, traces for L and N, one
  polarization at 28's endpoint, and one projection common to 25 P and 28. Each still takes its inputs from
  the ordinary comparisons M, N. X313 ([route.md 95–96](../X313/route.md#L95)): the P5 route keeps all three
  divergent full-speed parts.
- **What is new.** One statement for all three interfaces, with its inputs obtained without the ordinary
  profile quadratics. Nobody has tried that. X312 lists "common treatment of all divergent ends" only as a
  research direction (CLAIM).
- **First test** (reading and a module count; no mathematical computation in the 15 minutes):
  1. Does X313 already remove these parts? No: 21 and 28 are kept as they are, and 25's K–Q stay
     (route lines 95–96, X313 REVIEW line 52). For `QS.Rigidity`, the plan
     ([plan.md §§2–3](../../rounds/R25/rigidity_formalization/plan.md)) has it reach 30 only through the proved
     41, so a success shortens 44's proof and build, not any QS.Rigidity work.
  2. The structure of each setting: 21 and 25 sit on a compact curve over $\mathbb C$, 28 does not (independent
     $k,\xi$). So sheets.md §1 cannot be used in 28 as stated, and the common argument has to be local, or work
     over the base field.
  3. The size of the stake, as a heuristic ([brief/stake.sh](brief/stake.sh), [brief/stake.txt](brief/stake.txt);
     M273 elapsed times; module names matched by pattern; times overlap). The groups below are the full
     families by module name, so they are larger than the divergent-end part alone:
     - 21 spin lifts: 52 modules, about 3,900 s;
     - 25 divergent, spin and branch: 75 modules, about 3,700 s;
     - 25 ordinary poles: 54 modules, about 10,000 s;
     - 25 profile: 26 modules, about 9,800 s;
     - 25 mixed: 34 modules, about 950 s;
     - 28 in total: 272 modules, about 7,400 s; the endpoint is a small part of it.
- **Likely failure point.** Ordinary regularity. Both the sheets.md product and the mixedends.md traces need
  regular $K,F,A,Kp,KY$ (and $\delta K,\delta A$) at ordinary places. Today that comes from M and N's profile
  quadratics. The count "at most two principal parts" also comes from the order-two $\mathcal L$ quadratic. If
  M and N cannot be bypassed, the saving is limited to merging P, O and 28's endpoint. Second risk: 28 has no
  compact curve.
- **Recommendation.** Launch, with the scope as written. If it succeeds, it shortens the costly part of 25
  that X313 retains, and it could share one lemma with 21 and 28. That fits the round's aim of a simpler proof.
  Against the problem as given, the brief makes three changes:
  - it records that X313 removes none of the three parts, so the lane works against X313's P5 version of 25;
  - it points out the missing curve in 28, so that the lane decides early between a local and a global
    argument;
  - it asks for a module-level ledger of the savings, not only for the mathematics.
