STATUS 15:13 | now: deciding the first-order two-circle lemma (rapid-spin chart) by proof or by a repaired search, then writing result.md as outcome (3) of the brief | since last: derived the Boozer structure on closed-line constant-pressure tori (Prop A), two-torus rigidity for resonant pairs in the harmonic-morphism class (Thm B), index lemma, two-circle formulation at the rapid-spin seed; three numerical searches so far inconclusive; read INBOX (X167 accepted: filled QA interval, not two isolated tori) | next: result.md with proofs, final sync before 17:45

# M183 notes

Problem: Question 2.b, two distinct angular-QS flux tori in one smooth nonsymmetric MHS field. My angle: closed-line
constant-pressure (force-free and vacuum) fields in the line-time chart, where the Boozer angles of a torus are explicit
and the choice of filling is free; within it (i) the harmonic-morphism (Baird-Wood) vacuum class, where 1/|B|^2 is a
quadratic polynomial in the label of a line along a level curve, and (ii) the first-order problem at the rapid-spin seed
of X144, which becomes a question about harmonic functions with constant modulus on two concentric circles.

## Log
- 13:59 start. Read rules/LANE.md, COMMON.md, BRIEF.md, first_test.md, BRIEF_NOTES.md, OPEN_QUESTIONS.md.
- 14:00-14:20 read X140 REVIEW (verdicts 13-14), M180 REVIEW, X142 REVIEW, X144 transverse.md s1, X141 proof, X148 REVIEW,
  C7 notes on the harmonic-morphism class, facts c88d7cfc fed719ab 91e264cc caa0259d 3c2a0e8c 5a3f3149.
- 14:20-14:50 derivations by hand (below). 14:34 first search script (timed out). 14:51 second script. 15:03 third script.
- 15:11 INBOX read: X167 (filled QA interval with shear, flat loss of symmetry outside) accepted by its referee. It gives a
  same-helicity pair inside an interval of QS tori; two isolated tori, in particular vacuum, stay open. Not assumed here.

## Results so far (evidence level; where written)
All derivations are by hand in this session and are to be written with proofs in result.md. None is independently checked.

1. Boozer structure of a torus in a one-turn closed-line constant-pressure field (CLAIM, proof in result.md s1).
   Chart (y,tau) on D x S^1, B = F d_tau, B^flat = d tau + beta, i_B vol = omega, d beta = lambda omega, T0 = 2 pi (G + iota I).
   For a closed curve C in D with section gauge tau=0: phi_B = 2 pi (tau + f)/T0, f' = beta_sigma - I alpha',
   theta_B = iota phi_B + alpha, alpha' = spacing density / psi'.  S_C = pi^{-1}(C) is angular QS with helicity (M,N) iff
   - R-type (M iota = N): F constant on each line over C, not constant along C; no condition on the spacing;
   - T-type (nu = M iota - N != 0): F(sigma,tau) = b(tau + k(sigma)), k' = beta_sigma + ((M G + N I)/nu) alpha',
     winding of k around C equal to M T0/nu, and alpha' > 0 (sign condition).  Vacuum, M = 0: k' = beta_sigma.
   The spacing alpha' is free (any positive density is realised by a smooth filling), so any finite nested family of
   candidate curves is selected at once.  This extends X140's selection statement to force-free closed-line fields and
   makes 2.b in this class a statement about F on line space only.
2. Harmonic-morphism (Baird-Wood) vacuum class (CLAIM, result.md s3).  With w = c + i tau = f(zeta), round metric m|dw|^2,
   twist b = Im q: lines close iff the tau-average of b on level curves of c is independent of c; and
       1/F = m(c,tau) [ (sigma + A(c,tau))^2 + b(c,tau)^2 ],   d_tau A = - d_c b.
   Theorem B: two nested R-type tori in such a field (field defined on a neighbourhood of the closed outer solid torus)
   force B.grad|B| = 0 on an open set, hence everywhere, hence azimuthal symmetry by fact edee85c6.  Covers version (I)
   and (C) for resonant pairs only.  Mixed R-T and T-T pairs in the class: not concluded.
3. Index lemma (CLAIM, result.md s2): inside a T-type candidate of phase winding M the n-th time-Fourier coefficient of F
   on line space has winding n M on C, so zeros of total index n M inside.  Reflection-closed fields (profiles even in tau)
   have no T-type candidates with M != 0.
