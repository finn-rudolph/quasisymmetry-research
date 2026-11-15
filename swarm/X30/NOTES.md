# X30 working memory

Status: active, 2026-11-15. Protocol and brief read in the requested order.
No result claimed yet. Only X30 files may be written; Python runs use
`swarm/sw run X30`; only the parent syncs. One heavy computation at a time,
maximum 4 GB. No network or package installation.

## Current round

1. Obtain an exact rational certificate for X28's eta=-1 generic system.
   Subagent `certificate` owns `cert_*` and `certificate.md`, and currently
   held the first heavy-computation slot. No useful ORCH certificate found.
   Homogeneous serial Singular modStd timed out at 240 s (no basis); this is
   a negative computational outcome, not evidence about characteristic zero.
   An initial library worker-socket attempt failed before algebra; subsequent
   jobs are local/serial and set TMPDIR inside X30/runs. Modular multiplier
   lifting and a lower-degree conic substitution are the next certificate routes.
2. Parent prepares X28's existing `etaNuP` generator for X30 output paths,
   arbitrary pure mode n, and bounded compressed artifacts. Symbolic-eta e1
   generation is now running (600 s cap, 4 GB, output eta_mode2_e1_driver.txt);
   orders 2 and 3 saved. Parent holds heavy slot until it ends.
3. Subagent `scope_audit` independently reviews hypotheses, exceptional
   divisors, eta scaling, and resonance scope; no heavy computation yet.
   It has written `scope_audit.md` and a monomial normalizer. Eta sign is gauge;
   its magnitude is physical. Proposed exact rescaling uses y=eta^4,x=nu^2,
   retaining all first-order divisors in a raw 17-equation polynomial system.
4. Subagent `cert_audit` prepared an independent rational identity verifier and
   is deriving a direct scaled-coordinate generator to avoid eta expression
   swell. No additional heavy process is active.

## Evidence and inherited results

- X28's full eta=-1 generic ideal is reported unit modulo 32003 and 65521;
  msolve rational output reports no solutions. These are not yet our
  characteristic-zero certificate.
- X28 supplies written exclusions of z=0 and z=nu for real nu!=0 on its
  particular beta branch; these require preserving all scope qualifications.
- The reduction concerns formal P5 near-axis coefficients, unit circular
  base, stellarator symmetry, pure first curvature mode n=2, nonzero eta/nu.
  Other first modes and resonant homogeneous beta data are outside it.
- In msolve input every polynomial must be expanded: parentheses can be
  silently misparsed. In particular use sat*x*w^2-sat*x*w-1.

## Next

Run the symbolic-eta generator after the certificate job releases the
heavy slot; audit eta=-1 specialization against X28's exact JSON and retain
all denominator strata in any subsequent elimination.
