# M30, review 1 of `swarm/M29/guide.pdf` (draft 1, 28 pages)

**How I read.** Once, front to back, in the PDF. Besides the draft I used `refs/` (to check citations) and ran
`swarm/M29/worked_example.py`. I opened no other project file and did not use `swarm/sw`, so "I could not
reconstruct" below always means: not from the guide alone.

**Overall.** The guide answers ten of the eleven questions of `questions.md` (missing: how rigidity sits with the
expansion of Plunk and Helander). The answer, with a status on every item, is on pp. 2–4; Figure 1 is the
architecture; Definition 5 with Proposition 6 says what a jet is; 6.1 says what a finite statement is and why it is
finite; Section 7 gives open questions with entry points; nothing from the stellarator text is explained again. It
failed me in five places, in order of cost: Lemma F (5.6); the parameters of (AX) (6.1); the theorems without
conditions (Section 1 item 2, Table 2); the vacuum set-up (2.4); three different counts for stage 10 (3.3, 4.2,
Question 5).

## 1. Section by section: what I think it said, and where I got lost

**How to read (pp. 1–2).** Said: everything is written and refereed by AI agents; seven status tags; a statement
about jets never constructs or excludes a field by itself. Lost: nowhere. The notation table is what I asked for
but stops too early (item 8 of section 2).

**1. The answer (pp. 2–4).** Said: the problem is open. There is a non-existence theorem for stellarator-symmetric
vacuum fields near their axis, proved as an implication from finite statements about jets at one point that are
verified on samples only; rigidity without conditions near "regular" symmetric equilibria; restrictions on where a
counterexample can live; nothing decided far from symmetry, where non-symmetric jets exist to order 9 and counts
say they stop at 10 or 11. Lost: (a) Theorem 1 (ii) has no condition on $|\mathbf B|$; I did not see where
quasisymmetry is until (9) on p. 12. (b) (AX) is used 16 pages before I learn what kind of statement it is; one
clause would do. (c) Item 2, second bullet: I cannot parse "this holds globally: no analytic quasisymmetric
equilibrium with a compact pressure surface sits next to them in this sense". What is global, close at which
points, and what does it add to the first bullet? (d) "Trigonometric of degree $\le2$" is explained on p. 24.

**2. The problem (pp. 4–7).** Said: quasisymmetry is a divergence-free field $\mathbf u$ with
$\mathbf B\times\mathbf u=\nabla p$ and $\mathbf u\cdot\nabla|\mathbf B|=0$; then $[\mathbf u,\mathbf B]=0$,
$\operatorname{curl}\mathbf B=-\mathbf u-D(p)\mathbf B$, $\mathbf u\cdot\mathbf B=C(p)$, and after division by a
flux function the strain of $\mathbf u$ annihilates $\mathbf B$ and has eigenvalues $(\varsigma,-\varsigma,0)$;
the question is whether $\varsigma$ must vanish. The known solutions are those with a Killing field (four functions
of one variable); three counts suggest there are no others. In vacuum the system is $\mathcal E$ for
$(\chi,\mathbf u)$. This was the best part: I followed the five lines from (1) to the one system and checked (2),
(3), (4), Appendix B and Example 4 by hand. Lost: (a) 2.3(a): "first-order deformations of the $K$-jet that extend
to order 12" comes before jets are defined, and $\mathbf K$ was the Killing field eight lines earlier. (b) 2.4 is
too fast: what is the definition of quasisymmetry for a vacuum field (a pair $\mathbf u$, $\psi$?), why is
$\mathcal E$ equivalent to it when $C\neq0$, and where did $|\mathbf B|$ go? The answer is (9); it belongs here.

