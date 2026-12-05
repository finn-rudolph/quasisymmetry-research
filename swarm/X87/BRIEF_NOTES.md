# X87 brief notes

- **Closest earlier work.**
  - X85 and its referee: the level-5 matrix, orbit ranks and rational recovery with pressure (ACCEPTED). The
    referee's exporter is independent from E1-E5 but works on constant curvature only; its variation script covers
    variable curvature (`swarm/X85/REVIEW.md`, verdicts 2-4; `swarm/X85/review/`).
  - M23 Sec. 8 and X31: level 6 (their "fifth order") on two classes only. M23's zero-quadrupole class fails for every
    A > 1, nu, I2 (X31's Theorem F, rational Bezout identity). X31's one physical level-5 point fails through the
    profile-free coefficient C54[kappa^4] ~ 8.5e-5 ([1c5c866f]). Both rest on M23's EngineP/EngineG05 lineage, plus
    X31's direct E2 audit.
  - In vacuum, level 6 is X78's (Phi_6 [051b4d93] on the rows [195cd454]).
- **What is new.** A level-6 exporter with pressure outside M23's engine family, and the level-6 matrix and orbit
  ranks for general variable curvature. Nothing at level 6 with pressure exists beyond the two classes (graph, R16
  reviews and results; M141 did not build level 6).
- **First test:** none, by the user's choice.
- **Likely failure point.**
  - The exporter's step from constant to varying curvature, and the matching of normalizations and gauge before rows
    can be compared. X31 fixed c03 = c21 = e31 = e13 = 0 by a flux-angle gauge.
  - Size is not the risk: M23's class engine and the variation method both fit easily.
  - The rank: at level 5, j4's column is zero and the orbit rank is 6 of 7. At level 6, M23's class engine has 82
    equations in 8 new constants (B5, j4, I6) of rank 7 on its class (M23 `theorem.md` Sec. 8). A zero column, or a
    rank drop on moving orbits, would confine the recovery to a stratum.
  - Item 3 is a multi-lane programme; in 4 h, expect at most its start.
- **Recommendation: launch.** It is pure infrastructure: by itself it excludes nothing, and the place where a
  counterexample can live stays the same (level-6 orbits with varying curvature). It turns that place into explicit
  conditions, and every pressure rigidity statement for germs must run at level 6, since (R5_p) is false. Changes to
  the problem as given:
  - The exporter must import nothing from M23's or X31's code, or the validation is circular.
  - A Killing germ is added as a positive control.
  - The pole table gets a control: the known level-5 algebraic orbits must survive level 5 and die at level 6.
  - "Which new constants enter" is made part of the answer. The review lists p_psi's q^2 coefficient, while M23's
    engine and X31's Theorem F do not use it. I expect it to enter only G6 (the theta-mean of E5 at degree 4) and
    not the level-6 rows, but if it did, X31's "all scalar profile freedoms included" would need a second look.
