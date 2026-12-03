#!/usr/bin/env python3
"""Build OHARU preview subpages from the home page's shared parts."""
import re, html, pathlib

ROOT = pathlib.Path(__file__).parent
home = (ROOT / "index.html").read_text()
LIVE = "https://iamoharu.netlify.app"

# ---------- shared pieces ----------
style_match = re.search(r"<style>\n(.*?)</style>", home, re.S)
if style_match:  # first run: move CSS out of the home page
    (ROOT / "css").mkdir(exist_ok=True)
    (ROOT / "css/site.css").write_text(style_match.group(1))
    home = home.replace(style_match.group(0), '<link rel="stylesheet" href="css/site.css">\n<link rel="stylesheet" href="css/pages.css">')

head = home.split("<body>")[0]
defs = re.search(r'<svg width="0".*?</svg>', home, re.S).group(0)

NAV = [("about.html", "소개"), ("classes.html", "강의"), ("works.html", "작품 · 경력"), ("notes.html", "노트"), ("contact.html", "문의")]

def header(active):
    lis = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<header class="top">
 <div class="in navi">
  <a class="mono" href="index.html">O<small>OHARU · 결 고운 하루</small></a>
  <button class="menu" id="menuBtn" type="button" aria-expanded="false" aria-controls="navList" aria-label="메뉴 열기">☰</button>
  <ul id="navList">{lis}</ul>
  <a class="cta-s" href="contact.html">강의 · 레슨 문의 <span class="star">✦</span></a>
 </div>
</header>'''

FOOT = '''<div class="band">
 <div class="in ct">
  <div><h2>함께 나만의 결을 만들어 볼까요?</h2><p>강의 일정, 기관 출강, 학원 연계는 개별 상담으로 맞춤 구성합니다.</p></div>
  <div class="vr"></div>
  <div class="mail"><span class="ring"><svg width="34" height="34"><use href="#i-mail"/></svg></span>
   <div><h3>Let's create</h3><p style="margin:4px 0 14px">문의 양식을 남기시면 메일로 답합니다.</p><a class="btn light" href="contact.html">문의하기 <span aria-hidden="true">→</span></a></div></div>
 </div>
</div>
<footer>
 <div class="in ft">
  <a class="mono" href="index.html">O</a>
  <p class="tag">결 고운 하루 · OHARU<br>작곡가 · AI 음악 · 뷰티 강사 오하루 이수연</p>
  <nav aria-label="하단 메뉴">''' + "".join(f'<a href="{h}">{t}</a>' for h, t in NAV) + '''</nav>
 </div>
 <div class="copy"><div class="in"><span>© 2026 OHARU 이수연. All rights reserved.</span><span>결 고운 하루 · OHARU</span></div></div>
</footer>'''

MENU_JS = '''<script>
{
 const b=document.getElementById('menuBtn'),l=document.getElementById('navList');
 b.addEventListener('click',()=>{const o=l.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'✕':'☰'});
}
</script>'''

def page(file, title, active, body, extra_js=""):
    h = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", head)
    out = (h + "<body>\n<div class=\"pv\">시안 미리보기 · 배포되지 않은 비공개 화면입니다</div>\n" + defs + "\n" + header(active)
           + "\n<main>\n" + body + "\n</main>\n" + FOOT + "\n" + MENU_JS + extra_js + "\n</body>\n</html>\n")
    (ROOT / file).write_text(out)

def phead(label, h1, sub, lede, tone):
    return f'''<section class="phead {tone}"><div class="in">
 <p class="lbl">{label} <span class="star">✦</span></p>
 <h1>{h1}</h1>
 <p class="psub">{sub}</p>
 {f'<p class="plede">{lede}</p>' if lede else ''}
</div></section>'''

def links(pairs):
    return "".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in pairs)

# ---------- ABOUT ----------
edu = [("2026 —", "Georgia Central University", "AI 융합 경영학 석사과정 재학"),
       ("2010", "성결대학교 대학원 미용교육학과", "입학(휴학)"),
       ("2010", "배재대학교 의류패션학과 졸업", ""),
       ("2004", "안산공과대학 뷰티디자인과 졸업", "")]
beauty_tl = [("2007 — 2011", "메이크업 대회 심사위원", "세계뷰티콘테스트 · 서울뷰티콘테스트, 한국메이크업전문가협회 운영위원"),
             ("2004 — 2011", "미용 교육기관 강사", "고등학교 · 직업전문학교 · 뷰티아카데미 7곳, 대학 조교"),
             ("1999 — 2011", "헤어 · 메이크업 현장", "헤어살롱 · 웨딩 · 방송 분장실 · 공연 · 아티스트 스타일링"),
             ("1999", "미용사 국가기술자격 취득", "헤어디자이너로 현장 시작")]
music_tl = [("2026", "clickply 앨범 발매", "Suno AI를 활용한 작사 · 작곡 · 총괄 프로듀서, 앨범 4장 · 싱글 1장 총 95곡"),
            ("2025", "OHARU 데뷔", "「너는 별이야」로 시작해 음반 5장 · 음원 8곡 발표"),
            ("2011 — 2026", "호치민 한인교회 피아노 반주자", "사이공한인연합교회, 사이공한마음연합교회 메인 반주"),
            ("2011 — 2026", "호치민 피아노 개인 강사", "15년 맞춤형 레슨"),
            ("청소년기 —", "예배 피아노 반주 시작", "30년 넘게 이어 오는 자리")]
licenses = [("1999", "미용사 국가기술자격증", "한국산업인력공단", False),
            ("2004", "실기교사(미용) 자격증", "교육부장관", True),
            ("2009", "직업능력개발훈련교사 3급", "서울지방노동청", True),
            ("2010", "미용사 면허증", "대학 뷰티디자인과 졸업 · 경기도 안산시장", False),
            ("2026", "AI 융합교육전문가 1급", "한국AI교육협회", True),
            ("2026", "AI 활용 전문가 1급", "한국AI교육협회 · (사)청소년불씨운동", False),
            ("2026", "AI 미디어 아트 전문가 1급", "한국AI교육협회", False)]

def tl(title, items, tone):
    lis = "".join(f'<li><span class="when">{w}</span><b>{b}</b>{f"<span>{s}</span>" if s else ""}</li>' for w, b, s in items)
    return f'<div class="tlcol {tone}"><h3>{title}</h3><ol class="tl">{lis}</ol></div>'

about = phead("About", "OHARU 이수연 소개 · 경력", "본명 이수연 · 한국AI융합연구원 AI 연구원",
              "눈에 보이는 아름다움과 마음을 울리는 아름다움, 그 두 결을 이어 새로운 아름다움을 빚는 사람입니다.", "t-beige") + f'''
