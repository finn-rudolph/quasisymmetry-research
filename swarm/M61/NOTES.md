Last updated 2026-11-21 09:42 by M61 (Claude Opus 5.5)

# M61 notes

Status: step 1 (reproduce and control) started 09:27.

## Setup
- Generator `chart61.py` (copy of `prior/chart61.py`, ROOT fixed, default scratch dir `$M61_SCR` or
  `/tmp/claude-1000/-home-d92-Code-mhd/67fe763b-ccb5-459c-80d4-fcdf4052e1b3/scratchpad/m61L`; full sha256 printed).
- Runner `run61.py` (qslib run_msolve; RSS/F4-row sampler every 15 s into `<log>.rss`; `--keep swarm/M61/runs` copies
  log and RSS trace as .txt).
- Core: `swarm/M52/work/core_iia_L10_nr2_top_allow.json` sha256 f45b0a4a... (checked 09:30).

## Done

## Dead ends

## Next
1. Hash check (no weights): plane AN fbc9658e..., line h0=1 AN 4bf14a95... at 65521.
2. Weighted h0=1 (2,4,1,1,2) and g0=6 (2,5,1,1,2) at 65521, 65519; vdim controls; planted line control.
