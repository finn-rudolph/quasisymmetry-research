# X319 brief notes: continuation from one resonant torus, and the condition a second torus imposes

**No brief written. Recommendation: do not launch X319 as posed.** The question is either ill-posed or already
answered, depending on how "first condition" is made precise. In the one regime where it is not answered, it is the
open fact [d975806e](../../knowledge/graph/d975806e.md). See the alternatives at the end.

## Closest earlier work

- **X142** ([a182afb1](../../knowledge/graph/a182afb1.md), [2edd558b](../../knowledge/graph/2edd558b.md),
  [513b380a](../../knowledge/graph/513b380a.md), [57c85466](../../knowledge/graph/57c85466.md); files
  `swarm/X142/result.md`, `every-n.md`, `second.md`). This lane worked on MHS branches from $\nabla\phi$ (any pressure, so force-free and vacuum are included),
  with resonance allowed. The first nonaxisymmetric coefficient $h\sin n\phi$ needs $L_nh=0$ on the filled outer disk
  and $W_n(h)=Rh_R+n^2h=0$ on **both** curves. One curve leaves a two-dimensional kernel for each $n$. This is the
  first-order form of Corollary 14: near $\nabla\phi$, the admissible resonant shapes are that kernel. Two circles
  are rigid. Special pairs exist for every $n\ge2$ (513b380a), so the first-order condition is satisfiable. At
  second order, $L_{2n}g=0$ with
  $W_{2n}(g)=nR^2|\nabla h|^2+R^2\nabla h\cdot\nabla W_n(h)/(2n)$ on both curves blocks one explicit subfamily
  (57c85466). General pairs are open (d975806e).
- **X141 / 78db043f.** The only finite-amplitude continuation that has been studied: a round torus plus a mode-two
  seed about $\nabla\phi$. It has no second QS torus.
- **M183 §1** (`swarm/M183/result.md`). In class $\mathcal K$ (closed lines, constant pressure), a pair is two curves
  in line space on which $F(y,\tau)$ does not depend on $\tau$ (R-type) or travels (T-type). **M183 §4** with
  [549111d3](../../knowledge/graph/549111d3.md) does the rapid-spin seed, where R-type tori are excluded at first
  order.

## What is new

Nothing that can be computed, beyond what is listed above.

1. **Without a small parameter, the question has no "first condition."** Corollary 14 fixes the analytic field from
   the shape of $S_1$. A second QS torus $S_2$ at finite distance therefore puts no condition on any finite normal
   jet at $S_1$; it is a statement about the analytic continuation as a whole.
   - The only jet-level condition comes from a second torus approaching $S_1$. Write $n\cdot\nabla F=-2\,\mathrm{II}(B,B)$
     on $S_1$, valid for any tangent $B$ with $\operatorname{curl}B=\lambda B$. A resonant $S_2$ at distance
     $\delta\to0$ in a family then needs $f\,\mathrm{II}(B,B)$ to be constant on each orbit of $S_1$ up to
     $O(\delta)$. Here $f$ is the normal spacing of X314's Proposition 15.
   - Near $S_1$, a T-type $S_2$ is impossible, because $F|_{S_1}$ does not depend on $\tau$ and is not constant.
   - This is an accumulation-type limit, related to [d26e56f8](../../knowledge/graph/d26e56f8.md). It is not the
     finite pair of (C).
2. **With a symmetry-breaking parameter, the only base is $\nabla\phi$, which X142 has done.** In Corollary 14's
   class (analytic, all lines closed, force-free), every symmetric base carrying an angular resonant torus is
   $c\nabla\phi$. The argument:
   - On a compact torus the only Killing fields are rotations $K$.
   - $|B|$ is constant along $K$-orbits and, by resonance, along lines. If the two directions differ on the
     torus, $|B|$ is constant there and the torus is not angular. So $B\parallel K$ on the torus, and $\iota=0$
     there.
   - In class $\mathcal K$, $\iota$ is a single integer for the whole filling. It is $\neq0$ wherever $B_p\neq0$.
     Hence $B_p\equiv0$, so $B=f\,e_\phi$, and force-free gives $J=0$, i.e. $c\nabla\phi$.

   (This is a written argument, internally checked.) So the near-symmetric form of X319 is exactly
   X142's setting. There the first condition is known (a182afb1) and satisfiable (513b380a).

## First test

I ran no computation; the time budget was 15 min. The posedness check above (items 1–2) is what decides.

## Likely failure point

Posed nonperturbatively, the lane has no finite-order target. It would drift into (a) the nearby-torus limit or
(b) re-deriving X142.

## Alternatives (recommended in this order)

1. **Settle d975806e: the second-order doubled-frequency test for every simultaneous pair at $\nabla\phi$.**
   - This is the first condition a second resonant torus imposes on the continuation from the first that is **not**
     automatically satisfiable. It sits in the only symmetric base of Corollary 14's class.
   - It is complete for its base. X314's brief named it as the kind of exclusion that would count.
   - Data: the forcing formula of 57c85466. The pairs are nested closed loops of the nodal set $\{W_n(h)=0\}$ for
     $L_nh=0$ on the filled outer disk.
   - Wanted: either a sign or integral identity showing that the forcing never lies in the joint trace range, or one
     pair where it does. A pair that passes would be the first second-order nonaxisymmetric candidate for (C).
   - If it works, a counterexample to (C) with a resonant torus can still be at finite amplitude, away from
     $\nabla\phi$, or in a pair of transverse tori.
2. **Realization (X314 REVIEW, open question 2).** Which shapes have a closed-line force-free continuation with a
   resonant angular trace? Near $\nabla\phi$ the answer is X142's two-dimensional kernel for each frequency. The open
   part is beyond first order, and the role of $\lambda\neq0$ (in class $\mathcal K$, $\lambda\neq0$ cannot be
   symmetric with a resonant torus, by item 2).
3. The nearby-pair condition from item 1, as a single-torus test of X141's continuation (low priority).
