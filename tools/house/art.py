# -*- coding: utf-8 -*-
"""스스로하우스 그림 부품

단계 그림은 360×240 캔버스에 부품을 조합해 그립니다.
선은 네이비, 강조는 오렌지, 바탕은 따뜻한 미색. 그림 안 글자는 페이지 글꼴(Pretendard)을 씁니다.
"""
import math

INK = '#0D1B2A'
SLEEVE = '#2F4A66'
PAPER = '#FBF7F0'
WALL = '#F3ECE0'
WALL2 = '#E7DCCB'
CONC = '#D9DCE0'
CONC2 = '#B9BFC7'
GYP = '#F6F3EC'
WOOD = '#DDAF73'
WOOD2 = '#C08A4E'
METAL = '#C3CAD3'
METAL2 = '#8A96A4'
OR = '#FF6A00'
OR_L = '#FFE3CC'
OR_M = '#FFB27A'
WATER = '#8EC2EA'
WATER_L = '#DCEDF9'
GREEN = '#1E7B4F'
GREEN_L = '#E3F2E9'
RED = '#C8372D'
RED_L = '#FBE4E1'
SKIN = '#F4CDAA'
WHITE = '#FFFFFF'
TILE_G = '#C9CED4'
SW = 2.2

_uid = [0]


def uid(p='u'):
    _uid[0] += 1
    return f'{p}{_uid[0]}'


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def svg(body, title='', w=360, h=240, bg=True, cls='hi'):
    t = f'<title>{esc(title)}</title>' if title else ''
    b = f'<rect width="{w}" height="{h}" rx="14" fill="{PAPER}"/>' if bg else ''
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img"'
            f'{" aria-label=" + chr(34) + esc(title) + chr(34) if title else ""} fill="none" stroke-linecap="round" stroke-linejoin="round">'
            f'{t}{b}{body}</svg>')


def G(body, x=0, y=0, r=0, s=1, sx=None):
    t = f'translate({x:g} {y:g})'
    if r:
        t += f' rotate({r:g})'
    if sx is not None:
        t += f' scale({sx:g} {s:g})'
    elif s != 1:
        t += f' scale({s:g})'
    return f'<g transform="{t}">{body}</g>'


def rect(x, y, w, h, fill='none', stroke=INK, sw=SW, rx=0, extra=''):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}" fill="{fill}"{st}{extra}/>'


def circle(cx, cy, r, fill='none', stroke=INK, sw=SW, extra=''):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="{fill}"{st}{extra}/>'


def ellipse(cx, cy, rx, ry, fill='none', stroke=INK, sw=SW):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<ellipse cx="{cx:g}" cy="{cy:g}" rx="{rx:g}" ry="{ry:g}" fill="{fill}"{st}/>'


def line(x1, y1, x2, y2, stroke=INK, sw=SW, dash=None, op=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    o = f' opacity="{op}"' if op else ''
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{stroke}" stroke-width="{sw}"{d}{o}/>'


def path(d, fill='none', stroke=INK, sw=SW, dash=None, op=None):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    ds = f' stroke-dasharray="{dash}"' if dash else ''
    o = f' opacity="{op}"' if op else ''
    return f'<path d="{d}" fill="{fill}"{st}{ds}{o}/>'


def poly(pts, fill='none', stroke=INK, sw=SW):
    p = ' '.join(f'{a:g},{b:g}' for a, b in pts)
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<polygon points="{p}" fill="{fill}"{st}/>'


def text(x, y, s, size=12, fill=INK, anchor='middle', weight=600):
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" stroke="none" text-anchor="{anchor}" '
            f'font-weight="{weight}" font-family="Pretendard Variable, Pretendard, sans-serif">{esc(s)}</text>')


def tw(s, size=12):
    """대략적인 글자 폭"""
    w = 0
    for ch in str(s):
        w += size * (0.98 if ord(ch) > 0x2000 else 0.58)
    return w


# ───────── 표시
def label(x, y, s, kind='ink', size=12, anchor='middle'):
    col = {'ink': (INK, WHITE), 'or': (OR, WHITE), 'ok': (GREEN, WHITE), 'no': (RED, WHITE),
           'soft': (WHITE, INK), 'orl': (OR_L, INK)}[kind]
    w = tw(s, size) + 16
    h = size + 10
    x0 = x - w / 2 if anchor == 'middle' else (x if anchor == 'start' else x - w)
    stroke = f' stroke="{INK}" stroke-width="1.4"' if kind in ('soft', 'orl') else ''
    return (f'<rect x="{x0:g}" y="{y - h / 2:g}" width="{w:g}" height="{h:g}" rx="{h / 2:g}" fill="{col[0]}"{stroke}/>'
            + text(x0 + w / 2, y + size * 0.36, s, size, col[1]))


def note(x, y, s, size=11, fill=INK, anchor='middle', weight=500):
    return text(x, y, s, size, fill, anchor, weight)


