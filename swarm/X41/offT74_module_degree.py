# Last updated 2026-11-22 22:20 by X41 (Codex), moving-family assistant
"""Exact finite-algebra calibration of B-row prolongation degree, fixed r only."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import nmod_poly
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();path=HERE/'runs/offT74_probe.json.gz';data=json.loads(gzip.decompress(path.read_bytes()));p=data['prime'];W=nmod_poly(data['W'],p)
    zero=nmod_poly([],p);one=nmod_poly([1],p);source=[[[nmod_poly(co,p) for co in pp] for pp in row] for row in data['matrix_B_polynomials']]
    cache={};units=[];results=[]
    def ser(f):return [int(v) for v in f.coeffs()]
    def red(f):return f%W
    def inv(f):
        f=red(f);key=tuple(ser(f))
        if key in cache:return cache[key]
        g,s,t=f.xgcd(W)
        if g!=1:return None
        quo,s=divmod(s,W);t+=quo*f;assert s*f+t*W==1;cache[key]=s;units.append({'element':ser(f),'inverse':ser(s),'bezout_W':ser(t)});return s
    for degree in range(2,9):
        width=3*(degree+1);rows=[];descriptors=[]
        for i,row in enumerate(source):
            actual=max(len(pp)-1 for pp in row)
            for shift in range(degree-actual+1):
                vector=[zero]*width
                for j,pp in enumerate(row):
                    for k,co in enumerate(pp):vector[3*(degree-k-shift)+j]=co
                rows.append(vector);descriptors.append({'source_row':i,'B_shift':shift})
        rank=0;pivots=[];operations=[]
        for col in range(width):
            selected=None;ii=None
            for i in range(rank,len(rows)):
                if not rows[i][col]:continue
                ii=inv(rows[i][col])
                if ii is not None:selected=i;break
            if selected is None:
                assert all(not rows[i][col] for i in range(rank,len(rows))),'Nonunit-only column needs coefficient-algebra splitting'
                continue
            rows[rank],rows[selected]=rows[selected],rows[rank];rows[rank]=[red(f*ii) for f in rows[rank]];eliminations=[]
            for i in range(len(rows)):
                if i==rank or not rows[i][col]:continue
                factor=rows[i][col];rows[i]=[red(a-factor*b) for a,b in zip(rows[i],rows[rank])];eliminations.append({'row':i,'factor':ser(factor)})
            operations.append({'column':col,'rank_row':rank,'selected_row':selected,'inverse':ser(ii),'eliminations':eliminations});pivots.append(col);rank+=1
        constant_rank=sum(col>=width-3 for col in pivots)
        results.append({'B_degree':degree,'row_descriptors':descriptors,'columns':width,'rank':rank,'constant_rank':constant_rank,
             'row_operations':operations,'rref_nonzero_rows':[[ser(f) for f in row] for row in rows[:rank]]})
        print('MACAULAY_DEGREE',degree,'rows',len(rows),'rank',rank,'constant_rank',constant_rank,'seconds',round(time.monotonic()-start,3),flush=True)
        if constant_rank==3:break
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest()},'prime':p,'rvalue':data['rvalue'],'W':data['W'],
      'coefficient_unit_witnesses':units,'results':results,
      'scope':'Complete fixed-r finite-algebra degree calibration only; not a characteristic-zero module certificate.'}
    print('OUTPUT',save_payload('offT74_module_degree',out),'seconds',time.monotonic()-start,'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
