# Last updated 2026-11-22 23:00 by X41 (Codex), moving-family assistant
"""Small modular boundary-face diagnostic, with exact determinant support bounds."""
import gzip,hashlib,json,math,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,nmod_mpoly_ctx,nmod_poly,Ordering
from affine_reduce import parse
from macaulay_degree import dual

HERE=Path(__file__).resolve().parent

def hull(points):
    pts=sorted(set(points))
    def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    lower=[]
    for p in pts:
        while len(lower)>1 and cross(lower[-2],lower[-1],p)<=0:lower.pop()
        lower.append(p)
    upper=[]
    for p in reversed(pts):
        while len(upper)>1 and cross(upper[-2],upper[-1],p)<=0:upper.pop()
        upper.append(p)
    return lower[:-1]+upper[:-1]

def main():
    start=time.monotonic();src=HERE/'runs/constructed_norm_probe_p65521.json.gz';raw=src.read_bytes();probe=json.loads(gzip.decompress(raw));p=probe['prime']
    matpath=HERE/'runs/constructed_matrix_content.json.gz';matraw=matpath.read_bytes();model=json.loads(gzip.decompress(matraw))
    qctx=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex);r,z=qctx.gens();ctx=nmod_mpoly_ctx.get(['r','z'],p,ordering=Ordering.lex);rr,zz=ctx.gens()
    co=[ctx.from_dict({m:int(c.p)*pow(int(c.q),-1,p)%p for m,c in parse(s,qctx,['r','z']).to_dict().items()}) for s in probe['coefficients_lambda_ascending']]
    matrices=[[[parse(s,qctx,['r','z']) for s in row] for row in M['integer_matrix']] for M in model['matrices']]
    reports=[]
    for center in [0,-6,2]:
        polynomials=[f.compose(rr+center,zz) for f in co]
        matrices_here=[[[f.compose(r+center,z) for f in row] for row in M] for M in matrices]
        support=[m for f in polynomials for m in f.to_dict()];polygon=hull(support);faces=[]
        for k,a in enumerate(polygon):
            b=polygon[(k+1)%len(polygon)];dx,dy=b[0]-a[0],b[1]-a[1];g=math.gcd(abs(dx),abs(dy));ex,ey=dx//g,dy//g
            nx,ny=ey,-ex;degree=nx*a[0]+ny*a[1]
            polys=[]
            for f in polynomials:
                points={m:c for m,c in f.to_dict().items() if nx*m[0]+ny*m[1]==degree}
                values={}
                for m,c in points.items():
                    power=(m[0]-a[0])//ex if ex else (m[1]-a[1])//ey
                    assert (m[0]-a[0],m[1]-a[1])==(power*ex,power*ey) and power>=0
                    values[power]=int(c)
                q=nmod_poly([values.get(i,0) for i in range(max(values,default=-1)+1)],p)
                while q and not q[0]:q=q.right_shift(1)
                polys.append(q)
            common=None
            for q in polys:
                if q:common=q if common is None else common.gcd(q)
            assert common
            weights=[]
            for i in range(9):
                row=[]
                for j in range(9):
                    w=max((nx*m[0]+ny*m[1] for M in matrices_here for m in M[i][j].to_dict()),default=-1000000)
                    row.append(w)
                weights.append(row)
            # Shift all finite entry weights so the existing maximum-assignment
            # dual routine never interprets a negative finite weight as zero.
            shift=max(0,-min(w for row in weights for w in row if w>-1000000))
            positive=[[w+shift if w>-1000000 else -1000000 for w in row] for row in weights]
            u,v=dual(positive);u=[x-shift for x in u];bound=sum(u)+sum(v)
            assert bound>=degree
            record={'normal_outward':[nx,ny],'valuation_direction':[-nx,-ny],'edge':[list(a),list(b)],
                'modular_degree':degree,'global_assignment_bound':bound,'bound_attained':degree==bound,
                'row_weights':u,'column_weights':v,'face_univariate_coefficients':[[int(c) for c in q.coeffs()] for q in polys],
                'torus_gcd':str(common),'torus_gcd_degree':int(common.degree()),
                'torus_gcd_factors':[[str(f),int(e)] for f,e in common.factor()[1]]}
            faces.append(record)
            print('FACE center',center,'normal',(nx,ny),'degree',degree,'bound',bound,'gcd_degree',common.degree(),'gcd',record['torus_gcd_factors'],flush=True)
        reports.append({'r_center':center,'coordinate':'u=r-'+str(center),'polygon':[list(a) for a in polygon],'faces':faces})
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('Light scheduling RSS exceeded; no mathematical conclusion')
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','prime':p,'sources':{src.name:hashlib.sha256(raw).hexdigest(),matpath.name:hashlib.sha256(matraw).hexdigest()},
         'reports':reports,'scope':'Modular initial-form gcds and exact global determinant assignment bounds only. A nonattained bound needs an exact leading identity; nonconstant gcd needs boundary analysis. No properness/completeness conclusion.'}
    packed=gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0);dest=HERE/'runs/constructed_norm_faces_p65521.json.gz';dest.write_bytes(packed)
    print('DONE',len(packed),'bytes seconds',round(time.monotonic()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
