# Last updated 2026-11-22 20:49 by X41 (Codex), moving-family assistant
"""Exact beta=q²B compact chart for the T-family cubic and kernel direction."""
import gzip,hashlib,json,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    start=time.time();source=HERE/'runs/scaled_offset_T_matrix.json.gz';d=json.loads(gzip.decompress(source.read_bytes()))
    old=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);names=['b','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    b,r,z=c.gens();q=2*r-3*z+6;polys={};orders={}
    for name,text in [('P',d['P'])]+[(f'p{j}',s) for j,s in enumerate(d['direction'])]:
        f=parse(text,old,d['names']);groups={}
        for m,co in f.to_dict().items():groups.setdefault(int(m[0]),{})[(0,m[1],m[2])]=co
        out=c.constant(0);vals=[]
        for j,v in groups.items():
            coefficient=c.from_dict(v);reduced=coefficient/q**(2*j);assert coefficient==q**(2*j)*reduced
            out+=b**j*reduced;vals.append({'b_power':j,'removed_q_power':2*j})
        polys[name]=str(out);orders[name]=vals
        print('COMPACT',name,'terms',len(out),'degrees',out.degrees(),flush=True)
    P=parse(polys['P'],c,names);lc=c.from_dict({(0,m[1],m[2]):co for m,co in P.to_dict().items() if m[0]==3})
    H=parse(d['H'],c,names);C=parse(d['C'],c,names)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'names':names,'q':str(q),'H':str(H),'C':str(C),
         'P':polys['P'],'direction':[polys[f'p{j}'] for j in range(3)],'termwise_q_divisions':orders,
         'P_leading_coefficient':str(lc),'chart':'q!=0; A=−C/(16q),B=b/q²; offset=delta*direction. Finite-free cubic algebra additionally inverts P_leading_coefficient.',
         'scope':'Exact change of chart for the constructed rank-drop family, no full-necessity assertion.'}
    payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0)
    (HERE/'runs/scaled_offset_T_compact.json.gz').write_bytes(payload)
    print('DONE leading_terms',len(lc),'bytes',len(payload),'seconds',round(time.time()-start,3),flush=True)

if __name__=='__main__':main()
