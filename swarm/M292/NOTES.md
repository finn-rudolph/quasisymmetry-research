STATUS 11:25 | now: writing structure.md (done) and result.md; 30-digit check of the exponent formula | since last: Jacobi-field pitch, classification of closed conics, contact/envelope structure, connection formula (numerical), exact non-invariance of the QS surfaces | next: result.md, literature pointer for the connection formula

# M292 notes

Start 10:41 EST, limit 14:41 EST (20 Dec 2026). INBOX: none so far.

## Reading done
- X312 already has: the one-harmonic frame (harmonic.md), no algebraic first integral, the three-term recurrence
  (jacobi.md), no parallel lines for A > 1 (so q = 1 is excluded there, CLAIM), asymptotics of meetings at both ends
  of Gamma_0, Gamma_1 (meeting.md, orbit.md). Not to be redone.

## Notation
phi = omega (l - l0); a = e^{rho/2}/omega, b = e^{-rho/2}/omega (A = cosh rho); p = (a+b)/2, q = (a-b)/2; r = alpha/omega.
Frame (E1, E2, T): B' = B hat(c), c = (b sin phi, a cos phi, r). Cell = phi -> phi + pi. Theta = meeting angle,
pitch = cell translation along the screw axis, in phi-units (divide by omega for length).

## Results so far (all internally checked only)
1. Sym formula: pitch = 2 dTheta/dr. Proof by hand (5 lines); numerical to 1e-25 at 3 points: sym.py -> output in
   the run log (re-run takes 3 min); values pasted in result.md.
2. Isomonodromic flow: V = d/dr + (1/b - r/a) d/da + (1/a - r/b) d/db kills Theta. Exact (sympy linsolve of the
   zero-curvature equations, one-dimensional solution space) + float check 1e-13: isomono.py.
   In s = log x, x = sqrt(a^2-b^2): autonomous quadratic system  p' = (1-r)p, q' = (1+r)q, r' = p^2-q^2
   (a' = a - rb, b' = b - ra, r' = ab). With U = log(p/q): U_xx + U_x/x + sinh U = 0, r = -x U_x/2 (Painleve III, D6,
   theta_0 = theta_inf = 0; radial sinh-Gordon with the oscillating sign).
3. Theta = (pi/2)(1 + r0), r0 = lim r as x -> 0 along the orbit (backward limit point (0,0,r0) of the quadratic
   system). Float check to 1e-14 at 16 points: exponent.py.
4. pitch = pi J, J = dU/dc0 at fixed r0: the solution of J'' + J'/x + cosh(U) J = 0 with J(0) = 1. Meetings on an
   orbit = zeros of J (conjugate points). Float check to 1e-11 (16 points): jfield.py.
5. meetings.py -> meetings.txt: recorded meetings of Gamma_0, Gamma_1, Gamma_3 in (x, U, r0, c0, m), m = sheet index
   = number of zeros of J up to the point. Along each branch m increases by one from meeting to meeting.
   Known defect: for |r0| > 0.9 my r0, c0 from the backward integration are inaccurate (slow convergence
   x^{2-2|r0|}); Theta from the frame (lib.cell) is the reliable value there.

## Dead ends / not pursued
- No algebraic invariant found or expected: by irreducibility of Painleve III no leaf {Theta = const} is algebraic.
