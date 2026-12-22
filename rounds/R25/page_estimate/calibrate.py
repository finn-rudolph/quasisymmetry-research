"""Expansion factor of three samples: source excerpt against a complete rewriting (calibration.tex)."""
import sys, re
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure as m
t = open(__file__.rsplit('/', 1)[0] + '/calibration.tex').read()
parts = re.split(r'^%%% SAMPLE (\w).*$', t, flags=re.M)[1:]
new = dict(zip(parts[::2], parts[1::2]))
pre = m.PRE.replace(r'\begin{document}', '\\newtheorem{lemma}{Lemma}\n\\def\\test#1{\\textit{#1} }\\def\\D{\\mathrm d}\\def\\Lie{\\mathcal L}\\def\\B{\\mathbf B}\\def\\divg{\\operatorname{div}}\\def\\eqref#1{(1)}\n\\begin{document}')
g = m.src(('swarm/X162/geometry.md', 66, 76)); p = m.src(('swarm/X158/places.md', 90, 140))
s = m.src(('rounds/R22/strategy/strategy.tex', 561, 586))
a = m.typeset({'A': m.md(m.strip_links_with_math(g)), 'B': m.md(m.strip_links_with_math(p)), 'C': s}, 'calold', raw=True, pre=pre)
b = m.typeset(new, 'calnew', raw=True, pre=pre)
print('errors', a['_errors'], b['_errors'])
for k in 'ABC': print(k, 'source %.2f  complete %.2f  factor %.2f' % (a[k], b[k], b[k] / a[k]))
