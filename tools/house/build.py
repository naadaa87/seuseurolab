# -*- coding: utf-8 -*-
"""스스로하우스(집 셀프시공) 페이지 생성기

  python3 tools/house/build.py

만드는 것
  house.html              스스로하우스 첫 화면 (공간 지도·증상·가이드 목록·신호등·세입자·계절 점검)
  house-<slug>.html       가이드 20편 (단계별 그림)
  assets/img/house/*.svg  가이드 대표 그림 (목록 카드용)
머리·바닥은 cctv.html 에서 가져와 '하우스'를 현재 메뉴로 표시합니다. 여러 번 실행해도 결과가 같습니다.
이후 python3 tools/seo/build.py 를 실행하면 사이트맵·llms.txt 에 반영됩니다.
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
from art import svg, esc as aesc  # noqa: E402
import art as A  # noqa: E402
from guides_a import GUIDES_A  # noqa: E402
from guides_b import GUIDES_B  # noqa: E402
from guides_c import GUIDES_C  # noqa: E402
from guides_d import GUIDES_D  # noqa: E402

SITE = 'https://seuseurolab.com'
V = '20261129'
DATE = '2026-11-29'
SPACES = [
    ('basic', '기초', '모든 작업 전에'),
    ('living', '거실·방', '벽에 걸고, 메우고, 칠하기'),
    ('door', '문·창', '손잡이·경첩·방충망·웃풍'),
    ('entry', '현관', '도어락'),
    ('bath', '욕실', '실리콘·줄눈·변기·세면대·수전'),
    ('kitchen', '주방', '싱크대 문짝·수전'),
    ('elec', '전기·조명', '같은 자리 교체만'),
]
SPACE_NAME = {k: n for k, n, _ in SPACES}
LEVEL = {1: '쉬움', 2: '보통', 3: '도전'}
RENT = {'ok': ('세입자 OK', '흔적이 거의 없거나 집을 좋게 만드는 보수'), 'ask': ('집주인 확인', '구멍·교체가 생겨 먼저 물어볼 것')}


def esc(s):
    return html.escape(str(s), quote=True)


def rd(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def wr(p, s):
    full = os.path.join(ROOT, p)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(s)


def load():
    gs = [f() for f in GUIDES_A + GUIDES_B + GUIDES_C + GUIDES_D]
    for g in gs:
        g['url'] = 'house-' + g['slug']
        g['steps_svg'] = [svg(s['art'], f"{g['code']} {i + 1}단계 · {s['t']}") for i, s in enumerate(g['steps'])]
    return gs


GS = load()
BY = {g['slug']: g for g in GS}


# ───────── 공통 머리·바닥
def chrome():
    s = rd('cctv.html')
    header = s[s.index('<header class="site-header">'):s.index('</header>') + 9]
    header = header.replace(' class="nav-mall is-active"', ' class="nav-mall"')
    header = header.replace('<a href="house" class="nav-house">', '<a href="house" class="nav-house is-active" aria-current="page">', 1)
    footer = s[s.index('<footer class="site-footer">'):s.index('</footer>') + 9]
    return header, footer


HEADER, FOOTER = chrome()


def head(title, desc, url, ld, og='og-image.jpg'):
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}/{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="스스로연구소">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}/assets/img/{og}">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0D1B2A">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600&display=swap">
<link rel="stylesheet" href="assets/css/style.css?v=20261129">
<link rel="stylesheet" href="assets/css/house.css?v={V}">
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': ld}, ensure_ascii=False)}</script>
</head>
<body class="house-page">
{HEADER}
'''


def tail():
    return f'''{FOOTER}
<script>window.SSR=window.SSR||{{}};window.SSR.contactEmail="spaceblank0100@gmail.com";</script>
<script src="assets/js/main.js?v=20261120a"></script><script src="assets/js/track.js?v=20261120a"></script>
<script src="assets/js/mall-links.js?v=20261123"></script><script src="assets/js/mall-picks.js?v=20261123"></script><script src="assets/js/aff.js?v=20261120a"></script>
<script src="assets/js/house.js?v={V}"></script>

<script defer src="https://choisijun.com/k1.js" integrity="sha384-E7Xl7wiU1vNu5AUY41kJB1uV52L+UEvqwYRzRj4zdaBGAeyRfCll926ETRo39Jm6" crossorigin="anonymous"></script>
</body>
</html>
'''


def crumbs(items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': f'{SITE}/{u}'} for i, (n, u) in enumerate(items)]}


def level_dots(n):
    return '<span class="hz-dots" aria-hidden="true">' + ''.join(f'<i class="{"on" if i < n else ""}"></i>' for i in range(3)) + '</span>'


def ref_link(text_, slug):
    if slug and slug in BY:
        g = BY[slug]
        return f'{esc(text_)} <a class="hz-ref" href="{g["url"]}">{g["code"]}</a>'.replace(f' ({g["code"]})', '')
    return esc(text_)


def card(g, h='h3'):
    rent = RENT[g['rent']][0]
    return (f'<a class="hz-card" href="{g["url"]}" data-space="{" ".join([g["space"]] + g.get("also", []))}" data-level="{g["level"]}" data-rent="{g["rent"]}" '
            f'data-text="{esc(g["title"] + " " + g["short"] + " " + " ".join(g["symptoms"]))}">'
            f'<span class="hz-card-img"><img src="assets/img/house/{g["slug"]}.svg" alt="" width="360" height="240" loading="lazy"></span>'
            f'<span class="hz-card-body"><span class="hz-card-top"><b class="hz-code">{g["code"]}</b><span>{SPACE_NAME[g["space"]]}</span></span>'
            f'<{h}>{esc(g["title"])}</{h}><span class="hz-card-short">{esc(g["short"])}</span>'
            f'<span class="hz-card-meta"><span>{level_dots(g["level"])} {LEVEL[g["level"]]}</span><span>{esc(g["time"])}</span>'
            f'<span class="hz-rent hz-rent-{g["rent"]}">{rent}</span></span></span></a>')


def item_rows(items, kind):
    out = []
    for i, it in enumerate(items):
        name, q, note_ = it
        out.append(f'<li class="hm-item" data-q="{esc(q)}" data-name="{esc(name)}" data-note="{esc(note_)}">'
                   f'<span class="hm-pic" aria-hidden="true">{kind}</span>'
                   f'<span class="hm-txt"><strong>{esc(name)}</strong>{("<small>" + esc(note_) + "</small>") if note_ else ""}</span>'
                   f'<span class="hm-buy"><a class="buy-btn buy-coupang" data-p="coupang" data-q="{esc(q)}" href="https://www.coupang.com/np/search?q={esc(q.replace(" ", "+"))}" target="_blank" rel="noopener nofollow">쿠팡에서 찾기</a></span></li>')
    return ''.join(out)


PAINT_CALC = '''<section class="hz-calc" id="calc" aria-labelledby="calcT">
  <h2 id="calcT">페인트 양 계산</h2>
  <p class="hz-sub">방 크기를 넣으면 벽 면적과 2회 칠에 필요한 양을 계산합니다. 1L당 칠할 수 있는 면적은 제품 라벨에 적힌 값으로 바꾸세요.</p>
  <div class="hz-calc-grid">
    <label>가로 (m)<input type="number" step="0.1" min="0" value="3.6" data-pc="w"></label>
    <label>세로 (m)<input type="number" step="0.1" min="0" value="3.0" data-pc="d"></label>
    <label>천장 높이 (m)<input type="number" step="0.1" min="0" value="2.3" data-pc="h"></label>
    <label>창·문 면적 (㎡)<input type="number" step="0.1" min="0" value="3.5" data-pc="o"></label>
    <label>1L당 면적 (㎡)<input type="number" step="0.5" min="1" value="8" data-pc="c"></label>
    <label>칠 횟수<input type="number" step="1" min="1" value="2" data-pc="n"></label>
  </div>
  <p class="hz-calc-out" aria-live="polite" data-pc-out>벽 면적 약 — ㎡ · 필요량 약 — L</p>
  <p class="hz-note">젯소는 같은 면적으로 1회분을 따로 계산합니다. 남는 페인트는 덧칠 보수용으로 뚜껑을 꽉 닫아 둡니다.</p>
</section>'''


# ───────── 가이드 페이지
def guide_page(g):
    i = GS.index(g)
    prev_g, next_g = GS[i - 1] if i > 0 else None, GS[i + 1] if i + 1 < len(GS) else None
    title = f'{g["title"]} · 그림으로 보는 셀프 방법 | 스스로하우스'
    desc = f'{g["principle"]} 준비물, {len(g["steps"])}단계 그림 순서, 흔한 실수, 세입자 원상복구와 맡길 때까지 한 페이지에 정리했습니다.'
    url = g['url']
    ld = [
        {'@type': 'HowTo', '@id': f'{SITE}/{url}#howto', 'name': g['title'], 'description': g['principle'], 'inLanguage': 'ko-KR',
         'image': f'{SITE}/assets/img/house/{g["slug"]}.svg',
         'supply': [{'@type': 'HowToSupply', 'name': m[0]} for m in g['materials']],
         'tool': [{'@type': 'HowToTool', 'name': t[0]} for t in g['tools']],
         'step': [{'@type': 'HowToStep', 'position': k + 1, 'name': s['t'], 'text': s['d'], 'url': f'{SITE}/{url}#s{k + 1}'} for k, s in enumerate(g['steps'])],
         'publisher': {'@id': SITE + '/#org'}},
        crumbs([('스스로연구소', ''), ('스스로하우스', 'house'), (g['title'], url)]),
    ]
    checks = ''.join(f'<li>{ref_link(c, s)}</li>' for c, s in g['checks'])
    steps = []
    for k, s in enumerate(g['steps']):
        extra = ''
        if s.get('tip'):
            extra += f'<p class="hz-tip"><b>요령</b>{esc(s["tip"])}</p>'
        if s.get('warn'):
            extra += f'<p class="hz-warn"><b>주의</b>{esc(s["warn"])}</p>'
        steps.append(f'''<li class="hz-step" id="s{k + 1}">
  <figure class="hz-step-fig">{g["steps_svg"][k]}</figure>
  <div class="hz-step-body">
    <div class="hz-step-head"><span class="hz-step-n">{k + 1}</span><h3>{esc(s["t"])}</h3></div>
    <p>{esc(s["d"])}</p>{extra}
    <label class="hz-done"><input type="checkbox" data-step="{k + 1}"> 이 단계 끝</label>
  </div>
</li>''')
    mats = item_rows(g['materials'], '자재') if g['materials'] else ''
    tools = item_rows(g['tools'], '공구')
    mats_html = f'<div class="hz-list-card"><h3>자재</h3><ul class="hm-list" id="mats">{mats}</ul></div>' if mats else ''
    related = ''.join(card(BY[r]) for r in g['related'] if r in BY)
    calc = PAINT_CALC if g.get('calc') == 'paint' else ''
    pro = ''.join(f'<li>{esc(p)}</li>' for p in g['pro'])
    nav = ''
    if prev_g:
        nav += f'<a class="hz-pn hz-prev" href="{prev_g["url"]}"><small>이전 가이드</small>{prev_g["code"]} {esc(prev_g["title"])}</a>'
    if next_g:
        nav += f'<a class="hz-pn hz-next" href="{next_g["url"]}"><small>다음 가이드</small>{next_g["code"]} {esc(next_g["title"])}</a>'
    body = f'''<main class="hz" data-guide="{g["slug"]}">
<nav class="hz-crumb wrap" aria-label="현재 위치"><a href="house">스스로하우스</a><span>›</span><a href="house#list" data-goto-space="{g["space"]}">{SPACE_NAME[g["space"]]}</a><span>›</span><b>{esc(g["title"])}</b></nav>

<section class="hz-hero"><div class="wrap hz-hero-grid">
  <div>
    <div class="hz-chips"><span class="hz-chip hz-chip-code">{g["code"]}</span><span class="hz-chip">{SPACE_NAME[g["space"]]}</span><span class="hz-chip hz-rent-{g["rent"]}">{RENT[g["rent"]][0]}</span></div>
    <h1>{esc(g["title"])}</h1>
    <p class="hz-principle"><mark>{esc(g["principle"])}</mark></p>
    <dl class="hz-facts">
      <div><dt>시간</dt><dd>{esc(g["time"])}</dd></div>
      <div><dt>난이도</dt><dd>{level_dots(g["level"])} {LEVEL[g["level"]]}</dd></div>
      <div><dt>인원</dt><dd>{esc(g["people"])}</dd></div>
      <div><dt>단계</dt><dd>{len(g["steps"])}단계 그림</dd></div>
    </dl>
    <div class="hz-hero-cta"><a class="btn btn-primary" href="#steps">그림으로 따라하기</a><button type="button" class="btn btn-outline" data-print>인쇄용 보기</button></div>
  </div>
  <figure class="hz-cover"><img src="assets/img/house/{g["slug"]}.svg" alt="{esc(g["title"])} 대표 그림" width="360" height="240"></figure>
</div></section>

<section class="hz-sec hz-first"><div class="wrap hz-two">
  <div class="hz-box hz-check"><h2>먼저 확인</h2><ul>{checks}</ul>
    <p class="hz-sym"><b>이럴 때 보는 가이드</b>{" · ".join(esc(s) for s in g["symptoms"])}</p></div>
  <div class="hz-box hz-idea"><h2>원리 한 장</h2><figure>{g["idea_art"]}</figure><p>{esc(g["idea"])}</p></div>
</div></section>

<section class="hz-sec hz-mist" id="buy"><div class="wrap">
  <div class="hz-head"><h2>준비물</h2><p>품목마다 쿠팡에서 후기 많은 상품을 바로 열 수 있습니다. 집에 있는 것은 건너뛰세요.</p></div>
  <div class="hz-lists">{mats_html}<div class="hz-list-card"><h3>공구</h3><ul class="hm-list" id="tools">{tools}</ul></div></div>
  <p class="hz-aff">스스로몰 구매 링크는 쿠팡 파트너스 제휴 링크이며, 이를 통해 구매하면 스스로연구소가 쿠팡으로부터 수수료를 받습니다. 구매 가격은 같습니다.</p>
</div></section>

<section class="hz-sec" id="steps"><div class="wrap">
  <div class="hz-head hz-head-row"><div><h2>그림으로 따라하기</h2><p>한 단계씩 끝날 때마다 체크하면 이 브라우저에 진행 상황이 남습니다.</p></div>
    <div class="hz-progress" aria-live="polite"><span class="hz-bar"><i data-progress></i></span><b data-progress-text>0 / {len(g["steps"])}</b><button type="button" class="hz-reset" data-reset>처음부터</button></div></div>
  <ol class="hz-steps">{"".join(steps)}</ol>
</div></section>
{('<div class="wrap">' + calc + '</div>') if calc else ''}
<section class="hz-sec hz-mist"><div class="wrap hz-two">
  <div class="hz-box hz-mistake"><h2>흔한 실수</h2><ul>{"".join(f"<li>{esc(m)}</li>" for m in g["mistakes"])}</ul></div>
  <div class="hz-box hz-remember"><h2>기억할 것</h2><ul>{"".join(f"<li>{esc(m)}</li>" for m in g["remember"])}</ul></div>
</div></section>

<section class="hz-sec"><div class="wrap hz-two">
  <div class="hz-box hz-renter"><h2>세입자라면</h2><p>{esc(g["renter"])}</p><a class="hz-more" href="house#renter">세입자 체크리스트</a></div>
  <div class="hz-box hz-pro"><h2>이럴 땐 맡기세요</h2><ul>{pro}</ul><a class="btn btn-navy btn-sm" href="contact">이 작업만 기술자 연결 문의</a></div>
</div></section>

<section class="hz-sec hz-mist"><div class="wrap">
  <div class="hz-head"><h2>같이 보면 좋은 가이드</h2></div>
  <div class="hz-cards hz-cards-3">{related}</div>
  <nav class="hz-pnav" aria-label="가이드 이동">{nav}</nav>
  <p class="hz-disclaimer">시간과 난이도는 처음 하는 사람 기준의 대략치입니다. 이 페이지는 참고 정보이며, 제품마다 구조와 규격이 다를 수 있으니 제품 설명서를 함께 확인하세요. 법령 판단이 필요한 공사는 해당 등록 업체와 관할 기관에 확인합니다. 최종 갱신 {DATE}</p>
</div></section>
</main>
'''
    return head(title, desc, url, ld) + body + tail()


# ───────── 공간 지도 (첫 화면)
def house_map():
    a = A
    b = ''
    # 지붕·외곽
    b += a.path('M30 120 L320 24 L610 120', '#FFF1E6', a.INK, 3)
    b += a.rect(40, 120, 560, 250, '#FFFFFF', a.INK, 3)
    b += a.line(40, 370, 600, 370, a.INK, 3)
    rooms = [
        # key, x, y, w, h, label
        ('entry', 40, 120, 92, 250, '현관'),
        ('living', 132, 120, 214, 250, '거실·방'),
        ('kitchen', 346, 120, 130, 250, '주방'),
        ('bath', 476, 120, 124, 250, '욕실'),
    ]
    zones = ''
    for k, x, y, w, h, lb in rooms:
        zones += (f'<a class="hm-zone" href="house#list" data-space="{k}" aria-label="{lb} 가이드 보기">'
                  f'<rect class="hm-z" x="{x}" y="{y}" width="{w}" height="{h}"/>'
                  f'<g class="hm-tag" transform="translate({x + w / 2:g} {y + 26:g})"><rect x="-{len(lb) * 8 + 14}" y="-14" width="{len(lb) * 16 + 28}" height="28" rx="14"/>'
                  f'<text y="5" text-anchor="middle">{lb}</text></g></a>')
    deco = ''
    # 현관: 문 + 도어락
    deco += a.rect(58, 200, 56, 170, '#C7D0D9', a.INK, 2.2) + a.rect(98, 270, 10, 26, '#2A2F36', a.INK, 1.4, rx=3)
    deco += a.rect(56, 160, 60, 30, '#E9ECEF', a.INK, 1.8, rx=3) + a.text(86, 180, '분전반', 10)
    # 거실: 창 + 커튼 + TV + 소파
    deco += a.window_frame(150, 160, 90, 90, screen=True)
    deco += a.rail(146, 154, 100)
    deco += a.tv(262, 200, 70, 42)
    deco += a.rect(250, 330, 88, 22, '#E7D3B5', a.INK, 2, rx=6) + a.rect(244, 314, 100, 20, '#D8C3A3', a.INK, 2, rx=6)
    deco += a.shelf(160, 284, 70) + a.frame_picture(170, 258, 30, 24)
    # 천장 조명
    deco += a.ceiling_light(240, 128, 70)
    # 주방: 상부장·하부장·수전
    deco += a.rect(356, 170, 110, 40, '#F2F2EE', a.INK, 2) + a.line(411, 170, 411, 210, a.INK, 1.6)
    deco += a.rect(356, 290, 110, 80, '#B98A5E', a.INK, 2) + a.rect(352, 282, 118, 10, '#9AA5B1', a.INK, 2) + a.line(411, 290, 411, 370, a.INK, 1.6)
    deco += a.faucet(400, 282, .6)
    # 욕실: 타일 + 변기 + 세면대
    deco += a.tiles_front(478, 122, 120, 120, 30, '#FFFFFF', '#D5DADF')
    deco += a.G(a.rect(0, 0, 40, 50, '#F7FAFC', a.INK, 2, rx=4) + a.path('M-6 50 h52 v20 c0 26 -52 26 -52 0 Z', '#FFFFFF', a.INK, 2), 500, 270)
    deco += a.G(a.path('M0 0 h50 c-2 22 -48 22 -50 0 Z', '#FFFFFF', a.INK, 2), 554, 270)
    deco += a.line(476, 120, 476, 370, a.INK, 2.4) + a.line(346, 120, 346, 370, a.INK, 2.4) + a.line(132, 120, 132, 370, a.INK, 2.4)
    s = (f'<svg class="hm-map" viewBox="0 0 640 390" xmlns="http://www.w3.org/2000/svg" role="group" aria-label="공간을 눌러 가이드 찾기" '
         f'fill="none" stroke-linecap="round" stroke-linejoin="round">{b}{deco}{zones}</svg>')
    return s


SEASONS = [
    ('봄', '3~5월', [('방충망 찢어짐·틈 점검', 'screen'), ('겨울에 붙인 단열 필름 떼기', 'draft'), ('욕실 실리콘 곰팡이 확인', 'silicone')]),
    ('여름', '6~8월', [('욕실 줄눈·실리콘 곰팡이', 'grout'), ('세면대·싱크 배수구 청소', 'sink-drain'), ('누전차단기 시험 버튼', 'shutoff')]),
    ('가을', '9~11월', [('창문 웃풍 막기', 'draft'), ('현관 도어클로저 속도', 'door-hinge'), ('도어락 건전지 교체', 'doorlock')]),
    ('겨울', '12~2월', [('세대 수도 밸브 위치 확인(동파 대비)', 'shutoff'), ('결로 생긴 벽 환기·닦기', 'paint'), ('변기 물 흐름 소리', 'toilet')]),
]

FAQ = [
    ('아파트에서 셀프 수리를 해도 관리사무소에 알려야 하나요?',
     '실리콘·수전·손잡이 교체처럼 소음이 거의 없는 일은 보통 신고 대상이 아닙니다. 드릴을 오래 쓰는 작업이나 여러 날 걸리는 공사는 단지 관리규약에 따라 공지나 신고를 요구하는 곳이 있으니 관리사무소에 물어봅니다. 비내력벽 철거나 발코니 구조 변경은 공동주택관리법상 행위허가·신고 대상이라 구청 절차가 먼저입니다.'),
    ('전기는 어디까지 직접 해도 되나요?',
     '전기공사업법 시행령은 콘센트·소켓·스위치 같은 기구의 보수와 교환을 등록 없이 할 수 있는 경미한 전기공사로 둡니다. 그래서 같은 자리에서 같은 연결로 바꾸는 교체는 직접 할 수 있지만, 콘센트를 늘리거나 등 위치를 옮기는 배선 공사, 분전반 공사는 전기공사업 등록 업체가 합니다. 어느 경우든 차단기를 내리고 검전기로 확인한 뒤에 합니다.'),
    ('가스레인지 호스는 직접 연결해도 되나요?',
     '안 됩니다. 가스레인지 연결·철거와 배관 이설은 도시가스 고객센터나 자격 있는 시공자가 합니다. 가스 냄새가 나면 밸브를 잠그고 창문을 연 뒤 전기 스위치를 건드리지 말고 고객센터에 연락합니다.'),
    ('세입자인데 벽에 구멍을 뚫어도 되나요?',
     '작은 못 자국은 생활하면서 생기는 흔적으로 보는 경우가 많지만, 벽걸이 TV처럼 큰 앵커 구멍은 원상복구를 요구받기 쉽습니다. 뚫기 전에 위치와 개수를 적어 집주인에게 문자로 동의를 받고, 설치 전후 사진을 남겨 두면 분쟁을 줄일 수 있습니다.'),
    ('공구는 무엇부터 사야 하나요?',
     '드라이버 세트, 줄자, 커터칼, 워터펌프 플라이어, 비접촉 검전기 다섯 가지면 이 가이드의 절반은 할 수 있습니다. 벽에 무언가를 걸기 시작하면 전동 드릴과 스터드 탐지기를 더합니다.'),
]


def hub_page():
    title = '스스로하우스 · 집 셀프 수리, 그림으로 차근차근 | 스스로연구소'
    desc = ('TV 벽걸이, 욕실 실리콘, 변기 물 샘, 수전·도어락·방충망 교체까지. 집에서 직접 할 수 있는 수리 20가지를 단계별 그림으로 정리했습니다. '
            '준비물, 흔한 실수, 세입자 원상복구, 맡겨야 할 때까지.')
    url = 'house'
    n_steps = sum(len(g['steps']) for g in GS)
    ld = [
        {'@type': 'CollectionPage', '@id': f'{SITE}/house#page', 'url': f'{SITE}/house', 'name': '스스로하우스 · 집 셀프 수리 가이드', 'description': desc,
         'inLanguage': 'ko-KR', 'isPartOf': {'@id': SITE + '/#site'}, 'publisher': {'@id': SITE + '/#org'},
         'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': g['title'], 'url': f'{SITE}/{g["url"]}'} for i, g in enumerate(GS)]}},
        {'@type': 'FAQPage', '@id': f'{SITE}/house#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]},
        crumbs([('스스로연구소', ''), ('스스로하우스', 'house')]),
    ]
    # 증상
    sym = []
    for g in GS:
        for s in g['symptoms'][:2]:
            extra = ' hz-sym-x' if len(sym) >= 12 else ''
            sym.append(f'<a class="hz-sym-chip{extra}" href="{g["url"]}"><span>{esc(s)}</span><b>{g["code"]}</b></a>')
    tabs = '<button type="button" class="hz-tab is-on" data-space="all" aria-pressed="true">전체 <small>' + str(len(GS)) + '</small></button>' + ''.join(
        f'<button type="button" class="hz-tab" data-space="{k}" aria-pressed="false">{n} <small>{sum(1 for g in GS if k == g["space"] or k in g.get("also", []))}</small></button>' for k, n, _ in SPACES)
    cards = ''.join(card(g) for g in GS)
    seasons = ''.join(
        f'<div class="hz-season"><h3>{n}<small>{m}</small></h3><ul>' + ''.join(f'<li><a href="house-{s}">{esc(t)}</a></li>' for t, s in items) + '</ul></div>'
        for n, m, items in SEASONS)
    faq = ''.join(f'<details><summary>{esc(q)}</summary><div class="a">{esc(a)}</div></details>' for q, a in FAQ)
    T = {k: BY[k] for k in BY}
    tool_li = lambda q, n, note_: f'<li class="hm-item" data-q="{esc(q)}" data-name="{esc(n)}" data-note="{esc(note_)}"><span class="hm-pic" aria-hidden="true">공구</span><span class="hm-txt"><strong>{esc(n)}</strong><small>{esc(note_)}</small></span><span class="hm-buy"><a class="buy-btn buy-coupang" data-p="coupang" data-q="{esc(q)}" href="https://www.coupang.com/np/search?q={esc(q.replace(" ", "+"))}" target="_blank" rel="noopener nofollow">쿠팡에서 찾기</a></span></li>'
    first5 = ''.join(tool_li(*t) for t in [('가정용 공구세트', '드라이버 세트', '십자·일자, 대부분의 교체 작업'), ('쇠자 1m 줄자', '줄자', '규격 재기'),
                                            ('올파 커터칼 대형', '커터칼', '실리콘·필름·벽지'), ('워터펌프 플라이어', '워터펌프 플라이어', '배관 너트·앵커 뽑기'),
                                            ('비접촉 검전기', '비접촉 검전기', '전기 작업 전 확인')])
    next6 = ''.join(tool_li(*t) for t in [('전동 드릴드라이버 12V', '전동 드릴', '나사 박기·석고보드 타공'), ('해머드릴 18V', '해머 드릴', '콘크리트 타공'),
                                           ('스터드 파인더', '스터드 탐지기', '석고보드 뒤 뼈대'), ('그린 레이저 수평기', '수평계', 'TV·선반 수평'),
                                           ('실리콘건 헤라 세트', '실리콘건·헤라', '욕실 실리콘'), ('알루미늄 A형 사다리', 'A형 사다리', '천장 작업')])
    body = f'''<main class="hz hz-hub">
<section class="hz-hub-hero"><div class="wrap hz-hub-grid">
  <div class="hz-hub-copy">
    <p class="hz-eyebrow"><span class="en">SEUSEURO HOUSE</span> 스스로하우스</p>
    <h1><span class="line">우리 집 수리,</span><span class="line">그림 보며 <em>스스로</em> 고칩니다.</span></h1>
    <p class="hz-lead">수전이 새고, 실리콘이 검게 변하고, 문이 쾅 닫힐 때. 출장비 부르기 전에 직접 할 수 있는지부터 봅니다. 한 단계에 그림 한 장씩, 준비물과 흔한 실수, 세입자 원상복구, 맡겨야 할 때까지 정리했습니다.</p>
    <div class="hz-hero-cta"><a class="btn btn-primary btn-lg" href="#list">가이드 찾기</a><a class="btn btn-outline btn-lg" href="#symptom">증상으로 찾기</a></div>
    <ul class="hz-stats"><li><b>{len(GS)}</b>가이드</li><li><b>{n_steps}</b>단계 그림</li><li><b>{len(SPACES)}</b>공간</li></ul>
  </div>
  <div class="hz-map-wrap">{house_map()}<p class="hz-map-hint">공간을 누르면 그 공간 가이드만 보여 드립니다.</p></div>
</div></section>

<section class="hz-sec hz-cond-sec"><div class="wrap">
  <div class="hz-cond" role="group" aria-label="내 집 조건">
    <div class="hz-cond-q"><b>우리 집은</b>
      <span class="hz-seg" data-cond="type"><button type="button" data-v="apt">아파트</button><button type="button" data-v="villa">빌라·다세대</button><button type="button" data-v="house">단독주택</button><button type="button" data-v="office">오피스텔</button></span></div>
    <div class="hz-cond-q"><b>살고 있는 방식</b>
      <span class="hz-seg" data-cond="own"><button type="button" data-v="own">자가</button><button type="button" data-v="rent">전월세</button></span></div>
  </div>
  <div class="hz-cond-notes">
    <p data-note="apt office">드릴을 오래 쓰는 작업은 단지 관리규약의 작업 시간과 공지 규정을 먼저 봅니다. 실리콘·수전·손잡이처럼 조용한 작업은 보통 신고 없이 합니다. <a href="#apt">공동주택 수칙</a></p>
    <p data-note="villa house">빌라·단독주택은 벽돌·블록 벽이 많습니다. 시험 타공으로 벽부터 확인하세요. <a href="house-wall-check">B01 벽 알아보기</a></p>
    <p data-note="rent">전월세라면 목록에 <b class="hz-rent hz-rent-ask">집주인 확인</b> 표시가 붙은 작업은 먼저 문자로 동의를 받습니다. <a href="#renter">세입자 체크리스트</a></p>
    <p data-note="own">자가라면 공용부(배관 본관·외벽·공용 현관)를 건드리는 작업만 관리사무소와 상의하면 됩니다.</p>
  </div>
</div></section>

<section class="hz-sec" id="symptom"><div class="wrap">
  <div class="hz-head"><h2>증상으로 찾기</h2><p>지금 집에서 벌어지는 일을 고르면 바로 그 가이드로 갑니다.</p></div>
  <div class="hz-sym-grid" data-sym>{"".join(sym)}</div>
  <p class="hz-sym-more"><button type="button" class="btn btn-outline btn-sm" data-sym-more>증상 {len(sym) - 12}개 더 보기</button></p>
</div></section>

<section class="hz-sec hz-mist" id="list"><div class="wrap">
  <div class="hz-head"><h2>가이드 {len(GS)}편</h2><p>모든 가이드는 '먼저 확인 → 준비물 → 단계별 그림 → 흔한 실수 → 세입자라면 → 맡길 때' 순서입니다. 기초 두 편(B01·B02)을 먼저 보면 나머지가 쉬워집니다.</p></div>
  <div class="hz-filter">
    <div class="hz-tabs" role="toolbar" aria-label="공간">{tabs}</div>
    <div class="hz-filter-row">
      <label class="hz-search"><span class="sr-only">가이드 검색</span><input type="search" placeholder="예: 실리콘, 문, 물이 새요" data-hz-q></label>
      <label class="hz-sel">난이도 <select data-hz-level><option value="0">전체</option><option value="1">쉬움</option><option value="2">보통까지</option><option value="3">도전까지</option></select></label>
      <label class="hz-toggle"><input type="checkbox" data-hz-rent> 세입자 OK만</label>
    </div>
  </div>
  <div class="hz-cards" data-hz-cards>{cards}</div>
  <p class="hz-empty" data-hz-empty hidden>조건에 맞는 가이드가 없습니다. 필터를 줄여 보세요.</p>
</div></section>

<section class="hz-sec" id="signal"><div class="wrap">
  <div class="hz-head"><h2>직접 할 것, 조심할 것, 맡길 것</h2><p>스스로하우스는 셀프를 권하는 곳이 아니라, 스스로 할 수 있는 범위를 정확히 알려 드리는 곳입니다.</p></div>
  <div class="hz-signal">
    <div class="hz-sig hz-sig-go"><h3><span></span>직접 해도 됩니다</h3><ul><li>못 자국·벽 구멍 메우기, 페인트칠</li><li>실리콘·줄눈 보수, 배수구 청소</li><li>손잡이·경첩·방충망·문풍지</li><li>선반·커튼·TV(벽 확인 뒤)</li></ul></div>
    <div class="hz-sig hz-sig-care"><h3><span></span>확인하고 조심해서</h3><ul><li>수전·변기 부속: 밸브 잠그고 누수 확인</li><li>방등·콘센트·스위치: 같은 자리 교체만, 차단기·검전기 필수</li><li>도어락: 기존 타공과 맞는 제품만</li><li>전월세: 집주인 동의 먼저</li></ul></div>
    <div class="hz-sig hz-sig-stop"><h3><span></span>맡겨야 합니다</h3><ul><li>가스레인지 연결·철거, 가스 배관 <small>도시가스 고객센터·자격 시공자</small></li><li>배선 신설·이설, 콘센트 증설, 분전반 <small>전기공사업법: 등록 공사업자</small></li><li>비내력벽 철거·발코니 구조 변경 <small>공동주택관리법: 행위허가·신고</small></li><li>욕실 방수층을 깨는 공사, 누수 원인 찾기</li></ul></div>
  </div>
</div></section>

<section class="hz-sec hz-mist" id="tools"><div class="wrap">
  <div class="hz-head"><h2>공구는 두 번에 나눠 갖춥니다</h2><p>처음 다섯 가지로 교체·조임·청소 작업 대부분을 할 수 있습니다. 벽에 무언가를 걸기 시작할 때 나머지를 더합니다.</p></div>
  <div class="hz-lists"><div class="hz-list-card"><h3>처음 5가지</h3><ul class="hm-list">{first5}</ul></div><div class="hz-list-card"><h3>벽에 걸기 시작하면 +6</h3><ul class="hm-list">{next6}</ul></div></div>
  <p class="mt-24"><a class="btn btn-outline" href="kit-starter">입문 공구 필수 세트 보기</a> <a class="btn btn-outline" href="tools">공구 46가지 총정리</a></p>
  <p class="hz-aff">구매 링크는 쿠팡 파트너스 제휴 링크이며, 이를 통해 구매하면 스스로연구소가 쿠팡으로부터 수수료를 받습니다. 구매 가격은 같습니다.</p>
</div></section>

<section class="hz-sec" id="renter"><div class="wrap hz-two">
  <div>
    <div class="hz-head"><h2>세입자 체크리스트</h2><p>원상복구 분쟁은 대부분 기록이 없어서 생깁니다.</p></div>
    <ol class="hz-num">
      <li><b>입주 날 사진·영상</b>벽, 바닥, 욕실 실리콘, 문, 방충망을 날짜가 남는 방식으로 찍어 둡니다.</li>
      <li><b>구멍 뚫기 전 문자 동의</b>위치와 개수를 구체적으로 적어 보냅니다. 아래 문장을 복사해 쓰세요.</li>
      <li><b>바꾼 부품은 보관</b>손잡이·도어락·수전·등기구를 바꿨다면 원래 것을 상자에 보관합니다.</li>
      <li><b>퇴거 1~2주 전 보수</b>구멍 메우기(H04)와 실리콘(H11)은 건조 시간이 필요합니다.</li>
      <li><b>퇴거 날 같은 자리 사진</b>입주 사진과 같은 구도로 찍어 비교 자료를 남깁니다.</li>
    </ol>
  </div>
  <div class="hz-box hz-msg">
    <h3>집주인에게 보내는 문자 예시</h3>
    <p class="hz-msg-text" data-msg>안녕하세요, ○○호 세입자입니다. 거실 TV 옆 벽에 벽걸이 TV를 달려고 하는데, 브래킷 고정용으로 지름 8mm 구멍 4개가 생깁니다. 퇴거 때는 구멍을 메우고 원래대로 정리하겠습니다. 진행해도 될지 여쭙습니다.</p>
    <button type="button" class="btn btn-outline btn-sm" data-copy-msg>문장 복사</button>
    <p class="hz-note">벽걸이 TV 대신 선반·커튼·도어락 등으로 바꿔 쓰세요. 답장은 캡처해 둡니다.</p>
  </div>
</div></section>

<section class="hz-sec hz-mist" id="apt"><div class="wrap">
  <div class="hz-head"><h2>공동주택에서 지킬 것</h2><p>법으로 정한 것과 단지마다 다른 것이 섞여 있습니다. 애매하면 관리사무소에 한 번 묻는 게 가장 빠릅니다.</p></div>
  <div class="hz-rules">
    <div><h3>관리규약 확인</h3><p>작업 가능 시간, 소음 공지, 동의서 여부는 단지 관리규약마다 다릅니다. 인테리어 동의서는 법정 요건이 아니라 단지 자체 규정입니다.</p></div>
    <div><h3>시끄러운 작업은 몰아서</h3><p>드릴 타공은 한 번에 끝냅니다. 콘크리트 타공 몇 개는 몇 분이면 끝나지만, 주말 아침·저녁은 피합니다.</p></div>
    <div><h3>공용부는 건드리지 않기</h3><p>복도 계량기함, 공용 배관, 공동현관 도어클로저, 외벽은 관리주체 몫입니다. 고장은 관리사무소에 알립니다.</p></div>
    <div><h3>구조 변경은 구청 절차</h3><p>비내력벽 철거, 발코니 구조 변경은 공동주택관리법상 행위허가·신고 대상입니다. 셀프 범위가 아닙니다.</p></div>
    <div><h3>폐기물 분리</h3><p>헌 실리콘·필름·변기 부속은 일반 쓰레기, 등기구·형광등은 지자체 기준(폐형광등 수거함 등)을 따릅니다.</p></div>
    <div><h3>엘리베이터 보양</h3><p>긴 자재(레일·선반)를 옮길 땐 엘리베이터 벽이 긁히지 않게 담요를 대고, 필요하면 관리사무소에 보양을 요청합니다.</p></div>
  </div>
</div></section>

<section class="hz-sec" id="season"><div class="wrap">
  <div class="hz-head"><h2>계절별 집 점검</h2><p>고장 나기 전에 한 번씩 보면 큰 수리로 번지지 않습니다.</p></div>
  <div class="hz-seasons">{seasons}</div>
</div></section>

<section class="hz-sec hz-mist" id="faq"><div class="wrap">
  <div class="hz-head"><h2>자주 묻는 질문</h2></div>
  <div class="faq">{faq}</div>
</div></section>

<section class="cta-band"><div class="wrap inner"><div><h2>직접 하기 어려운 한 가지만 맡기고 싶다면</h2><p>전기·가스·누수처럼 맡겨야 할 작업만 골라 기술자를 연결해 드립니다. 상가·매장 공사는 7분 진단으로 공정을 나눠 보세요.</p></div><div><a class="btn btn-primary btn-lg" href="contact">기술자 연결 문의</a></div></div></section>
</main>
'''
    return head(title, desc, url, ld) + body + tail()


def main():
    for g in GS:
        c = g['cover'].replace('<svg class="cover"', '<svg class="cover" width="360" height="240"', 1)
        c = c.replace(' role="img"', '', 1)
        c = c.replace('fill="none"', 'fill="none"', 1)
        bg = f'<rect width="360" height="240" fill="{A.PAPER}"/>'
        c = c.replace('stroke-linejoin="round">', 'stroke-linejoin="round">' + bg, 1)
        wr(f'assets/img/house/{g["slug"]}.svg', '<?xml version="1.0" encoding="UTF-8"?>\n' + c + '\n')
        wr(f'{g["url"]}.html', guide_page(g))
    wr('house.html', hub_page())
    # 데이터 (검색·필터용 아님, 관리 참고용)
    print(f'house: {len(GS)} guides, {sum(len(g["steps"]) for g in GS)} steps')


if __name__ == '__main__':
    main()
