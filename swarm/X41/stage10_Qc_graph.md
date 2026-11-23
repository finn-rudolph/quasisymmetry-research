Last updated 2026-11-23 01:02 by X41 (Codex), structural assistant

# The remaining Qc background is a double graph

Evidence: exact polynomial identities, with bounded quotient shards, and the
hand argument below. This new graph computation has not yet had an independent
arithmetic replay. It does not exclude noncandidate stage10 points on Qc.

Use the original guard and notation of `stage10_T_finiteness.md`, with
q=2r-3z+6, T=16q*A+tc. Work generically on the irreducible degree19 curve
Qc(r,z)=0 over Q(r), with q nonzero. The polynomial Qc in the stage10 R/S
resultant equals the one in `runs/scaled_offset_T_Qcurve.json.gz` up to the
nonzero rational scalar recorded by the new certificate. The existing Qc
proof retains its primitive z-content and full-degree irreducible r=6 slice.

Let C,D be the explicit parameter polynomials in that earlier graph artifact,
and put

    B0 = -D/(C*q^2).

Its earlier coordinate beta was q^2*B. The polynomial C has z-degree16,
Qc has z-degree19, and the recorded gcd(C,Qc)=1 makes C nonzero in the
function field. The source q factor is likewise nonzero there.

`stage10_Qc_graph.py` checks exact homogeneous substitutions in Q[r,z]:

    R(B0)=dR/dB(B0)=S(B0)=dS/dB(B0)=0 modulo Qc,
    J(B0)=L0(B0)=0 modulo Qc.

For each identity it retains the original B coefficients, the clearing power
of C*q^2, and the exact Qc quotient in bounded polynomial shards. The first
derivatives of J and L0 have nonzero remainders. No numerical zero test is
used. The successful computation took18.59s with74MB peak child RSS. A prior
version completed its first arithmetic operation but failed the combined
output-size assertion; its log is retained and is not used as evidence.

The manifest is `runs/stage10_Qc_graph.json.gz`, the resource record is
`runs/stage10_Qc_graph_run.json`, and all exact quotient/remainder shards are
named by the manifest. Existing source dependencies are the stage10 parameter
substitution/resultant artifacts and the earlier Qc graph artifact.

Here is why the formulas describe every generic necessary background, rather
than just one selected sheet. Set O=Z[r] localized at(65521,r-6), and let
K=Q(r), Kc=K[z]/(Qc). The Qc leading coefficient is a unit of O and the
closed Qc polynomial is irreducible of degree19. The R and S B-leading
coefficients of their genuine generic degrees are units on the entire closed
Qc algebra, as explicitly recorded in
`runs/stage10_T_curve_RS_n320_r6.json.gz`. Finite-module Nakayama lifts one
of these units, so O[z,B]/(Qc,R,S) is finite over O. Its entire closed fibre
has B-gcd equal to the square of a linear polynomial, hence dimension38 over
F65521. Nakayama gives a surjection O^38 onto this finite module and therefore
generic K-dimension at most38.

The exact four graph identities give a surjection of its generic algebra onto
Kc[epsilon]/(epsilon^2), by B -> B0+epsilon. That target has K-dimension38.
The surjection is consequently an isomorphism. Thus the generic R/S necessary
background algebra is exactly the doubled graph, with no additional generic
background point.

For J=L0=0 the first Euclidean trace in
`runs/stage10_T_curve_JL_n320_r6.json.gz` already gives a linear B-gcd before
adding L1 and L9. Its genuine B-leading coefficients are units on the closed
Qc algebra. The identical finite-module argument gives generic dimension at
most19, while the two exact graph identities give a quotient isomorphic to
Kc. Hence the generic (Qc,J,L0) algebra is precisely the reduced graph.
The full JL branch also imposes L1=L9=0, so every point of that branch lies
on this same graph. The new computation does not assert that those two extra
equations vanish on the whole graph.

The source q-unit is explicitly retained in both closed background manifests,
so the reconstructed A=-tc/(16q) is regular in these finite models. This
argument concerns the generic r-fibre. Zeros of the finitely many parameter
denominators and the q=0 cubic remain separate exceptional cases.

The full offset equations remain open. At the checked closed degree19 fibre
the six linear consequences have rank one, leaving two offset variables, and
the full affine source ideal is unit. Its original-degree homogenization
still has an infinity point, so that modular affine unit is not a Q exclusion.
An exact generic rank-one matrix proof has not been completed here; all source
rows must be retained after any elimination of a single nonzero linear pivot.
The proposed QQ(r) full-source RS/JL jobs in `cluster/README.md` do so.

Work stopped at the orchestrator's wrap-up request before any further Qc or E
computation. Next useful steps are an independent replay of these graph
identities, exact matrix/source simplification on the graph, and the separately
unresolved E1099 branch.
