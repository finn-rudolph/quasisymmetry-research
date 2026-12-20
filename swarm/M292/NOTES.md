STATUS 11:35 | now: result.md and structure.md written; checking them, then optional extras | since last: full-data checks (216 meetings: Sturm bound, sheet index), independent Frenet check, connection formula at actual meetings | next: read-through of both documents, literature match for the connection formula if time

# M292 notes

Start 10:41 EST, limit 14:41 EST (20 Dec 2026). INBOX: none so far (checked 11:35).

## Where things are
- [structure.md](structure.md): the statements and proofs (Theorems 1-7, Proposition 3', section 6 numerical).
- [result.md](result.md): summary, evidence table, what failed, proposed graph additions, next steps.
- Scripts and transcripts: listed in result.md section 7. lib.py = frame; p3.py = Painleve III orbits, Jacobi field.

## Reading done
- X312 already has: the one-harmonic frame (harmonic.md), no algebraic first integral, the three-term recurrence
  (jacobi.md), no parallel lines for A > 1 (so q = 1 is excluded there, CLAIM), asymptotics of meetings at both ends
  of Gamma_0, Gamma_1 (meeting.md, orbit.md). Not redone. The brief's observation 2 is X312's frame.

## Notation
phi = omega (l - l0); a = e^{rho/2}/omega, b = e^{-rho/2}/omega (A = cosh rho); p = (a+b)/2, q = (a-b)/2; r = alpha/omega.
Frame (E1, E2, T): B' = B hat(c), c = (b sin phi, a cos phi, r). Cell = phi -> phi + pi. Theta = meeting angle,
pitch z = cell translation along the screw axis, in phi-units (divide by omega for length).
x = sqrt(a^2-b^2), s = log x, U = log(p/q).

## Results (all internally checked only; details and files in result.md)
1. z = 2 dTheta/dr (Sym formula).
2. V = (1-r)p d_p + (1+r)q d_q + (p^2-q^2) d_r kills Theta; U_xx + U_x/x + sinh U = 0, r = -x U_x/2 (Painleve III D6,
   theta_0 = theta_inf = 0).
3. Theta = (pi/2)(1 + r0), r0 = backward limit of r on the orbit; |r0| < 1, so q = 1 is impossible.
4. z = pi J, J'' + J'/x + cosh(U) J = 0, J(0) = 1. Meetings = zeros of J; infinitely many per orbit; x_m <= j_{0,m}.
5. Closed curves of the family <-> (p/q, c0, m).
6. At a meeting dTheta = (pi/4) J_s (dU + 2 r ds): contact structure; web curves Legendrian = 1-jets of envelopes.
7. Connection formula sin Theta = cosh(c0'/2) exp(-pi c^2/16) (guessed, numerical).
8. QS surfaces F, D0, D1, F_s are not V-invariant (exact). Gamma_j transversal to everything tested.
9. Closure on Gamma_j <=> failure of (U): a real point of Gamma_j with J = 0 and r0 rational. Unstable under
   perturbation, so only exact arithmetic could decide it. Not decided.

## Dead ends
- Deciding closure for q >= 2: no structural handle. q = 2 has no coexistence obstruction (one real condition).
- Invariance / Legendrian / stationarity of Gamma_j: all fail (exact or numerical).
- p3.py with a start at x0 = 1e-6 gave wrong r0, c0, J for |r0| > 0.9; fixed by x0 = 1e-40 (S0 in p3.py).
- The chart (rho, omega, r) is left at finite s where U crosses 0; use (p, q, r).

## Next steps if continued
See result.md section 6.
