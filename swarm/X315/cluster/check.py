"""Summarize X235's augmented private traversal or validate the axiom lists."""
from pathlib import Path
import collections,json,re,sys

prefix = 'QS.RankTransverse.V.'
proofs = {'QS.Data.TransverseInv'+s for s in
          ('Low','Mid','Corrections','RawTangent','RawNormal','RawArea','RawR43','N')}
proofs.add('QS.Proofs.TransverseInvCorrect')
conditions = {'QS.Data.TransverseInvEquations','QS.Proofs.TransverseInvConditions'}


def walk(path, phase):
    owners={}
    found=collections.defaultdict(set)
    n=0
    ended=False
    for line in path.open():
        fields=line.rstrip('\n').split('\t')
        if fields[0]=='M':
            owners[fields[1]]=json.loads(fields[2])[0]
        if fields[0] in ('D','S','V'):
            n+=int(fields[0]=='D')
            mod=owners[fields[2]]
            name=json.loads(fields[3])[0]
            if mod in proofs|conditions:
                found[mod].add(name)
        if fields[0]=='END':
            assert n==int(fields[1]) and n>0
            ended=True
    assert ended
    mods=set(owners.values())
    print(phase,'visited',n,'names, imported',len(mods),'modules,',sum(x.startswith('QS.') for x in mods),'in QS')
    print('loaded',sorted(mods & (proofs|conditions)))
    for mod,names in sorted(found.items()):
        print('reached',mod,len(names),*sorted(names))
    if phase=='after':
        assert not mods & proofs, sorted(mods & proofs)
        assert conditions <= mods
    elif phase=='before':
        assert proofs<=mods
        # Diagnostic on the original environment. Report every name, even
        # an unexpected private auxiliary. The new Lake build is decisive.
        print('original extra raw constants',sorted(
            x for m in proofs for x in found[m] if not
            (x.startswith(prefix+'Correct') or x in {prefix+'Jet.'+k for k in 'QCMN'})))


def axioms(src, log):
    names=re.findall(r'^#print axioms (\S+)$',src.read_text(),re.M)
    t=' '.join(log.read_text().split())
    allowed={'propext','Quot.sound','Classical.choice'}
    assert len(set(names))==len(names)>0
    for n in names:
        expr=re.escape("'"+n+"'")+r' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)'
        m=re.search(expr,t)
        if not m: raise ValueError(f'no axiom report for {n} in {t[:500]}')
        axs=set((m[1] or '').replace(',',' ').split())
        if not axs<=allowed: raise ValueError(f'{n}: {axs-allowed}')
        print(n,*sorted(axs))
    print(len(names),'axiom reports checked')


if __name__=='__main__':
    if sys.argv[1]=='axioms':
        axioms(Path(sys.argv[2]),Path(sys.argv[3]))
    else:
        walk(Path(sys.argv[2]),sys.argv[1])
