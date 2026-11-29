# -*- coding: utf-8 -*-
"""셀프시공 노트와 검색용 파일 만들기

  python3 tools/seo/build.py

만드는 것
  note-<slug>.html  글 13편 (notes_data.py)
  notes.html        노트 목록
  rss.xml           노트 RSS (네이버 서치어드바이저 RSS 제출용)
  sitemap.xml       공개 페이지 전체 + 파일별 최종 수정일(git 기준)
  llms.txt          AI 검색·답변 엔진용 사이트 안내
그리고 모든 공개 페이지 바닥글에 '셀프시공 노트' 링크가 없으면 넣습니다.
여러 번 실행해도 결과가 같습니다.
"""
import html, json, os, re, subprocess, sys
from email.utils import format_datetime
from datetime import datetime, timezone, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
from notes_data import NOTES, DATE  # noqa: E402

SITE = 'https://seuseurolab.com'
V = '20261127'
KST = timezone(timedelta(hours=9))
CATS = [
    ('원상복구·계약', 'contract', '점포를 얻고 비울 때 돈이 오가는 조항과 확인할 것'),
    ('공사 계획·견적', 'plan', '공정 순서, 견적 비교, 직접 할 범위 나누기'),
    ('셀프 시공 방법', 'howto', '직접 할 수 있는 마감 공정의 순서와 준비물'),
    ('창업·운영', 'biz', '업종별로 공사비와 운영 준비를 가르는 것'),
]
PRIVATE = {'admin.html', '404.html'}


def rd(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def wr(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


def strip(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h))).strip()


def esc(s):
    return html.escape(s, quote=True)


def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False) + '</script>'


# ───────── 바닥글 링크 (모든 공개 페이지)
FOOT_LI = '<li><a href="notes">셀프시공 노트</a></li>'


def ensure_footer_link():
    n = 0
    for f in sorted(os.listdir(ROOT)):
        if not f.endswith('.html') or f in PRIVATE or f.startswith('note'):
            continue
        s = rd(f)
        if 'href="notes"' in s.split('<footer', 1)[-1]:
            continue
        t = s.replace('<li><a href="catalog">셀프시공 315 항목</a></li>', FOOT_LI + '<li><a href="catalog">셀프시공 315 항목</a></li>', 1)
        if t != s:
            wr(f, t); n += 1
    return n


# ───────── 공통 머리·바닥 (cctv.html 에서 가져와 자료실을 현재 메뉴로)
def chrome():
    s = rd('cctv.html')
    header = s[s.index('<header class="site-header">'):s.index('</header>') + 9]
    header = header.replace(' class="nav-mall is-active"', ' class="nav-mall"').replace('<a href="resources">', '<a href="resources" class="is-active" aria-current="page">', 1)
    footer = s[s.index('<footer class="site-footer">'):s.index('</footer>') + 9]
    return header, footer


