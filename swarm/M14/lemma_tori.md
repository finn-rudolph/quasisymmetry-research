# M14 Lemma F (frame symmetries on nested tori)

**Setting.** B is a strong-QS field (div B = 0, [u, B] = 0, S_u B = 0, u.grad|B| = 0, div u = 0) on a region Omega
foliated by nested flux tori T_psi (u.grad psi = B.grad psi = 0, grad psi != 0), with irrational field lines on a
dense set of tori.  n = B/|B|, alpha = n^flat, mu the Euclidean volume.  A *frame symmetry* of n is a vector field xi
on Omega with L_xi n = 0, L_xi alpha = 0, L_xi mu = 0 (the symmetry algebra of the metric-free structure (n, alpha, mu);
u is one, every Killing field preserving n is one).

Omega is a solid torus foliated by nested tori around a closed axis (so that "enclosed volume" makes sense; on a shell
the flow could shift the tori by a constant volume), and frame symmetries are vector fields defined on all of Omega.

**Lemma F.** Assume, on every torus, div n is not identically zero and c = u.n is not identically zero.  Then every
frame symmetry of n on Omega is a constant multiple of u.  In particular n has no Killing symmetry unless u is
Killing, the frame symmetry algebra is 1-dimensional, and where the frame (n, nu, [n, nu]) is non-degenerate the
metric-free invariants have rank exactly 2.

**Proof.** Let Phi_e be the flow of xi.
1. Phi_e maps n-lines to n-lines (L_xi n = 0) and preserves volume (div xi = 0).  If T is an irrational torus and gamma
   a line on it, gamma is dense in T, so Phi_e(T) = closure(Phi_e(gamma)).  The line Phi_e(gamma) lies in one flux
   torus T', hence Phi_e(T) is a compact surface without boundary contained in the connected surface T': Phi_e(T) = T'.
2. Phi_e maps the solid torus bounded by T onto the one bounded by T' (continuity in e) and preserves volume, so T and
   T' enclose equal volumes; nested tori with equal enclosed volume coincide: T' = T.  By density and continuity every
   torus is xi-invariant, i.e. xi is tangent to the foliation.
3. On each torus u and n are tangent and independent (B x u = grad psi != 0 up to normalisation), so xi = a u + b n.
   L_xi n = 0 and [u, n] = 0 give 0 = [a u + b n, n] = -n(a) u - n(b) n, so n(a) = n(b) = 0: a, b are constant along the
   lines, hence on irrational tori, hence (continuity) a = a(psi), b = b(psi).
4. div xi = a div u + u(a) + b div n + n(b) = b(psi) div n.  Since div n is not identically zero on any torus, b = 0.
5. L_xi alpha = a L_u alpha + alpha(u) da = c a'(psi) d psi.  Since c is not identically zero on any torus, a' = 0.  QED

**Scope.** A Killing field is an element of e(3), so for analytic n a Killing field preserving n on some open set
preserves it on all of Omega and is a frame symmetry in the sense above: in class (b) (analytic, nested tori) n has NO
Killing symmetry, not even locally, unless u itself is Killing.  A local NON-Killing second frame symmetry (local
symmetry algebra 2-dim, rank-1 invariants) may have monodromy around the tori and is not excluded by Lemma F.

**Consequences for M14.**
- The translation-invariant counterexamples to Conjecture T (counterexample.md) have the Killing frame symmetry d_z;
  by Lemma F nothing of this kind (nor its rotation/screw analogues) occurs in class (b), even locally (analytic case).
- The statement that class (b) needs (twisted case) is therefore (up to local non-Killing second symmetries) the
  rank-2 one:
  **T''**: tau, kappa, div n != 0, frame (n, nu, [n, nu]) non-degenerate, frame symmetry algebra = R u
  (invariants of rank 2)  ==>  u Killing.  (Local statement; force balance not used.)
