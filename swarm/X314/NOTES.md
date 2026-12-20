STATUS 04:37 | now: rational directions with rotational total pressure | since last: irrational single-torus rigidity, CLAIM in rotation.md | next: analyze closed orbits and free momentum

# X314 working record

Started 04:23 EST on Dec 20. Wrap up before 10:23 EST. No inherited work other than the brief and its tests. Cores 4–7, 2 GB maximum via `SW_MEM_GB=2 swarm/sw run X314`. No inbox at startup.

Goal and order of attack are in [BRIEF.md](BRIEF.md). Look for a nonperturbative identity for closed lines, allowing pressure and free spacing where possible. If that stalls, look for a structural construction or a complete resolution at the azimuthal base. Retain the distinction between an actual rotation of the field and the behavior of any freely chosen tori.

## 04:37

Read the brief references and the assigned reductions. The analytic shell proof needs identities through a volume. The freedom of transverse spacing at constant pressure and on closed orbits leaves room for finite selections. See [M183 §1](../M183/result.md) and [X140](../X140/result.md). The branch oblique equation has simultaneous kernels, so a first-order obstruction in arbitrary geometry is false.

**CLAIM**, [rotation.md](rotation.md). If a physical rotation preserves total pressure $Q=p+|B|^2/2$, a single irrational angular QS torus forces this same rotation on the field and the supplied filling. No separation, perturbation or waveform assumption. Proof uses comparison of the two meridional velocities at a fold of projection. Meridional momentum is constant on the torus. A fold gives normal or tangential reversal, closedness gives a sum of two positive rational terms, forcing a planar trajectory. The fold at a degenerate extremum needs the logarithmic identity (4). Lemma 1 continues the symmetry from a transverse rotational trace even for closed lines. This route covers the scalar symmetry case suggested in [M183, §7](../M183/result.md) beyond the separated setting of [X170](../X170/mechanical.md). No claim that the scalar symmetry is automatic.

Other possibilities worth retaining. At the azimuthal base let $m=n^2$, $u=Rh$, $H=R^2|\nabla h|^2$. Then $W=R\Delta u$ and $(R^2\mathcal L_{2n})(H+m h^2)=-4R^2\det D^2u$. The forced test has $q=4n g-H-m h^2$ satisfying $(R\partial_R+4m)q=2(m-1)H$ on $W=0$. This algebra is a preliminary observation only. The determinant has no evident sign inside. For finite Q-symmetric fields the momentum need not be constant on a closed-line torus. Next address this difficulty, including arbitrary quadratic total pressure. No runs or cluster requests.
