#!/usr/bin/env python3
"""Copy the files the site actually serves into dist/ for deployment.
Skips docs (*.md), dev tools, repo metadata, and any filename containing
# or ? (Netlify cannot deploy those)."""
import os, shutil
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = 'dist'
SKIP_DIRS = {'.git', '.github', '.netlify', 'tools', 'node_modules', OUT}
SKIP_FILES = {'netlify.toml', '.gitattributes', 'LICENSE'}
shutil.rmtree(OUT, ignore_errors=True)
n = 0
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for f in files:
        if f in SKIP_FILES or f.endswith('.md') or '#' in f or '?' in f:
            continue
        src = os.path.join(root, f)
        dst = os.path.join(OUT, os.path.relpath(src, '.'))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        n += 1
print('staged', n, 'files ->', OUT)