**3. The landscape (pp. 7–11).** Said: an analytic counterexample with a regular closed axis and dense field lines
has $C$ a non-zero flux function, has $F=|\mathbf B|^2$ and $G=\mathbf B\cdot\nabla F$ independent on an open dense
set, is nowhere jet-close to a regular symmetric equilibrium and has non-zero strain on a dense set (the italic
sentence on p. 7 is what I will remember). Fifteen construction routes ended in symmetric, isodynamic or
non-toroidal fields. Far from symmetry the problem at a point is of finite type where the strain is not zero; its
first decisive instance, real solutions of the stage-10 conditions, defeated elimination, for five stated reasons.
Lost: (a) Table 2, middle block: the rows are too abbreviated to be statements ("stage-$L$ jet ($L\ge6$) close to a
regular symmetric one", "outside a proper algebraic set $E_{113}=0$ of the data", "across a generic interface"),
and "stage" is defined three pages later. (b) $\mathcal U=\{G\neq0,\ dF\wedge dG\neq0\}$: why is $G\neq0$ part of
it? Page 13 says the points of a symmetry line are never in $\mathcal U$, while Section 5 works on that line under
$W\neq0$. Is $W\neq0$ the same as $dF\wedge dG\neq0$ on a solution, and do the "on $\mathcal U$" rows of Table 2
hold on the line? (c) Three counts for one step: "28 conditions on 23 effective parameters" (pp. 10, 12), "14
conditions on a 9-parameter family of 3-jets" (p. 10), "a 14-dimensional family (9 parameters modulo the gauge
group) ... 14 polynomial functions" (p. 23); and "determined by its 5-jet" next to "3-jets". (d) 3.4: I kept only
the punch line (with pressure some closed non-planar axes pass third order and fail fifth); "non-resonant branch",
"special divisors", $\bar\eta$, "precise QA" are undefined.

**4. Jets (pp. 11–13).** Said: a stage-$L$ jet is the pair of Taylor polynomials of $\chi$ (degree $\le L$) and
$\mathbf u$ (degree $\le L-1$) at a point, satisfying $\mathcal E$ to the degrees that involve no higher
coefficients. Level $n$ enters linearly, $A_n x=b_n(\text{lower levels})$: the kernel gives $n+5$ new parameters,
the cokernel $(n-2)^2$ conditions on the lower levels, of which $\binom{n-2}{2}$ are genuine, namely the Taylor
coefficients of $\Delta(\mathbf u\cdot\nabla F)$, an expression linear in the strain. Parameters minus conditions
peak at 42 (level 7) and reach 0 at level 11, while the symmetric solutions fill dimension $3n+14$: this mismatch
is the difficulty. A statement about jets can only exclude a point of a solution. This section answered my
questions 3, 4 and 6; the "Why" after Proposition 6 is the clearest half page of the guide. I redid levels 1 and 2
by hand and checked that $(n+5)-(n-2)^2$ is unknowns minus equations. Lost: (a) $3n+14$ here against $4K+8$ in
2.3(a): different systems, I suppose; say which free functions give the 3. (b) I think "regular cannot hold for
$L<9$" (p. 3) is the comparison of $3L+14$ with the last row of the table on p. 12 (38 against 40 at $L=8$, 41
against 33 at $L=9$). If so, say it there.

