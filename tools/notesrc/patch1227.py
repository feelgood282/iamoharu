# 2026-12-27 보강: 2편 예고 내용에 맞춘 장 추가 (gen1221.py로 만든 json 위에 덧붙임. gen1221.py를 다시 돌리면 이 파일도 다시 실행할 것)
import json
P='/home/claude/iamoharu/tools/notesrc/'
def load(s): return json.load(open(P+s+'.json'))
def save(n): json.dump(n,open(P+n['slug']+'.json','w'),ensure_ascii=False,indent=1)
def dates(n): n['dates']=n['dates'].replace('작성 2026.12.20','작성 2026.12.20 · 보강 2026.12.27')

# ── 수노 v6.1 ─────────────────────────────
n=load('suno-v6-1'); dates(n)
n['body']+='''

<h2>6. v6.1로 곡 만들 때 지시 넣는 법</h2>
<p>수노 릴리스 노트 기준으로 v6.1은 세부 지시를 더 잘 따르도록 나아졌습니다. 그래서 무엇을 어느 칸에 쓰느냐가 결과를 더 크게 좌우합니다.</p>
<ul>
  <li><b>Styles 칸</b>: 곡 전체의 소리를 씁니다. 장르, 빠르기, 중심 악기, 보컬 느낌, 분위기 순서로 짧게 적습니다. 칸 사용법은 <a href="suno-styles.html">수노 Styles 칸 쓰는 법</a> 노트에 정리했습니다.</li>
  <li><b>Lyrics 칸</b>: 부를 가사와 [Verse], [Chorus] 같은 대괄호 구간 표시만 씁니다. 소리 설명을 가사 칸에 섞으면 가사로 불리기 쉽습니다.</li>
  <li><b>Exclude Styles</b>: 빼고 싶은 악기나 느낌은 Styles에 "없이"라고 쓰기보다 이 칸에 따로 적습니다.</li>
  <li><b>커뮤니티 가이드 기준</b>: 앞에 쓴 말이 더 크게 반영되고, 태그를 너무 많이 넣으면 서로 부딪혀 흐려진다는 경험담이 많습니다. 5~8개 안팎으로 시작해 한 번에 한 가지씩 바꿔 비교하는 방법이 흔히 쓰입니다.</li>
</ul>
<p>찬양·수업용 예(작성자 해석): Styles에 "따뜻한 어쿠스틱 워십, 느린 6/8박자, 피아노와 현악, 부드러운 여성 보컬, 잔잔하게 커지는 후렴"처럼 쓰고, 드럼이 세게 들어오는 게 싫다면 Exclude Styles에 "heavy drums"를 넣습니다.</p>

<h2>7. 유료 요금제에서 확인할 점</h2>
<p>v6.1과 v6.1-wild는 모든 유료 요금제에서 쓸 수 있습니다(수노 릴리스 노트 기준). 요금제마다 크레딧뿐 아니라 내려받을 수 있는 곡 수가 다르니 함께 봐야 합니다.</p>
<div class="tbl"><table>
<tr><th>요금제</th><th>크레딧·다운로드</th><th>상업적 이용</th></tr>
<tr><td>Free</td><td>하루 50크레딧, 월 다운로드 없음, 무료 모델</td><td>안 됨</td></tr>
<tr><td>Pro</td><td>월 2,500크레딧, 월 20곡 다운로드</td><td>됨(새로 만든 곡)</td></tr>
<tr><td>Premier</td><td>월 10,000크레딧, 월 60곡 다운로드, Suno Studio 포함</td><td>됨(새로 만든 곡)</td></tr>
</table></div>
<ul>
  <li><b>가격</b>: 수노 요금 페이지에는 연간 결제 기준 Pro 월 8달러, Premier 월 24달러로 나옵니다. 월마다 결제하면 더 비싸고, 앱스토어 결제는 가격이 다를 수 있어 결제 화면에서 다시 확인합니다.</li>
  <li><b>무료로 만든 곡</b>: 무료 요금제로 만든 곡은 상업적으로 쓸 수 없습니다. 음원 유통이나 수익 영상에 쓸 곡은 유료 요금제에서 만듭니다.</li>
  <li><b>다운로드 한도</b>: 크레딧이 남아도 월 다운로드 수를 넘으면 더 내려받지 못합니다. 고른 곡만 내려받는 습관이 필요합니다.</li>
</ul>'''
n['checklist'].append('유료 요금제의 월 다운로드 곡 수(Pro 20곡·Premier 60곡)를 확인하고 고른 곡만 내려받는다')
n['faqs'].append(['수노 v6.1에서 Styles와 Lyrics에는 각각 무엇을 쓰나요?','Styles에는 장르·빠르기·악기·보컬·분위기처럼 곡 전체의 소리를, Lyrics에는 부를 가사와 [Verse]·[Chorus] 같은 대괄호 구간 표시를 씁니다. 빼고 싶은 요소는 Exclude Styles 칸에 적습니다.'])
n['faqs'].append(['수노 Pro와 Premier는 무엇이 다른가요?','수노 요금 페이지 기준으로 Pro는 월 2,500크레딧과 월 20곡 다운로드, Premier는 월 10,000크레딧과 월 60곡 다운로드에 Suno Studio가 포함됩니다. 두 요금제 모두 새로 만든 곡의 상업적 이용이 됩니다.'])
n['sources'].append(['Suno, Pricing(요금제)','https://suno.com/pricing','2026.12.27 확인'])
n['basis']+=' 2026년 12월 27일에 지시 넣는 법과 유료 요금제 장을 더했습니다. 요금은 수노 요금 페이지 기준이며 지역과 결제 방식에 따라 다를 수 있습니다.'
save(n)

