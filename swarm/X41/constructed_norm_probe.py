# Last updated 2026-11-22 22:49 by X41 (Codex), moving-family assistant
"""Modular norm-pencil diagnostic from exact scaled 9x9 matrices; no GB."""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,nmod_poly,nmod_mpoly_ctx,nmod_mat,Ordering
from affine_reduce import parse
from constructed_integral_probe import determinant

HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=65521);ap.add_argument('--seconds',type=int,default=10600)
    args=ap.parse_args();p=args.prime;start=time.monotonic()
    source=HERE/'runs/constructed_matrix_content.json.gz';raw=source.read_bytes();data=json.loads(gzip.decompress(raw))
    qctx=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex);ctx=nmod_mpoly_ctx.get(['r','z'],p,ordering=Ordering.lex)
    bound=data['degree_bounds_after'][0]['bound'];zbound=data['degree_bounds_after'][1]['bound']
    terms=[]
    for M in data['matrices']:
        terms.append([[[((int(m[0]),int(m[1])),int(c.p)%p*pow(int(c.q),-1,p)%p) for m,c in parse(s,qctx,['r','z']).to_dict().items()] for s in row] for row in M['integer_matrix']])
    vander=nmod_mat([[pow(j,i,p) for i in range(10)] for j in range(10)],p).inv()
    def pencil(value):
        matrices=[];powers=[pow(value,i,p) for i in range(40)]
        for MM in terms:
            M=[]
            for row in MM:
                target=[]
                for cell in row:
                    cs={}
                    for (i,j),c in cell:cs[j]=(cs.get(j,0)+c*powers[i])%p
                    target.append(nmod_poly([cs.get(j,0) for j in range(max(cs,default=-1)+1)],p))
                M.append(target)
            matrices.append(M)
        values=[determinant([[matrices[0][i][j]+lam*matrices[1][i][j] for j in range(9)] for i in range(9)],p) for lam in range(10)]
        return [sum((int(vander[i,j])*values[j] for j in range(10)),nmod_poly([],p)) for i in range(10)]
    interpolants=[[nmod_poly([],p) for j in range(zbound+1)] for i in range(10)];basis=nmod_poly([1],p);samples=[]
    for t in range(bound+1):
        value=t+20;cs=pencil(value);assert all(f.degree()<=zbound for f in cs)
        samples.append({'r':value,'coefficients':[[int(c) for c in f.coeffs()] for f in cs]})
        scale=pow(int(basis(value)),-1,p)
        for i in range(10):
            for j in range(zbound+1):
                change=(int(cs[i][j])-int(interpolants[i][j](value)))*scale%p
                if change:interpolants[i][j]+=change*basis
        basis*=nmod_poly([-value,1],p)
        if t%16==0:print('NORM_INTERPOLATE',t,'of',bound,'seconds',round(time.monotonic()-start,2),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        if time.monotonic()-start>args.seconds:raise RuntimeError('Scheduling deadline; no mathematical conclusion')
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('Light RSS scheduling scope; no mathematical conclusion')
    coeffs=[ctx.from_dict({(i,j):int(c) for j,co in enumerate(row) for i,c in enumerate(co.coeffs()) if c}) for row in interpolants]
    controls=[]
    for value in [1,6,1234]:
        actual=pencil(value)
        for i in range(10):assert actual[i]==nmod_poly([int(f(value)) for f in interpolants[i]],p)
        controls.append({'r':value,'coefficients':[[int(c) for c in f.coeffs()] for f in actual]})
    content=None
    for row in interpolants:
        for f in row:
            if f:content=f if content is None else content.gcd(f)
    cf=ctx.from_dict({(i,0):int(c) for i,c in enumerate(content.coeffs()) if c})
    reduced=[]
    for f in coeffs:
        q,rem=divmod(f,cf);assert not rem;reduced.append(q)
    common=None
    for f in reduced:
        if f:common=f if common is None else common.gcd(f)
    print('COEFFICIENT_DEGREES',[list(map(int,f.degrees())) for f in coeffs],flush=True)
    print('R_CONTENT_FACTORS',[(str(f),int(e)) for f,e in content.factor()[1]],'REMAINING_GCD',str(common),flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(raw).hexdigest(),'source':source.name,'prime':p,
         'r_assignment_bound':bound,'z_assignment_bound':zbound,'names':['r','z'],
         'coefficients_lambda_ascending':list(map(str,coeffs)),'r_content':str(cf),'r_content_factors':[[str(f),int(e)] for f,e in content.factor()[1]],
         'reduced_coefficients':list(map(str,reduced)),'remaining_gcd':str(common),
         'interpolation_samples':samples,'extra_controls':controls,
         'scope':'Exact finite-field norm-pencil coefficients under global assignment bounds. Modular guard content is not asserted characteristic-zero divisibility.'}
    packed=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(packed)<1900000
    dest=HERE/'runs'/f'constructed_norm_probe_p{p}.json.gz';dest.write_bytes(packed)
    print('DONE',len(packed),'bytes','seconds',round(time.monotonic()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
