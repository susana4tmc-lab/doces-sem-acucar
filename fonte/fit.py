"""Gera o PDF A4 e encolhe a ilustração das receitas que passam de uma página.
Uso: python3 fit.py <pasta> livro.md saida.pdf"""
import os, re, subprocess, sys
from pypdf import PdfReader
S, md, out = sys.argv[1:4]
titles = re.findall(r'^### (.+)$', open(md).read().split('## Receitas')[1].split('\n## ')[0], re.M)
long_, xlong = set(), set()
for _ in range(4):
    env = dict(os.environ, LONG='|'.join(long_), XLONG='|'.join(xlong))
    subprocess.run([sys.executable, f'{S}/livro.py', S, md, out], env=env, capture_output=True)
    pages = [p.extract_text() or '' for p in PdfReader(out).pages]
    bad = []
    for i, t in enumerate(pages[:-1]):
        first = t.strip().split('\n')[0]
        if first in titles:
            nxt = pages[i + 1].strip().split('\n')[0]
            if nxt not in titles and not nxt.startswith('Dicas para habituar'):
                bad.append(first)
    if not bad:
        print('ok', len(pages), 'páginas', 'long:', sorted(long_), 'xlong:', sorted(xlong)); break
    for b in bad:
        (xlong if b in long_ else long_).add(b)
else:
    print('AINDA A TRANSBORDAR:', bad)
