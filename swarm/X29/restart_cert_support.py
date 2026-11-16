"""Bounded sparse support census before allocating any dense Bezout matrix.

Run only via swarm/sw run X29.  This allocates no matrix and launches no
solver.  Its memory estimate is a conservative scheduling heuristic,
not a mathematical guarantee about a library's peak allocation.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import time

from flint import fmpq_mpoly, fmpq_mpoly_ctx, nmod_mpoly, nmod_mpoly_ctx
from modular_bezout import read_chunks
from artifacts import equations, read_json


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('manifest')
    ap.add_argument('--tag',default='restart_cert_line_support')
    ap.add_argument('--max-products',type=int,default=2000000)
    ap.add_argument('--max-rows',type=int,default=25000)
    ap.add_argument('--max-columns',type=int,default=20000)
    args=ap.parse_args()
    assert re.fullmatch(r'restart_cert_[A-Za-z0-9_.-]+',args.tag)
    assert Path(args.manifest).resolve().is_relative_to(Path('swarm/X29').resolve())
    start=time.time()
    saved=json.loads(Path(args.manifest).read_text())
    assert saved['used_primes'], 'No completed modular lift to census.'
    names=saved['names']; prime=saved['used_primes'][0]
    supportfile=str(Path(args.manifest).with_suffix(''))+f'_p{prime}.json'
    lift=json.loads(Path(supportfile).read_text())
    assert lift['verified_modular_identity']
    strings=equations(read_json(saved['model']))
    h=hashlib.sha256(json.dumps(strings).encode()).hexdigest()
    assert h==saved['input_sha256']==lift['input_sha256']
    assert len(strings)==len(lift['multipliers'])
    C=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
    P=nmod_mpoly_ctx.get(names,prime,ordering='degrevlex')
    rows={(0,)*len(names)}
    columns=0; products=0; stop=None
    details=[]
    for index,(text,paths) in enumerate(zip(strings,lift['multipliers'])):
        f=fmpq_mpoly(text,C)
        support=set(nmod_mpoly(read_chunks(paths),P).to_dict())
        fs=list(f.to_dict())
        details.append(dict(input_polynomial=index+1,polynomial_terms=len(fs),
                            multiplier_support=len(support)))
        for m in support:
            columns+=1
            products+=len(fs)
            if columns>args.max_columns or products>args.max_products:
                stop='explicit sparse census column/product cap';break
            rows.update(tuple(int(a)+int(b) for a,b in zip(m,n)) for n in fs)
            if len(rows)>args.max_rows:
                stop='explicit sparse census row cap';break
        if stop:break
    # FLINT uses word-sized dense entries; the much larger multiplier
    # allows for transposes, Python construction lists, pivots, and copies.
    matrix_entries=len(rows)*columns
    heuristic_bytes=64*matrix_entries+256*products+128*1024**2
    safe=(stop is None and heuristic_bytes<=2800*1024**2 and
          max(len(rows),columns)<=12000)
    result=dict(source=saved['model'],support_manifest=supportfile,input_sha256=h,
                prime=prime,complete=(stop is None),stopped_reason=stop,
                rows=len(rows),columns=columns,product_nnz_before_cancellation=products,
                dense_entries=matrix_entries,dense_one_matrix_bytes=8*matrix_entries,
                conservative_peak_bytes_heuristic=heuristic_bytes,
                permits_bounded_dense_rank_attempt_under_4GB=safe,
                scheduling_note=('All dimensions exact only if complete. Never run the dense rank '
                                 'tool if this scheduling gate is false. A true gate is still a '
                                 'heuristic: retain the runner 4GB cap.'),
                polynomial_support_details=details,no_dense_matrix_allocated=True,
                seconds=time.time()-start)
    path=Path('swarm/X29/runs')/(args.tag+'.json')
    path.write_text(json.dumps(result,indent=2))
    print(json.dumps({k:v for k,v in result.items() if k!='polynomial_support_details'},indent=2),flush=True)


if __name__=='__main__':main()