**5. The theorem as an argument (pp. 14–19).** Said: see section 5 below. Figures 1 and 2 work; 5.2–5.5, 5.7 and
5.8 I could follow. Lost in 5.6, badly: (a) Lemma F is about "$k,h,a,g$ satisfying (15)", but its hypothesis and
conclusion are about $s$ and $\mathbf u_0''$, which are not among these functions. The dictionary (16) and the
function $m$ are in Appendices C and D; until then I did not know what the lemma says. (b) "The first four
equations (orders 1 and 3) are five explicit polynomial differential equations, of which four are independent"
reads as a contradiction until one counts real parts. (c) In which space do the symmetric solutions ("$s\equiv0$,
$\mathbf u_0$ affine, $a(x)$ arbitrary") form a family: what are the free data of a general solution of (15)?

**6. The finite statements (pp. 19–22).** Said: each statement is: for all real values of the parameters (the
second jet, sometimes $g$) that satisfy some inequations, the polynomial system of the genuine conditions through
stage $L$ has no real solution, or all its solutions satisfy two more equations. It is decidable in principle and
survives an increase of $L$. All are false over $\mathbb C$, so no Nullstellensatz certificate with free parameters
can exist. Evidence: unit ideals modulo one or two primes at fixed parameter values, a few exact certificates, one
exact one-parameter family; runs with free parameters ran out of memory. Lost: (a) Finite statement 13: the second
jet is $(0,h,1,h-\tfrac g2,2s-h+\tfrac g2)$, but in 4.3 $(h,k,r,t)$ were free and $g$ was a kernel coordinate of
level 3. The script prints the reason ($2a\chi_{xxz}=2a(h^2+2k^2)+2k(r-h)+(1+a^2)g$, hence $g=2k(h-r)$ at $a=0$);
the text does not. The kernel dimensions are given "for $a\neq0$" only, so for (AX) I do not know the numbers of
unknowns and equations. (b) 6.1 adds up, if I add correctly, to 48 unknowns and 40 equations at stage 10; 6.3 says
"20–40 equations in 7–20 unknowns": after which elimination? (c) What does a unit ideal on slices say about the
statement with free parameters? I think: jets exist at most over a proper algebraic subset of the parameters, and
the open point is whether that subset has real points inside the guards. If so, say it: it tells me where a
counterexample could hide. (d) 6.5 is excellent; do not shorten it.

**7. What is open (pp. 22–24).** Said: nine questions, each with what is known, why the method stops and a smallest
step. Lost: Question 2 says "every real solution of the line conditions through stage 10"; in 6.1 "line conditions"
are the optional extra conditions, which (AX) does not have.

**Appendices.** A and B have the right size. C is needed for 5.6 and is not really an appendix. E relies on
`swarm/sw`, which an outside reader does not have; plain `python3` fails (no sympy), while
`.venv/bin/python swarm/M29/worked_example.py` runs in 45 s and prints what 4.3 says.

## 2. What I could not reconstruct

1. The architecture of the main argument: reconstructed (section 5 below).
2. What a jet is: reconstructed (my summary of Section 4).
3. What each finite statement says and why it is finite: yes for the format, for (AX) and, from Table 4, for the
   other five. Not: the size of (AX) at $a=0$, and what the slices imply for free parameters (6(b), 6(c) above).
4. Proved, computed, open: yes, with one exception, the status of the route through (AX) (section 3, item 1).
5. The theorems without conditions near symmetry (p. 3, Table 2): I cannot state one of them with its quantifiers.
   What is "regular" (which matrix, which rank)? Close in which norm, at one point or along a surface? They are the
   only unconditional results; one of them deserves a displayed statement like Theorem 1.
6. How $s$ and $\mathbf u_0''$ are functions of $(k,h,a,g)$ without the appendices; how the three counts for
   stage 10 are related; the relation between $\mathcal U$ and $W\neq0$.
7. Places where I would have had to open a project file to understand a statement (I did not): Table 2, middle
   block (X15, X18, X25, X26); "finite type" with its excluded locus (M21, Corollary D); the complex exceptional
   jets (6.2); the eleven polynomials of Question 2 (M27).
8. Overloaded letters that cost me time in Sections 5 and 6: $K$ (Killing field, jet order, Boozer component);
   $D$ (profile, $\nabla W\cdot(\nabla F\times\nabla G)$, $D\mathbf u$, $D_1$, $D_{11}$); $J$ (current, quarter
   turn, segment of $l$); $n$ (level, normal order, field periods, a complex coefficient in Lemma F); $F$
   ($|\mathbf B|^2$, a polynomial of degree 1338); $I$; $\lambda$; $m$; the prime ($d/dp$, $d/d\psi$, $d/dx$); and
   two different "Lemma F" (p. 10 cites the one of M21).

## 3. Statements that looked wrong or inconsistent

1. Status of Theorem 1. Pages 3 and 18 tag the implication [proved]. But the line system (15), on which Lemma F
   rests, is tagged [proved in outline] (pp. 17, 26), and Lemma F "was refereed by the orchestrator only" and "is
   newer than that audit" (p. 18). By the guide's own definitions the route (AX) plus Lemma F is at most [proved
   in outline]; only the older route through $(P_G)$, (U), (S) can be [proved].
