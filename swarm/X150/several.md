# Crossing at or away from the trace, with any finite number of radial matches

**CLAIM.** The second-order construction in [matching.md](matching.md) admits substantially different crossing locations. Choose any finite nonempty set of distinct radii near $a_0$, on either or both sides of that limiting stress root, optionally including it. The pitch can cross 1 at exactly these radii, with any included $a_0$ moving with the stress root. The entire bent-cylinder second order can be solved simultaneously on the filled disk and a collar beyond the outermost specified radius and the design torus. In particular **the mixed harmonic can cross off the selected torus and still meet the required trace there**. The pressure derivative is negative at every crossing and at the design torus, and the shear there is nonzero. This changes the radial profiles from [location.md §1](location.md). We allow pressure to be nonmonotone away from those leaves.

After the first-order stress equation, with $k$ simple crossings, these solutions locally impose $2k-1$ independent second-order bulk conditions, plus one more if the design radius is distinct from all crossings. Independence here means full rank on specific analytic profile variations with fixed unit first wave and bend, not a codimension count for all equilibria. At a single off-design crossing this gives both a regular-axis and a trace test. This file concerns only one pair of mixed angular indices $(2,-2)$ and degree two in the bend. The all-multiple extension in [multiple.md](multiple.md) uses just one crossing radius.

## 1. Leading profiles

Use notation and angular units from matching.md. Work on a slightly enlarged disk covering all stated radii. Write $c_1<\cdots<c_k$ for the crossing radii, with $c_i=a$ if it is prescribed to be the moving design radius. In the off-design case keep all $c_i$ fixed. Keep the limiting stress root $a_0$ distinct from the fixed radii. Take a sufficiently small fixed neighborhood of $a_0$ so that $C<0$ by (7) of matching.md. Set
\[
    b=1+\epsilon s,\qquad
    s=\pm\exp(\gamma r^2)\prod_i(r^2-c_i^2).
\]
In the off-design case arrange $s(a_0)<0$ and $s'(a_0)\ne0$ by the sign and $\gamma$. At an included $a$ the slope is already nonzero. Prescribe $V_2/f^2=\epsilon^2\mathcal P$ as before, with $\mathcal P=4s^2/r+$ odd analytic and $f(0)=1$. All formulas (8)–(11) of matching.md continue to hold with this $s$, using (10) at **each** crossing. Indeed the first-order expansion giving (9) holds for arbitrary even $s$, and the source $\mathcal R/\epsilon$ still tends to $f_0 s C$. This uses the same particular radial displacement $x_0$ at the limiting cylinder. The two first-order solutions at $\epsilon=0$ do not depend on the profile choice.

