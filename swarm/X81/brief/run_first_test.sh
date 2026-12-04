#!/usr/bin/env bash
# X81 brief, first test: reproduce swarm/X81/brief/first_test.txt (about 1 min on one core).
set -e
cd "$(dirname "$0")/../../.."
T=swarm/X81/brief/ed_tangent.py
run() { echo "## $*"; SW_TIMEOUT=900 swarm/sw run X81 $T "$@" 2>&1 | grep '^{'; }
echo "# (a) sector bundle at a regular point (Solov'ev A=1, C=3, R_axis=1, centre (3/2, 1/3)): image of the"
echo "#     lambda-sector solutions in 1-jets; rank 5 at K=3, then 4, 2, and 0 off the Killing exponents"
for lam in 0 i 7; do run --mode strain --seed solovev --lam $lam --K 3 4 5 6 12; done
echo "# (b) lambda = 0 sector of V(B) at the seeds (Killing 2 + modes)"
run --mode strain --seed hyperboloid --K 12
run --mode strain --seed sphere:1/11 --p 40031 --K 12
run --mode strain --seed sphere:1/1 --K 12
echo "# (c) linearized ED system (lambda = 0) at the seeds: tangent dimension (image in low jets)"
run --mode ed --seed hyperboloid --K 10 12 14 16
run --mode ed --seed hyperboloid --p 40031 --K 14
run --mode ed --seed sphere:1/11 --p 40031 --K 12 14
run --mode ed --seed sphere:1/11 --p 40039 --K 14
run --mode ed --seed sphere:1/11 --p 40031 --K 14 --exclude mu nu
run --mode ed --seed sphere:1/11 --p 40031 --K 14 --exclude lam1
run --mode ed --seed sphere:1/1 --K 14
run --mode ed --seed sphere:1/1 --K 14 --exclude mu nu
echo "# (d) projection of the k^2 = 1/11 tangent space onto the profile variations mu_m, nu_m (m <= mmax)"
SW_TIMEOUT=900 swarm/sw run X81 -c "import sys; sys.path.insert(0,'swarm/X81/brief'); sys.argv=['x','sphere:1/11','40031','14']; exec(open('swarm/X81/brief/ed_profiles.py').read())" 2>&1 | grep '^{'
