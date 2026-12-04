# usage: python3 build.py S01 [S02 ...]   (module fSNN.py, data articles/SNN-*/figs/fig_data.json)
import sys, glob, os, importlib
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W)
from figlib import load
ART='/workspace/business-posts/store-mgmt-2026/articles'
for k in sys.argv[1:]:
    slug=os.path.basename(glob.glob(f'{ART}/{k}-*/')[0].rstrip('/'))
    m=importlib.import_module('f'+k); D=load(slug)
    for n in ('fig1','fig2'):
        out=f'{W}/png/{k}_{n}.png'; getattr(m,n)(D[n]).save(out); print('built',out)
