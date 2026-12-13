# M182 result — independent validation of X166's response score

Protocol committed before any outcome on the new data: [PROTOCOL.md](PROTOCOL.md) (commit 2888338, 13:03:59 EST).
Dated amendments, each made before the outcomes it could affect: [PROTOCOL_CHANGES.md](PROTOCOL_CHANGES.md).
Frozen score: X166 `metric.py` at `71e6ad3`, copied to [frozen/metric.py](frozen/metric.py) (sha256 `70cd50b8…`).
Everything else, including the direct drift, Boozer transform, baselines and perturbation tests, is my own code.
All results are **numerical CLAIMs** (float64, no interval bounds, internally checked only). Nothing here concerns
particle losses, transport, finite orbit width, electric drift or stability.

## Bottom line

1. **On new geometry the score's domain is narrow.** Five fresh public equilibria were tested. In the frozen design
   band $q\in[.15,.85]$ every orbit was a simple single well **only in the three quasi-helical ones**: HSX 4/7
   surfaces, the β=5% QH 7/7, the aspect-80 QH 7/7. It failed on **every surface of all three fresh
   quasi-axisymmetric ones** (NCSX, LSP19 §5.3, QA_asym). There, percent-level toroidal ripple oscillates
   $|k/w|\approx10$–$190$ times per radian along the line and splits the wells. The frozen calculator also refuses
   NCSX from $s\approx0.4$ outward. On those fields neither the score nor the local drift it linearizes is the
   relevant quantity. The only QA inside the domain was the ancestry control (Landreman–Paul precise QA).
2. **Where it applies, the score is an accurate first variation.** On the 18 applicable fresh surfaces
   $D_{\rm lin}/D_b=0.983$–$1.0025$, against an independent direct bounce calculation (T0 passes). The ε→0 limit
   converges to 1, including on a non-stellarator-symmetric field (to 3e-4). This independently confirms the frozen
   implementation and its input conventions.
3. **Pre-registered verdict: the score did not improve held-out selection (T2) or one-step constrained optimization
   (T3) over the usual QS objectives at matched budgets.**
   - T2: over 8 decidable pools the median held-out regret was 0.0% for the score, Q1 and E alike. Against the
     better baseline the score won 1 pool, tied 5 and lost 2.
   - T3: the score's step won 2 of 4 decidable cases (aspect-80 QH) and lost 2 (β=5% QH). That is not a majority.
   - In-sample, on the training radii and design band, it was never worse. This advantage holds by construction.
   - It was **worse on pitches outside its band in every T3 step and in 3 of 4 T2 pools where it differed**.
   - Its held-out losses come from extrapolation beyond the outermost training radius and from the excluded
     pitches. At interior held-out radii its steps did win (β=5% QH per surface; HSX under the labelled secondary
     rule, 0.46 vs 0.62 of starting drift).
4. **Useful in practice?** As a cheap, accurate *diagnostic* of design-band local drift in fields inside its domain,
   yes: 0.3 ms per evaluation after a 0.4 s kernel build per surface, analytic gradient. As a stand-alone *design
   objective* at a few radii and one band, no improvement was shown, and it trades away unmeasured pitches and
   radii. The combined objective (score + E, pre-registered in T3) was never far from the best step on any
   criterion. Post hoc, the indicator $\chi=(E/|w|)/\text{depth}$ separated the domain on all 45 surfaces. It is a
   cheap a-priori check of whether the score applies at all.
5. **Post hoc (labelled):** the pitch loss disappears when the score is built on the wider band (E2). Sign-flip
   pools, in which the usual QS norm is blind, test the coherence claim directly (E1). The sign information ranks
   held-out drift almost perfectly in the radially uniform aspect-80 QH (+0.99). In the β=5% QH it is
   anti-correlated (−0.41): phase cancellations are local in radius.

## 1. Data, ancestry, independence

| Set | Configuration (public file, sha256 in `scratch/public/inputs.txt`) | type | used |
|---|---|---|---|
| fresh | NCSX li383 (booz_xform test boozmn) | QA nfp 3, finite β | T0/T1 (all excluded by domain) |
| fresh | LSP19 §5.3 (booz_xform test boozmn) | QA nfp 3, no stellarator symmetry | T0/T1 (excluded); only 3 surfaces |
| fresh | QA_asym (DESC test boozmn) | QA nfp 3, no stellarator symmetry | T0/T1 (excluded) |
| fresh | HSX (STELLOPT wout → own Boozer transform) | QH nfp 4 | T0–T3 |
| fresh | QH β=5% bootstrap-consistent (simsopt test wout → own transform) | QH nfp 4 | T0–T3 |
| fresh F2 | LS19 §5.4 B2 A80 (simsopt test wout → own transform) | QH nfp 4, aspect 80 | T0–T3 |
| ancestry | LP precise QA (DESC test boozmn) | QA nfp 2 | control only, never pooled |

