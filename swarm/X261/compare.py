"""One-time migration comparison. Run from the repository root with swarm/sw run.

Only this comparison uses history. The production package has no Git dependency.
The historical files, inputs and writers are extracted together in scratch.
"""
from pathlib import Path
import hashlib
import os
import re
import subprocess
import sys
import tarfile
import tempfile

BASE = '995d776cca27f71eda89ec1181f1c5722d395856'
ROOT = Path.cwd()
GEN = ROOT/'lean-pressure/gen'
HERE = Path(__file__).resolve().parent
SCRATCH = HERE/'scratch'
FLAGS = ('ordinary QCMN signed ShiftQ,ShiftC,SQ,SC,SM first spin speed cancel pi outer '
         'tilt weakzero highN face minor slowproof lowspin excess fastgen fastprofile '
         'trial QC second tieproof interior mixedgen mixedproof cornerproof projects '
         'edgeraw force QCMN forceproof').split()

def check(title,*objs):
    print('CHECK',title,hashlib.sha256(repr(objs).encode()).hexdigest())

def end_digest():
    # Run both versions with the same observer on the slow equations.
    # This sees the formulas before they are printed as Lean syntax.
    import localfast as force
    import matched as bounded
    def observe(k,f,d,R,G,F,mult):
        check('slow'+k,f,d,R.rules,G,F,dict(mult))
    globals().update(slow_row=observe, jets_slow=lambda *a:None)
    slow(True)
    check('slices',bounded.ds,bounded.rs,bounded.vs,bounded.cs,bounded.ps,bounded.req,
          {k:sorted(v) for k,v in bounded.used.items()})
    force.emit=lambda *a:None
    check('force',force.sub,force.unit,force.calc(),
          [force.project(k) for k in 'QCMN'],force.differential())

def digest():
    # Compare full sparse polynomials in the same variable order, including
    # every unit cofactor and all required derivatives. Some contexts include
    # auxiliary variables, so check the variable names as well.
    from reduce import evaluate
    from correct import identities
    from fixed import env,ff,den
    from weighted import norm,transform
    a,disk,values,cof=evaluate()
    check('triangular',a.names,disk,values,cof)
    r,rows,rel=identities()
    active=['vR20','vR32','vR30','vR43','Q','Qd','Qdd','Qddd','C','Cd','M','Md','N']
    check('rows',r.names,[rows[x] for x in active],rel)
    check('pole',env,ff,den)
    check('signed',[transform(k,n) for n,k in enumerate('QCMN',2)])
    check('ordinary',[norm(k,i) for k,i in zip('QCCN',[2,2,1,1])])

def archive(tmp):
    tar=tmp/'baseline.tar'
    proofs='lean-pressure/QS/Proofs'
    files=subprocess.check_output(['git','ls-tree','-r','--name-only',BASE,proofs],text=True)
    subprocess.run(['git','archive','--format=tar','-o',tar,BASE,'qslib',
                    *[p for p in files.splitlines() if p.startswith(proofs+'/Transverse')],
                    *['swarm/X'+n for n in ('87','151','153','157','204','226','227')]],check=True)
    with tarfile.open(tar) as f:
        f.extractall(tmp,filter='data')

def run(tmp, paths, script, args=()):
    env=dict(os.environ,PYTHONPATH=os.pathsep.join(map(str,[*paths,tmp])),
             TRANSVERSE_OUT=str(tmp/'fragments'))
    return subprocess.check_output([sys.executable,'-B',script,*args],cwd=tmp,env=env,text=True)

def compact(s):
    return ''.join(s.split())

