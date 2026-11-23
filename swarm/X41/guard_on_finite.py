# Last updated 2026-11-22 21:33 by X41 (Codex), structural assistant
"""Finite-algebra probe of every exact off-support parameter branch; no sampled roots.

Dynamic evaluation splits nonunit coefficients instead of discarding them. Retains
unit, split, Euclidean, and leading-cover witnesses. Q inference needs finite-model proof.
"""
import argparse,gzip,json,time,subprocess,resource,hashlib,itertools
from pathlib import Path
from fractions import Fraction
from flint import nmod_poly,fmpq_poly,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['g_m16','g_m8','g_2','g_8'],required=True)
ap.add_argument('--prime',type=int,default=65521);args=ap.parse_args();line=args.line;p=args.prime;start=time.time()
def load(s):
    d=json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
    if 'serialized_json_parts' not in d:return d
    raw=b''.join(gzip.decompress((H/'runs'/q['file']).read_bytes()) for q in d['serialized_json_parts'])
    assert hashlib.sha256(raw).hexdigest()==d['serialized_sha256'];return json.loads(raw)
el=load('guard_rank_elim_'+line+'.json.gz');fac=load('guard_plane_factors_'+line+'.json.gz')
extra=load('guard_refine_plane_'+line+'.json.gz');bounds=load('guard_refine_norm_'+line+'.json.gz')
assert bounds['status'].startswith('COMPLETE')
names=el['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,z=c.gens()
U=[parse(q['quotient'],c,names) for q in fac['quotient_factorizations']+extra['extra_resultants']]
BP=[parse(q['polynomial'],c,names) for q in el['necessary_polynomials']]
mat=load('guard_module_'+line+'_d3_rank'+('_subset' if line=='g_2' else '')+'.json.gz')
matrix_polys=[[parse(q,c,names) for q in row['coefficients']] for row in mat['linear_rows']]
original=load('guard_offsets_'+line+'.json.gz');n=len(original['normal_names'])
oc=fmpq_mpoly_ctx.get(original['names'],ordering=Ordering.lex)
original_polys=[parse(q['polynomial'],oc,original['names']) for q in original['rows']]
denoms=0
def scalar(q):
    global denoms
    q=Fraction(str(q));assert q.denominator%p,'Nonunit rational input denominator';denoms+=1
    return q.numerator%p*pow(q.denominator%p,-1,p)%p
def poly(q):return nmod_poly([scalar(a) for a in q],p)
def ser(f):return [int(a) for a in f.coeffs()]
def ps(v):return [ser(q) for q in v]
class Split(Exception):
    def __init__(self,a,g):self.a=a;self.g=g
class Ring:
    def __init__(self,W):self.W=W;self.zero=poly([]);self.one=poly([1]);self.z=poly([0,1]);self.units=[];self.traces=[];self.cache={}
    def red(self,a):return a%self.W
    def inv(self,a):
        a=self.red(a);key=tuple(ser(a))
        if key in self.cache:return self.cache[key]
        g,s,t=a.xgcd(self.W)
        if g!=1:raise Split(a,g)
        assert a*s+self.W*t==1;q,s=divmod(s,self.W);t+=q*a;assert a*s+self.W*t==1
        self.units.append({'element':ser(a),'inverse':ser(s),'bezout_W':ser(t)});self.cache[key]=s;return s
    def trim(self,v):
        while v and not v[-1]:v.pop()
        return v
    def add(self,a,b):return self.trim([self.red((a[i] if i<len(a) else self.zero)+(b[i] if i<len(b) else self.zero)) for i in range(max(len(a),len(b)))])
    def neg(self,a):return [-v for v in a]
    def mul(self,a,b):
        if not a or not b:return []
        out=[self.zero]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):out[i+j]+=x*y
        return self.trim([self.red(q) for q in out])
    def scale(self,a,s):return self.trim([self.red(q*s) for q in a])
    def div(self,a,b):
        a=list(a);q=[];s=self.inv(b[-1])
        while a and len(a)>=len(b):
            term=[self.zero]*(len(a)-len(b))+[self.red(a[-1]*s)];q=self.add(q,term);a=self.add(a,self.neg(self.mul(term,b)))
        return q,a
    def gcd(self,a,b,label):
        init=[ps(a),ps(b)];qs=[];ss=[]
        if not a:return self.scale(b,self.inv(b[-1]))
        while b:
            q,r=self.div(a,b);assert self.add(self.mul(q,b),r)==a
            s=self.inv(r[-1]) if r else self.one;qs.append(ps(q));ss.append(ser(s));a,b=b,self.scale(r,s)
        s=self.inv(a[-1]);g=self.scale(a,s)
        self.traces.append({'label':label,'initial':init,'quotients':qs,'remainder_scales':ss,'final_scale':ser(s),'gcd':ps(g)})
        return g
    def coeffA(self,f):
        dd={}
        for m,co in f.to_dict().items():assert m[1]==0;dd.setdefault(m[0],{})[m[2]]=co
        out=[]
        for k in range(max(dd,default=-1)+1):
            d=dd.get(k,{});arr=[0]*(max(d,default=-1)+1)
            for j,co in d.items():arr[j]=co
            out.append(self.red(poly(arr)))
        return self.trim(out)
    def atA(self,f,a0):
        aa=[self.one];zz=[self.one]
        for _ in range(max(f.degrees()[0],0)):aa.append(self.red(aa[-1]*a0))
        for _ in range(max(f.degrees()[2],0)):zz.append(self.red(zz[-1]*self.z))
        dd={}
        for m,co in f.to_dict().items():dd[m[1]]=dd.get(m[1],self.zero)+scalar(co)*self.red(aa[m[0]]*zz[m[2]])
        return self.trim([self.red(dd.get(k,self.zero)) for k in range(max(dd,default=-1)+1)])
    def lcB_atA(self,f,a0):
        d=f.degrees()[1];q=c.from_dict({(m[0],0,m[2]):co for m,co in f.to_dict().items() if m[1]==d})
        v=self.atA(q,a0);return v[0] if v else self.zero
