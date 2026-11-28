"""8일차 지도. 실행: python3 tools/maps/day8.py 8일차/index.html"""
import sys
from mapkit import *
import tribes as T
import geo

RUTH = geo.Proj(34.45, 36.35, 32.12, 31.6)    # 베들레헴~모압 (위도 약 31.1~32.1)
JABESH = geo.Proj(34.6, 36.6, 32.78, 32.3)    # 기브아~길르앗 야베스 (위도 약 31.73~32.78)
DAVID = geo.Proj(34.35, 36.05, 31.98, 31.55)   # 유다 남쪽 확대 (위도 약 31.24~31.98)


def small_dot(P, p, r=4.2):
    x, y = xy(P, p)
    return f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="var(--ink-soft)" stroke="var(--surface)" stroke-width="1.5"/>'


def marker(mid, col, size=3.6):
    return (f'<marker id="{mid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="{size}" markerHeight="{size}" '
            f'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--{col})"/></marker>')


def nums(P, items):
    s = ['  <g font-size="14" font-weight="800" paint-order="stroke" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round">']
    for p, n, col in items:
        x, y = P(*p); s.append(f'    <text x="{x:.0f}" y="{y:.0f}" fill="var(--{col})">{n}</text>')
    s.append('  </g>')
    return s


# ───────────── f5 : 룻기 — 베들레헴에서 모압으로, 다시 베들레헴으로 ─────────────
def f5():
    P = RUTH
    s = [base_defs(P, 'r8'), base_use('r8', river_w=2.4)]
    s.append(SEA_TXT)
    for p, t, a in [((31.95, 34.62), '지중해', 'end'), ((31.42, 35.47), '사해', 'end')]:
        x, y = xy(P, p); s.append(text(x, y, t, 14.5 if t == '지중해' else 12.5, 400, 'var(--ink-soft)', a))
    s.append('  </g>')
    s.append(LAND_TXT)
    x, y = xy(P, (32.05, 35.57)); s.append(text(x, y, '요단강', 12, 400, 'var(--ink-soft)', 'end'))
    x, y = xy(P, (31.50, 35.02)); s.append(text(x, y, '유다 산지', 12.5, 700, 'var(--ink-soft)', 'end'))
    x, y = xy(P, (31.98, 35.98)); s.append(text(x, y, '암몬', 13, 700, 'var(--ink-soft)'))
    x, y = xy(P, (31.30, 35.86)); s.append(text(x, y, '모압 지방', 15, 800, 'var(--ink-soft)'))
    s.append('  </g>')
    s.append(f'  <defs>{marker("a5w", "warn")}{marker("a5a", "accent")}</defs>')
    # ① 기근 때 엘리멜렉 가족이 모압으로 (북쪽 요단 나루로 돌아가는 길, 대략)
    out = [(31.705, 35.20), (31.76, 35.30), (31.84, 35.40), (31.865, 35.50), (31.85, 35.58),
           (31.78, 35.68), (31.62, 35.76), (31.42, 35.78)]
    # ② 나오미와 룻이 돌아옴
    back = [(31.40, 35.72), (31.60, 35.70), (31.74, 35.62), (31.81, 35.55), (31.82, 35.47),
            (31.79, 35.36), (31.735, 35.25), (31.715, 35.215)]
    s.append(f'  <path d="{smooth(P, out)}" fill="none" stroke="var(--warn)" stroke-width="4.5" stroke-linecap="round" marker-end="url(#a5w)"/>')
    s.append(f'  <path d="{smooth(P, back)}" fill="none" stroke="var(--accent)" stroke-width="4.5" stroke-linecap="round" stroke-dasharray="10 6" marker-end="url(#a5a)"/>')
    s += [small_dot(P, n) for n in ['jerusalem', 'jericho', 'hebron']]
    s.append(dots(P, ['bethlehem'], r=7))
    s.append(HALO)
    x, y = xy(P, 'bethlehem'); s.append(text(x - 12, y + 5, '베들레헴', 15, 800, 'var(--ink)', 'end'))
    s.append(text(x - 12, y + 24, '"떡집" · 유다 지파', 12, 400, 'var(--ink-soft)', 'end'))
    for k, t, dx, dy, a in [('jerusalem', '예루살렘', -9, -6, 'end'), ('jericho', '여리고', -8, -8, 'end'),
                            ('hebron', '헤브론', -9, 4, 'end')]:
        x, y = xy(P, k); s.append(text(x + dx, y + dy, t, 12, 400, 'var(--ink-soft)', a))
    s.append('  </g>')
    s += nums(P, [((31.62, 35.84), '①', 'warn'), ((31.62, 35.62), '②', 'accent')])
    s.append(f'''  <g transform="translate(596,22)">
    <rect x="0" y="0" width="292" height="176" rx="10" fill="var(--surface)" opacity=".94"/>
    <text x="16" y="30" font-size="14.5" font-weight="800" fill="var(--ink)">룻기의 무대 (룻 1장)</text>
    <path d="M16,56 L46,56" stroke="var(--warn)" stroke-width="4.5"/><text x="56" y="61" font-size="13" fill="var(--ink)">① 기근 · 네 식구가 모압으로</text>
    <path d="M16,86 L46,86" stroke="var(--accent)" stroke-width="4.5" stroke-dasharray="10 6"/><text x="56" y="91" font-size="13" fill="var(--ink)">② 10년 뒤 나오미와 룻만</text>
    <text x="56" y="110" font-size="13" fill="var(--ink)">베들레헴으로 돌아옴</text>
    <text x="16" y="140" font-size="12" fill="var(--ink-soft)">성경은 길과 모압의 마을을 밝히지 않음</text>
    <text x="16" y="158" font-size="12" fill="var(--ink-soft)">화살표는 요단 나루를 건너는 대략의 길</text>
  </g>''')
    s.append(scalebar(P, 20, 40, 528))
    s.append(compass().replace('translate(862,46)', 'translate(560,46)'))
    return wrap(s)


