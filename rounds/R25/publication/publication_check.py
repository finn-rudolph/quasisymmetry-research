"""Check the publishable file set using read-only Git commands."""
from public_text import *
from hashlib import sha256
import stat

def git(*args):
    return subprocess.check_output(['git','--no-optional-locks','-C',str(ROOT),*args])
def names(*args):
    return {f.decode() for f in git('ls-files','-z',*args).split(b'\0') if f}

def main():
    assert not (ROOT/'.lake').exists() and not (ROOT/'.lake').is_symlink()
    assert not (ROOT/'scratch').exists()
    paths={str(p.relative_to(ROOT)) for p in files()}
    staged=names('--cached')
    others=names('--others','--exclude-standard')
    ignored=names('--others','--ignored','--exclude-standard')
    assert staged|others==paths and not ignored,(paths-(staged|others),staged-paths,others-paths,ignored)
    print(git('status','--short','--branch','--untracked-files=normal').decode().strip())
    print(f'PASS: {len(paths):,} files. {len(others):,} untracked, {len(staged):,} indexed, {len(ignored):,} ignored. No .lake, scratch output or symlinks.')
    rootfiles=set(BASE)|{'LICENSE','README.md','PROOF.md','QS.lean'}
    assert {p for p in paths if '/' not in p}==rootfiles
    size=0
    digest=sha256()
    ext=collections.Counter()
    for path in sorted(paths):
        file=ROOT/path
        assert file.is_file() and not file.is_symlink() and file.resolve()==file
        assert (file.stat().st_mode & 0o111)==0,path
        data=file.read_bytes()
        assert 'lean-pressure' not in path.lower() and b'lean-pressure' not in data.lower(),path
        if path.startswith('QS/'):assert file.suffix=='.lean',path
        if path.startswith('statements/'):assert file.suffix=='.md',path
        if path.startswith('gen/'):assert file.suffix in {'.py','.md','.json'},path
        for bit in ('\x00','\r'):assert bit.encode() not in data,path
        ext[file.suffix]+=1
        size+=len(data)
        digest.update(path.encode()+b'\0'+sha256(data).digest())
    print('PASS: no occurrence of lean-pressure in any deliverable filename or file, case insensitive.')
    print('By extension:',dict(sorted(ext.items())))
    assert ext['.lean']==4607 and ext['.md']==75 and ext['.py']==63
    assert len(others|staged)==4751
    print('Total bytes:',size)
    print('SHA-256 of sorted concatenation of UTF-8 path + NUL + file SHA-256 bytes:',digest.hexdigest())
    print('Largest file:',max((ROOT/p).stat().st_size for p in paths),'bytes.')
    print('PASS: all files in the release inventory are present in Git output with normal ignore rules.')

if __name__=='__main__':main()
