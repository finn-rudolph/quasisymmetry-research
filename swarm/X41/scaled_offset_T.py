# Last updated 2026-11-22 20:43 by X41 (Codex), moving-family assistant
"""Retain the new linear-A rank-drop candidate and its cubic K restriction."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    start=time.time();mp=HERE/'runs/scaled_offset_bmodule.json.gz';kp=HERE/'runs/scaled_offset_rank.json.gz'
    d=json.loads(gzip.decompress(mp.read_bytes()));k=json.loads(gzip.decompress(kp.read_bytes()))
    c=fmpq_mpoly_ctx.get(['A','B','r','z'],ordering=Ordering.lex);A,B,r,z=c.gens();names=c.names()
    row=next(v for v in d['B_free_linear_rows'] if v['id']=='row_18');R=[parse(s,c,names) for s in row['coefficients']]
    common=R[0]
    for p in R[1:]:common=common.gcd(p)
    factors=common.factor()[1];T=next(p for p,e in factors if p.degrees()[0])
    parameter_factor=next(p for p,e in factors if not p.degrees()[0]);assert str(parameter_factor)=='7*r + z - 24'
    H=T.derivative('A');C=T-H*A;assert not H.degrees()[0] and not C.degrees()[0]
    K=parse(k['K'],c,names);degree=int(K.degrees()[0]);groups={}
    for m,co in K.to_dict().items():
        ex=int(m[0]);mm=(0,)+m[1:];groups.setdefault(ex,{})[mm]=co
    raw=sum((c.from_dict(terms)*(-C)**ex*H**(degree-ex) for ex,terms in groups.items()),c.constant(0))
    unit,fac=raw.factor();check=c.constant(unit)
    for p,e in fac:check*=p**e
    assert check==raw
    print('K_ON_T terms',len(raw),'factorization',[(len(p),int(e),list(map(int,p.degrees()))) for p,e in fac],flush=True)
    candidate=next(p for p,e in fac if p.degrees()[1]);assert int(candidate.degrees()[1])==3
    fibre=[]
    for rv,zv in [(6,1),(5,2)]:
        def value(p):
            out=c.constant(0)
            for m,co in p.to_dict().items():out+=co*A**m[0]*B**m[1]*rv**m[2]*zv**m[3]
            return out
        hv=value(H);cv=value(C);av=-cv/hv
        fibre.append({'r':rv,'z':zv,'parameter_factor_value':str(value(parameter_factor)),
                      'T_A_coefficient_value':str(hv),'A_candidate':str(av),'K_cubic':str(value(candidate))})
        print('FIBRE',rv,zv,'parameter_factor',value(parameter_factor),'T_Acoefficient',hv,'A',av,flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [mp,kp]},'names':list(names),
         'T':str(T),'T_A_coefficient':str(H),'T_constant':str(C),'common_parameter_factor':str(parameter_factor),
         'source_row_content':str(common),'K':str(K),'K_A_degree':degree,'H_power_times_K_restricted':str(raw),
         'factorization':{'unit':str(unit),'factors':[[str(p),int(e)] for p,e in fac]},'candidate_cubic':str(candidate),
         'fibres':fibre,'scope':'Exact T and K restriction; T=0 is a candidate rank-drop cover, not yet proved equivalent to all maximal minors. The new parameter denominator H and all raw content factors are retained.'}
    payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(payload)<2000000
    (HERE/'runs/scaled_offset_T.json.gz').write_bytes(payload)
    print('DONE bytes',len(payload),'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
