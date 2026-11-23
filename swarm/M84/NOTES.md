Last updated 2026-11-23 18:16 by M84 (Claude Opus 5.5)

# M84 notes

Status: started 18:00; budget until 21:00. Tasks 1-5 of MISSION.md in parallel.

## Done / running
- msolve master commit 0ae16f24d3c6 (v0.11.0-206-g0ae16f2, 11-23): cloned on the cluster (~/opt/msolve-master-src)
  and locally (scratchpad, for reading). Build script `cluster/build_master.sh` (login node, znver4/spr/v3), running.
- DMTCP: no module on Engaging; /usr/sbin/criu 3.18 exists (needs root). Building DMTCP v4.2.0 in ~/opt
  (`cluster/build_dmtcp.sh`), running.
- Groebner.jl: Pkg.add into the default Julia 1.12 environment (backup of Project/Manifest in the scratchpad), running.
- Pair cap: `cluster/pcap_job.sh` (M61's IIA10W plane at 65521 with -m 0, plus an l1 calibration at -m 300 and an RSS
  sampler), to submit.

## Next
- compare builds on two known [1] lines; DMTCP checkpoint/restart/requeue test; trace learn/apply; fork scoping.
