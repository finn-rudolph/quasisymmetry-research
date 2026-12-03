# Exact shape-parameter axis pencil

For the normalized family ψ=(R²−1)²+c R²z², I=1, P′=−(8+2c), stage nine has
rank 673 at its magnetic axis for every real c>0 other than c=4. At c=4 the
axis rank is 671. A guarded off-axis point for c=4 is supplied in
brief/circular_offaxis.txt. A full four-parameter extension is in round/.

The finite lift in axis/reduction.md reduces this to the ranks of V_8.
The pencil is assembled in ordinary (δR,δz,δφ) Taylor coefficients, velocity
components (A,Z,η) with v_φ=Rη. With r=ψ_z,q=ψ_R the four rows of the operator are

    R A_R+A+Rη_φ+R Z_z,
    2Rr A_R+I(R²η_R+A_φ)−Rq(A_z+Z_R),
    r(R²η_R+A_φ)+2I(A+Rη_φ)−q(R²η_z+Z_φ),
    Rr(A_z+Z_R)+I(R²η_z+Z_φ)−2Rq Z_z.

These are R times the divergence and cleared doubled strain equations, with unit R
at the centre. There are 480 rows, 495 columns, and the regular rank is 472.
pencil.py builds these rows as integer polynomials in c, with all entries of degree
at most one. reduce.py performs sparse Gaussian elimination over Q[c]; it records
all irreducible factors removed from a row or used as a pivot. On the complement
of these factors every performed row operation preserves rank. For each recorded
irreducible factor f the script starts over with the original matrix in the field
Q[c]/(f), using polynomial extended gcd for each pivot inverse. This exhausts
all complex specializations, including irrational shapes. The algorithm stops
at the target rank, except that on a deficient fibre it exhausts all nonzero rows.

The reproducible output axis.txt gives generic lower bound 472. All guarded
fibres reach 472 except c=0 (464, degenerate axis) and c=4 (470). The regular
upper rank bound at an elliptic axis follows by continuity from a guarded ray.
Adding 35 to V_8 nullity gives the full Jacobian nullity. A successful axis
minor persists at guarded centres arbitrarily near the axis.

    swarm/sw run X79 swarm/X79/solovev/reduce.py --verbose > swarm/X79/solovev/axis.txt

Evidence: exact arithmetic over Q[c] and its residue fields, internally checked.
