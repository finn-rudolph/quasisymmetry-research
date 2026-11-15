# Finite-jet certificates

The lane uses an unchanged copy of X1's contraction algorithm, with its
imports read-only and the output directory changed to X14. The mathematical
proof and arithmetic inclusions are in `../X1/interval_certificate.md`;
the general-equation implication is proved in `../X1/planar_embedding.md`.
No positive result is claimed from an incomplete or failed certificate.

For a planar residual F, the code selects as many coordinate columns as
there are nonidentity equations, fixes all other coordinates at exact
finite-decimal values, and uses a scaled box of radius rho. With exact
finite-decimal preconditioner C and outward Arb enclosures, it bounds

    beta >= ||C F(0)||,
    q >= sup_box ||I-C DF||,
    q < 1, beta+q*rho < rho.

The Newton map y-C F(y) is then a strict contraction mapping the box
into itself. Its fixed point is a zero of every retained planar row;
reflection supplies the remaining general rows identically. This is a
computer-assisted existence CLAIM under swarm rules. The script checks
that all required unit denominators stay nonzero. Independent Decimal
checks evaluate the general tower at greater precision, but alone would
not be existence proofs.

These certificates prove only finite radial/Taylor jets. They imply no
infinite formal extension, analytic field, periodic common closed axis,
or nested toroidal realization. The written nondegeneracy argument in
`../X1/control_nondegeneracy.md` applies whenever sig1,kap0,j1,P1 stay
nonzero; a rank-two box check is an additional separate calculation.

Completed certificate values will be recorded in result.md and the
corresponding runs/certificate_control_N5_K*.json records.
