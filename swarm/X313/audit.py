"""Check repository-relative Markdown links and table widths in the report."""
from pathlib import Path
import re
import sys
import traceback


def slug(header):
    return re.sub(r'[^\w -]','',header.lower().strip()).replace(' ','-')


def main():
    directory=Path(__file__).resolve().parent
    links=0
    files=set()
    errors=[]
    for src in sorted(directory.rglob('*.md')):
        if src.name in ('NOTES.md','INBOX.md','BRIEF.md','BRIEF_NOTES.md'):
            continue
        width=None
        for n,line in enumerate(src.read_text().splitlines(),1):
            if line.startswith('|'):
                if width is None:
                    width=line.count('|')
                if width!=line.count('|'):
                    errors.append((src.name,n,'table width',width,line.count('|')))
            else:
                width=None
            for match in re.finditer(r'\]\(([^)]+)\)',line):
                s=match[1]
                name,_,ref=s.partition('#')
                dst=(src.parent/name).resolve() if name else src
                if not dst.is_file():
                    errors.append((src.name,n,'no file',s))
                    continue
                links+=1
                files.add(dst)
                if ref:
                    lines=dst.read_text().splitlines()
                    if re.fullmatch('L[0-9]+',ref):
                        if not 0<int(ref[1:])<=len(lines):
                            errors.append((src.name,n,'bad line',s))
                    elif ref not in [slug(t.lstrip('#')) for t in lines if t.startswith('#')]:
                        errors.append((src.name,n,'check anchor',s))
    print('Local links',links,'distinct files',len(files))
    if errors:
        for error in errors:
            print(*error)
        raise ValueError(f'{len(errors)} problems')
    print('PASS. Local file targets, line ranges, heading slugs and table widths.')


if __name__=='__main__':
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
