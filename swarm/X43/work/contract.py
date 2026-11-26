# Last updated 2026-11-26 18:27 by X43
"""Contract the annihilator of f to the designated parameters, from an exact DRL basis."""
import argparse
import sys
from pathlib import Path

from qslib import msolve, singular
from inputs import digest

def contract(src, f, parameters, timeout, memory, control):
    pi = msolve.parse_input(src.read_text())
    assert pi.report.ok and pi.char
    names = list(pi.variables)
    G = msolve.read_answer(str(src)+'.out', 'g2')
    if not G.ok:
        raise ValueError(G.reason)
    nonpar = [v for v in names if v not in parameters]
    assert set(names)-set(nonpar) == set(parameters)
    # The tests below use compact printed replies even if the input basis is large.
    gb = '1' if G.is_unit else ',\n'.join(g.replace(' ','') for g in G.basis)
    code = f'''ring r={pi.char},({','.join(names)}),dp;
option(redSB);
ideal G={gb};
attrib(G,"isSB",1);
poly f={f}; ideal C;
if (reduce(f,G)==0) {{ C=1; }} else {{
  ideal B=quotient(G,ideal(f));
  C=std(eliminate(B,{'*'.join(nonpar)}));
}}
int i; int j; list L;
for(i=1;i<=size(C);i++){{
 print("GEN "+string(C[i]));
 print("MEM "+string(reduce(C[i]*f,G)==0));
 L=factorize(C[i]);
 for(j=1;j<=size(L[1]);j++){{print("FAC "+string(L[1][j])+" MULT "+string(L[2][j]));}}
}}
print("COUNT "+string(size(C)));
'''
    if control:
        code += f'print("CONTROL "+string(size(C)==1 && C[1]==({control})));\n'
    r = singular.run(code, timeout=timeout, max_rss_gb=memory)
    print('CONTRACT',src.name,digest(src),'theta^k',f,'time',round(r.seconds,1),'rss_KiB',r.peak_rss_kb,'ok',r.ok,r.reason,flush=True)
    lines = [z for z in r.output.splitlines() if z.startswith(('GEN ','FAC ','MEM ','COUNT ','CONTROL '))]
    print('\n'.join(lines))
    return r.ok and any(z.startswith('COUNT ') for z in lines) and 'MEM 0' not in lines and (not control or 'CONTROL 1' in lines)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('src',type=Path); ap.add_argument('power'); ap.add_argument('--params',default='h0,g0')
    ap.add_argument('--timeout',type=int,default=900); ap.add_argument('--memory',type=float,default=2.6)
    ap.add_argument('--control',default='')
    a=ap.parse_args()
    sys.exit(0 if contract(a.src,a.power,a.params.split(','),a.timeout,a.memory,a.control) else 3)
