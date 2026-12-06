# python3 src/build.py  → dist/index.html و dist/assets/app.css
import re, json, subprocess, hashlib, pathlib, os
from content import MODULES, FAQ, PAYMAN_FAQ, MOBILE_FAQ
root=pathlib.Path(__file__).resolve().parent.parent
K=pathlib.Path(os.environ.get('KASHI','/home/claude/sepantapouya/kashi'))/'packages'
page=(root/'src/page.html').read_text()
def ic(n): return f'<svg class="i" aria-hidden="true"><use href="#i-{n}"/></svg>'
mods=''
for key,icon,title,biz,desc,items in MODULES:
    badge={'make':'<span class="k-badge k-badge--warning k-badge--sm">ویژه تولید</span>','trade':'<span class="k-badge k-badge--info k-badge--sm">ویژه بازرگانی</span>'}.get(biz,'')
    lis=''.join(f'<li>{ic("check")}<span>{x}</span></li>' for x in items)
    mods+=f'<article class="k-card mod reveal" data-biz="{biz}"><div class="mod__head"><span class="mod__icon">{ic(icon)}</span><h3>{title}</h3>{badge}</div><p>{desc}</p><ul>{lis}</ul></article>'
mq=''.join(f'<span>{ic(m[1])}{m[2]}</span>' for m in MODULES)*2
faq=''.join(f'<details class="k-accordion__item" name="faq"{" open" if i==0 else ""}><summary class="k-accordion__trigger">{q}</summary><div class="k-accordion__content">{a}</div></details>' for i,(q,a) in enumerate(FAQ))
page=page.replace('{{modules}}',mods).replace('{{marquee}}',mq).replace('{{faq}}',faq)
page=re.sub(r'\{\{i:([a-z0-9-]+)\}\}',lambda m:ic(m[1]),page)
def sprites(page):
    names=sorted(set(re.findall(r'href="#i-([a-z0-9-]+)"',page)))
    js=f"import('{K}/icons/src/icons.js').then(({{icons,aliases}})=>console.log(JSON.stringify(Object.fromEntries({json.dumps(names)}.map(n=>[n,(icons[n]||icons[aliases[n]]||{{}}).body])))))"
    bodies=json.loads(subprocess.check_output(['node','-e',js]))
    missing=[n for n,b in bodies.items() if not b]; assert not missing, missing
    sprite='<svg xmlns="http://www.w3.org/2000/svg" style="display:none">'+''.join(
     f'<symbol id="i-{n}" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{re.sub(r" data-(sq|outline)=\"[^\"]*\"","",b)}</symbol>' for n,b in bodies.items())+'</svg>'
    return page.replace('{{sprite}}',sprite)
page=sprites(page)
# فقط استایل کامپوننت‌های استفاده‌شده کاشی
C='banner navbar button badge card input field radio checkbox segmented tabs stat progress timeline accordion kbd table'.split()
tok=(K/'tokens/dist/tokens.css').read_text(); base=(K/'css/src/base.css').read_text()
comp='\n'.join((K/f'css/src/components/{c}.css').read_text() for c in C)
font='@font-face{font-family:Vazirmatn;src:url("/assets/Vazirmatn.woff2") format("woff2");font-weight:100 900;font-style:normal;font-display:swap}'
css=f'@layer kashi.tokens,kashi.base,kashi.components;\n{font}\n@layer kashi.tokens{{{tok}}}\n@layer kashi.base{{{base}}}\n@layer kashi.components{{{comp}}}\n{(root/"src/site.css").read_text()}'
css=re.sub(r'/\*.*?\*/','',css,flags=re.S); css=re.sub(r'\n\s*\n+','\n',css)
(root/'dist/assets/app.css').write_text(css)
A=root/'dist/assets'
pm_css=(root/'src/payman.css').read_text(); (A/'payman.css').write_text(pm_css)
mb_css=(root/'src/mobile.css').read_text(); (A/'mobile.css').write_text(mb_css)
ver=hashlib.sha256((css+pm_css+mb_css+(root/'src/mobile.html').read_text()+(root/'src/page.html').read_text()+(A/'app.js').read_text()+(A/'payman.js').read_text()+(A/'payman.svg').read_text()).encode()).hexdigest()[:8]
pm=(root/'src/payman.html').read_text()
pm=pm.replace('{{faq}}',''.join(f'<details class="k-accordion__item" name="faq"{" open" if i==0 else ""}><summary class="k-accordion__trigger">{q}</summary><div class="k-accordion__content">{a}</div></details>' for i,(q,a) in enumerate(PAYMAN_FAQ)))
pm=sprites(re.sub(r'\{\{i:([a-z0-9-]+)\}\}',lambda m:ic(m[1]),pm))
mb=(root/'src/mobile.html').read_text().replace('{{faq}}',''.join(f'<details class="k-accordion__item" name="faq"{" open" if i==0 else ""}><summary class="k-accordion__trigger">{q}</summary><div class="k-accordion__content">{a}</div></details>' for i,(q,a) in enumerate(MOBILE_FAQ)))
mb=sprites(re.sub(r'\{\{i:([a-z0-9-]+)\}\}',lambda m:ic(m[1]),mb))
for name,html in (('index.html',page),('payman.html',pm),('mobile.html',mb)):
    html=html.replace('{{ver}}',ver); assert '{{' not in html,name
    (root/'dist'/name).write_text(html); print('ok',name,len(html))