def arrow(x1, y1, x2, y2, color=OR, sw=3, head=9, curve=0, dash=None):
    if curve:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        cx, cy = mx - dy / L * curve, my + dx / L * curve
        d = f'M{x1:g} {y1:g} Q{cx:g} {cy:g} {x2:g} {y2:g}'
        ang = math.atan2(y2 - cy, x2 - cx)
    else:
        d = f'M{x1:g} {y1:g} L{x2:g} {y2:g}'
        ang = math.atan2(y2 - y1, x2 - x1)
    a1, a2 = ang + math.radians(150), ang - math.radians(150)
    hp = [(x2, y2), (x2 + head * math.cos(a1), y2 + head * math.sin(a1)), (x2 + head * math.cos(a2), y2 + head * math.sin(a2))]
    return path(d, stroke=color, sw=sw, dash=dash) + poly(hp, fill=color, stroke=color, sw=1.2)


def rot_arrow(cx, cy, r, a0, a1, color=OR, sw=3, head=8):
    """원호 화살표 (각도: 도, 시계방향 양수)"""
    t0, t1 = math.radians(a0), math.radians(a1)
    x0, y0 = cx + r * math.cos(t0), cy + r * math.sin(t0)
    x1, y1 = cx + r * math.cos(t1), cy + r * math.sin(t1)
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 1 if a1 > a0 else 0
    d = f'M{x0:g} {y0:g} A{r:g} {r:g} 0 {large} {sweep} {x1:g} {y1:g}'
    tang = t1 + (math.pi / 2 if sweep else -math.pi / 2)
    a1r, a2r = tang + math.radians(150), tang - math.radians(150)
    hp = [(x1, y1), (x1 + head * math.cos(a1r), y1 + head * math.sin(a1r)), (x1 + head * math.cos(a2r), y1 + head * math.sin(a2r))]
    return path(d, stroke=color, sw=sw) + poly(hp, fill=color, stroke=color, sw=1.2)


def badge_ok(x, y, r=13):
    return circle(x, y, r, GREEN, WHITE, 2) + path(f'M{x - 6:g} {y:g} l4 4 l8 -9', stroke=WHITE, sw=2.6)


def badge_no(x, y, r=13):
    return circle(x, y, r, RED, WHITE, 2) + path(f'M{x - 5:g} {y - 5:g} l10 10 M{x + 5:g} {y - 5:g} l-10 10', stroke=WHITE, sw=2.6)


def badge_warn(x, y, r=13):
    return (poly([(x, y - r), (x + r * 1.05, y + r * 0.8), (x - r * 1.05, y + r * 0.8)], OR, WHITE, 2)
            + line(x, y - 4, x, y + 3, WHITE, 2.6) + circle(x, y + 7.5, 1.4, WHITE, None))


def num(x, y, n, r=11):
    return circle(x, y, r, INK, None) + text(x, y + 4.2, str(n), 12, WHITE, weight=700)


def zoom(cx, cy, r, inner, ring=OR):
    """돋보기 원 (inner 는 원 중심 기준 좌표로 그립니다)"""
    i = uid('z')
    return (f'<defs><clipPath id="{i}"><circle cx="{cx:g}" cy="{cy:g}" r="{r - 1:g}"/></clipPath></defs>'
            + circle(cx, cy, r, WHITE, None)
            + f'<g clip-path="url(#{i})">{G(inner, cx, cy)}</g>'
            + circle(cx, cy, r, 'none', ring, 3))


def ground(y=214, x0=0, x1=360):
    return line(x0 + 14, y, x1 - 14, y, WALL2, 3)


def sparkle(x, y, s=1, color=OR):
    return G(path('M0 -7 L1.6 -1.6 L7 0 L1.6 1.6 L0 7 L-1.6 1.6 L-7 0 L-1.6 -1.6 Z', color, None), x, y, s=s)


def sound(x, y, color=OR, flip=False):
    k = -1 if flip else 1
    return (path(f'M{x:g} {y - 8:g} q{6 * k} 8 0 16', stroke=color, sw=2)
            + path(f'M{x + 7 * k:g} {y - 13:g} q{9 * k} 13 0 26', stroke=color, sw=2))


# ───────── 벽
def wall_front(x, y, w, h, fill=WALL, paper=True):
    s = rect(x, y, w, h, fill, None)
    if paper:
        for i in range(int(x) + 18, int(x + w), 22):
            s += line(i, y + 6, i, y + h - 6, WALL2, 1, op=.55)
    return s


def wall_section_conc(x, y, w, h, finish=True):
    """콘크리트 벽 단면 (오른쪽이 벽 속)"""
    s = rect(x, y, w, h, CONC, None)
    import random
    rnd = random.Random(int(x * 7 + y * 13 + w))
    for _ in range(int(w * h / 260)):
        cx, cy = x + 4 + rnd.random() * (w - 8), y + 4 + rnd.random() * (h - 8)
        r = 1 + rnd.random() * 2.2
        s += circle(cx, cy, r, CONC2, None)
    if finish:
        s += rect(x - 4, y, 4, h, WHITE, None) + line(x - 4, y, x - 4, y + h, INK, 1.6)
    s += line(x, y, x, y + h, INK, 1.6)
    return s


