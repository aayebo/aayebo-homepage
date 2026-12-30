"""Assemble static books in a disposable Cloudflare build directory."""
import json, os, pathlib, re, shutil, subprocess, tempfile
from render import discover,local_math
from check_assets import report, recover
from html.parser import HTMLParser
ROOT = pathlib.Path(__file__).resolve().parents[1]
PUBLIC = ROOT / 'public'
OUT = ROOT / 'dist'
TOKEN = os.environ.get('BOOKS_TOKEN') or os.environ.get('BOOK_TOKEN')
if not TOKEN: raise SystemExit('Set BOOK_TOKEN in the Cloudflare build environment')
books = json.loads((PUBLIC/'books.json').read_text())
slugs = set()
for b in books:
    s,r=b['slug'],b['repository']
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*',s) or s in slugs or not re.fullmatch(r'[A-Za-z0-9_-][A-Za-z0-9_.-]*',r): raise ValueError('Invalid catalog entry')
    slugs.add(s)
if OUT.exists(): shutil.rmtree(OUT)
shutil.copytree(PUBLIC, OUT, ignore=lambda p,n: list(slugs.intersection(n)) if pathlib.Path(p)==PUBLIC else [])
class Rewrite(HTMLParser):
    def __init__(self,slug,source): super().__init__(convert_charrefs=False); self.slug=slug; self.source=source; self.edits=[]; self.offsets=[0]+[m.end() for m in re.finditer('\n',source)]
    def handle_starttag(self,tag,attrs):
        raw=self.get_starttag_text(); line,col=self.getpos(); start=self.offsets[line-1]+col
        def fix(m):
            val=m.group(3)
            if val.startswith('//') or val.startswith('/'+self.slug+'/'): return m.group(0)
            return m.group(1)+m.group(2)+'/'+self.slug+val+m.group(2)
        new=re.sub(r'''(?i)(\b(?:href|src|poster|data-src|action)\s*=\s*)(["'])(/[^"']*)\2''',fix,raw)
        if new!=raw:self.edits.append((start,start+len(raw),new))
    handle_startendtag=handle_starttag
    def result(self):
        s=self.source
        for a,b,v in reversed(self.edits):s=s[:a]+v+s[b:]
        return s
for b in books:
    slug,repo=b['slug'],b['repository']; b.pop('local',None)
    with tempfile.TemporaryDirectory() as td:
        tmp=pathlib.Path(td); dest=tmp/'repo'; ask=tmp/'askpass'
        ask.write_text('#!/bin/sh\ncase "$1" in *Username*) echo x-access-token;; *) printf "%s\\n" "$BOOKS_TOKEN";; esac\n'); ask.chmod(0o700)
        env=dict(os.environ,BOOKS_TOKEN=TOKEN,GIT_ASKPASS=str(ask),GIT_TERMINAL_PROMPT='0')
        result=subprocess.run(['git','-c','credential.helper=','-c','http.extraHeader=','clone','--depth','1','https://github.com/aayebo/'+repo+'.git',str(dest)],env=env)
        if result.returncode: raise SystemExit('Cannot clone '+repo+'; retaining previous Cloudflare deployment')
        folders=[b['output_dir']] if b.get('output_dir') else ['_book','_site','docs','public','dist','site','book','html','.']
        source=next((p for x in folders if (p:=(dest/x).resolve()).is_relative_to(dest.resolve()) and (p/'index.html').is_file()),None)
        if source is None and not b.get('output_dir'):
            source=discover(dest,b)
        if source is None:
            b['status']='published' if b.get('origin') else 'unavailable'
            print(repo,'using existing deployment' if b.get('origin') else 'publication unavailable',flush=True)
            continue
        if any(p.is_symlink() for p in source.rglob('*')): raise SystemExit('Symlink in '+repo)
        target=OUT/slug
        shutil.copytree(source,target,ignore=shutil.ignore_patterns(*([] if repo=='introduction-to-latex' else ['*.tex']),'.git','.github','.env*','*.pem','*.key','node_modules','__pycache__','.*','*.qmd','*.Rmd','*.ipynb','*.py','*.R','*.yml','*.yaml','*.toml','_routes.json','_redirects','_headers','_worker.js'))
        for p in target.rglob('*'):
            if p.is_file() and p.stat().st_size>25*1024*1024: raise SystemExit('Cloudflare file limit: '+str(p.relative_to(OUT)))
            if p.is_file() and p.suffix.lower() in ('.html','.htm'):
                text=p.read_text(encoding='utf-8'); parser=Rewrite(slug,text); parser.feed(text); p.write_text(local_math(parser.result(),OUT),encoding='utf-8')
            elif p.is_file() and p.suffix.lower()=='.css':
                text=p.read_text(encoding='utf-8'); p.write_text(re.sub(r'''(url\(\s*["']?)/(?!/|'''+re.escape(slug)+r'''/)([^)]+)''',r'\1/'+slug+r'/\2',text),encoding='utf-8')
        recover(source,target)
        report(target)
        b.update(local=True,status='published'); print('Collected',repo,flush=True)
# Keep source catalog unchanged and avoid exposing repository configuration in generated catalog.
(OUT/'books.json').write_text(json.dumps([{k:v for k,v in b.items() if k not in ('repository','output_dir','render_static')} for b in books],indent=2)+'\n')
(OUT/'404.html').write_text('<!doctype html><title>Not found</title><h1>Page not found</h1><a href="/">Return to library</a>')