X166's development fields (M13/L1 source fits QA0, QH0 and descendants) are fits to the Landreman–Paul precise QA
and QH boundaries. So only the LP files share ancestry; LP2021 wout files were not used. The β=5% QH comes from the
same design school with a separate optimization, which is flagged. No other overlap is known. The design band
$[.15,.85]$ is X166's choice (frozen). The radii are new: train $S_T=\{.2,.5,.8\}$, held out
$S_H=\{.1,.35,.65,.95\}$, nearest available surface.

**Independence.** Direct drift (`direct.py`, `direct.c`): own derivation (`NOTES.md`). It evaluates the full
Fourier series exactly along lines, uses its own root finding, Gauss–Legendre in pitch and bounce phase, and
checks the derivative by FFT. Own VMEC→Boozer transform (`data.py`). Own Q1, E and S_half (`metrics.py`). Shared
with X166: the physical definition of $D_b$ (response (5)), the band convention, and the frozen score itself.

## 2. Results

### Domain (survey, `survey.json`, `analyze.py`; `domain.py`/`domain.txt` post hoc)

| Config | $\lvert w\rvert$ | Q1 = off-line RMS of $b/B_{00}$ | design band all-simple | frozen calculator | $D_{\rm lin}/D_b$ on simple surfaces |
|---|---|---|---|---|---|
| NCSX | 0.44–0.66 | 1.9e-3–2.6e-2 | 0/7 | refuses s ≥ 0.39 (dominance); guard fails elsewhere | — |
| LSP19 §5.3 | 0.30–0.32 | 5.0e-3–1.6e-2 | 0/3 | guard fails | — |
| QA_asym | 0.16–0.35 | 1.8e-3–4.1e-3 | 0/7 | guard fails | — |
| HSX | 2.91–2.98 | 3.0e-3–1.1e-2 | 4/7 (s=.80 simple on base grid only) | guard fails on all (conservative); refuses s=.94 | 0.983–1.001 |
| QH β5% | 2.79–2.97 | 9.6e-4–1.7e-3 | 7/7 | guard passes | 1.0002–1.0025 |
| LS19 A80 (F2) | 2.86 | 6.7e-5–7.0e-5 | 7/7 | guard passes | 0.9987–1.0005 |
| LP precise QA (ancestry) | 0.42 | 1.2e-5–1.7e-4 | 7/7 | guard passes | 0.9978–1.0004 |

Fraction of non-simple design-band orbits on excluded surfaces: 0.4–2.7% (HSX edge, NCSX core), 6–18% (NCSX
middle and outer, QA_asym), 34–100% (NCSX edge, LSP19, QA_asym near axis). **Post hoc:**
$\chi=(E/|w|)/(\max b_s-\min b_s)$ separates all 45 surfaces: simple at χ ≤ 0.183, non-simple at χ ≥ 0.187. Q1/depth
does not separate them. The reason is that along a line $\partial_t=\partial_\theta+K/w$, so the off-line slope
that splits wells is ~E/|w|, not the amplitude.

### T0 fidelity — passes
18 applicable fresh surfaces, $|D_{\rm lin}/D_b-1|\le0.018$ (median 1.2e-3); criterion >0.2 on a third: no failure.
ε-scaling ($D_b(\epsilon)/(\epsilon D_{\rm lin})$, ε = 1/4, 1/16): HSX 0.9960, 0.9987; QH β5% 0.99947, 0.99999.
Post hoc on QA_asym s=.5 (non-symmetric, simple for ε ≤ 1/4): 1.00028 at ε=1/256 with a converged grid
(`res_QAasym.txt`).

### T1 ranking across configurations — score better, narrowly
Pairwise order agreement with direct $D_b$ over the 18 applicable surfaces (153 pairs, ties by resolution rule):
score 153, S_half 150, E 149, E/|w| 149, Q1 148, Q1/|w| 146. The differences are a few within-configuration
radial orderings. The cross-configuration pairs are easy for every metric.