<section class="sec"><div class="in intro2">
 <div class="prose">
  <p>헤어디자이너와 메이크업 아티스트, 스타일리스트로 현장을 누볐고, 뷰티아카데미 강사와 메이크업 대회 심사위원을 지냈습니다. 이후 베트남 호치민에서 15년 동안 피아노를 가르치고 한인교회 예배 반주를 맡으며 음악으로 영역을 넓혔고, 웨딩과 돌잔치 헤어 · 메이크업으로 미용의 손도 놓지 않았습니다. 30년 넘게 이어 온 예배 반주는 지금도 제 음악의 뿌리입니다.</p>
  <p>지금은 한국AI융합연구원에서 AI 연구원으로 일하며 AI 융합 경영학 석사과정을 밟고 있습니다. 음악 작품과 아티스트 활동은 OHARU로, 교육과 공식 경력은 본명 이수연으로 이어 갑니다.</p>
  <div class="nowcard"><span class="when">현재 · 2026.03 —</span><b>한국AI융합연구원 AI 연구원</b><span>AI 융합 부서</span></div>
 </div>
 <figure class="vid">
  <video controls preload="none" poster="img/shorts-poster.webp" width="540" height="960"><source src="media/oharu-shorts.mp4" type="video/mp4"></video>
  <figcaption><b>30초로 보는 OHARU</b>음악 「하얀 겨울」 · OHARU 작곡 · 피아노 연주 · 소리를 켜고 보세요</figcaption>
 </figure>
</div></section>

<section class="sec tint-beige"><div class="in">
 <div class="head"><div><p class="lbl">Why music × beauty <span class="star">✦</span></p><h2>헤어 · 메이크업과 음악을 AI로 잇는 교육</h2><p class="psub">보이는 아름다움과 황홀한 사운드의 감동이 만나, 새로운 차원의 결을 만듭니다</p></div></div>
 <div class="bridge">
  <div class="side c1"><p class="lbl">보이는 감각</p><h3>헤어 · 메이크업</h3><ul><li>1999년 미용사 국가기술자격 취득, 헤어디자이너로 시작</li><li>12년+ 현장 · 교육 경력 · 실기교사(미용) 자격</li><li>세계뷰티콘테스트 메이크업 국제심사위원</li></ul></div>
  <div class="mid" aria-hidden="true">AI</div>
  <div class="side c2"><p class="lbl">들리는 감각</p><h3>음악</h3><ul><li>작사 · 작곡 · 편곡 · 피아노 연주</li><li>2025년 데뷔, 음반 5장 · 음원 8곡 발표</li><li>15년 개인 레슨, 30년 넘는 예배 반주</li></ul></div>
 </div>
 <blockquote class="thesis">사람의 손으로 빚은 작품에는 AI가 몇 초 만에 만든 결과물과는 다른 울림이 있습니다. 왜 자연스러운지, 왜 감동을 주는지, 왜 자꾸 떠오르는지, 왜 아름다운지. 그 다름을 알아보는 눈과 귀는 훈련으로 길러지는 감각입니다. 이 클래스는 잠들어 있던 그 감각을 깨우고, 나만의 고유한 결을 찾도록 돕습니다.</blockquote>
</div></section>

<section class="sec"><div class="in">
 <div class="head"><div><p class="lbl">Career <span class="star">✦</span></p><h2>학력과 경력</h2></div></div>
 <div class="tlgrid">{tl("학력", edu, "c1")}{tl("미용 경력", beauty_tl, "c2")}{tl("음악 경력", music_tl, "c5")}</div>
</div></section>

<section class="sec tint-sage"><div class="in">
 <div class="head"><div><p class="lbl">Licenses · Certifications <span class="star">✦</span></p><h2>미용사 · 직업훈련교사 · AI 교육 자격증</h2><p class="psub">가르칠 자격 · 미용과 직업훈련 교사 자격에, 생성형 AI 교육 자격을 더했습니다.</p></div></div>
 <div class="lics">''' + "".join(f'<div class="lic{" key" if k else ""}"><span class="when">{y}</span><b>{n}</b><span>{i}</span></div>' for y, n, i, k in licenses) + '''</div>
 <p class="note-s">굵은 테두리는 교육 자격입니다.</p>
