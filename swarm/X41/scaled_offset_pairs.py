# Last updated 2026-11-22 20:20 by X41 (Codex), moving-family assistant
"""Take polynomial differences of proportional quadratic coefficient rows.

No background factor is removed from the resulting linear consequence.
"""
import gzip,hashlib,itertools,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    start=time.time();source=HERE/'runs/scaled_offset_module.json.gz'
    d=json.loads(gzip.decompress(source.read_bytes()));names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    A,B,r,z=c.gens();zero,one=c.constant(0),c.constant(1);units=[r,z,r+8,r+16,r-2,r-8]
    rows=[(v['id'],[parse(s,c,names) for s in v['coefficients']]) for v in d['initial'] if 'parent' not in v]
    outrows=[];seen=set()
    def save(label,T,meta):
        if not any(T):return
        common=None
        for p in T:
            if p:common=p if common is None else common.gcd(p)
        unit=one
        for u in units:
            while True:
                q,rem=divmod(common,u)
                if rem:break
                unit*=u;common=q
        T=[p/unit for p in T];lc=next(p.leading_coefficient() for p in T if p);unit*=lc;T=[p/lc for p in T]
        key=tuple(map(str,T))
        if key in seen:return
        seen.add(key);outrows.append({'id':label,'coefficients':list(key),'removed_parameter_unit':str(unit),**meta})
        print('LINEAR',label,'terms',[len(p) for p in T],'remaining_common',str(common) if len(common)<30 else 'terms='+str(len(common)),flush=True)
    for lab,R in rows:
        if not any(R[:6]):save(lab,R[6:],{'source':lab})
    for (la,R),(lb,S) in itertools.combinations(rows,2):
        indices=[j for j in range(6) if R[j] or S[j]]
        if not indices:continue
        j=indices[0]
        if not R[j] or not S[j]:continue
        gcd=R[j].gcd(S[j]);m=S[j]/gcd;n=R[j]/gcd
        if any(m*x-n*y for x,y in zip(R[:6],S[:6])):continue
        T=[m*x-n*y for x,y in zip(R[6:],S[6:])]
        save(la+'_'+lb,T,{'sources':[la,lb],'multipliers':[str(m),str(n)]})
    matrix=[[parse(s,c,names) for s in row['coefficients']] for row in outrows]
    # Keep compact minors and their exact common divisor for reconnaissance.
    minors=[];common=None
    for indices in itertools.combinations(range(len(matrix)),3):
        a,b,d0=[matrix[j] for j in indices]
        det=a[0]*(b[1]*d0[2]-b[2]*d0[1])-a[1]*(b[0]*d0[2]-b[2]*d0[0])+a[2]*(b[0]*d0[1]-b[1]*d0[0])
        if not det:continue
        common=det if common is None else common.gcd(det)
        minors.append({'rows':indices,'terms':len(det),'degrees':list(map(int,det.degrees())),'polynomial':str(det)})
        print('MINOR',indices,'terms',len(det),'common_terms',len(common),flush=True)
        if sum(len(v['polynomial']) for v in minors)>3000000:break
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'names':names,'linear_consequences':outrows,
         'nonzero_minors':minors,'minors_common_divisor':str(common) if common is not None else '0',
         'scope':'Exact necessary linear equations, all background loci retained. Common gcd does not determine the full rank-drop ideal.'}
    payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(payload)<2000000,len(payload)
    (HERE/'runs/scaled_offset_pairs.json.gz').write_bytes(payload)
    print('DONE rows',len(outrows),'nonzero_minors',len(minors),'bytes',len(payload),'seconds',round(time.time()-start,3),
          'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
