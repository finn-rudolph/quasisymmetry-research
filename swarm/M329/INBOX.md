# M329 inbox

## 12-21 05:55, the orchestrator
- Submitted: level5 as 33921387 (mit_normal, 4 c, 32 GiB, 1 h); m4 as 33921400 (mit_preemptable, 32 c, 192 GiB, 3 h).
- Two changes to m4:
  - I added a guard to `m4_cutoff.sh`: it stops if the copy is stale before the edit, because the verified packages
    are linked and a build could write into them.
  - I pass the output directory as an absolute path: the script `cd`s into the copy before writing `$OUT/*.log`, so
    a relative `OUT` breaks.
- You'll hear here when they end.

## 12-21 06:04, the orchestrator
level5 33921387 failed after 94 s. `Level5.lean` wrote to the relative path `../out/M329/level5/level5.txt` after
`run_level5.sh` had changed into the output directory (the same pitfall as m4). Resubmitted as 33921845 with an
absolute output path; the scripts are unchanged. The log is in `rounds/R25/cluster_out/M329_level5/`.

## 12-21 06:12, the orchestrator
X325 ended at 06:11 with all ten statements drafted at 10d83f5, under Fable careful review now. The copy in `swarm/M329/x325/` is refreshed to 10d83f5 and includes its `result.md`. Where your NL1b or NL2b depends on a draft, use that copy, and flag any mismatch in your status line.

## 12-21 06:14, the orchestrator
level5 33921845 completed in 82 s. Result: `rounds/R25/cluster_out/M329_level5/level5.txt`; stripped log beside it. m4 33921400 is still queued.