def wall_section_gyp(x, y, w, h, stud_y=None, metal=False):
    """석고보드 단면 (왼쪽 9.5mm 보드, 뒤는 빈 공간, 스터드)"""
    s = rect(x, y, 9, h, GYP, INK, 1.6)
    s += rect(x + 9, y, w - 9, h, '#EFEAE0', None, extra=' opacity=".6"')
    s += line(x + 9, y, x + 9, y + h, INK, 1.2, dash='2 3')
    if stud_y is not None:
        if metal:
            s += path(f'M{x + 9:g} {stud_y:g} h40 M{x + 9:g} {stud_y + 30:g} h40 M{x + 49:g} {stud_y:g} v30', stroke=METAL2, sw=2.4)
        else:
            s += rect(x + 9, stud_y, 50, 30, WOOD, INK, 1.6)
            s += path(f'M{x + 14:g} {stud_y + 9:g} q15 -4 40 2 M{x + 14:g} {stud_y + 20:g} q18 4 40 -1', stroke=WOOD2, sw=1)
    return s


def tiles_front(x, y, w, h, size=34, fill=WHITE, grout=TILE_G):
    s = rect(x, y, w, h, fill, None)
    xx = x + size
    while xx < x + w:
        s += line(xx, y, xx, y + h, grout, 2.4)
        xx += size
    yy = y + size
    while yy < y + h:
        s += line(x, yy, x + w, yy, grout, 2.4)
        yy += size
    return s


def floor_band(y, x0=14, x1=346, fill=WALL2):
    return rect(x0, y, x1 - x0, 240 - 14 - y, fill, None, rx=0)


# ───────── 손
def hand(x, y, r=0, s=1, flip=False, pose='grip', sleeve=SLEEVE):
    """오른손 (손목에서 왼쪽으로 소매). 원점은 쥔 주먹 가운데."""
    if pose == 'grip':
        body = (rect(-62, -13, 30, 26, sleeve, INK, 1.8, rx=4)
                + path('M-34 -13 C-24 -19 -8 -19 2 -13 C10 -8 11 8 3 13 C-7 19 -24 19 -34 13 Z', SKIN, INK, 1.8)
                + path('M-2 -12 C4 -9 6 -3 4 0 M-2 0 C4 2 6 7 2 11', stroke=INK, sw=1.3)
                + path('M-24 -15 C-18 -24 -6 -25 0 -17', SKIN, INK, 1.8))
    elif pose == 'point':
        body = (rect(-62, -13, 30, 26, sleeve, INK, 1.8, rx=4)
                + path('M-34 -13 C-22 -18 -6 -16 0 -9 L26 -9 C31 -9 31 -1 26 -1 L4 -1 C9 4 6 13 -4 14 C-16 18 -26 17 -34 13 Z', SKIN, INK, 1.8)
                + path('M-6 4 C-1 6 0 10 -4 12', stroke=INK, sw=1.3))
    elif pose == 'flat':
        body = (rect(-62, -12, 30, 24, sleeve, INK, 1.8, rx=4)
                + path('M-34 -12 L18 -12 C26 -12 26 0 18 0 L10 0 L10 4 C10 12 -8 14 -34 12 Z', SKIN, INK, 1.8)
                + path('M-2 -12 v-6 c0 -4 8 -4 8 0 v6', SKIN, INK, 1.6)
                + path('M0 -6 h14 M0 -1 h12', stroke=INK, sw=1.1, op=.5))
    elif pose == 'pinch':
        body = (rect(-62, -13, 30, 26, sleeve, INK, 1.8, rx=4)
                + path('M-34 -13 C-22 -18 -8 -16 -2 -10 L12 -6 C17 -5 17 1 12 1 L0 0 C4 6 2 13 -8 14 C-18 17 -27 16 -34 13 Z', SKIN, INK, 1.8)
                + path('M-6 -15 C2 -20 12 -16 14 -10', SKIN, INK, 1.8))
    else:
        body = ''
    return G(body, x, y, r, s, sx=(-s if flip else None))


# ───────── 공구
def drill(x, y, r=0, s=1, bit=46, hammer=False, tape_at=None):
    """무선 드릴. 원점은 척 끝, +x 방향으로 날."""
    b = ''
    b += line(0, 0, bit, 0, METAL2, 4)
    b += path(f'M{bit - 18:g} -2 l4 4 M{bit - 12:g} -2 l4 4 M{bit - 6:g} -2 l4 4', stroke=INK, sw=1, op=.6)
    if tape_at is not None:
        b += rect(tape_at - 3, -4, 6, 8, OR, None)
    b += rect(-24, -9, 24, 18, METAL, INK, 1.8, rx=3)
    b += path('M-24 -18 L-92 -18 C-102 -18 -104 18 -92 18 L-24 18 Z', OR if not hammer else '#2F6FB3', INK, 2)
    b += path('M-80 18 L-66 60 L-44 60 L-50 18', '#26394D', INK, 2)
    b += rect(-74, 58, 40, 15, '#26394D', INK, 2, rx=3)
    b += rect(-56, 22, 6, 10, METAL2, INK, 1.2, rx=2)
    b += line(-86, -8, -60, -8, INK, 1.2, op=.4)
    return G(b, x, y, r, s)


def screwdriver(x, y, r=0, s=1, tip='+', handle=OR):
    """원점은 날 끝, 손잡이는 -x"""
    b = line(0, 0, -40, 0, METAL2, 4)
    b += rect(-84, -9, 44, 18, handle, INK, 2, rx=8)
    b += line(-78, -3, -46, -3, INK, 1, op=.35) + line(-78, 3, -46, 3, INK, 1, op=.35)
    return G(b, x, y, r, s)


