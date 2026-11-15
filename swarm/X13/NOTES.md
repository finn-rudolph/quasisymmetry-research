# X13 notes

Status: FINISHED. See `result.md`. Explicit rational third-jet nonextension
to stage 9 is PROVED with an independently checked Bezout identity.
General stage 10 and the full fixed-second-jet finite-field case remain
undecided after the solver's crash. ALL X13 runs have ended.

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

## Round 1

`model.py` imports X12's exact rational bilinear assembly. At each level it
row-reduces the constant symbol augmented by the identity, parametrizes its
kernel, and substitutes only variables having a nonzero constant linear
coefficient. Thus this reduction loses no algebraic component. Arbitrary
nonlinear equations are retained, including redundant syzygies.

Fixed second jet: (a,H11,H12,H23,s,t,w)=(1,0,0,0,1,0,0), H13=1.
Through stage 8: 10 equations in 15 active variables, degrees <=8. Direct
msolve mod 32003 on stage 8 timed out at 90 seconds (no conclusion).

Restricted third-jet slice `line3`: free k3v0,k3v7, other six stage-3
symbol coordinates zero. These are raw coefficients, not arbitrary
abstract constraints: k3v0=[y^3]chi, k3v7=[y^2]u_z; the six fixed
coefficients are [y^2 z]chi, [y^2]u_x, [x^2]u_y, [xy]u_y,
[y^2]u_y, [xy]u_z. On this slice W=B0.(grad F x grad G)=-12 k3v0.
Stage 10 reduces to 63 equations in 11 active variables. Saturating by W,
msolve gives the unit ideal over F_32003 in 0.1 seconds (EXACT MOD P;
no real/rational inference yet). `runs/solve_line3.txt`.
Singular over Q at stage 9 timed out after 120 seconds; stage 10 Q is
running with the same cap. No claim of a stage-9 extension in this slice.

Next: finish Q test, independent equation/reduction audits, additional
primes, and broader slices/full fixed-second-jet model if tractable.

## Round 2

`audit.py` passed exact all-row identities through stage 6 over Q and
F_32003, an independent M16 residual check, and all-row identities through
stage 7 in the localized third-jet slice. Both archived certified stage-9
centers satisfy the raw equations to <3.5e-79 at 100 digits; the independent
cubic/cokernel formulas agree <8e-78 and their stage-10 obstruction is
nonzero. `runs/audit.json`.

Exact Q result: fixing k3v0=1 as well in the slice above forces k3v7=-1
at stage 4. The explicit third jet in `theorem.md`, Proposition 3, has no
stage-9 completion: Singular's rational std returns {1}, 5.3 seconds.
Stage 10 independently returns {1}, 1.6 seconds. Stage 8 has complex
dimension 3; no real-existence claim yet. This is a restricted stage-9
exclusion, not a stage-10 theorem on all U. Evidence exact Q, currently
trusting Singular (explicit independent Bezout witness still desired).

The one-parameter line3 Q computations timed out at 120 seconds; its
localized version (inverse of k3v0 included) still timed out at 60 seconds.
Do not count those as exclusions. They remain distinct from point3.

Active run: full fixed-second-jet model through stage 10 over F_32003,
with exact row-span simplification. No third-jet restrictions. Limit 600s,
6GB, log `runs/model_full2_p32003.txt`. At stage 8 it has 5 equations in
15 active variables; constructing stage 9. Next try msolve if build fits.

## Round 3 (current)

Restricted exclusion strengthened: an explicit rational Bezout identity
sum h_i f_i=1 for the ten span-reduced stage-9 equations is independently
verified in python-flint. There are 995 coefficient monomials. This is now
an exact computer-assisted proof rather than merely a trusted Groebner
answer. `bezout.py`, `runs/point3_span_L9_bezout.json`, theorem.md Prop3.
The Singular lift's optional product print had a syntax error, but its
coefficients were written and the independent exact identity passed;
the print is removed from the script. Certificates are losslessly gzipped.

Full fixed-2-jet mod-32003 build reached stage 10: 59 equations, 17 active
variables, degree <=12, 792222 terms. It then stopped at an artifact size
guard (one polynomial >1.7MB), NOT an algebraic failure. No complete stage-10
model was saved. Export now splits long polynomial strings as well; final
assembly will also avoid substituting unused reconstructed high fields.