# ── AI 프로필 사진 ───────────────────────
n=load('ai-profile-photo-salon'); dates(n)
n['body']+='''

<h2>6. 얼굴 사진을 올리기 전 개인정보 설정</h2>
<p>프로필 사진을 만들려면 내 얼굴 사진을 AI에 올리게 됩니다. 올리기 전에 그 사진이 서비스 개선(학습)에 쓰이는지 설정을 먼저 확인합니다.</p>
<div class="tbl"><table>
<tr><th>서비스</th><th>학습에 쓰지 않게 하는 법</th><th>알아둘 점</th></tr>
<tr><td>챗GPT</td><td>설정 → 데이터 제어 → '모두를 위한 모델 개선' 끄기</td><td>끈 뒤 새 대화부터 적용. 임시 채팅은 학습에 쓰이지 않고 30일 뒤 삭제</td></tr>
<tr><td>제미나이</td><td>설정 및 도움말 → 활동 → '활동 기록 보관' 사용 중지</td><td>업로드한 파일·사진도 서비스 개선에 쓰일 수 있음. 꺼도 최대 72시간은 계정에 저장</td></tr>
</table></div>
<ul>
  <li><b>임시 채팅</b>: 챗GPT와 제미나이 모두 임시 채팅은 모델 학습에 쓰이지 않는다고 안내합니다. 얼굴 사진은 임시 채팅에서 작업하는 방법도 있습니다.</li>
  <li><b>다른 사람 얼굴</b>: 가족·친구가 함께 찍힌 사진은 잘라 내거나 올리지 않습니다.</li>
  <li><b>메뉴 이름</b>: 앱 버전에 따라 메뉴 이름이 조금씩 다를 수 있습니다.</li>
</ul>

<h2>7. 메이크업 톤 고르는 법</h2>
<p>여기서부터는 헤어·메이크업 현장 실무 기준입니다. AI에게 메이크업을 지시할 때는 "화사하게"보다 내 피부에 어울리는 색의 방향을 말하는 편이 결과가 자연스럽습니다. 퍼스널컬러에서 쓰는 세 가지 기준(온도·밝기·선명함)을 그대로 쓰면 됩니다.</p>
<div class="tbl"><table>
<tr><th>방향</th><th>지시 예</th><th>피할 말</th></tr>
<tr><td>따뜻한 쪽(웜)</td><td>코랄·피치 볼, 오렌지 기 도는 베이지 립</td><td>차가운 핑크 립</td></tr>
<tr><td>차가운 쪽(쿨)</td><td>로즈·라벤더 핑크 볼, 말린 장미색 립</td><td>주황빛 브론즈</td></tr>
<tr><td>잘 모를 때</td><td>내 입술색보다 한 톤 진한 MLBB 립, 혈색만 살짝</td><td>진한 스모키</td></tr>
</table></div>
<ul>
  <li><b>밝기와 선명함</b>: 밝고 맑은 색이 어울리면 "투명하고 가볍게", 깊고 차분한 색이 어울리면 "톤 다운된 말린 색으로"를 덧붙입니다.</li>
  <li><b>새해 프로필</b>: 실제로 다시 할 수 있는 메이크업으로 만들어야 만났을 때 어색하지 않습니다(작성자 해석).</li>
</ul>
<p>웜·쿨과 밝기·선명함 보는 법은 <a href="personal-color.html">퍼스널컬러 진단</a> 노트에 정리했습니다.</p>'''
n['checklist'].append('얼굴 사진을 올리기 전 챗GPT·제미나이의 학습 설정을 확인하거나 임시 채팅을 쓴다')
n['faqs'].append(['AI에 올린 내 얼굴 사진이 학습에 쓰이나요?','챗GPT는 설정 → 데이터 제어의 "모두를 위한 모델 개선"을 끄면 새 대화부터 학습에 쓰이지 않습니다. 제미나이는 업로드한 사진도 서비스 개선에 쓰일 수 있어, 설정 및 도움말 → 활동에서 활동 기록 보관을 끌 수 있습니다. 두 서비스 모두 임시 채팅은 학습에 쓰이지 않습니다.'])
n['faqs'].append(['AI 프로필 사진 메이크업 톤은 어떻게 정하나요?','현장 실무 기준으로, 내게 어울리는 색이 따뜻한 쪽이면 코랄·피치, 차가운 쪽이면 로즈·핑크처럼 방향을 말하고, 잘 모르면 입술색보다 한 톤 진한 립으로 혈색만 살리게 지시하면 자연스럽습니다.'])
n['sources'].append(['OpenAI 도움말, ChatGPT의 데이터 제어','https://help.openai.com/ko-kr/articles/8983077-what-are-the-data-controls-settings','2026.12.27 확인'])
n['sources'].append(['OpenAI 도움말, 데이터 제어에 대해 자주 묻는 질문(임시 채팅 30일 삭제)','https://help.openai.com/ko-kr/articles/7730893-data-controls-faq','2026.12.27 확인'])
n['sources'].append(['Gemini 앱 도움말, Gemini 앱 활동 관리','https://support.google.com/gemini/answer/13278892?hl=ko','2026.12.27 확인'])
n['sources'].append(['구글 코리아 블로그, 임시 채팅과 새로운 개인화 설정(업로드 콘텐츠 처리 변경)','https://blog.google/intl/ko-kr/company-news/technology/temporary-chats-privacy-controls-kr/','2025'])
n['sources'].append(['Android, Gemini 앱은 내 데이터를 어떻게 처리하나요(최대 72시간 저장)','https://android.com/intl/ko_kr/ai/gemini/','2026.12.27 확인'])
n['basis']+=' 2026년 12월 27일에 얼굴 사진 개인정보 설정(OpenAI·구글 공식 도움말 기준)과 메이크업 톤 장(헤어·메이크업 현장 실무 기준)을 더했습니다.'
save(n)