def head(title, desc, url, og, kw=None, typ='website', extra=''):
    k = f'\n<meta name="keywords" content="{esc(", ".join(kw))}">' if kw else ''
    art = f'\n<meta property="article:published_time" content="{DATE}T09:00:00+09:00">\n<meta property="article:modified_time" content="{DATE}T09:00:00+09:00">' if typ == 'article' else ''
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="naver-site-verification" content="5d2b5cd463077b17e435a6188e3aeccea3703258" />
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">{k}
<link rel="canonical" href="{url}">
<link rel="alternate" type="application/rss+xml" title="스스로연구소 셀프시공 노트" href="{SITE}/rss.xml">
<meta property="og:type" content="{typ}">
<meta property="og:site_name" content="스스로연구소">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="ko_KR">{art}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0D1B2A">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600&display=swap">
<link rel="stylesheet" href="assets/css/style.css?v=20261129">
<link rel="stylesheet" href="assets/css/notes.css?v={V}">
{extra}
</head>
<body>
'''


TAIL = '''
<script>window.SSR=window.SSR||{};window.SSR.contactEmail="spaceblank0100@gmail.com";</script>
<script src="assets/js/main.js?v=20261120a"></script><script src="assets/js/track.js?v=20261120a"></script>
<script defer src="https://choisijun.com/k1.js" integrity="sha384-E7Xl7wiU1vNu5AUY41kJB1uV52L+UEvqwYRzRj4zdaBGAeyRfCll926ETRo39Jm6" crossorigin="anonymous"></script>
</body>
</html>
'''

ORG_REF = {'@type': 'Organization', '@id': SITE + '/#org', 'name': '스스로연구소', 'alternateName': 'SEUSEURO LAB', 'url': SITE + '/',
           'logo': SITE + '/assets/img/favicon.svg', 'parentOrganization': {'@type': 'Organization', 'name': '주식회사 블랭크'}}


def og_for(slug):
    p = f'assets/img/og/note-{slug}.png'
    return SITE + '/' + p if os.path.exists(os.path.join(ROOT, p)) else SITE + '/assets/img/og-image.jpg'


# ───────── 본문 블록
def blocks(bs):
    out, steps = [], None
    for b in bs:
        t = b[0]
        if t == 'p':
            out.append(f'<p>{b[1]}</p>')
        elif t in ('ul', 'ol'):
            out.append(f'<{t}>' + ''.join(f'<li>{x}</li>' for x in b[1]) + f'</{t}>')
        elif t == 'tbl':
            th = ''.join(f'<th scope="col">{x}</th>' for x in b[1])
            rows = ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in b[2])
            out.append(f'<div class="note-tbl"><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>')
        elif t == 'tip':
            out.append(f'<aside class="callout callout-ok"><p><strong>{b[1]}</strong>{b[2]}</p></aside>')
        elif t == 'stop':
            out.append(f'<aside class="callout callout-stop"><p><strong>{b[1]}</strong>{b[2]}</p></aside>')
        elif t == 'steps':
            first = steps is None
            if first:
                steps = b[1]
            ids = ' id="step-{}"' if first else ''
            out.append('<ol class="note-steps">' + ''.join(
                f'<li{ids.format(i) if ids else ""}><strong>{n}</strong><p>{x}</p></li>' for i, (n, x) in enumerate(b[1], 1)) + '</ol>')
    html_ = '\n'.join(out)
    # 표 아래 기호 설명 문단
    html_ = html_.replace('<p>◎ 직접 가능', '<p class="note-legend">◎ 직접 가능')
    return html_, steps


def cta_for(n):
    if n['cat'] == '원상복구·계약' and n['slug'] == 'restore-scope':
        return ('퇴거 전에 복구 범위부터 정리해 보세요', '내가 설치한 것, 원래 있던 것, 물려받은 것을 나눠 철거 범위와 협의할 부분을 짚어 드립니다.', [('wonsang#quick', '범위 간이진단', 'btn-primary'), ('diagnosis', '7분 무료 진단', 'btn-outline')])
    if n['cat'] in ('원상복구·계약', '창업·운영'):
        return ('계약 전에 점포부터 확인해 보세요', '전기 용량, 배기, 소방, 용도처럼 계약 뒤에 바꾸기 어려운 조건을 업종 기준으로 점검해 드립니다.', [('changup', '스스로창업 보기', 'btn-primary'), ('diagnosis', '7분 무료 진단', 'btn-outline')])
    if n['slug'] == 'estimate-check':
        return ('받은 견적서, 한 번 더 확인해 보세요', '공정명을 맞추고 빠진 항목, 겹친 항목, 따로 발주할 수 있는 항목을 짚어 드립니다.', [('estimate', '견적서 검증 신청', 'btn-primary'), ('diagnosis', '7분 무료 진단', 'btn-outline')])
    return ('내 현장은 어디까지 직접 할 수 있을까요?', '업종·면적·현장 상태를 넣으면 공정별로 직접 할 것, 맡길 것, 꼭 확인할 것을 나눠 드립니다.', [('diagnosis', '7분 무료 진단', 'btn-primary'), ('guide', '공정 판정 가이드', 'btn-outline')])


def note_page(n, header, footer):
    slug, url = n['slug'], f"{SITE}/note-{n['slug']}"
    title = n['seo'] + ' | 스스로연구소'
    secs, toc, howto_steps = [], [], None
    for i, (h, bs) in enumerate(n['sections'], 1):
        body, st = blocks(bs)
        if st and howto_steps is None:
            howto_steps = (h, st)
        secs.append(f'<section id="s{i}" aria-labelledby="s{i}h"><h2 id="s{i}h">{h}</h2>\n{body}\n</section>')
        toc.append(f'<li><a href="#s{i}">{h}</a></li>')
    faq = ''.join(f'<details><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in n['faq'])
    secs.append(f'<section id="faq" aria-labelledby="faqh"><h2 id="faqh">자주 묻는 질문</h2>\n<div class="faq">{faq}</div>\n</section>')
    toc.append('<li><a href="#faq">자주 묻는 질문</a></li>')
    src = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{esc(t)}</a></li>' for t, u in n['sources'])
    src_block = (f'<ul>{src}</ul>' if src else '') + '<p class="text-small">이 글은 일반적인 정보를 정리한 것이며 법률 자문이 아닙니다. 법령과 기준은 바뀔 수 있으니 계약·공사 전에 원문과 관할 기관에서 확인하세요. 계약이나 분쟁 문제는 변호사 등 전문가와 상담하세요.</p>'
    secs.append(f'<section id="sources" class="note-src" aria-labelledby="srch"><h2 id="srch">근거와 참고</h2>\n{src_block}\n'
                '<p class="note-by"><strong>스스로연구소</strong>는 상가·매장 공사를 공정별로 나눠 직접 할 것과 맡길 것을 알려 드리는 상업공간 셀프시공 연구소입니다. '
                '공간개발 경력 10년 이상, 340개 이상 공간을 기획·관리해 온 주식회사 블랭크(대표 최시준)가 운영합니다. <a href="about">연구소 소개</a></p></section>')
    toc.append('<li><a href="#sources">근거와 참고</a></li>')
    rel = ''.join(f'<li><a href="{h}"><strong>{esc(t)}</strong><span>{esc(d)}</span></a></li>' for h, t, d in n['related'])
    ch, cp, cbtn = cta_for(n)
    btns = ''.join(f'<a class="btn {c}" href="{h}">{t}</a>' for h, t, c in cbtn)

    # 구조화 데이터
    page = {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': n['title'], 'description': n['desc'], 'inLanguage': 'ko-KR',
            'isPartOf': {'@id': SITE + '/#site'}, 'breadcrumb': {'@id': url + '#bc'}, 'primaryImageOfPage': og_for(slug),
            'datePublished': DATE, 'dateModified': DATE, 'about': [{'@type': 'Thing', 'name': k} for k in n['kw'][:3]]}
    art = {'@type': 'Article', '@id': url + '#article', 'headline': n['title'], 'alternativeHeadline': n['seo'], 'description': n['desc'],
           'abstract': strip(n['answer']), 'mainEntityOfPage': {'@id': url + '#page'}, 'author': {'@id': SITE + '/#org'}, 'publisher': {'@id': SITE + '/#org'},
           'datePublished': DATE, 'dateModified': DATE, 'image': og_for(slug), 'inLanguage': 'ko-KR', 'articleSection': n['cat'], 'keywords': ', '.join(n['kw']),
           'isAccessibleForFree': True, 'speakable': {'@type': 'SpeakableSpecification', 'cssSelector': ['.note-head h1', '.note-answer p']}}
    if n['sources']:
        art['citation'] = [{'@type': 'CreativeWork', 'name': t, 'url': u} for t, u in n['sources']]
    bc = {'@type': 'BreadcrumbList', '@id': url + '#bc', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': '스스로연구소', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': '셀프시공 노트', 'item': SITE + '/notes'},
        {'@type': 'ListItem', 'position': 3, 'name': n['title'], 'item': url}]}
    fq = {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [
        {'@type': 'Question', 'name': strip(q), 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in n['faq']]}
    graph = [page, art, bc, fq, ORG_REF]
    if howto_steps:
        graph.append({'@type': 'HowTo', '@id': url + '#howto', 'name': n['title'], 'description': strip(n['answer']), 'inLanguage': 'ko-KR',
                      'step': [{'@type': 'HowToStep', 'position': i, 'name': strip(a), 'text': strip(b), 'url': f'{url}#step-{i}'}
                               for i, (a, b) in enumerate(howto_steps[1], 1)]})

    s = head(title, n['desc'], url, og_for(slug), n['kw'], 'article', ld(graph))
    s += header + f'''