def leading_certificate(W,coeffs):
    g=W;weights=[];wW=poly([1])
    for co in coeffs:
        gg,s,t=g.xgcd(co);weights=[q*s for q in weights]+[t];wW*=s;g=gg
    assert g==wW*W+sum((q*a for q,a in zip(weights,coeffs)),poly([]))
    return {'gcd':ser(g),'coefficients':ps(coeffs),'weights':ps(weights),'weight_W':ser(wW)}
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'prime':p,
     'scope':'MODULAR finite-algebra diagnostic. No Q exclusion without verified leading covers and completion of every branch.','branches':[]}
def save(status):
    out.update({'status':status,'p_unit_input_denominators':denoms})
    raw=(json.dumps(out,separators=(',',':'))+'\n').encode();payload=gzip.compress(raw,mtime=0);tag='guard_off_finite_'+line+'_p'+str(p)
    if len(payload)>=1900000:
        parts=[]
        for i,k in enumerate(range(0,len(raw),1600000)):
            name=tag+'_part'+str(i).zfill(3)+'.txt.gz';block=gzip.compress(raw[k:k+1600000],mtime=0)
            assert len(block)<1900000;(H/'runs'/name).write_bytes(block);parts.append({'file':name,'sha256':hashlib.sha256(block).hexdigest()})
        payload=gzip.compress(json.dumps({'serialized_json_parts':parts,'serialized_sha256':hashlib.sha256(raw).hexdigest()}).encode(),mtime=0)
    (H/'runs'/(tag+'.json.gz')).write_bytes(payload)
def report(s):
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(s,'seconds',round(time.time()-start,3),'rss',rss,flush=True)
    if rss>200000:raise RuntimeError('Light RSS boundary')
