from playwright.sync_api import sync_playwright
import html
items=[
 ("ai-news-2026-12-1","AI 뉴스 브리핑","이번 주 AI 소식 5가지<br>12월 첫째 주","모두의 AI 출시 → 제미나이 4 라이브 → 챗GPT 음성 변경"),
 ("chatgpt-dec-11-changes","AI 활용 노하우","12월 11일 챗GPT가 바뀐다<br>음성과 맞춤 GPT","GPT-Live 전환 → 맞춤 GPT 종료 → 플러그인으로 옮기기"),
 ("suno-studio-2","AI 음악 만들기","수노 스튜디오 2.0<br>브라우저에서 곡 다듬기","스템 나누기 → 채팅·MIDI → 내보내기"),
 ("ai-hair-color-simulation","뷰티 × AI","AI 염색 시뮬레이션<br>머리색 미리 보는 법","화면과 실제의 차이 → 사진 찍기 → 상담·패치 테스트"),
 ("new-year-worship-accompaniment","반주 · 피아노 × AI","송구영신·신년 예배<br>찬양 반주 준비","새해 찬송 550~554장 → 3/4박자 → 메들리 전조"),
 ("school-ai-education-2027","AI 시대의 창작과 교육","2027년 학교 AI 교육<br>무엇이 바뀌나","AI 활용 안내서 → AI 중점학교 → 시험과 AI 안경"),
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