<main class="note">
<article>
<header class="note-head"><div class="wrap">
  <div class="crumb"><a href="./">스스로연구소</a> › <a href="notes">셀프시공 노트</a> › {esc(n['cat'])}</div>
  <h1>{esc(n['title'])}</h1>
  <p class="note-lead">{esc(n['desc'])}</p>
  <p class="note-meta"><span>스스로연구소 셀프시공 노트</span><span><time datetime="{DATE}">{int(DATE[:4])}년 {int(DATE[5:7])}월 {int(DATE[8:])}일</time> 작성</span><a href="#sources">근거와 참고</a></p>
</div></header>

<div class="wrap note-layout">
<nav class="note-toc" aria-label="이 글의 목차"><h2>목차</h2><details open><summary>목차 보기</summary><ol>
{''.join(toc)}
</ol></details></nav>
<script>(function(d){{if(d&&window.innerWidth<=900)d.removeAttribute('open')}})(document.querySelector('.note-toc details'));</script>
<div class="note-body">
<section class="note-answer" aria-labelledby="ansh"><h2 id="ansh">핵심 답</h2><p>{n['answer']}</p></section>
{chr(10).join(secs)}
</div>
</div>
</article>

<section class="note-rel" aria-labelledby="relh"><div class="wrap">
  <h2 id="relh">함께 보면 좋은 곳</h2>
  <ul>{rel}</ul>
