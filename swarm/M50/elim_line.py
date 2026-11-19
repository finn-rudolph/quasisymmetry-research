"""M50 step 3, part 2: elimination in Singular, on the line p0 + t*dir, of the 18 unknowns of CORE10 (its order:
14 in pass 9 using rows of stage <= 9, then a7v, ni7, nr7, s5v in pass 10), from e50's conditions (e50line.py output).

The Singular code below is written here (no qexp, flint or qslib in the loop).  For each unknown v, in CORE10's order:
  candidates = rows of stage <= pass, linear in v, coefficient cf = d/dv depending on t only, cf(0) != 0 (p0 = t=0);
  preference: cf = constant * h0^a g0^b s0^c on the line (factor test by the roots of h0(t), g0(t), s0(t)), then
  cf constant, then lowest stage, then fewest terms;
  every other row f with deg_v f = d > 0 becomes sum_k coeff_k(f) (-rest)^k cf^(d-k) (fraction-free), then guard
  factors h0(t), g0(t), s0(t) are divided out and the integer content removed (cleardenom); duplicates dropped.
Output: one line per pivot (variable, stage, pivot factorisation, row label index), the remaining polynomials
("CORE <stage> <poly>"), and checks: s6v absent from the core, no eliminated unknown left.

usage: elim_line.py <line .sing file from e50line.py> <out file> [base=1,-2,3/2] [dir=2,3,5]
"""
import sys, os, subprocess, time
from fractions import Fraction

ORDER9 = 'a6v ni6 nr6 a5v ni5 nr5 a4v ni4 nr4 s4v a3v ni3 s3v a2v'.split()
ORDER10 = 'a7v ni7 nr7 s5v'.split()
REST = ['s6v', 's1v', 's2v', 'nr2', 'nr3', 'ni2']


def lin(b, d):
    """b + d t as a Singular polynomial with integer coefficients (scaled), and its root"""
    b, d = Fraction(b), Fraction(d)
    den = b.denominator * d.denominator // __import__('math').gcd(b.denominator, d.denominator)
    B, D = int(b * den), int(d * den)
    root = -b / d
    return '%d+%d*t' % (B, D), '%d/%d' % (root.numerator, root.denominator)


