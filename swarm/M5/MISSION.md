# M5: near precise QA / QH, continued (does the breaking tend to zero?)

Open item 3 of `reports/quasisymmetry.tex`, Section "What is open after round 2"; continues L1
(`swarm/L1/NOTES.md`: SUMMARY items 1-4 and "Next steps"). Aim: decide numerically whether exact vacuum fields
near the precise QA / QH configurations can have Boozer quasisymmetry breaking tending to zero (a solution in
the limit) or level off at a floor (an obstruction). Protocol: `swarm/README.md` (sections "Round 2", "Round 3").

## What is known (L1, numerical, CLAIM level)
- Representation: B = G grad(phi) + grad(chi), chi from point sources on a surface offset outside the DESC
  boundary, with field-period and stellarator images: every iterate is an exact vacuum field (`vac.py`,
  `neumann.py`). The objective is the Boozer breaking itself (`boz_opt.py`, `fl_spectrum.py`), not the
  surface-free test nu (nu is blind to near-resonant breaking; L1's lemma `local_weak_qs.md`, accepted).
- QA: within 0.2-1.4% field change the breaking drops from 1.5-7e-5 to ~1e-6 (rho <= .3, validated on
  independent lines), 2-3.5e-6 (rho <= .5), 1.7-6.8e-6 (rho <= .8). Saturated in the number of modes K
  (100 = 200), but still falling slowly (10%/iteration, ill-conditioned) as the anchor lam is lowered (1e-4, 1e-5):
  file `boz_precise_QA_K200_r0.3_l1e-05_in2.npz`. Neither geometric decay nor a floor established.
- QH: 3 traced lines went from 2.3-3.4e-4 to 2.8-7.7e-6, but on independent lines the result does not hold
  (1.6e-5 .. 6.2e-5, and 1.8e-3 at rho .5 with iota 1.264, probably an island): overfitting to 3 lines.

## Plan (L1's next steps)
1. QA: continue from `boz_precise_QA_K200_r0.3_l1e-05_in2.npz` with lam -> 0 in stages; record breaking against
   field change dB; validate every stage on independent lines. Does the breaking go to zero, and how (rate in
   dB, in K)? Try K = 400 with small lam once the trend is clear.
2. QH: redo with 5-6 traced lines, a smaller step / stronger anchor, and avoid the iota ~ 1.25 resonance at rho .5
   (or treat it explicitly); validate on independent lines.
3. Only if the breaking reaches ~1e-10: acceptance tests (nu, Killing defect, Poincare sections, mpmath
   re-evaluation of the field and of the Boozer spectrum).

## Output
`swarm/M5/NOTES.md` (summary at the top), scripts, result tables. Copy L1's code and the starting files into
`swarm/M5/` (do not edit `swarm/L1/`). DESC runs need `SW_VENV=desc` and `SW_MEM_GB=6` (one heavy run at a time).
