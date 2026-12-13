# A current-carrying critical cylinder has exact high modes

**CLAIM**, with [exact symbolic checks](checks/cylinder.txt) by [cylinder.py](checks/cylinder.py). The frozen geometry $g=0$, $0<d=o(s)$ and a small nonzero shear is insufficient by itself to give a pointwise gap. Even retaining the spatial variation of a suitably tuned current, there is an exact local linearized solution for arbitrarily high angular mode. The current-gradient condition in the [local rotation proof](endpoint/theorem.md) is important. See [the toroidal shell extension](turning.md) for finite jets with nonconstant strength and the exact scope at a larger current gradient.

## An identity with arbitrary pitch

In cylindrical physical components take
$$
 K=\partial_\phi,\qquad B=\rho^{-1}e_\phi+Z(\rho)e_z,\qquad
 p=-Z^2/2,\qquad \Psi'=-\rho Z .
$$
Thus $A=1$, $H=1/(2\rho^2)$, $\operatorname{curl}B=-Z'e_\phi$ and force balance holds. The normal is $N=-e_\rho$, $g=0$ and the real coefficient $k=N\cdot\nabla_L B+b\tau$ vanishes by (50). Use $k_z\ne0$ for an axial wave number. Set
$$
    m=n+k_z\rho^2 Z,\qquad
    W=c(\rho)e^{i(n\phi+k_z z)}
              \left(\frac{i m^2}{k_z\rho},-\frac{2m-n}{k_z\rho},1\right).
$$
Assume $m\ne0$. The last two components of $(\mathcal L_W g_{\rm Euc})(B,\cdot)$ vanish identically. The radial component vanishes if
$$
       \frac{c'}c=-2\frac{m'}m+
                       \frac{2(2m-n)-m^3}{m\rho}.             \tag{C1}
$$
Substitute in the divergence. The derivatives of the pitch cancel completely, giving
$$
  \operatorname{div}W=
  \frac{i c e^{i(n\phi+k_z z)}}{k_z\rho^2}
       \left\{k_z^2\rho^2+(2m-n)^2-m^4\right\}.              \tag{C2}
$$
This is the algebraic relation of [the brief's vertical test](brief/vertical_test.txt), now with a **variable** vertical field. Choose the pitch to stay on the root and integrate (C1) with $c(1)=1$.

These rows imply all the variation equations used in the proof. For example let $V=[B,W]$, $U=W-(B\cdot W)K$, $u=UH$. Then (2) of [X154 continuation](../X154/continuation.md#1-the-two-variations) holds, as checked directly in the script. In particular every pressure prolongation also holds. Conceptually for $n\ne0$, the infinitesimal change by $-\mathcal L_{W/(in)}$ sends $K$ to variation $W$ and $B$ to variation $V/(in)$. It respects volume since $\operatorname{div}W=0$, and it varies the magnetic covector consistently with the Euclidean metric because $(\mathcal L_W g_{\rm Euc})(B,\cdot)=0$. Hence it preserves the linearized transport and force identities by Lie differentiation. The angular defect is zero. The first-order period condition holds, including the fitted first harmonics for $|n|>1$. Taking real or imaginary parts gives real variations.

## A branch through the small-slope regime

For large positive integers $n$ take $k_z=n^2$ and $m=n w$. Solve
$$
              w^4=\rho^2+n^{-2}(2w-1)^2
$$
on a fixed annulus around $\rho=1$, on the branch $w\to\sqrt\rho$. This solution is analytic jointly in $\rho,n^{-2}$ by the implicit function theorem. At $\rho=1$ it has
$$
 w=1+\frac1{4 n^2}+O(n^{-4}),\qquad w'=1/2+O(n^{-2}).
$$
Then $Z=(w-1)/(n\rho^2)$, so all fixed derivatives of the background converge to the toroidal vacuum values. At $\rho=1$, with $s=|\nabla\Psi|+|\nabla^2\Psi|$,
$$
 d\sim(4n^3)^{-1},\qquad s\asymp n^{-1},\qquad
 \lambda=-\frac{i m'}{k_z \rho^3 b}\sim-\frac{i}{2n},\qquad
 \frac{c'}c=-n^2+O(1).
$$
Thus the transverse scale $|\lambda|^2$ in (O6) is natural. However, the scalar current $J=-Z'/(\rho F)$ satisfies $|\nabla J|=O(1/n)=O(s)$. These are not the points with $|\nabla J|/s\to\infty$ supplied by the selection.

This example is local and linearized. The unperturbed leaves are cylinders with constant strength, $DH$ vanishes identically and there is no nested toroidal core. The background changes with $n$. There is no inference of a nonlinear branch or of quasimodes at the full selected geometry. It excludes any fixed-order algebraic test of these linear identities based on small pitch and shear alone, even if it takes arbitrarily many finite spatial derivatives of the equations.

## Reproduction

From the repository root, using the project Python under the lane cap,

```bash
PYTHONPATH=.venv/lib/python3.12/site-packages SW_MEM_GB=2 SW_TIMEOUT=150 swarm/sw run X168 swarm/X168/checks/cylinder.py > swarm/X168/checks/cylinder.txt 2>&1
```

The exact identities are in cylindrical components with the scalar mode factored out. The script keeps $m,m',m''$ symbolic until the last implicit-derivative check.
