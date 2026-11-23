# Last updated 2026-11-22 21:41 by X41 (Codex)
"""Exact initial forms on facets proposed by the Newton-polytope probe.

Every reported face is checked against all source supports. Completeness of
the facet list remains conditional on the separate convex-hull audit.
"""
import hashlib,json,math,resource,subprocess,time
from pathlib import Path
from flint import fmpz_mat,fmpq_mpoly_ctx,Ordering
from qslib.msolve import parse_input
HERE=Path(__file__).resolve().parent;start=time.monotonic()
src=HERE/'cluster/inputs/regular11_p0.ms';inp=parse_input(src.read_text())
d=json.loads((HERE/'runs/newton_polytope_probe.json').read_text());rec=d['polytopes']['15']
ctx=fmpq_mpoly_ctx.get(list(inp.variables[1:]),ordering=Ordering.lex)
polys=[ctx.from_dict({m[1:]:c for m,c in f.items()}) for f in inp.polys[:4]]
faces={}
for tetra in rec['boundary_tetrahedra']:
    vv=[rec['vertices'][i] for i in tetra]
    edges=[[vv[i][j]-vv[0][j] for j in range(4)] for i in range(1,4)]
    w=[(-1)**j*int(fmpz_mat([[row[k] for k in range(4) if k!=j] for row in edges]).det()) for j in range(4)]
    content=math.gcd(*w)
    if not content:continue # zero-volume simplex from the proposed triangulation
    w=[v//content for v in w];level=sum(x*y for x,y in zip(w,vv[0]))
    values=[sum(x*y for x,y in zip(w,pt)) for pt in rec['vertices']]
    assert max(values)==level or min(values)==level
    if min(values)==level:w=[-x for x in w];level=-level
    assert sum(max(sum(x*y for x,y in zip(w,pt)) for pt in support) for support in d['supports'])==level
    if tuple(w) in faces:continue
    initial=[];degrees=[]
    for f in polys:
        terms=f.to_dict();degree=max(sum(x*int(y) for x,y in zip(w,m)) for m in terms)
        q=ctx.from_dict({m:c for m,c in terms.items() if sum(x*int(y) for x,y in zip(w,m))==degree})
        initial.append(q);degrees.append(degree)
    record={'weight':w,'degrees':degrees,'term_counts':list(map(len,initial)),
      'torus_zero_impossible_by_monomial':any(len(f)==1 for f in initial)}
    if not record['torus_zero_impossible_by_monomial']:
        fact=[]
        for f in initial:
            unit,fs=f.factor();product=ctx.constant(unit)
            for q,e in fs:product*=q**e
            assert product==f
            fact.append({'unit':str(unit),'factors':[[str(q),int(e)] for q,e in fs]})
        record['initial_polynomials']=list(map(str,initial));record['factorizations']=fact
        print('POSSIBLE_INFINITY_FACE',w,'terms',record['term_counts'],'factors',[[[len(q),e] for q,e in f['factors']] for f in fact],flush=True)
    faces[tuple(w)]=record
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
  'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'coordinate_order':list(inp.variables[1:]),
  'faces':list(faces.values()),'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
  'scope':'Exact checked initial forms on listed faces; proposed facet-list completeness unproved. Nonmonomial initial forms alone do not establish toric boundary points or multiplicities.'}
dest=HERE/'runs/initial_face_probe.json';dest.write_text(json.dumps(out,separators=(',',':'))+'\n');assert dest.stat().st_size<1900000
print('COMPLETE',len(faces),'faces','possible',sum(not r['torus_zero_impossible_by_monomial'] for r in faces.values()),'seconds',round(out['seconds'],3),'rss',out['peak_rss_kb'],flush=True)
