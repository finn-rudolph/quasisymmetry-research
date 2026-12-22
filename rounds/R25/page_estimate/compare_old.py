"""The earlier estimate (rounds/R24/Q1_proof_overview, p. 6 and its source list) in this layout.

That estimate typeset the source passages without any expansion: 12+47+59+82 pages for
the circle, 46 for the rotation. Here the same passages, in 11 pt amsart."""
import sys, re, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure as m
t = (m.ROOT / 'rounds/R24/Q1_proof_overview/Q1_proof_overview.tex').read_text()
items = {}; grp = {}
for g, d, rest in re.findall(r'^% (\d) (X\d+|R22 strategy)[: ](.*)$', t, re.M):
    toks = [':' + rest] if d.startswith('R22') else rest.split()
    for k in toks:
        n, _, r = k.partition(':'); L = []
        f = 'rounds/R22/strategy/strategy.tex' if d.startswith('R22') else 'swarm/%s/%s.md' % (d, n)
        for part in (r.split(',') if r else ['']):
            a, _, b = part.partition('-'); L.append(m.src((f, int(a) if a else None, int(b) if b else None)))
        key = 'g%d' % len(items); s = '\n\n'.join(L); items[key] = s if f.endswith('.tex') else m.md(m.strip_links_with_math(s)); grp[key] = (g, d, n)
pre = m.PRE.replace(r'\begin{document}', '\\def\\test#1{#1 }\\def\\lead#1{#1 }\\def\\D{d}\\def\\Lie{\\mathcal L}\\def\\B{\\mathbf B}\\def\\J{\\mathbf J}\\def\\ii{i}\\def\\Hess{H}\\def\\file#1{#1}\\def\\id#1{#1}\\def\\divg{\\operatorname{div}}\\def\\eqref#1{(1)}\\def\\ref#1{1}\\def\\cite#1{[1]}\\def\\label#1{}\n\\begin{document}')
pg = m.typeset(items, 'oldest', raw=True, pre=pre)
c = collections.Counter()
for k, (g, d, n) in grp.items(): c[g] += pg[k]
print(len(items), 'passages', {g: round(x) for g, x in c.items()}, 'circle %.0f, rotation %.0f, all %.0f' % (sum(c[g] for g in '1234'), c['5'], sum(c.values())))
# page size: the same text in the style of the paper
cal = open(__file__.rsplit('/', 1)[0] + '/calibration.tex').read()
x = {'s': '\n'.join(re.split(r'^%%% SAMPLE.*$', cal, flags=re.M)[1:]) , 'p': m.md(m.strip_links_with_math(m.src(('swarm/X162/geometry.md', None, None))))}
lem = '\\newtheorem{lemma}{Lemma}\n\\begin{document}'
a = m.typeset(x, 'sty1', raw=True, pre=m.PRE.replace(r'\begin{document}', lem))
b = m.typeset(x, 'sty2', raw=True, pre=m.PRE.replace('[11pt]', '[12pt,a4paper,reqno]').replace(r'\usepackage{amsmath', '\\usepackage{fullpage}\\usepackage{amsmath', 1).replace(r'\begin{document}', lem))
print('11 pt amsart %.2f %.2f; style of the paper (12 pt, A4, fullpage) %.2f %.2f; ratio %.2f %.2f' % (a['s'], a['p'], b['s'], b['p'], b['s'] / a['s'], b['p'] / a['p']))