def level(x, y, w=120, r=0, ok=True):
    b = rect(0, -9, w, 18, '#F2C230', INK, 2, rx=3)
    b += rect(w / 2 - 14, -5, 28, 10, '#DDF3C7', INK, 1.4, rx=5)
    b += circle(w / 2 + (0 if ok else 7), 0, 3.5, '#8CC63F' if ok else '#E79C2B', INK, 1)
    b += line(w / 2 - 6, -5, w / 2 - 6, 5, INK, 1) + line(w / 2 + 6, -5, w / 2 + 6, 5, INK, 1)
    return G(b, x, y, r)


def tape_measure(x, y, length=90, r=0, vertical=True):
    """줄자 몸통 + 테이프"""
    b = rect(0, -2, length, 10, '#F5D547', INK, 1.6)
    for i in range(8, int(length), 8):
        b += line(i, -2, i, 2 if i % 40 else 5, INK, 1)
    b += rect(-34, -18, 34, 32, OR, INK, 2, rx=8) + circle(-17, -2, 6, WHITE, INK, 1.4)
    b += rect(length - 2, -5, 5, 16, METAL2, INK, 1.2)
    return G(b, x, y, r)


def stud_finder(x, y, r=0, lit=True):
    b = rect(-22, -32, 44, 64, '#F4F6F8', INK, 2, rx=10)
    b += rect(-14, -22, 28, 16, '#1E2F40', None, rx=3)
    b += rect(-10, -18, 20, 8, '#7EE081' if lit else '#4B5B6A', None, rx=2)
    b += circle(0, 12, 6, OR, INK, 1.4)
    b += path('M-22 26 h44', stroke=INK, sw=1.4)
    return G(b, x, y, r)


def pencil(x, y, r=0, s=1):
    b = rect(-60, -5, 50, 10, '#F2C230', INK, 1.8, rx=1)
    b += poly([(-10, -5), (4, 0), (-10, 5)], '#F2DEC0', INK, 1.6) + poly([(0, -1.6), (4, 0), (0, 1.6)], INK, None)
    b += rect(-66, -5, 6, 10, '#E88', INK, 1.6, rx=2)
    return G(b, x, y, r, s)


def mark_x(x, y, color=OR, s=6):
    return path(f'M{x - s:g} {y - s:g} L{x + s:g} {y + s:g} M{x + s:g} {y - s:g} L{x - s:g} {y + s:g}', stroke=color, sw=2.4)


def cross_mark(x, y, color=INK, s=9):
    return path(f'M{x - s:g} {y:g} h{2 * s:g} M{x:g} {y - s:g} v{2 * s:g}', stroke=color, sw=1.8)


def screw(x, y, r=0, length=30, head='pan', s=1):
    """원점은 머리 가운데, +x 방향으로 나사"""
    b = path(f'M0 -3.5 L{length - 5:g} -3.5 L{length:g} 0 L{length - 5:g} 3.5 L0 3.5 Z', METAL, INK, 1.4)
    for i in range(4, int(length) - 4, 5):
        b += line(i, -3.5, i + 3, 3.5, INK, 1, op=.55)
    if head == 'pan':
        b += path('M0 -7 C-6 -7 -6 7 0 7 Z', METAL, INK, 1.6)
    else:
        b += poly([(0, -7), (-5, -7), (-5, 7), (0, 7)], METAL, INK, 1.6)
    return G(b, x, y, r, s)


def anchor_plastic(x, y, length=34, r=0, open_=False):
    """플라스틱 앵커(칼블럭). 원점은 앵커 입구, +x 로 들어감"""
    sp = 3 if open_ else 0
    b = path(f'M0 -6 L{length:g} {-4 - sp:g} L{length:g} {4 + sp:g} L0 6 Z', '#F6E7A8', INK, 1.6)
    b += rect(-3, -8, 4, 16, '#F6E7A8', INK, 1.4)
    for i in range(6, int(length) - 2, 6):
        b += line(i, -5.5, i, 5.5, INK, 1, op=.45)
    return G(b, x, y, r)


def anchor_toggle(x, y, r=0, opened=True):
    """석고보드용 토글(날개) 앵커 뒤쪽 날개. 원점은 보드 뒷면"""
    if opened:
        b = path('M0 -2 L4 -2 L4 -18 L10 -18 L10 18 L4 18 L4 2 L0 2', METAL, INK, 1.6)
    else:
        b = path('M0 -3 L30 -3 L30 3 L0 3 Z', METAL, INK, 1.6)
    return G(b, x, y, r)


def caulk_gun(x, y, r=0, s=1):
    """원점은 노즐 끝, 몸통은 -x"""
    b = poly([(0, -2), (-26, -7), (-26, 7), (0, 2)], WHITE, INK, 1.6)
    b += rect(-96, -12, 70, 24, '#F7F7F2', INK, 2, rx=4)
    b += rect(-80, -12, 40, 24, OR_L, None) + text(-60, 4, '실리콘', 9, INK)
    b += rect(-104, -15, 10, 30, METAL2, INK, 1.6, rx=2)
    b += line(-140, 0, -104, 0, METAL2, 4)
    b += path('M-104 14 L-112 52 L-100 54 L-96 18', '#26394D', INK, 1.8)
    b += path('M-112 10 L-128 48 L-118 52 L-104 16', OR, INK, 1.8)
    return G(b, x, y, r, s)


