# M139 — result

## Summary

| Question | Answer | Evidence |
|---|---|---|
| **B** (off-diagonal strain zero ⇒ Killing) | **Yes**, for every flat QS vacuum tube (any holonomy). Theorem B below. | proved; the curvature formulas it uses are exact computations with checks (Section 5) |
| **A** (area condition) | **open**. Section 4 says what was derived and where it stops. | see Section 4 |
| beyond B: strain angle constant along the `u`-orbits (`β'=tα`, `u(t)=0`, `t≢0`) | **`u` is Killing**, provided `σ_t≢0` (one explicit commutator function); a local statement: no closed orbits, axis or tori. Theorem C, Section 3.5. In the branch `σ_t≡0`: Killing on tubes, except in three explicit sub-branches, which are open (Addendum, 3.5). | proved; inputs exact computations with checks |
| more generally: `g(grad ψ,grad τ)/|grad ψ|^2 = Φ(1/|grad ψ|^2)` along the `u`-orbits, `Φ` analytic at `0` (e.g. any polynomial with `u`-invariant coefficients) | **`u` is Killing** under an explicit nondegeneracy condition at `1/|grad ψ|^2=0` (`∂Φ/∂n(0)≢0` and one function `S` of the data at `n=0` `≢0`). Theorem D, Section 3.6. | proved; inputs exact computations with checks |
| poles of `|grad ψ|^2` on complexified `u`-orbits (blow-up of the flow of `u` in complex time) | at a simple pole where `g(grad ψ,grad τ)/|grad ψ|^2` stays regular, one of three explicit degenerate conditions holds identically (Theorem D′, Section 3.6); at a pole of any order `k≥2` where that function is regular, one of three explicit conditions of the same kind holds on the pole locus (Proposition E, 3.6; for orders 2 and 3 two further orders of the expansion are computed and do not exclude such poles). Consequence: explicit necessary conditions on the Fourier coefficients of any solution whose unknowns are finite Fourier series in `χ` (any degree; Corollary in 3.6). | proved; inputs exact computations |

Together with the refereed shell theorem quoted in the brief (area preservation ⇒ Killing on flat shells), Theorem B
gives: on a flat QS vacuum tube the trace-free strain `L_u g`, which has two components `α` (area) and `β'`
(off-diagonal) in the flux-normal frame, vanishes as soon as **either** component vanishes. Hence Question A is
equivalent to: the normalised gradient field `grad ψ/|grad ψ|^2` commutes with `u` (Section 4.1).

Theorem B needs no counterexample discussion (the answer is yes for metrics of domains in `ℝ^3` and for nontrivial
holonomy alike; in `ℝ^3` the hypothesis can then never hold, Remark 3). Also proved: the degenerate branch of the
proof does not occur (Proposition 6); each of the two hypotheses, or any constant-angle hypothesis between them,
forces `L_u g=0` on the axis itself, hence constant axis curvature (Proposition 7, no flatness needed);
Theorem B holds on shells of flux tori without an axis (Theorem B′, Section 3.4); and the method extends from
`β'=0` to `β'=tα` for every `u`-invariant function `t` (Theorem C, Section 3.5), and further to every relation
`c=Φ(1/m)` between the two unknown metric functions `m=|grad ψ|^2`, `c=g(grad ψ,grad τ)/|grad ψ|^2` (`τ` a local
`u`-invariant function with `B(τ)=1`) with `Φ` analytic at `0` (Theorem D, Section 3.6): a
counterexample to Question A must have a strain angle that varies along the `u`-orbits (in the unknowns `lam=|u|^2`,
`b` of the brief's shell chart: over no open set of the quotient are the closed curves `χ↦(lam,b)` all contained in
straight lines, up to the explicit degenerate branches of Theorem C), and its "strain curve"
`χ↦(1/|grad ψ|^2, g(grad ψ,grad τ)/|grad ψ|^2)` over each point of the quotient lies on no such graph (up to explicit
degenerate branches). For strain curves that enclose area the same computation gives only a necessary condition at
the poles of `|grad ψ|^2` on the complexified `u`-orbits (Theorem D′, Section 3.6: at a simple pole where `c` is
regular, one of three explicit degenerate conditions must hold identically; Proposition E for poles of order `≥2`); nothing forces such poles to exist,
and this is where the method stops.


---

## 1. Setting, frame, and the two strain components

`U` is a tubular neighbourhood of `Γ`, `U* = U \ Γ` (connected). `F=|B|^2`, `G=B(F)`. Everything is analytic.

**Facts used (from the statement).** `u(F)=0`, `[u,B]=0`, `g(u,B)=1`, `div u=0`, `(L_u g)(B,·)=0`,
`dψ = μ(B,u,·)`, so `dψ(B)=dψ(u)=0`; `Γ` is a critical circle of `ψ` with definite transverse Hessian, so after
shrinking `U`, `dψ≠0` on `U*` and `B,u` are independent on `U*`.

**The quotient disk.** `W≠0` on `Γ` gives `dF∧dG≠0` near `Γ`. `F,G` are `u`-invariant (`u(G)=u(B(F))=B(u(F))=0`),
`Γ` is a `u`-orbit, and `(F,G)` is a submersion with compact fibre component `Γ`; so after shrinking, `U ≅ Γ × D`
with `D` a disk in the `(F,G)`-plane centred at `(F_0,0)`, the fibres being the `u`-orbits, all closed, and
`χ` (with `B=grad χ`) is defined modulo `T=∮_Γ dχ` on `U` and increases by `T` along every `u`-orbit (`u(χ)=g(u,B)=1`).
`u`-invariant functions are functions on `D`; vector fields commuting with `u` project to `D`. `B` projects to
`b̄ = G∂_F + h∂_G`; `ψ` is a function on `D` with a nondegenerate extremum at the centre, its other level curves are
closed orbits of `b̄` (the flux tori). `D* = D \ {centre}`.

**Frame.** On `U*`: `e_1=B/|B|`, `e_3=grad ψ/|grad ψ|`, `e_2=e_3×e_1`. Since `u ⟂ grad ψ` and `g(u,B)=1`,
`u = B/F + c_u e_2` with `c_u^2 = |u|^2 − 1/F > 0`. `L_u g` is symmetric, trace-free (`div u=0`) and kills `e_1`, hence

    L_u g = α (e^3⊗e^3 − e^2⊗e^2) + β' (e^2⊗e^3 + e^3⊗e^2),
    u(|u|^2) = (L_u g)(u,u) = −c_u^2 α,      (L_u g)(u, grad ψ) = c_u |grad ψ| β'.

So Question A asks whether `α=0`, the hypothesis of Question B is `β'=0`, and "Killing" is `α=β'=0`.

**Lemma 1.** Let `N = grad ψ/|grad ψ|^2` (so `N(ψ)=1`, `N(χ)=0`). Then `(L_u g)(u,grad ψ)=0` on `U*` iff `[u,N]=0`.

*Proof.* `[u,grad ψ] = (L_u g^{-1})dψ + g^{-1}d(uψ) = −(L_u g)^♯ grad ψ = −α grad ψ − β'|grad ψ| e_2`, and
`u(|grad ψ|^2) = (L_u g)(grad ψ,grad ψ)+2g([u,grad ψ],grad ψ) = −α|grad ψ|^2`. Hence
`[u,N] = −β' e_2/|grad ψ|`. ∎

**Definition (σ).** `[N,B/F]` is killed by `dχ` and `dψ` (`dχ(B/F)=1`, `dχ(N)=0`, `dψ(B)=0`, `dψ(N)=1`), and the
vectors killed by both are the multiples of `u−B/F ≠ 0`. So there is an analytic function `σ` on `U*` with

    [N, B/F] = σ (u − B/F).

**Lemma 2 (nondegeneracy).** On `U*`: (a) `G` vanishes on no open set; (b) `N(F)` vanishes on no open set.

*Proof.* (a) `dF∧dG≠0`. (b) `φ := g(grad ψ, grad F)` is analytic on `U`, zero on `Γ`, and at `x_0∈Γ`
`dφ = Hess ψ(·, grad F)` because `grad ψ(x_0)=0`. `grad F(x_0)≠0` (as `W≠0`) and it is normal to `Γ` (`F` is constant
on `Γ`); the Hessian of `ψ` is definite on the normal plane; so `dφ(grad F)≠0` and `φ≢0`. `U*` is connected. ∎

---

## 2. The zero-shift chart and the flatness equations (hypothesis of B in force)

Assume `(L_u g)(u,grad ψ)=0` on `U`. By Lemma 1, `N` commutes with `u` and projects to a field `N̄` on `D*` with
`N̄(ψ)=1`. Near any point of `D*` choose `y` with `N̄(y)=0`, `dy∧dψ≠0`. On the preimage (a neighbourhood of a whole
`u`-orbit, on which `x` is a circle coordinate of period `T`) take the chart

    (x, y, z) = (χ mod T, y, ψ):     u = ∂_x,   N = ∂_z.

**Lemma 3 (form of the metric).** With `F=F(y,z)>0`, `f := F/B(y) = f(y,z) ≠ 0`, `m := |grad ψ|^2 = m(x,y,z) > 0`:

    g = dx^2/F + (m/F)(dx − f dy)^2 + dz^2/m,          B = F∂_x + (F/f)∂_y,
    |u|^2 = (1+m)/F,      L_u g = (∂_x m/m)(e^2⊗e^2 − e^3⊗e^3),
    e^1 = dx/√F,  e^2 = √(m/F)(dx − f dy),  e^3 = dz/√m,       σ = ∂_z log f.

*Proof.* The inverse metric: `g^{xx}=|grad χ|^2=F`, `g^{xy}=B(y)=F/f` (`B(y)≠0` because `B∦u`), `g^{xz}=B(ψ)=0`,
`g^{yz}=|grad ψ|^2N(y)=0`, `g^{zz}=m`. `u(F)=0` and `u(B(y))=B(u(y))=0`, so `F,f` do not depend on `x`. If
`μ=ρ dx∧dy∧dz` then `dψ=μ(B,u,·)=−ρ(F/f)dz`, so `ρ^2=f^2/F^2=det g`; this fixes `g^{yy}=(1+m)F/(m f^2)`.
Inverting gives `g`. For `σ`: `[∂_z, ∂_x+f^{-1}∂_y] = −(f_z/f^2)∂_y = (f_z/f)(u−B/F)`. ∎

So `u` is Killing iff `∂_x m = 0`, and the only unknown that depends on `x` is `m`.

**Notation.** `p=½log F`, `s=log f`, `r=½log m`, `q=f^2/F`, `a=p_{yy}−p_y s_y`;
`D=∂_y+f∂_x` (so `B=(F/f)D`), `v=Dr`, `w=r_y`, `k=r_z`. Note `Dm=2mv`, `f ∂_x m = 2m(v−w)`,
`[D,∂_y]=−s_y(D−∂_y)`, hence `∂_y v = Dw + s_y(v−w)`; and `p_y≠0 ⇔ G≠0`, `p_z=N(F)/2F`, `s_z=σ`.

**Lemma 4 (five components of flatness; exact computation).** `Ric=0` implies, in this chart,

    (E11)  (a − 2p_y w)/m + 2p_y v − 2v^2 + a + m q (2p_z k + p_z s_z − 2p_z^2 + p_zz) − ½ m^2 q s_z^2 = 0
    (E23)  m((p_y − 2v)s_z − ½ s_yz) + p_y k − p_z w + p_y s_z − p_yz = 0
    (E13)  D k   = (p_y − 2v) k + (p_z − 2s_z) v + s_z w + p_yz − ½ s_yz
    (E12)  ∂_y v = (2w + s_y − p_y) v − p_y w + m^2 q (−p_z s_z + 2k s_z + s_z^2 + ½ s_zz)
    (E32)  D v   = s_y v + ½(1+1/m) a − ½ m q (p_zz − p_z s_z) + ½ m^2 q s_z^2

These are `Ric(E_1,E_1)`, `Ric(E_2,E_3)`, `Ric(E_1,E_3)`, `Ric(E_1,E_2)`, `Ric(E_3,E_3)−Ric(E_2,E_2)` up to nonzero
factors (`frameB.py`, `torusB.py`). (E11) and (E23) contain no second derivatives of `m`; (E32) is an ODE along the
field lines of `B`. The sixth component `Ric(E_2,E_2)+Ric(E_3,E_3)` (it contains `r_zz`) is **not used**.

**Lemma 5 (two algebraic relations; exact computation).** (E11), (E23) are linear in `(w,k)` with determinant
`Δ = 2m^2 q p_z^2 − 2p_y^2`: `w = W_n/Δ`, `k = K_n/Δ` with `W_n,K_n` polynomials in `(v,m)`. Computing `Dk` and
`∂_y v = Dw + s_y(v−w)` by the chain rule (`Dm=2mv`, `Dv` from (E32), `D=∂_y` on functions of `(y,z)`) and inserting
into (E13), (E12) gives two polynomial identities

    Z_a(v, m) = 0,      Z_b(v, m) = 0

whose coefficients are polynomials in `q` and the jets of `p,s` of order ≤ 3 at `(y,z)`; both are cubic in `v`, and

    Z_a = 16 p_y^2 p_z · m v^3 + c_2 v^2 + c_1 v + c_0,   deg_m c_2 ≤ 3,  c_1 = −16 p_z^3 q^2 s_z^2 · m^5 + (lower),  deg_m c_0 ≤ 5,
    Z_b = 16 p_y p_z^2 q · m^3 v^3 + d_2 v^2 + d_1 v + d_0,
          d_2 = 8 p_z^3 q^2 s_z · m^5 + (lower),  deg_m d_1 ≤ 5,  d_0 = 6 p_z^3 q^3 s_z^3 · m^7 + (lower).

(`relB.py`, `checkB.py`.) The derivation divides by `Δ`, so the identities hold on the open set `Δ≠0`. For fixed
`(y,z)` with `(p_y,p_z)≠(0,0)`, `Δ` vanishes for at most one value of `m>0`; if `x↦m(x,y,z)` is not constant it takes
that value only at isolated `x`, so by continuity `Z_a=Z_b=0` along the whole `u`-orbit over `(y,z)`.

---

## 3. Theorem B

**Theorem B.** Let `(M,g,B,u,Γ)` be a flat QS vacuum tube with `(L_u g)(u,grad ψ)=0` on a neighbourhood of `Γ`.
Then `L_u g=0` on a neighbourhood of `Γ`. (No assumption on the holonomy; of the six flatness equations only the five
of Lemma 4 are used; closedness of the `u`-orbits is used.)

By analyticity either `σ≢0` or `σ≡0` on `U*`.

### 3.1 Case σ ≢ 0