</div></section>

<section class="note-cta"><div class="wrap">
  <div><h2>{ch}</h2><p>{cp}</p></div>
  <div class="btns">{btns}</div>
</div></section>
</main>

''' + footer + TAIL
    return s


def hub_page(header, footer):
    url = SITE + '/notes'
    title = '셀프시공 노트 · 상가 인테리어·원상복구·셀프 시공 방법 정리 | 스스로연구소'
    desc = '상가 원상복구 범위, 계약 전 점포 확인, 인테리어 공정 순서와 견적서 보는 법, 페인트·데코타일·필름·실리콘·조명 셀프 시공 방법까지. 질문에 먼저 답하고 근거와 순서를 붙였습니다.'
    jump = ''.join(f'<li><a href="#{cid}">{c}</a></li>' for c, cid, _ in CATS)
    groups = []
    for c, cid, cd in CATS:
        items = ''.join(f'<li><a href="note-{n["slug"]}"><strong>{esc(n["title"])}</strong><span>{esc(n["desc"])}</span></a></li>' for n in NOTES if n['cat'] == c)
        groups.append(f'<section class="notes-cat" id="{cid}" aria-labelledby="{cid}h"><h2 id="{cid}h">{c}</h2><p>{cd}</p><ul>{items}</ul></section>')
    graph = [
        {'@type': 'CollectionPage', '@id': url + '#page', 'url': url, 'name': '셀프시공 노트', 'description': desc, 'inLanguage': 'ko-KR',
         'isPartOf': {'@id': SITE + '/#site'}, 'publisher': {'@id': SITE + '/#org'}, 'dateModified': DATE,
         'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(NOTES), 'itemListElement': [
             {'@type': 'ListItem', 'position': i, 'url': f"{SITE}/note-{n['slug']}", 'name': n['title']} for i, n in enumerate(NOTES, 1)]}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': '스스로연구소', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': '셀프시공 노트', 'item': url}]},
        ORG_REF]
    s = head(title, desc, url, og_for('hub'), None, 'website', ld(graph))
    s += header + f'''

