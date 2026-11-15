"""6일차 지도. 실행: python3 tools/maps/day6.py 6일차/index.html"""
import sys
from mapkit import *
import tribes as T


def small_dot(P, p, r=4.5):
    x, y = xy(P, p)
    return f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="var(--ink-soft)" stroke="var(--surface)" stroke-width="1.5"/>'


# ───────────── f6 : 출애굽기 — 줄 세 개 ─────────────
def f6():
    P = ZOOM
    s = [base_defs(P, 'z6'), base_use('z6', river_w=2.6)]
    s += zoom_water_labels()
    s.append('''  <defs>
    <marker id="a6b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="3.4" markerHeight="3.4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--blue)"/></marker>
    <marker id="a6w" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="3" markerHeight="3" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--warn)"/></marker>
  </defs>''')
    # ① 40세 모세 혼자: 애굽 → 미디안
    r1 = [(30.62, 32.0), (30.35, 32.6), (29.95, 33.55), (29.6, 34.6), (29.1, 35.0), (28.5, 35.1)]
    # ② 80세: 호렙(시내산) → 애굽
    r2 = [(28.62, 33.9), (29.05, 33.75), (29.7, 33.35), (30.3, 32.6), (30.58, 32.05)]
    # ③ 250만과 함께: 고센 → 홍해 → 마라 → 신 광야 → 르비딤 → 시내산 (전통적 남쪽 경로)
    r3 = [(30.6, 31.95), (30.45, 32.25), (30.0, 32.55), (29.6, 32.78), (29.3, 32.98), (28.95, 33.32),
          (28.7, 33.63), (28.58, 33.88)]
    s.append('  <g fill="none" stroke="var(--blue)" stroke-width="3.5" stroke-linecap="round">')
    s.append(f'    <path d="{smooth(P, r1)}" marker-end="url(#a6b)"/>')
    s.append(f'    <path d="{smooth(P, r2)}" stroke-dasharray="9 6" marker-end="url(#a6b)"/>')
    s.append('  </g>')
    s.append(f'  <path d="{smooth(P, r3)}" fill="none" stroke="var(--warn)" stroke-width="6" stroke-linecap="round" marker-end="url(#a6w)"/>')
    s += [small_dot(P, n) for n in ['marah', 'sin', 'rephidim']]
    s.append(dots(P, ['goshen', 'sinai', 'midian']))
    s.append(HALO)
    s += label(P, 'goshen', ['애굽 (고센)', '노예로 430년'], dx=-11, anchor='end')
    s += label(P, 'sinai', ['시내산 (호렙산)', '11개월 머묾'], dx=-11, dy=22, anchor='end')
    s += label(P, 'midian', ['미디안 광야', '모세가 40년 양을 침'], dx=11, dy=5)
    x, y = P(29.98, 32.5); s.append(text(x - 10, y + 2, '홍해를 건넘 (14장)', 12, 400, 'var(--ink-soft)', 'end'))
    x, y = xy(P, 'marah'); s.append(text(x - 9, y + 4, '마라 (15장)', 12.5, 700, 'var(--ink)', 'end'))
    x, y = xy(P, 'sin'); s.append(text(x - 9, y + 4, '신 광야 (16장)', 12.5, 700, 'var(--ink)', 'end'))
    x, y = xy(P, 'rephidim'); s.append(text(x + 4, y - 11, '르비딤 (17장)', 12.5, 700, 'var(--ink)'))
    s.append('  </g>')
    # 줄 번호
    s.append('  <g font-size="14" font-weight="800" paint-order="stroke" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round">')
    for p, n, col in [((30.12, 33.95), '①', 'blue'), ((29.5, 33.3), '②', 'blue'), ((29.75, 32.55), '③', 'warn')]:
        x, y = P(*p); s.append(f'    <text x="{x:.0f}" y="{y:.0f}" fill="var(--{col})">{n}</text>')
    s.append('  </g>')
    s.append('''  <g transform="translate(572,92)">
    <rect x="0" y="0" width="316" height="206" rx="10" fill="var(--surface)" opacity=".92"/>
    <text x="16" y="30" font-size="13.5" fill="var(--ink)">① 40세 모세가 애굽을 떠나 미디안으로</text>
    <text x="16" y="58" font-size="13.5" fill="var(--ink)">② 80세에 하나님을 만나 애굽으로</text>
    <text x="32" y="82" font-size="13" fill="var(--ink-soft)">→ 열 가지 재앙, 첫 번째 유월절</text>
    <text x="16" y="110" font-size="13.5" fill="var(--ink)">③ 250만 명과 시내산 아래로 (2개월)</text>
    <text x="16" y="140" font-size="14" font-weight="700" fill="var(--warn)">출애굽기는 줄 세 개면 끝</text>
    <line x1="16" y1="176" x2="42" y2="176" stroke="var(--blue)" stroke-width="3.5"/>
    <text x="50" y="181" font-size="13" fill="var(--ink-soft)">모세 혼자</text>
    <line x1="140" y1="176" x2="166" y2="176" stroke="var(--warn)" stroke-width="6"/>
    <text x="174" y="181" font-size="13" fill="var(--ink-soft)">250만 명과 함께</text>
  </g>''')
    s.append(scalebar(P, 100, 40, 528))
    s.append(compass())
    return wrap(s)