def putty_knife(x, y, r=0, s=1, w=40):
    """헤라. 원점은 날 끝 가운데, 손잡이 -x"""
    b = poly([(0, -w / 2), (0, w / 2), (-34, 7), (-34, -7)], METAL, INK, 1.8)
    b += rect(-80, -8, 46, 16, OR, INK, 2, rx=6)
    return G(b, x, y, r, s)


def sanding_block(x, y, r=0):
    b = rect(-24, -12, 48, 24, '#5B6E82', INK, 2, rx=5) + rect(-26, 8, 52, 6, '#D7B98A', INK, 1.4, rx=2)
    return G(b, x, y, r)


def roller(x, y, r=0, s=1, wet=True):
    """원점은 롤러 가운데"""
    b = rect(-30, -12, 60, 24, OR_L if not wet else '#F4EFE6', INK, 2, rx=10)
    b += path('M30 0 h12 v-40 h-58 v-16', stroke=INK, sw=3)
    b += rect(-22, -74, 12, 22, OR, INK, 2, rx=4)
    return G(b, x, y, r, s)


def brush(x, y, r=0, s=1):
    """원점은 붓 끝, 손잡이 -x"""
    b = poly([(0, -10), (0, 10), (-22, 9), (-22, -9)], '#E9D5B0', INK, 1.8)
    b += rect(-34, -10, 12, 20, METAL, INK, 1.8)
    b += path('M-34 -6 L-80 -4 C-86 -4 -86 4 -80 4 L-34 6 Z', OR, INK, 1.8)
    return G(b, x, y, r, s)


def tape_strip(x1, y1, x2, y2, w=8, color='#F4D06F'):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    L = math.hypot(x2 - x1, y2 - y1)
    return G(rect(0, -w / 2, L, w, color, INK, 1.2, rx=1), x1, y1, ang)


def wrench(x, y, r=0, s=1):
    """몽키스패너. 원점은 입"""
    b = path('M-8 -12 L8 -12 L8 -4 L2 -4 L2 4 L8 4 L8 12 L-8 12 Z', METAL, INK, 1.8)
    b += rect(-74, -6, 66, 12, METAL, INK, 1.8, rx=6)
    b += circle(-66, 0, 3, PAPER, INK, 1.2)
    return G(b, x, y, r, s)


def pliers(x, y, r=0, s=1):
    """워터펌프 플라이어. 원점은 입"""
    b = path('M0 -10 L-18 -6 L-22 0 L-18 6 L0 10', METAL, INK, 1.8)
    b += path('M-20 -4 L-80 -14 L-80 -6 L-22 4', '#2F6FB3', INK, 1.8)
    b += path('M-20 4 L-80 14 L-80 6 L-22 -4', '#2F6FB3', INK, 1.8)
    b += circle(-20, 0, 3, METAL2, INK, 1.2)
    return G(b, x, y, r, s)


def tester_pen(x, y, r=0, lit=False):
    """비접촉 검전기. 원점은 끝"""
    b = path('M0 -6 L-14 -9 L-14 9 L0 6 Z', '#F2C230' if not lit else '#FF4D3D', INK, 1.6)
    b += rect(-80, -9, 66, 18, '#F4F6F8', INK, 1.8, rx=6)
    b += rect(-60, -4, 26, 8, '#2F6FB3', None, rx=3)
    if lit:
        b += path('M6 -12 l6 -6 M8 0 h8 M6 12 l6 6', stroke=RED, sw=2)
    return G(b, x, y, r)


def ladder(x, y, h=150):
    b = line(0, 0, -22, h, METAL2, 4) + line(40, 0, 62, h, METAL2, 4)
    for i in range(1, 5):
        t = i * h / 5
        b += line(-22 * t / h + 2, t, 40 + 22 * t / h - 2, t, METAL2, 3)
    b += rect(-6, -6, 52, 8, METAL, INK, 1.4, rx=2)
    return G(b, x, y)


def bucket(x, y, s=1, fill=WHITE, liquid=None):
    b = path('M-22 -24 L22 -24 L18 20 L-18 20 Z', fill, INK, 2)
    if liquid:
        b += ellipse(0, -24, 22, 5, liquid, INK, 1.6)
    b += path('M-22 -24 C-22 -48 22 -48 22 -24', stroke=INK, sw=1.6)
    return G(b, x, y, s=s)


def sponge(x, y, r=0):
    return G(rect(-18, -10, 36, 20, '#F8E36B', INK, 1.8, rx=4) + rect(-18, 2, 36, 8, '#5AA469', INK, 1.4, rx=2), x, y, r)


def cutter(x, y, r=0, s=1):
    """커터칼. 원점은 날 끝"""
    b = poly([(0, 0), (-16, -5), (-16, 3)], METAL, INK, 1.4)
    b += rect(-70, -7, 54, 14, OR, INK, 1.8, rx=3) + rect(-60, -3, 20, 6, '#26394D', None, rx=2)
    return G(b, x, y, r, s)


def spray_bottle(x, y, s=1):
    b = path('M-14 -10 L14 -10 L16 40 L-16 40 Z', WATER_L, INK, 2)
    b += rect(-8, -26, 16, 16, WHITE, INK, 1.8) + path('M8 -22 L24 -22 L24 -16 L8 -16', WHITE, INK, 1.6)
    b += path('M-6 -10 L-10 6', stroke=INK, sw=1.6)
    return G(b, x, y, s=s)


