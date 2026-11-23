# Last updated 2026-11-22 20:32 by X41 (Codex), moving-family assistant
"""Compare scalar consistency equations to K, with all exact remainders kept."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    start=time.time();paths=[HERE/'runs'/s for s in ['scaled_offset_rank.json.gz','scaled_offset_scalar.json.gz','scaled_offset_scalar09.json.gz']]
    records=[json.loads(gzip.decompress(p.read_bytes())) for p in paths];names=records[0]['names']
    c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,r,z=c.gens()
    K=parse(records[0]['K'],c,names);Rs=[]
    for d in records[1:]:
        factors=[parse(s,c,names) for s,e in d['consistency_factorization']['factors']]
        Rs.append(max(factors,key=len))
    gcd_records=[]
    for label,x,y in [('K_R3829',K,Rs[0]),('K_R3258',K,Rs[1]),('R3829_R3258',Rs[0],Rs[1])]:
        g=x.gcd(y);gcd_records.append({'pair':label,'gcd':str(g)})
        print('GCD',label,'terms',len(g),'degrees',g.degrees(),flush=True)
    divisions=[]
    for label,f,g in [('R3829_by_K',Rs[0],K),('R3258_by_K',Rs[1],K),('R3829_by_R3258',Rs[0],Rs[1])]:
        q,rem=divmod(f,g);assert f==q*g+rem
        divisions.append({'label':label,'quotient':str(q),'remainder':str(rem),'dividend':str(f),'divisor':str(g)})
        print('DIVISION',label,'quotient_terms',len(q),'remainder_terms',len(rem),'remainder_degrees',rem.degrees(),flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},'names':names,
         'K':str(K),'R3829':str(Rs[0]),'R3258':str(Rs[1]),'gcds':gcd_records,'divisions':divisions,
         'scope':'Exact polynomial gcds/divisions only. A multivariate gcd of one is not an ideal unit certificate.'}
    payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(payload)<2000000,len(payload)
    (HERE/'runs/scaled_offset_consistency.json.gz').write_bytes(payload)
    print('DONE bytes',len(payload),'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