def script(linefile, base, d, outfile):
    vars_ = ORDER9 + ORDER10 + REST + ['t']
    (hp, hr), (gp, gr), (sp, sr) = [lin(b, dd) for b, dd in zip(base, d)]
    S = r'''
option(redSB); short = 0;
ring R = 0, (%(vars)s), dp;
int tt0 = timer;
< "%(linefile)s";
poly hl = %(hp)s; poly gl = %(gp)s; poly sl = %(sp)s;
number rh = %(hr)s; number rg = %(gr)s; number rs = %(sr)s;
intvec wnt = %(wnt)s;
proc stripg(poly f)
{
  if (f == 0) { return(f); }
  while (subst(f, t, rh) == 0) { f = division(f, hl)[1][1,1]; }
  while (subst(f, t, rg) == 0) { f = division(f, gl)[1][1,1]; }
  while (subst(f, t, rs) == 0) { f = division(f, sl)[1][1,1]; }
  return(cleardenom(f));
}
proc gexp(poly c)
{
  int eh = 0; int eg = 0; int es = 0;
  while (subst(c, t, rh) == 0) { c = division(c, hl)[1][1,1]; eh++; }
  while (subst(c, t, rg) == 0) { c = division(c, gl)[1][1,1]; eg++; }
  while (subst(c, t, rs) == 0) { c = division(c, sl)[1][1,1]; es++; }
  int ok = (deg(c) == 0);
  intvec r = eh, eg, es, ok;
  return(r);
}
ideal P = RAW;
intvec S = ST;
int n = ncols(P);
for (int i0 = 1; i0 <= n; i0++) { P[i0] = stripg(P[i0]); }
list ORD = %(ord)s;
intvec PASS = %(pass)s;
int k; int i; int j; int e; int d; int best; int okall = 1;
poly cf; poly rest; poly mr; poly pw; poly acc; matrix C; intvec ge; intvec bk; intvec key;
for (k = 1; k <= size(ORD); k++)
{
  int vi = ORD[k];
  poly v = var(vi);
  intvec wv = 0:nvars(R); wv[vi] = 1;
  best = 0;
  for (i = 1; i <= ncols(P); i++)
  {
    if (P[i] == 0) { continue; }
    if (S[i] > PASS[k]) { continue; }
    if (deg(P[i], wv) != 1) { continue; }
    cf = diff(P[i], v);
    if (deg(cf, wnt) != 0) { continue; }
    if (subst(cf, t, 0) == 0) { continue; }
    ge = gexp(cf);
    key = 1 - ge[4], deg(cf), S[i], size(P[i]);
    if (best == 0) { best = i; bk = key; }
    else
    {
      if (key[1] < bk[1] || (key[1] == bk[1] && (key[2] < bk[2] || (key[2] == bk[2] && (key[3] < bk[3] ||
          (key[3] == bk[3] && key[4] < bk[4])))))) { best = i; bk = key; }
    }
  }
  if (best == 0) { print("FAIL no t-only pivot for " + string(v)); okall = 0; break; }
  cf = diff(P[best], v);
  ge = gexp(cf);
  rest = P[best] - cf * v;
  number lc = leadcoef(cf);
  print("PIVOT " + string(v) + " pass " + string(PASS[k]) + " stage " + string(S[best]) + " row " + string(best)
        + " h0^" + string(ge[1]) + " g0^" + string(ge[2]) + " s0^" + string(ge[3]) + " monomial " + string(ge[4])
        + " deg_t " + string(deg(cf)) + " pivot " + string(cf) + " terms " + string(size(P[best]))
        + " t " + string(timer - tt0));
  if (ge[4] == 0) { okall = 0; }
  for (j = 1; j <= ncols(P); j++)
  {
    if (j == best || P[j] == 0) { continue; }
    d = deg(P[j], wv);
    if (d <= 0) { continue; }
    C = coeffs(P[j], v);
    acc = 0; mr = -rest; pw = 1;
    for (e = 0; e <= d; e++) { acc = acc + C[e + 1, 1] * pw * cf^(d - e); pw = pw * mr; }
    P[j] = stripg(acc);
    if (S[best] > S[j]) { S[j] = S[best]; }
  }
  P[best] = 0;
  for (i = 1; i <= ncols(P); i++)
  {
    if (P[i] == 0) { continue; }
    for (j = i + 1; j <= ncols(P); j++)
    {
      if (P[j] == 0) { continue; }
      if (P[j] == P[i] || P[j] == -P[i]) { if (S[j] < S[i]) { S[i] = S[j]; } P[j] = 0; }
    }
  }
  kill v; kill wv; kill lc;
}
int nrem = 0; int bad = 0;
intvec ws6 = 0:nvars(R); ws6[%(is6)d] = 1;
intvec wel = 0:nvars(R);
for (i = 1; i <= %(nel)d; i++) { wel[i] = 1; }
for (i = 1; i <= ncols(P); i++)
{
  if (P[i] == 0) { continue; }
  nrem++;
  if (deg(P[i], ws6) > 0) { print("S6V_PRESENT in row " + string(i)); bad = 1; }
  if (deg(P[i], wel) > 0) { print("ELIMINATED_UNKNOWN_LEFT in row " + string(i)); bad = 1; }
}
print("REMAINING " + string(nrem) + " ok_pivots " + string(okall) + " s6v_or_elim_left " + string(bad) + " t " + string(timer - tt0));
link lk = ":w %(outfile)s";
for (i = 1; i <= ncols(P); i++)
{
  if (P[i] == 0) { continue; }
  write(lk, "CORE " + string(S[i]) + " " + string(P[i]));
}
close(lk);
print("DONE t " + string(timer - tt0));
quit;
''' % dict(vars=','.join(vars_), linefile=linefile, hp=hp, gp=gp, sp=sp, hr=hr, gr=gr, sr=sr,
           wnt=','.join('0' if v == 't' else '1' for v in vars_),
           ord='list(' + ','.join(str(vars_.index(v) + 1) for v in ORDER9 + ORDER10) + ')',
           **{'pass': ','.join(['9'] * len(ORDER9) + ['10'] * len(ORDER10))},
           is6=vars_.index('s6v') + 1, nel=len(ORDER9) + len(ORDER10), outfile=outfile)
    return S


if __name__ == '__main__':
    linefile, out = sys.argv[1], sys.argv[2]
    base = [Fraction(x) for x in (sys.argv[3] if len(sys.argv) > 3 else '1,-2,3/2').split(',')]
    d = [Fraction(x) for x in (sys.argv[4] if len(sys.argv) > 4 else '2,3,5').split(',')]
    sfile = out + '.sing'
    open(sfile, 'w').write(script(os.path.abspath(linefile), base, d, os.path.abspath(out) + '.core'))
    t0 = time.time()
    with open(out, 'w') as fo:
        r = subprocess.run(['Singular', '-q', '--no-warn', sfile], stdout=fo, stderr=subprocess.STDOUT, timeout=3000)
    print('Singular exit %d, %.1fs' % (r.returncode, time.time() - t0))
    print(open(out).read()[-3000:])
