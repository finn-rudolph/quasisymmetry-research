STATUS 00:47 | now: finished CC_p and the general pressure level-5 rank theorem | since last: two equation derivations, complete proofs and both certificate reruns passed | next: independent referee review

The result and reproduction commands are in [result.md](result.md). The complete proofs are [constant_curvature.md](constant_curvature.md) and [level5_structure.md](level5_structure.md). The final inbox check found no messages. All runs ended, with no cluster request.

I chose undivided Boozer rows for the early bounded-torsion test because the rational reduction introduces powers of 1/T. Giving the jth torsion derivative weight j extends M141's helical leading identity to every bounded place, including T tending to zero. At growing isotropic places, continuing the local Puiseux expansion alone initially leaves an undetermined inverse-power correction. Checking poles of T over *finite* P makes the square norm P^2+T^2 a globally regular function. Its constant value reduces the remaining test to four leading equations and one inverse-square coefficient. This also avoids division by P^2+T^2. The constant-curvature certificate checks each face using the original X28 recurrence and a reconstruction from the Boozer equations.

For the second item, changing the seven new constants changes only the order-four coordinate and the pressure sources. This gives a small coefficient matrix even when curvature varies. Its first two rows depend on u=P-k'/k, h=k^-2, and v=u^2+nu^2 h^2. The exceptional variable-curvature case can only occur when v is affine in u and the quadratic v-u^2 has a double root. The surviving kernel then has the single stationary-slope direction given in the proof, in addition to j4. The certificate also checks the explicit recovery formulas on moving constant curvature.

Evidence is exact and internally checked. SHA256 of the two final transcripts, in command order:

~~~
c589b3d1c0a8ad701035d9211cf3fde962ea9d813a5a2ec16b21e90f2ed978b4  cc_certificate.txt
b2673c45ba761f3e522a220d849ee7443836f2cc1006da9522f0501cb6686909  rank_certificate.txt
~~~
