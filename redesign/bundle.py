import re,base64,pathlib
R=pathlib.Path('.')
def b64(p):
    mt={'webp':'image/webp','png':'image/png'}[p.split('.')[-1]]
    return f'data:{mt};base64,'+base64.b64encode((R/p).read_bytes()).decode()
css=(R/'css/site.css').read_text()+(R/'css/pages.css').read_text()
pages=[('index.html','home'),('about.html','about'),('classes.html','classes'),('works.html','works'),('notes.html','notes'),('contact.html','contact')]
home=(R/'index.html').read_text()
defs=re.search(r'<svg width="0".*?</svg>',home,re.S).group(0)
headerh=re.search(r'<header class="top">.*?</header>',home,re.S).group(0)
foot=re.search(r'<footer>.*?</footer>',home,re.S).group(0)
secs=[]
for f,k in pages:
    s=(R/f).read_text()
    a=re.search(r'<main[^>]*>',s).end(); b=s.index('<footer>')
    inner=s[a:b].replace('</main>','')
    inner=inner.replace('id="contact"','') if k=='home' else inner
    secs.append(f'<div class="pg" id="pg-{k}" data-p="{k}"{"" if k=="home" else " hidden"}>{inner}</div>')
body='\n'.join(secs)
for f,k in pages:
    body=body.replace(f'href="{f}"',f'href="#{k}"'); headerh=headerh.replace(f'href="{f}"',f'href="#{k}"'); foot=foot.replace(f'href="{f}"',f'href="#{k}"')
body=re.sub(r'src="(img/[^"?]+)[^"]*"',lambda m:f'src="{b64(m.group(1))}"' if (R/m.group(1)).exists() else m.group(0),body)
body=re.sub(r'<video[^>]*>.*?</video>','<a href="https://youtube.com/shorts/lJ_KEitS7B0" target="_blank" rel="noopener" class="vlink"><img src="'+b64('img/shorts-poster.webp')+'" alt="30초 소개 영상 첫 장면" width="540" height="960"><span>▶ 재생</span></a>',body,flags=re.S)
hs=re.findall(r'<script>(.*?)</script>',home,re.S)[0]
nj=re.findall(r'<script>(.*?)</script>',(R/'notes.html').read_text(),re.S)[-1]
cj=re.findall(r'<script>(.*?)</script>',(R/'contact.html').read_text(),re.S)[-1]
route='''{const show=()=>{const k=(location.hash||'#home').slice(1);let ok='home',el=null;
if(document.getElementById('pg-'+k))ok=k;else{el=document.getElementById(k);const pg=el&&el.closest('.pg');if(pg)ok=pg.dataset.p;}
document.querySelectorAll('.pg').forEach(p=>p.hidden=p.dataset.p!==ok);
document.querySelectorAll('#navList a').forEach(a=>a.toggleAttribute('aria-current',a.getAttribute('href')==='#'+ok));
if(el)el.scrollIntoView({behavior:'smooth',block:'start'});else window.scrollTo(0,0)};
addEventListener('hashchange',show);show();}'''
extra='.vlink{position:relative;display:block;border-radius:150px 150px 14px 14px;overflow:hidden;outline:1px solid var(--gold);outline-offset:8px}.vlink img{width:100%;height:auto}.vlink span{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:rgb(38 59 44 / .8);color:#fff;padding:10px 18px;border-radius:99px;font-size:15px}'
out=f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>OHARU 홈페이지 시안</title><style>{css}{extra}</style></head><body>\n<div class="pv">시안 미리보기 · 배포되지 않은 비공개 화면입니다</div>\n{defs}\n{headerh.replace(chr(34)+"#top"+chr(34),chr(34)+"#home"+chr(34))}\n<main>{body}</main>\n{foot}\n<script>{hs}</script><script>{route}</script><script>{nj}</script><script>{cj}</script></body></html>'
(R/'OHARU-homepage-preview.html').write_text(out);print(len(out)//1024,'KB')