# ───────────── f8 : 길르앗 야베스 전쟁 (삼상 11장) ─────────────
def f8():
    P = JABESH
    s = [base_defs(P, 'j8'), base_use('j8', river_w=2.6)]
    s.append(SEA_TXT)
    for p, t, a in [((31.98, 34.70), '지중해', 'end'), ((32.75, 35.66), '갈릴리 바다', 'end')]:
        x, y = xy(P, p); s.append(text(x, y, t, 14.5 if t == '지중해' else 12, 400, 'var(--ink-soft)', a))
    s.append('  </g>')
    s.append(LAND_TXT)
    x, y = xy(P, (32.18, 35.585)); s.append(text(x, y, '요단강', 12, 400, 'var(--ink-soft)', 'end'))
    x, y = xy(P, (32.55, 35.85)); s.append(text(x, y, '길르앗', 14, 800, 'var(--ink-soft)'))
    x, y = xy(P, (31.83, 36.08)); s.append(text(x, y, '암몬', 14, 800, 'var(--ink-soft)'))
    x, y = xy(P, (32.08, 35.12)); s.append(text(x, y, '에브라임 산지', 12.5, 700, 'var(--ink-soft)', 'end'))
    s.append('  </g>')
    s.append(f'  <defs>{marker("a8w", "warn")}{marker("a8a", "accent")}{marker("a8g", "gold", 3.2)}</defs>')
    nahash = [(31.954, 35.934), (32.10, 35.88), (32.26, 35.80), (32.37, 35.71)]
    runner = [(32.385, 35.62), (32.25, 35.50), (32.05, 35.33), (31.86, 35.245)]
    saul1 = [(31.835, 35.215), (32.00, 35.24), (32.17, 35.30), (32.305, 35.375)]
    saul2 = [(32.32, 35.41), (32.36, 35.50), (32.395, 35.625)]
    s.append(f'  <path d="{smooth(P, nahash)}" fill="none" stroke="var(--warn)" stroke-width="4.5" stroke-linecap="round" marker-end="url(#a8w)"/>')
    s.append(f'  <path d="{smooth(P, runner)}" fill="none" stroke="var(--gold)" stroke-width="2.6" stroke-dasharray="3 6" stroke-linecap="round" marker-end="url(#a8g)"/>')
    s.append(f'  <path d="{smooth(P, saul1)}" fill="none" stroke="var(--accent)" stroke-width="4.5" stroke-linecap="round" marker-end="url(#a8a)"/>')
    s.append(f'  <path d="{smooth(P, saul2)}" fill="none" stroke="var(--accent)" stroke-width="4.5" stroke-linecap="round" marker-end="url(#a8a)"/>')
    s += [small_dot(P, n) for n in ['shechem', 'shiloh', 'gilgal']]
    s.append(dots(P, ['gibeah', 'bezek', 'jabesh', 'rabbah'], r=6))
    s.append(HALO)
    s += label(P, 'gibeah', ['기브아', '사울의 집 (11:4)'], dx=12, dy=2)
    s += label(P, 'bezek', ['베섹', '33만 명이 모임 (11:8)'], dx=-12, dy=8, anchor='end')
    s += label(P, 'jabesh', ['길르앗 야베스', '포위된 성읍'], dx=12, dy=-22)
    s += label(P, 'rabbah', ['랍바', '암몬의 도성'], dx=12, dy=4)
    for k, t, dx, dy, a in [('shechem', '세겜', -8, 4, 'end'), ('shiloh', '실로', -8, 4, 'end'),
                            ('gilgal', '길갈', 8, 14, None)]:
        x, y = xy(P, k); s.append(text(x + dx, y + dy, t, 12, 400, 'var(--ink-soft)', a))
    s.append('  </g>')
    s += nums(P, [((32.13, 35.95), '①', 'warn'), ((32.17, 35.47), '②', 'gold'), ((32.06, 35.17), '③', 'accent')])
    s.append('''  <g transform="translate(26,22)">
    <rect x="0" y="0" width="318" height="206" rx="10" fill="var(--surface)" opacity=".94"/>
    <text x="16" y="30" font-size="14.5" font-weight="800" fill="var(--ink)">길르앗 야베스 전쟁 (삼상 11장)</text>
    <path d="M16,56 L46,56" stroke="var(--warn)" stroke-width="4.5"/><text x="56" y="61" font-size="13" fill="var(--ink)">① 암몬 왕 나하스가 야베스를 포위</text>
    <path d="M16,86 L46,86" stroke="var(--gold)" stroke-width="2.6" stroke-dasharray="3 6"/><text x="56" y="91" font-size="13" fill="var(--ink)">② 7일 말미 · 전령을 보냄</text>
    <path d="M16,116 L46,116" stroke="var(--accent)" stroke-width="4.5"/><text x="56" y="121" font-size="13" fill="var(--ink)">③ 사울이 베섹에 모아 출전</text>
    <text x="56" y="141" font-size="13" fill="var(--ink)">→ 새벽에 쳐서 크게 이김</text>
    <text x="16" y="172" font-size="12" fill="var(--ink-soft)">이긴 뒤 길갈에서 사울을 왕으로 세움(11:15)</text>
    <text x="16" y="190" font-size="12" fill="var(--ink-soft)">야베스 · 베섹은 대략의 위치</text>
  </g>''')
    s.append(scalebar(P, 20, 40, 528))
    s.append(compass())
    return wrap(s)


