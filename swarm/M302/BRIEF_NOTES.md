# M302 brief notes

**Closest earlier work.**
- X167 ([5a842a33](../../knowledge/graph/5a842a33.md), ACCEPTED) gives a smooth filled field with no global symmetry
  that is exactly QA on a sheared pressure interval.
  - It is not closed form. Existence comes from an implicit function theorem with analytic strip estimates. The
    filling tunes a notched-polygon shape and three pressure jets to a simple zero. The scripts check only algebra
    and test data.
  - It answers the question only in the weak sense: the field is rotational on the whole shell, and the QS tori are
    tori of revolution.
  - By 22ddbfcd, ff24018c and f78b2eda, no departure inside the shell is possible. So property 3 in the strong sense
    is out of reach of its mechanism.
- M281 (running): pressure shells. First variations about axisymmetric shells are rigid wherever there is shear
  (slab proved; Solov'ev 2-jet kernel trivial, numerical).
- M180 smooth.md §3 (CLAIM) singles out the one open site: a smooth force-free band of closed lines that is
  transversely QS, with $\lambda$ varying along the tori.
- M295 (running): single torus, closed form. Its hand CLAIM is that one line-time harmonic forces symmetry in
  $\mathcal K$.
- M289 and M290 do not overlap.

**What is new.** No closed-form QS shell exists, in any sense. Nor does any nonsymmetric QS shell, in any regularity.
The brief makes the target the strong sense on the shell itself (M281's (U2)), and says where non-analyticity is
forced:
- it must separate the band from every elliptic closed line (M180 §3, (1); da88e81d);
- the band itself may be analytic;
- "necessarily non-analytic" is proved for the filled field and open for a standalone collar (5c4e1065, 2f603818).

It also adds two remarks, for the lane to check:
- On a band, M183's free selection of the spacing angle is lost, so (1.1) becomes a condition on the field.
- A congruent-line ansatz makes QS on every torus automatic: $F$ depends on $(s,\tau)$ only.

**First test.** I checked the $\beta_\sigma$ condition of $\mathcal K$ for congruent circle lines with sympy
([brief/circle_kernel.py](brief/circle_kernel.py), output in [brief/circle_kernel.txt](brief/circle_kernel.txt),
PASS).
- The normal translation and the two tilt rates drop out, and stay free functions of $\sigma$.
- The speed law is forced to $\theta_\tau=d_3-c_1\sin\theta+c_2\cos\theta$.
- The in-plane body translation and the spin are forced to be constant.

So the ansatz is not killed at the first condition. It keeps freedom that could break rotation: the tori need not be
of revolution, and $|K|$ may vary along $K$. I did not impose the $\beta_s$ identity, the volume identity, the
Maurer–Cartan compatibility, $\sigma$-closure, (1.1), or $h\ne0$. That is the lane's first hour. It is a finite
exact computation.

**Likely failure point.** The $\beta_s$ and volume identities, together with Maurer–Cartan compatibility in
$(s,\sigma)$:
- they could force $(w_3,\Omega_1,\Omega_2)$ to be constant, which gives a screw, so a rotation by closure;
- or they could force $\lambda$ to be constant on the curves ($h=0$);
- or they could force $K(|K|^2)=0$, which 6628b8e7 then turns into a Killing field.

The heuristic count is against any shell (item 5 of the brief). The ansatz beats the count only if the congruence
structure absorbs it, and nothing guarantees that. For (A1), gluing the band to a non-QS core with flat contact is a
second, independent obstacle.

**Recommendation.** Launch. The strong target is exactly M180 Problem S at its only open site, so a positive result
is a major one. A negative result in the congruent-line class is a clean, citable exclusion at that site. Either
outcome fits in 4 h, because the conditions are finitely many and exact.

The lane is outside R25's aim; the user approved lanes beyond the aim until 13:00. Against the problem as given, I
changed four things:
1. The strong sense is applied on the shell, not globally. Globally it is already X167, apart from closed form.
2. The standalone collar (A0) is the first deliverable and the filling (A1) the second, because the filling adds a
   separate gluing problem.
3. Pressure shells are left to M281.
4. The setup is Opus 5.5 at max effort, the user's change.
