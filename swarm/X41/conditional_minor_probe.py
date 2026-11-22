# Last updated 2026-11-22 17:12 by X41 (Codex), parameter-input assistant
"""Small exact gcd/content probes on conditional B-elimination minors."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive

HERE=Path(__file__).resolve().parent


def main():
    start=time.monotonic();source=HERE/'runs'/'conditional_structure.json.gz'
    raw=source.read_bytes();d=json.loads(gzip.decompress(raw));names=d['names']
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,r,z=ctx.gens();zero=ctx.constant(0)
    parse=lambda s:parse_generic(s,ctx,names)
    def coefficients(f,index):
        groups={}
        for m,c in f.to_dict().items():
            mm=list(m);k=int(mm[index]);mm[index]=0
            groups.setdefault(k,{})[tuple(mm)]=c
        return {k:ctx.from_dict(v) for k,v in groups.items()}
    def content_r(f):
        groups={}
        for m,c in f.to_dict().items():
            key=(m[0],m[1],m[3]);mm=(0,0,m[2],0)
            groups.setdefault(key,{})[mm]=c
        common=zero
        for terms in groups.values():
            p=ctx.from_dict(terms);common=p if not common else common.gcd(p)
            if common.is_constant():break
        return common
    result={'source_sha256':hashlib.sha256(raw).hexdigest(),'names':names,'minors':[],'leading_combinations':[]}
    minor_map={}
    for row in d['minors']:
        if row['pair'] not in (['G','H1'],['G','H2'],['H1','H2']):continue
        f=parse(row['polynomial']);content=content_r(f);reduced=primitive(f/content);removed=f/reduced
        assert not any(removed.degrees()[i] for i in (0,1,3))
        co,fac=removed.factor()
        print('MINOR',row['pair'],'TERMS',len(reduced),'DEGREES',list(map(int,reduced.degrees())),
              'CONTENT',co,'FACTORS',[(str(p),int(e)) for p,e in fac],flush=True)
        item={'pair':row['pair'],'reduced':str(reduced),'removed_content':str(removed)}
        result['minors'].append(item);minor_map[tuple(row['pair'])]=reduced
        for axis in (0,3):
            cs=coefficients(reduced,axis);deg=max(cs);leading=cs[deg]
            co,fac=leading.factor()
            print(' LEAD',names[axis],deg,'TERMS',len(leading),'FACTORS',[(str(p),int(e)) for p,e in fac],flush=True)
    f=minor_map[('G','H1')];g=minor_map[('G','H2')]
    common=f.gcd(g);result['minor_gcd']=str(common)
    print('MINOR_GCD TERMS',len(common),'DEGREES',list(map(int,common.degrees())),
          'POLY',str(common) if len(common)<20 else 'saved',flush=True)
    for axis in (0,3):
        fc=coefficients(f,axis);gc=coefficients(g,axis)
        assert max(fc)==max(gc)
        cf,cg=fc[max(fc)],gc[max(gc)];cgcd=cf.gcd(cg)
        mf,mg=cg/cgcd,cf/cgcd
        h=mf*f-mg*g
        if not h:continue
        primitive_h=primitive(h);hcontent=content_r(primitive_h)
        cleaned=primitive(primitive_h/hcontent);removed=h/cleaned
        result['leading_combinations'].append({'variable':names[axis],'first_multiplier':str(mf),
          'second_multiplier':str(mg),'removed_content':str(removed),'polynomial':str(cleaned)})
        print('CANCEL',names[axis],'TERMS',len(cleaned),'DEGREES',list(map(int,cleaned.degrees())),
              'MULTIPLIERS_TERMS',len(mf),len(mg),'CONTENT_TERMS',len(removed),flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    result['updated']=stamp+' by X41 (Codex)';result['scope']='Exact polynomial consequences. Removed parameter contents are recorded; dividing them requires their own ratio charts.'
    target=HERE/'runs'/'conditional_minor_probe.json.gz'
    packed=gzip.compress((json.dumps(result,separators=(',',':'))+'\n').encode(),mtime=0)
    assert len(packed)<1900000;target.write_bytes(packed)
    print('DONE SECONDS',round(time.monotonic()-start,3),'MAXRSS_KB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          'BYTES',len(packed),'SHA256',hashlib.sha256(packed).hexdigest(),flush=True)


if __name__=='__main__':main()