# ───────────── f10 : 왕정은 두 덩어리로 시작했다 ─────────────
SOUTH = ('judah', 'simeon')


def two_parts(P, clip):
    out = [f'  <g clip-path="url(#{clip})" stroke="var(--surface)" stroke-width="1.2" stroke-linejoin="round">']
    for key, *_ in T.TRIBES:
        if key == 'simeon':
            continue
        col = 'warn' if key in SOUTH else 'blue'
        out.append(f'    <path d="{T._path(P, T.POLY[key])}" fill="var(--{col})" fill-opacity=".30"/>')
    out.append('  </g>')
    return '\n'.join(out)


def f10():
    P = T.CANAAN
    s = [base_defs(P, 'k8'), base_use('k8', river_w=2.2, under=two_parts(P, 'k8-clip'))]
    s.append(SEA_TXT)
    for p, t, a in [((32.35, 34.42), '지중해', 'end'), ((32.74, 35.66), '갈릴리 바다', None), ((31.30, 35.30), '사해', 'end')]:
        x, y = xy(P, p); s.append(text(x, y, t, 14.5 if t == '지중해' else 12, 400, 'var(--ink-soft)', a))
    s.append('  </g>')
    s.append(LAND_TXT)
    for p, t in [((31.22, 35.78), '모압'), ((31.92, 36.10), '암몬'), ((30.78, 35.55), '에돔'), ((31.62, 34.30), '블레셋')]:
        x, y = xy(P, p); s.append(text(x, y, t, 13, 700, 'var(--ink-soft)'))
    s.append('  </g>')
    s.append('  <g text-anchor="middle" paint-order="stroke" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round">')
    x, y = xy(P, (32.62, 35.15)); s.append(text(x, y, '이스라엘', 19, 800, 'var(--blue)'))
    s.append(text(x, y + 19, '북쪽 열 지파', 12.5, 600, 'var(--ink-soft)'))
    x, y = xy(P, (31.10, 34.95)); s.append(text(x, y, '유다', 19, 800, 'var(--warn)'))
    s.append(text(x, y + 19, '유다 · 시므온', 12.5, 600, 'var(--ink-soft)'))
    s.append('  </g>')
    s += [small_dot(P, n, 3.6) for n in ['jabesh', 'bethlehem']]
    s.append(dots(P, ['gibeah', 'hebron', 'jerusalem'], r=5.5))
    s.append(HALO)
    for k, t, dx, dy, a, w in [('gibeah', '기브아 (사울)', 9, -6, None, 700), ('jerusalem', '예루살렘', -9, 14, 'end', 700),
                               ('hebron', '헤브론', -9, 5, 'end', 700), ('jabesh', '길르앗 야베스', 7, -5, None, 400),
                               ('bethlehem', '베들레헴', 7, 12, None, 400)]:
        x, y = xy(P, k); s.append(text(x + dx, y + dy, t, 13 if w == 700 else 11.5, w, 'var(--ink)' if w == 700 else 'var(--ink-soft)', a))
    s.append('  </g>')
    s.append('''  <g transform="translate(578,22)">
    <rect x="0" y="0" width="310" height="300" rx="10" fill="var(--surface)" opacity=".94"/>
    <text x="16" y="30" font-size="14.5" font-weight="800" fill="var(--ink)">처음부터 두 덩어리</text>
    <rect x="16" y="48" width="26" height="16" rx="3" fill="var(--blue)" fill-opacity=".45"/><text x="52" y="61" font-size="13" fill="var(--ink)">이스라엘 — 북쪽 열 지파</text>
    <rect x="16" y="74" width="26" height="16" rx="3" fill="var(--warn)" fill-opacity=".45"/><text x="52" y="87" font-size="13" fill="var(--ink)">유다 — 유다 · 시므온</text>
    <text x="16" y="122" font-size="13" font-weight="700" fill="var(--ink)">1대 사울</text>
    <text x="16" y="141" font-size="12.5" fill="var(--ink-soft)">북쪽 열 지파를 중심으로 전체를 다스림</text>
    <text x="16" y="174" font-size="13" font-weight="700" fill="var(--ink)">2대 다윗 ① 헤브론</text>
    <text x="16" y="193" font-size="12.5" fill="var(--ink-soft)">유다의 왕 7년 6개월 (삼하 2:11)</text>
    <text x="16" y="226" font-size="13" font-weight="700" fill="var(--ink)">2대 다윗 ② 예루살렘</text>
    <text x="16" y="245" font-size="12.5" fill="var(--ink-soft)">온 이스라엘과 유다 33년 (삼하 5:5)</text>
    <text x="16" y="282" font-size="12" fill="var(--ink-soft)">지파 경계는 지도책들의 근사값(7일차 그림 9)</text>
  </g>''')
    s.append(scalebar(P, 50, 40, 528))
    s.append(compass().replace('translate(862,46)', 'translate(540,46)'))
    return wrap(s)


