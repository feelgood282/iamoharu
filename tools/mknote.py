#!/usr/bin/env python3
"""Build a note page from notesrc/<slug>.json using an existing note as the template."""
import json, sys, os, html, re

REPO = '/home/claude/iamoharu'
TPL = os.path.join(REPO, 'notes', 'ai-news-2026-11-4.html')
BASE = 'https://iamoharu.com'

def esc(s):
    return html.escape(s, quote=True)

def build(src):
    d = json.load(open(src, encoding='utf-8'))
    slug = d['slug']
    t = open(TPL, encoding='utf-8').read()
    head_end = t.index('<header>')
    head = t[:head_end]
    # fonts/ga/naver/style blocks come from the template; replace metadata
    pre_fonts = head[:head.index('<!--fonts:start-->')]
    rest = head[head.index('<!--fonts:start-->'):]
    ld_start = rest.index('<script type="application/ld+json">')
    ld_end = rest.index('</script>', ld_start) + len('</script>')
    img_url = f"{BASE}/img/note-{slug}.webp"
    og_url = f"{BASE}/img/og-{slug}.png"
    page = f"{BASE}/notes/{slug}.html"
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": d['h1'],
           "datePublished": d['date'], "dateModified": d['date'], "inLanguage": "ko",
           "image": [img_url, og_url],
           "author": {"@type": "Person", "name": "이수연", "alternateName": "OHARU", "url": BASE + "/"},
           "mainEntityOfPage": page}]
    if d.get('faqs'):
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}}
            for q, a in d['faqs']]})
    ld_html = '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + '\n</script>'
    rest = rest[:ld_start] + ld_html + rest[ld_end:]
    meta = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(d['title'])}</title>
<meta name="description" content="{esc(d['description'])}">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(d['og_title'])}">
<meta property="og:description" content="{esc(d['og_desc'])}">
<meta property="og:image" content="{og_url}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(d['og_title'])}, 결 고운 하루 노트 표지">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:site_name" content="결 고운 하루 · OHARU">
<meta property="og:locale" content="ko_KR">
<meta property="og:url" content="{page}">
<link rel="canonical" href="{page}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="/img/icon-192.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
'''
    summary = '\n'.join(f'      <li>{s}</li>' for s in d['summary'])
    hero = ''
    v = d.get('img_v')
    if v and os.path.exists(os.path.join(REPO, 'img', f'note-{slug}.webp')):
        hero = f'''
<figure class="hero">
  <img src="../img/note-{slug}.webp?v={v}" srcset="../img/note-{slug}-768.webp?v={v} 768w, ../img/note-{slug}.webp?v={v} 1536w" sizes="(max-width:760px) 100vw, 760px" width="1536" height="1024" fetchpriority="high" alt="{esc(d['img_alt'])}">
  <figcaption>{d.get('img_caption', 'AI 생성 이미지입니다.')}</figcaption>
</figure>
'''
    faqs = ''
    if d.get('faqs'):
        faqs = '\n<h2>자주 묻는 질문</h2>\n' + '\n'.join(f'<h3>{q}</h3>\n<p>{a}</p>' for q, a in d['faqs']) + '\n'
    srcs = '\n'.join(f'  <li><a href="{esc(u)}" rel="noopener">{t_}</a> ({when})</li>' for t_, u, when in d['sources'])
    check = '\n'.join(f'  <li>{c}</li>' for c in d['checklist'])
    more = '\n'.join(f'    <li><a href="{s}.html">{t_}</a><span>{c}</span></li>' for s, t_, c in d['related'])
    body = f'''<header>
  <p class="crumb">결 고운 하루 노트 · {d['cat']}</p>
  <h1>{d['h1']}</h1>
  <p class="dates">{d['dates']}</p>
  <div class="summary">
    <b>핵심 요약</b>
    <ol>
{summary}
    </ol>
  </div>
</header>
{hero}
<article>
{d['body'].strip()}

<h2>{d.get('check_title', '확인 체크리스트')}</h2>
<ul class="check">
{check}
</ul>
{faqs}
<h2>참고 자료</h2>
<ol class="sources">
{srcs}
</ol>
<p class="sources">{d['basis']}</p>
</article>

<aside class="author">
  <p class="label" style="font-size:12px;color:var(--violet);font-weight:500;margin:0">이 노트를 쓴 사람</p>
  <p class="who">OHARU 이수연</p>
  <p>헤어 · 메이크업 현장과 강의 12년, 피아노 교육 15년, 예배 반주 30년. 오하루라는 이름으로 직접 작곡 · 연주한 음원을 발표했고, clickply 채널에서는 수노를 활용해 95곡을 작사 · 프로듀싱했습니다. 지금은 한국AI융합연구원 AI 연구원으로 일하며 AI 음악 · 영상 · 뷰티 강의를 합니다.</p>
  <div class="btns">
    <a class="btn primary" href="../contact.html">강의 · 레슨 문의하기</a>
    <a class="btn" href="../#classes-home">AI 강의 살펴보기</a>
    <a class="btn" href="../about.html">오하루 소개</a>
  </div>
</aside>

<section class="more">
  <p style="font-family:var(--display);font-size:22px;margin:0 0 14px">함께 읽을 노트</p>
  <ul>
{more}
  </ul>
</section>

</main>

<footer>
  <span>© 2026 OHARU · 이수연</span>
  <a href="../notes.html">결 고운 하루 노트 목록</a>
</footer>
</div>
</body>
</html>
'''
    # keep everything between end of meta and <header> from the template (fonts, ld, style, ga, naver, body open, nav, main)
    out = meta + rest + body
    open(os.path.join(REPO, 'notes', f'{slug}.html'), 'w', encoding='utf-8').write(out)
    print('wrote', slug, len(out))

if __name__ == '__main__':
    for p in sys.argv[1:]:
        build(p)