A better rank-two chart is prepared: W=2*k3v6-12*k3v0 replaces k3v6;
localizing W is valid on the requested stratum. The stage-7 remaining
equation has coefficient -W/2 on k5v3, enabling an additional exact
elimination. This has not yet been run through stage 10.

The rank-chart all-row check now PASSES through stage 7 over F_32003,
with all third-order data free (`runs/rankchart_audit.txt`). The first
attempt exposed zero coefficients retained by modular from_dict after
Laurent cancellation; explicit reduction/filtering fixes this. No result
from that failed attempt was used. The nonlocalized models and the Q
Bezout proof do not use that modular Laurent path.

The one-parameter third-jet slice has saturated stage-10 unit ideals at
32003, 32009 and 65521 (msolve, all exact finite-field calculations).
This is not yet a Q exclusion of the entire one-parameter family.
`runs/solve_line3_p32009.txt`, `runs/solve_line3_p65521.txt`.

Active job: optimized retry of full fixed-second-jet mod-32003 assembly,
600s/6GB, `runs/model_full2_retry.txt`. All other jobs have ended.
Next, in order: solve this saved full model; localize its already-built
equations with `localize_model.py` if needed (avoids rebuilding high jets);
check the smaller one-parameter stage-9/10 systems as time/resources allow.

## Round 4

Full fixed-second-jet mod-32003 model saved successfully:
`runs/full2_p32003_L10.json` and its referenced chunks. Stage 10 has 59
equations, 17 active variables, degree <=12, 792222 terms. No third-jet
restriction. Direct W-saturated msolve timed out at 120 seconds at a
140715 x 723585 degree-11 matrix: UNDECIDED, not an exclusion.

`localize_model.py` changes k3v6 to 6*k3v0+W/2, inverts W, eliminates four
more variables, and clears Laurent denominators by units. The saved system
`runs/full2_rank_p32003.json` has 51 equations, 14 variables (including
the inverse), degree <=13, 665199 terms. Equivalent on W!=0. Initial
metadata serialization failed on a flint integer; fixed, rerun completed.
The full model was preserved throughout.

The one-parameter slice also gives a unit ideal WITHOUT W saturation over
F_32003 at stage 10; its Q slimgb attempt timed out at 60 seconds. No Q
exclusion of that whole family is claimed.

Next active run: msolve on the 14-variable localized model, at most 256
pairs per F4 matrix, 180 seconds. Then small stage-9 family scope checks,
final validation and consolidation if no decision emerges.

Reduced 14-variable msolve reached successive degree-11 matrices but hit
the 180s cap, not memory exhaustion. Its pair backlog was still evolving.
A longer (900s) bounded attempt is warranted before declaring a resource
impasse. This will use a separate `long` label so the short-run evidence
is preserved.

Scope check: the one-parameter family's saturated stage-9 ideal is already
unit over F_32003 (0.1s), so its stage-10 modular exclusion need not be a
new order-10 obstruction. Localizing the Q stage-10 model gives 27 equations
in 7 variables, 3910 terms; one final Q slimgb check is in progress before
the longer full fixed-second-jet finite-field attempt.

Q localized-family slimgb also timed out at 60s: no Q decision for that
family. Sole active run started ~06:06: `runs/solve_full2_rank_long.txt`,
900s solver cap / 960s wrapper / 6GB. It uses the saved 14-variable model
and `--pairs 256 --label long`. Poll until it ends. All other runs ended.

## Final computation outcome (~06:14)

The long F4 run ENDED at 505.8 seconds with return code -11 (SIGSEGV),
under the 6GB cap. Last completed matrix: 144355 x 858516 at degree 12;
10052 pending pairs were reported before the crash. No final basis, unit
ideal, point, dimension or real conclusion. Do not call this proven memory
exhaustion: the recorded fact is a solver crash under the cap.

All solver/assembly jobs have ended. Consolidating final result and
losslessly packaging model chunks. Full stage 10 remains open, including
this fixed-second-jet slice over F_32003. The successful result is the
explicit Q third-jet exclusion, plus exact models/tools and modular
restricted-family exclusions. Further generic parameter elimination or
another structural identity is needed; current F4 expansions hit a
computational impasse.

Final packaging and validation: model chunks are losslessly gzipped;
`runs/packed_manifest.json` verifies unchanged equation hashes for the
25-row stage-9, 59-row stage-10 and 51-row localized models. The first
packaging pass hit a deleted-file iterator entry; the idempotent retry
passed. Final certificate-input regeneration and independent Bezout
verification passed. No file exceeds 2MB. Result written, final sync next.
