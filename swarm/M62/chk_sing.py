"""M62 Part A, second checker: (A1) and (A2) in Singular.  Off python-flint, off m46lib, off qslib, off the first
checker (chk_flint.py) and the M62 prior parser.  The JSON exports are converted to Singular text by tosing.py (json,
gzip, fractions); the e50 files (Singular text written by e50line / elim_line.py) are read by Singular as they are (the
core file's 'CORE <stage> <poly>' lines are only wrapped into assignments).  Singular does every polynomial identity;
this driver only writes the scripts, prints the sha256 of every file, runs Singular, scans its FULL output for errors
('? error', 'halt', missing DONE) and does the bookkeeping (bijection, stages, term counts against the sources).

(A1)  chk_sing.py a1 <e50 dump .sing> <qexp dump .json> <workdir> [name=value: specialise the qexp rows in Singular]
      For each e50 row E_i and qexp row Q_j with stage(Q_j) <= stage(E_i): are they related by Q_j = m E_i or
      E_i = m Q_j with m a non-zero TERM in (h0, g0, s0) only (m = lead(Q_j)/lead(E_i), then the identity
      Q_j - m E_i == 0 in Q[jets, h0, g0, s0])?  PASS iff every qexp row has such a partner of the SAME stage (one e50
      row each) and every other e50 row is such a multiple of a qexp row of lower or equal stage (a duplicate: qexp
      drops a condition identical to an earlier one, e50 does not).  The ratios are printed.
(A2)  chk_sing.py a2 <e50 core file> <e50 core .log> <CORE10 .json.gz> <workdir>
      E_i (stage s) == s_i C_j (same stage), s_i = +-1, as polynomials in Q[x, h0, g0, s0]; C_14 - (2h0 - g0) C_2 == 0;
      PASS iff the matching is a bijection between E and C minus {C_14}, every stage-9 polynomial of CORE10 is its
      stage-10 list's, and the 18 pivots agree (variable, stage, polynomial up to sign).
"""
import sys, os, re, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tosing as TS      # noqa: E402

PARS = ['h0', 'g0', 's0']
KEYWORDS = {'ideal', 'RAW', 'intvec', 'ST'}


def run_singular(script, workdir, tag, timeout=3000):
    sf = os.path.join(workdir, tag + '.sing')
    open(sf, 'w').write(script)
    t0 = time.time()
    r = subprocess.run(['Singular', '-q', '--no-warn', '--no-rc', sf], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       timeout=timeout)
    out = r.stdout.decode()
    open(os.path.join(workdir, tag + '.sout.txt'), 'w').write(out)
    errs = [l for l in out.splitlines() if '? ' in l or 'error' in l.lower() or 'halt' in l.lower()]
    print('Singular %s: exit %d, %.1fs, %d output lines, %d error lines%s' % (
        sf, r.returncode, time.time() - t0, len(out.splitlines()), len(errs), (': ' + ' | '.join(errs[:5])) if errs else ''))
    return out, (r.returncode == 0 and not errs and 'DONE' in out.splitlines())


def ring_decl(idset):
    jets = sorted(n for n in idset if n not in PARS)
    allv = jets + PARS
    w = ','.join('1' if n not in PARS else '0' for n in allv)
    return 'ring R = 0, (%s), dp;\nshort = 0;\nintvec wj = %s;\n' % (','.join(allv), w), allv


def hashes_cmd(paths):
    return 'int rc = system("sh", "sha256sum %s");\n' % ' '.join("'%s'" % p for p in paths)


