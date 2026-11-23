# Last updated 2026-11-22 20:47 by X41 (Codex), moving-family assistant
"""Targeted original shifted residual on the T/cubic kernel direction."""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--row',type=int,default=0);args=ap.parse_args();start=time.time()
    tp=HERE/'runs/scaled_offset_T_matrix.json.gz';sp=HERE/'runs/scaled_offsets_full.json.gz'
    t=json.loads(gzip.decompress(tp.read_bytes()));s=json.loads(gzip.decompress(sp.read_bytes()))
    names=t['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);B,r,z=c.gens();zero=c.constant(0)
    old=fmpq_mpoly_ctx.get(s['names'],ordering=Ordering.lex)
    H,C,P=[parse(t[k],c,names) for k in ['H','C','P']];direction=[parse(text,c,names) for text in t['direction']]
    row=s['rows'][args.row];f=parse(row['polynomial'],old,s['names']);dA=int(f.degrees()[3]);groups={}
    for mon,co in f.to_dict().items():
        groups.setdefault(mon[:3],{}).setdefault(int(mon[3]),{})[mon[4:]]=co
    coefficients=[zero]*(row['offset_degree']+1);restricted=[]
    for ex,apowers in groups.items():
        term=sum((c.from_dict(v)*(-C)**j*H**(dA-j) for j,v in apowers.items()),zero)
        restricted.append({'offset_exponents':list(map(int,ex)),'coefficient_after_H_clearing':str(term)})
        for p,e in zip(direction,ex):term*=p**e
        coefficients[sum(ex)]+=term
    residues=[]
    for j,p in enumerate(coefficients):
        q,rem=divmod(p,P);assert p==q*P+rem
        residues.append({'delta_power':j,'coefficient':str(p),'P_quotient':str(q),'remainder':str(rem)})
        print('COEFFICIENT delta',j,'terms',len(p),'remainder_terms',len(rem),'degrees',rem.degrees(),flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [tp,sp]},'names':names,
         'source_row':args.row,'labels':row['labels'],'H_clearing_power':dA,'restricted_coefficients':restricted,
         'delta_coefficients_and_P_divisions':residues,
         'scope':'H^dA*original_shifted_row after A=−C/H and offset=delta*direction. Every P division retained; nonzero ordinary remainder is not claimed reduced in B over the parameter fraction field.'}
    payload=gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
    if len(payload)<2000000:(HERE/'runs'/f'scaled_offset_T_scalar{args.row}.json.gz').write_bytes(payload)
    else:
        parts=[]
        for i in range(0,len(payload),1500000):
            dest=HERE/'runs'/(f'scaled_offset_T_scalar{args.row}.json.gz.part'+str(i//1500000));piece=payload[i:i+1500000];dest.write_bytes(piece)
            parts.append({'name':dest.name,'sha256':hashlib.sha256(piece).hexdigest(),'bytes':len(piece)})
        (HERE/'runs'/f'scaled_offset_T_scalar{args.row}.manifest.json').write_text(json.dumps({'updated':out['updated'],'parts':parts,
                   'assembled_sha256':hashlib.sha256(payload).hexdigest(),'format':'Concatenate parts, verify hash, gzip-decompress, JSON-decode.'},separators=(',',':'))+'\n')
    print('DONE bytes',len(payload),'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
