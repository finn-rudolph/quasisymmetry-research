# M276 brief notes (brief writer, 20 December 2026)

**Closest earlier work.**
- **The present proof of the early pairs.** 24–28 and 29's split, with facts `cba99382`, `497c0ed0`, `80be88ca`,
  `e775be49`, `f7336e11` and `aaa773f7`. Files: X152, X159–X161, X164 (`level5.md`), X165. All of it is local
  algebra on clock curves. The first pair already dies at P5 on any real germ (`cba99382`). At P5 the second pair
  is pushed onto real conics, and P6 removes it (`e775be49`).
- **X312.** [returnarea.md](../X312/returnarea.md) gives the circulation identity: degree $j$ sees the averaged
  shape-$(j+1)$ curl. [returnexample.md](../X312/returnexample.md) gives controls with exact closure and averaged
  force. §5 of it makes the first pointwise failure appear in degree four, for both pair families.
  [returnmode.md](../X312/returnmode.md) gives a linearized P5 control with a first pair. All of these are ACCEPTED in
  the [review](../X312/REVIEW.md). Its next step 1 is the source of this lane.
- **X162 criterion (`46338eb0`).** The first pair is $\chi,D_l\chi$ on the axis.
- **M189 (`a0ec4287`).** For analytic fields the rank-one and nonclosed-line cases die early. It leaves out the
  all-closed definite case and asks for this replacement (its REVIEW, open question 3).
- **M275 O6.1–O6.3.** The jets of $\mathcal L_K g$ on the axis give the circle.

**What is new.** The question is not new: M189 and X312 asked it. What the brief adds:
- **An information bound, drawn from accepted controls.** A proof has to use pointwise force in transverse degree
  four nonlinearly, or information about the actual tori that no Taylor jet carries. Consequently the start the
  X312 referee proposed cannot work by itself for the first pair. That start was a second variation of the
  signed-area identity, tested against the n=2 control.
- **A split of the goal.** The first pair is the main target. The second pair needs a piece of P6 or closure.
- **An interface.** The result fills X313's box "early pairs excluded".
- **The status of $\mathbb R^{2,1}$, stated correctly** (below).

**First test.** This is an argument, not a computation. It took about an hour, mostly reading.
- **The §5 first-pair control.** By returnexample §5 (ACCEPTED, "extensions of bec5ac7b" in the X312 review), it has:
  - an embedded noncircular definite tube with nonzero slope and $w=m$;
  - all angular jets;
  - an exact common normalized return;
  - an exact orbit-averaged force covector;
  - $J\times B-\nabla p=O_4$.

  Any argument that uses only these properties therefore cannot exclude the first pair. By (2) of returnarea, every
  label variation of the circulation ratio is an orbit average of curls. Through the second variation it involves
  shape degree at most three. So such variations are in this class.
- **Conclusion.** The pointwise rows $C_{42},C_{43},Q_4$ (P5) must enter. By returnmode they must enter nonlinearly
  in the wave.
- **Second pair.** The X164 matched conic (29's second witness) passes P5 with periodic intrinsic data. Shortrows and
  nearrows show that every P5 row is needed. Beyond P5, a P6 piece or spatial closure is needed.
- **Definiteness, by hand.** I checked that 08 (with a non-null normal) and O6.1 hold verbatim for a closed
  spacelike curve in $\mathbb R^{2,1}$.
  - O6.1: $\nabla K$ is a constant $\eta$-skew $\Omega$ along $\Gamma$, so $\ddot\gamma=\Omega\dot\gamma$. Only an
    elliptic $\Omega$ has closed nonconstant orbits, and those are circles in spacelike planes.
  - 08: $\tau T+\epsilon kL$ is constant. Its pairing with $\oint T=0$ gives $\tau=0$.
  - So in any proof, definiteness is spent before the ending.
- **Not repeated.** I drafted a sympy translation of the first disk metric to $\mathbb R^{2,1}$, but never saved or
  ran it, so `swarm/M276/brief/` holds no script. X313's brief writer had already done it
  ([lorentz_frame.txt](../X313/brief/lorentz_frame.txt)):
  - $G\to Y_L^2-p^2$;
  - $\operatorname{tr}M\ge2$ is lost;
  - the Riccati $K^{-1}$ term flips.

  The present P5 first-pair proof spends definiteness exactly there ([X164 level5.md l. 27](../X164/level5.md#L27):
  "$G\ne0$, since otherwise reality gives $p=Y=0$").

**Likely failure point.**
- The information that must be used is the P5 rows. In the plateau expansion they have 7,693, 3,576 and 17,527
  terms (`X162/plateau.txt`), and they must enter nonlinearly.
- No definite quantity built from them is known that kills the first sinusoid. A conceptual identity of that kind
  is the whole difficulty.
- In 4 h the likely outcomes are:
  - a periodic-integral proof for the first pair, in the style of X312's moment proofs, with some exceptional
    parameter set left over;
  - or a precise negative: a class of identities and a control satisfying it.
- The second pair is harder still. Closure of the P5 conics at nonzero slope is open (`b99627ae`).

**Recommendation.** Launch.
- *Why it serves the round's aim:* it attacks the largest case trees of the pressure proof, 24–28 (ranks 1 and 4 in
  X312's map; 25 alone is 71,261 s of home build time). Success would also shorten the path of the new theorem
  `fc0f10e6`.
- *What a partial result is worth:* the first pair alone, or a sharp negative, is still useful for X313's route.

What the brief changed against the problem as given, and why:
1. **The information bound replaces the suggested start.** The brief does not prescribe the second variation of the
   signed-area identity. It states why that cannot suffice alone, so that the lane does not spend its four hours
   rediscovering the §5 controls.
2. **The target is split into the first pair and the second pair, with "$h\equiv0$" or "circle" as equivalent
   stronger goals.** The two pairs need different information: P5 for the first; P5 plus a P6 piece or closure for
   the second.
3. **$\mathbb R^{2,1}$ is an optional diagnostic, not a pass/fail test.** The premise "the theorem should fail in
   $\mathbb R^{2,1}$" is established for the vacuum statement (N) (`1120cdc4`, M126 Theorem 2), not for 30. The
   recorded example is rotational with a circular axis and satisfies 30's conclusion. No $\mathbb R^{2,1}$
   counterexample to 30 is known. So "this step must fail in $\mathbb R^{2,1}$" would be an unfounded requirement.
   The brief asks the lane to say where definiteness enters. The user's wording ("the flatness of euclidean space
   also makes sense") matches the recorded pair of negatives in the vacuum problem:
   - flat but indefinite (`1120cdc4`);
   - definite but curved, including a Killing $u$ (`3ce08a68`, X65).
4. **Interface.** The interface with X313's "early pairs excluded" box is named, to avoid overlap.

**Machine note.** Late in this session the volume that holds `/tmp/claude-1000` reported "Disk quota exceeded"
(EDQUOT). Bash output was lost from then on. Repository writes still worked. I deleted nothing.
