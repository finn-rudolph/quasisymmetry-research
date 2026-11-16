# X36 result: pressure symmetry-line reductions and exact finite counterexamples

**Status: finished locally with the general finite statements unresolved.
All local and subagent computations have ended.** No exact nonsymmetric
quasisymmetric field, compact nested tori, universal nonexistence theorem,
or infinite extension is claimed. Cluster inputs and standalone generators
are prepared and requested through swarm/sw; X36 did not submit jobs.
At the final sync the orchestrator confirmed submission of jobs29293939-43:
basic B_p32003 target solves and generator/solve chains for basic65521,
generic32003 and alpha32003. Outcomes are pending in
`swarm/ORCH/cluster/JOBS.md`; these are not X36 local runs.

The main theorem/evidence index is [theorem.md](theorem.md). Normalization:
X32's (c,alpha,delta,d,c1,r,q), B0=e_z,dp0=e_x,C0=c!=0;
F=|B|^2,G=B.grad F,W=B.(grad F cross grad G),P=p+F/2,
a'/a=(C'-D)/C,v=u/a,T=sym Dv. Evidence labels below distinguish complete
proofs and exact rational certificates from finite-characteristic claims.

## Proved: the pressure base case cannot begin below stage nine

**LEMMA / computer-assisted exact Q.** On the second jet
(1,0,1,0,0,0,0), a rational FULL invariant stage8 jet has zero normalized
strain along the line through x^6, but

    v_y,xx=-120, v_z,xx=6, W=24, P_x=2.

All540 original M19 equations and14 line-strain coefficients vanish
exactly. Thus B_p(8) is false even on the real rank-two stratum; so are
the lower stages. Full coefficients:
[runs/Bbasic_Q_L8_counterexample.json](runs/Bbasic_Q_L8_counterexample.json).

**LEMMA / exact Q certificate.** The entire fixed third jet of this
example has NO stage9 line-strain completion, with all fourth and higher
field/pressure/profile coefficients free. Complete constant-symbol
elimination reduces it to five bivariate equations, degree<=4,46terms.
A literal rational Bezout identity equals1, with24 multiplier terms;
independent python-flint multiplication verifies it. This excludes that
third jet, not its whole second-jet slice, and does not prove B_p(9).

Proofs, physical third-jet coefficients and independent verification:
[model_audit.md](model_audit.md), Sections5-6;
`low_stage_counterexample.py --stage 8`,
`low_stage7_probe.py --free4 --stage 9`, `low9_certificate.py`.
Earlier exact stage6/7 examples are retained as intermediate evidence.
Finite jets do not establish a field.

## Proved: cylindrical pressure R targets fail through stage fourteen

**LEMMA / computer-assisted exact Q.** The second jet
(1,2,1,1,2,1,3) has a rational FULL stage14 completion with

    normalized strain t=3,
    alpha^2+(delta+1)q=10,
    F_x=P_x=2,
    d_yG=d_zG=0 along the line through x^11.

All2835 original M19 equations and24 line coefficients vanish exactly.
The cubic-kernel assignments are
k3v0=k3v4=0,k3v1=225/4,k3v5=178/11; reconstructed remaining free
coordinates are zero. Full rational evidence:
[runs/RQ_L14_counterexample.json](runs/RQ_L14_counterexample.json).

This refutes the proposed finite conclusion that all dG-line survivors
must lie on the cylindrical cone at every stage<=14. It does NOT refute
the desired weaker field conclusion G=0. In fact this same finite jet is
isodynamic to all checked orders: G=0 through bulk degree12,
dF wedge dp=0 there, and F=f(p) throughdegree13. The polynomial profile
begins f=1+2p-(1735/33)p^3-(338885/968)p^4+... . These are exact finite
identities, not a formal or convergent solution.

Proof and residual checks: model_audit.md Section7;
`r_q_counterexample.py --stage 14 --audit`. The original unrestricted
R-line models are nonunit mod32003 at stages10 and12; the rational full
jet is stronger evidence than those earlier modular answers. An
unrestricted Q stage12 Groebner attempt timed out60s before the small
exact specialization was found; that failure is recorded plainly.

## Proved: pressure continuation, exact controls, and conditional global symmetry

**LEMMA, hand proof.** Two real-analytic stellarator-invariant one-system
solutions with the SAME analytic profiles C,D and matching normal
 two-jets of both B,p along a line interval agree near that interval if
its common total pressure P is nonconstant and B,C are nonzero. The
inductive obstruction is (2P_x/|B0|) d_eta^3(delta p_m)=0 for m>=3.
Full proof: [pressure_uniqueness.md](pressure_uniqueness.md); independent
review: [pressure_proof_audit.md](pressure_proof_audit.md); exact symbol
checks: `uniqueness_check.py`.

**LEMMA, hand proof plus symbolic checks.** Exact G=0 cylindrical pressure
solutions admit arbitrary analytic radial magnetic profiles f,g with
p_R=-f f_R-g g_R-f^2/R!=0. An explicit f=g=R example has nonzero normalized
strain. The family realizes exactly the real cylindrical second-jet cone
alpha^2+(delta+1)q=0 away from its apex, with arbitrary c!=0,d,c1,r.
This is a classification WITHIN that ansatz, not of all pressure survivors.
The fields are symmetric/isodynamic and have cylindrical pressure surfaces.
Proof and rational Cartesian control: [pressure_r.md](pressure_r.md).
`pressure_r_check.py` passes exact vector and finite-matching checks.