# ── 피아노 앱 ───────────────────────────
n=load('piano-ai-apps-2027'); dates(n)
n['body']+='''

<h2>5. 앱으로 하루 연습 루틴 짜기</h2>
<p>앱마다 짧게 자주 연습하도록 돕는 기능이 들어 있습니다. Simply Piano 도움말 기준으로 정리하면 이렇습니다.</p>
<ul>
  <li><b>5분 워크아웃</b>: Piano Basics 코스의 첫 두 레슨을 마치면 열리고, 매주 새 워크아웃이 만들어집니다.</li>
  <li><b>연습 알림</b>: 알림은 기기 안에 저장되어, 여러 기기를 쓰면 기기마다 따로 맞춰야 합니다.</li>
  <li><b>아이 연습</b>: 일주일에 몇 번, 10~15분이라도 꾸준히 이어 가면 몇 주 안에 달라지는 경우가 많다고 안내합니다.</li>
</ul>
<p>피아노 학습에서 연습 간격(얼마나 띄어 연습하는지)의 효과는 뚜렷하지 않았다는 연구도 있습니다(Wiseheart 외, PLOS ONE 2017). 그래서 정해진 분량보다 그만두지 않고 이어 가는 습관을 먼저 잡는 편이 현실적입니다(작성자 해석).</p>
<p>예를 들어(작성자 예시) 하루 15분이라면 손 풀기 3분, 앱 레슨 7분, 오늘 배운 곡 다시 치기나 코드 연습 5분으로 나눠 봅니다. 반주가 목표라면 마지막 5분을 코드 자리 바꿔 잡기에 씁니다.</p>

<h2>6. 유료 결제 전에 확인할 점</h2>
<p>피아노 앱은 대부분 구독이라 해지하지 않으면 계속 결제됩니다. 앱스토어와 구글 플레이 공식 도움말 기준으로 정리합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>아이폰(App Store)</th><th>안드로이드(Google Play)</th></tr>
<tr><td>해지하는 곳</td><td>설정 → 내 이름 → 구독 → 구독 취소</td><td>Play 스토어 → 결제 및 정기 결제 → 정기 결제 → 취소</td></tr>
<tr><td>무료 체험</td><td>체험이 끝나기 최소 24시간 전에 취소</td><td>체험 기간이 끝나기 전에 취소</td></tr>
<tr><td>해지 뒤</td><td>구독 화면에서 만료일 확인</td><td>이미 낸 기간까지는 계속 사용</td></tr>
</table></div>
<ul>
  <li><b>앱 삭제</b>: 앱을 지워도 구독은 자동으로 취소되지 않습니다. 꼭 구독 화면에서 취소합니다.</li>
  <li><b>가족이 함께</b>: 여러 명이 배운다면 가족 요금제가 있는지 봅니다. flowkey는 Premium 내용에 프로필 5개까지 쓰는 Family 요금제가 있습니다.</li>
  <li><b>결제 경로</b>: 같은 앱이라도 앱스토어 결제와 웹 결제 가격이 다를 수 있어 결제 화면에서 최종 금액을 확인합니다.</li>
</ul>'''
n['checklist'].append('구독하기 전 해지 방법을 확인하고, 무료 체험은 끝나기 하루 전까지 정리한다')
n['faqs'].append(['피아노 앱 무료 체험은 언제까지 취소해야 하나요?','애플 도움말 기준으로 App Store 구독의 무료 체험은 끝나기 최소 24시간 전에 취소해야 결제되지 않습니다. 구글 플레이는 체험 기간이 끝나기 전에 취소합니다.'])
n['faqs'].append(['앱을 지우면 구독도 끝나나요?','아닙니다. 앱을 지워도 구독은 자동으로 취소되지 않습니다. 아이폰은 설정의 구독 화면, 안드로이드는 Play 스토어의 정기 결제 화면에서 직접 취소해야 합니다.'])
n['sources'].append(['Simply Piano 도움말, What are 5-minute workouts?','https://piano-help.hellosimply.com/en/articles/7939170-what-are-5-minute-workouts','2026.12.27 확인'])
n['sources'].append(['Simply Piano 도움말, Can I schedule practice reminders?','https://piano-help.hellosimply.com/en/articles/7939207-can-i-schedule-practice-reminders','2026.12.27 확인'])
n['sources'].append(['Simply Piano 도움말, 아이가 Simply Piano를 잘 쓰도록 돕는 법','https://piano-help.hellosimply.com/en/articles/9202884-effortless-ways-you-can-help-your-child-to-get-the-most-from-simply-piano','2026.12.27 확인'])
n['sources'].append(['Wiseheart 외, Lack of spacing effects during piano learning, PLOS ONE 12(8), doi:10.1371/journal.pone.0182986','https://pmc.ncbi.nlm.nih.gov/articles/PMC5553926','2017'])
n['sources'].append(['Apple 지원, Apple 구독을 취소하려는 경우','https://support.apple.com/ko-kr/HT4098','2026.12.27 확인'])
n['sources'].append(['Google Play 고객센터, 정기 결제 취소·일시중지·변경하기','https://support.google.com/googleplay/answer/7018481?hl=ko','2026.12.27 확인'])
n['basis']+=' 2026년 12월 27일에 연습 루틴(Simply Piano 도움말·연구 기준, 예시는 현장 기준)과 결제 전 확인 장(애플·구글 공식 도움말 기준)을 더했습니다.'
save(n)

