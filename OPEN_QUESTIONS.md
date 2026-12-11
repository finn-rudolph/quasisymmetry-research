# Open questions on exact quasisymmetry

## Notation

Let $U\subset\mathbb R^3$ be a solid-torus neighborhood of a closed magnetic axis $\Gamma$. A smooth scalar-pressure MHD equilibrium $(\mathbf B,p)$ on $U$ satisfies

$$
\mathbf J=\nabla\times\mathbf B,\qquad
\mathbf J\times\mathbf B=\nabla p,\qquad
\nabla\cdot\mathbf B=0.
$$

Assume $\mathbf B$ is nonvanishing and $\Gamma$ is one of its field lines. Let $\psi$ label nested flux surfaces, with $\psi=0$ on $\Gamma$, $\mathbf B\cdot\nabla\psi=0$, and $p=P(\psi)$. The regular levels $S_s=\{\psi=s\}$, $0<s<s_*$, are embedded tori surrounding $\Gamma$. The equilibrium is **axisymmetric** if all rotations about some fixed line in $\mathbb R^3$ preserve the magnetic field and its flux surfaces. [Project conventions](PROBLEM_STATEMENT.md)

Write $B=|\mathbf B|$ and let $(\vartheta_B,\varphi_B)$ be $2\pi$-periodic Boozer angles. We ask for **exact quasisymmetry on $S_s$** in the following sense. For some coprime integers $(M,N)$ and a nonconstant $2\pi$-periodic function $b_s$,

$$
B(s,\vartheta_B,\varphi_B)=b_s(M\vartheta_B-N\varphi_B)
$$

at every point of $S_s$. The requirement that $b_s$ vary with its argument excludes isodynamic surfaces. For quasisymmetry throughout a region, the same pair $(M,N)$ works on every surface there, while the profile $b_s$ may vary with $s$.

## 1. Does quasisymmetry throughout a solid torus force axisymmetry?

If an MHD equilibrium is exactly quasisymmetric on every regular flux surface in $U$ with one fixed helicity $(M,N)$, must it be axisymmetric? The case of nonconstant pressure, $P'\not\equiv0$, is open.

In vacuum ($\mathbf J=0$), the project has settled the closed elliptic-axis case under the normalized symmetry-field hypotheses of Theorem (N). The theorem rules out such an elliptic axis. The general statement above also admits degenerate axes, which the project lists as open. [Vacuum theorem and hypotheses](lean/statements/N.md) · [Known results, §§3 and 6](statements/KNOWN_THEOREMS.md)

## 2. Can a non-axisymmetric equilibrium be exactly quasisymmetric on one flux surface?

Does there exist a non-axisymmetric MHD equilibrium on $U$ and a regular value $s_0\in(0,s_*)$ for which $S_{s_0}$ is exactly quasisymmetric? The equilibrium must be smooth and satisfy force balance all the way to $\Gamma$, with nested flux tori filling the punctured neighborhood. Quasisymmetry is required only on $S_{s_0}$. The vacuum surface-expansion construction gives numerical solutions of the surface equations in toroidal geometry and leaves their realization in an equilibrium containing the axis open. [Sengupta, Paul, Weitzner and Bhattacharjee](refs/Exact_QS_surface.tex)

### 2.a. Can quasisymmetry hold on an interval of flux values?

If Question 2 has a positive answer, can one such equilibrium have $0<s_1<s_2<s_*$ and a single helicity $(M,N)$ for which **every** $S_s$ with $s_1<s<s_2$ is exactly quasisymmetric? This gives a toroidal shell of positive radial extent. The same equilibrium extends inward to the magnetic axis. Quasisymmetry is required only within the shell.

### 2.b. Can several nested surfaces be exactly quasisymmetric?

If Question 2 has a positive answer and 2.a has a negative answer, can the **same equilibrium** be exactly quasisymmetric on two distinct nested tori $S_{s_1}$ and $S_{s_2}$, with $0<s_1<s_2<s_*$? The intervening surfaces need only satisfy the equilibrium assumptions. One can ask this first allowing each torus its own helicity, and then with the additional requirement that the two helicities agree.
