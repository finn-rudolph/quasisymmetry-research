# Last updated 2026-11-22 16:49 by X41 (Codex), moving-family assistant
"""Check norm specializations with an independent modular Sylvester determinant.
With both norms available, compute the exact gcd of the stripped parameter norms.
"""
import argparse,gzip,hashlib,json,subprocess,time
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive
HERE=Path(__file__).resolve().parent

def read_bundle(base):
    if base.exists():return base.read_bytes()
    gz=Path(str(base)+'.gz')
    if gz.exists():return gzip.decompress(gz.read_bytes())
    pieces=sorted(base.parent.glob(base.name+'.gz.part[0-9][0-9][0-9]'))
    if pieces:return gzip.decompress(b''.join(p.read_bytes() for p in pieces))
    raise FileNotFoundError(str(base))

def modq(q,p):
    q=Fraction(str(q));assert q.denominator%p
    return q.numerator%p*pow(q.denominator%p,-1,p)%p

def specialized_coefficients(f,h,g,p):
    out={}
    for m,c in f.to_dict().items():
        assert not m[3]
        q=modq(c,p)*pow(h,int(m[0]),p)*pow(g,int(m[1]),p)%p
        k=int(m[2]);out[k]=(out.get(k,0)+q)%p
    return out

def parameter_value(f,h,g,p):
    c=specialized_coefficients(f,h,g,p)
    assert all(k==0 or v==0 for k,v in c.items())
    return c.get(0,0)

def determinant_mod(M,p):
    a=[list(row) for row in M];n=len(a);out=1
    for j in range(n):
        pivot=next((i for i in range(j,n) if a[i][j]%p),None)
        if pivot is None:return 0
        if pivot!=j:a[j],a[pivot]=a[pivot],a[j];out=-out%p
        z=a[j][j]%p;out=out*z%p;inv=pow(z,-1,p)
        for i in range(j+1,n):
            c=a[i][j]*inv%p
            if c:
                for k in range(j,n):a[i][k]=(a[i][k]-c*a[j][k])%p
    return out

def sylvester_resultant(F,G,h,g,p):
    a=specialized_coefficients(F,h,g,p);b=specialized_coefficients(G,h,g,p)
    m=int(F.degrees()[2]);n=int(G.degrees()[2])
    assert a.get(m,0) and b.get(n,0),'bad specialization: degree dropped'
    aa=[a.get(i,0) for i in range(m,-1,-1)];bb=[b.get(i,0) for i in range(n,-1,-1)]
    M=[]
    for j in range(n):M.append([0]*j+aa+[0]*(n-j-1))
    for j in range(m):M.append([0]*j+bb+[0]*(m-j-1))
    return determinant_mod(M,p)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--index',type=int,choices=(0,1))
    ap.add_argument('--self-test',action='store_true');args=ap.parse_args()
    names=['h0','g0','a2v','a3v'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    h,g,x,y=ctx.gens();parse=lambda s:parse_generic(s,ctx,names);start=time.time()
    if args.self_test:
        F=(x-h)*(x-g);G=x+1;expected=(h+1)*(g+1)
        for p in (1000000007,1000000009):
            for hv,gv in ((2,3),(4,7),(-2,5)):
                got=sylvester_resultant(F,G,hv,gv,p)
                assert got==parameter_value(expected,hv,gv,p)
                assert got!=parameter_value(expected+1,hv,gv,p)
        assert (h+g).gcd(h-g).is_constant()
        assert primitive(((h+g)*(h+1)).gcd((h-g)*(h+1)))==primitive(h+1)
        print('SELF_TEST exact gcd and independent modular determinant passed; corruption rejected',flush=True)
        return
    source=HERE/'runs'/'graph_stage11.json';rawsource=source.read_bytes();d=json.loads(rawsource)
    P=parse(d['P']);rows=[r for r in d['residuals'] if r['remainder']!='0']
    indices=[args.index] if args.index is not None else [0,1]
    checks=[];rests=[]
    for i in indices:
        metadata=read_bundle(HERE/'runs'/f'stage11_norm{i}.json');meta=json.loads(metadata)
        assert meta['source_sha256']==hashlib.sha256(rawsource).hexdigest()
        raw=read_bundle(HERE/'runs'/f'stage11_norm{i}.poly.txt')
        norm=parse(raw.decode().strip());rest=parse(meta['remaining']);scalar=parse(meta['scalar'])
        R=parse(rows[i]['remainder']);removed=[(parse(v['factor']),v['exponent']) for v in meta['removed_parameter_factors']]
        pointchecks=[];countnonzero=0
        for p in (1000000007,1000000009):
            for hv,gv in ((1,6),(3,5),(2,7),(-1,5)):
                divisor=parameter_value(scalar,hv,gv,p)
                for f,e in removed:divisor=divisor*pow(parameter_value(f,hv,gv,p),e,p)%p
                assert divisor,'point on removed-factor locus; select another checking point'
                expected=sylvester_resultant(P,R,hv,gv,p)
                rawval=parameter_value(norm,hv,gv,p);restval=parameter_value(rest,hv,gv,p)
                assert expected==rawval
                assert rawval==divisor*restval%p
                assert parameter_value(norm+1,hv,gv,p)!=expected
                countnonzero+=expected!=0
                pointchecks.append({'p':p,'h':hv,'g':gv,'resultant':expected,'stripped':restval})
        assert countnonzero
        checks.append({'index':i,'norm_sha256':hashlib.sha256(raw).hexdigest(),
                       'metadata_sha256':hashlib.sha256(metadata).hexdigest(),'points':pointchecks})
        rests.append(rest)
        print('CHECKED norm',i,'eight fresh-prime specializations; known-factor division verified; corruption rejected',
              'seconds',round(time.time()-start,3),flush=True)
    gcd=None
    if len(rests)==2:
        gcd=primitive(rests[0].gcd(rests[1]))
        print('EXACT STRIPPED NORM GCD terms',len(gcd),'degree',gcd.total_degree(),'constant',gcd.is_constant(),flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(rawsource).hexdigest(),'checks':checks,
         'gcd':str(gcd) if gcd is not None else None,
         'scope':'Independent finite-field determinant checks of exact Q norm outputs. If stripped gcd is constant, their common parameter zero set is finite; it can contain false positives from different P-roots.'}
    suffix='both' if args.index is None else str(args.index)
    dest=HERE/'runs'/f'stage11_norm_check_{suffix}.json';dest.write_text(json.dumps(out,indent=2)+'\n')
    print('DONE',dest.name,'seconds',round(time.time()-start,3),flush=True)
if __name__=='__main__':main()
