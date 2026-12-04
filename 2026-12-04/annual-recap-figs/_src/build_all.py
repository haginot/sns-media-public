import sys, importlib, shutil, os
sys.path.insert(0,'/workspace/business-posts/annual-2026-recap/figs_work')
from figlib import load
ART='/workspace/business-posts/annual-2026-recap/articles'
MODS={'01':('f01','01-saks-global-ch11'),'02':('f02','02-starbucks-fy28-targets'),'03':('f03','03-compa-series-b'),'04':('f04','04-netflix-wbd-all-cash'),'05':('f05','05-seiyu-trial-conversion'),'06':('f06','06-pizzahut-us-closures'),'07':('f07','07-humand-series-a'),'08':('f08','08-paramount-wbd-merger')}
sel=sys.argv[1:] or list(MODS)
for k in sel:
    mod,slug=MODS[k]
    m=importlib.import_module(mod); D=load(slug)
    for n in ('fig1','fig2'):
        out='/workspace/business-posts/annual-2026-recap/figs_work/png/%s_%s.png'%(k,n)
        getattr(m,n)(D[n]).save(out)
        print('built',out)