# ───────────── f11 : 쫓기는 다윗, 왕이 되는 다윗 ─────────────
def f11():
    P = DAVID
    s = [base_defs(P, 'd8'), base_use('d8', river_w=2.4)]
    s.append(SEA_TXT)
    for p, t, a in [((31.80, 34.42), '지중해', None), ((31.40, 35.47), '사해', None)]:
        x, y = xy(P, p); s.append(text(x, y, t, 14.5 if t == '지중해' else 12.5, 400, 'var(--ink-soft)', a))
    s.append('  </g>')
    s.append(LAND_TXT)
    x, y = xy(P, (31.56, 34.52)); s.append(text(x, y, '블레셋', 15, 800, 'var(--ink-soft)', 'middle'))
    x, y = xy(P, (31.60, 35.33)); s.append(text(x, y, '유다 광야', 13, 700, 'var(--ink-soft)', 'middle'))
    x, y = xy(P, (31.33, 35.05)); s.append(text(x, y, '유다 산지', 13, 700, 'var(--ink-soft)', 'middle'))
    s.append('  </g>')
    s.append(f'  <defs>{marker("a11w", "warn")}{marker("a11a", "accent")}</defs>')
    r1 = [(31.815, 35.215), (31.80, 35.08), (31.75, 34.95), (31.705, 34.865)]   # 기브아 → 가드
    r2 = [(31.69, 34.87), (31.665, 34.94), (31.652, 34.988)]                       # 가드 → 아둘람
    r3 = [(31.64, 35.01), (31.57, 35.12), (31.50, 35.26), (31.465, 35.375)]       # 아둘람 → 엔게디
    r4 = [(31.45, 35.37), (31.40, 35.15), (31.37, 34.90), (31.385, 34.695)]       # 엔게디 → 시글락
    r5 = [(31.40, 34.70), (31.44, 34.88), (31.51, 35.03), (31.528, 35.085)]       # 시글락 → 헤브론
    r6 = [(31.545, 35.10), (31.64, 35.16), (31.70, 35.21), (31.765, 35.232)]      # 헤브론 → 예루살렘
    for r, col, dash in [(r1, 'warn', ''), (r2, 'warn', ''), (r3, 'warn', ''), (r4, 'warn', ''),
                         (r5, 'accent', ''), (r6, 'accent', '')]:
        m = 'a11w' if col == 'warn' else 'a11a'
        s.append(f'  <path d="{smooth(P, r)}" fill="none" stroke="var(--{col})" stroke-width="4" stroke-linecap="round" marker-end="url(#{m})"/>')
    s += [small_dot(P, n) for n in ['bethlehem', 'gibeah']]
    s.append(dots(P, ['gath', 'adullam', 'engedi', 'ziklag', 'hebron', 'jerusalem'], r=5.5))
    s.append(HALO)
    for k, t, dx, dy, a, w in [('gibeah', '기브아', 8, -6, None, 400), ('jerusalem', '예루살렘', 9, 6, None, 700),
                               ('bethlehem', '베들레헴 (고향)', 8, 5, None, 400), ('gath', '가드', -9, -6, 'end', 700),
                               ('adullam', '아둘람 굴', -9, 16, 'end', 700), ('engedi', '엔게디', 9, 16, None, 700),
                               ('ziklag', '시글락', -9, 16, 'end', 700), ('hebron', '헤브론', 9, -4, None, 700)]:
        x, y = xy(P, k); s.append(text(x + dx, y + dy, t, 13.5 if w == 700 else 12, w, 'var(--ink)' if w == 700 else 'var(--ink-soft)', a))
    s.append('  </g>')
    s += nums(P, [((31.80, 34.99), '①', 'warn'), ((31.715, 34.91), '②', 'warn'), ((31.585, 35.20), '③', 'warn'),
                  ((31.40, 35.15), '④', 'warn'), ((31.43, 34.86), '⑤', 'accent'), ((31.66, 35.10), '⑥', 'accent')])
    s.append('''  <g transform="translate(636,268)">
    <rect x="0" y="0" width="254" height="248" rx="10" fill="var(--surface)" opacity=".94"/>
    <text x="16" y="28" font-size="14.5" font-weight="800" fill="var(--ink)">쫓기는 다윗에서 왕 다윗으로</text>
    <text x="16" y="54" font-size="12.5" fill="var(--warn)">① 가드에서 미친 척 (삼상 21장)</text>
    <text x="16" y="76" font-size="12.5" fill="var(--warn)">② 아둘람 굴에 모인 무리 (22장)</text>
    <text x="16" y="98" font-size="12.5" fill="var(--warn)">③ 엔게디 굴에서 사울을 살려 줌 (24장)</text>
    <text x="16" y="120" font-size="12.5" fill="var(--warn)">④ 블레셋 왕 밑에서 시글락에 삶 (27장)</text>
    <text x="16" y="142" font-size="12.5" fill="var(--accent)">⑤ 헤브론에서 유다의 왕 (삼하 2장)</text>
    <text x="16" y="164" font-size="12.5" fill="var(--accent)">⑥ 예루살렘에서 온 나라의 왕 (삼하 5장)</text>
    <text x="16" y="194" font-size="12" fill="var(--ink-soft)">강의에 나온 대목만 골라 이은 대략의 길</text>
    <text x="16" y="212" font-size="12" fill="var(--ink-soft)">실제로는 그일라 · 십 · 마온 광야 등을</text>
    <text x="16" y="230" font-size="12" fill="var(--ink-soft)">더 오갔습니다 (삼상 23~26장)</text>
  </g>''')
    s.append(scalebar(P, 10, 40, 528))
    s.append(compass())
    return wrap(s)


MAPS = dict(f5=f5, f8=f8, f10=f10, f11=f11)


if __name__ == '__main__':
    path = sys.argv[1]
    html = open(path, encoding='utf-8').read()
    for mid, fn in MAPS.items():
        html = splice(html, mid, fn())
    open(path, 'w', encoding='utf-8').write(html)