# ───────────── f9 : 민수기 — 세 지점 ─────────────
def f9():
    P = ZOOM
    s = [base_use('z6', river_w=2.6)]
    s += zoom_water_labels()
    s.append(LAND_TXT)
    for p, t in [((30.45, 35.5), '에돔'), ((31.15, 35.72), '모압'), ((32.12, 36.75), '암몬'), ((31.42, 36.5), '아모리(시혼)')]:
        x, y = P(*p); s.append(text(x, y, t, 13.5, 700, 'var(--ink-soft)'))
    x, y = P(31.15, 34.6); s.append(text(x, y, '가나안', 13.5, 700, 'var(--ink-soft)', 'end'))
    s.append('  </g>')
    s.append('''  <defs>
    <marker id="a9w" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="3.6" markerHeight="3.6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--warn)"/></marker>
    <marker id="a9a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--accent)"/></marker>
  </defs>''')
    # ① 시내산 → 하세롯 → 가데스바네아
    r1 = [(28.6, 34.02), (28.89, 34.42), (29.6, 34.55), (30.5, 34.43)]
    # 정탐꾼 12명: 가데스 → 헤브론 근처(에스골 골짜기) 왕복 40일
    r_spy = [(30.72, 34.45), (31.05, 34.75), (31.45, 35.02)]
    # ③ 가데스 → 에돔을 돌아 → 모압 평지
    r2 = [(30.58, 34.52), (30.1, 34.85), (29.6, 34.98), (29.85, 35.45), (30.4, 35.95), (31.0, 36.15), (31.45, 36.0), (31.78, 35.72)]
    s.append(f'  <path d="{smooth(P, r_spy)}" fill="none" stroke="var(--accent)" stroke-width="3" stroke-dasharray="3 6" stroke-linecap="round" marker-start="url(#a9a)" marker-end="url(#a9a)"/>')
    s.append(f'  <path d="{smooth(P, r1)}" fill="none" stroke="var(--warn)" stroke-width="4.5" stroke-linecap="round" marker-end="url(#a9w)"/>')
    kx, ky = P(*PL['kadesh'])
    s.append(f'  <path d="M{kx - 8:.0f},{ky + 14:.0f} q-34,-6 -30,-30 q6,-26 34,-14 q24,16 4,34 q-26,16 -40,-8 q-10,-26 22,-34 q30,-4 34,22" fill="none" stroke="var(--warn)" stroke-width="2.2" opacity=".75"/>')
    s.append(f'  <path d="{smooth(P, r2)}" fill="none" stroke="var(--warn)" stroke-width="4.5" stroke-dasharray="10 6" stroke-linecap="round" marker-end="url(#a9w)"/>')
    s.append(small_dot(P, 'hazeroth'))
    s.append(small_dot(P, 'hebron'))
    s.append(small_dot(P, 'jericho'))
    s.append(dots(P, ['sinai', 'kadesh', 'moab']))
    s.append(dots(P, ['ezion'], r=5))
    s.append(HALO)
    s += label(P, 'sinai', ['① 시내산', '1:1~10:10'])
    s += label(P, 'kadesh', ['② 가데스바네아', '바란 광야. 물샘이 있던 곳', '13장~20:13 · 38년을 맴돎'], dx=-44, dy=-4, anchor='end')
    s += label(P, 'moab', ['③ 모압 평지', '25~36장 · 요단강 동편'], dx=13, dy=2)
    s += label(P, 'ezion', ['에시온게벨'], dx=-9, dy=18, anchor='end')
    x, y = xy(P, 'hazeroth'); s.append(text(x + 9, y + 4, '하세롯', 12.5, 400, 'var(--ink-soft)'))
    x, y = xy(P, 'hebron'); s.append(text(x - 9, y + 4, '헤브론 · 에스골', 12.5, 400, 'var(--ink-soft)', 'end'))
    x, y = xy(P, 'jericho'); s.append(text(x - 9, y - 6, '여리고', 12.5, 400, 'var(--ink-soft)', 'end'))
    s.append('  </g>')
    s.append('''  <g transform="translate(572,388)">
    <rect x="0" y="0" width="316" height="100" rx="10" fill="var(--surface)" opacity=".92"/>
    <path d="M14,22 L44,22" stroke="var(--warn)" stroke-width="4.5"/><text x="54" y="27" font-size="13" fill="var(--ink)">출애굽 1세대 (시내산 → 가데스)</text>
    <path d="M14,50 L44,50" stroke="var(--warn)" stroke-width="4.5" stroke-dasharray="8 5"/><text x="54" y="55" font-size="13" fill="var(--ink)">광야 2세대 (에돔을 돌아 모압으로)</text>
    <path d="M14,78 L44,78" stroke="var(--accent)" stroke-width="3" stroke-dasharray="3 6"/><text x="54" y="83" font-size="13" fill="var(--ink)">정탐꾼 12명, 40일 (13장)</text>
  </g>''')
    s.append(scalebar(P, 100, 40, 528))
    s.append(compass())
    return wrap(s)


# ───────────── f12 : 두 지파 반 — 요단 동편 (민 32장) ─────────────
def f12():
    return T.tribe_map('t6', only=['reuben', 'gad', 'manasseh_e'], dan_move=False)


MAPS = dict(f6=f6, f9=f9, f12=f12)


if __name__ == '__main__':
    path = sys.argv[1]
    html = open(path, encoding='utf-8').read()
    for mid, fn in MAPS.items():
        html = splice(html, mid, fn())
    open(path, 'w', encoding='utf-8').write(html)
