# Last updated 2026-11-22 23:56 by X41 (Codex)
"""Exact redundant low-offset linear and rank-minor source identities.

Every appended polynomial is checked as an explicit combination of the
original12 equations and the chart equation inv*z*U-1 (or V). Thus this
preconditioning preserves the whole parameter-plane ideal, including every
special parameter, and supplies a direct arithmetic certificate.
"""
import argparse,gzip,hashlib,json,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from qslib import msolve
H=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--chart',choices=['U','V'],default='U');a=ap.parse_args();start=time.monotonic()
    src=H/'runs'/f'hzero10_extra_{a.chart}_p0.ms';raw=msolve.parse_input(src.read_text());assert raw.report.ok and raw.char==0
    names=list(raw.variables);assert names==['inv','U','V','A','B','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    I=[c.from_dict(d) for d in raw.polys];assert len(I)==13
    inv,U,V,A,B,z=c.gens();q=I[-1];n=len(I);zero=c.constant(0);one=c.constant(1)
    selected={'U':U,'V':V}[a.chart];assert q==inv*z*selected-1
    monomials=[(2,0),(1,1),(0,2),(1,0),(0,1)]
    basis=lambda i:[one if j==i else zero for j in range(n)]
    def combine(v):return sum((f*g for f,g in zip(v,I)),zero)
    def rowpoly(row):return sum((f*U**ex[0]*V**ex[1] for f,ex in zip(row,monomials)),zero)
    def normalize(row,vec):
        common=None
        for f in row:
            if f:common=f if common is None else common.gcd(f)
        if not common:return row,vec
        # Divide only by actual z-units. Preserve any background content.
        k=min(m[-1] for f in row if f for m in f.to_dict())
        unit=(z**k)*next(f.leading_coefficient() for f in row if f)
        new=[f/unit for f in row];scale=(inv*selected)**k/unit.leading_coefficient()
        vv=[f*scale for f in vec]
        if k:
            geo=sum(((inv*z*selected)**j for j in range(k)),zero)
            vv[-1]-=geo*rowpoly(new)
        assert combine(vv)==rowpoly(new)
        return new,vv
    rows=[]
    for i,f in enumerate(I[:-1]):
        if any(m[1]+m[2]==0 or m[1]+m[2]>2 for m in f.to_dict()):continue
        coeffs=[{} for ex in monomials]
        for m,co in f.to_dict().items():
            ex=(int(m[1]),int(m[2]));j=monomials.index(ex);mm=list(m);mm[1]=mm[2]=0;mm=tuple(mm)
            coeffs[j][mm]=co
        rows.append((i,[c.from_dict(d) for d in coeffs],basis(i)))
    initial_count=len(rows);steps=[]
    for col in range(3):
        eligible=[(sum(len(f) for f in row),i) for i,(_,row,_) in enumerate(rows) if row[col]]
        if not eligible:continue
        _,idx=min(eligible);lab,pivot,pv=rows.pop(idx);updated=[]
        for rlab,row,vec in rows:
            if not row[col]:updated.append((rlab,row,vec));continue
            div=pivot[col].gcd(row[col]);m=pivot[col]/div;d=row[col]/div
            rr=[m*f-d*g for f,g in zip(row,pivot)];vv=[m*f-d*g for f,g in zip(vec,pv)]
            if any(rr):
                rr,vv=normalize(rr,vv);updated.append((rlab,rr,vv))
                steps.append({'row':rlab,'pivot':lab,'column':col,'multiplier_terms':[len(m),len(d)]})
        rows=updated
    linear=[]
    for lab,row,vec in rows:
        assert not any(row[:3]);f=rowpoly(row);assert combine(vec)==f
        linear.append((lab,row[3:],f,vec))
    assert len(linear)>=2
    extras=[(f'vector_{lab}',f,v) for lab,_,f,v in linear]
    for i,(lab,(ai,bi),fi,vi) in enumerate(linear):
        for labj,(aj,bj),fj,vj in linear[i+1:]:
            det=ai*bj-aj*bi
            if not det:continue
            if a.chart=='U':v=[(bj*x-bi*y)*inv*z for x,y in zip(vi,vj)]
            else:v=[(ai*y-aj*x)*inv*z for x,y in zip(vi,vj)]
            v[-1]-=det;assert combine(v)==det
            extras.append((f'minor_{lab}_{labj}',det,v))
    augmented=I+[f for _,f,_ in extras]
    target=H/'runs'/f'hzero10_augmented_{a.chart}.ms';written=msolve.write_input(target,augmented,0,names);assert msolve.lint_file(target).ok
    cert=[]
    for label,f,v in extras:
        assert combine(v)==f
        bad=list(v);bad[0]+=1;assert combine(bad)!=f
        cert.append({'label':label,'polynomial':str(f),'multipliers':[str(g) for g in v]})
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
       'source':src.name,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'names':names,'chart':a.chart,
       'original_rows':len(I),'initial_low_offset_rows':initial_count,'steps':steps,'exact_members':cert,
       'augmented_input':target.name,'augmented_input_sha256':written.sha256,'seconds':time.monotonic()-start,
       'scope':'Exact explicit source combinations, checked by polynomial multiplication and corruption controls. No new guard or solution assumption.'}
    blob=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(blob)<1900000
    (H/'runs'/f'hzero10_augment_{a.chart}.json.gz').write_bytes(blob)
    print('AUGMENTED',a.chart,'linear',len(linear),'extras',len(extras),'bytes',len(blob),'seconds',round(time.monotonic()-start,3),flush=True)

if __name__=='__main__':main()
