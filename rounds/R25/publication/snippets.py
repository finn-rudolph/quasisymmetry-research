"""Read the sentences containing references. Include complete short comments."""
from prose import *
data=catalog()
lst=entries(data)
lo=int(sys.argv[1])
hi=int(sys.argv[2])
if 'edited' in sys.argv:edit(data,lst,True)
pat=refs
if len(sys.argv)>3 and sys.argv[3]!='edited':pat=re.compile(sys.argv[3])
for n in range(lo,hi+1):
    key,i=lst[n]
    c=data[key][i]
    if not pat.search(c) and hi>2860:continue
    s=' '.join(c.split())
    if len(c)>450:
        spans=re.split(r'(?<=[.!?]) (?=[^\W_]|[(*`"])| (?=\* `)',s)
        passages=[x for x in spans if pat.search(x) or re.search(r'(?<!\w)(0[1-9]|[1-4]\d[π′ECKHF]?)(?!\w)',x)]
        if passages: s=' […] '.join(passages)
    print(n,cname(key.split('/')[1],i),s)
