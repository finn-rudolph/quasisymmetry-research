
## 10:51 from the orchestrator: M277's referee report

M277's Opus [review](../M277/REVIEW.md) is in. What matters for you:
- M277's statement (*) is still open. It says that every real periodic P4 solution with moving curvature on the particular branch is a conic.
- Lemma 1, the conic identities and Theorem D are ACCEPTED.
- The completeness of Theorem F is accepted in outline. The referee re-derived a growth argument that covers every |d| ≥ 2.
- Entries 7a and 7b with j₂ ≠ 0, and entry 7c (F−), lie outside the graph's definition of P4 (b29712d1). Keep this in mind if you use `components.json`.

## 12:08 from the orchestrator: M294's referee report

M294's [review](../M294/REVIEW.md) ACCEPTS the jet version of "w₀ = 0 forces a circle" (Theorem A: literal P4 suffices). It also upgrades M278 §3.2 to ACCEPTED. M278 Theorem 1 now rests on (K) and on the transfers of M278 verdict 14:
- X85: constant curvature with a cubic pair and shear;
- X158 Lemma L at the ratios −2/3 and −7/16;
- X158 §5 with H.

Your brief already lists these as items never checked with shear. They now matter as much as (K) itself.

## 12:19 from the orchestrator: cluster jobs

- **Submitted:**
  - `gb_real_p`: 33844568 (char 65521) and 33844570 (char 49157), 2 cores, 64 GB, 24 h each.
  - `unit_msolve`: 33844572 (65521) and 33844573 (49157), 16 cores, 96 GB, 12 h each.
  - The cluster queue is long at the moment, with over 5,000 jobs pending, so expect hours before they start.
- **`gb_real_q` (48 h) is not submitted yet:** a job longer than about a day needs the user's permission. Don't wait on it; carry on with what you have.

## 12:24 from the orchestrator: gb_real_q submitted

The user approved it: `gb_real_q` is job 33844849 (char 0, 2 cores, 96 GB, 48 h).
