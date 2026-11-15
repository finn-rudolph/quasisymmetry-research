"""Compact independent endpoint audit; excludes checkpoints and input-only files."""
from newton import *
Q=SparseStage(10);M=LowMetrics(Q);out=[]
for p in sorted(Path('swarm/X12/runs').glob('*.json')):
    try:d=json.loads(p.read_text())
    except json.JSONDecodeError:continue
    if not isinstance(d,dict):continue
    if d.get('stage')!=10 or 'status' not in d or 'coefficients' not in d:continue
    # HP artifacts use decimal strings. This is explicitly a float64 endpoint
    # cross-check; their independent Arb residual enclosures remain authoritative.
    X=np.array(d['coefficients'],dtype=float);raw=Q.S.residual(X);r=Q.rs*raw
    m=M.values(X/Q.cs);record=dict(file=str(p),status=d['status'],iterations=d.get('iterations'),
        weighted_residual=float(np.linalg.norm(r)),max_raw_residual=float(np.max(abs(raw))),stage9_residual=float(np.linalg.norm(r[Q.S.rowlev<10])),
        strain=float(m[1]),G=float(m[2]),cross=float(m[3]),K3=d['metrics'][-1],thresholds=d['thresholds'],
        gradient=d.get('gradient',d.get('projected_gradient')),min_hessian=min(d.get('hessian_eigenvalues',d.get('lagrange_hessian_eigenvalues',[float('nan')]))),
        max_coefficient=float(np.max(abs(X))),audit_precision='float64',source_method=d.get('method','float search'))
    out.append(record);print(json.dumps(record),flush=True)
Path('swarm/X12/runs/summary.json').write_text(json.dumps(out,indent=2))
