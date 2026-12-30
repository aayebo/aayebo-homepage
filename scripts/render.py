"""Build trusted Quarto books without evaluating chapter code."""
from reading import reading
import hashlib
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from functools import lru_cache

TOOLS = tempfile.TemporaryDirectory()
BASE = Path(TOOLS.name)
SHA = '262505e3d26459c64e66efefd4b9240eb755ea20dd6fe876d6aa64c7a7b13d27'
URL = 'https://github.com/quarto-dev/quarto-cli/releases/download/v1.7.32/quarto-1.7.32-linux-amd64.tar.gz'

@lru_cache(None)
def quarto():
    binary = shutil.which('quarto')
    if binary:
        return binary
    archive = BASE/'quarto.tgz'
    try:
        subprocess.run(['curl','-fsSL','--retry','2','--max-time','150',URL,'-o',archive],check=True)
        digest = hashlib.sha256()
        with archive.open('rb') as stream:
            for block in iter(lambda:stream.read(1048576),b''):
                digest.update(block)
        if digest.hexdigest()!=SHA:
            raise ValueError('Quarto archive checksum mismatch')
        subprocess.run(['tar','xzf',archive,'-C',BASE,'--strip-components=1'],check=True)
        return str(BASE/'bin/quarto')
    except (OSError,ValueError,subprocess.SubprocessError) as error:
        print('Quarto unavailable',error,flush=True)
        return None

def discover(root,book):
    repo = book['repository']
    configs = []
    outputs = []
    for folder,dirs,files in os.walk(root):
        dirs[:] = [d for d in dirs if not d.startswith('.') and d not in
                   ('node_modules','vendor','_extensions','site_libs','examples','tests')]
        path = Path(folder)
        if 'index.html' in files and path.name in ('_book','_site'):
            outputs.append(path)
        for name in ('_quarto.yml','_quarto.yaml'):
            if name in files and (path/'index.qmd').is_file():
                config = (path/name).read_text()
                if re.search(r'(?m)^\s*type:\s*["\x27]?book\b',config):
                    configs.append((path,config))
    if len(outputs)==1 and not book.get('output_dir'):
        return outputs[0]
    if len(configs)!=1:
        print(repo,'candidate books',len(configs),'nested outputs',len(outputs),flush=True)
        return None
    project,config = configs[0]
    static_books = {'introduction-to-r','introduction-to-tidyverse',
                    'transitioning-from-excel-to-r','r-package-development'}
    if any(x.is_symlink() for x in project.rglob('*')):
        print(repo,'symlinks require review')
        return None
    if repo in static_books or book.get('render_static'):
        # Convert executable examples into ordinary, highlighted source listings
        # in the disposable clone. Quarto otherwise probes for R even with --no-execute.
        for item in project.rglob('*.qmd'):
            if item.is_symlink() or any(x.startswith('.') for x in item.relative_to(project).parts):
                continue
            text=item.read_text(encoding='utf-8')
            static=re.sub(r'(?im)^([ \t]*`{3,})\{(r|python|julia|sql|bash)(?:[ ,][^}\n]*)?\}[ \t]*$',r'\1\2',text)
            static=re.sub(r'(?i)`\{r\}\s+([^`\n]+)`',r'`\1`',static)
            if static!=text:
                item.write_text(static,encoding='utf-8')
        book=dict(book,render_static=True)
    if not re.search(r'(?m)^execute:\s*\n[ \t]+enabled:\s*false\b',config) and not book.get('render_static'):
        print(repo,'execution requirements unknown. Review before setting render_static.',flush=True)
        return None
    if re.search(r'(?m)^\s*(pre-render|post-render|filters):',config):
        print(repo,'custom build steps require review')
        return None
    if repo=='introduction-to-r-shiny':
        # This gallery example is explicitly non-executing. Present it as R code.
        gallery=project/'gallery.qmd'
        if gallery.is_file():
            gallery.write_text(re.sub(r'(?m)^```\{r\}\s*\n#\| eval: false\s*\n', '```r\n', gallery.read_text()))
            if not (project/'browser-apps').exists():
                text=gallery.read_text()
                text=re.sub(r'Selected applications can be launched.*?(?=\| Application \| Description)', 'Download each application and follow the local R instructions below.\\n\\n',text,flags=re.S)
                gallery.write_text(re.sub(r'\[Launch App\]\(browser-apps/[^)]+\)','Local only',text))
    binary = quarto()
    out = project/'_library_html'
    if out.exists():
        return None
    env = {k:os.environ[k] for k in ('PATH','LANG','LC_ALL','TZ') if k in os.environ}
    env.update(HOME=str(BASE),CI='true')
    def fallback():
        if repo not in static_books or book.get('origin'):
            return None
        try:
            return reading(project,config,binary,env)
        except (OSError,ValueError,subprocess.SubprocessError) as error:
            print(repo,'reading edition unavailable',error)
            return None
    if not binary:
        return fallback()
    print('Rendering',repo,flush=True)
    try:
        subprocess.run([binary,'render','.','--to','html','--no-execute','--output-dir',out.name],
                       cwd=project,env=env,check=True,timeout=135 if repo in static_books else 300)
    except (OSError,subprocess.SubprocessError) as error:
        print(repo,'render failed',error,flush=True)
        return fallback()
    required = ['index.html']
    if repo=='introduction-to-latex':
        required += ['resources/print-edition.pdf','assets/learning.js','resources/overleaf-project.zip']
        required += [p.stem+'.html' for p in project.glob('*.qmd')]
    missing = [name for name in required if not (out/name).is_file()]
    if missing:
        print(repo,'missing required output',missing[:5])
        return fallback()
    return out

@lru_cache(None)
def mathjax(out):
    archive=BASE/'mathjax.tgz'
    target=out/'library-mathjax'
    try:
        subprocess.run(['curl','-fsSL','--retry','2','--max-time','60',
                        'https://registry.npmjs.org/mathjax/-/mathjax-3.2.2.tgz',
                        '-o',archive],check=True)
        if hashlib.sha256(archive.read_bytes()).hexdigest()!='1b9c0a1c44df864e915690558e72adb9cc5203360daefd385084ced3b6c64c09':
            raise ValueError('MathJax checksum mismatch')
        target.mkdir(exist_ok=True)
        subprocess.run(['tar','xzf',archive,'-C',target,'--strip-components=1','package/es5','package/LICENSE'],check=True)
        return True
    except (OSError,ValueError,subprocess.SubprocessError) as error:
        print('Keeping original MathJax CDN links',error)
        return False

def local_math(html,out):
    # Preserve the native MathML layout inside a horizontally scrollable wrapper.
    if '<math display="block"' in html:
        html=re.sub(r'(<math display="block".*?</math>)',
                    r'<span style="display:block;overflow-x:auto;max-width:100%;padding:.4rem 0">\1</span>',html,flags=re.S)
        html=html.replace('<math display="block"', '<math display="block" style="display:block math!important;min-width:max-content;overflow:visible"')
    pattern=r'(\bsrc=["\x27])https://cdn\.jsdelivr\.net/npm/mathjax@3/es5/(tex-chtml(?:-full)?\.js)(?=["\x27])'
    if re.search(pattern,html) and mathjax(out):
        return re.sub(pattern,r'\1/library-mathjax/es5/\2',html)
    return html
