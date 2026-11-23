# Last updated 2026-11-22 21:31 by X41 (Codex), structural assistant
"""Finite-algebra probe of every exact off-support parameter branch; no sampled roots.

Dynamic evaluation splits nonunit coefficients instead of discarding them. Retains
unit, split, Euclidean, and leading-cover witnesses. Q inference needs finite-model proof.
"""
import argparse,gzip,json,time,subprocess,resource,hashlib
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
        node['B_gcd']=ps(bg);node['status']='OPEN B degree '+str(len(bg)-1);report(node['status'])
    except Split as e:
        d=e.g;other,rem=divmod(W,d);assert not rem and d.degree()>0 and other.degree()>0
        assert d.gcd(other)==1
        node['status']='SPLIT';node['split_element']=ser(e.a);node['split_factor']=ser(d);node['children']=[{},{}]
        report('split '+str(W.degree())+' -> '+str(d.degree())+'+'+str(other.degree()))
        recurse(d,AP,node['children'][0]);recurse(other,AP,node['children'][1])
    save('PARTIAL: completed finite branches retained')
try:
    for entry in bounds['branches']:
        f=parse(entry['intersection'],c,names);arr=[0]*(f.degrees()[2]+1)
        for m,co in f.to_dict().items():assert not any(m[:2]);arr[m[2]]=co
        Wq=fmpq_poly(arr);x=fmpq_poly([0,1])
        while not Wq[0]:Wq,rem=divmod(Wq,x);assert not rem
        Wq/=Wq[Wq.degree()];Wq/=Wq.gcd(Wq.derivative());W=poly(Wq.coeffs());assert W.gcd(W.derivative())==1,'Non-squarefree reduction requires another prime'
        F=parse(entry['first_factor'],c,names);AP=[F]+U
        initial=Ring(W);leads=[]
        for f in AP:
            n=f.degrees()[0];lc=c.from_dict({m:co for m,co in f.to_dict().items() if m[0]==n})/A**n
            q=initial.coeffA(lc);leads.append(q[0] if q else initial.zero)
        cover=leading_certificate(W,leads)
        rec={'index':entry['first_factor_index'],'W_rational':[str(q) for q in Wq.coeffs()],
             'A_source_degrees':[int(f.degrees()[0]) for f in AP],'A_leading_cover':cover,'tree':{}}
        out['branches'].append(rec)
        if cover['gcd']!=[1]:rec['tree']['status']='OPEN A leading-cover degeneracy';report(rec['tree']['status']);continue
        recurse(W,AP,rec['tree']);save('PARTIAL: completed finite branches retained')
    save('COMPLETE DIAGNOSTIC: inspect every leaf and leading-cover witness before any Q inference')
    report('DONE')
except Exception as e:
    out['error']=str(e);save('UNRESOLVED: '+str(e));raise
