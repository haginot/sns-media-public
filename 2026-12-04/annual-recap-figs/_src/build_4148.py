import sys, importlib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figlib import load
MODS={
    '41':('f41','41-house-ichibanya'),
    '42':('f42','42-childrens-place-ch11'),
    '43':('f43','43-adp-zenbusiness'),
    '44':('f44','44-marvell-lumentum'),
    '45':('f45','45-us-discount-nov'),
    '46':('f46','46-gaishoku-nov'),
    '47':('f47','47-salesforce-q3'),
    '48':('f48','48-hershey-built'),
}
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'png')
os.makedirs(OUT,exist_ok=True)
sel=sys.argv[1:] or list(MODS)
for k in sel:
    mod,slug=MODS[k]
    m=importlib.import_module(mod); D=load(slug)
    for n in ('fig1','fig2'):
        if n not in D: continue
        out=os.path.join(OUT,'%s_%s.png'%(k,n))
        getattr(m,n)(D[n]).save(out)
        print('built',out)