def a1(dump, qjson, workdir, spec=None):
    print('e50 dump %s sha256 %s' % (dump, TS.sha(dump)))
    print('qexp dump %s sha256 %s' % (qjson, TS.sha(qjson)))
    txt = open(dump).read()
    m = re.search(r'ideal RAW =\n(.*);\nintvec ST = ([0-9,]+);', txt, re.S)
    assert m, 'dump format'
    rows_txt = m.group(1).split(',\n')
    st_e = [int(x) for x in m.group(2).split(',')]
    assert len(rows_txt) == len(st_e), 'dump: %d rows, %d stages' % (len(rows_txt), len(st_e))
    nt_e = [TS.nterms_text(r) for r in rows_txt]
    names, conds, D = TS.qexp_json(qjson)
    qtxt = [TS.poly_text(d, names) for st, lab, d in conds]
    st_q = [st for st, lab, d in conds]
    labs = [lab for st, lab, d in conds]
    nt_q = [len([c for c in d.values() if c != 0]) for st, lab, d in conds]
    ids = (TS.idents(m.group(1)) | set().union(*[TS.idents(t) for t in qtxt])) - KEYWORDS
    qconv = os.path.join(workdir, 'a1_qexp_conv.sing')
    with open(qconv, 'w') as fo:
        fo.write('ideal Q =\n' + ',\n'.join(qtxt) + ';\n')
        fo.write('intvec SQ = %s;\n' % ','.join(map(str, st_q)))
    print('converted qexp dump -> %s sha256 %s' % (qconv, TS.sha(qconv)))
    rd, allv = ring_decl(ids)
    S = rd + hashes_cmd([dump, qconv]) + '< "%s";\n< "%s";\n' % (dump, qconv) + r'''
int ne = ncols(RAW); int nq = ncols(Q); int i; int j; poly m;
"NE " + string(ne) + " NQ " + string(nq) + " NST " + string(size(ST)) + " NSQ " + string(size(SQ));
for (i = 1; i <= ne; i++) { "SIZEE " + string(i) + " " + string(size(RAW[i])); }
for (j = 1; j <= nq; j++) { "SIZEQ " + string(j) + " " + string(size(Q[j])); }
SPECLINE
for (j = 1; j <= nq; j++) { "SIZEQS " + string(j) + " " + string(size(Q[j])); }
for (i = 1; i <= ne; i++)
{
  for (j = 1; j <= nq; j++)
  {
    if (SQ[j] <= ST[i]) { if (RAW[i] != 0) { if (Q[j] != 0)
    {
      m = lead(Q[j]) / lead(RAW[i]);
      if (m != 0)
      {
        if (size(m) == 1) { if (deg(m, wj) == 0) { if (Q[j] - m * RAW[i] == 0)
        { "MATCH " + string(i) + " " + string(j) + " Q=m*E m=" + string(m); } } }
      }
      else
      {
        m = lead(RAW[i]) / lead(Q[j]);
        if (m != 0) { if (size(m) == 1) { if (deg(m, wj) == 0) { if (RAW[i] - m * Q[j] == 0)
        { "MATCH " + string(i) + " " + string(j) + " E=m*Q m=" + string(m); } } } }
      }
    } } }
  }
}
"DONE";
quit;
'''
    if spec:
        nm, val = spec.split('=')
        assert nm in PARS and re.match(r'^-?\d+$', val)
        S = S.replace('SPECLINE', 'Q = subst(Q, %s, %s);  // the qexp rows specialised after their elimination' % (nm, val))
    else:
        S = S.replace('SPECLINE', '')
    out, ok = run_singular(S, workdir, 'a1_check')
    for l in out.splitlines():
        if re.match(r'^[0-9a-f]{64}  ', l):
            print('  Singular read: ' + l)
    sz = re.search(r'^NE (\d+) NQ (\d+) NST (\d+) NSQ (\d+)$', out, re.M)
    ne, nq = (int(sz.group(1)), int(sz.group(2))) if sz else (-1, -1)
    sze = {int(a): int(b) for a, b in re.findall(r'^SIZEE (\d+) (\d+)$', out, re.M)}
    szq = {int(a): int(b) for a, b in re.findall(r'^SIZEQ (\d+) (\d+)$', out, re.M)}
    bad_sizes = [('E', i) for i in range(1, ne + 1) if sze.get(i) != nt_e[i - 1]] + \
                [('Q', j) for j in range(1, nq + 1) if szq.get(j) != nt_q[j - 1]]
    szs = {int(a): int(b) for a, b in re.findall(r'^SIZEQS (\d+) (\d+)$', out, re.M)}
    zeroq = [j for j in range(1, nq + 1) if szs.get(j) == 0]
    if spec:
        print('qexp rows specialised at %s: %d become zero: %s' % (spec, len(zeroq), ['%d:%s' % (st_q[j - 1], labs[j - 1]) for j in zeroq]))
    matches = [(int(a), int(b), c, d) for a, b, c, d in re.findall(r'^MATCH (\d+) (\d+) (\S+) m=(.*)$', out, re.M)]
    rel = {(i, j): '%s %s' % (kind, mm) for i, j, kind, mm in matches}
    prim, used = {}, set()                       # one same-stage e50 partner per qexp row (first free one)
    for j in range(1, nq + 1):
        if j in zeroq:
            continue
        for i in range(1, ne + 1):
            if i not in used and st_e[i - 1] == st_q[j - 1] and (i, j) in rel:
                prim[j] = i; used.add(i)
                break
    dup = {i: [j for j in range(1, nq + 1) if (i, j) in rel] for i in range(1, ne + 1) if i not in used}
    ratios = {}
    for j, i in prim.items():
        ratios.setdefault(rel[(i, j)], []).append('%d:%s' % (st_q[j - 1], labs[j - 1]))
    print('rows: e50 %d (stages %s), qexp %d; term counts read by Singular = sources: %s' % (
        ne, {w: st_e.count(w) for w in sorted(set(st_e))}, nq, 'yes' if not bad_sizes else 'NO %s' % bad_sizes[:5]))
    for k, v in sorted(ratios.items(), key=lambda kv: -len(kv[1])):
        print('  ratio %s: %d rows%s' % (k, len(v), '' if len(v) > 5 else ' ' + str(v)))
    for i, js in sorted(dup.items()):
        if js:
            print('  e50 row %d (stage %d) has no same-stage partner left: duplicate of qexp %s' % (
                i, st_e[i - 1], ['%d:%s %s' % (st_q[j - 1], labs[j - 1], rel[(i, j)]) for j in js]))
    nomatch_e = [i for i, js in dup.items() if not js]
    nomatch_q = ['%d:%s' % (st_q[j - 1], labs[j - 1]) for j in range(1, nq + 1) if j not in prim and j not in zeroq]
    print('e50 rows: %d, paired %d, duplicates %d, without partner %s; qexp rows: %d, without a same-stage partner %s' % (
        ne, len(prim), len(dup) - len(nomatch_e), nomatch_e, nq, nomatch_q))
    verdict = (ok and not bad_sizes and not nomatch_e and not nomatch_q and len(prim) == nq - len(zeroq)
               and nq == len(conds) and ne == len(st_e))
    print('A1 SINGULAR: %s' % ('PASS (every qexp row = term * an e50 row of the same stage; the other e50 rows are '
                               'duplicates of qexp rows of lower or equal stage)' if verdict else 'FAIL'))
    return verdict


