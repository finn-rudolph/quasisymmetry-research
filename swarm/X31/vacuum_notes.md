# Vacuum sublane memory

Status: finished its delegated work; no process running. Parent owns NOTES.md, result.md and sync.

Established, with complete proof in `vacuum_theorem.md`:
1. Complementary P!=0 seven-dimensional rational flow chart (1604-term constraint), exactly verified by `vacuum_other_chart.py`. Together with M23's T!=0 chart this covers every nonzero real quadrupole; zero at an isolated point remains a separate case.
2. Exact formal rigidity on one normalized stellarator-symmetric quadrupole-zero slice: eta=nu=kappa(0)=1, b2=u²/2, T(0)=0. Every formal third-order solution is the constant-curvature/torsion helix; analytic closed axes cannot contain such a germ. Finite branches are decided by Q Bezout certificates, then a derivative-weight/lowest-order argument rules out higher contact. Scripts `vacuum_zero_eliminate.py 8 cross|flat`, `vacuum_zero_audit.py`, `vacuum_zero_linear.py` take seconds. Important: kappa(0)=nu=1 are genuine restrictions, not disposable gauges.
3. Independent read-only audit of parent closure/embedding and delegate's new pressure family is in `vacuum_closure_audit.md`: no substantive error found, one harmless minratio reporting issue sent to parent. No heavy integration rerun by this subagent.

Dead/limited approaches: direct global 15-variable invariant-set elimination not attempted because no tractable precise reduction emerged; no global vacuum decision claimed. Constant-quadrupole periodic-axis energy argument was independently found, then delegated to pressure_families who proved its MHS version. Precursor `vacuum_singular_probe.py`, `vacuum_zero_crossing.py` are superseded by the exact certificates above. The early unqualified `vacuum_zero_equations.json`/`vacuum_zero_elimination.json` are duplicates from before branch naming; use only branch-qualified outputs.

Next promising questions: generalize the singular slice to kappa(0),nu,b2 parameters; classify the invariant set of the two nonzero-quadrupole flow charts. Both remain open. Any broader analytic/nonanalytic rigidity conclusion requires additional proof.