Write $A=1+r^2$, $F_0=r f_0^2 s^2/A$, $K_i=c_i s'(c_i)^2/A(c_i)$. To solve the limiting normalized equation choose
\[
 v_0=r^2 s g,\qquad
 \mathcal P_0=\frac{(F_0 v_0')'+f_0 s C}{f_0^2 v_0},\qquad
            g(c_i)=-\frac{C(c_i)}{3 K_i f_0(c_i)c_i^2}>0 .     \tag{37}
\]
Then $\mathcal P_0(c_i)=-K_i$ and all crossing indicial ratios are $-1$. In the on-design case take $g$ positive, even and analytic by exponentiating an interpolating polynomial in $r^2$. In the off-design case also impose $v_0(a_0)=0$ to match the limiting scaled trace. Here are details preventing artificial poles from this prescription.

Choose $d$ distinct from $a_0$ in the same component of the open radial interval with the crossing radii removed. Put
\[
   g=(r^2-a_0^2)(r^2-d^2)\exp P(r^2)
\]
for a real polynomial $P$. The prefactor is positive at every $c_i$, so (37) prescribes real values of $P$ at those squared nodes. Prescribe, for instance, zero values at $a_0^2,d^2$. Write $v_0=B\exp P(r^2)$ with $B$ the known factor. At either simple zero $z=a_0,d$, the remaining condition $(F_0 v_0')'(z)+f_0(z)s(z)C(z)=0$ is linear in $P'(z^2)$ with nonzero multiplier $4z F_0(z)B'(z)\exp P(z^2)$. Standard polynomial interpolation with derivative data enforces both conditions. Hence $\mathcal P_0$ is regular at both zeros and has only the permitted pole at zero by $C=O(r^3)$. This auxiliary $d$ is a zero of the limiting correction, not a pitch crossing. All choices can be made analytic in a small neighborhood of the parameters, using the nodes as specified.

By (9),(10) of matching.md the design pressure derivative is negative for all sufficiently small $\epsilon>0$, of order $\epsilon$ off-design and order $\epsilon^2$ on-design. At each $c_i$ the sign is strictly negative at order $\epsilon^2$. The pitch derivative is nonzero of order $\epsilon$ at each required location.

## 2. All matching conditions and their derivatives

Perturb $\mathcal P_0$ by a finite linear combination of functions $R=r s^2 Q(r^2)$ with real polynomials $Q$. This preserves the indicial values. As before solve $E(a)=0$ for $a$ analytically near the limiting parameters. Its solution is independent of all these variations at $\epsilon=0$.

Consider (11) of matching.md on the radial intervals separated by the $c_i$. At the regular axis use the solution with the same free leading coefficient as $v_0$. From each $c_i$ take the unique analytic solution on both sides. Each solution continues regularly to any chosen comparison point in its open interval. At zero parameters all the solutions agree with $v_0$. The following scalar equations are necessary and sufficient for a match on the whole disk and extension through the final crossing.

* On $(0,c_1)$ take the Wronskian of the difference against the regular axis homogeneous solution.
* On each $(c_i,c_{i+1})$ take two Wronskians of the difference against a fundamental pair of homogeneous solutions normalized at the comparison point.

The Wronskians are multiplied by $F_*$ from (11). There is no outer boundary condition besides regular continuation. These are $2k-1$ equations. All depend analytically on the parameters by the endpoint argument of matching.md §4. For each test solution $w$ their directional derivatives at $\epsilon=0$ and zero perturbation, with suitable signs of the comparison differences, are
\[
                -\int_{\rm interval} w f_0^2 R v_0\,dr .       \tag{38}
\]
Indeed the differentiated right side is $f_0^2 R v_0$ in the limiting equation. The comparison difference itself is initially zero, and all endpoint terms vanish as in (13) of matching.md at both singular ends. In particular the homogeneous tests need not be regular at either crossing.

If the design radius is separate from the $c_i$, impose one more scalar equation, the mixed trace difference in $S^B$ multiplied by $\epsilon$. Use the solution shot to $a$ from a neighboring crossing endpoint of its interval. At a match this is the required solution regardless of the chosen side. By (4) the equation is analytic including $\epsilon=0$, where its value is $-f_0(a_0)^2 v(a_0)$ because $F=O(\epsilon^2)$ and the correction is $v/(\epsilon r)$. The mixed angular change is bounded before multiplying by $\epsilon$. Thus this row vanishes at our initial data. Its derivative is a nonzero constant times the functional (38) **restricted to the subinterval from that endpoint to $a_0$**, with homogeneous test $w$ satisfying $w(a_0)=0$, $F_0(a_0)w'(a_0)=1$. This follows by the same Lagrange identity. If the design radius is itself a crossing, no such equation is needed by value.md.

These derivatives have full rank. Indeed any linear relation tested on all $R=r s^2 Q(r^2)$ forces the combined integrable density times $r s^2$ to vanish almost everywhere, by uniform density of polynomials in $r^2$ in continuous functions on the compact positive-radius range including zero. On each interval away from the finitely many zeros of $v_0$, this forces a linear combination of the homogeneous solutions to vanish. In an interval with the extra trace row first use the open piece outside its subinterval to kill the full-interval terms by ODE independence, then the other piece to kill the trace coefficient. This argument also works for the last interval where there are no other terms. The remaining comparisons are independent by their disjoint intervals and the independence of their test solutions.

Choose a finite set of polynomials giving a square invertible matrix of these derivatives. The implicit function theorem solves the scalar equations exactly for the corresponding small profile coefficients as functions of $\epsilon$. With these choices the mixed solution matches every crossing and the trace, for every sufficiently small fixed $\epsilon>0$. Rank persists, giving the stated local failures if the profiles move off the matched parameter values in this finite family. All other quadratic harmonics are solved as in matching.md §5. In particular this argument changes the pressure profile itself, not the angular marking or the locations of the prescribed fixed crossings. It gives exact second-order coefficients on a common disk and collar at each fixed shear, without asserting a solution at finite bend.