def compare(tmp):
    sys.path.insert(0,str(GEN))
    import transverse
    new=tmp/'fragments'
    new.mkdir()
    raw=transverse.generate(new)
    old=tmp/'lean-pressure/QS/Proofs'
    base={p.stem[10:]:p.read_text() for p in old.glob('Transverse*.lean')}
    # Re-run each archived writer in check mode. Relative paths refer to
    # the archive, including the two legacy readers of generated Lean files.
    u,v,w=[tmp/'swarm'/('X'+n) for n in ['204','157','153']]
    jobs=[(204,n,[v]) for n in 'gen reduce correct fixed face polar signjets weighted'.split()]
    jobs.extend((226,n,[w] if n in ('normal','quartic') else [v] if n in ('late','table') else [u,v])
                for n in 'head contact at_infinity early late table normal lifted quartic still'.split())
    jobs.append((227,'rows',[u,v]))
    written=set()
    for lane,n,paths in jobs:
        s=run(tmp,paths,tmp/f'swarm/X{lane}/{n}.py',[*(FLAGS if lane==227 else []),'--check'])
        for sha,name in re.findall(r'^([0-9a-f]{64}) (?:\S+/)?Transverse(\w+)\.lean',s,re.M):
            assert hashlib.sha256(base[name].encode()).hexdigest()==sha,name
            written.add(name)
        print('baseline',n,len(written),flush=True)
    assert len(written)==304
    def sums(paths,mode):
        ans=run(tmp,paths,HERE/'compare.py',[mode])
        return [s for s in ans.splitlines() if s.startswith('CHECK ')]
    for mode,left,right in [
            ('--digest',[u,v],[transverse.SOURCES]),
            ('--ends',[tmp/'swarm/X227',u,v],[transverse.SOURCES/'ends',transverse.SOURCES])]:
        a,b=sums(left,mode),sums(right,mode)
        assert len(a)==5 and a==b,(a,b)
        print(*a,sep='\n',flush=True)
    def body(s):
        return compact(s.split('@[expose] public section')[1])
    same={n for n in written & raw.keys() if body(base[n])==body(raw[n])}
    print('Identical bodies before grouping (whitespace and headers ignored)',len(same))
    # The only change within a slice is that simp no longer has to unfold
    # the auxiliary names used to split a single disk coefficient.
    for n in written:
        if n.startswith('EndSlice'):
            key=n.removeprefix('EndSlice')
            oldBody=re.sub(r'Jet\.'+key+r'_\d+,','',body(base[n]))
            assert oldBody==body(raw[n]),n
    for prefix in ('EndMeeting','EndTie','EndMix','EndSecond','EndSeries','EndFast','EndSlowParts'):
        required={n for n in written if n.startswith(prefix)}
        assert required and required<=same,(prefix,required-same)
    assert {'AlgJacobian','AlgNormal','AlgQuartic','AlgBook','AlgEliminate','AlgTableJets','AlgLaws',
            'AlgMap','AlgEdges','EndForceFinal','EndHighN','EndCornerAlg','EndThirdAlg'}<=same
    # Every old coefficient in the Moments structure and the solved Values.
    before,values=base['AlgMoments'].split('namespace Values')
    after,values2=raw['AlgCoefficients'].split('namespace Values')
    assert compact(values)==compact(values2)
    pairs=re.findall(r'^  (\w+) :\n    (.*?) = 0$',before,re.M|re.S)
    assert len(pairs)==20
    for name,value in pairs:
        assert compact(f'def moment{name} (w : Frame F) (c : Profile) : F := '+value) in compact(after)
    print('All 20 fast-point coefficients, their solved values and final residuals match')
    # The free homogeneous components and the conditional top proofs are
    # shared by the remaining tests. Check all signs and grouped expressions.
    for n in ['Q','C','M','N','R','SQ','SC','SM','ShiftQ','ShiftC']:
        a=base['EndLayers'+n]
        b=raw['EndParts'+n]
        marker='def layer'+n+' ('
        assert body(a.split(marker)[0].split('private theorem reduceSM0')[0].rsplit(
            'set_option maxHeartbeats 2000000 in -- one group',1)[0])==body(b.split(marker)[0]),n
    # Allow regrouping, retaining all guards on the projections and losses.
    # Use the fragment name too where several namespaces share the same name.
    def signatures(d,prefix):
        return {(n.replace('EndParts','EndLayers') if prefix!='Inv' else '',name):compact(sig)
                for n,s in d.items() if n.startswith(prefix)
                for name,sig in re.findall(r'^theorem (\S+)(.*?)(?: := by| := fun| :=\n)',s,re.M|re.S)}
    original={n:base[n] for n in written}
    for prefix in ('Inv','Alg'):
        a,b=signatures(original,prefix),signatures(raw,prefix)
        common=a.keys() & b.keys()
        diff={key for key in common if a[key]!=b[key]}
        if prefix=='Inv':
            assert diff=={('',n) for n in ('AtPole.hom_M','AtPole.p5','AtPole.t5')},diff
            for key in diff:
                # The expressions inlined here were compared in the pole digest.
                if key[1]=='AtPole.hom_M':
                    assert b[key].startswith('(h:AtPolezEAB):') and b[key].endswith('=E^6*z.M')
                else:
                    assert a[key].split('=')[0]==b[key].split('=')[0]
        else:
            assert diff=={('AlgTableRows','row'+n) for n in ('Ric','Q','C','M','N')}|{('AlgRows','headM')},diff
            key=('AlgRows','headM')
            assert re.sub('[()]','',a[key])==re.sub('[()]','',b[key])
            # Inline the new moment definitions to compare the original conclusions.
            for name in ('Ric','Q','C','M','N'):
                key=('AlgTableRows','row'+name)
                text=b[key]
                for m,f in pairs:
                    text=text.replace('moment'+m+'wc',compact(f))
                assert text==a[key],key
        print(prefix,'matched public signatures including regrouped rows',len(common))
    a,b=signatures(original,'End'),signatures(raw,'End')
    common=a.keys() & b.keys()
    diff=[k for k in common if a[k]!=b[k]]
    assert not diff,diff
    for file,name in a.keys()-common:
        assert file.startswith('EndForce') and re.fullmatch(r'w(forceLow|tail)[A-Za-z]+\d+',name),name
        assert (file,re.sub(r'\d+$','',name)) in b,name
    print('Bounds consolidated into whole tails',len(a.keys()-common))
    print('Common public end signatures',len(common))
    transverse.applications(raw)
    for name,src in transverse.render(raw):
        assert (transverse.QS/name).read_text()==src,name
    print('All published outputs match the scratch generation.')

if __name__=='__main__':
    assert __debug__
    if '--ends' in sys.argv:
        # rows.py's helpers import their parameters from __main__.
        script=Path(os.environ['PYTHONPATH'].split(os.pathsep)[0])/'rows.py'
        exec(compile(script.read_text(),str(script),'exec'))
        end_digest()
    elif '--digest' in sys.argv:
        digest()
    else:
        SCRATCH.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=SCRATCH) as path:
            tmp=Path(path)
            archive(tmp)
            compare(tmp)
