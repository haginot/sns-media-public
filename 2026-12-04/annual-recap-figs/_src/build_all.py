import sys, importlib, shutil, os
sys.path.insert(0,'/workspace/business-posts/annual-2026-recap/figs_work')
from figlib import load
ART='/workspace/business-posts/annual-2026-recap/articles'
MODS={'01':('f01','01-saks-global-ch11'),'02':('f02','02-starbucks-fy28-targets'),'03':('f03','03-compa-series-b'),'04':('f04','04-netflix-wbd-all-cash'),'05':('f05','05-seiyu-trial-conversion'),'06':('f06','06-pizzahut-us-closures'),'07':('f07','07-humand-series-a'),'08':('f08','08-paramount-wbd-merger'),'09':('f09','09-colowide-c-united'),'10':('f10','10-skylark-shinpachi'),'11':('f11','11-paraform-series-b'),'12':('f12','12-sysco-jetro'),'13':('f13','13-seven-i-fy2026'),'14':('f14','14-starbucks-fy26-q2'),'15':('f15','15-sona-series-b'),'16':('f16','16-shell-arc'),'17':('f17','17-target-q1'),'18':('f18','18-aeon-midplan'),'19':('f19','19-nextera-dominion'),'20':('f20','20-gamestop-ebay'),'21':('f21','21-yamada-edion'),'22':('f22','22-yum-pizzahut-sale'),'23':('f23','23-kornferry-ams'),'24':('f24','24-spacex-cursor'),'25':('f25','25-seven-q1'),'26':('f26','26-fastretailing-q3'),'27':('f27','27-uber-delivery-hero'),'28':('f28','28-brown-forman-sazerac'),'29':('f29','29-walmart-q2'),'30':('f30','30-spirit-hottopic'),'31':('f31','31-yardstik-funding'),'32':('f32','32-aon-usi'),'33':('f33','33-saintmarc-tsurutontan'),'34':('f34','34-shell-tristar'),'35':('f35','35-nvidia-huggingface'),'36':('f36','36-ge-aerospace-cpp'),'37':('f37','37-world-tsi-infinity'),'38':('f38','38-fastretailing-fy2026'),'39':('f39','39-avante-series-a'),'40':('f40','40-doordash-instacart'),'41':('f41','41-house-ichibanya'),'42':('f42','42-childrens-place-ch11'),'43':('f43','43-adp-zenbusiness'),'44':('f44','44-marvell-lumentum'),'45':('f45','45-us-discount-nov'),'46':('f46','46-gaishoku-nov'),'47':('f47','47-salesforce-q3'),'48':('f48','48-hershey-built')}
sel=sys.argv[1:] or list(MODS)
for k in sel:
    mod,slug=MODS[k]
    m=importlib.import_module(mod); D=load(slug)
    for n in ('fig1','fig2'):
        out='/workspace/business-posts/annual-2026-recap/figs_work/png/%s_%s.png'%(k,n)
        if n not in D: continue
        getattr(m,n)(D[n]).save(out)
        print('built',out)
