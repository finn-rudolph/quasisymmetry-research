# X13 notes

Status: active, first exact-model round. No result claimed yet.

Read protocol, search brief, mission, round-3 report/referee sections M16,
X3, X7, X10, M18, X12, and the exact assembly and reduction proofs.
All writes are confined to X13; Python runs via swarm/sw run X13.

## Plan and reasoning

The full problem remains open. Use the vacuum witness system and the
correct affine cutoff h=6 at stages 9 and 10. The stage-2 normal form has
B0=e_z, u0=(a,0,1), H13=1 after spatial dilation, and free
(a,H11,H12,H23,s,t,w), with a nonzero and real s^2+t^2 nonzero.
M18's complex transfer discriminant must be tracked: finite-field rank
losses on its zero locus are not evidence against real rigidity.

First build a reproducible exact elimination engine with polynomial
equations and constant-pivot linear substitutions, starting with fixed
rational stage-2 data. This provides a tractable subcase if the general
seven-parameter model grows too large. Validate equations against both
certified stage-9 centers and retain all compatibility equations.
Do not infer characteristic-zero emptiness from unit ideals mod p alone.

Next: exact assembly, low-stage elimination, estimate resulting polynomial
size; run Singular/msolve on reduced systems and record precise scope.