def offset_check(W,a0,b0,node):
    rr=Ring(W);node['W']=ser(W);node['units']=rr.units;node['traces']=rr.traces
    def value(f):
        result=rr.zero
        for co in reversed(rr.atA(f,a0)):result=rr.red(result*b0+co)
        return result
    def det(M):
        result=rr.zero;k=len(M)
        for pp in itertools.permutations(range(k)):
            v=rr.one*((-1)**sum(pp[i]>pp[j] for i in range(k) for j in range(i+1,k)))
            for i,j in enumerate(pp):v=rr.red(v*M[i][j])
            result+=v
        return rr.red(result)
    try:
        MM=[[value(f) for f in row] for row in matrix_polys];node['matrix']=[ps(row) for row in MM]
        surviving=W;minors=[]
        for inds in itertools.combinations(range(len(MM)),n):
            d=det([MM[i] for i in inds]);g,s,t=surviving.xgcd(d);assert g==s*surviving+t*d
            minors.append({'rows':list(inds),'determinant':ser(d),'previous':ser(surviving),'s':ser(s),'t':ser(t),'gcd':ser(g)})
            surviving=g
            if surviving==1:break
        node['minor_intersections']=minors
        if surviving==1:node['status']='EMPTY rank-drop base';report('EMPTY rank-drop base '+str(W.degree()));return
        if surviving!=W:
            node['status']='CLOSED rank-drop quotient';node['child']={}
            report('rank-drop parameter degree '+str(W.degree())+' -> '+str(surviving.degree()))
            offset_check(surviving,a0,b0,node['child']);return
        chosen=None;fallback=None
        for inds in itertools.combinations(range(len(MM)),n-1):
            ww=[(-1)**j*det([[MM[i][k] for k in range(n) if k!=j] for i in inds]) for j in range(n)]
            for j,v in enumerate(ww):
                if not v:continue
                if fallback is None:fallback=(inds,j,ww)
                if v.gcd(W)==1:chosen=(inds,j,ww);break
            if chosen is not None:break
        if chosen is None:chosen=fallback
        if chosen is None:node['status']='OPEN rank at most n-2';report(node['status']);return
        inds,j,ww=chosen;iv=rr.inv(ww[j]);direction=[rr.red(v*iv) for v in ww]
        assert all(rr.red(sum((a*b for a,b in zip(row,direction)),rr.zero))==0 for row in MM)
        node['kernel']={'rows':list(inds),'free_index':j,'cofactors':ps(ww),'direction':ps(direction)}
        source=[];leads=[];pows=[]
        for w in direction:pows.append([rr.one]+[rr.red(w**k) for k in range(1,8)])
        for i,f in enumerate(original_polys):
            aa=[rr.one];bb=[rr.one];zz=[rr.one]
            for _ in range(max(f.degrees()[n],0)):aa.append(rr.red(aa[-1]*a0))
            for _ in range(max(f.degrees()[n+1],0)):bb.append(rr.red(bb[-1]*b0))
            for _ in range(max(f.degrees()[n+2],0)):zz.append(rr.red(zz[-1]*rr.z))
            degree=max(sum(m[:n]) for m in f.to_dict());coeff=[rr.zero]*(degree+1)
            for m,co in f.to_dict().items():
                v=scalar(co)*rr.red(aa[m[n]]*bb[m[n+1]]*zz[m[n+2]])
                for j,k in enumerate(m[:n]):v=rr.red(v*pows[j][k])
                coeff[sum(m[:n])]+=v
            coeff=[rr.red(q) for q in coeff];leads.append(coeff[degree]);coeff=rr.trim(coeff)
            source.append({'index':i,'original_offset_degree':int(degree),'polynomial':ps(coeff)})
        node['source_rows']=source;infinity=leading_certificate(W,leads);node['infinity_leading_cover']=infinity
        if infinity['gcd']!=[1]:node['status']='OPEN projective infinity degeneracy';report(node['status']);return
        common=[]
        for q in source:
            vec=[poly(v) for v in q['polynomial']]
            if not vec:continue
            common=rr.gcd(common,vec,'delta original '+str(q['index']))
            if len(common)==1:break
        node['delta_gcd']=ps(common)
        node['status']='EMPTY scalar and infinity' if len(common)==1 else 'OPEN delta degree '+str(len(common)-1)
        report('Wdegree '+str(W.degree())+' '+node['status'])
    except Split as e:
        d=e.g;other,rem=divmod(W,d);assert not rem and d.degree()>0 and other.degree()>0 and d.gcd(other)==1
        node['status']='SPLIT offset';node['split_element']=ser(e.a);node['split_factor']=ser(d);node['children']=[{},{}]
        report('offset split '+str(W.degree())+' -> '+str(d.degree())+'+'+str(other.degree()))
        offset_check(d,a0,b0,node['children'][0]);offset_check(other,a0,b0,node['children'][1])
