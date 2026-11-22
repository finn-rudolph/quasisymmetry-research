# Last updated 2026-11-22 16:32 by X41 (Codex), parameter-input assistant
"""Lightweight support-only Kummer probes; no solver or polynomial expansion.

Reads the two validated strict plane inputs and compares supports. This is a
finite-field support statement, not a characteristic-zero leading-ideal claim.
Reports top-form coverage, degree costs, and nearest deficits for missing vars.
"""
import hashlib, json, math, subprocess
from pathlib import Path
import numpy as np
from qslib.msolve import parse_input

HERE=Path(__file__).resolve().parent


def main():
    inputs=[HERE/'cluster'/'inputs'/f'sigma11_plane_p{p}.ms' for p in (65521,65519)]
    parsed=[];hashes={}
    for path in inputs:
        data=path.read_bytes();hashes[path.name]=hashlib.sha256(data).hexdigest()
        source=parse_input(data.decode(),str(path))
        assert not source.report.errors and not source.report.counts
        parsed.append(source)
    assert parsed[0].variables==parsed[1].variables
    support_equal=[set(a)==set(b) for a,b in zip(parsed[0].polys,parsed[1].polys)]
    assert len(parsed[0].polys)==len(parsed[1].polys)
    names=list(parsed[0].variables);parameters={'h0','g0'}
    xi=[i for i,n in enumerate(names) if n not in parameters]
    # Union guards against a coefficient disappearing at either prime.
    polys=[np.array(sorted(set(a)|set(b)),dtype=np.int64) for a,b in zip(parsed[0].polys,parsed[1].polys)]
    weights={'standard':{n:1 for n in names}}
    for name,normal,offset in [('jet_plus_one',(2,1,3),1),('physical_index',(2,2,3),0)]:
        w={n:1 for n in names}
        w.update(dict(zip(('u_s1v','u_nr2','u_nr3'),normal)))
        for j in range(2,8):w[f'a{j}v']=j+offset
        weights[name]=w
    results=[]
    for tag,wdict in weights.items():
        w=np.array([wdict[n] for n in names],dtype=np.int64)
        covered=np.zeros(len(names),bool);nearest={n:None for n in names}
        degrees=[]
        for k,E in enumerate(polys):
            deg=E@w;top=int(deg.max());degrees.append(top)
            covered|=(E[deg==top]>0).any(axis=0)
            for i,n in enumerate(names):
                active=E[:,i]>0
                if active.any():
                    deficit=top-int(deg[active].max())
                    if nearest[n] is None or deficit<nearest[n]['deficit']:
                        nearest[n]={'deficit':deficit,'row':k}
        missing=[names[i] for i in xi if not covered[i]]
        rec={'name':tag,'weights':wdict,'kummer_degree':math.prod(wdict.values()),
             'max_degree':max(degrees),'sum_degree':sum(degrees),'missing':missing,
             'nearest_missing':{n:nearest[n] for n in missing}}
        results.append(rec)
        print(tag,'max_degree',rec['max_degree'],'sum_degree',rec['sum_degree'],
              'kummer_degree',rec['kummer_degree'],'missing',missing,flush=True)
        if missing:print('nearest_missing',rec['nearest_missing'],flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    report={'updated':stamp+' by X41 (Codex)','input_sha256':hashes,
            'equal_support_rows':sum(support_equal),'rows':len(polys),
            'variables':names,'results':results,
            'scope':'Union of supports at two validated good primes; no solver and no quotient-length control.'}
    target=HERE/'runs'/'weight_support.json'
    target.write_text(json.dumps(report,indent=2)+'\n')
    print('SUPPORT_EQUAL_ROWS',sum(support_equal),'OF',len(polys),'REPORT',target,flush=True)


if __name__=='__main__':main()
