# Last updated 2026-11-22 23:06 by X41 (Codex), structural assistant
"""Whole finite residue-algebra probes on explicit T parameter curves.

Arithmetic alone is modular. Record all potential finite/properness defects.
"""
import argparse,gzip,json,time,subprocess,itertools,hashlib,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering,nmod_poly
from affine_reduce import parse
from finite_residue import FiniteResidue,NonUnit
H=Path(__file__).resolve().parent;start=time.time();p=65521
ap=argparse.ArgumentParser();ap.add_argument('--case',choices=['JL','RS'],required=True);ap.add_argument('--terms',type=int,required=True);ap.add_argument('--rvalue',type=int,default=6);args=ap.parse_args();rv=args.rvalue
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
d=load('stage10_T_parameter.json.gz');names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
case=next(q for q in d['cases'] if ''.join(q['pair'])==args.case);info,power=next(q for q in case['factors'] if q[0]['term_count']==args.terms)
Wq=sum((parse(load(s)['polynomial'],c,names) for s in info['sum_shards']),c.constant(0));assert hashlib.sha256(str(Wq).encode()).hexdigest()==info['sha256_polynomial']
dummy=FiniteResidue(nmod_poly([1,1],p),p)
def coeffs(f,var):
    v=[0]*(max(int(f.degrees()[var]),-1)+1)
    for m,a in f.to_dict().items():
        assert not m[0] and (var==3 or not m[3]);v[m[var]]=(v[m[var]]+dummy.scalar(a)*pow(rv,int(m[2]),p))%p
    return nmod_poly(v,p)
Wraw=coeffs(Wq,3);assert Wraw.degree()==Wq.degrees()[3]
W=Wraw*pow(int(Wraw[Wraw.degree()]),-1,p);Wrad,rem=divmod(W,W.gcd(W.derivative()));assert not rem;Wrad=Wrad*pow(int(Wrad[Wrad.degree()]),-1,p)
back=[parse(d['substitutions'][k]['primitive'],c,names) for k in case['pair']]
ta,tc=[parse(d[k],c,names) for k in ['T_A_leading','T_constant']]
background_labels=list(case['pair'])
if args.case=='JL':
    for filename,label in [('scaled_offset_scalar.json.gz','L1'),('scaled_offset_scalar09.json.gz','L9')]:
        ss=load(filename);f=parse(ss['equations'][1]['primitive_linear'],c,names);degree=int(f.degrees()[0]);q=c.constant(0)
        for a in range(degree+1):
            cc=c.from_dict({(0,m[1],m[2],m[3]):co for m,co in f.to_dict().items() if m[0]==a})
            q+=cc*(-tc)**a*ta**(degree-a)
        back.append(q);background_labels.append(label)
module=load('scaled_offset_module_stage10_cubic.json.gz');matrix=[[parse(s,c,names) for s in row['coefficients']] for row in module['linear_consequences']]
source=load('scaled_offsets_full10.json.gz');old=fmpq_mpoly_ctx.get(source['names'],ordering=Ordering.lex);src=[parse(row['polynomial'],old,source['names']) for row in source['rows']]
for f in src:
    for co in f.to_dict().values():dummy.scalar(co)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'prime':p,'rvalue':rv,'case':args.case,'curve':info,
 'W_raw':dummy.serial(Wraw),'W_monic':dummy.serial(W),'W_radical':dummy.serial(Wrad),'p_integral_source_coefficients':dummy.denominators,
 'scope':'Entire modular curve fibre with exact original rows. Generic-curve exclusion still needs the finite/proper model and retained leading/rank/infinity checks.','tree':{}}
