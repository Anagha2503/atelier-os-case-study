import re,json,html,os,datetime
L=open('/tmp/brief.md',encoding='utf8').read().replace('\\','').replace('--','–').split('\n')
K={'PUBLIC COPY / PUBLISH':'copy','REQUIRED CONTENT / TURN INTO LABELS, DIAGRAMS OR DETAIL':'detail','VISUAL ASSETS / ACQUIRE':'assets','COMPOSITION / BUILD':'comp','MOTION / INTERACTION':'motion','WHY THIS SECTION EXISTS':'why','SOURCE / PROVENANCE':'source','VERIFY BEFORE PUBLICATION':'verify','NARRATIVE BRIDGE':'bridge'}
S=[];cur=None;key=None
for l in L:
    m=re.match(r'SECTION (\d\d) / (.+)',l.strip())
    if m: cur={'n':m[1],'act':m[2].title(),'title':'','f':{}};S.append(cur);key=None;continue
    if not cur: continue
    if l.startswith('# '): cur['title']=l[2:].strip();continue
    if l.strip() in K: key=K[l.strip()];continue
    if key and l.strip(): cur['f'][key]=(cur['f'].get(key,'')+' '+l.strip()).strip()
assert len(S)==60,len(S)
os.makedirs('public/assets',exist_ok=True)
json.dump(S,open('public/content.json','w'),indent=1,ensure_ascii=False)
man=[]
for s in S:
    for i,a in enumerate([x.strip() for x in re.split(r';',s['f'].get('assets','')) if x.strip()],1):
        man.append({'id':f"S{s['n']}-A{i}",'file':None,'type':'figma_export' if re.search(r'\d+:\d+|Figma',a) else 'figjam' if 'FigJam' in a else 'official_photo' if re.search('Official|official',a) else 'research_or_other','source':a,'section_ids':[s['n']],'original_dimensions':None,'derivative_dimensions':None,'version':None,'alt':None,'credit':None,'permission_status':'pending','evidence_status':'unresolved','review_notes':'BLOCKED: asset not supplied to build environment; no substitute fabricated.'})
json.dump(man,open('public/assets/manifest.json','w'),indent=1,ensure_ascii=False)
E=html.escape
DARK={'22','45','60','17','41'}
def para(t): return E(t).replace('. ','. ')
secs=[];toc=[];lastact=None
for s in S:
    f=s['f'];n=s['n']
    if s['act']!=lastact: toc.append(f'<li class="act">{E(s["act"])}</li>');lastact=s['act']
    toc.append(f'<li><a href="#s{n}">{n} {E(s["title"])}</a></li>')
    assets=[m for m in man if m['section_ids']==[n]]
    ph=''.join(f'<li><code>{m["id"]}</code> {E(m["source"])}</li>' for m in assets)
    hero=(n=='01')
    secs.append(f'''<section id="s{n}" class="sec{' dark' if n in DARK else ''}{' hero' if hero else ''}" data-n="{n}" aria-labelledby="h{n}">
<div class="wrap"><div class="rail"><span class="num">{n}</span><span class="actl">{E(s['act'])}</span></div>
<div class="main"><h{1 if hero else 2} id="h{n}">{E(s['title'])}</h{1 if hero else 2}>
<p class="copy">{para(f.get('copy',''))}</p>
<div class="ph" role="img" aria-label="Asset placeholder, evidence pending"><b>Awaiting source assets</b><ul>{ph}</ul></div>
<details class="ev"><summary>Evidence notes</summary><p>{para(f.get('detail',''))}</p><p class="src">Source: {para(f.get('source',''))}</p></details>
<div class="int"><p><b>Composition</b> {para(f.get('comp',''))}</p><p><b>Motion</b> {para(f.get('motion',''))}</p><p><b>Rationale</b> {para(f.get('why',''))}</p><p><b>Verify</b> {para(f.get('verify',''))}</p></div>
</div></div></section>''')
lotus='<svg class="lotus" viewBox="0 0 200 200" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><path d="M100 170C70 150 60 110 100 50c40 60 30 100 0 120zM100 170C55 160 25 120 40 80c35 15 55 45 60 90zM100 170c45-10 75-50 60-90-35 15-55 45-60 90zM100 170C40 165 10 135 15 105c40 5 70 25 85 65zM100 170c60-5 90-35 85-65-40 5-70 25-85 65zM60 180h80"/></svg>'
css=open('style.css').read(); js=open('app.js').read()
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Atelier OS. The art of working together.</title><meta name="description" content="UX case study: a connected internal workspace for Farah Khan World. UI Strategy for Digital Products, ISDI, 2026. Draft pending team approval."><meta name="robots" content="noindex"><style>{css}</style></head><body>
<a class="skip" href="#s02">Skip to content</a>
<header class="top"><a href="#s01" class="brand">Atelier OS</a><div class="ctl"><button id="int" aria-pressed="false">Internal review notes</button><details class="toc"><summary>Chapters</summary><ol>{''.join(toc)}</ol></details></div><div class="bar" aria-hidden="true"><i id="pg"></i></div></header>
<main><div class="draft" role="note">Draft for team review. Not approved for publication: assets, rights, credits and several figures are unconfirmed.</div>
{secs[0].replace('<div class="ph"','<div class="aperture">'+lotus+'<span>Editorial illustration, not an official mark</span></div><div class="ph"',1)}
{''.join(secs[1:])}
<section class="sec appx" id="appendix"><div class="wrap"><div class="rail"><span class="actl">Appendix</span></div><div class="main"><h2>Sources, evidence and open items</h2>
<p class="copy">Inputs: <a href="https://www.figma.com/design/wUK9COP8mvX7OG7Gph87oX/FARAH-KHAH-ALI-X-ISDI?node-id=0-1">Figma design</a>, <a href="https://www.figma.com/board/OH5I5Hhxl7oJ6NvwD01SFj/UI-Strategy_Farah-Khan?node-id=0-1">FigJam strategy</a>, <a href="https://www.behance.net/gallery/239045803/CRM-Dashboard-UI-UX-Branding-Case-Study">visual benchmark (Livento by baseTOP)</a>. Demo credentials are never published.</p>
<p class="copy">{len(man)} required assets are unresolved. The full list is in <a href="assets/manifest.json">assets/manifest.json</a>.</p></div></div></section></main>
<footer><p>Farah Khan World × ISDI · Built {datetime.date.today().isoformat()} · Static draft</p></footer><script>{js}</script></body></html>'''
os.makedirs('dist',exist_ok=True)
open('dist/index.html','w',encoding='utf8').write(page)
print(len(S),len(man),len(page)//1024,'KB')
