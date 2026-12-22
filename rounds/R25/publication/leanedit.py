"""Read the Lean comment stream in the public paths, and apply reviewed replacements to the archive."""
import json,sys,collections
from compare import *
TMP=WORK/'working'
TMP.mkdir(exist_ok=True)
CAT=TMP/'comments.json'
front={'Defs/'+f for f in 'Space Curves Equilibrium LeafAngles Filling Rotation Marking QuasisymmetricFilling'.split()}|{'Statements/Rigidity'}
def catalog():
    if not CAT.exists():
        out={}
        for f in sorted((ROOT/'QS').rglob('*.lean')):
            name=str(f.relative_to(ROOT/'QS').with_suffix(''))
            s=(SRC/f.relative_to(ROOT)).read_text()
            out[name]=[s[a:b] for a,b in comments(s)]
        CAT.write_text(json.dumps(out,ensure_ascii=False))
    return json.loads(CAT.read_text())

refs=re.compile(
    r"\b(?:[XM]\d{2,}|R2[1-5]|[QS][56]\b|NL[1-9][ab]?\b|S6\b)|(?:[0-9a-f]{7,10}\b|[0-9a-f]{20,})"
    r"|(?i:swarm|rounds/|knowledge|rules/|(?:\b|/)lean/|lean-pressure|qsPressure|/home/|/tmp/|@[\w.-]+\.|"
    r"\b(?:lanes?|graph|user|frozen|ORCH|review(?:s|er|ed|ing)?|audit(?:s|ed)?|referee|verdict|register|registration|"
    r"companion\w*|signed off|accepted|acceptance|handoff|cluster|worktree|git|commit\w*|revision|branch tip|worker|ported|port of|"
    r"backport|stage [0-9A-Z]|status|merg(?:e|ed)|ticket|pending|blocked|unproved|outstanding|unfinished|"
    r"placeholder|WIP|TODO|sorry|workaround|remaining gap|issue|pilot|bench(?:mark)?|budget|feedback|task|brief|"
    r"author|agent|team|codex|contract|scope note|copied|adapted|revis(?:ion|ed)|inherited from|"
    r"SHA-?256|hash(?:es)?|internal note|challenge|plan|deliverable|public result|provenance|dependency report|"
    r"private copy|downstream|upstream|check\.sh|QC|source of truth)\b"
    r"|(?:cert/|QS[./]Tests|\.tex\b|statement[s]?\.md\b|[.][.]/|https?://|[^/]\.txt\b|§))")
numbers=re.compile(r"(?<![\w₀-₉])(?:0[1-9]|[1-3][0-9]|4[012]|[1-4][0-9][π′'A-Z][a-z]?|B[1-6](?:\.[0-9][a-z]?)?|J[12]|A4)(?![\w₀-₉])")
def cname(key,i):
    return key+((':'+str(i)) if i else '')
def render(data,groups,pat=refs,also=None,alltext=False,skip=front):
    if isinstance(groups,str): groups=groups.split()
    for key,parts in data.items():
        name=key.split('/')[1]
        if key.split('/')[0] not in groups or key in skip: continue
        for i,s in enumerate(parts):
            if alltext or pat.search(s) or (also and also.search(s)):
                print(cname(name,i), ' '.join(s.split()))
def put_comments(data,groups,skip=front):
    count=changes=0
    for key,edits in data.items():
        if key.split('/')[0] not in groups or key in skip: continue
        path='QS/'+key+'.lean'
        s=(SRC/path).read_text()
        spans=list(comments(s))
        assert len(spans)==len(edits),key
        chunks=[]
        pos=0
        for (a,b),out in zip(spans,edits):
            if out==s[a:b]: continue
            changes+=1
            if not out:
                # A standalone comment can be dropped entirely. Preserve
                # surrounding indentation and never merge code tokens.
                start=s.rfind('\n',0,a)+1
                end=s.find('\n',b)
                if start>=pos and not s[start:a].strip() and end>=0 and not s[b:end].strip():
                    a,b=start,end+1
                    if a>=pos+2 and s[a-2:a]=='\n\n' and s[b:b+1]=='\n':
                        b+=1
                else: out=' '
            else:
                assert s[a:a+2]==out[:2],(key,s[a:b],out)
                if s[a:a+3] in ('/-!','/--'): assert out[:3]==s[a:a+3],key
                assert list(comments(out))==[(0,len(out))],(key,out)
            chunks.append(s[pos:a]);chunks.append(out)
            pos=b
        chunks.append(s[pos:])
        new=''.join(chunks)
        if new!=s:
            assert code(s)==code(new),key
            count+=1
        if new!=(ROOT/path).read_text(): (ROOT/path).write_text(new)
    print(f'{changes} comments changed in {count} modules.')

def extract(s):
    if s.startswith('--'): return s[2:].strip()
    return s[(3 if s[:3] in ('/-!','/--') else 2):-2].strip()
def pack(s,t):
    t=t.strip()
    if not t:return ''
    if s.startswith('--'):return '-- '+t
    prefix=s[:3] if s[:3] in ['/-!','/--'] else '/-'
    return prefix+' '+t+' -/'

class Batch:
    def __init__(self,data,group):
        self.data=data
        self.group=group
    def where(self,name):
        stem,_,idx=name.partition(':')
        return self.data[self.group+'/'+stem],int(idx or '0')
    def __call__(self,name,t):
        parts,i=self.where(name)
        parts[i]=pack(parts[i],t)
    def sub(self,name,old,new):
        parts,i=self.where(name)
        assert old in parts[i],(name,old,parts[i])
        parts[i]=parts[i].replace(old,new)
    def several(self,s):
        for rec in re.split(r'\n(?=@\w)',s.strip()):
            k,_,v=rec[1:].partition(' ')
            assert rec.startswith('@'), rec
            self(k,v)
if __name__=='__main__':
    data=catalog()
    render(data,sys.argv[1:],refs,numbers,alltext='--all' in sys.argv)