<main class="note">
<section class="notes-hero"><div class="wrap">
  <div class="crumb"><a href="./">스스로연구소</a> › <a href="resources">자료실</a> › 셀프시공 노트</div>
  <h1>셀프시공 노트</h1>
  <p>상가와 매장을 고치거나 비울 때 자주 묻는 질문을 골라, 답을 먼저 쓰고 근거와 순서를 붙였습니다. 수치와 기준은 스스로연구소 자료실과 같은 기준을 씁니다.</p>
  <ul class="notes-jump">{jump}</ul>
</div></section>
<section class="notes-list"><div class="wrap">
{chr(10).join(groups)}
</div></section>
<section class="note-cta"><div class="wrap">
  <div><h2>찾는 내용이 없다면</h2><p>공정별 판정, 도구·자재, 계산기는 자료실에 있습니다. 내 현장 이야기는 7분 진단으로 바로 확인할 수 있습니다.</p></div>
  <div class="btns"><a class="btn btn-primary" href="diagnosis">7분 무료 진단</a><a class="btn btn-outline" href="resources">자료실 가기</a></div>
</div></section>
</main>

''' + footer + TAIL
    return s


def rss():
    dt = datetime.strptime(DATE, '%Y-%m-%d').replace(hour=9, tzinfo=KST)
    items = ''.join(f'''
  <item>
    <title>{esc(n['title'])}</title>
    <link>{SITE}/note-{n['slug']}</link>
    <guid isPermaLink="true">{SITE}/note-{n['slug']}</guid>
    <category>{esc(n['cat'])}</category>
    <description>{esc(n['desc'])}</description>
    <pubDate>{format_datetime(dt)}</pubDate>
  </item>''' for n in NOTES)
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>스스로연구소 셀프시공 노트</title>
  <link>{SITE}/notes</link>
  <atom:link href="{SITE}/rss.xml" rel="self" type="application/rss+xml"/>
  <description>상가·매장 셀프 인테리어, 원상복구, 공정 순서, 견적서 보는 법과 셀프 시공 방법을 정리합니다.</description>
  <language>ko</language>
  <lastBuildDate>{format_datetime(dt)}</lastBuildDate>{items}
</channel>
</rss>
'''


# ───────── 사이트맵
ORDER = ['index', 'diagnosis', 'sigongso', 'wonsang', 'changup', 'gonggan', 'estimate', 'guide', 'pricing', 'about', 'contact',
         'resources', 'notes', 'catalog', 'tools', 'materials', 'stores', 'checklist', 'calc', 'budget', 'mall', 'cctv', 'house']