def towel(x, y, w=40):
    return path(f'M{x:g} {y:g} h{w:g} l-4 22 h{-w + 8:g} Z', '#BFD7EA', INK, 1.8)


def heat_gun(x, y, r=0):
    b = rect(-60, -12, 60, 24, '#2F6FB3', INK, 2, rx=6) + rect(0, -8, 22, 16, METAL2, INK, 1.8, rx=2)
    b += path('M-44 12 L-50 50 L-32 50 L-28 12', '#26394D', INK, 1.8)
    b += path('M26 -6 q6 6 0 12 M32 -9 q8 9 0 18', stroke=OR, sw=1.8)
    return G(b, x, y, r)


def squeegee(x, y, r=0):
    b = rect(-6, -26, 12, 52, '#2F6FB3', INK, 1.8, rx=3) + rect(4, -24, 4, 48, '#26394D', None)
    return G(b, x, y, r)


def spline_roller(x, y, r=0):
    b = circle(0, 0, 9, METAL, INK, 1.8) + circle(0, 0, 2.5, INK, None)
    b += rect(-64, -6, 54, 12, OR, INK, 1.8, rx=5)
    return G(b, x, y, r)


# ───────── 사물
def tv(x, y, w=150, h=90, on=False):
    b = rect(0, 0, w, h, '#1E2A37', INK, 2.4, rx=4)
    b += rect(6, 6, w - 12, h - 12, '#33475C' if not on else '#6FA8DC', None, rx=2)
    b += path(f'M{w * .55:g} 10 l{w * .3:g} {h * .45:g}', stroke=WHITE, sw=2, op=.18)
    return G(b, x, y)


def bracket_plate(x, y, w=70, h=50):
    b = rect(0, 0, w, h, '#3A4A5C', INK, 2, rx=3)
    for cx in (12, w - 12):
        for cy in (12, h - 12):
            b += circle(cx, cy, 4, PAPER, INK, 1.4)
    b += rect(w / 2 - 8, 6, 16, h - 12, '#4E6075', INK, 1.4, rx=2)
    return G(b, x, y)


def shelf(x, y, w=150, d=14):
    b = rect(0, 0, w, d, WOOD, INK, 2, rx=2) + line(6, d / 2, w - 6, d / 2 + 1, WOOD2, 1.2)
    return G(b, x, y)


def shelf_bracket(x, y, s=1):
    b = path('M0 0 L0 44 L6 44 L6 8 L38 8 L38 0 Z', '#3A4A5C', INK, 1.8)
    b += path('M6 38 L32 8', stroke='#3A4A5C', sw=4) + path('M6 38 L32 8', stroke=INK, sw=1, op=.4)
    return G(b, x, y, s=s)


def frame_picture(x, y, w=60, h=46):
    b = rect(0, 0, w, h, WOOD, INK, 2) + rect(6, 6, w - 12, h - 12, '#CFE3EF', INK, 1.4)
    b += path(f'M10 {h - 10:g} L{w * .4:g} {h * .45:g} L{w * .6:g} {h * .65:g} L{w * .72:g} {h * .5:g} L{w - 10:g} {h - 10:g} Z', '#8CC0A0', None)
    return G(b, x, y)


def door_front(x, y, w=120, h=190, fill='#F4F1EA', handle='lever', open_=False):
    b = rect(0, 0, w, h, fill, INK, 2.2, rx=2)
    b += rect(14, 16, w - 28, h * .38, 'none', INK, 1.2, extra=' opacity=".35"')
    b += rect(14, h * .5, w - 28, h * .42, 'none', INK, 1.2, extra=' opacity=".35"')
    if handle == 'lever':
        b += rect(w - 22, h * .5 - 14, 10, 28, METAL, INK, 1.6, rx=4) + rect(w - 46, h * .5 - 5, 32, 9, METAL, INK, 1.6, rx=4)
    elif handle == 'knob':
        b += circle(w - 18, h * .5, 9, METAL, INK, 1.6)
    return G(b, x, y)


def hinge_close(x, y, s=1):
    b = rect(-18, -30, 18, 60, METAL, INK, 1.8, rx=2) + rect(0, -30, 18, 60, METAL, INK, 1.8, rx=2)
    b += rect(-3, -34, 6, 68, METAL2, INK, 1.6, rx=3)
    for yy in (-18, 0, 18):
        b += circle(-9, yy, 3, PAPER, INK, 1.2) + circle(9, yy, 3, PAPER, INK, 1.2)
    return G(b, x, y, s=s)


def door_closer(x, y, s=1):
    b = rect(0, 0, 90, 26, '#B9C1CA', INK, 2, rx=6)
    b += circle(16, 13, 4, METAL2, INK, 1.4) + circle(74, 13, 4, METAL2, INK, 1.4)
    b += path('M60 26 L86 46 L140 40', stroke=INK, sw=5) + path('M60 26 L86 46 L140 40', stroke=METAL, sw=3)
    b += circle(86, 46, 4, METAL2, INK, 1.4)
    return G(b, x, y, s=s)


