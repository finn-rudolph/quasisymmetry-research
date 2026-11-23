# Last updated 2026-11-22 20:57 by X41 (Codex), moving-family assistant
"""Alternative polynomial kernel direction on T's compact cubic; no solver."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    start=time.time();sp=HERE/'runs/scaled_offset_T_matrix.json.gz';cp=HERE/'runs/scaled_offset_T_compact.json.gz'
    s=json.loads(gzip.decompress(sp.read_bytes()));m=json.loads(gzip.decompress(cp.read_bytes()))
    old=fmpq_mpoly_ctx.get(s['names'],ordering=Ordering.lex);names=m['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    b,r,z=c.gens();q=2*r-3*z+6;zero,one=c.constant(0),c.constant(1);P=parse(m['P'],c,names)
    rows={};records=[]
    for row in s['restricted_matrix']:
        oldrow=[parse(text,old,s['names']) for text in row['coefficients']];groups=[];deficit=0
        for f in oldrow:
            grouped={}
            for mon,co in f.to_dict().items():grouped.setdefault(int(mon[0]),{})[(0,mon[1],mon[2])]=co
            converted={}
            for j,d in grouped.items():
                coefficient=c.from_dict(d);reduced=coefficient;v=0
                while reduced:
                    quo,rem=divmod(reduced,q)
                    if rem:break
                    reduced=quo;v+=1
                deficit=max(deficit,2*j-v);converted[j]=coefficient
            groups.append(converted)
        R=[sum((co*q**deficit/q**(2*j)*b**j for j,co in group.items()),zero) for group in groups]
        common=None
        for f in R:
            if f:common=f if common is None else common.gcd(f)
        unit=one
        if common:
            for factor in [q,r,z,r+8,r+16,r-2,r-8]:
                while True:
                    quotient,remainder=divmod(common,factor)
                    if remainder:break
                    unit*=factor;common=quotient
            R=[f/unit for f in R]
        rows[row['id']]=R;records.append({'id':row['id'],'q_clearing_power':deficit,'removed_parameter_unit':str(unit),'coefficients':list(map(str,R))})
    a,brow=rows['row_2'],rows['row_23'];cross=[a[1]*brow[2]-a[2]*brow[1],a[2]*brow[0]-a[0]*brow[2],a[0]*brow[1]-a[1]*brow[0]]
    common=cross[0]
    for f in cross[1:]:common=common.gcd(f)
    direction=[p/common for p in cross];identities=[]
    for label,R in rows.items():
        dot=sum((x*y for x,y in zip(R,direction)),zero);quot,rem=divmod(dot,P);assert not rem
        identities.append({'row':label,'P_quotient':str(quot)})
    V=direction[0];factor=c.constant(1)
    for unit in [q,r,z,r+8,r+16,r-2,r-8]:
        while V:
            quotient,remainder=divmod(V,unit)
            if remainder:break
            V=quotient;factor*=unit
    norm=P.resultant(V,'b')
    previous=json.loads(gzip.decompress((HERE/'runs/scaled_offset_T_norm_factors.json.gz').read_bytes()))
    Qold=next(parse(text,c,names) for text,e in previous['gcds'][0]['factors'] if len(parse(text,c,names))==320)
    gcd=norm.gcd(Qold)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [sp,cp]},
         'names':names,'compact_matrix':records,'direction':[str(p) for p in direction],'cross_common':str(common),
         'kernel_identities':identities,'P':str(P),'V':str(V),'V_removed_parameter_factor':str(factor),'V_norm':str(norm),
         'old_common_curve':str(Qold),'gcd_Vnorm_oldcurve':str(gcd),
         'scope':'Exact alternative cross-product chart, all matrix kernel identities retained. Gcd comparison alone does not decide simultaneous-root fibres.'}
    payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(payload)<2000000
    (HERE/'runs/scaled_offset_T_alternative.json.gz').write_bytes(payload)
    print('DIRECTION terms',[len(p) for p in direction],'degrees',[p.degrees() for p in direction],flush=True)
    print('V_NORM terms',len(norm),'degrees',norm.degrees(),'GCD oldcurve',str(gcd),flush=True)
    print('DONE bytes',len(payload),'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