4. Count: for T-T pairs the first-order problem at a seed with F0 = F0(tau) is formally balanced (the two spacing phases are
   free functions), but the linearised map is smoothing; overdetermination starts with the forced k=2 time harmonic at
   second order (X142's obstruction has the same origin).  heuristic.
5. Rapid-spin seed (X144 chart), first order, k=1 time harmonic: the trace at radius rho is a complex harmonic function
   Fh = P(z) + conj(N(z)), z = rho e^{is}, P, N holomorphic on the closed disk, N(0)=0, P'(0) = sigma != 0 (bending).
   T-type first-order QS at radius rho <=> |Fh| constant on |z| = rho.  Two tori <=> constant modulus on two circles.
   proved by hand (to be written): finite Fourier support => monomial; Fh holomorphic or antiholomorphic => monomial;
   monomials are infinitesimally rigid; on an annulus (no axis) a z + b/conj(z) is a solution, so regularity at the axis
   is essential; the X144 QH waveform P = z, N = c z/(1 + a z^2) has constant modulus on exactly one circle.
   Rational reduction (CLAIM): zeros al_i (a of them), poles be_j (e of them) of A = Fh|_{|z|=1} in the disk;
   second circle <=> k = r^(a-e) and Lam(al_i) = 1, Lam(be_j) = r^(-2(a-e)).  Winding a-e >= 1 on the outer circle is
   necessary (k<1): a QH-type outer waveform (winding -1) has no second QS circle in this class.
   OPEN: whether non-monomial solutions exist at all (the "two-circle lemma").

## Numerical runs (all float64, exploration only)
- checks/two_circle.py 0.6 : stopped by the 900 s limit, no output.  UNFINISHED, not a result.  Badly posed (numerical
  Jacobian, too many starts).  Dead end; file kept only as a record.
- checks/two_circle_rational.py 300 : finished.  X144 waveform a=1/5: relative spread of |Fh| 2.1e-15 at rho=1, 0.152 at
  rho=0.8, 0.311 at rho=0.5 (constant modulus on the design circle only: agrees with the hand computation).
  Search over (a,e) in {(1,0),(2,0),(2,1),(3,1),(3,2),(4,1),(4,2),(4,3),(5,2),(5,3)}: no admissible minimiser in any case
  except (2,0), where the "root" has al = +-0.0056 and r = 0.98 with direct spread 4.9e-06: a near-monomial z^2 with
  merging zeros, not a solution.  INCONCLUSIVE: the bounded least-squares runs end at the box boundary or at degenerate
  configurations, so "no root" says nothing.
- checks/two_circle_pole_inf.py 200 : finished.  Monomial z^2 spread 1.1e-15 (sanity).  Cases (d,a',e) with a pole of P at
  infinity: no admissible minimiser except (2,4,3) with residual 1.3e-02 (not a root).  INCONCLUSIVE for the same reason.

## Dead ends (with reason)
- Discrete symmetry mapping one torus to a nested one: Euclidean isometries, homotheties (not symmetries of MHS with fixed
  nested family) and Moebius maps cannot do it.
- Congruent-sections ansatz in the line-time chart: forces a one-parameter subgroup, i.e. symmetry.
- Homogeneous degree-0 potentials (h = 0 Baird-Wood fields): no candidates.
- Maximum-principle or sign arguments on line space: cannot work, X142's first-order two-trace solutions exist.
- Weak QS at constant pressure with closed lines (would give QS tori by choice of filling): costs a function of three
  variables, far more overdetermined.
- Planar-poloidal class with axisymmetric total pressure: an axisymmetric leaf would be QA automatically, but unique
  continuation is expected to force symmetry (heuristic, not pursued).
- Perturbation near grad(phi) inside the Baird-Wood class: first-order R-type forces trivial data.
- Kerr congruence (h = i a zeta) with azimuthal potential about a perpendicular axis: closed lines,
  1/F = sin^2(al)[sigma^2 + a^2 sin^2(al) + 2 a sigma sin(al) cos(al) cos(tau) - a^2 sin^4(al) cos^2(tau)]; no candidates.
- Truncated-Fourier Levenberg-Marquardt for the two-circle problem: timed out.

## Next
- Decide the two-circle lemma (proof via algebraicity / reflection, or a well-posed search).
- Write result.md.  Final sync.