2. Page 5 says that the converse "a symmetry of $(\mathbf B,p)$ forces $\mathbf v$ to be Killing" fails off
   $\mathcal U$ and points to 3.2. The field given there (p. 9) has a translation-invariant $\mathbf B$, but its
   pressure is not invariant. I checked by computer algebra: it is an exact equilibrium,
   $\partial_zp=A^2\alpha\neq0$, and $F=A^2+G^2/(4A^4\alpha^2)$ (rank one). So p. 5 should say "a symmetry of
   $\mathbf B$", as Table 2 does; or else give an example with invariant pressure.
3. The equation of order 1 has 42 terms on p. 17 ($R_1$) and 48 terms on p. 26 ($S_1$).
4. Thresholds near symmetry: "certified at seeds for $L=9,10,11$; it cannot hold for $L<9$" (p. 3) against
   "stage-$L$ jet ($L\ge6$)" and "$C^9$, 8-jet" (p. 8).
5. Lemma F with $h_0=0$: the displayed coefficient of $\operatorname{Re}n$ carries the factor $h_0$ (pp. 17, 27),
   so "then $\operatorname{Re}n=0$" does not follow from what is shown. Which equation gives it?
6. Page 6: "At third order the equations outnumber the unknowns" is given with a reference to [LS]. What [LS]
   says (l. 111) is that Garren and Boozer "argued" this; the third-order count itself is not in `refs/`.

Checks that came out right. All equation numbers of [IPW] used in the guide ((140)–(142), (301), (315)–(317),
(334); I typeset `refs/stellarators.tex` to see the numbers); [BKM] Theorems 4.2, 4.4, 10.5, 10.7 and Section 12;
the line references into [RHB], [CDG] and [LS]. By hand: the identities (2), the normalisation (3), formula (4)
with Appendix B, Example 4, levels 1 and 2 of 4.3, the identity of 6.2, the Hessian in Finite statement 13, and
(16) against the level-3 relation printed by the script (with $a'=ka+t-h$ and $k'=\chi_{xxz}+h^2-k^2$).

## 4. What to cut

- 3.4: to four lines (the punch line and the open vacuum case).
- Table 2, middle block: merge it with Section 1 item 2 and keep three or four rows as full statements.
- 6.3: the example of the parametric certificate to three lines. All memory sizes, queue states and "resubmitted"
  (pp. 10, 21, 22). Table 5 to one line per statement: best exact result, best modular result, what is missing.
- Project history: "the older route (M24, M25, M26)", "the newer route (M27)", "M26 is an audit ... earlier
  summaries had dropped", the older names (P), (B) under Table 4.
- Lane names in running text (about five per paragraph in Sections 3 and 5): keep them in the source columns.
- Theorem 2, the right column of Figure 1 and the five statements other than (AX): mark them as second reading or
  move them to an appendix. For a first reading Theorem 1 with (AX) and Lemma F is the argument.

## 5. The main argument in five minutes

