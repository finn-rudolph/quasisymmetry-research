STATUS 04:52 | now: remove trajectory restrictions | since last: finite closed-orbit theorems B/C and continuation, CLAIM, exact algebra checks | next: arbitrary traces and the second boundary

# X314 working record

Started 04:23 EST on Dec 20. Wrap up before 10:23 EST. No inherited work other than the brief and its tests. Cores 4–7, 2 GB maximum via `SW_MEM_GB=2 swarm/sw run X314`. No inbox at startup.

Goal and order of attack are in [BRIEF.md](BRIEF.md). Look for a nonperturbative identity for closed lines, allowing pressure and free spacing where possible. If that stalls, look for a structural construction or a complete resolution at the azimuthal base. Retain the distinction between an actual rotation of the field and the behavior of any freely chosen tori.

## 04:37

Read the brief references and the assigned reductions. The analytic shell proof needs identities through a volume. The freedom of transverse spacing at constant pressure and on closed orbits leaves room for finite selections. See [M183 §1](../M183/result.md) and [X140](../X140/result.md). The branch oblique equation has simultaneous kernels, so a first-order obstruction in arbitrary geometry is false.

**CLAIM**, [rotation.md](rotation.md). If a physical rotation preserves total pressure $Q=p+|B|^2/2$, a single irrational angular QS torus forces this same rotation on the field and the supplied filling. No separation, perturbation or waveform assumption. Proof uses comparison of the two meridional velocities at a fold of projection. Meridional momentum is constant on the torus. A fold gives normal or tangential reversal, closedness gives a sum of two positive rational terms, forcing a planar trajectory. The fold at a degenerate extremum needs the logarithmic identity (4). Lemma 1 continues the symmetry from a transverse rotational trace even for closed lines. This route covers the scalar symmetry case suggested in [M183, §7](../M183/result.md) beyond the separated setting of [X170](../X170/mechanical.md). No claim that the scalar symmetry is automatic.

Other possibilities worth retaining. At the azimuthal base let $m=n^2$, $u=Rh$, $H=R^2|\nabla h|^2$. Then $W=R\Delta u$ and $(R^2\mathcal L_{2n})(H+m h^2)=-4R^2\det D^2u$. The forced test has $q=4n g-H-m h^2$ satisfying $(R\partial_R+4m)q=2(m-1)H$ on $W=0$. This algebra is a preliminary observation only. The determinant has no evident sign inside. For finite Q-symmetric fields the momentum need not be constant on a closed-line torus. Next address this difficulty, including arbitrary quadratic total pressure. No runs or cluster requests.

## 04:52

**CLAIM**, [finite.md](finite.md), [two.md](two.md). On a nonempty open set suppose Cartesian trajectories in magnetic time have at most two positive harmonics (even with variable frequency and center). A single angular QS torus forces a rotation of the field and supplied filling. In resonance only the azimuthal field is possible. In transversality the result is the rotational oscillator (11). The sum-free or planar case with arbitrary finite spectra admits only the first alternative. These are geometric hypotheses on the magnetic trajectories. They do not address unrestricted closed lines. They include all quadratic total pressures by the elementary oscillator decomposition (to spell out).

The key facts are the Gram determinant in two §2 and the compact rigid motion from the mixed pairing. The continuation lemma in finite §4 applies to arbitrary finite harmonics, even if the remaining tori are not QS. The rotation defect has finite time support by the inverse of the volume matrix. Its two tangential first integrals force its first nonzero normal coefficient to vanish by degree. For a planar ellipse trace with nonplanar neighbors the fourth determinant coefficient, force equation and its exterior derivative force a constant rigid tilt incompatible with periodic centers. For the resonant trace, neighboring period variation forces planarity through the first displacement, enough to use the circle argument of X169.

**Exact** internal checks [finite_check.py](finite_check.py), [log](finite_check.txt). Command `SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X314 swarm/X314/finite_check.py` completed. No active runs or cluster requests. Next look for general restrictions on closed lines beyond finite trajectory assumptions. Both pair problems remain open. Local time cutoff 10:23.