def recurse(W,AP,node):
    ring=Ring(W);node['W']=ser(W);node['units']=ring.units;node['traces']=ring.traces
    try:
        common=[]
        for i,f in enumerate(AP):
            q=ring.coeffA(f)
            if not q:continue
            common=ring.gcd(common,q,'A source '+str(i))
            if len(common)==1:node['status']='EMPTY A';report('leaf Wdegree '+str(W.degree())+' EMPTY A');return
        node['A_gcd']=ps(common)
        if len(common)!=2:node['status']='OPEN A degree '+str(len(common)-1);report(node['status']);return
        a0=-common[0];node['A0']=ser(a0)
        cover=leading_certificate(W,[ring.lcB_atA(f,a0) for f in BP]);node['B_leading_cover']=cover
        if cover['gcd']!=[1]:node['status']='OPEN B leading-cover degeneracy';report(node['status']);return
        bg=[]
        for i,f in enumerate(BP):
            q=ring.atA(f,a0)
            if not q:continue
            bg=ring.gcd(bg,q,'B necessary '+str(i))
            if len(bg)==1:node['status']='EMPTY B';report('leaf Wdegree '+str(W.degree())+' EMPTY B');return
        node['B_gcd']=ps(bg)
        if len(bg)==2:
            b0=-bg[0];node['B0']=ser(b0);node['status']='FINITE AB';node['offsets']={}
            offset_check(W,a0,b0,node['offsets'])
        else:node['status']='OPEN B degree '+str(len(bg)-1);report(node['status'])
    except Split as e:
        d=e.g;other,rem=divmod(W,d);assert not rem and d.degree()>0 and other.degree()>0
        assert d.gcd(other)==1
        node['status']='SPLIT';node['split_element']=ser(e.a);node['split_factor']=ser(d);node['children']=[{},{}]
        report('split '+str(W.degree())+' -> '+str(d.degree())+'+'+str(other.degree()))
        recurse(d,AP,node['children'][0]);recurse(other,AP,node['children'][1])
    save('PARTIAL: completed finite branches retained')
def rational_cover(Wq,AP,node):
    Wmp=c.from_dict({(0,0,i):co for i,co in enumerate(Wq.coeffs()) if co})
    reduced=[];divisions=[]
    for f in AP:
        q,r=divmod(f,Wmp);assert q*Wmp+r==f;reduced.append(r);divisions.append(str(q))
    node['W_rational']=[str(q) for q in Wq.coeffs()]
    node['A_reduced_sources']=list(map(str,reduced));node['A_reduction_quotients']=divisions
    degrees=[];leads=[];bad=Wq
    for f in reduced:
        if not f:degrees.append(-1);leads.append(fmpq_poly([]));continue
        n=f.degrees()[0];degrees.append(int(n));dd={m[2]:co for m,co in f.to_dict().items() if m[0]==n}
        a=[0]*(max(dd,default=-1)+1)
        for k,co in dd.items():a[k]=co
        lc=fmpq_poly(a);leads.append(lc);bad=bad.gcd(lc)
    node['A_source_degrees']=degrees
    if bad.degree()>0:
        if bad.degree()==Wq.degree():node['status']='OPEN rational vertical A fibre';report(node['status']);return
        good,rem=divmod(Wq,bad);assert not rem and good.gcd(bad)==1
        node['status']='RATIONAL COVER SPLIT';node['bad_leading_factor']=[str(q) for q in bad.coeffs()];node['children']=[{},{}]
        report('rational leading split '+str(Wq.degree())+' -> '+str(good.degree())+'+'+str(bad.degree()))
        rational_cover(good,reduced,node['children'][0]);rational_cover(bad,reduced,node['children'][1]);return
    W=poly(Wq.coeffs());assert W.gcd(W.derivative())==1,'Non-squarefree reduction requires another prime'
    cover=leading_certificate(W,[poly(q.coeffs())%W for q in leads]);node['A_leading_cover']=cover
    if cover['gcd']!=[1]:node['status']='OPEN accidental modular A leading degeneracy';report(node['status']);return
    node['status']='FINITE A COVER';node['tree']={};recurse(W,reduced,node['tree'])
try:
    for entry in bounds['branches']:
        f=parse(entry['intersection'],c,names);arr=[0]*(f.degrees()[2]+1)
        for m,co in f.to_dict().items():assert not any(m[:2]);arr[m[2]]=co
        Wq=fmpq_poly(arr);x=fmpq_poly([0,1])
        while not Wq[0]:Wq,rem=divmod(Wq,x);assert not rem
        Wq/=Wq[Wq.degree()];Wq/=Wq.gcd(Wq.derivative())
        F=parse(entry['first_factor'],c,names);AP=[F]+U
        rec={'index':entry['first_factor_index']};out['branches'].append(rec)
        rational_cover(Wq,AP,rec);save('PARTIAL: completed finite branches retained')
    save('COMPLETE DIAGNOSTIC: inspect every leaf and leading-cover witness before any Q inference')
    report('DONE')
except Exception as e:
    out['error']=str(e);save('UNRESOLVED: '+str(e));raise
