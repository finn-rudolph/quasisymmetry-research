# M309 brief notes

- **Closest earlier work.** M294 and its review.
  - M294 settled strict P5 at $n=0$ on the circle fibre. If $j_2\ne0$, then $k=1$, $\sigma=0$, $f_2=b_{11}=0$ and
    $3b_{20}-b_{02}=2$ (verdict 9; `swarm/M294/circle_fibre.txt`, `review/circle_mine.txt`).
  - The referee showed with `review/gs_free.py` that Grad–Shafranov at $\iota(0)=0\ne\iota'(0)$ has no free shape
    data through $\psi_5$.
  - M278 open question 3 asks whether strict jets are truncations of MHS jets one order up.
  - Nothing in the graph or in this round's lanes answers this.
- **What is new.** The order above P5 (the $m=5$ rows and $(R6)_0$), compared with Grad–Shafranov on the Boozer
  disk beyond second order.
- **First test** (`brief/m5_circle.py`, `brief/m5_solve.py`, outputs `.txt`; rows sha256 `d770c2f23b069014…` in
  `scratch/M309_brief/`; internally checked only).
  - The X87 engine extends to $m=5$ on the circle at no cost (0.1 s).
  - On the strict fibre, the $m=5$ rows fix $I_6$ and $\beta_4$ up to one gauge coefficient.
  - With a *guessed* $(R6)_0$, the even cubic data $c_{30},c_{12}$ become functions of $b_{20}$. One odd line
    survives: $c_{21}=c_{03}=-f_3$.
  - $b_4$, $f_4$ and $b_5$ are not read at P6 on the fibre.
- **Problem as given vs brief.**
  - "Radial degrees 6 and 7": at P6, $\beta_5$ is free and $R$ is invertible on odd-degree forms. So for $j_2\ne0$,
    (R7) is vacuous at P6 and only bites at P7, after the $m=6$ rows fix $\beta_5$. The brief therefore asks for P7
    if P6 leaves freedom.
  - I added a check of whether the odd line is a coordinate artifact.
  - I added an optional literal form of M278 open question 3 (non-QS $b_5$). The user's agreed framing is the QS
    hierarchy, which stays the main task.
- **Likely failure point.**
  1. Deciding whether the surviving odd line is gauge or genuine.
  2. The Grad–Shafranov to Boozer-disk map at third order, where the Boozer angle correction may no longer be
     negligible.
  3. P7 needs `STRENGTH[6]` and $\beta_5$ in the sources, which is a small extension of `boozer.py`.
- **Recommendation: launch.**
  - The plan is concrete, the engine works, and the first test already shows that the answer is not simply "P6 =
    GS". There is something to decide (the odd line, the role of P7).
  - It is outside the R25 aim, run by the user's choice.
  - The 2 h budget fits P6 plus the GS comparison. P7 is the stretch.