### T2 selection at matched budget — fails
4 pools × 12 random multiplier candidates at budget 0.5 per configuration. Decidable pools: QH β5% 4, LS19 A80 4,
HSX 0 (candidates leave the simple domain).

| criterion (direct $D_b$) | median regret: score / Q1 / E / random | score vs better of Q1, E (better / tie / worse) |
|---|---|---|
| (a) training radii, design band | 0.0 / 0.0 / 2.1 / 71.9 % | 3 / 5 / 0 |
| **(b) held-out radii, design band (primary)** | **0.0 / 0.0 / 0.0** / 74.2 % | **1 / 5 / 2** |
| (c) held-out, wider band | 0.0 / 0.0 / 0.0 / 72.2 % | 1 / 4 / 3 |
| (d) held-out, excluded pitches | 10.0 / 0.0 / 0.0 / 70.0 % | 1 / 4 / 3 |

Worst primary regrets: score 9.7%, Q1 and E 16.4% (one pool where the score was right). On LS19 A80 all three
picked the same candidate in every pool. Post hoc Spearman correlation with held-out design-band drift, median over
pools: score 0.97, Q1 0.95, E 0.97.

### T3 one constrained step at matched budget — fails (2 of 4)
Ratios of direct $D_b$ (RMS over radii) after the step to the start; 24-dimensional random multiplier subspace.

| config, ρ | held-out design: Q1 / E / **score** / joint | held-out wide | held-out excluded | training design |
|---|---|---|---|---|
| QH β5%, .25 | .770 / .793 / **.790** / .774 | .769 / .777 / **.802** / .766 | .765 / .718 / **.844** / .737 | .755 / .774 / **.710** / .731 |
| QH β5%, .50 | .552 / .570 / **.569** / .546 | .550 / .553 / **.596** / .537 | .543 / .488 / **.685** / .504 | .513 / .524 / **.440** / .474 |
| LS19 A80, .25 | .756 / .751 / **.731** / .737 | .754 / .749 / **.748** / .744 | .751 / .747 / **.782** / .760 | .755 / .750 / **.733** / .738 |
| LS19 A80, .50 | .512 / .505 / **.477** / .486 | .509 / .502 / **.502** / .495 | .502 / .496 / **.552** / .515 | .511 / .503 / **.478** / .486 |
| HSX, .25 (secondary S: s=.36,.64 only) | .790 / .834 / **.690** / .719 | undefined | undefined | .823 / .816 / **.687** / .710 |
| HSX, .50 (secondary S) | .624 / .642 / **.462** / .486 | undefined | undefined | .640 / .638 / **.477** / .496 |

Per surface (`perseg.py`, post hoc), QH β5% at ρ=.5 gives score vs Q1 of 0.481 vs 0.500 (s=.10), 0.468 vs 0.509
(.35), 0.415 vs 0.522 (.65), but **0.754 vs 0.639 at s=.95**, outside the training range. The score's steps
reduce Q1 less than the other steps (Q1/Q1₀ = 0.60 vs 0.51 on QH β5%, ρ=.5): they buy design-band drift by
cancellation between modes at the training radii.

### Resolution and input checks
Refined direct grid (128, 32, 96, 2048) on every T3 step and the T2 pool-0 decision candidates (`recheck_*`):
QH β5% and LS19 A80 decisions are unchanged (max relative change 1e-4 and 1e-6). For HSX the max change is 0.55%,
and the secondary-S T3 result is unchanged: score 0.692 / 0.463 vs Q1 0.797 / 0.627 at ρ = .25 / .5. HSX
converged grid (64, 64, 256, 1024): max change 0.44%, secondary S T3 score 0.691 / 0.463 vs Q1 0.800 / 0.626
(unchanged); HSX T2 stays undefined on both grids. Pre-registered base direct grid: error 2e-4 (QH β5%), 0.4–1% (HSX),
<1e-5 (LS19) against converged grids (`conv.txt`). It under-resolves high-ν ripple, e.g. 22% on QA_asym; that was found and recorded
before any T2/T3 output was read, and QA_asym is excluded by topology on every grid. Boozer truncation
(40,24)→(56,32): ≤2e-5 on every quantity (`booz_res.txt`). Own transform: |B| roundtrip ≤2e-6. The Boozer
Jacobian identity holds to 3e-5 (LP QA), 2e-4 (QH β5%) and 2e-3–1e-2 (HSX, a property of that low-resolution VMEC
run; HSX values carry ~1% input uncertainty).