**LEMMA, conditional implications.** Let P_p denote the universal REAL
pointwise invariant stage12 exclusion of W!=0,T!=0 (X32, still open).
Let B_p[L] universally force v0''=0 from visible line-strain conditions
where P_x!=0. For an analytic C!=0 equilibrium near a regular closed
stellarator-invariant magnetic axis, dp=0 on the axis:

- If the transverse Hessian of p is definite, P_p+B_p imply axisymmetry.
- Without that Hessian assumption, a sufficient extra finite R*_p would
  force H=Hess_perp p/p_x to satisfy detH=0,H_x+H^2=0 and
  B_ab=H_ab(B0_x-H B0) along the line. These identities construct a
  same-profile cylindrical comparison field, and the proved uniqueness
  theorem gives G=0. With a strict extremum axis, connected regular
  pressure tori and nonconstant |B| on a torus, this alternative is
  excluded and axisymmetry again follows.

Complete hypotheses and proofs: [pressure_global.md](pressure_global.md).
The conclusion with pressure is symmetry, not vacuum-style nonexistence.
The sufficient cylindrical finite assertion is actually false through
stage14 as above; existence of a valid higher stage is NOT asserted.
The Morse-axis theorem needs no R assertion and is the cleaner reduction.
These theorems leave C=0, singular pressure labels and nonanalytic fields
outside their scope. Every universal finite statement remains a hypothesis.

## Weaker R target: positive modular evidence and a precise remaining gap

**LEMMA, hand proof.** grad p cross grad F=G u. Where p_x!=0, define f
by F0=f(p0); then G=O(rho^m) iff F-f(p)=O(rho^(m+1)). The first normal
G term is a single power A*(z+(C/p_x)y)^m. On a dG-line the first possible
term is cubic. Proof: [pressure_isodynamic_gap.md](pressure_isodynamic_gap.md).

**CLAIM, exact mod32003 and65521.** On the WHOLE second-jet slice
(1,2,1,1,2,1,3), the complete stage10 compatibility model with dG-line
throughx6 forces its cubic scalar

    G003=-32*k3v1/15+120

to vanish. All third and higher coefficients of both profiles, pressure
and magnetic field remain free. Seventeen equations in fourteen active
coordinates; both saturated ideals are unit in about0.04s. The other
cubic coefficients are exactly the binomial multiples for G3=G003*(y+z)^3.
Files: `r_cubic_g_probe.py`,
`runs/RcubicG_p{32003,65521}_L10_result.json` and their solver inputs/answers.

The bounded60s exact-Q saturated lift timed out, without basis or
certificate. No Q/R conclusion is inferred. `r_cubic_g_certificate.py`
is a concrete longer lift with independent rational Bezout verification.
Even a universal real cubic result would require the further analytic
step G=O(rho^5)=>G=0, or construction of a same-profile isodynamic comparison
field. Neither has been proved. The uniqueness theorem supplies no
existence theorem by itself; that gap is explicitly documented.

## Unresolved calculations and reproducible cluster handoff

| Model | Exact model size before target saturation | Actual local outcome |
|---|---|---|
| Basic B stage10, p32003 |28eq/28active,47680terms,degree7|Both target solves timed out90s|
| Basic B stage10, p65521 |Same counts|Both timed out30s|
| Generic zero-strain B stage10, p32003; (1,2,1,1,2,7,3)|25eq/25active,97221terms,degree11|Inputs exceed local direct1.9MB threshold; safely chunked, solver not launched|
| Generic R stage10/12, p32003|17eq/14active;45eq/20active|Completed nonunit bases; later exact-Q stage14 jet above|
| Generic cubic-G stage10, two primes|17eq/14active plus saturation|Completed unit bases, CLAIM only|
| Generic cubic-G stage10 over Q|Same exact rational ideal|60s lift timeout, no certificate|

B models impose strain throughx7 and use the complete final MHS
cokernel; every final-level coefficient is existentially free. Missing
last line derivatives weaken the finite model, never remove actual
zero-line-strain fields. Exact full-stage counterexamples use all visible
line derivatives and independent original-row verification instead.

[cluster/README.md](cluster/README.md) gives priority jobs: basic B at
both primes/two targets; the alpha parameter line and a full five-parameter
zero-strain chart at fixed C0=1; the cubic-G exact-Q lift and a parameter
extension of the weaker cubic target. Inputs are already prepared or
have clean-checkout generators. The orchestrator confirmed the B_p jobs
listed at the top after the final sync. Other requested jobs, including
the exact-Q cubic-G lift, have no confirmed launch in this lane's record.
The orchestrator controls MIT-cluster launches.

`cluster/generate.py`, `cluster/solve.py` smoke tests passed. Modular
coefficients are expanded and reduced before solver use. Input/output
hashes, exit codes and timeout status are retained; anonymous files and
chunks keep every artifact below2MB. `final_audit.py` checked97 input
manifests and three exact certificate records. Original-row and Bezout
verification remain separate from this packaging/hash audit.

## What remains open, and why this lane stops

The universal B_p statement at any stage>=9, X32's P_p, and the full
pressure dG-line classification remain undecided. The direct cubic-G
route needs a Q certificate/parameter analysis and an analytic propagation
or isodynamic-realization theorem. Finite extensions to stage14 do not
settle convergence, real formal existence or the compact-torus goal.

The useful local alternatives were tried: exact full line models,
constant-symbol reduction, rational low-jet specialization, small exact
Bezout certificates, bounded modular solves, and bounded Q lifts. Larger
unsolved elimination is packaged for the cluster; the remaining analytic
step is explicitly identified rather than assumed. No further promising
local computation under4GB is identified. All runs are closed and NOTES.md
contains the continuation state.
