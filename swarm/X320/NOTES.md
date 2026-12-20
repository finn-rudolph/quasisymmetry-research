STATUS 13:47 | now: QS/Lib periodic scalar theorem per INBOX 13:44 | since last: verified source, discarded initial draft and rows | next: normal coordinates, explicit wave witness, both fits

Pressure worktree on branch X320, start fc6739b. Use lean-pressure/ per its README and brief
(B4 lives there, cache present only there). No edits to lean/ or frozen files. Cached targets only,
4 GB, cores 12–13. Deadline 16:37 workstation time.

The 13:44 user decision in INBOX supersedes the careful draft. All Lean deliverables in QS/Lib
plus a fit file in swarm/X320. Source is Dubrovin with Bertola, ch. 7, Example 7.2 and Theorem 7.3.
Use time t and periodic s, jets (u, (u_t,u_s), (u_ts,u_ss)), an open uniform strip and uniqueness.
The common change X(t,s) = γ(s) + t ν(s) has metric diag(1,w) where w = |X_s|².
The normal coefficient of the pulled back Laplacian is one. The circle and M186 have
zero Dirichlet data. Pick the normal pointing along the desired gradient.

The sandbox mounts this worktree's index read-only. Use the approved Git commands with
explicit paths to commit, then run swarm/sw sync X320 and verify git status.
