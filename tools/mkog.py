from playwright.sync_api import sync_playwright
import html
items=[
 ("ai-news-2026-12-2","AI 뉴스 브리핑","이번 주 AI 소식 5가지<br>12월 둘째 주","GPT-6.3 아스트라 → 모두의 AI 출시 → 챗GPT 음성 전환"),
 ("chatgpt-dot-vs-pickle","AI 활용 노하우","챗GPT 닷(dot) 사용법<br>피클과 무엇이 다른가","요금제 조건 → 권한·멈추는 법 → 피클 비교"),
]
waves=''.join(f'<path d="M560 {y} C 700 {y-6}, 840 {y+6}, 980 {y} S 1120 {y-6}, 1200 {y}" stroke="#d8cff5" stroke-width="1.4" fill="none"/>' for y in range(18,640,26))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1200,'height':630})
    for slug,cat,title,sub in items:
        h=f'''<html><head><meta charset="utf-8"><style>*{{margin:0}}body{{width:1200px;height:630px;background:#fff;font-family:"Noto Sans CJK KR",sans-serif;position:relative;overflow:hidden}}
.l{{position:absolute;left:80px;top:112px;font-size:19px;color:#6a4bd6;font-weight:500;letter-spacing:.02em}}
h1{{position:absolute;left:80px;top:180px;font-size:46px;font-weight:400;line-height:1.45;color:#111}}
.ln{{position:absolute;left:80px;top:372px;width:64px;height:4px;background:#6a4bd6;border-radius:2px}}
.s{{position:absolute;left:80px;top:428px;font-size:20px;color:#444}}.f{{position:absolute;left:80px;top:566px;font-size:19px;color:#555}}</style></head><body>
<svg width="1200" height="630" style="position:absolute;left:0;top:0">{waves}</svg>
<div style="position:absolute;left:0;top:0;width:640px;height:630px;background:linear-gradient(90deg,#fff 85%,rgba(255,255,255,0))"></div>
<p class="l">결 고운 하루 노트 · {html.escape(cat)}</p><h1>{title}</h1><div class="ln"></div><p class="s">{html.escape(sub)}</p><p class="f">iamoharu.com</p></body></html>'''
        pg.set_content(h); pg.wait_for_timeout(200)
        pg.screenshot(path=f'/home/claude/iamoharu/img/og-{slug}.png')
    b.close()