By Lemma 2 the analytic function `G·N(F)·σ` is nonzero on an open dense subset of `U*`. Fix a `u`-orbit through a
point where it is nonzero and a zero-shift chart around it: `p_y p_z s_z ≠ 0` at the base point `(y,z)`. Suppose
`x ↦ m(x) := m(x,y,z)` is not constant. Write `v(x)=v(x,y,z)`. The closed analytic curve `C={(v(x),m(x))}` is an
infinite set in the common zero set of `Z_a, Z_b ∈ ℝ[v,m]` (coefficients frozen at `(y,z)`).

*Step 1: a common factor.* Some irreducible factor `P∈ℝ[v,m]` of `Z_a` vanishes at infinitely many points of `C`,
hence (zeros of the analytic function `x↦P(v(x),m(x))` accumulate on the circle) on all of `C`. `P` and `Z_b` have
infinitely many common zeros and `P` is irreducible, so `P | Z_b` (Bézout). `deg_v P ≥ 1`, otherwise `m(x)` would be
a root of a polynomial for all `x`, i.e. constant.

*Step 2: `deg_v P = 1`.* Let `K` be the field of Puiseux series in `1/m` over `ℂ` (algebraically closed) and `ord` the
degree in `m`. The `deg_v P` roots of `P` in `K` (with multiplicity) are among the roots of `Z_a` and among those of
`Z_b` (both have degree exactly 3 in `v`). By the Newton polygon (upper hull of the points
`(i, ord coefficient of v^i)`; an edge of slope `−θ` and horizontal length `ℓ` gives `ℓ` roots of order `θ`), with
`p_y p_z s_z q ≠ 0` and the data of Lemma 5:

- `Z_a`: points `(3,1), (2,≤3), (1,5), (0,≤5)`: two roots of order exactly `2`, one root of order `≤0`.
- `Z_b`: points `(3,3), (2,5), (1,≤5), (0,7)`: one root of order exactly `2`, two roots of order exactly `1`.

A common root has order `2`, and `Z_b` has exactly one such root, simple. So `P` has one root: `deg_v P=1`.

*Step 3: a scalar autonomous equation.* `P = A_1(m)v − A_0(m)` with `A_1,A_0` coprime; on `C`, `A_1(m(x))≠0` (else
also `A_0(m(x))=0`) and `v(x)=V(m(x))`, `V=A_0/A_1`. By Lemma 5 and `f∂_x m = 2m(v−w)`,

    ∂_x m (x) = g(m(x)),     g(m) := (2m/f)·( V(m) − W_n(V(m),m)/Δ(m) ),

at all `x` with `Δ(m(x))≠0`; `g` is a rational function. Let `[m_-,m_+]` be the range of `m(·)`, `m_-<m_+`. Every
`c∈(m_-,m_+)` is attained at a point with `∂_x m ≥0` (last passage through `c` on the way from a minimum to a
maximum) and at a point with `∂_x m ≤ 0`. So `g(c)=0` for all `c` in the interval except the possible root of `Δ`
and poles; hence `g≡0`, `∂_x m=0` on a dense set of `x`, and `m(·)` is constant. Contradiction.

So `∂_x m=0` on the orbits over an open dense subset of `D*`, hence on `U*`: `L_u g=0`. ∎ (case σ≢0)

### 3.2 Case σ ≡ 0

Now `u`, `B/F`, `N` commute pairwise on `U*`. Let `b̂` be the projection of `B/F` to `D*`; `(b̂,N̄)` is a commuting
frame of `D*`; let `dY, dψ` be the dual coframe (closed forms on `D*`). `Y` is a coordinate on the universal cover of
`D*`, of period `ι_0=∮dY` around the centre (the same on every flux torus), and functions on `D*` are `ι_0`-periodic
in `Y`. In the chart `(x,Y,z)=(χ,Y,ψ)`: `u=∂_x`, `N=∂_z`, `B=F(∂_x+∂_Y)`, i.e. Lemma 3 holds with `f≡1`
(`s≡0`, `q=1/F`) — globally in `Y`. (Equivalently `(χ, ξ=χ−Y, ψ)` is a triply orthogonal system:
`g = dχ^2/F + (m/F)dξ^2 + dψ^2/m`.)

Put `n = 1/m = e^{−2r}`. With `s≡0`, (E23) and (E12) of Lemma 4 become **linear in `n`**:

    (E23)   p_Y n_z − p_z n_Y = −2 p_{Yz} n,
    (E12)   ∂_Y(Dn) + p_Y (Dn + n_Y) = 0,        D = ∂_x + ∂_Y.

(Substitute `w=−n_Y/2n`, `k=−n_z/2n`, `v=−Dn/2n`; (E12) is also the Lamé equation
`∂_χ∂_ξ n = p_Y(∂_χ n − ∂_ξ n)` of the orthogonal system.) Their coefficients do not depend on `x`, so every Fourier
coefficient `n_k(Y,z)` of `n=Σ_k n_k e^{iκ_k x}`, `κ_k=2πk/T`, satisfies them with `∂_x→iκ_k`; each `n_k` is an
analytic function on `D*`.

*Mean mode.* (E12) for `k=0`: `∂_Y(F ∂_Y n_0)=0`, so `∂_Y n_0 = γ(z)/F`; integrating over a period,
`0=γ∮dY/F`, so `n_0=n̄(z)>0`. Then (E23) for `k=0`: `p_Y n̄' = −2p_{Yz} n̄`, i.e. `∂_z(p_Y √n̄)=0`:

    p_Y(Y,z) = θ(Y) μ(z),     μ = n̄^{-1/2} > 0,    θ analytic, ι_0-periodic, θ ≢ 0 (Lemma 2a).

Since `∮p_Y dY=0`, `θ` has a zero `Y_*`, of finite order `j≥1`. Along `Y=Y_*`: `G=2F^2 p_Y=0`; this line is an
integral curve of `N̄≠0` inside `{G=0}⊂D`, on which `F` is a regular parameter; so `p_z(Y_*,z)≠0` for all `z`.

