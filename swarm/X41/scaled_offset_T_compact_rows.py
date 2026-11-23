# Last updated 2026-11-22 20:49 by X41 (Codex), moving-family assistant
"""One exact ORIGINAL residual on the compact T/kernel chart, before B reduction."""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--row',type=int,required=True);args=ap.parse_args();start=time.time()
    tp=HERE/'runs/scaled_offset_T_compact.json.gz';sp=HERE/'runs/scaled_offsets_full.json.gz'
    t=json.loads(gzip.decompress(tp.read_bytes()));s=json.loads(gzip.decompress(sp.read_bytes()))
    names=t['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);b,r,z=c.gens();zero,one=c.constant(0),c.constant(1)
    old=fmpq_mpoly_ctx.get(s['names'],ordering=Ordering.lex);q,C=[parse(t[k],c,names) for k in ['q','C']]
    direction=[parse(text,c,names) for text in t['direction']]
    row=s['rows'][args.row];f=parse(row['polynomial'],old,s['names']);dA=int(f.degrees()[3]);dQ=max(int(m[3]+2*m[4]) for m in f.to_dict())
    groups={}
    for m,co in f.to_dict().items():
        groups.setdefault(m[:3],{}).setdefault((int(m[3]),int(m[4])),{})[(0,m[5],m[6])]=co
    coefficients=[zero]*(row['offset_degree']+1)
    for ex,background in groups.items():
        term=sum((c.from_dict(v)*(-C)**a*16**(dA-a)*q**(dQ-a-2*bb)*b**bb for (a,bb),v in background.items()),zero)
        for p,e in zip(direction,ex):term*=p**e
        coefficients[sum(ex)]+=term
    common=None
    for p in coefficients:
        if p:common=p if common is None else common.gcd(p)
    unit=one
    if common:
        for divisor in [r,z,r+8,r+16,r-2,r-8,q]:
            while True:
                quotient,remainder=divmod(common,divisor)
                if remainder:break
                unit*=divisor;common=quotient
        coefficients=[p/unit for p in coefficients];lc=next(p.leading_coefficient() for p in coefficients if p)
        coefficients=[p/lc for p in coefficients];unit*=lc
    for j,p in enumerate(coefficients):print('COEFFICIENT',j,'terms',len(p),'degrees',p.degrees(),flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [tp,sp]},'names':names,
         'source_row':args.row,'labels':row['labels'],'clearing_16_power':dA,'clearing_q_power':dQ,
         'removed_parameter_unit':str(unit),'delta_coefficients':list(map(str,coefficients)),
         'identity':'16^clearing_16_power*q^clearing_q_power*f(A=−C/(16q),B=b/q²,offset=delta*direction)=removed_parameter_unit*sum(delta_coefficients[j]*delta^j)',
         'scope':'Exact original shifted row; only existing chart parameter units normalized. All delta powers retained.'}
    payload=gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
    assert len(payload)<2000000,len(payload)
    (HERE/'runs'/f'scaled_offset_T_compact_row{args.row}.json.gz').write_bytes(payload)
    print('DONE bytes',len(payload),'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