</div></section>'''
page("about.html", "OHARU 소개 · 경력", "about.html", about)

# ---------- CLASSES ----------
ai = [("AI 기획 · 글쓰기", "ChatGPT와 Claude로 콘셉트를 잡고, 이야기와 가사의 뼈대를 세우고, 강의 · 홍보 글까지 쓰는 생성형 AI 활용법.", "ChatGPT · Claude", "AI 활용 전문가 1급, 한국AI융합연구원 AI 연구원"),
      ("AI 작사 · 작곡", "Suno AI로 가사와 멜로디의 초안을 만들고, 좋은 선율과 화성을 직접 골라내는 귀를 함께 훈련합니다.", "Suno AI", "OHARU 싱글 4장 · EP 1장, clickply 앨범 4장 · 싱글 1장(총 95곡) 작사 · 작곡 · 총괄 프로듀서"),
      ("AI 음악 편곡 · 프로듀싱", "AI가 만든 초안을 악기 구성, 그루브, 사운드 질감까지 사람의 귀로 다듬어 완성도를 높입니다.", "Suno AI · Logic Pro", "작곡 · 편곡 · 피아노 · 음악 프로듀싱, 15년 피아노 교육"),
      ("AI 뷰티 비주얼 연출", "AI 이미지 속 인물의 헤어 · 메이크업 · 의상 · 조명을 자연스럽게 연출하는 프롬프트 설계.", "이미지 생성 AI", "헤어디자이너 · 메이크업 아티스트 현장, 메이크업 대회 심사위원"),
      ("AI 이미지 · 영상 제작", "앨범 커버, 뮤직비주얼, 유튜브 썸네일과 숏폼 영상을 AI로 만들고 편집하는 법.", "이미지 생성 AI · CapCut", "앨범 커버 · 썸네일 직접 제작, AI 미디어 아트 전문가 1급"),
      ("AI 음원 발매 · 채널 운영", "완성한 음악을 음원 사이트에 유통하고, 플레이리스트 채널을 기획해 청취자를 만나는 법.", "DistroKid · YouTube Studio", "DistroKid 발매, clickply · parisoldpop 채널 운영")]
human = [("피아노 레슨", "학습자의 수준과 특성에 맞춘 실기 지도, 음악 기초와 표현력 향상.", "호치민 피아노 개인 강사 15년", "c2", ""),
         ("반주법 레슨", "예배 · 찬양 반주, 코드 반주와 흐름에 맞는 연주를 익히는 실전 반주법.", "30년 넘는 예배 반주, 한인교회 메인 반주자", "c5", ""),
         ("헤어 · 메이크업 연출법", "업스타일과 메이크업 연출을 현장 감각 그대로 배우는 실기 강의.", "헤어디자이너 · 웨딩 · 방송 분장 현장, 뷰티아카데미 강사", "c1", ""),
         ("미용 자격증반 강사", "학원과 연계해 미용사 자격증 취득을 준비하는 자격증반 수업을 맡습니다.", "실기교사(미용), 직업능력개발훈련교사, 직업전문학교 전임강사", "c5", "학원 연계")]
ai_cards = "".join(f'<article class="course c1"><span class="cn">{i:02d}</span><h3>{t}</h3><p>{d}</p><p class="ctools">{tools}</p><p class="base"><b>경력 근거</b>{b}</p></article>' for i, (t, d, tools, b) in enumerate(ai, 1))
hu_cards = "".join(f'<article class="course {c}"><span class="cn">{i:02d}{" · " + x if x else ""}</span><h3>{t}</h3><p>{d}</p><p class="base"><b>경력 근거</b>{b}</p></article>' for i, (t, d, b, c, x) in enumerate(human, 1))
steps = re.search(r'<ol class="steps">.*?</ol>', home, re.S).group(0)
classes = phead("Classes · AI × Human Touch", "AI 음악 · 영상 강의와 피아노 · 메이크업 레슨", "AI와 함께 가르치고, 사람의 손으로 전합니다",
                "생성형 AI로 음악 · 영상 · 비주얼을 만드는 AI 강의와, 직접 손으로 가르치는 휴먼터치 강의를 함께 엽니다. 모든 강의는 현장에서 쌓은 경력 위에서 설계됩니다.", "t-sage") + f'''
<section class="sec"><div class="in">
 <div class="track-h"><span class="tn c1">Track 01</span><div><h2>AI 강의</h2><p class="psub">기획부터 작곡, 비주얼, 영상, 발매까지. 창작의 모든 단계를 각각의 강의로 엽니다. 필요한 분야만 골라 들을 수 있습니다.</p></div></div>
 <div class="courses three">{ai_cards}</div>
</div></section>
<section class="sec tint-sage"><div class="in">
 <div class="track-h"><span class="tn c2">Track 02</span><div><h2>휴먼터치 강의</h2><p class="psub">손끝의 감각은 사람이 사람에게 전합니다. 오랜 현장 경험으로 직접 가르치는 강의입니다.</p></div></div>
 <div class="courses four">{hu_cards}</div>
 <p class="class-note">강의 일정, 기관 출강, 학원 연계는 개별 상담으로 맞춤 구성합니다. 강사 · 교육기관을 위한 AI 수업 설계 과정도 함께 운영합니다.</p>
</div></section>
<section class="sec proc"><div class="in">
 <div class="ptitle"><h2>나만의 결을 찾는 수업 과정</h2></div>
 {steps}
