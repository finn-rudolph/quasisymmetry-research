# Last updated 2026-11-22 20:49 by X41 (Codex), structural assistant
"""Generic-z arithmetic on the cubic ORIGINAL guard-line rank-drop cover; no GB."""
import argparse,gzip,json,time,subprocess,resource,hashlib
from pathlib import Path
import sympy as sp
from sympy.polys.agca.extensions import FiniteExtension
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['g_m16','g_m8','g_2','g_8'],required=True)
ap.add_argument('--prime',type=int,default=65521);args=ap.parse_args();line=args.line;prime=args.prime;start=time.time()
def load(name):return json.loads(gzip.decompress((H/'runs'/name).read_bytes()))
d=load('guard_rank_elim_'+line+'.json.gz');matrixdata=load('guard_module_'+line+'_d3_rank'+('_subset' if line=='g_2' else '')+'.json.gz')
src=load('guard_offsets_'+line+'.json.gz');names=d['names'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
As,Bs,zs=sp.symbols('A B z');K=(sp.GF(prime) if prime else sp.QQ).frac_field(zs)
denoms=0
def rat(co):
    global denoms
    if prime:assert int(co.denominator)%prime,'Nonunit rational input denominator'
    denoms+=1
    if prime:return sp.Integer(int(co.numerator)%prime*pow(int(co.denominator)%prime,-1,prime)%prime)
    return sp.Rational(int(co.numerator),int(co.denominator))
def expr(f):
    return sp.Add(*(rat(co)*As**int(m[0])*Bs**int(m[1])*zs**int(m[2]) for m,co in f.to_dict().items()))
Q=parse(d['common_gcd'],ctx,names);assert Q.degrees()[1]==0 and Q.degrees()[0]==3
factor_unit,factors=Q.factor();assert len(factors)==1 and factors[0][1]==3 and factors[0][0].degrees()[0]==1
support=factors[0][0];assert factor_unit*support**3==Q
Qpoly=sp.Poly(expr(support),As,domain=K);E=FiniteExtension(Qpoly);zero,one=E.zero,E.one
extension_phase='A';fixed_A0=None
inverses=[];inverse_cache={};traces=[]
def serial(a):return str(E.to_sympy(a))
def ps(pp):return [serial(a) for a in pp]
def inv(a):
    assert a
    key=serial(a)
    if key in inverse_cache:return inverse_cache[key]
    if a.rep.is_ground:
        b=E.dtype(E.mod.ground_new(K.one/a.rep.LC()),E)
    else:
        ss,tt,gg=a.rep.gcdex(E.mod)
        assert not(ss*a.rep+tt*E.mod-gg)
        if gg.degree()!=0:raise ArithmeticError('Nonunit extension coefficient: split the finite cover')
        b=E.dtype((ss.mul_ground(K.one/gg.LC()))%E.mod,E)
    if a*b-one:
        print('INVERSE_API_CHECK', 'ground',a.rep.is_ground,'degrees',a.rep.degree(),b.rep.degree(),
              'domains',a.rep.dom,b.rep.dom,one.rep.dom,'product',str(E.to_sympy(a*b))[:300],
              'one',str(E.to_sympy(one)),'difference',str(E.to_sympy(a*b-one))[:300],flush=True)
        raise ArithmeticError('Extension inverse verification failed; no mathematical conclusion')
    inverse_cache[key]=b;inverses.append({'extension_phase':extension_phase,'element':key,'inverse':serial(b)})
    return b
def trim(a):
    while a and not a[-1]:a.pop()
    return a
def plus(a,b):return trim([(a[i] if i<len(a) else zero)+(b[i] if i<len(b) else zero) for i in range(max(len(a),len(b)))])
def neg(a):return [-p for p in a]
def times(a,b):
    if not a or not b:return []
    out=[zero]*(len(a)+len(b)-1)
    for i,p in enumerate(a):
        for j,q in enumerate(b):out[i+j]+=p*q
    return trim(out)
def scale(a,q):return trim([p*q for p in a])
def same(a,b):return len(a)==len(b) and all(not(x-y) for x,y in zip(a,b))
def divide(a,b):
    a=list(a);q=[];ib=inv(b[-1])
    while a and len(a)>=len(b):
        term=[zero]*(len(a)-len(b))+[a[-1]*ib];q=plus(q,term);a=plus(a,neg(times(term,b)))
    return q,a
def monitor(label):
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(label,'seconds',round(time.time()-start,3),'rss',rss,flush=True)
    if rss>200000:raise RuntimeError('Light RSS scheduling bound; no mathematical conclusion')
def gcd(a,b,label):
    initial=[ps(a),ps(b)];qs=[];scales=[]
    while b:
        q,rem=divide(a,b);assert same(plus(times(q,b),rem),a)
        s=inv(rem[-1]) if rem else one;qs.append(ps(q));scales.append(serial(s));a,b=b,scale(rem,s)
        monitor(label+' Euclid '+str(len(a)-1)+','+str(len(b)-1))
    s=inv(a[-1]);g=scale(a,s)
    traces.append({'label':label,'extension_phase':extension_phase,'initial':initial,'quotients':qs,'remainder_scales':scales,'final_scale':serial(s),'gcd':ps(g)})
    return g
def coefficient_poly(f):
    groups={}
    for m,co in f.to_dict().items():groups.setdefault(int(m[1]),[]).append(rat(co)*As**int(m[0])*zs**int(m[2]))
    out=[]
    for i in range(max(groups,default=-1)+1):
        value=sp.Add(*groups.get(i,[]))
        if fixed_A0 is not None:value=value.subs(As,fixed_A0)
        out.append(E.from_sympy(value))
    return trim(out)
def evaluate(pp,b):
    out=zero
    for p in reversed(pp):out=out*b+p
    return out
record={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'prime':prime,
        'Q':str(Q),'reduced_A_support':str(support),'cube_unit':str(factor_unit),'monic_A':str(E.modulus.as_expr()),
        'scope':('MODULAR FUNCTION-FIELD DIAGNOSTIC ONLY; requires finite/proper lift.' if prime else 'Exact generic-z certificate over Q(z); parameter denominators remain exceptional finite sets.')}
tag='guard_function_'+line+('_p'+str(prime) if prime else '_Q')
def save(status):
    record.update({'status':status,'unit_inverses':inverses,'euclidean_traces':traces,'checked_rational_denominators':denoms})
    raw=(json.dumps(record,separators=(',',':'),default=int)+'\n').encode();payload=gzip.compress(raw,mtime=0)
    if len(payload)>=1900000:
        parts=[]
        for i,k in enumerate(range(0,len(raw),1600000)):
            name=tag+'_part'+str(i).zfill(3)+'.txt.gz';packed=gzip.compress(raw[k:k+1600000],mtime=0)
            assert len(packed)<1900000;(H/'runs'/name).write_bytes(packed);parts.append({'file':name,'sha256':hashlib.sha256(packed).hexdigest()})
        payload=gzip.compress(json.dumps({'serialized_json_parts':parts,'serialized_sha256':hashlib.sha256(raw).hexdigest()}).encode(),mtime=0)
    (H/'runs'/(tag+'.json.gz')).write_bytes(payload);monitor('SAVED '+status)
try:
    polynomials=[coefficient_poly(parse(r['polynomial'],ctx,names)) for r in d['necessary_polynomials']]
    record['B_polynomials']=[ps(p) for p in polynomials]
    cover=next((i for i,p in enumerate(polynomials) if p and len(p)>1),None);assert cover is not None
    cover_unit=inv(polynomials[cover][-1]);record['finite_B_cover']={'source_index':cover,'degree':len(polynomials[cover])-1,'leading_inverse':serial(cover_unit)}
    bg=[]
    for i,p in enumerate(polynomials):
        if not p:continue
        bg=scale(p,inv(p[-1])) if not bg else gcd(bg,p,'B'+str(i))
        if len(bg)==1:break
    record['B_gcd']=ps(bg)
    if len(bg)==1:save('GENERIC EMPTY: necessary B equations have unit gcd');raise SystemExit()
    # The A support is linear; transfer the finite cover to its remaining B polynomial.
    fixed_A0=E.to_sympy(E.generator);assert not fixed_A0.has(As)
    Bexpr=sum((E.to_sympy(q)*Bs**i for i,q in enumerate(bg)),sp.Integer(0))
    record['A0']=str(fixed_A0);record['B_modulus']=str(Bexpr)
    E=FiniteExtension(sp.Poly(Bexpr,Bs,domain=K));zero,one=E.zero,E.one
    inverse_cache={};extension_phase='B';b0=E.generator;record['B_rank']=len(bg)-1
    save('Finite B cover certified')
    original_matrix=[[evaluate(coefficient_poly(parse(s,ctx,names)),b0) for s in row['coefficients']] for row in matrixdata['linear_rows']]
    M=[row[:] for row in original_matrix];n=len(M[0]);pivot_columns=[];rowops=[];rank=0
    for col in range(n):
        pivot=next((i for i in range(rank,len(M)) if M[i][col]),None)
        if pivot is None:continue
        M[rank],M[pivot]=M[pivot],M[rank];u=inv(M[rank][col]);M[rank]=[v*u for v in M[rank]]
        entries=[]
        for i in range(len(M)):
            if i==rank or not M[i][col]:continue
            q=M[i][col];M[i]=[x-q*y for x,y in zip(M[i],M[rank])];entries.append({'row':i,'factor':serial(q)})
        rowops.append({'column':col,'pivot_row':pivot,'rank_row':rank,'scale':serial(u),'eliminations':entries})
        pivot_columns.append(col);rank+=1;monitor('MATRIX RANK '+str(rank))
    record['matrix']=[ps(row) for row in original_matrix];record['row_operations']=rowops;record['rank']=rank;record['rref']=[ps(row) for row in M]
    if rank==n:save('GENERIC EMPTY: full matrix rank contradicts the rank-drop branch');raise SystemExit()
    if rank!=n-1:save('UNRESOLVED: offset nullity '+str(n-rank));raise SystemExit()
    free=next(i for i in range(n) if i not in pivot_columns);direction=[zero]*n;direction[free]=one
    for i,j in enumerate(pivot_columns):direction[j]=-M[i][free]
    assert all(not sum((a*b for a,b in zip(row,direction)),zero) for row in original_matrix)
    record['direction']=ps(direction);record['free_offset']=free
    old=fmpq_mpoly_ctx.get(src['names'],ordering=Ordering.lex);used=[];dg=[]
    for rr in src['rows']:
        f=parse(rr['polynomial'],old,src['names']);groups={}
        for m,co in f.to_dict().items():
            ex=m[:n];group=groups.setdefault(ex,{})
            group[(m[n],m[n+1],m[n+2])]=co
        pp=[zero]*(max(sum(ex) for ex in groups)+1)
        for ex,dd in groups.items():
            val=evaluate(coefficient_poly(ctx.from_dict(dd)),b0)
            for q,k in zip(direction,ex):val*=q**int(k)
            pp[sum(ex)]+=val
        p=trim(pp);used.append({'index':rr['index'],'original_offset_degree':rr['offset_degree'],'polynomial':ps(p)})
        monitor('ORIGINAL ROW '+str(rr['index'])+' delta degree '+str(len(p)-1))
        if not p:continue
        dg=scale(p,inv(p[-1])) if not dg else gcd(dg,p,'delta'+str(rr['index']))
        if len(dg)==1:break
    record['original_rows']=used;record['delta_gcd']=ps(dg)
    save('GENERIC EMPTY: original scalar equations have unit gcd' if len(dg)==1 else 'UNRESOLVED: scalar gcd degree '+str(len(dg)-1))
except Exception as exc:
    record['error']=str(exc);save('UNRESOLVED: '+str(exc));raise
