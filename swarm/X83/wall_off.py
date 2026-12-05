"""Exact invariant part at B different from 0,1,4. Run from the repository root."""
import argparse
from pathlib import Path

import sympy as sp
from qslib import singular

parser = argparse.ArgumentParser()
parser.add_argument("branch", choices=["F", "G"])
parser.add_argument("--prime", type=int, default=0)
parser.add_argument("--timeout", type=int, default=180)
args = parser.parse_args()
X, B, L, P, u, v, du, dv = sp.symbols("X B L P u v du dv")
omF, omG, hFF = sp.symbols("omF omG hFF")
face = dict(line.split("|") for line in Path("swarm/X83/brief/vwall_faces.txt").read_text().splitlines())
W, M, N, C, H = [sp.sympify(face[k]) for k in ("L4_W11","W30","W31","C3","H43")]
fu, fv = (sp.cancel(g) for g in sp.linsolve((W,M), (u,v)).args[0])
field = [1-X**2, B*(2*P-L), fu, fv]
state = [X, B, L, P]
def D(f):
    return sp.cancel(sum(sp.diff(f, z)*a for z,a in zip(state,field)))
def on_field(f):
    return sp.cancel(f.xreplace({u:fu, v:fv, du:D(fu), dv:D(fv)}))
def primitive(f):
    return sp.Poly(sp.fraction(sp.cancel(f))[0],*state).clear_denoms()[1].primitive()[1].as_expr()
q = sp.cancel(C.xreplace({u:fu,v:fv,omF:0,omG:0,hFF:0}))
dq = sp.cancel(D(q)/(1-X**2))
# H43 only uses q and its first derivative. Substitution omF=0 gives the right
# representative once the omitted second jet is shown to have zero coefficient.
q0,q1,q2=sp.symbols("q0 q1 q2")
H=sp.expand(H.xreplace({hFF:q0-X*q1+X**2*q2/2,omF:q2/2,omG:(q1-X*q2)/2}))
assert not H.has(q2)
hn=primitive(on_field(H).subs({q0:q,q1:dq}))
fac = sp.factor_list(primitive(on_field(N)))[1]
F,G=[g for g,e in sorted(fac,key=lambda it:sp.Poly(it[0],*state).total_degree()) if g.has(L,P)]
assert sp.Poly(F,*state).total_degree()==2 and sp.Poly(G,*state).total_degree()==8
den = B*(B-1)*(B-4)
vf = [sp.expand(sp.cancel(4*den*z)) for z in field]
def fmt(f):
    return str(f).replace('**','^')

script = [f'ring r={args.prime},(P,L,B,X),dp;', 'LIB "elim.lib";', 'option(redSB);',
          "poly gd="+fmt(den*(1-X**2))+";",
          'proc D(poly f){return('+'+'.join("("+fmt(a)+")*diff(f,"+str(z)+")" for z,a in zip(state,vf))+');}']
# Work in characteristic zero on the whole space. Keep X in the differential
# polynomial ring until all differentiations have been taken.
selected = F if args.branch=="F" else G
script += ["ideal S="+fmt(selected)+","+fmt(hn)+";",
           'S=std(sat(S,gd)[1]);', 'ideal J; int i,j;', 'string rep="";',
           'for(i=0;i<=6;i++){ rep=rep+string(i)+" dim "+string(dim(S))+" gens "+string(size(S))+newline;',
           'if(size(S)==1 && S[1]==1){break;} J=S; for(j=1;j<=size(S);j++){J=J+D(S[j]);} S=std(sat(J,gd)[1]);}',
           singular.emit("dimensions","rep"), singular.emit("first","S[1]"), singular.emit("dim","dim(S)")]
print("branch",args.branch,"prime",args.prime,"G degrees",sp.Poly(G,L,P).total_degree(),sp.Poly(G,X).degree(),"H factors",[(sp.Poly(g,*state).total_degree(),e) for g,e in sp.factor_list(hn)[1]],flush=True)
result=singular.run('\n'.join(script),timeout=args.timeout,max_rss_gb=2.5)
print(result.summary(),flush=True)
if result.ok:
    for k,val in result.values.items(): print(k,val[:4000])
if not result.ok or result.values["dim"]!="-1":
    print("NO UNIT CERTIFICATE"); raise SystemExit(3)