</div></section>'''
page("classes.html", "OHARU 강의", "classes.html", classes)

# ---------- WORKS ----------
oharu = [("2025.10.17", "Delightful Piano Album", "연주곡", "EP · 피아노 연주 음반 · 봄 바람 / 비 오는 여름 밤 / 가을이 오는 소리 / 하얀 겨울", "#C9B8D8", "#8E9C84",
          [("멜론", "https://www.melon.com/album/detail.htm?albumId=12164857"), ("지니", "https://www.genie.co.kr/detail/albumInfo?axnm=86839081"), ("벅스", "https://music.bugs.co.kr/album/20762082"), ("FLO", "https://www.music-flo.com/detail/album/444550107/albumtrack"), ("Apple Music", "https://music.apple.com/kr/album/1846591192"), ("Spotify", "https://open.spotify.com/album/20AiRHW9q6j4F2Ht48CiPH"), ("YouTube", "https://www.youtube.com/watch?v=Mk0rkks14VU")]),
         ("2025.06.19", "Homesick", "연주곡", "Single", "#B9A27A", "#5B6950",
          [("멜론", "https://www.melon.com/album/detail.htm?albumId=11859678"), ("지니", "https://www.genie.co.kr/detail/albumInfo?axnm=86399312"), ("벅스", "https://music.bugs.co.kr/album/20733700"), ("FLO", "https://www.music-flo.com/detail/album/439458983/albumtrack"), ("Apple Music", "https://music.apple.com/kr/album/1821516536"), ("Spotify", "https://open.spotify.com/album/1Y4wcMbVb7haeuY00Oo1iw"), ("YouTube", "https://www.youtube.com/watch?v=X6Rz4mTkB6w")]),
         ("2025.05.20", "그리운 날엔", "보컬곡", "Single · Feat. 이지연", "#E8C9D9", "#A88BB8",
          [("멜론", "https://www.melon.com/album/detail.htm?albumId=11812121"), ("지니", "https://www.genie.co.kr/detail/albumInfo?axnm=86281919"), ("벅스", "https://music.bugs.co.kr/album/20726790"), ("FLO", "https://www.music-flo.com/detail/album/438163089/albumtrack"), ("Apple Music", "https://music.apple.com/kr/album/1815325889"), ("Spotify", "https://open.spotify.com/album/3ClSuacvun0QXXTAzRdzqY"), ("YouTube", "https://www.youtube.com/watch?v=fgj59o41Y-s")]),
         ("2025.04.21", "그래도 괜찮아", "보컬곡", "Single · Feat. 하준", "#9FB09A", "#263B2C",
          [("멜론", "https://www.melon.com/album/detail.htm?albumId=11781400"), ("지니", "https://www.genie.co.kr/detail/albumInfo?axnm=86183214"), ("벅스", "https://music.bugs.co.kr/album/20720261"), ("FLO", "https://www.music-flo.com/detail/album/436797227/albumtrack"), ("Apple Music", "https://music.apple.com/kr/album/1809666266"), ("Spotify", "https://open.spotify.com/album/67UCmZJqC0raUxIgkkbhc0"), ("YouTube", "https://www.youtube.com/watch?v=9aiK3wwEnic")]),
         ("2025.03.26", "너는 별이야", "보컬곡", "Single · 데뷔 · Feat. 이지연", "#D9C3EA", "#7C6A93",
          [("멜론", "https://www.melon.com/album/detail.htm?albumId=11750897"), ("지니", "https://www.genie.co.kr/detail/albumInfo?axnm=86101022"), ("벅스", "https://music.bugs.co.kr/album/20713679"), ("바이브", "https://vibe.naver.com/album/33465776"), ("FLO", "https://www.music-flo.com/detail/album/435677439/albumtrack"), ("YouTube", "https://www.youtube.com/watch?v=ycKPTGjtTIo")])]
oharu_artist = [("멜론", "https://www.melon.com/artist/timeline.htm?artistId=4170391"), ("지니", "https://www.genie.co.kr/detail/artistInfo?xxnm=82830570"), ("벅스", "https://music.bugs.co.kr/artist/20232361"), ("Apple Music", "https://music.apple.com/kr/artist/1809666267"), ("Spotify", "https://open.spotify.com/artist/47AE9ibGMnjhErPM3VonxE"), ("YouTube Music", "https://www.youtube.com/channel/UC7FKnoXmpd3EP7lbI2fbrqw"), ("YouTube 채널", "https://www.youtube.com/@%EC%98%A4%ED%95%98%EB%A3%A8-oharu")]
click = [("2026.06.26", "Lucky Start", "앨범 · 35곡", [("Spotify", "https://open.spotify.com/album/6tKr1p4u14UfRLoVvSHbOV"), ("Apple Music", "https://music.apple.com/kr/album/6785040134"), ("YouTube Music", "https://www.youtube.com/playlist?list=OLAK5uy_mJ4N4u2eXR10wWotOBwN6OfxBpr9eq3k0")]),
         ("2026.06.26", "One Summer Day", "앨범 · 35곡", [("Spotify", "https://open.spotify.com/album/7c9ehIWvTnUmlazk0WZ9L2"), ("Apple Music", "https://music.apple.com/kr/album/6784946961"), ("YouTube Music", "https://www.youtube.com/playlist?list=OLAK5uy_l9Xp0G2G4WN26-ffvMg3iJx81MG9kqUDQ")]),
         ("2026.06.13", "My Ladylove", "앨범 · 10곡", [("Spotify", "https://open.spotify.com/album/2bTfEX0wkVnWtdfv1BWGvp"), ("Apple Music", "https://music.apple.com/kr/album/6779865914"), ("YouTube Music", "https://www.youtube.com/playlist?list=OLAK5uy_nhwKic_LmI5ny0ntLkj3U7y722V66Ccic")]),
         ("2026.05.05", "Disconnected", "앨범 · 14곡", [("Spotify", "https://open.spotify.com/album/27cLlNJBGjDHLLbe6KsUup"), ("Apple Music", "https://music.apple.com/kr/album/6766363602"), ("YouTube Music", "https://www.youtube.com/playlist?list=OLAK5uy_nLquYua4kPKDPSEGsmUzC-pJscEgvuMLk")]),
         ("2026.05.04", "Playlist Breakup", "싱글 · 1곡", [("Spotify", "https://open.spotify.com/album/76pZawmgEh7ETAu2l7BgZ7"), ("Apple Music", "https://music.apple.com/kr/album/6766735673"), ("YouTube Music", "https://www.youtube.com/playlist?list=OLAK5uy_kNLJge9ct_s2mpvZjigZ4xoeemmHZVWZA")])]
click_artist = [("Spotify", "https://open.spotify.com/artist/5Vg7WxOTaKLDhpAdlCWpAB"), ("Apple Music", "https://music.apple.com/kr/artist/clickply/1896198416"), ("YouTube Music", "https://www.youtube.com/channel/UCF4u7FjcYouOwxJNv123Ngw"), ("YouTube 채널", "https://www.youtube.com/@clickply")]
teach = [("2011", "일산 SBS 뷰티아카데미", "업스타일 · 메이크업 강사"), ("2010", "아뜰리에 뷰티아카데미(안양)", "메이크업 강사"), ("2010", "MBC 뷰티스쿨(안양)", "인증강사 자격증반 특강"), ("2009–10", "안산미용직업전문학교", "헤어 · 스타일리스트반 전임강사"), ("2007–08", "성남 성보정보고등학교", "특기적성(미용) 강사"), ("2007", "아름다운사람들 뷰티스쿨(안양)", "헤어연구반 강사"), ("2006–10", "아름다운사람들 뷰티스쿨(영등포)", "메이크업 강사"), ("2004–06", "안산공과대학 뷰티디자인과", "조교")]
field = [("2011–26", "베트남 호치민", "웨딩 · 돌잔치 출장 헤어 · 메이크업"), ("2010", "KTV 국회방송 분장실", "헤어 · 메이크업"), ("2008–11", "CCM 가수 하준", "스타일리스트 · 메이크업"), ("2007–08", "웨딩 노블레스", "웨딩 헤어 · 메이크업"), ("2006", "최가을 헤어드레서", "메이크업 실장"), ("2004–08", "CCM 그룹 마르지않는 샘 MINISTRY", "스타일리스트"), ("2003", "연극 「버지니아 그레이스의 초상」 「등신과 머저리」", "분장"), ("2000–02", "세광미용실", "헤어디자이너"), ("1999–00", "Y헤어", "헤어 실무")]
judge = [("2010", "백대미용인대상 · 뉴 헤어라인 발표회 작품상", "국제미용뉴스사"), ("2008", "서울뷰티콘테스트", "심사위원"), ("2008", "제5회 세계뷰티콘테스트", "국제심사위원(메이크업)"), ("2008", "세계뷰티콘테스트", "메이크업 심사위원"), ("2008", "한국메이크업전문가협회", "감독 · 심사위원 인증, 공로패"), ("2007–11", "한국메이크업전문가협회", "운영위원 · 자격시험 감독위원")]
design = [("2025.04", "하준 〈Jehovah shalom〉", "음반 디자인"), ("2025.03", "하준 2집 수록곡 진주 〈Jehovah Rapha〉", "Design & Animation · 뮤직비디오 포함"), ("2021.12", "하준 〈임마누엘〉", "Illustration & Design")]

def ledger(label, title, sub, rows, tone):
    lis = "".join(f'<li><span class="when">{y}</span><div><b>{a}</b><small>{b}</small></div></li>' for y, a, b in rows)
    return f'<article class="ledger {tone}"><p class="lbl">{label}</p><h3>{title}</h3><p class="lsub">{sub}</p><ul>{lis}</ul></article>'

def orow(d, t, kind, desc, a, b, ls):
    return f'''<div class="orow"><div class="mini" style="--a:{a};--b:{b}" aria-hidden="true"><i></i><span></span><b class="nt">♪</b><b class="nt">♫</b><b class="nt">♪</b></div>
 <div class="ometa"><time>{d}</time><h3>{t}</h3><p><span class="ktag{" v" if kind == "보컬곡" else ""}">{kind}</span>{desc}</p><p class="listen">{links(ls)}</p></div></div>'''

works = phead("Works · Discography", "OHARU 음원과 Suno AI 음악 작품", "가르치기 전에, 먼저 만들었습니다",
              f'음악 작품은 오하루(OHARU)라는 이름으로 발표합니다. <a href="{LIVE}/oharu.html" target="_blank" rel="noopener">작곡가 오하루 프로필 보기</a>', "t-beige") + f'''
