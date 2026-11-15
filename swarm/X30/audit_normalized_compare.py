"""Independent coefficientwise exact check of the normalized recurrence.

Compare symbolic-eta epsilon<=1 data with the direct y generator, and its
y=1 epsilon<=2 specialization with every X28 eta=-1 coefficient.  No
producer module is imported, and equality uses exact sparse coefficient
maps after a monomial substitution, not random evaluation.
"""
import gzip,json,pickle,time,sys
from pathlib import Path
import sympy as s

nmax=int(sys.argv[1]) if len(sys.argv)>1 else 4
mode=int(sys.argv[2]) if len(sys.argv)>2 else 2
emax=int(sys.argv[3]) if len(sys.argv)>3 else 2
start=time.time()
oldnames='eta nu P z b20 b2c b31 b33 b40 b42 b44 j P2 I4 k2 t2'.split()
newnames='y nu p w c20 c2c c31 c33 c40 c42 c44 J Q K k2 T'.split()
ov=s.symbols(' '.join(oldnames));nv=s.symbols(' '.join(newnames))
eta,nu=ov[:2];y=nv[0]
# Eta/nu weights of the variable substitutions, excluding eta and nu themselves.
ew=[1,0,2,-2,2,2,3,3,4,4,4,2,4,0,0,-2]
nw=[0,1,0,1,0,0,0,0,0,0,0,1,0,1,0,1]

def numerator_terms(expr,variables,denvars):
    # Every retained coefficient is either real or pure imaginary.
    if expr.has(s.I):expr=expr/s.I
    num,den=s.fraction(s.cancel(expr))
    dp=s.Poly(den,*denvars,domain=s.QQ)
    assert len(dp.terms())==1,(denvars,den)
    ex,dc=dp.terms()[0]
    return s.Poly(num,*variables,domain=s.QQ).terms(),ex,dc

def old_normalize(expr,order,fixed_eta=False):
    terms,de,dc=numerator_terms(expr,ov,(eta,nu))
    out={}
    for m,c in terms:
        ep=sum(a*b for a,b in zip(m,ew))-de[0]-(order+1)
        np=sum(a*b for a,b in zip(m,nw))-de[1]
        if fixed_eta:
            c=c*((-1)**ep if ep>=0 else s.Rational(-1)**ep)
            yp=0
        else:
            assert ep%4==0,(order,ep,m)
            yp=ep//4
        key=(yp,np,*m[2:])
        out[key]=out.get(key,s.S.Zero)+c/dc
    return {k:v for k,v in out.items() if v}

def new_normalize(expr,fixed_y=False):
    if fixed_y:expr=expr.subs(y,1)
    terms,de,dc=numerator_terms(expr,nv,(y,nu))
    out={}
    for m,c in terms:
        key=(m[0]-de[0],m[1]-de[1],*m[2:])
        out[key]=out.get(key,s.S.Zero)+c/dc
    return {k:v for k,v in out.items() if v}

prefix='swarm/X30/runs/audit_normalized_mode%d_e%d_n%d'%(mode,emax,nmax)
new=pickle.load(gzip.open(prefix+'.pkl.gz','rb'))
nj=json.load(gzip.open(prefix+'.json.gz','rt'))
assert {n:{k:str(v) for k,v in rs.items()} for n,rs in new['constraints']}=={
    q['order']:{tuple(r['key']):r['coefficient'] for r in q['rows']} for q in nj['constraints']}
nd=dict(new['constraints']);counts={}
source='swarm/X30/runs/eta_mode%d_etaNuP_e1_n%d.pkl.gz'%(mode,nmax)
old=pickle.load(gzip.open(source,'rb'))
count=0
for order,rows in old['constraints']:
    target={k:v for k,v in nd[order].items() if k[3]<=1}
    assert rows.keys()==target.keys(),(order,rows.keys()^target.keys())
    for key,value in rows.items():
        a=old_normalize(value,order);b=new_normalize(target[key])
        assert a==b,(order,key,'symbolic eta difference',len(a),len(b))
        count+=1
counts['symbolic_eta_linear']=count
print('PASS symbolic eta: every epsilon<=1 coefficient exactly matches',count,flush=True)
if mode==2:
    oldjson=json.load(open('swarm/X28/runs/circular_parametric_nuP_e%d_n%d.json'%(emax,nmax)))
    count=0
    for item in oldjson['constraints']:
        order=item['order']
        rows={tuple(r['key']):s.sympify(r['coefficient']) for r in item['rows']}
        allkeys=rows.keys()|nd[order].keys()
        for key in allkeys:
            a=old_normalize(rows.get(key,s.S.Zero),order,True)
            b=new_normalize(nd[order].get(key,s.S.Zero),True)
            assert a==b,(order,key,'eta=-1 difference',len(a),len(b))
            count+=1
    counts['eta_minus_one_quadratic']=count
    print('PASS eta=-1: every retained X28 quadratic coefficient exactly matches',count,flush=True)
result={'verified':True,'mode':mode,'physical_order':nmax,'epsilon_degree':emax,
        'method':'exact rational monomial substitutions and sparse coefficient equality',
        'counts':counts,'seconds':time.time()-start}
Path('swarm/X30/runs/audit_normalized_compare_n%d.json'%nmax).write_text(json.dumps(result,indent=2)+'\n')
print('COMPLETE seconds',result['seconds'],flush=True)