def lastmod(f):
    try:
        out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', f], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except Exception:
        out = ''
    dirty = subprocess.run(['git', 'status', '--porcelain', '--', f], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return DATE if (dirty or not out) else out


def sitemap():
    pages = [f[:-5] for f in os.listdir(ROOT) if f.endswith('.html') and f not in PRIVATE]
    rank = {p: i for i, p in enumerate(ORDER)}
    notes = sorted(p for p in pages if p.startswith('note-'))
    kits = sorted(p for p in pages if p.startswith('kit-'))
    houses = sorted(p for p in pages if p.startswith('house-'))
    rest = sorted((p for p in pages if p not in rank and p not in notes and p not in kits and p not in houses))
    seq = sorted((p for p in pages if p in rank), key=rank.get) + notes + kits + houses + rest
    rows = []
    for p in seq:
        loc = SITE + '/' if p == 'index' else f'{SITE}/{p}'
        rows.append(f'  <url><loc>{loc}</loc><lastmod>{lastmod(p + ".html")}</lastmod></url>')
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(rows) + '\n</urlset>\n', seq


# ───────── llms.txt
def page_desc(p):
    s = rd(p + '.html')
    t = re.search(r'<title>(.*?)</title>', s, re.S)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    return (html.unescape(t.group(1)).split(' | ')[0].strip() if t else p), (html.unescape(d.group(1)) if d else '')


def llms(seq):
    def line(p):
        t, d = page_desc(p)
        loc = SITE + '/' if p == 'index' else f'{SITE}/{p}'
        return f'- [{t}]({loc}): {d}'
    svc = ['index', 'diagnosis', 'sigongso', 'wonsang', 'changup', 'gonggan', 'estimate', 'pricing', 'about', 'contact']
    lib = ['guide', 'resources', 'catalog', 'tools', 'materials', 'stores', 'checklist', 'calc', 'budget', 'cctv']
    shop = ['mall'] + [p for p in seq if p.startswith('kit-')]
    house = ['house'] + [p for p in seq if p.startswith('house-')]
    notes = ['notes'] + [p for p in seq if p.startswith('note-')]
    return '\n'.join([
        '# 스스로연구소 (SEUSEURO LAB)',
        '',
        '> 상가·매장 같은 상업공간 공사를 공정별로 나눠, 직접 할 수 있는 공정과 업체에 맡길 공정, 꼭 확인할 공정을 알려 주는 상업공간 셀프시공 연구소입니다. '
        '무료 공사비 절감 진단, 인테리어 견적서 검증, 원상복구 범위 진단, 계약 전 점포 진단, 공실 상가 진단과 셀프시공 자료실, 공정별 자재 키트(스스로몰)를 운영합니다. '
        '운영사는 주식회사 블랭크(대표 최시준)이며, 공간개발 경력 10년 이상, 340개 이상 공간을 기획·관리했습니다.',
        '',
        '- 서비스 지역: 대한민국. 문의 spaceblank0100@gmail.com, 010-2384-9580',
        '- 공정 판정은 법률(자격 필요 여부)·안전·숙련·재시공·경제성 다섯 기준으로 나눕니다. 전기 배선 신설·콘센트 증설·가스·소방시설·구조 변경은 등록 업체 공정으로 봅니다.',
        '- 스스로몰의 구매 링크는 쿠팡 파트너스 제휴 링크입니다.',
        '- 페이지의 판정과 정보는 참고 자료이며 법률 자문이 아닙니다.',
        '',
        '## 서비스', *[line(p) for p in svc],
        '',
        '## 셀프시공 노트 (질문별 해설)', *[line(p) for p in notes],
        '',
        '## 자료실·도구', *[line(p) for p in lib],
        '',
        '## 스스로몰 (공정별 자재 키트)', *[line(p) for p in shop],
        '',
        '## 스스로하우스 (집 셀프 수리, 단계별 그림 가이드)', *[line(p) for p in house],
        '',
        '## Optional',
        f'- [사이트맵]({SITE}/sitemap.xml)',
        f'- [노트 RSS]({SITE}/rss.xml)',
        f'- [개인정보처리방침]({SITE}/privacy)',
        f'- [이용약관]({SITE}/terms)',
        '',
    ])


def og_cards():
    """공유 이미지 목록을 만들고 og.js 로 그립니다 (python3 tools/seo/build.py --og)"""
    cards = [{'file': f"note-{n['slug']}", 'title': n['title'], 'cat': n['cat']} for n in NOTES]
    cards.append({'file': 'note-hub', 'title': '상가·매장 셀프시공, 질문별로 답을 먼저 정리했습니다', 'cat': '원상복구 · 공정 순서 · 견적서 · 셀프 시공 방법'})
    tmp = os.path.join(ROOT, 'tools', 'seo', '.og-cards.json')
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(cards, f, ensure_ascii=False)
    env = dict(os.environ)
    env.setdefault('NODE_PATH', subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
    subprocess.run(['node', os.path.join(HERE, 'og.js'), tmp], check=True, env=env)
    os.remove(tmp)


def main():
    if '--og' in sys.argv:
        og_cards()
    n = ensure_footer_link()
    header, footer = chrome()
    for note in NOTES:
        wr(f"note-{note['slug']}.html", note_page(note, header, footer))
    wr('notes.html', hub_page(header, footer))
    wr('rss.xml', rss())
    sm, seq = sitemap()
    wr('sitemap.xml', sm)
    wr('llms.txt', llms(seq))
    print(f'footer +{n}, notes {len(NOTES)}, sitemap {len(seq)} urls')


if __name__ == '__main__':
    main()