def doorlock_front(x, y, s=1, lit=True):
    b = rect(0, 0, 54, 120, '#2A2F36', INK, 2, rx=10)
    b += rect(8, 12, 38, 56, '#11161C', None, rx=4)
    if lit:
        for i in range(3):
            for j in range(4):
                b += circle(17 + i * 10, 22 + j * 12, 2.4, '#9DD2FF', None)
    b += rect(14, 80, 26, 30, '#3A414A', INK, 1.4, rx=4)
    return G(b, x, y, s=s)


def window_frame(x, y, w=200, h=150, screen=True, torn=False):
    b = rect(0, 0, w, h, '#EEF4F8', INK, 2.4, rx=2)
    b += rect(8, 8, w / 2 - 6, h - 16, '#DDEBF5', INK, 1.8)
    b += rect(w / 2 - 2, 8, w / 2 - 6, h - 16, '#DDEBF5', INK, 1.8)
    b += path(f'M20 {h * .7:g} L{w * .3:g} 20', stroke=WHITE, sw=3, op=.7)
    if screen:
        sx0, sx1 = w / 2 + 2, w - 10
        for xx in range(int(sx0) + 4, int(sx1), 6):
            b += line(xx, 10, xx, h - 10, INK, .5, op=.35)
        for yy in range(14, int(h) - 8, 6):
            b += line(sx0, yy, sx1, yy, INK, .5, op=.35)
        if torn:
            cx = (sx0 + sx1) / 2
            b += path(f'M{cx - 14:g} {h * .45:g} l10 8 l-6 10 l14 6', '#DDEBF5', INK, 1.6)
    return G(b, x, y)


def outlet_plate(x, y, s=1, kind='outlet'):
    b = rect(0, 0, 70, 70, WHITE, INK, 2, rx=8)
    if kind == 'outlet':
        b += circle(35, 35, 22, '#F4F4F2', INK, 1.6) + circle(27, 35, 3.5, INK, None) + circle(43, 35, 3.5, INK, None)
        b += rect(33, 16, 4, 6, METAL2, None) + rect(33, 48, 4, 6, METAL2, None)
    else:
        b += rect(18, 12, 34, 46, '#F4F4F2', INK, 1.6, rx=4) + line(20, 35, 50, 35, INK, 1, op=.4)
    return G(b, x, y, s=s)


def ceiling_light(x, y, w=140, flat=True, on=False):
    b = ''
    if flat:
        b += rect(-w / 2, 0, w, 16, WHITE if not on else '#FFF6D6', INK, 2, rx=6)
        if on:
            b += path(f'M{-w / 2 + 10:g} 26 l-10 14 M0 26 v16 M{w / 2 - 10:g} 26 l10 14', stroke='#F2C230', sw=2.4)
    return G(b, x, y)


def breaker_panel(x, y, n=6, off=None):
    b = rect(0, 0, 150, 110, '#E9ECEF', INK, 2.2, rx=6) + rect(10, 10, 130, 18, '#C9D1DA', INK, 1.4, rx=3)
    b += text(75, 23, '분전반', 10, INK)
    for i in range(n):
        bx = 14 + i * 21
        is_off = (off == i)
        b += rect(bx, 40, 16, 56, WHITE, INK, 1.6, rx=3)
        b += rect(bx + 3, 70 if is_off else 46, 10, 18, OR if is_off else '#2F6FB3', INK, 1.2, rx=2)
    b += rect(14 + n * 21 - 1, 40, 2, 0, None)
    return G(b, x, y)


def angle_valve(x, y, r=0, s=1):
    b = rect(-30, -7, 30, 14, METAL, INK, 1.8, rx=3)
    b += rect(-6, -26, 12, 52, METAL, INK, 1.8, rx=3)
    b += path('M0 -26 L0 -36', stroke=INK, sw=2) + rect(-12, -46, 24, 10, '#2F6FB3', INK, 1.6, rx=4)
    return G(b, x, y, r, s)


def toilet_tank_section(x, y, flapper_open=False, water_y=62):
    """변기 물탱크 단면 (폭 180, 높이 140)"""
    b = rect(0, 0, 180, 140, '#F7FAFC', INK, 2.4, rx=8)
    b += rect(4, water_y, 172, 132 - water_y, WATER_L, None)
    b += line(4, water_y, 176, water_y, WATER, 2)
    # 급수밸브 (왼쪽)
    b += rect(26, 30, 12, 108, METAL, INK, 1.6, rx=3)
    b += rect(18, 22, 28, 14, '#5B6E82', INK, 1.6, rx=3)
    b += path('M46 29 L78 29', stroke=INK, sw=2) + rect(66, 22, 24, 16, '#5B6E82', INK, 1.6, rx=6)
    # 오버플로 관 + 플러시 밸브(오른쪽)
    b += rect(118, 20, 12, 112, '#E1E6EB', INK, 1.6, rx=3)
    if flapper_open:
        b += path('M114 132 L104 108 L128 100 L138 124', '#C8372D', INK, 1.8)
    else:
        b += ellipse(130, 131, 22, 6, '#C8372D', INK, 1.8)
    b += path('M130 125 L130 112 L150 106 L158 18', stroke=INK, sw=1.4, dash='3 3')
    b += rect(152, 8, 28, 10, METAL, INK, 1.4, rx=3)
    return G(b, x, y)


