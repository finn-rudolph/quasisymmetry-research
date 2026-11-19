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
    """t is a PARAMETER (coefficients in Q(t)); substitution v = -rest/cf exact in Q(t); cleardenom after each step
    (removes all common factors in Q[t]; the pivot factorisations are checked in Python from the PIVPOLY lines)."""
    vars_ = ORDER9 + ORDER10 + REST
    S = r"""
option(redSB); short = 0;
ring R = (0,%(pars)s), (%(vars)s), dp;
int tt0 = timer;
< "%(linefile)s";
proc gexpn(number c)
{
  number hl = %(hp)s; number gl = %(gp)s; number sl = %(sp)s;
  int eh = 0; int eg = 0; int es = 0;
  number q = c / hl;
  while (pardeg(denominator(q)) == 0) { c = q; eh++; q = c / hl; }
  q = c / gl;
  while (pardeg(denominator(q)) == 0) { c = q; eg++; q = c / gl; }
  q = c / sl;
  while (pardeg(denominator(q)) == 0) { c = q; es++; q = c / sl; }
  int ok = (pardeg(numerator(c)) == 0);
  intvec r = eh, eg, es, ok;
  return(r);
}
int nonmono = 0;
proc cdchk(poly f)
{
  // cleardenom(f), and check that the removed factor (ratio of leading coefficients) is a monomial ratio in the
  // guards h0, g0, s0 (so the step is invertible wherever h0 g0 s0 != 0); count violations in the global nonmono
  poly g = cleardenom(f);
  if (g != 0)
  {
    number r = leadcoef(f) / leadcoef(g);
    intvec a = gexpn(numerator(r));
    intvec b = gexpn(denominator(r));
    if (a[4] == 0 || b[4] == 0)
    {
      nonmono = nonmono + 1;
      write(":a %(log)s", "NONMONOMIAL_CONTENT " + string(r));
    }
  }
  return(g);
}
ideal P = RAW;
intvec S = ST;
int n = ncols(P);
int i; int j; int k; int best; int okall = 1; intvec ge;
for (i = 1; i <= n; i++) { P[i] = cdchk(P[i]); }
write(":a %(log)s", "LOADED " + string(n) + " t " + string(timer - tt0));
list ORD = %(ord)s;
intvec PASS = %(pass)s;
ideal PIV;
poly cf; poly rest; number c; intvec bk; intvec key; int d;
for (k = 1; k <= size(ORD); k++)
{
  int vi = ORD[k];
  poly v = var(vi);
  intvec wv = 0:nvars(R); wv[vi] = 1;
  best = 0;
  for (i = 1; i <= ncols(P); i++)
  {
    if (P[i] != 0) { if (S[i] <= PASS[k]) { if (deg(P[i], wv) == 1) {
      cf = diff(P[i], v);
      if (deg(cf) == 0)
      {
        c = leadcoef(cf);
        ge = gexpn(c);
        key = 1 - ge[4], pardeg(numerator(c)), S[i], size(P[i]);
        if (best == 0) { best = i; bk = key; }
        else
        {
          if (key[1] < bk[1] || (key[1] == bk[1] && (key[2] < bk[2] || (key[2] == bk[2] && (key[3] < bk[3] ||
              (key[3] == bk[3] && key[4] < bk[4]))))))
          { best = i; bk = key; }
        }
      }
    } } }
  }
  if (best == 0) { write(":a %(log)s", "FAIL no parameter-only pivot for " + string(v)); okall = 0; break; }
  cf = diff(P[best], v);
  c = leadcoef(cf);
  PIV[k] = cf;
  rest = P[best] - cf * v;
  ge = gexpn(c);
  if (ge[4] == 0) { okall = 0; }
  write(":a %(log)s", "PIVOT " + string(k) + " " + string(v) + " pass " + string(PASS[k]) + " stage " + string(S[best])
        + " row " + string(best) + " h0^" + string(ge[1]) + " g0^" + string(ge[2]) + " s0^" + string(ge[3])
        + " monomial " + string(ge[4]) + " pivot " + string(c) + " terms " + string(size(P[best]))
        + " t " + string(timer - tt0));
  for (j = 1; j <= ncols(P); j++)
  {
    if (j != best && P[j] != 0)
    {
      d = deg(P[j], wv);
      if (d > 0)
      {
        P[j] = cdchk(subst(P[j], v, -rest / c));
        if (S[best] > S[j]) { S[j] = S[best]; }
      }
    }
  }
  P[best] = 0;
  for (i = 1; i <= ncols(P); i++)
  {
    if (P[i] != 0)
    {
      for (j = i + 1; j <= ncols(P); j++)
      {
        if (P[j] != 0) { if (P[j] == P[i] || P[j] == -P[i]) { if (S[j] < S[i]) { S[i] = S[j]; } P[j] = 0; } }
      }
    }
  }
  kill v; kill wv; kill vi;
}
int nrem = 0; int bad = 0;
intvec ws6 = 0:nvars(R); ws6[%(is6)d] = 1;
intvec wel = 0:nvars(R);
for (i = 1; i <= %(nel)d; i++) { wel[i] = 1; }
for (i = 1; i <= ncols(P); i++)
{
  if (P[i] != 0)
  {
    nrem++;
    if (deg(P[i], ws6) > 0) { write(":a %(log)s", "S6V_PRESENT in row " + string(i)); bad = 1; }
    if (deg(P[i], wel) > 0) { write(":a %(log)s", "ELIMINATED_UNKNOWN_LEFT in row " + string(i)); bad = 1; }
  }
}
write(":a %(log)s", "NONMONOMIAL_CONTENT_COUNT " + string(nonmono));
write(":a %(log)s", "REMAINING " + string(nrem) + " all_pivots_monomial " + string(okall) + " s6v_or_elim_left " + string(bad) + " t " + string(timer - tt0));
ring R2 = 0, (%(vars)s, %(pars)s), dp;
short = 0;
ideal P2 = imap(R, P);
ideal PIV2 = imap(R, PIV);
intvec S2 = S;
for (i = 1; i <= ncols(PIV2); i++) { write(":a %(log)s", "PIVPOLY " + string(i) + " " + string(PIV2[i])); }
for (i = 1; i <= ncols(P2); i++)
{
  if (P2[i] != 0) { write(":a %(core)s", "CORE " + string(S2[i]) + " " + string(P2[i])); }
}
write(":a %(log)s", "DONE t " + string(timer - tt0));
quit;
""" % dict(vars=','.join(vars_), linefile=linefile, log=outfile + '.log', core=outfile,
           pars='h0,g0,s0' if base == 'sym' else 't',
           hp='h0' if base == 'sym' else lin(base[0], d[0])[0], gp='g0' if base == 'sym' else lin(base[1], d[1])[0],
           sp='s0' if base == 'sym' else lin(base[2], d[2])[0],
           ord='list(' + ','.join(str(vars_.index(v) + 1) for v in ORDER9 + ORDER10) + ')',
           **{'pass': ','.join(['9'] * len(ORDER9) + ['10'] * len(ORDER10))},
           is6=vars_.index('s6v') + 1, nel=len(ORDER9) + len(ORDER10))
    return S


if __name__ == '__main__':
    linefile, out = sys.argv[1], sys.argv[2]
    if len(sys.argv) > 3 and sys.argv[3] == 'sym':
        base, d = 'sym', None
    else:
        base = [Fraction(x) for x in (sys.argv[3] if len(sys.argv) > 3 else '1,-2,3/2').split(',')]
        d = [Fraction(x) for x in (sys.argv[4] if len(sys.argv) > 4 else '2,3,5').split(',')]
    sfile = out + '.sing'
    for f in (out + '.core', out + '.core.log'):
        if os.path.exists(f):
            os.remove(f)
    open(sfile, 'w').write(script(os.path.abspath(linefile), base, d, os.path.abspath(out) + '.core'))
    t0 = time.time()
    with open(out, 'w') as fo:
        r = subprocess.run(['Singular', '-q', '--no-warn', sfile], stdout=fo, stderr=subprocess.STDOUT, timeout=3000)
    print('Singular exit %d, %.1fs' % (r.returncode, time.time() - t0))
    print(open(out).read()[-3000:])
    print(open(out + '.core.log').read()[-6000:])
