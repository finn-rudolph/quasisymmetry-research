# Last updated 2026-11-22 22:48 by X41 (Codex), moving-family assistant
"""Divide only proved shared row/column guard factors from both integer matrices."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from macaulay_degree import dual

HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();source=HERE/'runs/constructed_scaled_matrices.json.gz';raw=source.read_bytes();data=json.loads(gzip.decompress(raw))
    ctx=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex);r,z=ctx.gens();guards=[r,r+6,r-2]
    matrices=[[[parse(s,ctx,['r','z']) for s in row] for row in item['integer_matrix']] for item in data['matrices']]
    original=[[row[:] for row in M] for M in matrices]
    rows=[ctx.constant(1) for i in range(9)];columns=[ctx.constant(1) for i in range(9)];steps=[]
    def bounds():
        out=[]
        for variable in range(2):
            weights=[[max(int(M[i][j].degrees()[variable]) if M[i][j] else -100000 for M in matrices) for j in range(9)] for i in range(9)]
            u,v=dual(weights);out.append({'parameter':['r','z'][variable],'bound':sum(u)+sum(v),'row_weights':u,'column_weights':v})
        return out
    before=bounds()
    for phase in range(4):
        changed=False
        for mode in ['row','column']:
            for index in range(9):
                cells=[(e,index,j) if mode=='row' else (e,j,index) for e in range(2) for j in range(9)]
                for guard in guards:
                    exponent=0
                    while True:
                        divided=[divmod(matrices[e][i][j],guard) for e,i,j in cells]
                        if any(rem for quo,rem in divided):break
                        assert any(matrices[e][i][j] for e,i,j in cells)
                        for (e,i,j),(quo,rem) in zip(cells,divided):matrices[e][i][j]=quo
                        exponent+=1
                    if exponent:
                        (rows if mode=='row' else columns)[index]*=guard**exponent
                        steps.append({'mode':mode,'index':index,'guard':str(guard),'exponent':exponent})
                        changed=True
        if not changed:break
    for e in range(2):
        for i in range(9):
            for j in range(9):assert original[e][i][j]==rows[i]*columns[j]*matrices[e][i][j]
    content=ctx.constant(1)
    for f in rows+columns:content*=f
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(raw).hexdigest(),'source':source.name,
         'names':['r','z'],'row_factors':list(map(str,rows)),'column_factors':list(map(str,columns)),
         'steps':steps,'determinant_factor':str(content),'factorization':[[str(f),int(e)] for f,e in content.factor()[1]],
         'degree_bounds_before':before,'degree_bounds_after':bounds(),
         'matrices':[{'name':data['matrices'][e]['name'],'integer_matrix':[[str(f) for f in row] for row in M],
             'terms':sum(len(f) for row in M for f in row),'entry_degree_maxima':[max(int(f.degrees()[j]) for row in M for f in row) for j in range(2)]} for e,M in enumerate(matrices)],
         'identity':'For e=1,2, original_K_e[i,j]=row_factors[i]*column_factors[j]*reduced_K_e[i,j]. All162 polynomial identities checked exactly.',
         'scope':'Only chart factors r,r+6,r-2 divided; no background or nonunit parameter factor removed.'}
    packed=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(packed)<1900000
    dest=HERE/'runs/constructed_matrix_content.json.gz';dest.write_bytes(packed)
    print('FACTORS',steps,'DETERMINANT_FACTOR',out['factorization'],flush=True)
    print('BOUNDS_BEFORE',before,'BOUNDS_AFTER',out['degree_bounds_after'],flush=True)
    print('MATRICES',[(m['name'],m['entry_degree_maxima'],m['terms']) for m in out['matrices']],flush=True)
    print('DONE',len(packed),'bytes','seconds',round(time.monotonic()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
