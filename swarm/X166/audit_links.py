"""Check Markdown evidence links, JSON syntax and the lane's source size limit."""
from __future__ import annotations
import ast
import json
from pathlib import Path
import re
import sys
import traceback
import urllib.parse
from functools import lru_cache

HERE=Path(__file__).resolve().parent


@lru_cache(maxsize=None)
def ids(path):
    names=[]
    for line in path.read_text().splitlines():
        m=re.match(r"^#+\s+(.*)",line)
        if m:
            heading=re.sub(r"\[([^\]]+)\]\([^)]*\)",r"\1",m[1])
            heading=re.sub(r"[^\w\s-]","",heading.lower()).replace(" ","-")
            names.append(heading)
    return set(names)


def main():
    issues=0
    count=0
    sizes=[]
    docs=list(HERE.glob("*.md"))
    for f in docs:
        for line,s in enumerate(f.read_text().splitlines(),1):
            # Avoid a TeX bracket followed by evaluation of a function, e.g. in area.md.
            for match in re.finditer(r"(?<!\\big)\]\(([^()\s]+)\)",s):
                url=urllib.parse.urlsplit(match[1])
                if url.scheme:
                    continue
                path=f if not url.path else (HERE/urllib.parse.unquote(url.path)).resolve()
                count+=1
                anchor=urllib.parse.unquote(url.fragment)
                if not path.is_file():
                    print("missing file",f.name,line,match[1])
                    issues+=1
                elif anchor and not re.fullmatch(r"L\d+(?:-L?\d+)?",anchor) and anchor not in ids(path):
                    print("check anchor",f.name,line,match[1])
                    issues+=1
    for f in HERE.iterdir():
        if not f.is_file():
            continue
        n=f.stat().st_size
        sizes.append((n,f.name))
        if n>2_000_000:
            print("size limit",f.name,n)
            issues+=1
        if f.suffix==".json":
            json.loads(f.read_text())
        if f.suffix==".py":
            ast.parse(f.read_text())
    print("documents",len(docs),"local links",count,"largest",max(sizes),"issues",issues)
    if issues:
        raise ValueError("Check the reported links or file sizes")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