<section class="sec"><div class="in made">
 <div class="made-lead"><p class="lbl">One-person production <span class="star">✦</span></p><h2 class="mk"><span>프로듀싱부터</span><span>자켓 디자인까지,</span><span>전 과정을</span><span>직접 만들었습니다.</span></h2><p>OHARU의 음반 5장, 음원 8곡은 기획과 작곡, 편곡, 연주, 앨범 자켓까지 한 사람의 손으로 완성했습니다. 보컬곡은 피처링 가수와 함께했습니다.</p></div>
 <div class="rolecard c1"><p class="lbl">연주곡 · Instrumental</p><h3>Delightful Piano Album<br>Homesick</h3><ol><li>프로듀서</li><li>작곡</li><li>편곡</li><li>피아노 연주</li><li>자켓 디자인</li></ol></div>
 <div class="rolecard c2"><p class="lbl">보컬곡 · Vocal</p><h3>그리운 날엔<br>그래도 괜찮아<br>너는 별이야</h3><ol><li>프로듀서</li><li>작사</li><li>작곡</li><li>편곡</li><li>피아노</li><li>신디사이저</li><li>자켓 디자인</li></ol></div>
</div></section>
<section class="sec tint-beige"><div class="in">
 <div class="head"><div><p class="lbl">Discography · OHARU <span class="star">✦</span></p><h2>OHARU 음원</h2></div></div>
 <div class="olist">{"".join(orow(*o) for o in oharu)}</div>
 <p class="artist"><span>OHARU 아티스트 페이지</span>{links(oharu_artist)}</p>
</div></section>
<section class="sec"><div class="in">
 <div class="head"><div><p class="lbl">Discography · clickply <span class="star">✦</span></p><h2>clickply 발매 앨범 <span class="aitag">Suno AI 활용</span></h2><p class="psub">Suno AI를 활용해 작사 · 작곡한 칠 힙합 · 팝랩 음악입니다. 작사 · 작곡과 총괄 프로듀서를 맡아 장르와 곡의 방향을 기획하고, 완성된 곡을 선별해 DistroKid로 해외 음원 사이트에 발매했습니다. 피아노로 직접 작곡하고 연주한 OHARU 작품과는 제작 방식을 구분해 소개합니다.</p></div></div>
 <div class="clist">''' + "".join(f'<div class="crow"><img class="ccov" src="img/cp-{t.lower().replace(" ","-")}.webp" width="360" height="360" loading="lazy" alt="clickply 《{t}》 앨범 자켓"><time>{d}</time><div><h3>{t}</h3><p>{k}</p><p class="listen">{links(ls)}</p></div><p class="credit">작사 · 작곡 · 총괄 프로듀서<br>Suno AI 활용</p></div>' for d, t, k, ls in click) + f'''</div>
 <p class="artist"><span>clickply 아티스트 페이지</span>{links(click_artist)}</p>
