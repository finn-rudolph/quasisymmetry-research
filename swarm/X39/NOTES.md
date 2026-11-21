Last updated 2026-11-21 14:11 by X39 (Codex)

# X39 working notes

Status: first structural correction found; no computation running. Exploration of the obstruction tower, distinguishing linear functionals from nonlinear compatibility.

## Starting position and plan

- Read COMMON, LANE, MISSION, problem statement, facts index, knowledge index, PRIOR_ART, cluster rules and current ideas/bulletin. No pre-existing NOTES. M64 has a mission and prior tests, but no NOTES yet.
- Prior-art result: at sampled rational jets, derivative lifts span the stage-11--15 left kernels, with five stage-9 seeds and one stage-10 seed (stage 11 on s=0). Four line derivative identities are symbolic. These statements do not yet prove closure of nonlinear obstructions or formal integrability.
- First question: write the five image columns in divided-power coordinates; identify their annihilator and the failure of derivative stability. A constant-coefficient module argument requires actual stability, not only dimensions of intersections.
- Independently audit the proposed tangency and Fuchsian formulations: translating a row functional can differ from differentiating its jet-dependent coefficients. Record exact hypotheses and implication directions.
- All writes stay here; Python only via swarm/sw run X39; no network, package installation, direct git or cluster jobs.

## Evidence and open work

1. **CLAIM (exact rational samples, same engine as prior test): the prior test's "six generators" is too strong.** It measures K_L intersect span(all lifts), allowing cancellation between lifts that individually do not annihilate the fibre. `check_admissible.py`, `runs/admissible.txt` instead spans each operator's admissible intersection. At h,g,s=(2,3,5), and also s=-2h, this span has codimension 2 at stage 11 and codimension 1 at every stage 12--17. The weak prior span still fills K_L. Thus the observed weak recurrence is not a differential-module closure. Needs independent cross-check and a hand explanation.
2. **Source-based correction of tangency interpretation:** x translation leaves a=0 unless a'=2s-2h+g/2=0 (M27 E0; already warned in the round-8 Astra panel). It is an ambient jet/contact motion, not a vector field on the crossing cover. Also differentiating lambda(y) Phi includes (D lambda) Phi: this vanishes on the full lower raw solution set, but not merely from lambda Phi=0. Audit continuing.
3. At s=0, and at tested h=0 and s=Omega0=0, every individual family transfers and the admissible-span issue disappears. These are sampled five-column statements, not a claim that these five columns give the entire true fibre on exceptional strata.

Next: derive a transparent symbol model; cross-check the new span computation independently; assess finite linear span versus nonlinear closure and the finite/formal distinction in (AX)(i).
