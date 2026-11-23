# Last updated 2026-11-22 20:45 by X41 (Codex), moving-family assistant
"""Exact forward rank-drop family on T=0; only T's parameter leading factor inverted."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    start=time.time();tp=HERE/'runs/scaled_offset_T.json.gz';mp=HERE/'runs/scaled_offset_module_cubic.json.gz'
    t=json.loads(gzip.decompress(tp.read_bytes()));m=json.loads(gzip.decompress(mp.read_bytes()))
    old=fmpq_mpoly_ctx.get(t['names'],ordering=Ordering.lex);names=['B','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    B,r,z=c.gens();zero,one=c.constant(0),c.constant(1)
    H=parse(t['T_A_coefficient'],c,names);C=parse(t['T_constant'],c,names);P=parse(t['candidate_cubic'],c,names)
    units=[r,z,r+8,r+16,r-2,r-8,H/H.leading_coefficient()]
    restricted=[]
    for row in m['linear_consequences']:
        polys=[parse(s,old,t['names']) for s in row['coefficients']]
        degree=max(int(f.degrees()[0]) for f in polys);R=[]
        for f in polys:
            groups={}
            for mon,co in f.to_dict().items():groups.setdefault(int(mon[0]),{})[mon[1:]]=co
            out=sum((c.from_dict(v)*(-C)**j*H**(degree-j) for j,v in groups.items()),zero);R.append(out)
        common=None
        for p in R:
            if p:common=p if common is None else common.gcd(p)
        unit=one
        if common:
            for f in units:
                while True:
                    q,rem=divmod(common,f)
                    if rem:break
                    unit*=f;common=q
            R=[p/unit for p in R]
        restricted.append({'id':row['id'],'H_clearing_power':degree,'removed_parameter_unit':str(unit),'coefficients':list(map(str,R))})
        print('ROW',row['id'],'terms',[len(p) for p in R],flush=True)
    D={row['id']:[parse(s,c,names) for s in row['coefficients']] for row in restricted}
    a,b=D['row_2'],D['row_3'];direction=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
    common=direction[0]
    for f in direction[1:]:common=common.gcd(f)
    # A primitive polynomial cross product is still annihilated by both rows;
    # this division constructs a direction, not an inference on solutions.
    direction=[p/common for p in direction]
    identities=[];allzero=True
    for label,R in D.items():
        dot=sum((x*y for x,y in zip(R,direction)),zero);q,rem=divmod(dot,P)
        assert dot==q*P+rem;allzero=allzero and not bool(rem)
        identities.append({'row':label,'P_quotient':str(q),'remainder':str(rem)})
        print('PAIRING',label,'dot_terms',len(dot),'remainder_terms',len(rem),flush=True)
    # Detect the rank-leading parameter degeneration without dividing it.
    q=2*r-3*z+6;zimage=(2*r+6)/3
    T=parse(t['T'],old,t['names']);originalH=parse(t['T_A_coefficient'],old,t['names']);originalC=T-originalH*old.gens()[0]
    onq=zero
    for mon,co in originalC.to_dict().items():onq+=co*r**mon[2]*zimage**mon[3]
    target=1515*r**3-6408*r*r+4484*r+144;ratio=onq/target;assert ratio.is_constant() and ratio
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [tp,mp]},'names':names,'H':str(H),'C':str(C),'P':str(P),
         'restricted_matrix':restricted,'direction':[str(p) for p in direction],'cross_primitive_content':str(common),
         'row_kernel_identities':identities,'all_pairings_divisible_by_P':bool(allzero),
         'qzero_T_identity':{'z_image':str(zimage),'T_on_qzero':str(onq),'target_cubic':str(target),'rational_multiplier':str(ratio)},
         'scope':'Forward candidate rank-drop family where H!=0 and the displayed direction is nonzero; necessity of T=0 is separate. Exact q=0,T=0 parameter cubic verified.'}
    payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(payload)<2000000,len(payload)
    (HERE/'runs/scaled_offset_T_matrix.json.gz').write_bytes(payload)
    print('DONE all_pairings_zero',allzero,'direction_terms',[len(p) for p in direction],'qzero_ratio',ratio,
          'bytes',len(payload),'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