def run(W,node):
    F=FiniteResidue(W,p);node.update({'W':F.serial(W),'units':F.units,'traces':F.traces})
    def coefficientB(f):
        v=[]
        for b in range(max(int(f.degrees()[1]),-1)+1):
            vv=[0]*(max((int(m[3]) for m in f.to_dict() if m[1]==b),default=-1)+1)
            for m,co in f.to_dict().items():
                if m[1]==b:
                    assert not m[0];vv[m[3]]=(vv[m[3]]+F.scalar(co)*pow(rv,int(m[2]),p))%p
            v.append(F.red(F.poly(vv)))
        return F.trim(v)
    def parameters(f):
        v=coefficientB(f);assert len(v)<=1;return v[0] if v else F.zero
    def evalAB(f,A0,B0):
        va=[F.one];vb=[F.one]
        for j in range(max(int(f.degrees()[0]),0)):va.append(F.red(va[-1]*A0))
        for j in range(max(int(f.degrees()[1]),0)):vb.append(F.red(vb[-1]*B0))
        value=F.zero
        for m,co in f.to_dict().items():value+=F.scalar(co)*pow(rv,int(m[2]),p)*F.red(va[m[0]]*vb[m[1]]*F.t**m[3])
        return F.red(value)
    def det(R):return F.red(R[0][0]*(R[1][1]*R[2][2]-R[1][2]*R[2][1])-R[0][1]*(R[1][0]*R[2][2]-R[1][2]*R[2][0])+R[0][2]*(R[1][0]*R[2][1]-R[1][1]*R[2][0]))
    try:
        F.inv(F.t);A0=F.red(-parameters(tc)*F.inv(parameters(ta)));node['A0']=F.serial(A0)
        coeff=[coefficientB(f) for f in back];cover=[]
        for i,(f,v) in enumerate(zip(back,coeff)):
            if len(v)==f.degrees()[1]+1 and v[-1].gcd(W)==1:
                iv=F.inv(v[-1]);cover.append({'source':background_labels[i],'generic_B_degree':int(f.degrees()[1]),'leading':F.serial(v[-1]),'inverse':F.serial(iv)})
        node['finite_B_cover_options']=cover
        bg=[]
        for i,v in enumerate(coeff):
            if v:bg=F.gcd(bg,v,'background '+background_labels[i])
        node['B_gcd']=F.pserial(bg)
        if len(bg)==1:node['status']='EMPTY BACKGROUND';return
        if len(bg)>2:
            repeated=F.gcd(bg,[F.red(i*bg[i]) for i in range(1,len(bg))],'B geometric support')
            radical,remainder=F.divide(bg,repeated);assert not remainder
            node['B_geometric_radical']=F.pserial(radical);bg=radical
        if len(bg)!=2:node['status']='OPEN B degree '+str(len(bg)-1);return
        B0=-bg[0];node['B0']=F.serial(B0);M=[[evalAB(f,A0,B0) for f in row] for row in matrix];node['matrix']=[F.pserial(row) for row in M]
        assert all(not det([M[i] for i in inds]) for inds in itertools.combinations(range(len(M)),3))
        chosen=None;fallback=None
        for a,b in itertools.combinations(range(len(M)),2):
            cross=[F.red(M[a][1]*M[b][2]-M[a][2]*M[b][1]),F.red(M[a][2]*M[b][0]-M[a][0]*M[b][2]),F.red(M[a][0]*M[b][1]-M[a][1]*M[b][0])]
            for j,q in enumerate(cross):
                if not q:continue
                if fallback is None:fallback=(a,b,j,cross)
                if q.gcd(W)==1:chosen=(a,b,j,cross);break
            if chosen:break
        chosen=chosen or fallback
        if chosen is None:node['status']='OPEN MATRIX RANK<=1';return
        a,b,j,cross=chosen;iv=F.inv(cross[j]);direction=[F.red(q*iv) for q in cross];assert all(not F.red(sum((x*y for x,y in zip(row,direction)),F.zero)) for row in M)
        node['kernel']={'rows':[a,b],'free':j,'direction':F.pserial(direction)}
        vals=direction+[A0,B0,nmod_poly([rv],p),F.t];maximum=[max(max(int(f.degrees()[i]),0) for f in src) for i in range(7)];powers=[]
        for value,n in zip(vals,maximum):
            vv=[F.one]
            for k in range(n):vv.append(F.red(vv[-1]*value))
            powers.append(vv)
        rows=[];lead=[];running=[]
        for i,f in enumerate(src):
            degree=max(sum(m[:3]) for m in f.to_dict());zero_constant=all(sum(m[:3]) for m in f.to_dict());v=[F.zero]*(degree+1)
            for m,co in f.to_dict().items():
                val=nmod_poly([F.scalar(co)],p)
                for pp,k in zip(powers,m):val=F.red(val*pp[k])
                v[sum(m[:3])]+=val
            v=[F.red(q) for q in v]
            if zero_constant:assert not v[0];v=v[1:];degree-=1
            lead.append(v[degree]);v=F.trim(v);rows.append({'index':i,'divided_by_delta':bool(zero_constant),'original_used_degree':int(degree),'polynomial':F.pserial(v)})
            if v and len(running)!=1:running=F.gcd(running,v,'original scalar '+str(i))
        infinity=W
        for q in lead:infinity=infinity.gcd(q)
        node.update({'source_rows':rows,'scalar_gcd':F.pserial(running),'infinity_gcd':F.serial(infinity),
                     'status':'SCALAR_EMPTY_AND_INFINITY' if len(running)==1 and infinity==1 else 'OPEN SCALAR OR INFINITY'})
    except NonUnit as e:
        g=e.factor;other,rem=divmod(W,g);assert not rem and g.degree()>0 and other.degree()>0 and g.gcd(other)==1
        node.update({'status':'SPLIT','split_element':F.serial(e.element),'split_factor':F.serial(g),'children':[{},{}]});run(g,node['children'][0]);run(other,node['children'][1])
run(Wrad,out['tree'])
base='stage10_T_curve_'+args.case+'_n'+str(args.terms)+'_r'+str(rv);payload=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(payload)<1900000
(H/'runs'/(base+'.json.gz')).write_bytes(payload)
def show(node):
    print(node['status'],'z-degree',len(node['W'])-1,'Bcovers',len(node.get('finite_B_cover_options',[])),flush=True)
    for child in node.get('children',[]):show(child)
show(out['tree']);print('DONE',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'bytes',len(payload),flush=True)