def a2(core, corelog, c10gz, workdir):
    for p in (core, corelog, c10gz):
        print('read %s sha256 %s' % (p, TS.sha(p)))
    E, SE = [], []
    for l in open(core):
        if not l.strip():
            continue
        tag, st, poly = l.rstrip('\n').split(' ', 2)
        assert tag == 'CORE'
        E.append(poly); SE.append(int(st))
    piv = {}
    for l in open(corelog):
        mm = re.match(r'^PIVOT (\d+) (\S+) pass (\d+) stage (\d+) ', l)
        if mm:
            piv.setdefault(int(mm.group(1)), {}).update(var=mm.group(2), stage=int(mm.group(4)))
        mm = re.match(r'^PIVPOLY (\d+) (\S+)$', l.rstrip('\n'))
        if mm:
            piv.setdefault(int(mm.group(1)), {}).update(poly=mm.group(2))
    names, c9, c10, elim, D = TS.core10_json(c10gz)
    st_c = [9 if any(d == d9 for d9 in c9) else 10 for d in c10]
    c9_in_c10 = [any(d9 == d for d in c10) for d9 in c9]
    print('CORE10: stage9 %d polynomials (each in the stage10 list: %s), stage10 %d; e50 core %d polynomials, stages %s' % (
        len(c9), all(c9_in_c10), len(c10), len(E), {w: SE.count(w) for w in sorted(set(SE))}))
    ctxt = [TS.poly_text(d, names) for d in c10]
    c9txt = [TS.poly_text(d, names) for d in c9]
    nt_c = [len([c for c in d.values() if c != 0]) for d in c10]
    nt_e = [TS.nterms_text(p) for p in E]
    ids = set()
    for t in ctxt + E + [p.get('poly', '0') for p in piv.values()] + [p for v, s, p in elim]:
        ids |= TS.idents(t)
    c10conv = os.path.join(workdir, 'a2_core10_conv.sing')
    with open(c10conv, 'w') as fo:
        fo.write('ideal C =\n' + ',\n'.join(ctxt) + ';\n')
        fo.write('intvec SC = %s;\n' % ','.join(map(str, st_c)))
        fo.write('ideal C9 =\n' + ',\n'.join(c9txt) + ';\n')
        fo.write('ideal CP = %s;\n' % ','.join(p for v, s, p in elim))
    econv = os.path.join(workdir, 'a2_e50core_conv.sing')
    with open(econv, 'w') as fo:
        fo.write('ideal E =\n' + ',\n'.join(E) + ';\n')
        fo.write('intvec SE = %s;\n' % ','.join(map(str, SE)))
        fo.write('ideal EP = %s;\n' % ','.join(piv[k]['poly'] for k in sorted(piv)))
    print('converted: %s sha256 %s; %s sha256 %s' % (c10conv, TS.sha(c10conv), econv, TS.sha(econv)))
    rd, allv = ring_decl(ids)
    S = rd + hashes_cmd([c10conv, econv]) + '< "%s";\n< "%s";\n' % (c10conv, econv) + r'''
int nc = ncols(C); int ne = ncols(E); int i; int j; poly d;
"NC " + string(nc) + " NE " + string(ne) + " NC9 " + string(ncols(C9)) + " NCP " + string(ncols(CP)) + " NEP " + string(ncols(EP));
for (j = 1; j <= nc; j++) { "SIZEC " + string(j) + " " + string(size(C[j])); }
for (i = 1; i <= ne; i++) { "SIZEE " + string(i) + " " + string(size(E[i])); }
for (i = 1; i <= ncols(C9); i++) { for (j = 1; j <= nc; j++) { if (C9[i] - C[j] == 0) { "C9IN " + string(i) + " " + string(j); } } }
for (i = 1; i <= ne; i++)
{
  for (j = 1; j <= nc; j++)
  {
    if (SE[i] == SC[j])
    {
      if (E[i] - C[j] == 0) { "MATCH " + string(i) + " " + string(j) + " 1"; }
      else { if (E[i] + C[j] == 0) { "MATCH " + string(i) + " " + string(j) + " -1"; } }
    }
  }
}
d = C[15] - (2*h0 - g0) * C[3];
"F14 " + string(d == 0) + " C15_nonzero " + string(C[15] != 0);
for (i = 1; i <= ncols(EP); i++)
{
  if (EP[i] - CP[i] == 0) { "PIV " + string(i) + " 1"; }
  else { if (EP[i] + CP[i] == 0) { "PIV " + string(i) + " -1"; } else { "PIV " + string(i) + " 0"; } }
}
"DONE";
quit;
'''
    out, ok = run_singular(S, workdir, 'a2_check')
    for l in out.splitlines():
        if re.match(r'^[0-9a-f]{64}  ', l):
            print('  Singular read: ' + l)
    sz = re.search(r'^NC (\d+) NE (\d+) NC9 (\d+) NCP (\d+) NEP (\d+)$', out, re.M)
    nc, ne = (int(sz.group(1)), int(sz.group(2))) if sz else (-1, -1)
    szc = {int(a): int(b) for a, b in re.findall(r'^SIZEC (\d+) (\d+)$', out, re.M)}
    sze = {int(a): int(b) for a, b in re.findall(r'^SIZEE (\d+) (\d+)$', out, re.M)}
    bad_sizes = [('C', j) for j in range(1, nc + 1) if szc.get(j) != nt_c[j - 1]] + \
                [('E', i) for i in range(1, ne + 1) if sze.get(i) != nt_e[i - 1]]
    c9in = re.findall(r'^C9IN (\d+) (\d+)$', out, re.M)
    matches = [(int(a), int(b), int(c)) for a, b, c in re.findall(r'^MATCH (\d+) (\d+) (-?1)$', out, re.M)]
    me, mc = {}, {}
    for i, j, s in matches:
        me.setdefault(i, []).append((j, s))
        mc.setdefault(j, []).append(i)
    f14 = re.search(r'^F14 (\d) C15_nonzero (\d)$', out, re.M)
    f14ok = bool(f14) and f14.group(1) == '1' and f14.group(2) == '1'
    pv = {int(a): int(b) for a, b in re.findall(r'^PIV (\d+) (-?\d)$', out, re.M)}
    piv_ok = (len(piv) == len(elim) and all(pv.get(k) in (1, -1) for k in sorted(piv))
              and all(piv[k]['var'] == elim[k - 1][0] and piv[k]['stage'] == elim[k - 1][1] for k in sorted(piv)))
    unmatched_c = [j - 1 for j in range(1, nc + 1) if len(mc.get(j, [])) != 1]   # 0-based CORE10 indices
    bij = (all(len(me.get(i, [])) == 1 for i in range(1, ne + 1)) and unmatched_c == [14] and nc == len(c10)
           and ne == len(E))
    print('term counts read by Singular = sources: %s; stage-9 polynomials of CORE10 found in its stage-10 list: %d of %d' % (
        'yes' if not bad_sizes else 'NO %s' % bad_sizes[:5], len(set(a for a, b in c9in)), len(c9)))
    print('matches (e50 i -> CORE10 j (0-based), sign): %s' % ' '.join('%d->%d(%+d)' % (i - 1, j - 1, s) for i, j, s in sorted(matches)))
    print('e50 polynomials without a unique partner: %s; CORE10 polynomials without a unique partner (0-based): %s' % (
        [i - 1 for i in range(1, ne + 1) if len(me.get(i, [])) != 1], unmatched_c))
    print('C_14 - (2h0 - g0) C_2 == 0 (C_14 != 0): %s' % f14ok)
    print('pivots: %d e50, %d CORE10; same variable and stage, polynomial equal up to sign: %s; signs %s' % (
        len(piv), len(elim), piv_ok, [pv.get(k) for k in sorted(piv)]))
    verdict = ok and bij and f14ok and piv_ok and not bad_sizes and len(set(a for a, b in c9in)) == len(c9)
    print('A2 SINGULAR: %s' % ('PASS (E = +-C bijectively off C_14, equal stages; C_14 = (2h0 - g0) C_2; pivots equal up to sign)'
                               if verdict else 'FAIL'))
    return verdict


if __name__ == '__main__':
    t0 = time.time()
    mode = sys.argv[1]
    if mode == 'a1':
        a1(*sys.argv[2:5], spec=(sys.argv[5] if len(sys.argv) > 5 else None))
    elif mode == 'a2':
        a2(*sys.argv[2:6])
    print('done %.1fs' % (time.time() - t0))