### Post hoc exploration (not pre-registered; `explore.py`, labelled)
- **E2, score trained on the wider band [.05,.95]** (same subspace and budgets as T3). The pitch tradeoff
  disappears and most of the in-sample gain stays. QH β5% ρ=.5: training 0.447 (design-band score 0.440); held-out
  excluded pitches 0.554 (design-band score 0.685, Q1 0.543); held-out design 0.552 (= Q1 0.552). LS19 A80 ρ=.5:
  held-out design 0.487 (Q1 0.512, E 0.505), excluded 0.500 (design-band score 0.552). The pitch loss was a
  property of the narrow frozen band. The radial-extrapolation loss on QH β5% remains.
- **E1, sign-flip pools** (each off-line wave flips sign with probability ½ at all radii; Q1 is identical across
  candidates). This isolates X166's coherence claim. QH β5%, 4 pools of 12: in-sample the score picks the best
  (regret 0.02% vs random 14.8%, Spearman +0.99). On **held-out radii its ranking is anti-correlated with the
  drift (Spearman −0.41)** and its pick is no better than random (11.1% vs 12.3%). E: 15.5%, Spearman +0.10.
  In QH β5% the sign-coherent cancellations that the score sees are specific to the training radii. **LS19 A80, 4
  pools: the opposite.** On held-out radii the score ranks at Spearman +0.99 with regret 0.00% (E 0.62%, Spearman
  +0.66; random 2.20%). The candidates there differ by only 3.6% in drift, against 26% in QH β5%. So the coherence
  information is real and transfers where the off-line spectrum keeps its shape across radii (aspect 80, near-axis
  like). It is anti-informative where the shape changes with radius.

### Cost (per surface, 4 cores)
Frozen kernel build 0.3–0.4 s, evaluation 0.2–0.4 ms; Q1+E 2–3 ms; direct $D_b$ (3 band pieces, base grid) ≈1 s.

## 3. What this says about structure (heuristic)

- The score is the first variation of a quantity that exists only on the simple-well domain. That domain is
  governed by the **line derivative** of the off-line field relative to the well depth, ~E/|w| ÷ depth, not by the
  QS amplitude. QH fields have $|w|=|\iota-N|\approx3$ and sit deep inside it. QA fields have $|w|\lesssim0.7$, so
  the same ripple amplitude is 4–10× more damaging. QA devices need near-precise QS (LP QA, χ ~ 1e-3) before the
  score means anything. For typical QA equilibria, ripple-trapped orbits, not the linearized single-well drift,
  dominate the band.
- A narrow-band, few-radius quadratic objective has a large near-null space. Minimizing it at fixed budget finds
  mode cancellations specific to the training radii and band. The flat Q1 and two-term E are positive definite
  over all modes, so their gains transfer more uniformly. This is the usual specificity-versus-coverage tradeoff.
  It predicts that training on more radii and the full simple band would remove most of the held-out losses. That
  is untested here.
- When candidates differ by random amplitude changes, Q1 and E already rank held-out drift with rank correlation
  ~0.95. The score's coherent phase information then has little left to add. With sign flips (E1, post hoc) Q1 is
  blind and the coherence term is all that matters. It then transfers to other radii **only when the off-line
  spectrum keeps its shape with radius** (LS19 A80, +0.99). In QH β5% it reverses (−0.41). The interference
  condition in a k-block, $c_{mk}/c_{m'k}\approx-W_{m'k}/W_{mk}$, involves the well shape and $w$, and the relative
  amplitudes at each radius. A cancellation tuned at three radii is therefore not a property of the field. This is
  the most direct evidence here on X166's central claim: **the claim holds locally (in radius and band) and
  fails as a global design principle unless every radius and band of interest is trained**.

**Confounders.**
- (i) The in-sample advantage (T2a, T3 training) is built in: the score is the first variation of exactly that
  truth.
- (ii) The multiplier model keeps every wave's radial profile. That *favours* radial transfer of a score-trained
  step, so real design changes, which reshape profiles, are unlikely to transfer better.
- (iii) In T1 the direct drift carries $1/|w|$ and absolute flux units while Q1 and E do not. The transform-aware
  baselines Q1/|w| and E/|w| did no better (146 and 149 of 153).
