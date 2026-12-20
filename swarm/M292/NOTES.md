STATUS 11:20 | now: testing z = 2 dTheta/d alpha (Sym formula) and the isomonodromic (Painleve III) flow of Theta | since last: read brief, X151, M185, X312 (jacobi, meeting, orbit, harmonic) | next: floquet.py, isomono.py, then Gamma_j against the web

# M292 notes

Start 10:41 EST, limit 14:41 EST (20 Dec 2026).

## Reading done
- X312 already has: the one-harmonic frame (harmonic.md), no algebraic first integral, the three-term recurrence
  (jacobi.md), no parallel lines for A > 1 (so q = 1 is excluded there, CLAIM), asymptotics of meetings at both ends
  of Gamma_0, Gamma_1 (meeting.md, orbit.md). Not to be redone.

## Ideas under test (grades to follow)
1. alpha is the spectral parameter of the Zakharov-Shabat system of the two-exponential potential; the pitch of the
   cell screw is 2 dTheta/d alpha (Sym formula). Meeting surface = critical set of the quasi-momentum in alpha.
2. In x = e^{i omega l} the frame system has two irregular singular points of rank one with zero formal monodromy:
   the Lax system of Painleve III (D6) at theta_0 = theta_infty = 0 (radial sinh-Gordon). Theta is then a first
   integral of that flow on (p, q, r)-space, and 2 cos Theta is a Stokes multiplier.