</div></section>
<section class="sec tint-sage"><div class="in">
 <div class="head"><div><p class="lbl">YouTube <span class="star">✦</span></p><h2>운영하는 유튜브 채널</h2></div></div>
 <div class="chs">
  <div class="ch c5"><p class="lbl">Artist channel</p><h3>오하루 OHARU</h3><p>OHARU의 곡과 피아노, 그림이 쌓이는 아티스트 채널.</p><a class="btn" href="https://www.youtube.com/@%EC%98%A4%ED%95%98%EB%A3%A8-oharu" target="_blank" rel="noopener">@오하루-oharu 채널 보기</a></div>
  <div class="ch c2"><p class="lbl">Playlist</p><h3>clickply</h3><p>칠 힙합, 팝랩, R&amp;B. 드라이브와 카페, 도시의 하루에 어울리는 그루브.</p><a class="btn" href="https://www.youtube.com/@clickply" target="_blank" rel="noopener">@clickply 채널 보기</a></div>
  <div class="ch c1"><p class="lbl">Playlist</p><h3>parisoldpop</h3><p>샹송과 빈티지 올드팝. 파리의 카페와 비 오는 창가에서 이어지는 사랑과 추억의 이야기.</p><a class="btn" href="https://www.youtube.com/@parisoldpop" target="_blank" rel="noopener">@parisoldpop 채널 보기</a></div>
 </div>
</div></section>
<section class="sec"><div class="in">
 <div class="head"><div><p class="lbl">Design credits <span class="star">✦</span></p><h2>음반 디자인 · 애니메이션</h2><p class="psub">다른 아티스트의 음반에 디자인으로 참여한 작업입니다.</p></div></div>
 <ul class="dlist">''' + "".join(f'<li class="c1"><span class="when">{y}</span><b>{a}</b><span>{b}</span></li>' for y, a, b in design) + f'''</ul>
</div></section>
<section class="sec tint-beige" id="beauty"><div class="in">
 <div class="head"><div><p class="lbl">Hair · Makeup career · 1999 – 2011 <span class="star">✦</span></p><h2>헤어 · 메이크업 경력: 강의 · 현장 · 심사</h2><p class="psub">손으로 아름다움을 창조하고, 눈으로 그 아름다움을 심사하다 · 헤어디자이너로 시작해 방송과 공연 무대를 거쳤고, 미용 교육기관의 강단과 메이크업 대회의 심사석까지, 아름다움이 피어나는 현장을 두루 지나왔습니다.</p></div></div>
 <div class="ledgers">{ledger("Teaching", "강단", "고등학교 · 직업전문학교 · 뷰티아카데미 강사, 대학 조교", teach, "c2")}{ledger("Field", "현장", "헤어살롱 · 웨딩 · 방송 · 공연, 아티스트 스타일링", field, "c1")}{ledger("Judging · Awards", "심사 · 협회", "메이크업 대회 심사와 자격시험 감독", judge, "c5")}</div>
