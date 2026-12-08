"""M164 first test: factor the (u,v,z)-top forms of the eight census polynomials with r symbolic (weights a b c)."""
import os; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # the repository root
import sys
from qslib import singular
a, b, c = map(int, sys.argv[1:4])
lines = [l.split(" ", 1) for l in open(ROOT + "/swarm/M164/brief/census8.txt").read().splitlines()]
body = f"ring A=(0,r),(u,v,z),wp({a},{b},{c}); short=0;\n"
for k, p in lines:
    body += f"poly f={p}; intvec wt={a},{b},{c}; poly T=jet(f,deg(f,wt),wt)-jet(f,deg(f,wt)-1,wt);\n"
    body += f'print("TOP {k} deg "+string(deg(f,wt))); print(factorize(T)); kill f; kill T; kill wt;\n'
out = singular.run(body, timeout=300, max_rss_gb=1.0)
print(out.summary())
if not out.ok: print(out.error_lines[:5]); raise SystemExit(3)
print(out.output[:6000])
