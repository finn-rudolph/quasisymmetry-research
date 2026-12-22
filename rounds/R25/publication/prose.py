"""Apply per-comment edits to library and proof files from the original archive.

Each row in prose.edits refers to a comment in the sorted inventory below.
'=text' replaces the body, '=' drops it, 'before=>after' changes one fragment
(with whitespace allowed to span lines). Unmentioned entries are unchanged.
"""
from leanedit import *
import textwrap,hashlib
EDIT=WORK/'prose.edits'
def entries(data):
    cache=TMP/'prose-index.json'
    if cache.exists(): return json.loads(cache.read_text())
    main=[]
    extra=[]
    for key,parts in data.items():
        group,name=key.split('/')
        if group not in ('Lib','Proofs'):continue
        for i,s in enumerate(parts):
            (main if refs.search(s) or numbers.search(s) else extra).append((key,i))
    lst=[(None,None)]+main+extra
    cache.write_text(json.dumps(lst))
    return lst

def index(data,lst):
    named='\n'.join(f'{key}:{i}' for key,i in lst[1:])
    return hashlib.sha256(named.encode()).hexdigest()

def replace(s,before,after):
    if before in s:
        if s.count(before)!=1: raise ValueError(f'not unique: {before}')
        return s.replace(before,after)
    pat=r'\s+'.join(re.escape(w) for w in re.split(r'\s+',before))
    t,n=re.subn(pat,lambda m:after,s)
    if n!=1: raise ValueError(f'{n} matches for {before!r} in {s!r}')
    return t

def wrap(s,width):
    # Retain short lines, lists, formulas and code blocks.
    out=[]
    verb=False
    for line in s.strip().split('\n'):
        if line.strip().startswith(('```','~~~')):verb=not verb
        if verb or len(line)<=width or line.lstrip().startswith(('#','|')) or line.startswith('    '):
            out.append(line.rstrip());continue
        space=re.match(r'(?:\s*(?:\d+[.]|[*-])\s+|\s*)',line).group()
        subs=' '*len(space)
        code=re.findall(r'`[^`\n]*`',line)
        for word in code:line=line.replace(word,word.replace(' ','\u00a0'))
        out.extend(v.replace('\u00a0',' ') for v in textwrap.wrap(line,width=width,
                 subsequent_indent=subs,break_long_words=False,break_on_hyphens=False))
    return '\n'.join(out)

def reflow(t):
    """Reflow changed prose paragraphs, keeping tables, headings, lists
    and mathematical displays distinct. Only move whitespace."""
    if not t.startswith('/-') or '\n' not in t:return t
    lines=extract(t).splitlines()
    out=[];para=[]
    bullet=re.compile(r'^(?:\s*(?:\d+[.)]|[*+-])\s+)')
    border=re.compile(r'^(?:\s*(?:[#|]|[→⇒=≤≥≈]|[•·] )|    )')
    def flush():
        if not para:return
        if not any(len(s)<61 for s in para[:-1]):
            out.extend(para)
        else:
            p=para[0]+' '+(' '.join(s.strip() for s in para[1:]))
            out.extend(wrap(p,94).splitlines())
        para.clear()
    for line in lines:
        if not line.strip() or border.match(line):
            flush()
            out.append(line)
            continue
        if bullet.match(line):flush()
        if para and not bullet.match(para[0]) and (line.startswith('  ') or
                  (para[-1].endswith(':') and line.startswith('`'))):
            flush()
        para.append(line)
    flush()
    s='\n'.join(out)
    result='/-!\n'+s+'\n-/' if t.startswith('/-!\n') else pack(t,s)
    assert extract(result).split()==extract(t).split()
    return result

def edit(data,lst,quiet=False):
    changed=set()
    if not EDIT.exists():return changed
    for line in EDIT.read_text().splitlines():
        if line.startswith('#') or not line: continue
        num,op=line.split(' ',1)
        if num=='inventory':
            assert op==index(data,lst)
            continue
        for n in num.split(','):
            n=int(n)
            key,i=lst[n]
            parts=data[key]
            old=parts[i]
            assert old,n
            s=extract(old)
            if op.startswith('='): s=op[1:].replace(r'\n','\n')
            else:
                for piece in op.split(' || '):
                    b,sep,a=piece.partition('=>')
                    assert sep and b,(n,line)
                    try:
                        if b.startswith('!'):
                            s,count=re.subn(b[1:],a,s)
                            if not count:raise ValueError(f'no match for {b}')
                        else:s=replace(s,b,a.replace(r'\n','\n'))
                    except ValueError:
                        print('Problem',key,i,line)
                        raise
            if not old.startswith('--'):s=wrap(s,97)
            if old.startswith('/-!\n') and s and '\n' in s:
                parts[i]='/-!\n'+s+'\n-/'
            else:
                parts[i]=pack(old,s)
            assert parts[i]!=old,(key,i,line)
            changed.add(n)
    for n in changed:
        key,i=lst[n]
        data[key][i]=reflow(data[key][i])
    if not quiet: print(f'{len(changed)} edits in {len(set(lst[n][0] for n in changed))} files.')
    return changed

def show(data,lst,n,full=False):
    key,i=lst[n]
    s=data[key][i]
    if not full:s=' '.join(s.split())
    print(n,cname(key[4:] if key.startswith('Lib/') else key[7:],i),s)
def main():
    data=catalog()
    lst=entries(data)
    args=sys.argv[1:]
    if args[0]=='index':
        print('inventory',index(data,lst))
        print(len(lst)-1,sum(1 for k,i in lst[1:] if refs.search(data[k][i]) or numbers.search(data[k][i])))
        return
    changed=edit(data,lst,True) if args[0]!='view' else set()
    if args[0]=='apply':
        from transverse import outputs
        outputs(data)
        put_comments(data,{'Lib','Proofs'})
    elif args[0]=='check':
        print(len(changed),'edited,',len(set(lst[n][0] for n in changed)),'files')
    elif args[0]=='remaining':
        for n,(k,i) in enumerate(lst[1:],1):
            if refs.search(data[k][i]):show(data,lst,n)
    elif args[0]=='find':
        pat=re.compile(args[1])
        for n,(k,i) in enumerate(lst[1:],1):
            if pat.search(data[k][i]):show(data,lst,n)
    else:
        start=int(args[1]) if len(args)>1 else 1
        end=int(args[2]) if len(args)>2 else len(lst)-1
        for n in range(start,end+1):
            if args[0]=='edited' and n not in changed:continue
            show(data,lst,n,'--full' in args)
if __name__=='__main__':main()
