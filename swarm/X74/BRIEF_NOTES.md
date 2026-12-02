# X74 brief notes (brief writer, 2 Dec): no brief written

The lane as given is X72's Section 12 mechanism at a tokamak reference: Solov'ev with X25/X26, with the resonant
divisors n + m iota as the obstacle (`swarm/X72/REVIEW.md`, next step 1 and open question 3). I wrote no `BRIEF.md`.
- Analytic equilibria near Solov'ev c = 2 and near generic tokamaks are already done (X25, X26).
- For smooth equilibria, the first test shows that the obstacle the lane would aim at is not there at Solov'ev
  c = 2. Local rigidity holds at every sampled point, including the G = 0 midplane and the magnetic axis. The
  pressure analogue of X72 Section 12 therefore follows from X18 by compactness. That is a short write-up with a
  certificate, not a research lane.
- The lane fails the critic's test.

Alternatives are at the end.

**Closest earlier work.**
- X72 Sections 10, 12 and 13 (`swarm/X72/lane/result.md` l. 507-718, `REVIEW.md` verdicts 1-4).
  - In vacuum, the neighbourhood theorem is new because c grad(phi), the only symmetric vacuum reference on a solid
    torus, is degenerate: G = B.grad|B|^2 = 0 everywhere, so U is empty and X15's jets give nothing.
  - With pressure, X72 has results only near that same degenerate field. Estimate (23) does not close: it bounds the
    non-axisymmetric part by the full deviation.
- X18 Theorem 1 [795c032a] (`swarm/X18/theorem.md`, ACCEPTED). Any smooth or formal QS MHS germ whose stage-L jet is
  close to a regular symmetric jet is Euclidean-symmetric near that point. The criterion: the stage-L Jacobian has
  nullity 5L + 13, the dimension of the symmetric family N_L.
- X25 Theorem A [bc834f11] (`swarm/X25/theorem.md`, ACCEPTED), at Solov'ev c = 2:
  - every analytic QS equilibrium whose jet at (R, z) = (1, 1/2) is close to Solov'ev's is axisymmetric, given a
    compact regular pressure surface;
  - closeness of the B-jet through order L + 1 suffices;
  - this covers every analytic equilibrium that is C^10-close to Solov'ev c = 2 on a domain containing that point.
- X25 Theorem B: at this seed V(B) = Killing for every formal germ at every centre, so the linear problem is rigid
  pointwise. X25 Theorem G [fc7022a9]: global analytic modes are Killing for all c > 0.
- X26 [2abeef12] does the same for generic tokamak-like seeds, outside E113 = 0.
- C8's propagation lemma (`swarm/C8/LEMMA_propagation.md`, not refereed): local symmetry with a jet symmetry
  algebra of constant dimension gives one global symmetry, without analyticity.

**First test.** Exact rank mod p of X18's stage-L Jacobian of the full one-system at X25's Solov'ev c = 2 seed, at
points off X18's hypotheses (H). Scripts and outputs are in `brief/`. Each run took about a second, on cores 16-19,
under the ID ORCH, because `sw` refuses an ID without `BRIEF.md`.
- `rank_scan.py` (`rank_scan.txt`): ten points at L = 9, 10, 11, at primes 40009 and 40031.
  - Points: the regular control (1, 1/2); four points on the midplane z = 0, where G = 0; the magnetic axis (1, 0),
    where dp = 0; points near the axis and just off the midplane.
  - Result: the nullity is exactly 5L + 13 (58, 63, 68) at every point, the same as at X25's regular centre.
- `rank_sample.py` (`rank_sample.txt`): 60 random rational points with psi < 0.95, plus 4 points near the second
  branch of {G = 0}. All have rank 673 and nullity 58 (L = 9, p = 40009).
- These ranks are exact over Q at these points. Mod p the rank is a lower bound for the rank over Q, and X18's
  family supplies the matching upper bound, as in X25.
- Why nullity 5L + 13 gives rigidity even where (H) fails: the symmetric family N_L lies in the kernel, so its
  dimension is at most the nullity. Its fibre dimension over symmetric (L-2)-jets is upper semicontinuous in the
  base point, so its dimension is at least the generic 5L + 13. So N_L is a manifold of the kernel's dimension, and
  X18's implicit-function step applies. This is my argument; the write-up must check it.
- `solovev_iota.py` (`solovev_iota.txt`): q(s) = (sqrt 2/(8 pi)) int (1 + sqrt(s) sin t)^(-3/2) dt, which agrees with
  contour quadrature to 20 digits. iota falls monotonically from 4 sqrt 2 = 5.657 on the axis to 0.31 at psi = 0.95.
  G = -8z(...)/R^2 vanishes on the whole midplane, which cuts every flux torus.

What this shows:
1. **The resonant divisors are not the obstacle at this reference.** Local rigidity holds pointwise, both the linear
   one (X25 Theorem B) and the nonlinear one (X18 criterion, the test above). So no periodicity or shear argument is
   needed. The referee's first target, a linear estimate "on a shell without rational surfaces", has an empty domain
   here: iota is strictly monotone, so rational surfaces are dense in every shell.
