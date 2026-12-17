import os,sys,tempfile
from pathlib import Path
import other
from cases import *
from meter import bench,probe,emit,sha
import json

def historic():
    patches=json.loads(Path(__file__).with_name('old.json').read_text())
    old={}
    for k,v in patches.items():
        a=q('HalfSplit'+k)
        assert sha(a)==v['orig']
        a=a.splitlines(True)
        for i,j,b in reversed(v['changes']):
            a[i:j]=b
        old[k]=''.join(a)
        assert sha(old[k])==v['out']
    return old

def compare(stage):
    old=historic()
    pre=prefix+'HalfSplit'
    if stage=='Minor':
        rs=['minorT_eq']
        end='MinorT'
        stop=['MinorL','Fold']
    elif stage=='Wind':
        rs=['windN_eq','windL_eq','maskN_eq','maskL_eq']
        end='WindL'
        stop=['Support','Fold']
    else:
        raise ValueError(stage)
    vs=[]
    for tag in ['coarse','fine']:
        parts={}
        def add(k):
            s=old[k] if tag=='coarse' and k in old else q('HalfSplit'+k)
            for dep in imports(s):
                assert dep.startswith(pre),dep
                if dep[len(pre):] not in stop and dep not in parts:
                    add(dep[len(pre):])
            parts[pre+k]=s
        add(end)
        # The saved "Src" definitions differ. Export the same closed equation
        # for each actual selected key in both versions, using the original
        # operation on the left and the literal saved polynomial on the right.
        wrappers=[]
        names=[]
        for eq in rs:
            n=eq[:-3]
            lhs={'minorT':'(mTab rawZ5).T','windN':'(wP 5 (fifth 2) bf).N',
                 'windL':'(wP 5 (fifth 2) bf).L'}[n] if n[0]!='m' or n=='minorT' else (
                 'summary 4294967296 ((wP 5 (fifth 2) bf).'+n[-1]+')')
            proof=eq
            if n.startswith('mask'):
                proof=f'((congrArg (summary 4294967296) wind{n[-1]}_eq).trans {eq})'
            checks=[m for body in parts.values() for m in re.findall(
                rf'theorem ({n}Row[0-9]+)_ok : test {n}Src (\([0-9],[0-9]\)) \1 = true', body)]
            assert len(checks)==(9 if n=='minorT' else 6 if n.startswith('mask') else 10)
            for row,ij in checks:
                names.append('bench'+row)
                wrappers.append(f"""theorem bench{row} : test ({lhs}) {ij} {row} = true :=
  Eq.trans (congrArg (fun a => test a {ij} {row}) ({proof}.trans {n}_patch.symm)) {row}_ok
""")
        code='\n'.join(wrappers)
        if tag=='coarse':
            expected=code
        else:
            assert code==expected
        parts[pre+end]+='\nnamespace '+half+'Split\nopen QS.Cert PressureInput Tables\n'+code+'\nend '+half+'Split\n'
        sp=rename(parts)
        vs.append((tag,sp,{list(sp)[-1]:[half+'Split.'+r for r in rs+names]}))
    return vs

def groups(group):
    if group in ("clip","cliplink"):
        import before
        return {"Bound":before.clipped(group=="cliplink")}
    if group=="stack":
        import pilot
        return {"row4":pilot.row4()}
    if group in ("profiles","weightlink"):
        import profiles
        return profiles.tests() if group=="profiles" else {"r31":profiles.weights("r31")}
    if group in ("before","beforelinks"):
        import before
        return {m:before.outputs(m,group=="beforelinks") for m in ("Half","Bound","Full")}
    if group in ("pilot","links","repilot","detpair","syntax"):
        import pilot
        if group=="syntax": return pilot.syntax()
        if group=="detpair": return {"lead":pilot.angular(True),"det":pilot.angular(False)}
        if group=="links": return pilot.links()
        return {"lead":pilot.angular(True),"det":pilot.angular(False),"row3":pilot.row3(),"row4":pilot.row4()}
    if group in ("longU","longV"):
        return {"retry":[next(v for v in endpoints() if v[0]==group[-1])]}
    if group=='coarse':
        return {x:compare(x) for x in ['Minor','Wind']}
    if group=="columns":
        return {x:other.dot(x)[::2][::-1] for x in other.dotall()}
    if group=="algebra":
        return {"high42":other.high42()[2::-2],"slow":other.rows(False)[::-1],
                "regular":other.rows(True)[::-1],"early":other.early()[::-1],**groups("raw")}
    if group=="raw":
        return {k:other.raw(k)[2::-2] for k in ("N13","L22","N31","N22","R43")}
    if group=="slices":
        ps=sorted(Path("QS/Proofs").glob("TransverseEndSlice*.lean"), key=lambda p: -p.stat().st_size)
        return {p.stem[18:]:other.slices(p.stem[18:])[::-1] for p in ps
                if p.read_text().count("theorem eq_terms")>1}
    if group=='small':
        return {'slow':other.rows(False)}
    raise ValueError(group)

def main():
    group=sys.argv[1]
    tests=groups(group)
    if '--deps' in sys.argv:
        print(' '.join(sorted(set(i for vs in tests.values() for v in vs for i in external(v[1])))))
        return
    j=int(os.getenv('X_THREADS','1'))
    limit=int(os.getenv('X_GUARD_GIB','0'))*1024*1024
    base=Path(tempfile.mkdtemp(prefix='x240-',dir='scratch'))
    emit('setup',group=group,threads=j,guard=limit,**probe())
    bad=[]
    for ix,(key,vs) in enumerate(tests.items()):
        ts=[1 if group in ("small","pilot","repilot","detpair","syntax","stack") else j]
        for idx,nt in enumerate(ts):
            order=vs
            if idx: order=order[::-1]
            for tag,specs,roots in order:
                if not bench(base,f'{key}-{tag}-{nt}-{idx}',specs,roots,nt,10800 if group.startswith("long") or group=="stack" else 6500 if group in ("before","pilot","repilot","detpair") else 2400,limit):
                    bad.append((key,tag,nt))
    emit('finish',incomplete=bad)
    if bad: sys.exit(3)
if __name__=='__main__':
    main()