def sink_section(x, y, clogged=False):
    """세면대 단면 + 팝업 + P트랩 (폭 200, 높이 200)"""
    b = path('M0 30 L200 30 L200 44 L176 44 C170 92 130 104 100 104 C70 104 30 92 24 44 L0 44 Z', WHITE, INK, 2.4)
    b += rect(88, 104, 24, 20, METAL, INK, 1.8)
    b += path('M100 124 L100 150 C100 172 132 172 132 150 L132 140 L176 140', stroke=METAL2, sw=12)
    b += path('M100 124 L100 150 C100 172 132 172 132 150 L132 140 L176 140', stroke=METAL, sw=8)
    if clogged:
        b += ellipse(116, 162, 10, 5, '#7A5C3C', None) + ellipse(100, 114, 8, 4, '#7A5C3C', None)
    return G(b, x, y)


def faucet(x, y, s=1):
    b = rect(-16, 0, 32, 10, METAL, INK, 1.8, rx=2)
    b += path('M-8 0 L-8 -46 C-8 -60 30 -60 30 -46 L30 -36', stroke=INK, sw=12)
    b += path('M-8 0 L-8 -46 C-8 -60 30 -60 30 -46 L30 -36', stroke=METAL, sw=8)
    b += rect(-14, -40, 24, 8, METAL2, INK, 1.4, rx=3) + path('M-6 -42 L-26 -54', stroke=INK, sw=5) + path('M-6 -42 L-26 -54', stroke=METAL, sw=3)
    return G(b, x, y, s=s)


def silicone_bead(x1, y1, x2, y2, color=WHITE, w=7):
    return path(f'M{x1:g} {y1:g} L{x2:g} {y2:g}', stroke=INK, sw=w + 2.4) + path(f'M{x1:g} {y1:g} L{x2:g} {y2:g}', stroke=color, sw=w)


def mold_spots(x, y, w, h, n=18, seed=3):
    import random
    rnd = random.Random(seed)
    s = ''
    for _ in range(n):
        s += circle(x + rnd.random() * w, y + rnd.random() * h, .8 + rnd.random() * 2.2, '#3C4A3A', None, extra=' opacity=".75"')
    return s


def curtain(x, y, w=110, h=150, fill='#E7D3B5'):
    b = ''
    for i in range(5):
        b += path(f'M{i * w / 5:g} 0 C{i * w / 5 + w / 10:g} {h * .4:g} {i * w / 5 - 4:g} {h * .7:g} {i * w / 5 + 2:g} {h:g} L{(i + 1) * w / 5 + 2:g} {h:g} C{(i + 1) * w / 5 - 4:g} {h * .7:g} {(i + 1) * w / 5 + w / 10:g} {h * .4:g} {(i + 1) * w / 5:g} 0 Z', fill, INK, 1.6)
    return G(b, x, y)


def rail(x, y, w=200):
    return G(rect(0, 0, w, 10, '#E9ECEF', INK, 2, rx=3) + rect(-6, -2, 8, 14, METAL2, INK, 1.4, rx=2) + rect(w - 2, -2, 8, 14, METAL2, INK, 1.4, rx=2), x, y)


def film_roll(x, y, s=1):
    b = rect(-40, -14, 80, 28, '#C9A27A', INK, 2, rx=4) + ellipse(-40, 0, 6, 14, '#E6D2BC', INK, 1.6)
    b += path('M40 -14 L70 -10 L66 18 L40 14', '#D7B590', INK, 1.6)
    return G(b, x, y, s=s)


def cabinet_door(x, y, w=110, h=150, fill='#F2F2EE', film=None):
    b = rect(0, 0, w, h, fill, INK, 2.2, rx=3)
    if film:
        b += rect(0, 0, w, h, film, None, rx=3) + rect(0, 0, w, h, 'none', INK, 2.2, rx=3)
    b += rect(w - 18, h * .4, 6, 30, METAL2, INK, 1.4, rx=3)
    return G(b, x, y)


def grout_tool(x, y, r=0):
    b = rect(-50, -8, 50, 16, OR, INK, 1.8, rx=5) + path('M0 -4 L18 -2 L18 2 L0 4 Z', METAL2, INK, 1.4)
    return G(b, x, y, r)


def weatherstrip(x1, y1, x2, y2):
    return path(f'M{x1:g} {y1:g} L{x2:g} {y2:g}', stroke=INK, sw=9) + path(f'M{x1:g} {y1:g} L{x2:g} {y2:g}', stroke='#9BB7CF', sw=6)


def phone(x, y, s=1):
    b = rect(0, 0, 40, 72, '#26394D', INK, 2, rx=7) + rect(4, 8, 32, 52, '#BFD7EA', None, rx=2) + circle(20, 66, 2.4, METAL2, None)
    return G(b, x, y, s=s)


def mask_glasses(x, y):
    b = path('M-24 0 C-24 -18 24 -18 24 0 C24 14 -24 14 -24 0 Z', WHITE, INK, 2)
    b += path('M-24 -2 L-36 -10 M24 -2 L36 -10', stroke=INK, sw=1.6)
    return G(b, x, y)


def box(x, y, w=60, h=44, label_s=''):
    b = rect(0, 0, w, h, '#E3C9A0', INK, 2, rx=2) + path(f'M0 12 H{w:g}', stroke=INK, sw=1.4) + rect(w / 2 - 6, 0, 12, 12, '#F4D06F', None)
    if label_s:
        b += text(w / 2, h - 10, label_s, 10, INK)
    return G(b, x, y)