2. **The smooth neighbourhood theorem at Solov'ev c = 2 reduces to one certificate.** If X18's criterion holds at
   every point of the compact region {psi <= psi_b < 1}:
   - by openness and compactness, the jet neighbourhood is uniform;
   - a smooth QS equilibrium C^(L+1)-close to Solov'ev on that region has zero normalized strain at every point;
   - the domain is connected, so one Killing field acts on the whole domain (the flux-normalized generator has zero
     strain everywhere; C8's lemma gives the same);
   - a compact pressure torus makes it a rotation (X25).

   What is missing is the criterion on the whole region, not on 74 points. A validated smallest-singular-value bound
   on a grid of the (R, z) region would give it. So would a structural reason.
3. **The topology is X18's, not X72's.** With pressure the boundary does not determine the field, so X72's
   flux-torus topology (only the boundary close) has no pressure analogue. The natural neighbourhood is C^k in
   (B, p, profiles), and that is what X18 gives.

**Critic's test** (`rounds/R14/critic.md`). Suppose the lane succeeds exactly as hoped: no smooth non-symmetric QS
equilibrium is C^k-close to Solov'ev c = 2, or to any generic tokamak.
- A counterexample can still live anywhere outside these neighbourhoods. Their size depends on the reference and is
  not quantified, so this is everywhere that practical QS designs live.
- For analytic equilibria nothing changes: X25/X26 already exclude these neighbourhoods.
- What we learn is that non-analytic, flat branches out of a tokamak do not exist. This is one item of Q9
  [06d4c149] ("non-analytic fields"). By the first test it is a corollary of X18 at Solov'ev c = 2.

**Likely failure point** (had it run as posed). It would probably not fail. It would spend its time building
Fourier estimates through the resonant surfaces. The pointwise jet argument makes those estimates unnecessary at
this reference, and they are hard: iota is strongly sheared, from 5.66 to 0. The lane would end with an unfinished
estimate for a statement that is nearly a corollary.

**Recommendation: do not launch X74 as posed.** If the user wants this slot (astra xhigh, cores 8-11, 4 h) on
pressure near symmetry, here are three options in my order of preference.
1. **The exceptional tokamaks (Q6 [f67de93b], X26's open item).**
   - Question: does any axisymmetric equilibrium with nested compact tori around a circular axis (I != 0, P' != 0)
     fail X18's criterion at every point and every stage? Equivalently, in one direction (X25 Theorem B): does any
     such equilibrium carry a local non-Killing V(B) germ?
   - These equilibria are the only places near a tokamak where a non-symmetric QS equilibrium could branch off.
     They are also the only references where periodicity and the divisors n + m iota would have real work to do.
   - Tools:
     - X25 Theorem D gives the angular mode equations for any GS data, at any complex frequency (X15 LM3).
     - X25 Theorem E: a mode extending to a circular axis is fixed by its axis value, has dimension at most 2, and
       appears only for |n| >= 2.
     - X25's degree-4 axis identity for Solov'ev, to be generalised to all axis data.
   - Critic's test. Success: no tokamak is exceptional. Then every analytic QS equilibrium near any tokamak is
     axisymmetric, the exceptional set of near-tokamak rigidity is closed, and a counterexample must lie at finite
     distance from every tokamak. Failure: an explicit exceptional tokamak, the first concrete place with pressure
     where a branch could start.
   - Risk: near-axis Taylor algebra, which the user likes less than geometry.
2. **The certificate and write-up of point 2 above** (not a lane: a 1-2 h task for an Opus agent or a referee).
   - The smooth theorem at Solov'ev c = 2: X18 at every point, compactness, connectedness.
   - A validated bound for the criterion on the whole region.
   - Refereeing C8's propagation lemma, the general tool that turns local rigidity into global rigidity for smooth
     fields.
   - This closes the "non-analytic fields" item of Q9 near Solov'ev c = 2. Critic's test: as for the lane as posed.
     Cheap, small.
3. **X72's own pressure question, near the degenerate reference** (X72 open question 4).
   - Question: is there a C^k-neighbourhood of (c grad(phi), Omega_0), in field, pressure and domain, free of
     non-symmetric QS equilibria?
   - Here X18 gives nothing (U is empty at c grad(phi), and the X25/X26 neighbourhoods shrink to nothing as the
     poloidal field goes to 0). X72's interpolation closing is the only tool. The divisors n + m iota with
     iota -> 0 are the real obstacle: resonances at m ~ n/iota.
   - It fits the lane's framing. It fails the critic's test in the same way as the lane as posed: it is a
     neighbourhood result, and a counterexample can live at finite iota.

What the brief changed against the problem as given: nothing, because no brief was written. The first test moved
the question from resonant surfaces, which are not an obstacle at Solov'ev c = 2, to the exceptional tokamaks and a
certificate.