*Nonzero modes.* Fix `k≠0`, `κ=κ_k`, and `z_1`. Near `(Y_*,z_1)`, `(Y,p)` are coordinates. With
`X_p=p_Y∂_z−p_z∂_Y`, (E23) gives `X_p(n_k)=−2p_{Yz}n_k` and `X_p(n̄)=−2p_{Yz}n̄`, so `X_p(n_k/n̄)=0`:
`n_k = a(p) n̄(z)` near `(Y_*,z_1)` with `a` analytic in one variable. Insert in (E12):

    (a''+2a') p_Y^2 + a' p_{YY} + iκ p_Y (a + a') = 0,   i.e.   (a''+2a') θ^2 μ + a' θ' + iκ θ (a+a') = 0.

In the coordinates `(t=Y−Y_*, p)`: `θ=θ_j t^j(1+O(t))`, `θ'=j θ_j t^{j−1}(1+O(t))`, `θ_j≠0`, `μ` bounded. Divide by
`t^{j−1}` and let `t→0` at fixed `p`: `j θ_j a'(p)=0`. So `a'≡0` near `p(Y_*,z_1)`; the equation becomes
`iκ θ(Y) a(p)=0`, so `a≡0` there. Thus `n_k=0` on an open subset of the connected `D*`, so `n_k≡0`.

Hence `∂_x n=0`, i.e. `∂_x m = 0` on `U*`, and `L_u g=0`. ∎ (case σ≡0, and Theorem B)

**Remarks.**
1. *What is used.* Flatness enters through `Ric(e_1,e_1)`, the three mixed components and
   `Ric(e_3,e_3)−Ric(e_2,e_2)` in the frame `(B/|B|, ·, grad ψ/|grad ψ|)`. Closed `u`-orbits enter in Step 1 and
   Step 3 (generic case) and in the Fourier decomposition; the closed direction `τ` on the tori enters only in the
   case `σ≡0` (periodicity in `Y`). The generic case is local over the quotient disk: it shows `∂_x m=0` on any
   single closed `u`-orbit over a point with `G·N(F)·σ≠0`, for any solution of the five equations near that orbit.
2. *Filters of the brief.* The argument is not an order-by-order expansion at the core. It uses three mixed and two
   diagonal curvature components, so it does not apply to the curved models of the component map; on Killing tubes
   hypothesis and conclusion hold trivially.
3. *Embedded or not.* The theorem covers both the metric of a domain in `ℝ^3` and nontrivial holonomy. In `ℝ^3` a
   Killing `u` near an elliptic closed axis is impossible (the brief, Sec. 3: `u` would be a rotation), so:
   **in `ℝ^3` no vacuum field with a normalised witness near an elliptic closed axis with `W≠0` has
   `(L_u g)(u,grad ψ)≡0`** (given the quoted fact).
4. *Geometric reading.* `L_u g` restricted to the plane `B^⊥` is trace-free; `β'=0` says that its principal
   directions are tangent and normal to the flux tori, `α=0` (area condition) that they make 45° with them. So, with
   the shell theorem: on a flat QS vacuum tube that is not Killing, on an open dense set the principal directions of
   the strain are neither aligned with the flux tori nor at 45° to them.

### 3.3 Two complements (proved; not needed for Theorem B)

**Proposition 6 (the case σ≡0 does not occur).** Under the hypotheses of Theorem B, `σ≢0`; i.e. on a flat QS vacuum
tube (Killing or not) the three fields `u`, `B/|B|^2`, `grad ψ/|grad ψ|^2` never commute pairwise near `Γ`.

*Proof.* Suppose `[u,N]=0` (needed for `σ` to be defined as in Section 2; if `[u,N]≠0` there is nothing to prove) and
`σ≡0`. By 3.2, `∂_x m=0`, and by the mean-mode step `n=n̄(z)`: in the chart `(x,Y,z)` of 3.2, `r=r(z)`, so
`v=w=0`, `k=r'(z)`, `Dk=0`, `s≡0`, `q=1/F`. Lemma 4 becomes (`torusB.py` prints this reduction):
(E23) `p_Y k − p_{Yz}=0`; (E13) `p_Y k + p_{Yz}=0`. So `p_{Yz}=0` and `p_Y k=0`; `p_Y` vanishes on no open set
(Lemma 2a) and `k=k(z)`, so `k≡0`: `m≡m_0` constant and `p=C(Y)+d(z)`. Then
(E32) `(1+1/m_0)C'' = m_0 e^{−2p} d''` and (E11) `(1+1/m_0)C'' + m_0 e^{−2p}(d''−2d'^2)=0`. Subtracting,
`d''=d'^2`; and (E32) reads `(1+1/m_0)C''(Y)e^{2C(Y)} = m_0 e^{−2d(z)}d''(z)`, so both sides equal a constant
`c_1`. `C'=p_Y` is `ι_0`-periodic, so `0=∮C''dY = c_1(1+1/m_0)^{-1}∮e^{−2C}dY`, hence `c_1=0`, `C''=0`, `C'` is constant,
and `∮C'dY=∮p_Y dY=0` gives `p_Y≡0`, i.e. `G≡0`, contradicting Lemma 2a. ∎

**Proposition 7 (the strain on the axis).** Let `θ_0` be a constant and suppose `cos 2θ_0·β' = sin 2θ_0·α` on `U*`
(`θ_0=0`: hypothesis of B; `θ_0=π/4`: the area condition; in general: the principal strain directions make the
constant angle `θ_0` with the flux tori). Then `L_u g=0` at every point of `Γ`, and therefore
`|grad F|^2`, `g(grad F,grad G)`, `|grad G|^2` are constant on `Γ`; in particular the curvature
`κ=|grad F|/(2F)` of `Γ` is constant. No flatness is used.

*Proof.* `S=L_u g` is analytic on `U`, trace-free, `S(B,·)=0`. Fix `x_0∈Γ`, let `Π` be the normal plane of `Γ` at
`x_0`, and `S_0=S(x_0)|_Π`, symmetric and trace-free: `S_0=((a,b),(b,−a))` in an orthonormal basis of `Π`. Let `H` be the
Hessian of `ψ` at `x_0` on `Π` (definite). Along `t↦exp_{x_0}(tξ)`, `ξ∈Π` a unit vector, `grad ψ = tHξ+O(t^2)`, so
`e_3→e(ξ)=Hξ/|Hξ|`, `e_2=e_3×e_1→e(ξ)×e_1(x_0)`, and `ξ↦e(ξ)` is onto the unit circle of `Π`. Hence for every unit
`e=(cos φ,sin φ)∈Π`: `cos 2θ_0·S_0(Je,e) = sin 2θ_0·S_0(e,e)`, `J` a fixed rotation of `Π` by ±90°. With
`S_0(e,e)=a cos 2φ+b sin 2φ`, `S_0(Je,e)=±(b cos 2φ−a sin 2φ)` this is a pair of linear equations for `(a,b)` with
determinant `cos^2 2θ_0+sin^2 2θ_0=1`; so `S_0=0`. For `u`-invariant functions `φ_1,φ_2`:
`u(g(grad φ_1,grad φ_2)) = −S(grad φ_1,grad φ_2)`, which vanishes on `Γ`; `Γ` is a `u`-orbit. Finally
`∇_B B=½grad F` and `G=0` on `Γ` give `κ=|grad F|/(2F)` there. ∎

So each of the two hypotheses (and every constant-angle hypothesis in between) forces, from the axis alone, the
constancy of the three numbers that a non-Killing tube would have to vary along `Γ`; the brief's record says that
near-axis solutions of levels ≤ 5 with constant curvature on an arc are Killing. For `θ_0∉{0,π/4}` the
constant-angle hypothesis forces `u` Killing near `Γ` in the generic branch: Theorem C in Section 3.5.

### 3.4 Shells without an axis (proved)

The generic case of the proof is local over the quotient surface, and the axis entered only through Lemma 2(b). So:

**Setting (flat QS vacuum shell).** `(M,g)` a connected flat analytic 3-manifold; `B`, `u` analytic vector fields
satisfying items 1–2 of the statement; every `u`-orbit closed and `M → Q=M/u` a circle bundle over a surface; the
closed `u`-invariant 1-form `ω=μ(B,u,·)` (locally `dψ`) nowhere zero; `dF∧dG ≢ 0`. Define `N=ω^♯/|ω|^2`,
`e_3=ω^♯/|ω|`, `α`, `β'`, `σ` as in Section 1 (Lemma 1 and the definition of `σ` are local and need no axis).

**Theorem B′.** On a flat QS vacuum shell with `β'≡0`, i.e. `(L_u g)(u,ω^♯)=0`:
(a) if `σ≢0`, then `L_u g=0` on `M` (no compactness of the flux surfaces is needed);
(b) `σ≡0` is impossible if the leaves of `ker ω` are compact tori and `dF∧dG≠0` on `M`.

So on a shell of flux tori with `dF∧dG≠0` the hypothesis of Question B forces `u` Killing, with or without an axis.

*Proof.* (a) `G≢0` because `dF∧dG≢0`. If `N(F)≢0`, Section 3.1 applies verbatim on the orbits over the open dense set
`G·N(F)·σ≠0`. If `N(F)≡0`, then in every zero-shift chart `p_z≡0`, so `p_yz=p_zz=p_yyz=p_yzz=0`, `Δ=−2p_y^2≠0` where
`G≠0`, and Lemma 5 gives (exact computation, `checkB.py` part 4), with `A:=4p_y^2(p_y^2+p_y s_y−p_yy)`,

    Z_a = −36 p_y^3 s_z · m v^2 + c_1 v + c_0,     deg_m c_1 ≤ 1,   c_0 = −5 p_y^3 q s_z^3 · m^3 + (lower),
    Z_b = A · m v^2 + d_1 v + d_0,                  d_1 = 24 p_y^3 q s_z^2 · m^3 + (lower),   deg_m d_0 ≤ 3.

Fix an orbit over a point with `p_y s_z≠0` and suppose `m` is not constant on it. Step 1 of 3.1 gives an irreducible
common factor `P` of `Z_a, Z_b` with `deg_v P≥1`. Newton polygons at `m→∞`: `Z_a` has the points `(2,1),(1,≤1),(0,3)`,
so both its roots have order exactly `1`; `Z_b` has `(2,1),(1,3),(0,≤3)` if `A≠0` (roots of order `2` and `≤0`) and is
linear in `v` with a root of order `≤0` if `A=0`. No root is common: contradiction. So `∂_x m=0` on an open dense set.

(b) Section 3.2 and Proposition 6 use only: the flux tori are compact (periodicity in `Y`), `G≢0`, and
`p_z(Y_*,z_1)≠0` at one point of the curve `Y=Y_*`, which holds because `(F,G)` is a local chart of `Q` there
(`dF∧dG≠0`), the curve lies in `{G=0}` and `N̄≠0` is tangent to it. ∎

### 3.5 Theorem C: a strain angle that is constant along the `u`-orbits (proved in the generic branch; local)

Where `L_u g≠0`, let `θ` be the angle between a principal direction of `L_u g|_{B^⊥}` and the flux torus;
`tan 2θ = β'/α`. Theorem B is the case `θ≡0`, the shell theorem the case `θ≡π/4`. The method of 3.1 extends to every
hypothesis "`β' = t α` with `t` a `u`-invariant function", i.e. "`θ` is constant along each `u`-orbit", and for
`t≢0` it becomes purely local (no closed orbits, no axis, no tori).

**Lemma 8.** Let `X = B − F u` (tangent to the flux surfaces, `g(X,B)=0`, `|X|^2=F|grad ψ|^2`) and, for a function `t`
with `u(t)=0`,

    N_t := N − (t / (|B| |grad ψ|^2)) X .

Then `[u,N_t] = (β' − tα) X/(|B||grad ψ|^2)`. So `β'=tα` iff `N_t` commutes with `u`. (`t=0`: Lemma 1.)

*Proof.* `u=B/F+c_u e_2` and `dψ=μ(B,u,·)` give `|grad ψ|^2=μ(B,u,grad ψ)=√F c_u|grad ψ|`, so `c_u=|grad ψ|/√F>0` and
`X=−Fc_u e_2=−√F|grad ψ| e_2`. By the proof of Lemma 1, `[u,N]=−β'e_2/|grad ψ| = β'X/(√F|grad ψ|^2)` and
`u(|grad ψ|^{-2})=α|grad ψ|^{-2}`; `[u,X]=0`, `u(F)=u(t)=0`. ∎

`N_t(ψ)=1`, `N_t(χ)=0` (as `X(χ)=X(ψ)=0`), so as in Section 1 there is a function `σ_t` with
`[N_t, B/F] = σ_t (u − B/F)`.

**Theorem C.** Let `g` be a flat analytic metric on a connected open set `V`, `B`, `u` analytic vector fields on `V`
with items 1–2 of the statement, `μ(B,u,·)=dψ≠0` on `V`. Let `t` be an analytic function on `V` with `u(t)=0`,
`t≢0`, and suppose `β' = t α` on `V`. If `σ_t≢0` and `G=B(|B|^2)≢0`, then `L_u g=0` on `V`.

**Corollary.** *If on a flat QS vacuum tube the principal strain directions make a constant angle
`θ_0∉{0,π/4}` (mod `π/2`) with the flux tori, and `σ_t≢0` for `t=tan 2θ_0`, then `u` is Killing.* (`G≢0` by Lemma 2a.
More generally the angle may be any analytic function constant along the `u`-orbits.) *For a constant angle `θ_0`
and `σ_t≡0`, `u` is still Killing unless `N_t(|B|^2)≡0`, or `|B|^{-1/2}` is affine in `ψ` along the integral curves of
`N_t`, or `|B|^{-1/4}` is* (Addendum below).

*Proof of Theorem C.* Near a point of `V` take the shell chart of Section 4.2, `(x,y,z)=(χ,τ,ψ)` with `τ` a local
function with `B(τ)=1`, `u(τ)=0`; the metric is `dx^2/F+(m/F)(dx−Fdy+Fc dz)^2+dz^2/m` (the inverse metric is fixed
by `g^{xx}=F`, `g^{xy}=B(τ)=1`, `g^{xz}=0`, `g^{zz}=m`, `g^{yz}=mc` and the determinant `1`, as in Lemma 3;
`checkC.py` (1)). Here `X=∂_y`, `N=∂_z+c∂_y`, `N_t=∂_z+(c−te^{−p}/m)∂_y`, so by Lemma 8 the hypothesis is

    c = c_0(y,z) + t(y,z) e^{−p}/m ,

and the only unknown that depends on `x` is `m`. Put `E=e^{−p}`, `T=1+t^2`, `P=p_z+c_0p_y=N_t(F)/2F`,
`S=∂_yc_0+2P`; from `[N_t,B]=2PB−SX` one finds `σ_t=S`. Notation `v=Dr`, `w=r_y`, `k=Nr` as in 4.2.

*Step 1.* With `c_y, Dc, Nc` computed from the formula for `c` (`Dm=2mv`, `m_y=2mw`, `Nm=2mk`), and `Dv` taken from
(E32g) wherever it occurs (it occurs in `Dσ_1`), `m·`(E11g) and (E23g) are two relations of first order in `m`,
**linear in `(w,k)`**, with determinant

    Δ = 2T ( F m^2 P^2 − T p_y^2 ),

so `w=W/Δ`, `k=K/Δ` with `W,K` polynomial in `v` and Laurent in `m`.

*Step 2.* As in Lemma 5: `D` of the two relations gives `Dw, Dk`; inserting into (E13g) and (E12g) (with
`∂_yv=Dw+2p_y(v−w)` and `N(Dc)=D(Nc)+2P_1Dc−σ_1c_y`) gives `Z_a(v,m)=Z_b(v,m)=0` on `{Δ≠0}`, both cubic in `v`,
Laurent in `m`, with coefficients polynomial in `t`, `E^{±1}` and the jets of `p,c_0,t` at `(y,z)`
(`angleC.py`, `angleC_sym.py`; 3571 and 4573 terms).

*Step 3 (exact computation, `checkC.py`).* The degrees in `m` of the coefficients of `v^3,…,v^0` are `[3,5,6,7]` for
`E^5mZ_a` and `[4,5,6,7]` for `E^6Z_b`, and the coefficients on the upper edges are

    E^5 m Z_a :  v^3m^3: −16 p_y t P^2 T^3 E^4,   v^2m^5: −16 t S E^2 T^2 P^3,   v m^6: 16 E S^2 T^2 P^3,   m^7: −4 t T P^3 S^3,
    E^6 Z_b   :  v^3m^4: 16 t E^3 P^3 T^3,   v^2m^5: 8 (3t^2+1) S E^2 T^2 P^3,   v m^6: −36 t E S^2 T^2 P^3,   m^7: 2 (5t^2+3) T P^3 S^3

(no derivative of `t` enters). By analyticity either `P≢0` or `P≡0` on the chart.

*Case `P≢0`.* Fix `(y,z)` with `tPS≠0`. Newton polygons at `m→∞` (as in 3.1, `K` the Puiseux
field): for `Z_b` the four points `(3,4),(2,5),(1,6),(0,7)` lie on one edge of slope `−1` with nonzero end
coefficients: all three roots have order exactly 1, `v=λm+…`, and `λ=μS/E` with `q_b(μ)=0`,

    q_b(μ) = 8tT^2 μ^3 + 4(3t^2+1)T μ^2 − 18tT μ + (5t^2+3).

For `Z_a` the points `(2,5),(1,6),(0,7)` form an edge of slope `−1` and the point for `v^3` lies strictly below its
line: exactly two roots of order 1, with `λ=μS/E`, `q_a(μ)=0`,

    q_a(μ) = 4tT μ^2 − 4T μ + t,

and the remaining root (if `Z_a` has degree 3) of order `≥2`. Now

    t q_b − (2Tt μ + 5t^2+3) q_a = 12 T μ ,      q_a(0) = t ≠ 0,

so `q_a, q_b` have no common root. A common root of `Z_a, Z_b` in `K` would have order 1 and a leading coefficient
that is a common root of the two edge polynomials. Hence `Z_a, Z_b` have **no common root in `K`**: they have no
common factor of positive degree in `v`.

*Case `P≡0`* (`N_t(F)≡0`). Then `c_0=−p_z/p_y` where `p_y≠0`, `S=J/p_y^2` with `J:=p_zp_yy−p_yp_yz`, `Δ=−2T^2p_y^2`, and
after this substitution (`checkC.py` (4)) the degrees in `m` of the coefficients of `v^3,…,v^0` are `[1,2,3,4]` for both
relations, with the coefficients (up to a common monomial factor in each line)

    Z_a :  v^3m: −16 t E^3 T^4 p_y^6,    v^2m^2: 36 J E^2 p_y^4 T^4,     v m^3: −24 t E p_y^2 J^2 T^3,        m^4: 5 J^3 T^3,
    Z_b :  v^3m: 16 t^2 E^3 T^4 p_y^6,   v^2m^2: −60 t J E^2 p_y^4 T^4,  v m^3: 24 (2t^2+1) E p_y^2 J^2 T^3,   m^4: −11 t J^3 T^3.

Fix `(y,z)` with `t p_y J≠0` (possible because `t≢0`, `G≢0`, `σ_t≢0`). For both relations the four points lie on
one edge of slope `−1`: all roots have order 1, `λ=νJ/(Ep_y^2)`, with `q_a'(ν)=0` resp. `q_b'(ν)=0`,

    q_a' = −16tT ν^3 + 36T ν^2 − 24t ν + 5,      q_b' = 16t^2T ν^3 − 60tT ν^2 + 24(2t^2+1) ν − 11t,
    t q_a' + q_b' = −6 q_a(ν),      t q_a' + (4tν − 5) q_a(ν) = 20 ν,      q_a(ν) = 4tTν^2 − 4Tν + t.

A common root of `q_a', q_b'` is a root of `q_a`, hence `ν=0`, but `q_a(0)=t≠0`. Again no common root in `K`.

*Step 4.* So the common zeros `(v,m)∈ℝ^2`, `m>0`, of `Z_a,Z_b` (coefficients frozen at `(y,z)`) have their
`m`-coordinates in a finite set (the zeros of the content `gcd(Z_a,Z_b)∈ℝ[m]` and of the resultant in `v` of the
cofactors). Let `x` run over an interval on which `(x,y,z)∈V`. If `m(·,y,z)` were not constant there, it would avoid
the (at most one) positive zero of `Δ` except at isolated points, `Z_a=Z_b=0` would hold along the interval by
continuity, and `m` would take values in a finite set: contradiction. So `∂_xm=0` on an open dense set of
the chart (`tPS≠0`, resp. `tp_yJ≠0`), hence `α=0`, `β'=tα=0` there and, by analyticity, `L_ug=0` on `V`. ∎

**Remarks.**
1. *Checks.* `flatcheckC.py`: on the flat Killing example of `flatcheck.py`, written in the shell chart, with
   `c_0:=c−te^{−p}/m` for several constant and non-constant `t`, the two first-order relations, `w=W/Δ`, `k=K/Δ` and
   `Z_a=Z_b=0` hold exactly. With `t=0` the construction reproduces, in a different chart, the Newton data of
   Lemma 5 (`python3 angleC.py 1 0`). At random rational jets `gcd(Z_a,Z_b)=1` (Singular). The Killing example
   cannot detect an error in a term that vanishes when `∂_χ m=0`; for that, `numcheckC.py` compares every building
   block (`L_1, L_2, Ψ`, (E13g), (E12g), `D(L_1)`, `D(L_2)`) with a finite-difference Ricci tensor for arbitrary
   `χ`-dependent `m`; the remaining step from these to `Z_a,Z_b` is exact linear algebra, redone independently at
   random rational points by `pointCD.py` (for the relations of Theorem C and of Theorem D). Note
   `L_2 = √F [Ric(e_2,e_3) − (t/2)(Ric(e_3,e_3)−Ric(e_2,e_2))]`: the mixed component in the frame rotated by the
   strain angle.
2. *What Theorem C says about Question A.* For each `u`-orbit, `x↦(1/m, c)` (equivalently `(|grad ψ|^{-2}, N(τ))`)
   is a closed curve in the plane; `u` is Killing iff all these curves are points. In the unknowns `(lam, b)` of the
   brief's shell chart (`lam=|u|^2`, `m=F·lam−1`, `b=g^{τψ}=cm`) the hypothesis `c=c_0+tE/m` reads
   `b = c_0·(F·lam−1) + t/|B|`: **`b` is an affine function of `lam` along each `u`-orbit**, with `u`-invariant
   coefficients. Every non-vertical line in the `(lam,b)`-plane is of this form; the lines through the point
   `(lam,b)=(1/F,0)` are `t=0` (Theorem B), the vertical lines are the area condition (shell theorem). The shell theorem excludes
   vertical segments, Theorem B horizontal ones, Theorem C (outside its degenerate branches) every slanted segment
   `c=c_0+tE/m`: **on a non-Killing tube the strain angle must vary along the `u`-orbits; the closed curve `(1/m,c)`
   is not contained in a straight line.** (Its signed area appears in the Codazzi identity of 4.3.) Locally, where `∂_χm≠0`, one can always
   write `c=Φ(1/m,y,z)`; then `Z_a,Z_b` have coefficients depending on the unknown function `Φ` and its derivatives,
   and an asymptotic regime is available only if `Φ` continues to `1/m=0` (Theorems D, D′ in 3.6). For a closed
   curve that encloses area nothing guarantees this: that is where the method stops.
3. *Theorem B without closed orbits, generically.* In 3.1 the order-2 roots have the leading coefficients `λ` with
   `16p_y^2p_zλ^2+4p_z^2q(p_ys_z−p_yp_z+p_yz)λ−16p_z^3q^2s_z^2=0` for `Z_a` and `λ=−p_zqs_z/(2p_y)` for `Z_b`
   (`checkB.py` part 5); they agree only if `7p_ys_z−p_yp_z+p_yz=0`. So if `7σ−N(p)+N(log|p_y|)≢0`, the relations
   `Z_a,Z_b` of Lemma 5 are coprime and Theorem B holds locally, without closed orbits (Step 4 above replaces
   Steps 1–3 of 3.1). Closed orbits are needed only on the locus where that function vanishes identically.
4. *The branch `σ_t≡0` for `t≢0`* (then `u`, `B/F`, `N_t` commute; for `t=0` this is 3.2 and Proposition 6) is
   treated in the Addendum below when the `u`-orbits are closed, up to three explicit sub-branches.

5. *Filters of the brief.* As for Theorem B (Remark 2 of Section 3): Theorems C, D, D′, Proposition E and the Addendum use the
   same five curvature components (three mixed, two diagonal), so they say nothing about the curved models; on
   Killing tubes hypothesis and conclusion hold trivially (and `flatcheckC.py`, `flatcheckD.py` test the relations
   on a flat Killing example). None of them expands at the core: the asymptotic regime is `|grad ψ|→∞` in the
   coefficient field of the relations (resp. at complex times of the flow of `u`), with the planar data frozen at a
   point away from the axis.

**Addendum to Theorem C (the branch `σ_t≡0`, closed orbits).** Let `g,B,u,t` be as in Theorem C (`t≢0`, `β'=tα`,
`G≢0`) with `σ_t≡0`, and suppose that the `u`-orbits in `V` are closed (as on a flat QS vacuum tube, or on a shell
of flux tori as in 3.4). Let `P=N_t(F)/2F`. If none of the three `u`-invariant functions

    P,        2N_t(P) − P^2,        P·N_t(t) − t·(4N_t(P) − P^2)

vanishes identically, then `L_ug=0` on `V`. (With `F^{-1/4}=e^{−p/2}`: `2N_t(P)−P^2=−4F^{1/4}N_t^2(F^{-1/4})`, so the second
condition says that `|B|^{-1/2}` is not an affine function of `ψ` along the integral curves of `N_t`; for constant
`t` the third says the same for `|B|^{-1/4}`.)

*Proof.* In the shell chart `σ_t=S=∂_yc_0+2P`. Exact computation (`poleS.py`): after the substitution
`∂_yc_0=−2(p_z+c_0p_y)` (and its derivatives) the degrees in `m` of the coefficients of `v^3,…,v^0` are `[2,3,4,4]` for
`Z_a` and `[4,4,5,5]` for `Z_b`, with the coefficients

    Z_a :  v^3m^2: −16 p_y t P^2 T^3/E,      v m^4: −4 (2N_t(P) − P^2) T^2 P^3/E^4,
    Z_b :  v^3m^4: 16 t P^3 T^3/E^3,         v m^5: −4 (P N_t(t) − t(4N_t(P) − P^2)) T^2 P^3/E^5.

Fix `(y,z)` where `t p_y P` and the two other functions are nonzero, and a closed `u`-orbit over it (the chart
`(χ,τ,ψ)`, with `χ` taken modulo its period, covers a neighbourhood of the whole orbit, `τ` being a `u`-invariant
local function; the jets of `p,c_0,t` are constant on the orbit; `Z_a,Z_b` are multiplied by a power of `m` to make
them polynomials). Newton polygons at `m→∞`: for `Z_a` the points `(3,2),(2,≤3),(1,4),(0,≤4)` give
two roots of order exactly `1` and one of order `≤0`; for `Z_b` the points `(3,4),(2,≤4),(1,5),(0,≤5)` give two roots
of order exactly `½` and one of order `≤0`. So `Z_a,Z_b` have at most one common root in `K`: a common factor has
degree at most `1` in `v`. If `m` were not constant on the orbit, Step 1 of 3.1 would give a common irreducible
factor of degree `≥1`, hence `=1`, in `v`, and Step 3 of 3.1 (with `F∂_xm=2m(v−w)`, `w=W/Δ`, `Δ=2T(Fm^2P^2−Tp_y^2)`) a
scalar autonomous equation `∂_xm=g(m)` on the closed orbit, which forces `m` to be constant. So `∂_xm=0` over an open
dense set, and `L_ug=0`. ∎

Open sub-branches of `σ_t≡0`: `P≡0` (then also `∂_y(p_z/p_y)≡0`); `N_t^2(|B|^{-1/2})≡0`;
`P N_t(t)≡t(4N_t(P)−P^2)`.

### 3.6 Theorem D: strain curves that are graphs over `1/m`, analytic at `1/m=0` (proved; local)

**Theorem D.** In the setting of Theorem C, in a shell chart, suppose that

    c = Φ(1/m, y, z)

where `Φ(n,y,z)` is analytic on an open set `Ω⊂ℂ×ℝ^2` (holomorphic in `n`), real for real `n`, and for every `(y,z)`
the slice `Ω_{(y,z)}⊂ℂ` is connected and contains `0` and the values of `1/m` over `(y,z)`. Put `c_0=Φ(0,y,z)`,
`t=e^{p}∂_nΦ(0,y,z)`, `P=p_z+c_0p_y`, `S=∂_yc_0+2P`. If `t≢0` and `S≢0` (and `G≢0`), then `L_ug=0`.

Examples: `Φ` a polynomial of any degree in `n=1/m` with `u`-invariant coefficients, or entire in `n`. `Φ` affine is
Theorem C (`S=σ_t`). So the strain curve `x↦(1/m,c)` of a non-Killing solution is not contained in the graph of
such a function either.

*Proof.* (i) *Cubic `Φ`.* For `Φ=c_0+tEn+c_2n^2+c_3n^3` with arbitrary analytic `c_0,t,c_2,c_3` of `(y,z)`, Steps 1–2 of
Theorem C go through word for word (`angleD.py`, which is `angleC.py` with this `c`; `angleD_sym.py 2`): the two
first-order relations are linear in `(w,k)`, and one gets `Z_a^{(3)},Z_b^{(3)}`, Laurent polynomials in `(v,m)` with
coefficients polynomial in `E^{±1}` and the jets of `p,c_0,t,c_2,c_3` (82368 and 124332 terms). Exact computation
(`checkD.py`): the determinant does not contain `v`,

    Δ = 2 (1 + F m^2 φ_1^2) [ F m^2 (P_1 − p_y φ_1)^2 − p_y^2 (1 + F m^2 φ_1^2) ],     φ_1 = n ∂_nΦ,   P_1 = p_z + c p_y

(a formula valid for every `Φ`, by the same hand computation as in Theorem C: `A_11=−2p_y−2Fm^2P_1φ_1`,
`A_12=2Fm^2(P_1−p_yφ_1)`, `A_21=−P_1(1+Fm^2φ_1^2)`, `A_22=p_y(1+Fm^2φ_1^2)`), so `Δ=2TFP^2m^2+(lower)`; and the terms
of top total degree in `(v,m)` of `Z_a^{(3)}` and `Z_b^{(3)}` are exactly those of Step 3 of Theorem C; they contain
neither `c_2,c_3` nor derivatives of `t`.

(ii) *General `Φ`.* The construction uses `Φ` only through the `D`-, `∂_y`-, `N`-derivatives of `c` up to order 3.
These are polynomials in `v,w,k,Dw,Dk` and the functions `φ_b^{(i,j)}:=n^b∂_n^b∂_y^i∂_z^jΦ`, `0≤b≤3`, because
`Dn=−2vn`, `∂_yn=−2wn`, `Nn=−2kn` give `Dφ_b^{(i,j)}=φ_b^{(i+1,j)}−2v(bφ_b^{(i,j)}+φ_{b+1}^{(i,j)})` and the analogues
for `∂_y` and `N` (with `N=∂_z+φ_0∂_y`). So there are universal polynomials `𝒵_a,𝒵_b` in `v,m^{±1},E^{±1}`, the jets
of `p` and the `φ_b^{(i,j)}` with `Z_a=𝒵_a(φ)`, `Z_b=𝒵_b(φ)` for every `Φ`. For a cubic,
`φ_b^{(i,j)}=Σ_{a=b}^{3}(a!/(a−b)!) n^a ∂^{(i,j)}c_a` (`c_1=tE`; the jets of `c_1` and of `t` determine each other): for
each `(i,j)` a triangular linear relation, invertible for `n≠0`, between `(φ_0,…,φ_3)^{(i,j)}` and the jets
`∂^{(i,j)}(c_0,…,c_3)`, which in (i) are independent symbols. Hence for general `Φ` the relations are `Z_a=Z_a^{(3)}`, `Z_b=Z_b^{(3)}` with every symbol `∂^{(i,j)}c_a`
replaced by the function `ĉ_a^{(i,j)}(n)` obtained by solving this triangular system for the actual `φ_b^{(i,j)}`
(a pointwise algebraic substitution, made after all differentiations). Explicitly, with `Φ_b=∂_n^b∂_y^i∂_z^jΦ`:
`ĉ_3=Φ_3/6`, `ĉ_2=(Φ_2−nΦ_3)/2`, `ĉ_1=Φ_1−nΦ_2+n^2Φ_3/2`, `ĉ_0=Φ_0−nΦ_1+n^2Φ_2/2−n^3Φ_3/6` (the coefficients of the
cubic Taylor polynomial of `Φ` at `n`, re-expanded at `0`). The `ĉ_a^{(i,j)}` are analytic on `Ω_{(y,z)}` including
`n=0`, with `ĉ_a^{(i,j)}(0)=∂^{(i,j)}c_a`, `c_a:=∂_n^aΦ(0)/a!`.
(Check, `substD.py`: for a quartic `Φ` the relations computed directly agree exactly, at `m=1/n_0` and identically
in `v`, with the cubic relations evaluated at these re-expanded jets; random rational jets, several `n_0`.)
So, for fixed `(y,z)`: `Z_a,Z_b` are polynomials in `v` whose coefficients are analytic on `Ω_{(y,z)}∖{0}` and
meromorphic at `n=0`, and the terms of top total degree of their Laurent expansions in `m=1/n` are those of Step 3
(replacing `ĉ(n)` by `ĉ(0)` changes only terms of lower degree).

(iii) *Case `P≢0`.* Fix `(y,z)` with `tPS≠0` and suppose `m(·,y,z)` is not constant on an `x`-interval. Then `n=1/m`
fills an interval `I_n⊂(0,∞)`, and for `n∈I_n` outside the zero set of `Δ` (a function of `n` alone, analytic on
`Ω_{(y,z)}∖{0}` with a pole of order 2 at `0`, so its zeros are isolated), `Z_a,Z_b` have the common root `v(x)`. So the
resultant `R(n)` of `Z_a,Z_b` with respect to `v` (formal degree 3) vanishes on `I_n`, hence on the connected set
`Ω_{(y,z)}∖{0}`, hence as a Laurent series at `n=0`. The coefficient of `v^3` in `Z_b` is not zero there (its top term
is `16tE^3P^3T^3m^4/E^6`), so `Z_a,Z_b` have a common root in the field of Puiseux series in `n`. By (ii) and Step 3 of
Theorem C (which uses only the terms of top total degree: all roots of `Z_b` have order 1 with `q_b(μ)=0`, the roots
of order 1 of `Z_a` have `q_a(μ)=0`, and `q_a,q_b` are coprime because `T=1+t^2>0`, `t≠0`) this is impossible.

*Case `P≡0`.* Then `c_0=−p_z/p_y`, `S=J/p_y^2` with `J=p_zp_yy−p_yp_yz` as in Theorem C. Exact computation (`poleP.py`): after the substitution
`c_0=−p_z/p_y` the coefficients of `v^3,…,v^0` in `Z_a^{(3)}` (in `Z_b^{(3)}`) have `m`-degrees `[0,1,2,3]` (resp.
`[1,2,3,4]`), three less than without it, `Δ=−2T^2p_y^2+(lower)`, and the top coefficients are exactly those of
Theorem C, case `P≡0` (no `c_2,c_3`, no derivatives of `t`). For general `Φ`, `ĉ_0^{(i,j)}(n)=∂^{(i,j)}c_0+O(n^4)`
(the Taylor cubic of `N^4` at `n` is `N^4−(N−n)^4`, so `ĉ_a(n)=c_a+O(n^{4−a})`); a coefficient of `Z^{(3)}` that vanishes
identically on `c_0=−p_z/p_y` therefore becomes `O(n^4)`, which lies below the new top degree. So the terms of top
total degree of `Z_a,Z_b` are those of Theorem C, case `P≡0`: at a point with `tp_yJ≠0` all roots of both have order
1, and `q_a',q_b'` are coprime. The argument with the resultant applies as before (`Δ→−2T^2p_y^2≠0` as `n→0`, so
`Δ≢0`; the coefficient of `v^3` in `Z_b` has the top term `16t^2p_y^3T^4m`).

So `∂_xm=0` over an open dense set of `(y,z)`; then `c=Φ(1/m,y,z)` does not depend on `x` either, and `L_ug=0`. ∎

**Theorem D′ (poles of `|grad ψ|^2` along complexified `u`-orbits).** In the setting of Theorem C, in a shell chart
`I×U∋(x,y,z)`, suppose that `1/m` and `c` extend to analytic functions on `W×U`, holomorphic in `x∈W`, where `W⊂ℂ` is
open, connected and contains the interval `I`. Suppose `1/m` has a simple zero at `x_*∈W` for `(y,z)=(y_0,z_0)`.
Near `(x_*,y_0,z_0)` write `c=Φ_*(1/m,y,z)` (possible because `∂_x(1/m)≠0` there; `Φ_*` is holomorphic at `n=0`,
complex valued) and put `c_0=Φ_*(0,·)`, `t_*=e^{p}∂_nΦ_*(0,·)`, `c_2=∂_n^2Φ_*(0,·)/2`, `P_*=p_z+c_0p_y`,
`S_*=∂_yc_0+2P_*`. Then

    (a)   (1+t_*^2) P_* S_* = 0     at (y_0,z_0);
    (b)   if 1+t_*^2 ≡ 0 near (y_0,z_0), then   c_2 P_* S_* = 0   at (y_0,z_0);
    (c)   if P_* ≡ 0 near (y_0,z_0), then   (1+t_*^2) S_* = 0   at (y_0,z_0);
    (d)   if S_* ≡ 0 near (y_0,z_0) and t_*(1+t_*^2)P_* ≠ 0 at (y_0,z_0), then B(1/m) = 0 at the pole
          (B is tangent to the pole locus {1/m=0}).

Since the simple zero persists for nearby `(y,z)`, one of the following holds identically near `(y_0,z_0)`:

    S_* ≡ 0,      or      t_* ≡ ±i  and  c_2 ≡ 0,      or      t_* ≡ ±i  and  P_* ≡ 0.

(From (a), one of `1+t_*^2`, `P_*`, `S_*` vanishes identically; if `P_*≡0≢S_*`, (c) gives `t_*≡±i`; if `1+t_*^2≡0` and
`P_*S_*≢0`, (b) gives `c_2≡0`.)

*Proof.* The flatness equations of 4.2 are identities between analytic functions on `I×U`; by the identity theorem
in `x` (for each `(y,z)`, `W` minus the zeros of `1/m` is connected and contains `I`) they hold on `W×U` where
`1/m≠0`. Near `(x_*,y_0,z_0)`, `(n,y,z)` with `n=1/m` is a chart and `c=Φ_*(n,y,z)`. Steps 1–2 are algebra
and the chain rule, so on `{n≠0, Δ≠0}` the function `v=Dm/2m` is a common root of `Z_a,Z_b` formed with `Φ_*`. Here
`v=−Dn/(2n)` and `Dn` is holomorphic, so at `(y,z)=(y_0,z_0)`

    v = λ m + O(1)   (n→0),      λ = −(Dn)(x_*)/2 ∈ ℂ      (λ=0 is allowed).

By part (ii) of the proof of Theorem D (which did not use reality), `Z_a=Z_a^{(3)}(ĉ(n))`, `Z_b=Z_b^{(3)}(ĉ(n))`, with
`ĉ_a^{(i,j)}(n)=∂^{(i,j)}c_a+O(n^{4−a})` (the Taylor cubic of `N^4` at `n` is `N^4−(N−n)^4`).

(a) Let `T_*=1+t_*^2`, and suppose `T_*P_*S_*≠0` at `(y_0,z_0)`. Then `Δ=2T_*FP_*^2m^2+O(m)≠0` for small `n≠0`. The
coefficient of `v^i` in `Z_a` (in `Z_b`) is `O(m^{d_i})` with `(d_3,…,d_0)=(2,4,5,6)` (resp. `(4,5,6,7)`), and the
coefficients of `m^{d_i}` are those of Step 3 (`checkD.py`). Inserting `v=λm+O(1)`, the coefficient of `m^6` in
`Z_a` and of `m^7` in `Z_b` must vanish:

    −(4T_*P_*^3S_*/E^5) [ 4t_*T_*E^2λ^2 − 4T_*ES_*λ + t_*S_*^2 ] = 0,
    (2T_*P_*^3/E^6) [ 8t_*T_*^2E^3λ^3 + 4(3t_*^2+1)T_*E^2S_*λ^2 − 18t_*T_*ES_*^2λ + (5t_*^2+3)S_*^3 ] = 0,

i.e. `q_a(μ)=q_b(μ)=0` for `μ=λE/S_*`. By `t q_b−(2Ttμ+5t^2+3)q_a=12Tμ` this forces `μ=0`, then `q_a(0)=t_*=0`, and
then `q_b(0)=3≠0`. Contradiction. (Because the order of `v` at the pole is known, `t_*≠0` is not needed here.)

(b) Let `t_*≡±i` near `(y_0,z_0)` (so the derivatives of `t_*` vanish there) and suppose `c_2P_*S_*≠0` at `(y_0,z_0)`.
Exact computation (`poleD.py`: `Z^{(3)}` with the derivatives of `t` set to zero, reduced with `t^2=−1`): `Δ=8tc_2P^2E^{−3}m+O(1)`, the
coefficients of `v^3,…,v^0` in `Z_b^{(3)}` have `m`-degrees `[1,3,4,6]`, and the coefficient of `v^0m^6` is
`−16tc_2P^3S^3E^{−7}`. For general `Φ_*`: `Δ=2(1+Fm^2φ_1^2)[…]` with `1+Fm^2φ_1^2=4t_*c_2n/E+O(n^2)`, so again
`Δ=8t_*c_2P_*^2E^{−3}m+O(1)≠0`; and in `Z_b^{(3)}(ĉ(n))` the symbols for the jets of `t` are replaced by functions that
differ by `O(n^3)` from (`±i`, `0`, `0`, …), the other symbols by functions that differ by `O(n)` from the jets of
`c_0,c_2,c_3`. A coefficient of `v^im^d` that vanishes identically when `t=±i` with vanishing derivatives therefore
becomes `O(n^3)`; since `d≤(4,5,6,7)`, this affects degrees `≤(1,2,3,4)` only. So the coefficient of `v^i` in `Z_b` is
`O(m^{e_i})` with `(e_3,…,e_0)=(1,3,4,6)`, and the coefficient of `v^0m^6` is `−16t_*c_2P_*^3S_*^3E^{−7}≠0`. Inserting
`v=λm+O(1)`: the terms with `v^3,v^2,v^1` are `O(m^5)`, and the coefficient of `m^6` in `Z_b` is
`−16t_*c_2P_*^3S_*^3E^{−7}≠0`. Contradiction.

(c) Let `P_*≡0` near `(y_0,z_0)`; first let `p_y(y_0,z_0)≠0`, and suppose `T_*S_*≠0` there. As in the proof of
Theorem D, case `P≡0` (`poleP.py`; `S_*=J/p_y^2`): `Δ=−2T_*^2p_y^2+O(n)≠0`, the coefficient of `v^i` in `Z_a` (in `Z_b`) is
`O(m^{3−i})` (resp. `O(m^{4−i})`) with the top coefficients of Theorem C, case `P≡0`. Inserting `v=λm+O(1)`,
`λ=νJ/(Ep_y^2)`: the coefficient of `m^3` in `Z_a` is `J^3T_*^3q_a'(ν)/(E^2p_y^3)` and that of `m^4` in `Z_b` is
`J^3T_*^3q_b'(ν)/(E^3p_y^3)`. Both vanish; by `tq_a'+q_b'=−6q_a(ν)` and `tq_a'+(4tν−5)q_a(ν)=20ν` this gives `q_a(ν)=0`,
`ν=0`, `t_*=q_a(0)=0`, and then `q_a'(0)=5≠0`. Contradiction. Points with `p_y=0` are limits of points with `p_y≠0`
(`G=2Fp_y≢0`) at which the pole persists, so `T_*S_*=0` there too.

(d) Let `S_*≡0` near `(y_0,z_0)` and `t_*T_*P_*≠0`. Exact computation (`poleS.py`): after the substitution
`∂_yc_0=−2(p_z+c_0p_y)` (and its derivatives) the coefficients of `v^3,…,v^0` in `Z_b^{(3)}` have `m`-degrees
`[4,4,5,5]`, the coefficient of `v^3m^4` is still `16tP^3T^3E^{−3}`, and `Δ=2TFP^2m^2+(lower)`. As in (c) this
persists for general `Φ_*` (the layers that vanish on `S≡0` become `O(n^4)`). Inserting `v=λm+O(1)`, the coefficient
of `m^7` in `Z_b` is `16t_*P_*^3T_*^3E^{−3}λ^3`, so `λ=0`, i.e. `(Dn)(x_*)=0`. ∎

In case (d) with `λ=0`, `v=v_0+O(n)`, the coefficients of `m^4` in `Z_a` and of `m^5` in `Z_b` give two equations
`a_1v_0+a_0=0`, `b_1v_0+b_0=0`, hence one more condition `a_1b_0−a_0b_1=0` on the jets of `p,c_0,t_*` (a polynomial with
2410 terms, `poleS.sing`; not analysed).

The same proof gives a continuation form: if the germ `Φ` of the strain curve at a real point (`c=Φ(1/m,y,z)`
near a point with `∂_xm≠0`) has an analytic continuation, along some path in the complex `n`-plane, to a germ `Φ_*`
holomorphic at `n=0`, and the continuation is realised by the solution (a path in complex `x` ending at a simple
zero of `1/m`), then (a)–(d) hold for `Φ_*`. Examples. If `1/m` and `c` are trigonometric polynomials in `χ` along
the `u`-orbits (finite Fourier series), then `1/m`, being real and non-constant, has zeros at complex `χ`, `c` is
regular there, and (a)–(d) must hold at each simple zero. If the strain curves of a non-Killing solution lie on
conics, or on any family of algebraic curves `A(n,c;y,z)=0`, the branches of `A=0` over `n=0` reached in this way
are constrained in the same manner.

**Proposition E (poles of order `k≥2`; proved, with the exact computation `poleTh.py`).** In the setting of
Theorem D′, let `U'⊂U` be open and connected and suppose that `1/m` vanishes to order exactly `k≥2` along an analytic
hypersurface `x=x_*(y,z)`, `(y,z)∈U'`, `x_*∈W`: `1/m=(x−x_*)^kh` with `h` holomorphic, `h≠0`. Then
`s:=(x−x_*)h^{1/k}` is a holomorphic coordinate with `1/m=s^k`, and `c=Σ_{i≥0}γ_i(y,z)s^i`. Let `j≥1` be the smallest
index with `γ_j≢0` (`j=∞` if there is none; `j≤k−1` means that `c−γ_0` vanishes on the pole locus to lower order
than `1/m`). Put
`P_*=p_z+γ_0p_y`, `S_*=∂_yγ_0+2P_*`, `λ=−(k/2)(Ds)|_{s=0}` (so `v=Dm/2m=−kDs/2s=λ/s+O(1)`), and let `σ_*` be the value
on the pole locus of `σ_1=Dc+2P_1` (`P_1=N(p)=p_z+cp_y`): `σ_*=S_*−(2/k)λγ_1` if `j=1`, `σ_*=S_*` if `j≥2`. Then on `U'`

    j = 1:          γ_1 P_* S_* σ_*^2 = 0     and     γ_1 P_* (5S_* + (3−k)λγ_1/k^2) σ_*^2 = 0;
    2 ≤ j ≤ k−1:    P_* S_* ≡ 0;
    j ≥ k:          (1+t_*^2) P_* S_* ≡ 0,     t_* := e^{p}γ_k     (c = γ_0 + γ_k/m + O(m^{−1−1/k}); the same condition as (a) of Theorem D′).

Consequently, for `j≤k−1`, if `P_*≢0`: `σ_*≡0`, or `(k,j)=(3,1)` and `S_*≡0`. (For `j=1`, where `γ_1P_*≠0`: `σ_*=0`, or `S_*=0` and
`(k−3)λ=0`; if `k≠3` the latter gives `S_*=λ=0`, hence `σ_*=0` again.) Here `σ_1` is the structure function of 4.2
(`[N,B]=2P_1B−σ_1X`; `½mσ_1` is the twist `II_12` of the field lines on the flux torus), and `P_*` is the value of
`P_1=N(|B|^2)/2|B|^2` on the pole locus.

*Proof.* As in the proof of Theorem D′, the flatness equations hold on `W×U` where `1/m≠0`. Near a point with `s≠0`,
`(n,y,z)` is a chart and `c=Φ(n,y,z)=Σγ_i(y,z)n^{i/k}` (local branch with `n^{1/k}=s`). Steps 1–2 and step (ii) of the proof of Theorem D are pointwise statements for `n≠0`, so where
`Δ≠0`, `Z_a^{(3)}(ĉ(n))=Z_b^{(3)}(ĉ(n))=0` at `v=Dm/2m`. The map `Φ↦ĉ_a` is linear and sends `n^ρ` to `κ_a(ρ)n^{ρ−a}`,
`κ_a(ρ)=Σ_{b=a}^{3}C(ρ,b)C(b,a)(−1)^{b−a}` (`C` the binomial coefficients; `κ_a(0)=δ_{a0}`, `κ_a(1)=δ_{a1}`).

*Case `j≤k−1`.* With `θ=j/k`, `ε=1/k` and `∂^{(i,l)}=∂_y^i∂_z^l` at fixed `n`,

    ∂^{(i,l)}ĉ_a = κ_a(θ) ∂^{(i,l)}γ_j · n^{θ−a} + O(n^{θ−a+ε})   (a=1,2,3),      ∂^{(i,l)}ĉ_0 = ∂^{(i,l)}γ_0 + O(n^θ),
    v = λ n^{−ε} + O(1),      m = n^{−1}.

A monomial of `Z^{(3)}` (or of `Δ`) of degree `a_m` in `m`, degree `d` in `v`, with `b_1,b_2,b_3` factors that are
jets of `c_1=tE`, `c_2`, `c_3`, is therefore `n^{−ω}(its leading value + O(n^ε))` with

    ω = a − bθ + dε,      a = a_m + b_1 + 2b_2 + 3b_3,      b = b_1 + b_2 + b_3

(leading value: `v→λ`, `m→1`, jets of `c_a→` jets of `κ_a(θ)γ_j` for `a=1,2,3`, where the symbols for `a=1` are the jets
of `t=c_1/E` and go to the jets of `κ_1(θ)γ_j/E`; jets of `c_0→` jets of `γ_0`; the leading value may be `0`). Exact computation
(`poleTh.py`, Part 1): for each of `Δ`, `Z_a^{(3)}`, `Z_b^{(3)}`, with `a^*=max a` and `q^*=max(a−b+d)` over its monomials,
the set TOP of monomials with `a=a^*` and `a−b+d=q^*` is not empty; `(a^*,b^*):=(a^*,a^*−q^*)=(4,2),(9,3),(11,4)`. Since
`0<ε≤θ<1`,

    ω = a − bθ + dε ≤ a − (b−d)θ = (1−θ)a + θ(a−b+d) ≤ a^* − b^*θ,

with equality iff the monomial is in TOP and (`d=0` or `ε=θ`); and all `ω` are integer multiples of `ε`. So
`Z=n^{−(a^*−b^*θ)}(L+O(n^ε))`, where for `j=1` (`ε=θ`) `L=L(λ,θ)` is the sum of the leading values over TOP, and for
`j≥2` only the monomials of TOP without `v` contribute, which gives `L(0,θ)`. Exact computation (`poleTh.py`, Part 2;
identities of polynomials in `θ`, `λ`, `E^{±1}` and the jets, `θ` symbolic), with `γ=γ_j`, `P=P_*`, `S=S_*`:

    Δ:  L = 2θ^2γ^2P^2/E^4,      Z_a:  L = −4θ^3γ^3P^3 S (S−2θλγ)^2/E^8,      Z_b:  L = 2θ^4γ^4P^3 (5S+θ(3θ−1)λγ)(S−2θλγ)^2/E^{10}.

At a point of `U'` with `γ_jP_*≠0` this gives `Δ≠0` for small `s≠0`, so the leading coefficients of `Z_a` and `Z_b`
vanish: for `j≥2` (`λ` replaced by `0`) `S_*^3=0`; for `j=1`, `θ=1/k`, the two displayed equations. For `j≥2` this
holds on the dense set `γ_j≠0`, hence `P_*S_*≡0`. The consequence: where `γ_1P_*≠0` either `σ_*=0` or (`S_*=0` and
`(3θ−1)λ=0`); the functions involved are analytic on the connected set `U'`.

*Case `j≥k`.* Now `Φ=γ_0+γ_kn+Σ_{i>k}γ_in^{iε}`, so (with all `(y,z)`-derivatives) `ĉ_1=γ_k+O(n^ε)`, `ĉ_2=O(n^{ε−1})`,
`ĉ_3=O(n^{ε−2})`, `ĉ_0=γ_0+O(n^{1+ε})`; the symbols for the jets of `t=c_1/E` tend to the jets of `t_*=γ_k/E`. A monomial is
therefore `O(n^{−ω})` with

    ω ≤ a_m + (1−ε)b_2 + (2−ε)b_3 + εd = (a−b+d) − ε(b_2+b_3) − (1−ε)d ≤ q^* = a^*−b^*,

with equality iff `a−b+d=q^*`, `d=0`, `b_2=b_3=0`: the monomials `m^{q^*}`× (jets of `p,c_0,t`), `q^*=2,6,7` for
`Δ,Z_a,Z_b`; all other monomials are `O(n^{−q^*+ε})`. Exact computation (`poleTh.py`, Part 4): the sum of these monomials is

    Δ:  2T P^2/E^2 · m^2,      Z_a:  −4 t T P^3 S^3/E^5 · m^6,      Z_b:  2(5t^2+3) T P^3 S^3/E^6 · m^7,       T = 1+t^2

(the terms `v^0m^6`, `v^0m^7` of Step 3; no derivatives of `t`). So `Z=n^{−q^*}(L_0+O(n^ε))` with `L_0` these coefficients
at `t=t_*`, `c_0=γ_0`. At a point with `T_*P_*≠0`, `Δ≠0` for small `s≠0`, hence `t_*S_*^3=0` and `(5t_*^2+3)S_*^3=0`, so
`S_*=0`. (Compared with a simple pole, `v=λ/s` is now `o(m)`: only `q_a(0)=t`, `q_b(0)=5t^2+3` of Theorem D′ (a) remain.) ∎

Checks. `python3 poleTh.py num`: the full relations (all terms, not only TOP) are evaluated in exact rational
arithmetic on `c=γ_0+γs^j`, `n=s^k`, `v=λ/s+v_0` with random rational jets at `s=10^{−3},10^{−6}` for
`(k,j)=(2,1),(3,1),(3,2),(5,3)`: `Z·n^{a^*−b^*θ}/L−1` is `O(s)` in each case; and on `c=γ_0+c_1n+γn^{1+j'/k}` for
`(k,j')=(2,1),(3,2),(4,1)`: `Z·n^{q^*}/L_0−1` is `O(s)`. `poleK.py` (`k=2,3,4`, `j=1`; the top part
selected by explicit weights for each `k`) gives the same leading polynomials, e.g. for `k=2`:
`Z_a≈−S(S−λγ_1)^2γ_1^3P^3/(2E^8)·m^{15/2}`, `Z_b≈(λγ_1+20S)(S−λγ_1)^2γ_1^4P^3/(32E^{10})·m^9`.

So, in contrast to simple poles (Theorem D′ (a): there `v=λm+O(1)` and the two leading polynomials in `λ` have no
common root unless `(1+t_*^2)P_*S_*=0`), a pole of order `k≥2` with `P_*≢0` and `c−γ_0` of order `j≤k−1` passes the
leading-order test exactly when `σ_1=0` on the pole locus (or `(k,j)=(3,1)`, `S_*≡0`): then
`λ=kS_*/(2γ_1)` is a common *double* root of the two leading polynomials (for `j≥2`: `S_*=0`, a triple zero of both).
Because the root is multiple, the next orders (`γ_{j+1}`, the lower-weight parts of `Z^{(3)}`) are needed to decide
whether such poles can occur; two more orders are computed below for `k=2,3`: such poles are not excluded there.
Not analysed: the branches themselves at poles of order `k≥2` (`P_*≡0`, `S_*≡0`, `1+t_*^2≡0`; `σ_1≡0` on the pole
locus beyond the two orders below); singular `c`. Summary: at every pole of `|grad ψ|^2` on a complexified `u`-orbit
at which `c` is regular, of any order `k`, one of

    P_* S_* ≡ 0,        1 + t_*^2 ≡ 0   (k = 1, or c−γ_0 of order ≥ k),        σ_1 ≡ 0 on the pole locus   (k ≥ 2, c−γ_0 of order 1)

holds (for `k=1` with the refinements (b)–(d) of Theorem D′).

**Next two orders at poles of order 2 and 3 (`j=1`; exact computation `poleN.py`).** Let `k=2` and
`γ_1P_*≢0` on `U'`, so that `σ_*≡0` by Proposition E: `∂_yγ_0=λγ_1−2P_*` (`λ=S_*/γ_1`). Write
`v=λ/s+v_0+v_1s+…` and `c=γ_0+γ_1s+γ_2s^2+γ_3s^3+…` (`v_i`, `γ_i` analytic in `(y,z)`). With the exponents of the proof of
Proposition E, `Z·s^{W}=L+sA+s^2B+O(s^3)` (`W=15` for `Z_a`, `18` for `Z_b`), where `A` and `B` are obtained from the
monomials of the three highest exponents by inserting these series (`ĉ_a=Σ_iκ_a(i/2)γ_in^{i/2−a}`); they are
polynomials in `λ,v_0,v_1`, `E^{±1}` and the jets of `γ_0,…,γ_3,p`. Reduced with `∂_yγ_0=λγ_1−2P_*` and its derivatives
(`λ` a function of `(y,z)`): `L=0` and `A=0` for both relations, so the first order gives no condition, and

    B_a = − λ γ_1^4 P_*^3 ( 2X^2 − 4λ^2/F − P_*^2 ) / (4E^8),
    B_b = γ_1^5 P_*^3 ( 21 λ X^2 + 4( P_* N_0(λ) − λ N_0(P_*) − λ P_*^2 ) ) / (32E^{10}),
    X := γ_1 (v_0 − 2p_y) + 2γ_2 λ − ∂_yγ_1,          N_0 := ∂_z + γ_0 ∂_y    (N on the pole locus).

Both must vanish. If `λ≡0` (then `S_*≡0`) they do. If `λ≢0`: `X^2=2λ^2/F+P_*^2/2` (this fixes `v_0` in terms of `γ_2`, up
to a sign), and eliminating `X`,

    84 λ^3/F + 13 λ P_*^2 + 8 ( P_* N_0(λ) − λ N_0(P_*) ) = 0        on U',

equivalently (by hand, where `P_*≠0`) `8N_0(ρ)+21P_*ρ(1+4ρ^2)=0` for `ρ=λ/(P_*|B|)`, i.e.
`N_0(|B|^{21/4}ρ^2/(1+4ρ^2))=0` (`P_*=N_0(|B|^2)/2|B|^2`). So double poles are not excluded by the first three orders: they must
satisfy `σ_1=0` on the pole locus and this one further differential condition on the data `γ_0,γ_1` of the pole
locus; `v_1`, `γ_3` and the derivatives of `γ_2` do not enter up to this order.

For `k=3` (`γ_1P_*≢0`, branch `σ_*≡0`, i.e. `∂_yγ_0=(2/3)λγ_1−2P_*`; `W=24`, `29`) the same computation gives `L=A=0` and

    B_a = − 8 λ γ_1^4 P_*^3 X_3^2 / (729E^8),      B_b = 20 λ γ_1^5 P_*^3 X_3^2 / (2187E^{10}),      X_3 := 2γ_1 (v_0 − 3p_y) + 4γ_2 λ − 3∂_yγ_1,

so at this order a triple pole only requires `λX_3=0` (no condition on the data of the pole locus; if `λ≢0`, `v_0` is
fixed, again as a double root).

(Check: `python3 poleN.py k num`, `k=2,3`, compares `L+sA+s^2B`, before the reduction, with the exact rational evaluation
of the full relations at `s=10^{−4},10^{−8}`, random rational jets.) Higher orders, the other branches, and `k≥4` were
not analysed.

**Corollary (finite Fourier series in `χ`; proved, with the exact computations above).** Let the `u`-orbits be
closed (period `T` in `χ`, `κ=2π/T`) and suppose that on the orbits over a connected open set of the quotient the two
unknowns of the shell chart are trigonometric polynomials in `χ`,

    m = Σ_{|l|≤K} m_l(y,z) e^{ilκχ},      b := cm = Σ_{|l|≤K} b_l(y,z) e^{ilκχ},      m_K ≢ 0,   K ≥ 1

(analytic coefficients; `m=F|u|^2−1`, `b=g(grad ψ,grad τ)`). Put `γ_0=b_K/m_K`, `γ_1=(b_{K−1}m_K−b_Km_{K−1})/m_K^2`,
`P_*=p_z+γ_0p_y`, `S_*=∂_yγ_0+2P_*` (complex valued). Then

    K = 1:     (1+t_*^2) P_* S_* ≡ 0   with  t_* = e^{p}γ_1m_1 = e^{p}(b_0 − γ_0m_0),  and (b), (c) of Theorem D′ hold;
    K ≥ 2:     P_* S_* ≡ 0,     or     ( b_l m_K ≡ b_K m_l  for  l = 1,…,K−1    and    1 + t_*^2 ≡ 0  with the same  t_* = e^{p}(b_0 − γ_0m_0) ).

*Proof.* In the variable `s=e^{−iκχ}`, `1/m=s^K/(m_K+m_{K−1}s+…)` and `c=(b_K+b_{K−1}s+…)/(m_K+m_{K−1}s+…)=γ_0+γ_1s+…` are
holomorphic near `s=0` where `m_K≠0`, and the flatness equations continue there (identity theorem on the cylinder
minus the zeros of `m`). `Dn=n_y−iκFs∂_sn` vanishes at `s=0` to the order of `n`, so `v=−Dn/2n=O(1)`: the situation of
Theorem D′ (`K=1`; `(n,y,z)` is a chart near `s=0`, `∂_nΦ_*(0)=γ_1m_1`) resp. of Proposition E (`K≥2`, `k=K`; its proof
uses `x` only through the local coordinate `n^{1/k}`, here `s(m_K+m_{K−1}s+…)^{−1/K}`), with `λ=0`. For `K=1` the proofs
of (a), (b), (c) apply verbatim. For `K≥2`: `c−γ_0=(b−γ_0m)/m=s^K(b−γ_0m)/(m_K+…)` is `O(s^K)` if and only if `b−γ_0m`
contains no negative power of `s`, i.e. `b_l=γ_0m_l` for `l=1,…,K−1`. If so, `c=γ_0+(b−γ_0m)n` with
`(b−γ_0m)|_{s=0}=b_0−γ_0m_0`, and the case `j≥k` of Proposition E gives `(1+t_*^2)P_*S_*≡0` with `t_*=e^{p}(b_0−γ_0m_0)`.
Otherwise `c−γ_0` vanishes at `s=0` to an order `j≤K−1` (the same in the coordinate `n^{1/K}`), and Proposition E
with `λ=0` gives `P_*S_*≡0` (for `j=1`: `γ_1P_*S_*^3=0`). ∎

So a non-Killing solution with finite Fourier series in `χ` (and `deg b ≤ deg m`) must have highest Fourier
coefficients in one of these degenerate classes; for `K=1` these are the three types of Theorem D′. For every `K`:
`P_*S_*≡0`, or the parts of positive frequency of `b` and `m` are proportional (`b−γ_0m` has only frequencies `≤0`)
and `|B|^2(b_0−γ_0m_0)^2≡−1`.

What the poles are: `x=χ` is the time of the flow of `u`, and `|u|^2=(1+m)/F` with `F` constant on the orbit; a
pole of `m` is a point where the flow of `u` blows up in finite complex time. The type `1+t_*^2=0` also has a
counterpart at `m→0`: `g^{-1}(dτ,dτ)=(1+m)/(Fm)+c^2m`, and where `m→0` with `dψ,dτ` regular
(complex points at which `grad ψ` is a null vector: the generic way for `m` to vanish on a complexified orbit; no
singularity of the fields) one has `cm→±ie^{−p}`, the analogue at `m=0` of `t=±i` (compare `c=c_0+te^{−p}/m`). The
Newton data at `m→0` and the remaining branches at `m→∞` (`S_*≡0` beyond (d); `t_*≡±i` with `c_2≡0` or `P_*≡0`)
were not analysed (Section 6).

---

## 4. Question A: what was derived, and where it stops

**Status: open.** Nothing below proves or refutes the area condition. What is new for it:

### 4.1 Equivalent forms (proved, given the quoted shell theorem and Theorem B)

On a flat QS vacuum tube the following are equivalent (each on a neighbourhood of `Γ`):

1. `u(|u|^2)=0` (Question A); equivalently `u(|grad ψ|)=0`; equivalently `u` is a Killing field of the *induced*
   metric of every flux torus (`h = dχ^2/F + (m/F)(dχ−F dτ)^2`, `L_u h = (∂_χ m/F)(dχ−F dτ)^2`).
2. `(L_u g)(u,grad ψ)=0`; equivalently `[u,N]=0` with `N=grad ψ/|grad ψ|^2` (Lemma 1); equivalently
   `u(g(grad ψ,grad F)/|grad ψ|^2)=0` (because `u(N(F))=[u,N](F)=−(β'/|grad ψ|)e_2(F)` and `e_2(F)≠0` where `G≠0`);
   this quantity is `2F` times `κ_n/|grad ψ|`, `κ_n` the normal curvature of the field lines on the flux torus.
3. `L_u g=0`.

`1⇒3` is the refereed shell theorem; `2⇒3` is Theorem B. So **Question A is equivalent to: on every flat QS vacuum
tube the gradient flow of the flux function, normalised to `N(ψ)=1`, commutes with `u`** (a zero-shift chart
exists). A counterexample must have both strain components `α`, `β'` nonzero on an open dense set; and by
Theorem C the ratio `t=β'/α` cannot be constant along the `u`-orbits on any open set, unless `σ_t≡0` there
(by Lemma 8, `u(β'/α)=0` means that the field `N_t=N−(t/|B||grad ψ|^2)(B−|B|^2u)` commutes with `u`; `σ_t≡0` means that
it also commutes with `B/|B|^2`). More generally (Theorem D) the two functions `1/|grad ψ|^2` and
`g(grad ψ,grad τ)/|grad ψ|^2` of `χ` cannot satisfy, along the `u`-orbits, a relation `c=Φ(1/m)` with `Φ` analytic on a
domain containing `0` and `∂_nΦ(0)≢0`, `S≢0`; and where they continue to complex `χ`, the poles of `|grad ψ|^2` are
restricted by Theorem D′ and Proposition E.

### 4.2 Flatness on a whole flux torus, planar data general (exact computation, `frameA.py`, `torusA.py`)

Shell chart of the brief, `(x,y,z)=(χ,τ,ψ)`, `c=b/m` (derived as in Lemma 3 from `g^{xx}=F`, `g^{xy}=B(τ)=1`,
`g^{xz}=0`, `g^{yz}=mN(τ)=mc`, `g^{zz}=m` and `det=1`; `checkC.py` (1)): `g = dx^2/F + (m/F)(dx − F dy + F c dz)^2 + dz^2/m`,
`D=∂_y+F∂_x=B`, `N=∂_z+c∂_y=grad ψ/|grad ψ|^2`, `p=½log F`, `m=e^{2r}`, `v=Dr`, `w=r_y`, `k=N r`, `a=p_yy−2p_y^2`,

    P_1 = N p = p_z + c p_y,      σ_1 = Dc + 2P_1,      σ_2 = c_y + 2P_1,      σ_1 − σ_2 = F ∂_x c.

`σ_1,σ_2,P_1` are the structure functions of the frame: `[N,B] = 2P_1 B − σ_1 X`, `[N,X]=(2P_1−σ_2)X`,
`[u,N]=(∂_x c) X`, `X=B−Fu=∂_y`. On a flux torus `B, X` are orthogonal, `|B|^2=F`, `|X|^2=Fm`, `u=(B−X)/F`, and
the second fundamental form `II=½L_{e_3}g|_T` is (by hand, from the brackets; consistent with (G) below)

    II(B,B) = −F √m P_1,     II(B,X) = ½ F m^{3/2} σ_1,     II(X,X) = F m^{3/2} (k − P_1 + σ_2),

so in the orthonormal frame `II_11 = −√m P_1` (minus the normal curvature of the field lines), `|II_12| = ½ m σ_1`
(their geodesic torsion; also `|Hess χ(e_2,e_3)| = ½ m √F σ_1`), `II_22 = √m(k − P_1 + σ_2)`.
The six components of `Ric=0` are:

    (G)    Dv + v^2 − 3p_y v − a(1+1/m) + p_y w/m = F[ m P_1 (k − P_1 + σ_2) + ¼ m^2 σ_1^2 ]      Gauss: K_h = det II
    (E23g) ½ m Dσ_1 = m(p_y − 2v)σ_1 + p_y(k + σ_1) − P_1 w − DP_1                                 Codazzi
    (E13g) Dk = (p_y − 2v)k + (P_1 − 2σ_2)v + σ_1 w − ½ Dσ_2 + ∂_y P_1                             Codazzi
    (E12g) ∂_y v = (2w + p_y)v − p_y w + m^2 F( −P_1σ_1 + 2kσ_1 + σ_1σ_2 + ½ N(σ_1) )
    (E11g) (a − 2p_y w)/m + a + 2p_y v − 2v^2 + F m[ N(P_1) + (c_y + 2k)P_1 ] − ½ F m^2 σ_1^2 = 0
    (E22+E33)  contains N(k)   (not written out)

(`(G)=½(E32g−E11g)` with `(E32g): 2Dv = 4p_y v + (1+1/m)a − mF(N(P_1)−σ_2P_1) + m^2Fσ_1^2`.) The left side of (G)
is `−F K_h`, the curvature of the induced metric, a second-order expression in `m` alone.

*Linear structure of the Codazzi pair* (exact, `torusA.py`). For given `m`, (E23g) and (E13g) are affine-linear in the
shift `c` (each term contains `P_1, σ_1, σ_2, k=r_z+c r_y` to first order). In terms of `m` itself they read

    (E13m)  D(N m)      = p_y N(m) + (P_1 − 2σ_2) Dm + σ_1 m_y − m Dσ_2 + 2m ∂_y P_1            (linear in m)
    (E23m)  D(m^2 σ_1)  = {p,m} − 2m DP_1 + 2p_y σ_1 m(m+1),      {p,m} := p_y m_z − p_z m_y,

using `p_y k − P_1 w = p_y r_z − p_z r_y`. Also `N(m)+m c_y = (mc)_y + m_z = Δψ` (the volume density of the chart is 1).
With `∂_x m=0` (the setting of the shell theorem) the pair is linear in `c` with coefficients independent of `x`, so
it holds mode by mode in `χ`; without it the modes of `c` and of `m` are coupled through the coefficients.

**Reading.** The torus-area criterion uses the two Codazzi equations. The "rest" is: (G), which is intrinsic to the
torus, and (E11g), (E12g), (E22+E33), each of which contains a normal derivative (`N(P_1)`, `N(σ_1)`, `N(k)`) that
the other equations do not determine. So:

- On one torus the unknowns are `(m, c, k)` and (G), (E23g), (E13g) are a **determined** system (three equations,
  three functions of `(x,y)`; equivalently: Gauss–Codazzi for `(h,II)` with `II_12` tied to `II_11` by
  `σ_1 = D((P_1−p_z)/p_y)+2P_1`). Each can be written as a transport equation along the field lines (`D`) with
  first-order coupling across them (`w=v−F r_x`, `c_y = Dc − F c_x`). Nothing forces `∂_x`-independence at this level;
  a nonzero `χ`-mode is excluded on one torus only by the periodicity in `τ` (return after one poloidal turn).
- Eliminating `N(P_1)` (by (E11g)) from `N(σ_1)=D(Nc)+2P_1Dc−σ_1c_y+2N(P_1)`, `Nc=(N(P_1)−p_zz−2cp_yz−c^2p_yy)/p_y`,
  turns (E12g) into a fourth equation on the torus; it and (E13g) fix two of `∂_y v, Dk, Dσ_2` in terms of the third.
  So the torus system is overdetermined by exactly one equation, and it has no relation of first order.
- Under the hypothesis of B (`c` independent of `x`) the count changes drastically: `N(P_1)` is planar data, (E11g)
  and (E23g) become first-order relations, and `(w,k)` are algebraic in `(v,m)`. That is what makes Section 3 work:
  along a closed `u`-orbit the jet `(m,v)` moves on a plane algebraic curve. Without the hypothesis the corresponding
  closed system is reached only after two more prolongations (jets of order 4–5 in `(m,c)`; my count: free jets
  7, 4, 2 at orders 1, 2, 3), in line with the known finite-type statement at 5-jets; I did not attempt that
  elimination (the variety has dimension about 13 before compatibility; not a 2 GB computation as it stands).

### 4.3 Identities with the closed directions, and where the sign fails

Components combined: the two Codazzi equations contracted with `u`, and the Gauss equation.

- *Codazzi with `u`* (exact, `torusA.py`; pointwise on each flux torus; `H` the mean curvature, `div_h` the
  divergence of `h`): by Codazzi `div_h(II − H h)=0`, hence

      div_h( (II − H h)(u,·)^♯ ) = ⟨II − H h, ½ L_u g|_T⟩ = ½ α · II(e_1,e_1),

  because `½ L_u g|_T = −½ α e^2⊗e^2` and `II_22 − H = −II_11`. In the chart (area density `√m`; `D`, `∂_y`
  divergence-free for `dx dy`) this is the exact identity

      D[(m/F)(P_1 − k − σ_2 − ½mσ_1)] + ∂_y[(m/F)(½σ_1 − P_1)] − ½ ∂_x m · P_1 = −(m/F)(E13g − E23g).

  Integrated: `∫_T α κ_n dA = 0`, i.e. `∬ ∂_x m · P_1 dx dy = 0`, i.e. `∬ m p_y ∂_x c dx dy = 0` on every flux
  torus. Averaged over `x` only (`⟨·⟩_x`; `D=∂_y+F∂_x`), the same identity is pointwise in `y`:

      ∂_y ⟨ (m/F)( k + σ_2 + ½(m−1)σ_1 ) ⟩_x = ½ p_y ⟨ m ∂_x c ⟩_x ,

  and `∮ m dc` is the signed area enclosed by the closed curve `x↦(c,m)` over the point `(y,z)` (the strain curve
  of Remark 2 in 3.5, in other coordinates): the `p_y`-weighted mean of these areas over a torus is zero. This couples the two strain components (it is empty when either vanishes) but has no sign:
  `κ_n ∝ grad ψ·grad|B|` changes sign on every torus near the axis. With `B` in place of `u`:
  `D[m(P_1−k−σ_2)] + ∂_y[½mσ_1] − m[P_1 v − p_y(k+σ_2−σ_1)] = −m·E13g`, so `∬ m[P_1 v − p_y(k − F∂_x c)] dx dy = 0`,
  again without sign.
- *Gauss.* `∬ K_h dA = 0` holds for every `m`, so (G) only gives `∬ det II dA = 0`. Differentiating (G) in `x`
  gives for the strain `ρ=∂_x r` a Sturm–Liouville operator along the field lines,
  `D^2ρ + (2v−3p_y)Dρ + (2a/m)ρ + (p_y/m)(ρ_y − 2wρ) = ∂_x(−F det II)`; its potential `2a/m`, `a=p_yy−2p_y^2`, has no
  sign on a torus (`p_yy` changes sign), and the right side is not controlled. Under the hypothesis of B the analogue
  is (E32), `D(e^{−s}Dρ)=e^{−s}Vρ` with `V=−a/m − m q(p_zz−p_zs_z) + 2m^2 q s_z^2`: also no sign. In Section 3 the
  sign problem is avoided altogether (algebraic relations on the closed orbit instead of an integral).
- *Area excess.* `𝒜 = ∬(√⟨m⟩ − √m)/∬√m ≥ 0` by Jensen, with equality iff `∂_x m=0`; I found no identity giving the
  opposite inequality. In the triply orthogonal case (`σ≡0` under B) one has the exact statement that
  `⟨1/|grad ψ|^2⟩_x` is constant on each flux torus (Section 3.2, mean mode); in general the corresponding equation
  (E12g) reads `∂_y(Dn) − p_y Dn + p_y n_y = −F[ n N(m^2σ_1) + 2mσ_1(σ_2−P_1) ]`, `n=1/m`: linear in `n` up to a source
  built from the twist `II_12 = ½mσ_1` of the field lines, which is where `c` enters.

**Conclusion for A.** The mechanism of Section 3 (closed `u`-orbit ⇒ a closed curve in a jet space cut out by
algebraic relations ⇒ a scalar autonomous equation for `m`) is, as far as I can see, the first that uses the closed
fibres without an integral sign condition; it proves B and, by 4.1, reduces A to the single statement `[u,N]=0`. It
does not reach A itself: without a first-order relation the jet curve is not confined to a plane curve.
Sections 3.5–3.6 push the same mechanism as far as I could: any analytic relation between the two unknown
functions `m` and `c` along the `u`-orbits that reaches `1/m=0` supplies the missing first-order relation, and the
asymptotics at `1/m=0` then decide (Theorems C, D), also at complex times of the flow of `u` (Theorem D′,
Proposition E). A
counterexample to A, if there is one, has strain curves that enclose area and a flow of `u` whose blow-ups in complex
time (if any, with `c` regular there) are simple poles of the three special types of Theorem D′ or poles of higher
order of the types left by Proposition E.

---

## 5. Code and checks

All in this directory. `./run_checks.sh` reruns every computation used above (about 3 minutes; `python3` with `numpy`;
`Singular` optional), with one exception: the symbolic run for the cubic strain curve of Theorems D, D′
(`python3 angleD_sym.py 2`, about 6 minutes) is not repeated; its output `angleD_sym_2.pkl` is kept
in this directory and the checks read it. Last full run: all checks passed.

| file | what it does |
|---|---|
| `lp.py` | exact Laurent-polynomial algebra over ℚ in jet variables, total derivatives, Riemann/Ricci of a 3-metric |
| `test_lp.py` | tests of `lp.py`: flat metrics in three charts give `Ric=0`; a warped metric gives the known `Ric` |
| `frameB.py` | frame components of `Ric` for the zero-shift chart (Lemma 3) → `frameB.pkl` |
| `torusB.py` | **Lemma 4**: the five hand forms equal the frame components (exact identity of Laurent polynomials) |
| `relB.py` | **Lemma 5**: `Δ, W_n, K_n, Z_a, Z_b` → `relB.pkl`, `relB.sing` |
| `checkB.py` | Lemma 5 again by a different route (pointwise exact linear solve at 40 random rational points); the degrees and vertex coefficients used in the Newton polygons; a numerical illustration of the root orders (`{2,2,0}` for `Z_a`, `{2,1,1}` for `Z_b`) |
| `flatcheck.py` | **end-to-end exact test on a flat metric**, independent of the curvature code: Euclidean `ℝ^3`, `χ=φ+h(R,Z)`, `h` an axisymmetric harmonic polynomial, `u=∂_φ`; `(χ,h,ψ)` is a zero-shift chart; Lemma 3, the five equations of Lemma 4, `w=W_n/Δ`, `k=K_n/Δ` and `Z_a=Z_b=0` hold exactly at rational points with `p_y p_z s_z≠0` (truncated power series over ℚ) |
| `newtonB.sing` | optional (Singular): all coefficients of `Z_a, Z_b` in `(v,m)`, factorized |
| `angleC.py`, `angleC_sym.py` | **Theorem C**, Steps 1–2: the relations `Z_a, Z_b` for `c=c_0+te^{−p}/m`, built from the verified forms (E11g)–(E32g); `angleC.py seed tmode` evaluates them at random rational jets (`tmode 0`: `t=0`), `angleC_sym.py 2` keeps all jets symbolic → `angleC_sym_2.pkl` |
| `checkC.py` | **Theorem C**, Step 3: the shell-chart metric; `Δ`; degrees and upper-edge coefficients in closed form; the identity `t q_b − (2Ttμ+5t^2+3)q_a = 12Tμ`; the same for the branch `N_t(F)≡0` |
| `flatcheckC.py` | end-to-end exact test of the Theorem C relations on the flat Killing example (shell chart, several `t`, also non-constant) |
| `numcheckC.py` | independent numerical test of the Theorem C building blocks with `χ`-dependent test functions (not solutions): `L_1 = mF·Ric_11`, `L_2 = √F[Ric_23 − (t/2)(Ric_33−Ric_22)]`, (E32g), (E13g), (E12g) and the differentiation rules for `D(L_1), D(L_2)`, against a finite-difference Ricci tensor, to `1e-6` |
| `angleD.py`, `angleD_sym.py`, `checkD.py` | **Theorem D**: `angleD.py` is `angleC.py` with `c=c_0+tE/m+c_2/m^2+c_3/m^3`; `python3 angleD_sym.py 2` (about 6 minutes, not in `run_checks.sh`) → `angleD_sym_2.pkl`; `python3 checkD.py 2` (1 s): top degrees, leading part of `Δ`, upper-edge coefficients equal to those of Theorem C. `angleD_test.py`: the same at random rational jets |
| `pointCD.py` | independent pointwise check of the eliminations of Theorems C and D: at random rational values of all symbols, two 2×2 linear solves and insertion in (E13g), (E12g) reproduce the stored `Δ, W, K, Z_a, Z_b` (11 s) |
| `substD.py`, `angleQ.py` | exact test of step (ii) of the proof of Theorem D (reduction of a general strain curve to the cubic): quartic curve (`angleQ.py`) against the cubic relations at the re-expanded Taylor jets, at random rational jets (2 s) |
| `poleQ.py` | exact test, on the quartic curve at random rational jets, that the fourth Taylor coefficient of `Φ` does not enter the Newton data used in Theorem D (both cases) and Theorem D′ (a)–(d) (3 s) |
| `flatcheckD.py` | end-to-end exact test of the cubic relations (`angleD_sym_2.pkl`) on the flat Killing example, with `c_0:=c−te^{−p}/m−c_2/m^2−c_3/m^3` for several `t,c_2,c_3` (6 s) |
| `poleP.py`, `poleS.py` | **Theorem D (case `P≡0`), Theorem D′ (c), (d), Addendum to Theorem C**: the top `m`-layers of `angleD_sym_2.pkl` reduced on `P≡0` (`c_0=−p_z/p_y`) resp. on `S≡0` (`∂_yc_0=−2(p_z+c_0p_y)`), with assertions; 2 s each; they write `poleP.sing`, `poleS.sing` (factorizations) |
| `poleTh.py` | **Proposition E** (poles of any order `k≥2`, `c−γ_0` of any order `j`): Part 1 the exponent bookkeeping (`a^*`, `b^*`, the set TOP), Part 2 the leading coefficients `L(λ,θ)` of `Δ,Z_a,Z_b` in closed form with `θ` symbolic, Part 4 the leading coefficients `L_0` in the case `j≥k` (1 s); `python3 poleTh.py num` adds Part 3, the exact rational evaluation of the full relations near the pole for `(k,j)=(2,1),(3,1),(3,2),(5,3)` and, for `j≥k`, on `c=γ_0+c_1n+γn^{1+j'/k}`, `(k,j')=(2,1),(3,2),(4,1)` (20 s) |
| `poleN.py` | next two orders at a pole of order `k=2,3` with `c−γ_0` of order 1 (after Proposition E): the coefficients `L, A, B` of `Z·s^W`, their reduction on `σ_*≡0`, closed forms asserted; `python3 poleN.py k num` (1 min each) includes the exact rational test of `L+sA+s^2B`; writes `poleN_k.sing` |
| `poleK.py` | cross-check of Proposition E for single `k` (and `j<k`): the part of top weight of the cubic relations selected by explicit weights, and its leading polynomials in `λ`, asserted in closed form for `k=2,3,4`, `j=1` (`python3 poleK.py k [j]`, 1 s; writes `poleK_k.sing`) |
| `poleD.py` | **Theorem D′ (b)**: `angleD_sym_2.pkl` with the derivatives of `t` set to zero, reduced with `t^2=−1`: leading term of `Δ`, `m`-degrees `[1,3,4,6]` of `Z_b`, coefficient of `v^0m^6`; `python3 poleD.py` (6 s; cross-checks against the separate constant-`t` run `angleD_sym_1.pkl` if present). Also writes `poleD.sing` (factorized vertex coefficients of both relations for `t=±i` and `t=0`; `Singular -q < poleD.sing`). `angleD_T0.py`: the same branch at random rational jets |
| `angleC_edge.py`, `angleC_deg.py`, `angleC_degP.py`, `sigt0.py` | exploratory (not part of `run_checks.sh`): factorized vertex coefficients (Singular); the branches `σ_t≡0` (Section 6) and `N_t(F)≡0`; the Ricci tensor in the commuting chart of the branch `σ_t≡0` |
| `frameA.py`, `torusA.py` | Section 4.2: the general shell chart, hand forms of (E11g),(E23g),(E13g),(E12g),(E32g),(G) equal the frame components (exact) |
| `numcheck.py` | independent numerical check (finite differences in `numpy`, no `lp.py`): for arbitrary test functions the hand forms of Lemma 4, of Section 4.2 and the two linear equations of Section 3.2 equal the corresponding Ricci components to `1e-7` |

Evidence grades. Theorem B: **proved**; its inputs Lemma 4 and Lemma 5 are **exact computations**, each checked by
two independent routes and on an explicit flat example (`flatcheck.py`). Propositions 6 and 7: **proved** (6 uses
Lemma 4; 7 uses no computation). Theorem B′: **proved**, with the same inputs plus the restriction of `Z_a, Z_b` to
`p_z≡0` (exact, `checkB.py` part 4). Theorem C with its Corollary and Lemma 8: **proved**; inputs: the forms
(E11g)–(E32g) (exact, `torusA.py`, and numerically in `numcheck.py`), the relations `Z_a,Z_b` (exact computation,
`angleC*.py`; the elimination is checked by a second route in `pointCD.py`, the building blocks numerically in
`numcheckC.py`, the whole on the flat example in `flatcheckC.py` and against Lemma 5 at `t=0`) and
their edge coefficients (exact, `checkC.py`). Addendum to Theorem C: **proved**; input `poleS.py` (exact; it uses
the cubic run with `c_2=c_3=0`, which `checkD.py` shows to be identical to the Theorem C relations). Remark 3 of 3.5: exact computation plus the argument of Step 4. Theorem D: **proved**; input: one more exact
computation of the same kind (`angleD_sym.py 2`, `checkD.py 2`; run once, 6 minutes; the building blocks are those of
`angleC.py`, only the formula for `c` differs), and for the case `P≡0` the exact reduction `poleP.py`. Theorem D′:
**proved**; (a) uses the same input as Theorem D, (b) `poleD.py`, (c) `poleP.py`, (d) `poleS.py` (all exact). The reduction of a general `Φ` to the cubic (step (ii)) and the statements that the higher Taylor coefficients
of `Φ` do not enter the top-degree data are hand arguments, confirmed exactly on a quartic by `substD.py` and
`poleQ.py`. Proposition E (poles of order `k≥2`) and the Corollary on finite Fourier series: **proved**; input: the
exact computation `poleTh.py` (Parts 1, 2, 4: which monomials of the cubic relations are leading, and their sum in closed
form, `θ` symbolic) plus step (ii); the exponent bookkeeping is a hand argument, confirmed by the exact rational
evaluation of the full relations near the pole (`poleTh.py num`) and, for `k=2,3,4`, by `poleK.py`. The Corollary uses
only `Δ≠0` and the leading coefficients at `λ=0`. The paragraph on the next two orders at poles of order 2, 3: **exact
computation** (`poleN.py`: expansion, reduction and closed forms exact; the expansion checked by exact rational
evaluation of the full relations); the integrated form of the condition for `k=2` is by hand. Checks of the cubic computation itself: the script is `angleC.py` (validated block by block by `numcheckC.py`) with one line
changed; it reproduces Theorem C's edge data; and `flatcheckD.py` verifies `L_1=L_2=0`, `w=W/Δ`, `k=K/Δ`, `Z_a=Z_b=0`
exactly on the flat Killing example with non-zero `t,c_2,c_3` (as a Killing example it cannot see terms that vanish
when `∂_χm=0`; for those the only check is that the code is the one tested by `numcheckC.py`).
Section 4.1: proved given the quoted shell theorem. Section 4.2, 4.3 (formulas and
divergence identities): exact computation; the formulas for `II` in 4.2: by hand, consistent with (G) and with the
verified divergence identities. The jet counts in 4.2: by hand, **heuristic**. Question A: **open**. Not used
anywhere: the sixth Ricci component.

What a referee may want to re-derive by hand: (i) Lemma 1 and Lemma 3 (short); (ii) in the case `σ≡0`, the two linear
equations are the classical Lamé equations `∂_i∂_j H_k = …` of the orthogonal system
`(H_1,H_2,H_3)=(F^{-1/2},(m/F)^{1/2},m^{-1/2})` for `(i,j,k)=(ξ,ψ,χ)` and `(χ,ξ,ψ)` — I checked this by hand; (iii) the
Newton polygons, from the five coefficients printed by `checkB.py`.

---

## 6. Not pursued, and what I would try next

- **A, directly.** (a) Prolong the torus system of 4.2 twice and look for the analogue of `Z_a,Z_b`: relations on the
  closed orbit that confine `(m, ∂_x c, …)` to a curve; the Newton-polygon step only needs the leading behaviour of the
  relations as `m→∞` and `m→0`, which may be computable without the full elimination (several days; Singular, more
  than 2 GB likely). (b) Use the `τ`-periodicity for the determined system (G),(E23g),(E13g) on one torus: it is a
  first-order system in `y` with `x`-coupling, and the return map after one poloidal turn must be a pure `x`-shift;
  a Floquet/monodromy formulation for the `χ`-modes linearised at their mean might give the missing sign.
  (c) The identity `∬ m p_y ∂_x c = 0` is the first of a family (Codazzi contracted with `φ(F,ψ)u`); with (G) these
  may determine the mean shift.
- **Other one-scalar hypotheses.** The method of Section 3 should apply to any hypothesis that ties `c` to `m`
  algebraically, e.g. `u(|grad F|^2)=0` (`|grad F|^2 = (G^2/F)(1+1/m)+4F^2 m P_1^2`): the field lines through one
  `u`-orbit then have the same curvature function. Not done.
- **Pressure.** The same chart exists for the full-profile MHS branch (bundle form of the brief); an off-diagonal
  criterion there would complement the area criterion on the route to Theorem A_p. Not attempted.
- **The degenerate branch of Theorem C.** `σ_t≡0`, `t≢0`: then `u`, `B/F`, `N_t` commute, and in the chart
  `(χ, ξ, ψ)` dual to them `g = dχ^2/F + (m/F)dξ^2 + (2t/√F)dξ dψ + ((1+t^2)/m)dψ^2`, `F=F(χ−ξ,ψ)` (for `t=0` the
  triply orthogonal system of 3.2). The Addendum in 3.5 settles it on tubes outside three sub-branches (`P≡0`;
  `N_t^2(|B|^{-1/2})≡0`; `PN_t(t)≡t(4N_t(P)−P^2)`). For these, either go to the next vertex coefficients on the
  sub-branch (`poleS.py` gives the layers), or use the tori as in 3.2 and Proposition 6: for `t≠0` the equations in
  the commuting chart are no longer linear in `1/m` (`sigt0.py`), so 3.2 does not carry over verbatim, but each
  sub-branch is an ODE for `|B|` along the `N_t`-lines, which run into the axis. *Sketch, not checked:* in the
  second sub-branch `|B|^{-1/2}−|B|_Γ^{-1/2}=O(ψ)` along every `N_t`-line, while `|B|^2−|B|_Γ^2` is linear to
  leading order in the transverse coordinates (`dF≠0` on `Γ`); so every `N_t`-line must enter the centre of the
  quotient disk tangentially to `ker dF`. The lines are, to leading order, the orbits of a linear field (gradient
  part plus `t` times an elliptic rotation); a focus and a proper node are then impossible, and only an improper
  node whose eigendirection is `ker dF` survives (two coincidences among the axis data). So the axis excludes
  these sub-branches except on a set of axis data of codimension two, where higher order terms would be needed.
- **From graphs to closed curves: singularities in complex `χ`.** Theorems C, D exclude strain curves that lie on a
  graph `c=Φ(1/m)` analytic at `0`; Theorem D′ turns this into a test on the complexified `u`-orbits: a simple pole of
  `|grad ψ|^2` with regular `c` must be of one of three special types. Next: (a) the three remaining branches
  `S_*≡0` (there `B` is tangent to the pole locus and one explicit compatibility condition remains, `poleS.sing`),
  (`t_*≡±i`, `c_2≡0`) and (`t_*≡±i`, `P_*≡0`): reduce further layers of `angleD_sym_2.pkl`; where the top degree
  drops by 4 or more, the fourth Taylor coefficient of `Φ_*` enters through `ĉ_a(n)=c_a+O(n^{4−a})` and has to be
  carried along; (b) poles of order `k≥2`: the leading order is consistent with a double root (Proposition E, `poleTh.py`), and so
  are the next two orders for `k=2` (one differential condition on the pole locus) and `k=3` (`poleN.py`); the
  expansion has to be carried further (a standard Painlevé computation with the data already in
  `angleD_sym_2.pkl`; `poleN.py` is written for any `k` and extends to more orders by adding terms to the series); the branches left by Proposition E
  (`P_*≡0`, `S_*≡0`, `1+t_*^2≡0` at poles of order `k≥2`); then the other local types (`c` with a pole,
  branch points, and `m→0`, where regular points with null `grad ψ` must show up as consistent "fake" singularities; the
  lower edges of the Newton polygons are printed by `angleC.py`, but for the straight strain curve with `t=±i` the
  determinant `Δ=2T(Fm^2P^2−Tp_y^2)` vanishes identically, so this case needs the next Taylor coefficient of `mc` in
  `m` and its own elimination); (c) decide which singularities a non-Killing
  solution must have on its complexified `u`-orbits (these are fibres of `(F,G)` in the complexified flat space).
  A concrete place to look (idea, nothing checked): near the axis `|grad ψ|^2≈ψ·q(χ)` on the `u`-orbits, and in the
  near-axis theory `q` is built from the solution of a Riccati equation along the axis, whose solutions have
  movable simple poles at complex values of the axis parameter. If so, the non-Killing solutions of levels ≤ 4
  recorded in the brief must realise, to the order they exist, one of the pole types that 3.6 leaves open (a simple
  pole of one of the three special types, or a pole of higher order of a type left by Proposition E, e.g. with
  `σ_1=0` on the pole locus, or a pole of `c`); testing this
  level by level at the pole (a Painlevé-type test in the complex `χ`-direction) is a finite computation at each
  level. By the brief's first filter it must pass at levels ≤ 4; it would show which type the known low-order
  solutions select, and whether that type survives at level 5.
  If every admissible type is excluded, Question A follows for the solutions whose `1/|grad ψ|^2` has a zero of
  such a type somewhere on the complexified orbits (e.g. finite Fourier series in `χ`); if a null-type pole is
  consistent to all orders, it is the place to look for a counterexample.
  The gap that remains in any case: nothing forces `|grad ψ|^2` to have a pole, or the strain curve to continue to
  `1/m=0`.
- **Shells.** Theorem B′ covers shells of flux tori with `dF∧dG≠0`. Not treated: `σ≡0` on shells whose flux surfaces
  are not compact, or where `dF∧dG` vanishes along a whole curve `{G=0}`; and whether non-Killing *local* germs with
  `β'=0` and rank two exist when the `u`-orbits are not closed (then Step 3 of 3.1 only gives `∂_χ m=g(m)`; the
  planar data would have to make `Z_a, Z_b` share a factor linear in `v`). The latter is a finite elimination problem
  in the 3-jets of `(p,s)` and would decide a special case of the brief's open question 6 (local rank-two germs
  with `S_u≠0`).
