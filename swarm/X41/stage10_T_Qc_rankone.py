# Last updated 2026-11-22 23:34 by X41 (Codex), structural assistant
"""Whole closed degree19 curve fibre with TWO offset coordinates retained."""
import gzip,json,time,subprocess,math,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering,nmod_poly
from affine_reduce import parse
from finite_residue import FiniteResidue
H=Path(__file__).resolve().parent;start=time.time();p=65521
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
d=load('stage10_T_curve_RS_n320_r6.json.gz');node=d['tree'];assert node['status']=='OPEN MATRIX RANK<=1';W=nmod_poly(node['W'],p);F=FiniteResidue(W,p)
M=[[F.poly(v) for v in row] for row in node['matrix']];A0=F.poly(node['A0']);B0=F.poly(node['B0'])
selected=next((i,j) for i,row in enumerate(M) for j,q in enumerate(row) if q and q.gcd(W)==1);i,j=selected;iv=F.inv(M[i][j]);free=[k for k in range(3) if k!=j];alpha,beta=[F.red(-M[i][k]*iv) for k in free]
src=load('scaled_offsets_full10.json.gz');old=fmpq_mpoly_ctx.get(src['names'],ordering=Ordering.lex);polys=[parse(row['polynomial'],old,src['names']) for row in src['rows']]
maxima=[max(int(f.degrees()[k]) for f in polys) for k in range(7)]
def powers(v,n):
    a=[F.one]
    for _ in range(n):a.append(F.red(a[-1]*v))
    return a
pa,pb=powers(alpha,maxima[j]),powers(beta,maxima[j]);backs=[powers(v,n) for v,n in zip([A0,B0,nmod_poly([6],p),F.t],maxima[3:])];rows=[]
for index,f in enumerate(polys):
    out={};degree=max(sum(m[:3]) for m in f.to_dict())
    for m,co in f.to_dict().items():
        value=nmod_poly([F.scalar(co)],p)
        for pp,k in zip(backs,m[3:]):value=F.red(value*pp[k])
        for k in range(int(m[j])+1):
            uv=(int(m[free[0]])+k,int(m[free[1]]+m[j])-k)
            term=math.comb(int(m[j]),k)*F.red(value*pa[k]*pb[m[j]-k]);out[uv]=F.red(out.get(uv,F.zero)+term)
    rows.append({'index':index,'original_offset_degree':int(degree),'coefficients':[{'powers':list(uv),'coefficient':F.serial(a)} for uv,a in sorted(out.items()) if a]})
unit,factors=W.factor();assert all(e==1 for f,e in factors);check=nmod_poly([int(unit)],p)
for f,e in factors:check*=f**e
assert check==W
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();result={'updated':stamp,'prime':p,'W':F.serial(W),'rank_one_pivot':{'row':i,'column':j,'inverse':F.serial(iv)},
 'free_columns':free,'alpha':F.serial(alpha),'beta':F.serial(beta),'source_rows':rows,'factors':[],'scope':'Modular whole rank-one background fibre. No Q exclusion unless both affine and original-degree infinity controls pass in all factors.'}
small=fmpq_mpoly_ctx.get(['u','v','t'],ordering=Ordering.lex)
for fi,(factor,exponent) in enumerate(factors):
    K=FiniteResidue(factor,p);affine=[];infinity=[];axis=factor
    for row in rows:
        terms={};top=[K.zero]*(row['original_offset_degree']+1);axisvalue=K.zero
        for rec in row['coefficients']:
            uv=rec['powers'];q=K.red(K.poly(rec['coefficient']))
            for k,a in enumerate(q.coeffs()):terms[tuple(uv)+(k,)]=int(a)
            if sum(uv)==row['original_offset_degree']:
                top[uv[1]]=q
                if uv[0]==0:axisvalue=q
        affine.append(str(small.from_dict(terms)));top=K.trim(top)
        if top:infinity=K.gcd(infinity,top,'infinity original '+str(row['index']))
        axis=axis.gcd(axisvalue)
    rec={'factor':K.serial(factor),'infinity_ratio_gcd':K.pserial(infinity),'infinity_axis_gcd':K.serial(axis),
         'infinity_excluded':len(infinity)==1 and axis==1,'units':K.units,'traces':K.traces}
    base=H/'runs'/('stage10_T_Qc_rankone_factor'+str(fi));script=Path(str(base)+'.sing');log=Path(str(base)+'.txt');cert=Path(str(base)+'.singcert')
    if cert.exists():cert.unlink()
    field='('+str(p)+',t)' if factor.degree()>1 else str(p);minpoly='minpoly='+str(factor).replace('x','t')+';\n' if factor.degree()>1 else ''
    code='// Last updated '+stamp+' by X41 (Codex)\nring rr='+field+',(u,v),dp;\n'+minpoly+'short=0;ideal II='+','.join(affine)+';\nideal GG=std(II);\n'
    code+='print("DIM "+string(dim(GG))+" VDIM "+string(vdim(GG)));\nif(size(GG)==1 && GG[1]==1){matrix C=lift(II,ideal(1));if(matrix(II)*C!=matrix(ideal(1))){ERROR("AFFINE_SOURCE_UNIT_FAILED");}write("'+str(cert)+'","matrix C[17][1]="+string(C)+";");print("AFFINE_UNIT_CERTIFIED");}\nprint("FIBRE_COMPLETE");quit;\n'
    script.write_text(code)
    with log.open('w') as fh:
        child=subprocess.Popen(['Singular','-q',str(script)],stdout=fh,stderr=subprocess.STDOUT);peak=0;limited=False
        while child.poll() is None:
            try:
                for ln in Path('/proc/'+str(child.pid)+'/status').read_text().splitlines():
                    if ln.startswith('VmRSS:'):peak=max(peak,int(ln.split()[1]))
            except FileNotFoundError:pass
            if peak>200000:child.terminate();child.wait();limited=True;break
            time.sleep(.1)
    rec.update({'script':script.name,'log':log.name,'peak_rss_kb':peak,'resource_deferred':limited})
    if not limited:
        text=log.read_text();assert child.returncode==0 and 'FIBRE_COMPLETE' in text and not any(s.lstrip().startswith(('?','// **','// ?')) for s in text.splitlines())
        rec['affine_unit_certified']='AFFINE_UNIT_CERTIFIED' in text
        if rec['affine_unit_certified']:assert cert.stat().st_size<1900000;rec['certificate']=cert.name
    result['factors'].append(rec);print('FACTOR',fi,'degree',factor.degree(),'affine',rec.get('affine_unit_certified'),'infinity',rec['infinity_excluded'],'seconds',round(time.time()-start,3),flush=True)
    payload=gzip.compress(json.dumps(result,separators=(',',':'),default=int).encode(),mtime=0);assert len(payload)<1900000
    (H/'runs/stage10_T_Qc_rankone.json.gz').write_bytes(payload)
    if limited:break
print('DONE',round(time.time()-start,3),flush=True)
