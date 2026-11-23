# Last updated 2026-11-22 20:50 by X41 (Codex), moving-family assistant
"""Exact pseudo-reduction of compact scalar rows into the cubic coefficient algebra."""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--row',type=int,required=True);args=ap.parse_args();start=time.time()
    tp=HERE/'runs/scaled_offset_T_compact.json.gz';sp=HERE/'runs'/f'scaled_offset_T_compact_row{args.row}.json.gz'
    t=json.loads(gzip.decompress(tp.read_bytes()));s=json.loads(gzip.decompress(sp.read_bytes()));names=t['names']
    c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);b,r,z=c.gens();zero,one=c.constant(0),c.constant(1)
    P=parse(t['P'],c,names);lc=parse(t['P_leading_coefficient'],c,names);records=[]
    for j,text in enumerate(s['delta_coefficients']):
        f=parse(text,c,names);rest=f;M=one;Q=zero;steps=0
        while rest and int(rest.degrees()[0])>=3:
            degree=int(rest.degrees()[0]);top=c.from_dict({(0,m[1],m[2]):co for m,co in rest.to_dict().items() if m[0]==degree})
            Q=lc*Q+top*b**(degree-3);rest=lc*rest-top*b**(degree-3)*P;M*=lc;steps+=1
        assert M*f==Q*P+rest
        common=M.gcd(rest)
        assert not common.degrees()[0];M=M/common;rest=rest/common;Q=Q/common
        assert M*f==Q*P+rest
        record={'delta_power':j,'multiplier':str(M),'P_quotient':str(Q),'remainder':str(rest),'raw_pseudo_steps':steps,
                'canceled_common_parameter_factor':str(common),'identity':'multiplier*source_coefficient=P_quotient*P+remainder'}
        records.append(record)
        print('REDUCED delta',j,'remainder_terms',len(rest),'degrees',rest.degrees(),'multiplier_terms',len(M),
              'steps',steps,'elapsed',round(time.time()-start,3),flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [tp,sp]},'names':names,
         'source_row':args.row,'leading_parameter_guard':str(lc),'coefficients':records,
         'scope':'Exact cubic-algebra representation on the additional parameter chart leading_parameter_guard!=0. The vanishing leading coefficient remains a separate case.'}
    payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0)
    if len(payload)<2000000:(HERE/'runs'/f'scaled_offset_T_reduced_row{args.row}.json.gz').write_bytes(payload)
    else:
        parts=[]
        for i in range(0,len(payload),1500000):
            dest=HERE/'runs'/(f'scaled_offset_T_reduced_row{args.row}.json.gz.part'+str(i//1500000));piece=payload[i:i+1500000];dest.write_bytes(piece)
            parts.append({'name':dest.name,'sha256':hashlib.sha256(piece).hexdigest(),'bytes':len(piece)})
        (HERE/'runs'/f'scaled_offset_T_reduced_row{args.row}.manifest.json').write_text(json.dumps({'updated':out['updated'],'parts':parts,
                   'assembled_sha256':hashlib.sha256(payload).hexdigest(),'format':'Concatenate, verify hash, decompress, JSON-decode.'},separators=(',',':'))+'\n')
    print('DONE bytes',len(payload),'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
