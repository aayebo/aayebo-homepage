"""Check file references in the assembled HTML without requesting remote URLs."""
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote,urljoin
from pathlib import Path

class Links(HTMLParser):
    def handle_starttag(self,tag,attrs):
        for key,value in attrs:
            if key not in ('href','src','poster','data-src') or not value or value.startswith(('#','//')):
                continue
            try:
                parts=urlsplit(value)
            except ValueError:
                continue
            if parts.scheme or not parts.path:
                continue
            name=urljoin(self.page,unquote(parts.path)).lstrip('/')
            path=self.root/name
            if self.root not in path.resolve().parents:
                continue
            if not (path.is_file() or (path/'index.html').is_file() or Path(str(path)+'.html').is_file()):
                self.missing.add((self.page,name))

def report(target):
    parser=Links()
    parser.root=target.parent.resolve()
    parser.missing=set()
    count=math=0
    for path in target.rglob('*.html'):
        parser.page='/'+path.relative_to(target.parent).as_posix()
        html=path.read_text(encoding='utf-8')
        count+=1
        math+=int('mathjax' in html.lower() or 'katex' in html.lower())
        parser.reset()
        parser.feed(html)
        parser.close()
    print(target.name,'HTML pages',count,'MathJax/KaTeX references on',math,
          'pages. Missing local references',len(parser.missing),flush=True)
    for page,name in sorted(parser.missing)[:6]:
        print('Check link',page,'->',name)
    return parser.missing

def recover(source,target):
    # Restore public lesson downloads omitted by the legacy source-file filter.
    from shutil import copyfile
    if target.name not in ('applied-precalculus','applied-calculus','applied-linear-algebra',
                           'applied-multivariate-calculus','applied-differential-equations','introduction-to-r-shiny'):
        return
    for item in source.rglob('*'):
        if not item.is_file() or item.suffix.lower() not in ('.r','.py','.ipynb','.txt','.sh'):
            continue
        rel=item.relative_to(source)
        if target.name=='applied-calculus' and rel.parts[0] in ('Batch A','Batch B'):
            rel=Path('code')/item.name
        if not {'code','downloads','notebooks'}.intersection(rel.parts[:-1]) or any(p.startswith('.') for p in rel.parts):
            continue
        dest=target/rel
        if not dest.exists():
            dest.parent.mkdir(exist_ok=True,parents=True)
            copyfile(item,dest)
