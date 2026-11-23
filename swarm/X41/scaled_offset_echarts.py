# Last updated 2026-11-22 20:26 by X41 (Codex), moving-family assistant
"""Factor alternative stage10 offset minors without discarding their factors."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def load(tag):
    source=HERE/'runs'/(tag+'.json.gz')
    if source.exists():raw=source.read_bytes()
    else:
        manifest=json.loads((HERE/'runs'/(tag+'.manifest.json')).read_text());chunks=[]
        for p in manifest['parts']:
            v=(HERE/'runs'/p['name']).read_bytes();assert hashlib.sha256(v).hexdigest()==p['sha256'];chunks.append(v)
        raw=b''.join(chunks);assert hashlib.sha256(raw).hexdigest()==manifest['assembled_sha256']
    return json.loads(gzip.decompress(raw)),hashlib.sha256(raw).hexdigest()

def main():
    start=time.time();records=[]
    c=fmpq_mpoly_ctx.get(['A','B','r','z'],ordering=Ordering.lex);names=c.names();A,B,r,z=c.gens()
    def factor_record(f):
        unit,fac=f.factor();check=c.constant(unit)
        for p,e in fac:check*=p**e
        assert check==f
        return {'unit':str(unit),'factors':[[str(p),int(e)] for p,e in fac]},[(len(p),int(e),list(map(int,p.degrees()))) for p,e in fac]
    for tag in ['scaled_offset_module10_col0','scaled_offset_module10_col1']:
        d,sha=load(tag);linear={v['id']:[parse(s,c,names) for s in v['coefficients']] for v in d['linear_consequences']}
        rows=[];contents=[];content_records=[]
        for label in ['row_2','row_3','row_1']:
            row=linear[label];common=next(p for p in row if p)
            for p in row:
                if p:common=common.gcd(p)
            rows.append([p/common for p in row]);contents.append(common)
            rec,stats=factor_record(common);content_records.append({'id':label,'common':str(common),'factorization':rec})
            print('CONTENT',tag,label,'factors',stats,flush=True)
        a,b,e=rows;det=a[0]*(b[1]*e[2]-b[2]*e[1])-a[1]*(b[0]*e[2]-b[2]*e[0])+a[2]*(b[0]*e[1]-b[1]*e[0])
        detrec,stats=factor_record(det);print('PRIMITIVE_MINOR',tag,'factors',stats,flush=True)
        records.append({'tag':tag,'source_sha256':sha,'row_ids':['row_2','row_3','row_1'],
                        'row_contents':content_records,'primitive_rows':[[str(p) for p in row] for row in rows],
                        'primitive_determinant':str(det),'primitive_determinant_factorization':detrec,
                        'full_minor_identity':'det(original rows)=product(row_contents)*primitive_determinant; all factors retained, not inverted.'})
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'names':list(names),'charts':records,'scope':'Factor analysis of exact necessary equations; no vanishing content may be discarded.'}
    payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(payload)<2000000
    (HERE/'runs/scaled_offset_echarts.json.gz').write_bytes(payload)
    print('DONE bytes',len(payload),'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
