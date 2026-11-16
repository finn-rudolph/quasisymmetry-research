"""Eliminate new fifth-order constants by the exact left kernel."""
import sympy as s,json,pickle
A,nu,I2,Ai,nui,r,x=s.symbols('A nu I2 Ai nui r x')
new=s.symbols('g50 g32 g14 j4 I6')
d=json.load(open('swarm/X31/runs/fifth_model.json'))
rows={k:s.expand(s.sympify(v).subs({Ai:1/A,nui:1/nu})) for k,v in d['rows'].items()}
keys=[k for k,v in rows.items() if v.has(*new)]
M,b=s.linear_eq_to_matrix([rows[k] for k in keys],new)
L=M.T.nullspace()
print('rank',M.rank(),'left dimension',len(L),flush=True)
print('left basis',[[str(s.factor(q)) for q in l] for l in L],flush=True)
cs=[]
for l in L:
    q=s.factor((l.T*b)[0]); print('condition',q,flush=True)
    cs.append(q)
d2=json.load(open('swarm/X31/runs/fifth_reduced.json'))['polynomials']
base=[s.sympify(d2[k]) for k in ('F','D','H','J')]
def transform(f):
    f=s.fraction(s.cancel(f))[0]
    f=s.Poly(f,A,nu,I2).primitive()[1].as_expr()
    f=s.expand(f.subs(nu,r*I2))
    p=s.Poly(f,I2)
    parity=min(k[0] for k,c in p.terms())%2
    p=s.Poly(f/I2**parity,I2)
    out=0
    for (k,),v in p.terms():
        assert k%2==0
        out+=v*x**(k//2)
    return s.Poly(out,A,x,r).primitive()[1].as_expr()
for c in cs:
    q=transform(c)
    quo,q=s.reduced(q,base,A,x,r,order='grevlex')
    q=s.Poly(q,A,x,r).primitive()[1].as_expr()
    base.append(q)
    print('reduced condition',s.factor(q),flush=True)
json.dump({'variables':['A','x','r'],'conditions':[str(f) for f in base],'left_kernel':[[str(v) for v in l] for l in L],'keys':keys,'raw_compatibility':[str(q) for q in cs]},open('swarm/X31/runs/fifth_complete.json','w'),indent=2)
sat=s.Symbol('sat')
ideal=base+[sat*A*x*r*(A*A-1)-1]
def sing(f):return str(s.expand(f)).replace('**','^')
for p in (0,32003,65521):
    txt=f'ring R={p},(sat,A,x,r),dp;\nideal I='+','.join(sing(f) for f in ideal)+';\noption(redSB);\nideal G=std(I);\nG;\nquit;\n'
    open(f'swarm/X31/runs/fifth_complete_{p}.sing','w').write(txt)
