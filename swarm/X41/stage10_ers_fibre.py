# Last updated 2026-11-22 22:22 by X41 (Codex), structural assistant
"""Entire geometric finite-fibre diagnostic for stage10 E=R=S=0."""
import gzip,json,itertools,time,subprocess,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering,nmod_poly
from affine_reduce import parse
from finite_residue import FiniteResidue,NonUnit
H=Path(__file__).resolve().parent;start=time.time();p=65521
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
d=load('stage10_background_probe.json.gz');jr=load('stage10_leading_corank.json.gz')
c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);two=fmpq_mpoly_ctx.get(['A','B'],ordering=Ordering.lex)
def at(f):
    dd={}
    for m,co in f.to_dict().items():dd[m[:2]]=dd.get(m[:2],0)+co*6**m[2]
    return two.from_dict(dd)
back=[at(parse(d['polynomials'][k],c,d['names'])) for k in ['E','R','S']]
wp=parse(jr['ER_ES_fibre_gcd'],two,['A','B']);dummy=FiniteResidue(nmod_poly([1,1],p),p)
coeff=[0]*(wp.degrees()[0]+1)
for m,co in wp.to_dict().items():assert m[1]==0;coeff[m[0]]=co
W=dummy.poly(coeff);W=W*pow(int(W[W.degree()]),-1,p);rawW=W;repeat=W.gcd(W.derivative());W,rem=divmod(W,repeat);assert not rem and W.gcd(W.derivative())==1
module=load('scaled_offset_module_stage10_cubic.json.gz')
matrix=[[at(parse(s,c,d['names'])) for s in row['coefficients']] for row in module['linear_consequences']]
source=load('scaled_offsets_full10.json.gz');old=fmpq_mpoly_ctx.get(source['names'],ordering=Ordering.lex)
src=[parse(row['polynomial'],old,source['names']) for row in source['rows']]
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'prime':p,'r':6,'z':1,'tree':{},'parameter_polynomial_before_radical':dummy.serial(rawW),'repeated_factor':dummy.serial(repeat),
     'scope':'MODULAR entire finite-algebra diagnostic. Generic conclusion needs the separate finite local model and all-degree infinity proof.'}
def run(W,node):
    F=FiniteResidue(W,p);node.update({'W':F.serial(W),'units':F.units,'traces':F.traces})
    def coeffB(f):
        out=[]
        for k in range(max(f.degrees()[1],-1)+1):
            dd={m[0]:co for m,co in f.to_dict().items() if m[1]==k};vv=[0]*(max(dd,default=-1)+1)
            for j,co in dd.items():vv[j]=co
            out.append(F.red(F.poly(vv)))
        return F.trim(out)
    def evalB(f,b0):
        value=F.zero
        for co in reversed(coeffB(f)):value=F.red(value*b0+co)
        return value
    def det(rows):
        ans=F.zero;n=len(rows)
        for perm in itertools.permutations(range(n)):
            v=F.one*((-1)**sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n)))
            for i,j in enumerate(perm):v=F.red(v*rows[i][j])
            ans+=v
        return F.red(ans)
    try:
        bg=[]
        for i,f in enumerate(back):
            vec=coeffB(f)
            if not vec:continue
            bg=F.gcd(bg,vec,'background '+str(i))
            if len(bg)==1:node['status']='EMPTY BACKGROUND';return
        node['B_gcd']=F.pserial(bg)
        if len(bg)>2:
            derivative=[bg[i]*i for i in range(1,len(bg))];repeatB=F.gcd(bg,derivative,'B repeated factor');squarefree,rem=F.divide(bg,repeatB);assert not rem
            node['B_repeated_factor']=F.pserial(repeatB);node['B_squarefree']=F.pserial(squarefree);bg=squarefree
        if len(bg)!=2:node['status']='OPEN B degree '+str(len(bg)-1);return
        b0=-bg[0];node['B0']=F.serial(b0);M=[[evalB(f,b0) for f in row] for row in matrix]
        node['matrix']=[F.pserial(row) for row in M]
        outer=W;mm=[]
        for inds in itertools.combinations(range(len(M)),3):
            v=det([M[i] for i in inds]);g,s,t=outer.xgcd(v);assert g==s*outer+t*v
            mm.append({'rows':list(inds),'value':F.serial(v),'previous':F.serial(outer),'s':F.serial(s),'t':F.serial(t),'gcd':F.serial(g)});outer=g
        node['minor_trace']=mm
        if outer==1:node['status']='EMPTY MATRIX';return
        assert outer==W,'Closed background quotient needs implementation'
        chosen=None;fallback=None
        for a,b in itertools.combinations(range(len(M)),2):
            cross=[M[a][1]*M[b][2]-M[a][2]*M[b][1],M[a][2]*M[b][0]-M[a][0]*M[b][2],M[a][0]*M[b][1]-M[a][1]*M[b][0]]
            cross=[F.red(q) for q in cross]
            for j,q in enumerate(cross):
                if not q:continue
                if fallback is None:fallback=(a,b,j,cross)
                if q.gcd(W)==1:chosen=(a,b,j,cross);break
            if chosen:break
        chosen=chosen or fallback
        if chosen is None:node['status']='OPEN MATRIX RANK<=1';return
        a,b,j,cross=chosen;iv=F.inv(cross[j]);direction=[F.red(q*iv) for q in cross]
        assert all(F.red(sum((x*y for x,y in zip(row,direction)),F.zero))==0 for row in M)
        node['kernel']={'rows':[a,b],'free':j,'direction':F.pserial(direction)}
        source_rows=[];leading=[]
        for i,f in enumerate(src):
            degree=max(sum(m[:3]) for m in f.to_dict());v=[F.zero]*(degree+1)
            for m,co in f.to_dict().items():
                q=F.scalar(co)*pow(6,m[5],p)*F.red(F.t**m[3]*b0**m[4])
                for k,e in enumerate(m[:3]):q=F.red(q*direction[k]**e)
                v[sum(m[:3])]+=q
            v=[F.red(q) for q in v];leading.append(v[degree]);v=F.trim(v)
            source_rows.append({'index':i,'original_degree':degree,'polynomial':F.pserial(v)})
        node['source_rows']=source_rows;infgcd=W
        for q in leading:infgcd=infgcd.gcd(q)
        node['infinity_gcd']=F.serial(infgcd)
        dg=[]
        for row in source_rows:
            v=[F.poly(q) for q in row['polynomial']]
            if not v:continue
            dg=F.gcd(dg,v,'delta original '+str(row['index']))
            if len(dg)==1:break
        node['delta_gcd']=F.pserial(dg)
        node['status']='EMPTY SCALAR AND INFINITY' if len(dg)==1 and infgcd==1 else 'OPEN SCALAR/INFINITY'
    except NonUnit as e:
        g=e.factor;other,rem=divmod(W,g);assert not rem and g.degree()>0 and other.degree()>0 and g.gcd(other)==1
        node.update({'status':'SPLIT','split_element':F.serial(e.element),'split_factor':F.serial(g),'children':[{},{}]})
        run(g,node['children'][0]);run(other,node['children'][1])
    node['p_unit_denominators']=F.denominators
run(W,out['tree'])
data=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(data)<1900000
(H/'runs/stage10_ers_fibre.json.gz').write_bytes(data)
def statuses(node):
    print(node['status'],'A degree',len(node['W'])-1)
    for child in node.get('children',[]):statuses(child)
statuses(out['tree']);print('DONE seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