# ── AI 기본법 ───────────────────────────
n=load('ai-basic-act-one-year'); dates(n)
for s in n['sources']:
    if 'NISX20260121_0003485509' in s[1]: s[0]="뉴시스, 오늘부터 'AI 생성물' 표시 의무…누가, 언제, 어떻게 붙이나"; s[2]='2026.01.22'
n['body']+='''

<h2>6. 플랫폼별 AI 표시 기준</h2>
<p>개인 창작자는 AI 기본법의 표시 의무 대상이 아니지만, 작품을 올리는 플랫폼은 저마다 기준을 두고 있습니다. 법보다 먼저 부딪히는 것은 이 기준입니다.</p>
<div class="tbl"><table>
<tr><th>플랫폼</th><th>표시해야 할 때</th><th>표시 방법</th></tr>
<tr><td>유튜브</td><td>실제처럼 보이는 AI 생성물이나 AI로 크게 바꾼 콘텐츠</td><td>업로드 때 '변경된 콘텐츠'에서 예 선택</td></tr>
<tr><td>네이버 블로그·카페·클립</td><td>AI로 만들거나 편집한 이미지·영상(블로그는 자율)</td><td>'AI 활용' 표시 기능</td></tr>
<tr><td>네이버 스마트스토어</td><td>AI로 만들거나 바꾼 상품 이미지·영상(의무)</td><td>AI 활용 표시, 일부 품목은 사용 제한</td></tr>
</table></div>
<ul>
  <li><b>유튜브에서 표시하지 않아도 되는 것</b>: 분명히 비현실적인 내용, 애니메이션, 색 보정·배경 흐림·뷰티 필터 같은 작은 수정은 공개하지 않아도 됩니다. 공개했다고 영상 노출이나 수익 창출 자격이 제한되지는 않는다고 안내합니다.</li>
  <li><b>유튜브 자동 표시</b>: 유튜브 AI 도구로 만든 영상, C2PA 메타데이터가 있는 영상, 시스템이 AI 생성물로 판단한 영상에는 라벨이 자동으로 붙을 수 있습니다. 음악은 따로 공개 방법을 안내합니다.</li>
  <li><b>네이버</b>: 2026년 5월 블로그·카페·네이버TV·클립에 'AI 활용' 표시 기능을 넣었고, 7월 10일 스마트스토어에도 같은 조치를 적용했습니다. 쇼핑은 표시가 의무, 블로그는 자율이라는 보도가 나왔습니다(MTN·뉴스1 보도 기준).</li>
  <li><b>계도기간</b>: 12월 27일 기준으로 연장 여부는 아직 발표되지 않았습니다. 발표가 나오면 이 노트에 날짜와 함께 고칩니다.</li>
</ul>
<p>유튜브 수익과 AI 공개 기준은 <a href="youtube-ai-monetization.html">유튜브 AI 콘텐츠 수익 정책</a> 노트에 더 자세히 정리했습니다.</p>'''
n['checklist'].append('유튜브는 실제처럼 보이는 AI 영상에 "변경된 콘텐츠"를 표시하고, 네이버 블로그는 AI 사진에 AI 활용 표시를 켠다')
n['faqs'].append(['유튜브에 AI로 만든 영상을 올리면 꼭 표시해야 하나요?','유튜브 도움말 기준으로 실제처럼 보이는 AI 생성물이나 AI로 크게 바꾼 콘텐츠는 업로드 때 공개해야 합니다. 애니메이션처럼 분명히 비현실적인 내용이나 색 보정 같은 작은 수정은 공개하지 않아도 되고, 공개해도 노출과 수익 자격은 제한되지 않습니다.'])
n['faqs'].append(['네이버 블로그에 AI 이미지를 올리면 표시해야 하나요?','네이버는 2026년 5월 블로그·카페·네이버TV·클립에 AI 활용 표시 기능을 넣었습니다. 보도 기준으로 블로그는 자율이고, 스마트스토어 상품 이미지는 표시가 의무입니다.'])
n['sources'].append(['YouTube 고객센터, Disclosing use of altered or synthetic content','https://support.google.com/youtube/answer/14328491','2026.12.27 확인'])
n['sources'].append(['MTN, 네이버 AI 생성물 표기 이중 기준…쇼핑은 의무·블로그는 자율','https://news.mtn.co.kr/news-detail/2026072417015682342','2026.07.24'])
n['sources'].append(['뉴스1(다음), 네이버 AI 활용 표시 기준 강화','https://v.daum.net/v/20260722060501990','2026.07.22'])
n['sources'].append(['아주경제, 정부 AI 기본법 개정 착수(유예기간 연장 미정)','https://www.ajunews.com/view/20261218153843277','2026.12.18'])
n['basis']+=' 2026년 12월 27일에 플랫폼별 AI 표시 기준 장(유튜브 공식 도움말, 네이버 관련 보도 기준)을 더했고, 이날까지 계도기간 연장 발표가 없음을 확인했습니다.'
save(n)
print('patched 4')