Yes, I can now explain it. A vacuum field $\mathbf B=\nabla\chi$ is quasisymmetric if there is a divergence-free
$\mathbf u$ commuting with $\mathbf B$ with $\mathbf u\cdot\mathbf B=1$; then $\mathbf u\cdot\nabla|\mathbf B|=0$
follows, and the strain $S$ of $\mathbf u$ kills $\mathbf B$. Claim: with stellarator symmetry there is no such
pair with flux tori nested around an elliptic closed axis, if the finite statement (AX) holds.
(1) The half-turn $\sigma$ about the line $l$ reverses $\mathbf B$, so the axis crosses $l$, at a right angle, at a
point $x_0$. On $l$ everything has a parity: the strain is one function $s(x)$ and $\mathbf u$ restricted to $l$ is
a curve $\mathbf u_0(x)$. On the axis $|\mathbf B|$ is constant and $\nabla|\mathbf B|^2\neq0$ (curvature), so
$|\mathbf B|$ is not constant along $l$ at $x_0$. For an elliptic axis $W=\det(\nabla F,\nabla G,\mathbf B)\neq0$
at $x_0$; there $\mathbf u=\nabla F\times\nabla G/W$, so $\mathbf u$ is determined by $\mathbf B$ and analytic.
(2) Algebra at $x_0$. The Taylor polynomials of $(\chi,\mathbf u)$ at $x_0$ form a jet; solving $\mathcal E$ degree
by degree leaves polynomial conditions on the coefficients, the Taylor coefficients of
$\Delta(\mathbf u\cdot\nabla F)$. (AX) asserts that for real jets at such a point the conditions through degree 10
force $s=s'=0$ and $\mathbf u_0''=\mathbf u_0'''=0$ at $x_0$. This is a decidable statement about real solutions
of polynomial equations with three parameters; it is verified at sample parameter values only.
(3) Along $l$ the field is governed by four functions of $x$, which satisfy ordinary differential equations with a
regular singular point at $x_0$. The solutions with a Killing $\mathbf u$ form a family; the indicial factors of
the linearisation about it do not vanish from order 2 on, so a solution that agrees with the family to the order
given by (AX) agrees to all orders: $s\equiv0$ and $\mathbf u_0''\equiv0$ on $l$ near $x_0$ (Lemma F).
(4) This says $S=O(\rho^2)$ along $l$. An induction in the normal order, which uses that $|\mathbf B|$ is not
constant along $l$, gives $S=O(\rho^n)$ for all $n$; by analyticity $S\equiv0$, so $\mathbf u$ is a Killing field.
(5) A Killing field with the closed orbit $\Gamma$ is a rotation. An axisymmetric vacuum field has a flux
function with $\Delta^*\psi=0$, which has no extremum on $\Gamma$ by the maximum principle: no nested tori.
Steps 1, 3, 4, 5 have proofs written and refereed by AI (step 3 the least checked); step 2 is open. Without
stellarator symmetry there is no line and the question is whether real jets with non-zero strain exist at
stage 10 at a general point: undecided.

## 6. The open question I would take first

Not (AX), but item (1) of 6.5 (Question 5, entry point 2), in the form for $\chi$ alone of 5.3: for harmonic $\chi$
with $T=0$ and $D=0$ on $\{W\neq0\}$, why should the strain of $\nabla F\times\nabla G/W$ vanish? It is the reason
for rigidity that needs no machine, and (AX) part (i) would be a special case. The guide gives me enough to start
on paper: (5), (6), (9), (10), (13), (14), the statement of finite type, the helicoid fields as the rank-one
warning, and the fact that the claim is false over $\mathbb C$. To go further I miss four things: one display with
every equation that $S$ satisfies ($S\mathbf B=0$, $\operatorname{tr}S=0$, (10), its transport along $\mathbf B$,
the compatibility of a strain); one explicit complex non-symmetric jet, to see what a real argument has to
exclude; the exact statement of Corollary D with its excluded locus; and a derivation of (10), or at least its
linearised-Ricci form, in an appendix. For the questions that are algebraic geometry proper (the 14-dimensional
family of Question 5, part (ii-b) of (AX)) the guide does not give enough: the polynomials are in the project's
files, and the script stops at level 5.