</div></section>'''
page("works.html", "OHARU 작품 · 경력", "works.html", works)

# ---------- NOTES ----------
CATS = ["AI 뉴스 브리핑", "AI 활용 노하우", "AI 음악 만들기", "뷰티 × AI", "반주 · 피아노 × AI", "AI 시대의 창작과 교육"]
CI = {c: i + 1 for i, c in enumerate(CATS)}
latest = [("ai-news-2026-11-4", "12월 달력 앞에 놓인 AI 소식 아이콘 카드 다섯 장", CATS[0], "2026.11.30", "이번 주 AI 소식 5가지", "2026년 11월 넷째 주, 12월 챗GPT·코덱스 사용량 통합, 제미나이 기록 유지·학습 끄기, 클로드 앱 설치, 네이버·카카오 AI 에이전트, 수노 할인까지 정리합니다."),
          ("gemini-tasks-free", "AI 로봇에게 일을 맡기고 쉬는 뒷모습", CATS[1], "2026.11.23", "제미나이 태스크 무료로 쓰는 법, 무엇을 맡길 수 있나", "한국에서도 무료가 된 제미나이 태스크의 조건, 시작 순서, 미국 먼저인 기능, 결제·개인정보 주의점을 정리합니다."),
          ("suno-visuals", "노트북 화면의 앨범 커버·영상 장면·음파", CATS[2], "2026.11.23", "수노(Suno) Visuals, 내 노래로 15초 영상 만드는 법", "노래로 15초 영상·가사 영상·앨범 아트를 만드는 순서, 따로 드는 Visuals 크레딧과 저작권 장치를 수노 공식 발표 기준으로 정리합니다."),
          ("ai-skin-analysis", "조명에 따라 점수가 달라지는 피부 분석 화면", CATS[3], "2026.11.23", "AI 피부 분석 앱, 어디까지 믿을 수 있나", "피부 점수가 보는 항목, 식약처 기준으로 본 의료기기와 관리 앱의 경계, 결과가 흔들리는 이유와 잘 쓰는 법을 정리합니다."),
          ("sheet-music-omr", "종이 악보가 디지털 악보로 바뀌는 노트북 화면", CATS[4], "2026.11.23", "PDF 악보를 편집할 수 있는 악보로, AI 악보 인식(OMR) 정리", "뮤즈스코어 PDF 가져오기·오디베리스·플레이스코어 2·사운드슬라이스 비교와 변환 순서, 검수·저작권 주의점을 정리합니다."),
          ("ai-copyright-registration", "AI가 만든 부분은 빠지고 사람이 만든 부분만 등록되는 저작권 등록증", CATS[5], "2026.11.23", "저작권 등록할 때 AI 사용을 밝히게 된다, 창작자가 알아둘 것", "문체부의 AI 사용 명시 추진과 지금 등록 기준, 사람이 기여한 부분만 보호되는 원칙, 창작 기록 남기는 법을 정리합니다.")]
past = [("ai-news-2026-11-3", CATS[0], "이번 주 AI 소식 5가지 (11월 셋째 주)", "2026.11.23"), ("ai-news-2026-11-2", CATS[0], "이번 주 AI 소식 5가지 (11월 둘째 주)", "2026.11.16"),
        ("ai-content-festival-2026", CATS[0], "AI 콘텐츠 페스티벌 2026으로 본 AI 창작의 흐름", "2026.11.13"), ("ai-news-2026-11-1", CATS[0], "이번 주 AI 소식 5가지 (11월 첫째 주)", "2026.11.07"),
        ("gemini-plans-2026", CATS[1], "제미나이 요금제 비교, 11월 13일 이후 무엇을 고를까", "2026.11.07"), ("suno-cover-extend", CATS[2], "수노(Suno) 커버·익스텐드, 내 곡을 바꾸고 이어 만드는 법", "2026.11.07"),
        ("ai-virtual-makeup", CATS[3], "AI 가상 메이크업 앱, 어디까지 믿을 수 있나", "2026.11.07"), ("christmas-worship-accompaniment", CATS[4], "성탄 찬양 반주 준비, 코드 진행과 편곡 아이디어", "2026.11.07"),
        ("youtube-ai-monetization", CATS[5], "유튜브 AI 콘텐츠, 수익 정책 어디까지 알아야 하나", "2026.11.07"), ("robotworld-2026", CATS[0], "로보월드 2026으로 본 휴머노이드·피지컬 AI 5가지", "2026.11.06"),
        ("aiot-week-2026", CATS[0], "AIoT 위크 코리아 2026으로 본 피지컬 AI 5가지", "2026.11.03"), ("ai-news-2026-10-5", CATS[0], "이번 주 AI 소식 5가지 (10월 다섯째 주)", "2026.10.31"),
        ("pickle-ai-agent", CATS[1], "휴대폰 속 AI 비서 피클, 인스팅트와 무엇이 다른가", "2026.10.31"), ("ai-news-2026-10-4", CATS[0], "이번 주 AI 소식 5가지 (10월 넷째 주)", "2026.10.26"),
        ("gemini-gems-to-skills", CATS[1], "제미나이 Gems가 스킬로 바뀐다, 미리 할 일", "2026.10.26"), ("suno-styles", CATS[2], "수노(Suno) Styles 칸, 이렇게 쓰면 곡이 달라진다", "2026.10.26"),
        ("ai-hairstyle-simulation", CATS[3], "AI 헤어스타일 시뮬레이션, 미용실 가기 전에 알아 둘 것", "2026.10.26"), ("worship-transpose", CATS[4], "찬양 반주 조옮김, 트랜스포즈 버튼과 악보 프로그램 쓰는 법", "2026.10.26"),
        ("music-education-ai", CATS[5], "음악 교육 현장의 AI 도구, 지금 어디까지 왔나", "2026.10.26"), ("ai-news-2026-10-3", CATS[0], "이번 주 AI 소식 5가지 (10월 셋째 주)", "2026.10.21"),
        ("chatgpt-gemini-claude", CATS[1], "챗GPT·제미나이·클로드, 무엇을 쓸까", "2026.10.21"), ("suno-lyrics", CATS[2], "수노(Suno) AI로 작사부터 시작하는 법", "2026.10.21"),
        ("personal-color", CATS[3], "퍼스널컬러 진단, 받기 전에 알아 둘 것과 AI 활용법", "2026.10.21"), ("worship-chord-progressions", CATS[4], "찬양 반주 코드 진행, 초보가 먼저 익힐 5가지", "2026.10.21"),
        ("ai-music-copyright", CATS[5], "AI로 만든 노래의 저작권, 지금 어디까지 왔나", "2026.10.21")]
allnotes = [(s, c, t, d) for s, _, c, d, t, _ in latest] + past
counts = {c: sum(1 for n in allnotes if n[1] == c) for c in CATS}
chips = '<button type="button" class="fchip on" data-c="0">전체 <b>' + str(len(allnotes)) + '</b></button>' + "".join(f'<button type="button" class="fchip c{CI[c]}" data-c="{CI[c]}"><i></i>{c} <b>{counts[c]}</b></button>' for c in CATS)
cards = "".join(f'<a class="note c{CI[c]}" data-c="{CI[c]}" href="{LIVE}/notes/{s}.html" target="_blank" rel="noopener"><img src="img/note-{s}-768.webp" width="768" height="512" loading="lazy" alt="{a}"><div class="meta"><span>{c}</span><span>{d}</span></div><h3>{t}</h3><p class="nsum">{sm}</p></a>' for s, a, c, d, t, sm in latest)
rows = "".join(f'<li class="c{CI[c]}" data-c="{CI[c]}"><a href="{LIVE}/notes/{s}.html" target="_blank" rel="noopener"><span class="cat"><i></i>{c}</span><span class="t">{t}</span><time>{d}</time></a></li>' for s, c, t, d in allnotes)
notes = phead("결 고운 하루 노트", "AI · 음악 · 뷰티 자료실", "공식 자료로 확인해 정리하는 근거 노트",
              "AI 소식과 활용법, 그리고 음악 · 뷰티 · 반주 현장의 AI 정보를 공식 자료로 확인해 정리합니다. 카드나 제목을 누르면 노트 전문을 읽을 수 있습니다.", "t-sage") + f'''
<section class="sec"><div class="in">
 <div class="chips" role="group" aria-label="노트 분야">{chips}</div>
 <h2 class="sub-h">분야별 최신 노트</h2>
 <div class="notes" id="noteCards">{cards}</div>
 <div class="plist-h"><h2 class="sub-h">전체 노트 목록</h2><span id="cnt">{len(allnotes)}편</span></div>
 <ol class="plist" id="noteList">{rows}</ol>
