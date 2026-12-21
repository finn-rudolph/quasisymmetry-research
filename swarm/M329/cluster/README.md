# M329 cluster requests

Both are read-only on the verified build of job 33884030 (run-33884030-0), like the census
(`rounds/R25/lean_redundancy_census/run_census.sh`). Neither one decides a mathematical fact; both decide the
migration design in [NL2b.md](../NL2b.md) §5. **Local test:** I could not run `lake` or `lean` on the workstation:
this lane's sandbox hides `~/.elan`. The Python generator `make_level5.py` was run locally and writes a 50-root
`Level5.lean`; both shell scripts pass `bash -n`.

## level5 — declaration-level reach of the P5 route

- **Command** (repository root, conda env `qs` for python3):
  `bash swarm/M329/cluster/run_level5.sh ../out/M329/level5`
- **Resources:** 4 cores, 32 GB, 1 h. The census on all 4,771 modules took 13 min and 15 GB; this one imports the
  closure of 25, 26 and 28 only.
- **What it does.** It loads the compiled modules and, for each of 50 root declarations, computes every project
  constant reached through used constants. It reports each reached constant that lies in one of X313's 101 cut
  modules, is a named level-five or P6 lemma (`P6`, `base_five*`, the `*_raw` bounded lemmas, `half_quartics`,
  `full_quartic`, `classify`, `stationary_parameters`) or has `Quintic`, `checked_five`, `five_identity`,
  `five_input` or `base_five` in its name, each with a shortest path. The roots are the declarations that NL2b
  keeps for the P5 route: `k_pole`, `divergent_pole`, `finite_bounds`, `ordinary_table`, `small_regular`,
  `Full.exclude`, `Full.filter`, `bounded_conic`, `Conic.wave`, `Stationary.speeds/signature/half_absent`, the
  FullEnd and Calm lemmas, `SmallType.no_*`, 26's arc and Taylor lemmas, and 24, 20, 28.
- **Controls:** `local_type`, `classify`, `exclude`, `Half.exclude` and `Matched.exclude` must show hits. If they
  do not, the query is broken and says nothing.
- **Expected answer and meaning.**
  - Every ROOT line ends `hits 0`, and the controls hit: no kept declaration depends on level five through derived
    objects. NL2b's map is complete at the declaration level, apart from bounds passed as numerals, which merge 1's
    build checks (NL2b §5).
  - A ROOT with hits: that declaration needs a split or a replacement. The path names the culprit, and NL2b §1 gains
    a row.
  - `NOT FOUND`: my guess of the name is wrong; harmless for the other roots.
- **Return:** `../out/M329/level5/level5.txt` (a few kB), `level5.log`, `time.log`.

## m4 — does Lake skip unchanged interfaces? (the plan's measurement M4, made decisive)

- **Command** (repository root): `bash swarm/M329/cluster/m4_cutoff.sh ../out/M329/m4`
- **Resources:** 32 cores, 192 GB, 3 h.
  - The script copies the verified project without `.lake/packages` (it links them) and appends one public
    definition, `Curve.m4Probe`, to `ClockCurveExclusionCurve`.
  - It then runs `lake build --no-build` and `lake build` for two medium checks downstream of `Curve`:
    `ClockSylvesterTests` (2,185 s, 38 GB, does not name `Curve`) and `ClockDivergentCheck` (1,556 s, 39 GB, names
    `Curve`).
  - Scratch: one copy of the build tree.
- **Why a build.** `--no-build` cannot show early cutoff, because whether a downstream module is out of date
  depends on whether its imports' rebuilt outputs changed. The script records both.
- **Expected answers and meaning.**
  - (a) `VERDICT … not rebuilt` for both checks, and only a few modules rebuilt: Lake v4.36 stops at unchanged
    public interfaces. Merge 1 of NL2b then rebuilds only the modules whose public interface changes (expected:
    tens). D0 is unnecessary, and coexistence costs little.
  - (b) Both checks REBUILT: every downstream module rebuilds. Merge 1 costs the 610 modules of NL2b §5
    (68,759 s, peak 540 GB with the old route present), once. D0 is then worth it only if more than one merge must
    touch `Curve`'s upstream.
  - (c) Only `ClockDivergentCheck` rebuilt: cutoff works through modules that do not name `Curve`. Plan by the
    Curve-naming set (521 modules).
  - A `no-build exit` other than 0 **before** the edit means the copy is not up to date. Then the result says
    nothing; report the first lines of `before.log`.
- **Return:** `../out/M329/m4/{before,nobuild,build,time}.log` (trim `build.log` to its `Built`/`Replayed` lines if
  large) and `built.txt`.
