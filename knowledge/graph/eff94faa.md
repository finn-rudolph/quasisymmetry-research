+++
id = "eff94faa"
title = "Pressure, level 6, real profiles: no bounded curvature pole on an algebraic lower orbit (X87)"
kind = "side result"
group = "Near-axis pressure"
tags = ["near-axis", "pressure", "MHS", "cert"]
status = "proved"
updated = "2026-12-05 21:46 by the record's referee of round 16 (Claude Opus 5.5)"
statement = """
In X28's hierarchy with pressure and current ([[5b666e97|Near-axis hierarchy about closed axes; vacuum third order a
7-number flow (X28, M23)]]; Theorem B, phi-independent particular beta branch, I0 = 0), with B0 = eta = 1 and nu !=
0, take a solution of levels <= 6 with an algebraic lower orbit of varying curvature and a place of the compact
normalization where kappa has a pole and x = -sigma, l = kappa'/(nu kappa), z = (tau - I2)/nu stay bounded, with J =
lim x (J^2 = -1) and residue r = lim l/J. If all profile constants are real (B2..B5, I2, I4, I6, j2, j4, pp, pp2 and
nu; the flux-angle gauge c21 = c03 = g23 = 0 is reached by real shifts), no such place with r = -1 exists, for either
J = +-i; the level-6 coefficients through kappa^0 suffice. With [[7beb21a4|Pressure, level 6: no half-speed bounded
pole on algebraic orbits; level 5 leaves residues -1, -1/2 (X87)]]: for real profiles every curvature pole with
bounded tilt, speed and spin on such an orbit fails level 6. M23's real zero-quadrupole class is a special case."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Real profiles: no bounded full-speed (r = -1) curvature pole at level 6 (result.md first section, full_speed.md "Real
profiles at a complex place", "All physical profiles"). ... Assume all profile constants are real: B2..B5, I2, I4, I6,
j2, j4, pp, pp2, and nu. Then kappa has no pole with bounded x, l, z and r = -1, at any complex place of the compact
normalization, for either J = +-i. The level-6 coefficients through kappa^0 suffice. ACCEPTED (exact). ... Missing:
nothing. Combined with REVIEW_2 (r = -1/2 excluded for all complex profiles; level 5 leaves r in {-1, -1/2}): for real
profiles, level 6 excludes every curvature pole with bounded tilt, speed and spin on a varying-curvature algebraic
lower orbit. ACCEPTED. M23's zero-quadrupole class (real, r = -1) is a special case (X87 REVIEW, verdict 1)"""
verdict_refs = ["swarm/X87/REVIEW.md#1"]
note = """
Proof: at r = -1, x, l, z are power series in h = kappa^-2 with Z = 0, l3 = 0; the h <= 2 rows force b20, b02, c30,
pp and give b11 = 0, c21 = c03 for real profiles; one real poloidal-angle shift sets c21 = c03 = 0 and a real
flux-angle shift g23 = 0; the I4 identity (or (1), or Q4_h4 = 18N^3) makes the first tilt correction X real; the jets
are real; all 76 raw coefficients are jointly affine in the imaginary odd strengths, so the real part of every equation
drops them. X = 0: the real-part system through h^5 has standard basis [1] over Q (Singular through qslib.singular).
X != 0: a rational multiplier identity sum m_j f_j = N^5 H^9 over Q for the nine remaining equations and (1) (3,157
terms, product checked in full by `macaulay_pole.py`); at H = 1 this contradicts N = nu^2 X != 0. Referee: all 35
commands rerun with identical hashes and digests; second engine, M23's recurrence (independent from the equations on):
the raw rows at eight random points with all higher jets random, every eliminated equation at 14 random points across
the real, generic and exceptional charts by same-pivot recomputation, the presentation and the I4 identity derived
independently; msolve [1] at 65521 and 49157 on the same systems; the level <= 5 part alone is consistent (the
contradiction comes from level 6). The cluster's Singular runs over Q timed out (6600 s): inconclusive, superseded."""
files = ["swarm/X87/full_speed.md", "swarm/X87/result.md", "swarm/X87/macaulay_pole.txt",
         "swarm/X87/physical_cert.txt", "swarm/X87/reality.txt", "swarm/X87/full_jets.txt",
         "swarm/X87/review/s3/m23_raw.py", "swarm/X87/review/s3/raw_seeds.txt", "swarm/X87/review/s3/m23_chain.py",
         "swarm/X87/review/s3/chain_symnz_s1.txt", "swarm/X87/review/s3/cert_cross.txt",
         "swarm/X87/review/s3/lower_control.txt", "swarm/X87/review/s3/rerun/mac_real.txt"]
depends_on = [
  "7beb21a4|Pressure, level 6: no half-speed bounded pole on algebraic orbits; level 5 leaves residues -1, -1/2 (X87)",
  "384b89d8|Level 6 with pressure: new-constant matrix, orbit ranks, level 6 as constancy of rational functions (X87)",
  "a6ca8763|Level-6 near-axis rows with pressure: X87's direct exporter, agreeing with M23's engine lineage (X87)",
  "2a76debd|qslib.singular",
  "8940ea6a|Singular",
  "e6534b44|python-flint",
]
checked_by = ["cf2727dc|msolve"]
+++
- With the half-speed fact this closes the whole bounded pole type (bounded tilt, speed and spin) for physical data;
  the bounded types sit only at complex places of real orbits. Open pole types for real data: fast speed, divergent
  spin, unbounded tilt with 0 < a <= 2 ([[e8042d77|(R6_p) for algebraic orbits: with pressure, are germs of levels <= 6
  on algebraic lower orbits Killing? (X87)]]).
- M23's real class at r = -1 fails through kappa^0 by this certificate; its five-power localization (X87 REVIEW_2,
  verdict 4) stays correct but is not needed.
- Complex profiles: [[aa7fb221|Pressure, level 6, complex profiles: no full-speed bounded pole at tilt correction 0,
  +-1, or paired (X87)]], [[316f73f3|Pressure, level 6, complex profiles: are full-speed bounded poles excluded at
  generic tilt correction? (X87)]].
- Open (X87 REVIEW, open question 3): is (1) needed in the certificate; which two of the three level-6 equations
  suffice? Does the J-parity reality reduction apply at the fast-speed, divergent-spin and unbounded-tilt poles
  (open questions 1-2)?
