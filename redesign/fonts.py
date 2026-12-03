import re,glob,base64,io,html
from fontTools.ttLib import TTFont
from fontTools import subset
src=open('OHARU-homepage-preview.html').read()
txt=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style)[\s\S]*?</\1>','',src)))
chars=set(txt)|set('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz·,.\'’!?-–— ()&✦')
chars|=set('모든 아름다움에는 결이 있습니다')
def faces(fam,pat,weight):
    out=[]
    for f in sorted(glob.glob(f'/tmp/fs/node_modules/@fontsource/{pat}')):
        if not f.endswith('.woff2'): continue
        t=TTFont(f); cmap=t.getBestCmap(); use=[c for c in chars if ord(c) in cmap]
        if not use: continue
        opt=subset.Options(); opt.flavor='woff2'; opt.layout_features=['*']
        s=subset.Subsetter(opt); s.populate(unicodes=[ord(c) for c in use]); s.subset(t)
        b=io.BytesIO(); t.flavor='woff2'; t.save(b)
        ur=','.join(f'U+{ord(c):X}' for c in sorted(use))
        out.append(f'@font-face{{font-family:"{fam}";font-weight:{weight};font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode(b.getvalue()).decode()}) format("woff2");unicode-range:{ur}}}')
    return out
css=[]
css+=faces('Gowun Batang','gowun-batang/files/gowun-batang-*-400-normal.woff2',400)
css+=faces('Gowun Batang','gowun-batang/files/gowun-batang-*-700-normal.woff2',700)
for w in (400,500,600):
    css+=faces('Cormorant Garamond',f'cormorant-garamond/files/cormorant-garamond-latin-{w}-normal.woff2',w)
css+=faces('Pinyon Script','pinyon-script/files/pinyon-script-latin-400-normal.woff2',400)
css+=faces('Nanum Brush Script','nanum-brush-script/files/nanum-brush-script-*-400-normal.woff2',400)
fc=''.join(css)
src=src.replace('<style>','<style>'+fc,1)
open('OHARU-homepage-preview.html','w').write(src)
print(len(css),'faces',len(fc)//1024,'KB')
