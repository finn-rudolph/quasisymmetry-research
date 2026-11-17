# M32: why the strain vanishes where the axis crosses the symmetry line ((AX) parts (i), (ii-a) by structure)

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M32. Your cores are 6-9
(`swarm/sw run M32 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 6-9` and a `timeout`; msolve
never under `ulimit -v`, use an RSS watchdog like `swarm/M27/msrun.sh`). Memory: at most 2 GB per process (four lanes
share a 15 GB machine). Large computations go to the MIT cluster: a standalone job in `swarm/M32/cluster/` with a README
(commands from a clean checkout of branch swarm, expected answers, what each outcome means) and an ASK line on the
bulletin; the orchestrator submits it. The cluster is in maintenance until about 21:00 US Eastern on 17 Nov.

Parallel lanes in this round (read their bulletin lines; post at once anything that changes another lane's work):
M31 ((AX) exactly over Q, homotopy-continuation map of its components: the computational side of your statement),
M34 (Lemma F at a crossing with W = 0), M35 (the pressure line system and its Lemma F).

## Read

`reports/guide.tex` (the whole guide; Sections 5 and 6.5 "What the computations hide" are the background of your
question); `swarm/M27/theorem.md` and `result.md` in full; `swarm/M25/theorem.md` (the line system, Lemma 3,
Propositions 4, 5); `swarm/M26/stellarator_vacuum.tex` Sections on the axis and the symmetry line (normal form at a
point, the axis lemmas 17-21); `swarm/M21/result.md` (strain form, Lemma F of M21 is a different lemma); for the
near-axis direction: `refs/near_axis_quasisymmetry.tex` (by line ranges), `swarm/M23/result.md` and `theorem.md`
(explicit vacuum third-order near-axis system: a flow of seven numbers inside one hypersurface), `swarm/X28/result.md`,
`swarm/P2/near_axis2.md` (Sec. 1: cumulative balance +1, -1, -4, -8 at orders 2-5).

## The question

(AX) part (i): at an axis-type point of the symmetry line (a = 0: the crossing x0 of the magnetic axis with the line;
k = 1; parameters (h, g, s), g != 0), every real invariant stage-10 jet has s = 0. Part (ii-a): if s = 0 there, then
U(x0) = 0, i.e. the second derivative of the witness along the line vanishes. Both are verified only on samples (mod p,
one exact point), and the parametric computations exceed hundreds of GB. Nothing in the current argument explains WHY
they hold. Your job: find the reason, and turn it into a proof of (i) and (ii-a), or into a reduction of them to a much
smaller statement.

## Directions (the orchestrator's; take, refine or drop them)

1. **Near-axis translation (most concrete).** At x0 the symmetry line is a principal direction of the transverse
   Hessian of psi, and s is the off-diagonal entry of the transverse strain of u on the axis in that frame. In
   Garren-Boozer / Landreman-Sengupta variables the transverse strain of the Boozer symmetry vector N d/dtheta_B +
   M d/dphi_B on the axis is a FIRST-order near-axis quantity. (*) The orchestrator's quick, unchecked computation in a
   Frenet frame with X1 = (etabar/kappa) cos theta, Y1 = (kappa/etabar)(sin theta + sigma cos theta): the transverse
   linear part of d/dphi is [[-kappa'/kappa, -tau l'], [kappa^2 sigma'/etabar^2 + tau l', kappa'/kappa]], that of
   d/dtheta is [[sigma, -etabar^2/kappa^2], [kappa^2 (1 + sigma^2)/etabar^2, -sigma]]; at a stellarator-symmetric point
   (sigma = 0, kappa' = 0) the diagonal strain vanishes and the off-diagonal one is a combination of sigma'(0) and
   (kappa^2/etabar^2 - etabar^2/kappa^2), while the first-order Riccati equation for sigma links sigma'(0) to
   (iota - N), tau, kappa, etabar. If this is right, (AX)(i) says that the stage-10 jet at x0 forces ONE first-order
   near-axis relation at the symmetric point, and the vanishing of the transverse strain along the whole axis would
   force constant curvature and torsion. Check this (signs, normalisation, the exact relation between the line
   functions (a, h, k, g, s) at x0 and the near-axis data), then ask: which order of the LOCAL near-axis hierarchy
   (overdetermined from third order on; M23's explicit vacuum third-order flow) forces s(x0) = 0 at a symmetric point?
   Is there an analogue without stellarator symmetry ("the transverse strain of the witness vanishes on the axis")?
   That would be a statement about the general case. Near-axis expansions are formal: state precisely what a near-axis
   statement implies for jets at a point and vice versa.
2. **A hidden normal form / contracting action.** Lemma F's indicial factors are universal (no dependence on the axis
   parameters), and at (h, g) = (1, 6) the stage-10 ideal is exactly the linear ideal of the symmetric jets. Look for
   coordinates in which the symmetric family is a coordinate plane, and for a weighted homogeneity (a C*-action with
   positive weights on the non-symmetric coordinates) of the (AX) system: cheap test by linear algebra on exponent
   vectors of the generated polynomials. Such an action plus local isolation (an exact Jacobian rank) gives a global
   statement (every solution contracts to the fixed set). Check carefully whether parameters must scale too and what
   that does to the argument.
3. **Real versus complex.** Is part (i) true over C (M31 maps components by homotopy continuation; you can test complex
   slices mod p yourself)? If it fails over C, the proof must use positivity (sums of squares like 4h^2 + k^2, Bochner's
   identity, |S|^2 = 2 varsigma^2; guide Sec. 6.2, Example 6.4): identify the positivity.
4. **Lower stages.** At stage 9 the conditions do not decide (i). Describe the stage-9 solution set over an axis-type
   second jet (dimension, components, how the symmetric component sits in it) and which stage-10 conditions cut away
   the non-symmetric part. A conceptual description of that one step is the explanation asked for.

A partial result that explains (i) on an open set of parameters, or reduces (i) / (ii-a) to a statement with fewer
variables, is valuable; post it at once (M31 can make it exact). If (i) or (ii-a) is FALSE somewhere (a real jet with
s != 0 at an axis-type point), that is a first-order finding: verify it exactly, post it, push it to higher stages.

Whatever is decided only mod p is a CLAIM; a hand proof or an exact identity verified independently is needed for LEMMA.
Final: `swarm/M32/result.md` (each claim with its evidence level), `swarm/M32/theorem.md` (statements and proofs),
`swarm/M32/NOTES.md` (status line at top). Jets and formal near-axis expansions are not fields: say so where it matters.
