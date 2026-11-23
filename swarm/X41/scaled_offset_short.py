# Last updated 2026-11-22 20:31 by X41 (Codex), moving-family assistant
"""Five original shifted rows give a short C-free linear certificate."""
import gzip,hashlib,json,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    start=time.time();sp=HERE/'runs/scaled_offsets_full.json.gz';kp=HERE/'runs/scaled_offset_rank.json.gz'
    source=json.loads(gzip.decompress(sp.read_bytes()));rank=json.loads(gzip.decompress(kp.read_bytes()))
    names=source['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);U,V,W,A,B,r,z=c.gens()
    ids=[0,2,3,9,23];F={i:parse(source['rows'][i]['polynomial'],c,names) for i in ids}
    L=[F[2],6*(F[0]-F[3])/r,33*(31*F[23]-11*F[9]-2*(r+8)*(10*r-93)*F[0])/(803*(r+8))]
    coeff=[]
    for f in L:
        assert all(sum(m[:3])==1 for m in f.to_dict())
        row=[f.derivative(j) for j in range(3)];assert sum((x*y for x,y in zip(row,[U,V,W])),c.constant(0))==f
        coeff.append(row)
    a,b,e=coeff;det=a[0]*(b[1]*e[2]-b[2]*e[1])-a[1]*(b[0]*e[2]-b[2]*e[0])+a[2]*(b[0]*e[1]-b[1]*e[0])
    K=parse(rank['K'],c,names);mult=-r*r*(r+8)**2/5511315456;assert det==mult*K
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [sp,kp]},'names':names,
         'source_rows':[source['rows'][i] for i in ids],
         'source_offset_images':source['images_numerators'],'source_offset_denominator':source['common_denominator'],
         'linear_formulas':['L0=f2','L1=6*(f0-f3)/r','L2=33*(31*f23-11*f9-2*(r+8)*(10*r-93)*f0)/(803*(r+8))'],
         'linear_rows':[[str(x) for x in row] for row in coeff],'K':str(K),'determinant_multiplier':str(mult),
         'identity':'det(linear_rows)=determinant_multiplier*K; checked exact.',
         'scope':'Only r and r+8, already original parameter units, are inverted. C and all backgrounds retained.'}
    payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(payload)<2000000
    (HERE/'runs/scaled_offset_short.json.gz').write_bytes(payload)
    print('CHECKED 5 source rows,3 explicit linear combinations,unit*K determinant;bytes',len(payload),'seconds',round(time.time()-start,3),flush=True)

if __name__=='__main__':main()
