"""Source transformations for small matched experiments. Never edit the originals."""
from pathlib import Path
from meter import imports,imp_re,sha,emit
import re

prefix='QS.Proofs.QuarticRigidity'
half='QS.Quartic.Ellipse.Half.'
suffix='\nend\n\nend QS.Quartic.Ellipse.Half\n'


def src(name):
    return Path(name.replace('.','/')+'.lean').read_text()


def q(name):
    return src(prefix+name)


def header(s):
    return s[:s.index('/-!')] if '/-!' in s else s[:s.index('@[expose]')]


def joined(strings):
    """Concatenate in dependency order. Scoped sections keep declarations public
    and prevent options/variables/open from leaking into the next module."""
    heads=[]
    bodies=[]
    for s in strings:
        inds=list(imp_re.finditer(s))
        body=s[inds[-1].end():] if inds else s[len('module'):]
        heads.extend(m[0] for m in inds if not m[1].startswith('Bench'))
        bodies.append('section\n'+body+'\nend\n')
    return 'module\n\n'+'\n'.join(dict.fromkeys(heads))+'\n\n'+'\n'.join(bodies)


def external(specs):
    return sorted({i for s in specs.values() for i in imports(s) if i not in specs})


def rename(parts):
    names={n:'Bench'+str(k) for k,n in enumerate(parts)}
    def edit(m):
        return m[0].replace(m[1],names.get(m[1],m[1]))
    return {names[n]:imp_re.sub(edit,s) for n,s in parts.items()}


def variants(parts,roots,one):
    split=rename(parts)
    last=list(split)[-1]
    merged=joined(split.values())
    return [('files',split,{last:roots}),
            ('joined',{'Bench0':merged},{'Bench0':roots}),
            ('one',{'Bench0':one},{'Bench0':roots})]


def covers():
    for path in sorted(Path('QS/Proofs').glob('QuarticRigidity*.lean')):
        s=path.read_text()
        if 'cover (Tables.join' in s:
            yield path.stem[len('QuarticRigidity'):]


def cover(name):
    final=q(name)
    match=re.search(r'^theorem (\w+)_check : eqvO (\w+) (\w+) = true :=\n  cover \(Tables.join.*$',final,re.M)
    t=match[1]
    ns=re.search(r'^namespace (\S+)',final,re.M)[1]
    count=len(re.findall(t+'part[0-9]+',match[0]))
    parts={prefix+name+'Part'+str(i):q(name+'Part'+str(i)) for i in range(count-1)}
    parts[prefix+name]=final
    first=list(parts.values())[0]
    a=first.index('theorem '+t+'part0')
    assert all(body.count('decide +kernel')==1 for body in parts.values())
    assert all('theorem '+t+'part'+str(k)+' :' in body for k,body in enumerate(parts.values()))
    one=first[:a]+match[0].split(':=')[0]+':= by\n  decide +kernel'+final[match.end():]
    assert one.count('decide +kernel')==1
    return variants(parts,[ns+'.'+t+'_check'],one)


def transfer():
    # Values only inputs, built once immediately before both arms. Neither
    # endpoint proof nor the original transfer is imported into any arm.
    data={}
    for name in ['HalfPU23','HalfPV32','HalfJetC52','HalfQuotC52']:
        s=q(name)
        if name in ('HalfPU23','HalfPV32'):
            s=re.sub('^import QS[.]Proofs[.]QuarticRigidityHalfSplitOUT[UV]\n','',s,flags=re.M)
            s=s[:s.index('theorem ')]+suffix
        data[prefix+name]=s
    dep=joined(rename(data).values())
    s=q('HalfBasisC52')
    # Use the prebuilt data module; identical for both arms.
    def inp(s):
        return s.replace(prefix+'HalfQuotC52','XInputs')
    parts={prefix+n:inp(q(n)) for n in ['HalfSplit','HalfSplitTransfer','HalfBasisC52']}
    one=inp(s).replace('import '+prefix+'HalfSplitTransfer\n','').replace(
        '  Split.residue_check','  by decide +kernel')
    assert one.count('decide +kernel')==1
    return dep,variants(parts,[half+'transferRemainder',half+'transferC52'],one)


def endpoints():
    parts={}
    def add(n):
        for i in imports(q(n)):
            if i.startswith(prefix+'HalfSplit') and i not in parts:
                add(i[len(prefix):])
        parts[prefix+n]=q(n)
    for n in ['HalfPU23','HalfPV32']:
        add(n)
    # Both endpoints, common split machinery charged only once.
    split=rename(parts)
    roots=[half+t for t in ['pu23_check','pu23_rep','pv32_check','pv32_rep']]
    direct=[]
    for n,c in [('HalfPU23','U'),('HalfPV32','V')]:
        s=q(n)
        s=s.replace('import '+prefix+'HalfSplitOUT'+c+'\n','')
        if c=='V':
            s=s.replace(prefix+'HalfPU23',prefix+'HalfDirect')
        s=re.sub('  Eq.trans \\(Split.out'+c+'_compare \\w+\\) \\(by decide \\+kernel\\)','  by decide +kernel',s)
        assert 'Split.' not in s and s.count('decide +kernel')==1
        direct.append((c,{'Bench0':s},{'Bench0':roots[:2] if c=='U' else roots[2:]}))
    assert len(split)==75,len(split)
    return [('split',split,{list(split)[-1]:roots})]+direct
