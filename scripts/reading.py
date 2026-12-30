"""Produce a navigable HTML reading edition if native Quarto cannot finish."""
import os, re, shutil, subprocess
from pathlib import Path
from html import escape
from urllib.parse import quote

def reading(project, config, binary, env):
    pandoc=shutil.which('pandoc')
    bundled=list((Path(binary).parent/'tools').glob('*/pandoc')) if binary else []
    if bundled:
        pandoc=str(bundled[0])
    if not pandoc:
        return None
    body=config.partition('\nbook:')[2].split('\nformat:')[0]
    paths=re.findall(r'''(?m)^\s*-\s+(?:file:\s*)?["']?([\w./ -]+\.qmd)["']?\s*(?:#.*)?$''',body)
    pages=list(dict.fromkeys(['index.qmd']+paths))
    if len(pages)<2 or any('..' in Path(x).parts or Path(x).is_absolute() or not (project/x).is_file() for x in pages):
        return None
    out=project/'_reading'
    if out.exists():
        return None
    out.mkdir()
    for folder in ['images','figures','assets','downloads','labs','practice','data','interactive','apps/browser','notebooks','code']:
        src=project/folder
        if src.is_dir():
            shutil.copytree(src,out/folder,ignore=shutil.ignore_patterns('.*','node_modules','*.key','*.pem','*.env'))
    for p in project.glob('cover.*'):
        if p.suffix in ('.svg','.png','.jpg'):
            shutil.copyfile(p,out/p.name)
    names=[]
    for name in pages:
        match=re.search(r'(?m)^#\s+(.+?)(?:\s+\{.*\})?$',(project/name).read_text())
        names.append(escape(match[1] if match else Path(name).stem))
    css="""body{font:18px/1.65 system-ui;color:#19354c;margin:2rem auto;padding:0 5%;max-width:54rem}
    a{color:#125c85} img,svg,iframe{max-width:100%} pre,table{overflow:auto;display:block}
    pre{background:#eff4f8;padding:1rem}nav{display:flex;gap:1rem;justify-content:space-between}
    h1,h2,h3{line-height:1.2}details,nav{padding:.7rem 0;border-bottom:1px solid #ccc}"""
    for i,name in enumerate(pages):
        source=project/name
        dest=(out/name).with_suffix('.html')
        dest.parent.mkdir(exist_ok=True,parents=True)
        def link(j):
            url=quote(os.path.relpath((out/pages[j]).with_suffix('.html'),dest.parent))
            return f'<a href="{url}">{names[j]}</a>'
        nav='<nav>'+('← '+link(i-1) if i else '')+link(0)+(link(i+1)+' →' if i+1<len(pages) else '')+'</nav>'
        toc='<details'+(' open' if i==0 else '')+'><summary>Contents</summary><ol>'+''.join('<li>'+link(j)+'</li>' for j in range(len(pages)))+'</ol></details>'
        args=[pandoc,'-f','markdown','-t','html5','--mathml','--wrap=none']
        if (project/'references.bib').exists():
            args+=['--citeproc','--bibliography=references.bib']
        result=subprocess.run(args,input=source.read_text(),text=True,capture_output=True,env=env,cwd=project)
        if result.returncode:
            print('Reading edition failed',name)
            return None
        def rewrite(m):
            target=(source.parent/m[1]).resolve()
            if target.is_relative_to(project) and target.relative_to(project).as_posix() in pages:
                return 'href="'+m[1][:-4]+'.html'
            return m[0]
        html=re.sub(r'href="([^":#?]+\.qmd)(?=["#?])',rewrite,result.stdout)
        dest.write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+names[i]+'</title><style>'+css+'</style><body>'+nav+toc+'<small>Reading edition · Run code examples locally</small><main>'+html+'</main>'+nav+'</body></html>')
    print('Reading edition ready',len(pages),'pages',flush=True)
    return out