</div></section>'''
NOTES_JS = '''<script>
{
 const chips=[...document.querySelectorAll('.fchip')],items=[...document.querySelectorAll('#noteCards .note,#noteList li')],cnt=document.getElementById('cnt');
 chips.forEach(ch=>ch.addEventListener('click',()=>{
  chips.forEach(x=>x.classList.toggle('on',x===ch));
  const c=ch.dataset.c;let n=0;
  items.forEach(it=>{const show=c==='0'||it.dataset.c===c;it.hidden=!show;if(show&&it.tagName==='LI')n++});
  cnt.textContent=n+'편';
 }));
}
</script>'''
page("notes.html", "결 고운 하루 노트", "notes.html", notes, NOTES_JS)

# ---------- CONTACT ----------
contact = phead("Contact", "강의 · 레슨 문의하기", "남겨 주신 이메일로 답장드립니다",
                "AI 음악 · 영상 강의, 피아노 · 반주 레슨, 헤어 · 메이크업 강의에 대해 궁금한 점을 남겨 주세요.", "t-beige") + '''
<section class="sec"><div class="in ctgrid">
 <form class="cform" id="cform" name="contact" method="POST" action="/thanks" data-netlify="true" netlify-honeypot="bot-field">
  <input type="hidden" name="form-name" value="contact">
  <input type="hidden" name="subject" value="[결 고운 하루] 홈페이지 문의가 도착했습니다">
  <p class="hp"><label>이 칸은 비워 두세요 <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
  <div class="row2">
   <label for="f-name">이름<input id="f-name" type="text" name="name" required autocomplete="name" placeholder="성함 또는 기관명"></label>
   <label for="f-email">답장 받을 이메일<input id="f-email" type="email" name="email" required autocomplete="email" placeholder="name@example.com"></label>
  </div>
  <label for="f-topic">문의 분야<select id="f-topic" name="topic" required><option value="">선택해 주세요</option><option>AI 음악 · 영상 강의</option><option>피아노 · 반주 레슨</option><option>헤어 · 메이크업 강의</option><option>협업 · 기타</option></select></label>
  <label for="f-msg">문의 내용<textarea id="f-msg" name="message" required placeholder="강의 대상, 인원, 희망 일정 등을 적어 주시면 더 정확히 안내드릴 수 있습니다."></textarea></label>
  <label class="agree" for="f-agree"><input id="f-agree" type="checkbox" name="agree" value="동의" required><span>문의 답변을 위해 이름과 이메일을 수집하며, 답변 후 지체 없이 파기합니다. 이에 동의합니다.</span></label>
  <button class="btn" type="submit">문의 보내기 <span aria-hidden="true">→</span></button>
  <p class="fmsg" id="fmsg" role="status"></p>
 </form>
 <aside class="topics">
  <h2 class="sub-h">이런 문의를 받습니다</h2>
  <ul>
   <li class="c1"><b>AI 음악 · 영상 강의</b><span>기획 · 작사 · 작곡 · 편곡 · 이미지 · 영상 · 발매까지 6개 강의</span></li>
   <li class="c2"><b>피아노 · 반주 레슨</b><span>피아노 실기, 예배 · 찬양 반주법</span></li>
   <li class="c5"><b>헤어 · 메이크업 강의</b><span>업스타일 · 메이크업 연출, 학원 연계 미용 자격증반</span></li>
   <li class="c1"><b>협업 · 기타</b><span>기관 출강, 강사 · 교육기관을 위한 AI 수업 설계</span></li>
  </ul>
  <p class="note-s">전화번호와 이메일 주소는 공개하지 않습니다. 양식으로 남겨 주시면 메일로 답장드립니다.</p>
 </aside>
</div></section>'''
CONTACT_JS = '''<script>
{
 const f=document.getElementById('cform'),m=document.getElementById('fmsg');
 f.addEventListener('submit',e=>{e.preventDefault();m.textContent='미리보기 화면이라 실제로 전송되지는 않습니다. 실제 홈페이지에서는 이 양식이 메일로 도착합니다.'});
}
</script>'''
page("contact.html", "OHARU 문의하기", "contact.html", contact, CONTACT_JS)

# ---------- HOME: link to pages ----------
for a, b in [('href="#about">소개', 'href="about.html">소개'), ('href="#classes">강의', 'href="classes.html">강의'), ('href="#works">작품 · 경력', 'href="works.html">작품 · 경력'),
             ('href="#notes">노트', 'href="notes.html">노트'), ('href="#contact">문의', 'href="contact.html">문의'), ('class="cta-s" href="#contact"', 'class="cta-s" href="contact.html"'),
             ('class="more" href="#classes"', 'class="more" href="classes.html"'), ('class="more" href="#about"', 'class="more" href="about.html"'),
             ('class="more" href="#works"', 'class="more" href="works.html"'), ('class="more" href="#notes"', 'class="more" href="notes.html"'),
             ('class="btn light" href="#contact"', 'class="btn light" href="contact.html"'), ('class="btn line" href="#works"', 'class="btn line" href="works.html"'),
             ('class="btn" href="#classes"', 'class="btn" href="classes.html"')]:
    home = home.replace(a, b)
home = re.sub(r'<a class="cls([^"]*)" href="#classes"', r'<a class="cls\1" href="classes.html"', home)
home = home.replace('<a class="album" href="#works"', '<a class="album" href="works.html"')
for s, *_ in latest:
    home = re.sub(r'(<a class="note c\d") href="#notes"(><img src="img/note-' + re.escape(s) + ')', r'\1 href="' + LIVE + '/notes/' + s + r'.html" target="_blank" rel="noopener"\2', home)
home = home.replace('<a class="mono" href="#top">O<small>', '<a class="mono" href="index.html">O<small>')
(ROOT / "index.html").write_text(home)
print("built")
