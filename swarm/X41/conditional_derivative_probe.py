# Last updated 2026-11-22 17:14 by X41 (Codex), parameter-input assistant
"""Light exact comparisons with derivatives of the scaled stage10 nonic."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive

HERE=Path(__file__).resolve().parent


def main():
    start=time.monotonic();sp=HERE/'runs'/'conditional_structure.json.gz';mp=HERE/'runs'/'conditional_minor_probe.json.gz'
    s=json.loads(gzip.decompress(sp.read_bytes()));m=json.loads(gzip.decompress(mp.read_bytes()));names=s['names']
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,r,z=ctx.gens();zero=ctx.constant(0)
    parse=lambda text:parse_generic(text,ctx,names)
    def cf(f,j):
        groups={}
        for ex,c in f.to_dict().items():
            ee=list(ex);k=int(ee[j]);ee[j]=0;groups.setdefault(k,{})[tuple(ee)]=c
        return {k:ctx.from_dict(d) for k,d in groups.items()}
    F,G=parse(s['core']['F']),parse(s['core']['G'])
    a,b,c=[cf(F,1).get(i,zero) for i in (2,1,0)];e,f,l=[cf(G,1).get(i,zero) for i in (2,1,0)]
    U=a*f-e*b;V=a*l-e*c;R=(a*V*V-b*V*U+c*U*U)/a
    P=primitive(R/(2654208*r*r));assert not any(P.degrees()[i] for i in (1,))
    print('P TERMS',len(P),'DEGREES',list(map(int,P.degrees())),flush=True)
    targets=[parse(row['reduced']) for row in m['minors'] if row['pair'] in (['G','H1'],['G','H2'])]
    lp=cf(P,0)[9]
    out={'sources':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (sp,mp)},'names':names,'P':str(P),'comparisons':[]}
    derivatives={n:P.derivative(j) for j,n in [(0,'A'),(2,'r'),(3,'z')]}
    for name,f in derivatives.items():
        print('DERIVATIVE',name,'TERMS',len(f),'DEGREES',list(map(int,f.degrees())),flush=True)
    for index,target in enumerate(targets):
        lt=cf(target,0)[8];der=derivatives['A'];ld=cf(der,0)[8];common=lt.gcd(ld)
        delta=(ld/common)*target-(lt/common)*der
        delta=primitive(delta)
        print('TARGET_MINUS_PA',index,'TERMS',len(delta),'DEGREES',list(map(int,delta.degrees())),flush=True)
        out['comparisons'].append({'target':index,'difference':str(delta),
          'target_multiplier':str(ld/common),'PA_multiplier':str(lt/common)})
    out['derivatives']={k:str(v) for k,v in derivatives.items()}
    out['targets']=list(map(str,targets))
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();out['updated']=stamp+' by X41 (Codex)'
    target=HERE/'runs'/'conditional_derivative_probe.json.gz'
    raw=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(raw)<1900000;target.write_bytes(raw)
    print('DONE SECONDS',round(time.monotonic()-start,3),'MAXRSS_KB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)


if __name__=='__main__':main()