- (iv) The candidate spread differs strongly between fields: 26% in QH β5%, 3.6% in LS19 A80 for sign flips. A
  "win" on LS19 A80 is worth a few percent of drift.
- (v) The base-grid numerical error (≤1% on HSX) is below every decisive difference reported, and the refined
  rechecks confirm each decision.
- (vi) The β5% QH shares its design school with LP2022. HSX, LS19 and the QA set do not.

## 4. Failures and exact scope

- **Fails (pre-registered):** T2 primary and T3 on QH β5% and LS19 A80, which are the only decidable fresh
  configurations. Their scope: one random multiplier model (real factors per wave, same at every radius, budget in
  the Q1 norm), 3 training radii, design band [.15,.85], one step, 24 directions. Equilibrium-consistent families
  (coil or boundary changes re-solved) were not available. The outcome could differ there.
- **Undecidable:** all three fresh QA configurations (topology). HSX T2 and HSX's primary T3 criterion (held-out
  surfaces s=.10 and .94 non-simple). LSP19 has only 3 Boozer surfaces, so it has no held-out radius.
- **Not shown to fail:** the score as a diagnostic inside its domain; T0 and T1 favour it.
- Numerical: no interval bounds. The direct grid was pre-registered and is coarse for high-ν content (found, and
  handled by the tie rule and the rechecks above). Topology flags depend on grid resolution near marginal χ (HSX
  s=.80).

## 5. Unfinished runs, cluster

None: every run listed here finished. No cluster requests; the cluster was not needed, since all computations
took minutes on four cores.

## 6. Ideas not pursued (next steps, with cost)

1. Equilibrium-consistent T3: re-solve vacuum fields for boundary or coil changes (e.g. a Neumann source fit to the
   HSX or QH β5% boundary, as M13 did for LP) and redo T3 with the frozen score. About 1 day of workstation time;
   the decisive test the brief asks for.
2. Train the score on more radii (e.g. 5 training and 5 held-out, interleaved, including the edge). E2 already
   shows that the wide band removes the pitch loss. About 1 h with the present scripts.
3. Phase rotations (not only sign flips) and pools on further radially non-uniform fields, to map when the
   coherence information transfers. About 30 min per configuration.
4. Test the χ domain indicator prospectively on further public configurations (W7-X, ARIES-CS, QUASR samples). Minutes
   per configuration once the inputs are staged.

## Replication (repository root; public inputs in `swarm/M182/scratch/public/`, sha256 in `inputs.txt`)

~~~sh
SW_THREADS=4 swarm/sw run M182 -u swarm/M182/test_direct.py            # direct code vs frozen score, synthetic
SW_THREADS=4 SW_TIMEOUT=3600 swarm/sw run M182 -u swarm/M182/survey.py survey.json            # T0/T1 data
SW_THREADS=4 SW_TIMEOUT=3600 swarm/sw run M182 -u swarm/M182/survey.py survey.json LS54
for c in QHb5 HSX LS54; do SW_THREADS=4 SW_TIMEOUT=3600 swarm/sw run M182 -u swarm/M182/t23.py t3 t3_$c.json $c base; done
for c in QHb5 HSX LS54; do SW_THREADS=4 SW_TIMEOUT=3600 swarm/sw run M182 -u swarm/M182/t23.py t2 t2_$c.json $c base 4; done
for c in QHb5 HSX LS54; do SW_THREADS=4 SW_TIMEOUT=3600 swarm/sw run M182 -u swarm/M182/recheck.py $c refined; done
SW_THREADS=4 SW_TIMEOUT=3600 swarm/sw run M182 -u swarm/M182/recheck.py HSX conv
for c in QHb5 LS54; do SW_THREADS=2 swarm/sw run M182 -u swarm/M182/explore.py e2 $c; SW_THREADS=2 swarm/sw run M182 -u swarm/M182/explore.py e1 $c; done   # post hoc
python3 swarm/M182/analyze.py > swarm/M182/analysis.txt; python3 swarm/M182/domain.py; python3 swarm/M182/perseg.py QHb5 HSX LS54
SW_THREADS=2 swarm/sw run M182 -u swarm/M182/test_res.py QAasym 0.5; SW_THREADS=2 swarm/sw run M182 -u swarm/M182/test_conv.py HSX:0.5 HSX:0.8 QHb5:0.5
SW_THREADS=1 swarm/sw run M182 -u swarm/M182/test_booz_res.py QHb5 HSX LS54
~~~
