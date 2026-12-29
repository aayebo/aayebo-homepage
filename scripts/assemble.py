import json, pathlib, shutil, subprocess, os, tempfile, re
root = pathlib.Path(__file__).resolve().parents[1]
public = root / 'public'
catalog = public / 'books.json'
books = json.loads(catalog.read_text())
if not os.environ.get('BOOKS_TOKEN', '').strip():
    raise RuntimeError('BOOKS_TOKEN is missing or empty')
seen = set()
for b in books:
    slug, repo = b['slug'], b['repository']
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', slug) or slug in seen or not re.fullmatch(r'[A-Za-z0-9_.-]+', repo) or repo in ('.','..'):
        raise ValueError(f'Invalid or duplicate catalog entry: {slug}')
    seen.add(slug)
for b in books:
    repo, slug = b['repository'], b['slug']
    if b.get('collect', True) is False:
        continue
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        dest = tmp / 'repo'
        ask = tmp / 'askpass.sh'
        ask.write_text('#!/bin/sh\ncase "$1" in *Username*) echo x-access-token;; *) printf "%s\\n" "$BOOKS_TOKEN";; esac\n')
        ask.chmod(0o700)
        env = dict(os.environ, GIT_TERMINAL_PROMPT='0', GIT_ASKPASS=str(ask))
        result = subprocess.run(['git','-c','credential.helper=','-c','http.extraHeader=','-c','http.https://github.com/.extraheader=','clone','--depth','1',f'https://github.com/aayebo/{repo}.git',str(dest)], env=env)
        if result.returncode:
            print(f'::warning::Cannot access {repo}; preserving previous version')
            continue
        folders = [b['output_dir']] if b.get('output_dir') else ['_book','_site','docs','public','dist','site','.']
        candidates = [(dest/x).resolve() for x in folders]
        source = next((p for p in candidates if p.is_relative_to(dest.resolve()) and (p/'index.html').is_file()), None)
        if source is None:
            print(f'::warning::No rendered site for {repo}; preserving previous version')
            continue
        if any(p.is_symlink() for p in source.rglob('*')):
            print(f'::warning::Symlinks in {repo}; skipped for safety')
            continue
        stage = tmp/'stage'
        shutil.copytree(source,stage,ignore=shutil.ignore_patterns('.*','node_modules','__pycache__','*.pem','*.key','*.Rproj','*.qmd','*.Rmd','*.ipynb','*.py','*.R','*.tex','*.yml','*.yaml'))
        if any(p.stat().st_size > 25*1024*1024 for p in stage.rglob('*') if p.is_file()):
            print(f'::warning::File exceeds Cloudflare 25 MiB limit in {repo}; preserving previous version')
            continue
        target = public/slug
        if target.exists(): shutil.rmtree(target)
        shutil.move(str(stage),str(target))
        b['status']='published'; b['local']=True
        print(f'Collected {repo} into {slug}/')
catalog.write_text(json.dumps(books,indent=2)+'\n')
