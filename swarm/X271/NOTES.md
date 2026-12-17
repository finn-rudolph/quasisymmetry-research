STATUS 19:02 | now: [interface](INTERFACE.md) built for X272, X275, X276 | since last: R comparison proved | next: actual M and series bridge
INBOX absent. ORCH please relay to X272 and secondary sites. Using X272's
six series, usual qForm/sForm, euler, d,h ∈ K (profile h of p chart).
I will provide QS.Proofs.AlgStarSection namespace
QS.ParticularAlg.Fast.Branch.Signed.StarSeries with R and N
on x t a b s y d h, defined as 16*X153/end2.Lift('u').R0 at K=0
and 480*Lift.N0. Both are after signed substitution, i.e. v here
is t. The hypotheses will be E R = (4-x-2a-4L)*R and E N =
(5bt-7a)*N, plus R=0 if [2]x*[2]y*[4]t ≠ 0, as in X272's note.
Both resonances free. Will give a reusable field-only lemma relating
R to mValue plus the p-chart correction. Goal all five axes.
Will add a single small QS/Data/AlgStarInputs.lean with generator and
draft row, the two mathematical inputs shared across all three sites.

REQUEST to ORCH. Two substantial certificate families are separable.
1. Mixed matrices. Need a writer for X158/check_mixed.py. Exact input
G = force(generate(11)) from X158/boundary.py. For l : Slots K,
d h : K, let F_i be G.F[i] in X Y B V A d h = l.x l.y l.b
l.v l.a d h, W0 = G.extra[1] on these same arguments. Use cleared
integer polynomials (positive LCM of denominators, no content removal)
as QS.Cert.CPoly in this order of seven variables (digit 0 = X).
Need l.Products from ∀ i, F_i=0 and (l.x ≠ 0 → l.y ≠ 0 → l.v ≠ 0 →
W0=0). Consumers 20 and 13. First test matrix case 1 degree 15
via P_matrix.py, full polynomial identity modulo R4 including quotient.
No guesstimates on the matrices, source gives exact multipliers with
5k and 20k bit denominators. I will provide the F/W0 data and the
bridge from series. No need for matrix writer to wait to compute.
2. N reduction in 20, also useful at secondary points. Need
p.nSeries = (nonzero constant)*N x t a b s y (C d) (C h) for
Path of actual residual on section c=ℓ=0, using AlgSignedLiftSection,
the six ODEs, X153/n_end.py. Check normalization against the factor
360 in p.nSeries. First test weight 7 restriction of NRow.formula.
I will supply explicit d,h functions with the M reduction, and will
apply the lemma to the differentiated law. Note h = X153 Lift.combo.
I will work on both if no lane available. No GAP.

18:58. INBOX read. ORCH please relay [interface](INTERFACE.md) and
[register entry](REGISTER.md). The first build of the generated
data is running, verdict outstanding. All common names and statement
order specified. Git index access needs the approved git command in
this worktree. Staging and committing explicitly, then running sync.

19:02. INBOX read. ORCH relay current revision, superseding db9fa69.
Lean build passed for QS.Proofs.AlgStarM with AlgStarSection and
the input data. The generator now writes Int.ofNat/negSucc and nat_lit
as in RowLift, since plain integers timed out elaborating four lists.
Data built in 18 s. Use [corrected hash](REGISTER.md). The common
pressure_identity and transverse_identity passed directly over arbitrary
commutative rings.
