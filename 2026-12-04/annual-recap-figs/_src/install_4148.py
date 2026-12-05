# converts **【図N：…】** markers, copies figs, runs md2xarticle, copies to repo, makes contact sheet
# missing-cover warning is allowed until covers arrive; do not touch cover:
import sys, glob, os, re, shutil, subprocess, json
from PIL import Image
W=os.path.dirname(os.path.abspath(__file__))
ART='/workspace/business-posts/annual-2026-recap/articles'
REPO='/workspace/sns-media-public/2026-12-04/annual-recap-figs'
sheet=sys.argv[1]; ids=sys.argv[2:]
tiles=[]
for k in ids:
    matches=glob.glob(f'{ART}/{k}-*/')
    assert len(matches)==1, (k,matches)
    d=matches[0].rstrip('/'); slug=os.path.basename(d)
    p=f'{d}/article.md'; s=open(p,encoding='utf-8').read()
    # leave cover: untouched
    s2,n=re.subn(r'\*\*【図(\d)：(.+?)】\*\*',lambda m:f'![図{m.group(1)}：{m.group(2).strip()}](figs/fig{m.group(1)}.png)',s)
    if n: open(p,'w',encoding='utf-8').write(s2)
    data=json.load(open(f'{d}/figs/fig_data.json',encoding='utf-8'))
    figs=sorted(data.keys())
    for fn in figs:
        assert s2.count(f'](figs/{fn}.png)')==1, (k,fn,'marker missing or duplicated')
    out=f'{REPO}/{slug}'; os.makedirs(out,exist_ok=True)
    os.makedirs(f'{d}/figs',exist_ok=True)
    for fn in figs:
        src=f'{W}/png/{k}_{fn}.png'; im=Image.open(src); assert im.size==(2000,1125), (src,im.size)
        shutil.copy(src,f'{d}/figs/{fn}.png'); shutil.copy(src,f'{out}/{fn}.png'); tiles.append(src)
    shutil.copy(f'{d}/figs/fig_data.json',f'{out}/fig_data.json')
    r=subprocess.run(['python3','md2xarticle.py',p],cwd='/workspace/business-posts/x-articles-tools',capture_output=True,text=True)
    raw=(r.stdout or '')+(r.stderr or '')
    try:
        j=json.loads(raw[raw.index('{'):])
    except Exception:
        raise SystemExit(f'md2xarticle failed for {slug}: {raw[-2000:]}')
    warns=[w for w in (j.get('warnings') or []) if 'cover' not in str(w).lower()]
    print(slug,'images',j.get('images'),'warnings',j.get('warnings'))
    if warns:
        raise SystemExit(f'non-cover warnings in {slug}: {warns}')
os.makedirs(f'{REPO}/_src',exist_ok=True)
for f in glob.glob(f'{W}/*.py'):
    shutil.copy(f,f'{REPO}/_src/')
cols=4; rows=(len(tiles)+cols-1)//cols
cs=Image.new('RGB',(2000,281*rows),'white')
for i,t in enumerate(tiles):
    cs.paste(Image.open(t).convert('RGB').resize((500,281),Image.LANCZOS),((i%cols)*500,(i//cols)*281))
cs.save(f'{REPO}/{sheet}',quality=88)
print('sheet',f'{REPO}/{sheet}','tiles',len(tiles),'size',cs.size)
