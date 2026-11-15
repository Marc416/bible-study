"""7일차 지도. 실행: python3 tools/maps/day7.py 7일차/index.html"""
import sys
from mapkit import *
import tribes as T
import geo

P = T.CANAAN
CONQ = geo.Proj(34.0, 37.55, 33.15, 32.2)   # 정복 전쟁 확대 (위도 약 31.3~33.15)


def small_dot(p, r=4.2, Q=None):
    x, y = xy(Q or P, p)
    return f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="var(--ink-soft)" stroke="var(--surface)" stroke-width="1.5"/>'


# ───────────── f8 : 여호수아의 정복 — 중앙, 남쪽, 북쪽 ─────────────
RIDGE = [(31.25, 35.02), (31.53, 35.10), (31.78, 35.22), (32.05, 35.27), (32.30, 35.27), (32.50, 35.25)]
GALILEE_HILLS = [(32.78, 35.33), (32.98, 35.40), (33.20, 35.45)]
COAST_ROAD = [(31.20, 34.30), (31.50, 34.47), (31.80, 34.66), (32.05, 34.80), (32.25, 34.90), (32.45, 35.02),
              (32.585, 35.185), (32.75, 35.40), (33.017, 35.568), (33.30, 35.75)]


def f8():
    P = CONQ
    s = [base_defs(P, 'c7')]
    band = (f'  <g fill="none" stroke="var(--ink-soft)" stroke-linecap="round" stroke-linejoin="round" opacity=".16" clip-path="url(#c7-clip)">'
            f'<path d="{smooth(P, RIDGE)}" stroke-width="34"/><path d="{smooth(P, GALILEE_HILLS)}" stroke-width="30"/></g>')
    s.append(base_use('c7', river_w=2.4, under=band))
    s.append(f'  <path d="{smooth(P, COAST_ROAD)}" fill="none" stroke="var(--ink-soft)" stroke-width="2" stroke-dasharray="2 5" stroke-linecap="round"/>')
    s.append(SEA_TXT)
    for p, t, a in [((32.35, 34.42), '지중해', 'end'), ((31.30, 35.30), '사해', 'end'), ((32.74, 35.66), '갈릴리 바다', None)]:
        x, y = xy(P, p); s.append(text(x, y, t, 14.5 if t == '지중해' else 12, 400, 'var(--ink-soft)', a))
    s.append('  </g>')
    s.append(LAND_TXT)
    x, y = xy(P, (31.62, 35.20)); s.append(text(x, y, '중앙 산지', 12.5, 700, 'var(--ink-soft)', 'end'))
    x, y = xy(P, (31.60, 34.52)); s.append(text(x, y, '해변 길', 12, 400, 'var(--ink-soft)', 'end'))
    x, y = xy(P, (32.40, 35.62)); s.append(text(x + 4, y, '요단강', 12, 400, 'var(--ink-soft)'))
    for p, t in [((31.22, 35.78), '모압'), ((31.92, 36.10), '암몬')]:
        x, y = xy(P, p); s.append(text(x, y, t, 13, 700, 'var(--ink-soft)'))
    s.append('  </g>')
    s.append('''  <defs>
    <marker id="a8w" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="3.6" markerHeight="3.6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--warn)"/></marker>
    <marker id="a8b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="3.6" markerHeight="3.6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--blue)"/></marker>
    <marker id="a8a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="3.6" markerHeight="3.6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--accent)"/></marker>
  </defs>''')
    # ① 요단 도하: 모압 평지 → 길갈
    r1 = [(31.83, 35.66), (31.85, 35.58), (31.86, 35.53)]
    # ② 여리고 → 아이 (중앙 돌파)
    r2 = [(31.88, 35.47), (31.90, 35.36), (31.915, 35.285)]
    # ③ 남쪽: 길갈 → 기브온 → 라기스 → 헤브론 → 드빌 (10장)
    r3 = [(31.84, 35.17), (31.75, 35.00), (31.58, 34.88), (31.53, 35.06),
          (31.44, 34.99)]
    # ④ 북쪽: 길갈 → 중앙 산지 → 메롬 물가 → 하솔 (11장)
    r4 = [(31.89, 35.47), (32.02, 35.36), (32.22, 35.31), (32.50, 35.31), (32.75, 35.38), (32.97, 35.44)]
    s.append(f'  <path d="{smooth(P, r1)}" fill="none" stroke="var(--accent)" stroke-width="4.5" stroke-linecap="round" marker-end="url(#a8a)"/>')
    s.append(f'  <path d="{smooth(P, r2)}" fill="none" stroke="var(--accent)" stroke-width="4" stroke-linecap="round" marker-end="url(#a8a)"/>')
    s.append(f'  <path d="{smooth(P, r3)}" fill="none" stroke="var(--warn)" stroke-width="4" stroke-linecap="round" marker-end="url(#a8w)"/>')
    s.append(f'  <path d="{smooth(P, r4)}" fill="none" stroke="var(--blue)" stroke-width="4" stroke-linecap="round" marker-end="url(#a8b)"/>')
    s += [small_dot(n, Q=P) for n in ['ai', 'lachish', 'hebron', 'debir', 'hazor', 'jerusalem', 'shechem', 'megiddo']]
    s.append(dots(P, ['moab', 'gilgal', 'jericho', 'gibeon', 'merom'], r=5.5))
    s.append(HALO)
    for k, t, dx, dy, a, w in [('moab', '모압 평지', 9, 18, None, 700), ('gilgal', '길갈', 8, -8, None, 700),
                               ('jericho', '여리고', -8, 18, 'end', 700), ('ai', '아이', 2, -10, 'middle', 400),
                               ('gibeon', '기브온', -8, -7, 'end', 700), ('jerusalem', '예루살렘', 8, 16, None, 400),
                               ('lachish', '라기스', -8, 4, 'end', 400), ('hebron', '헤브론', 8, 4, None, 400),
                               ('debir', '드빌', -8, 12, 'end', 400), ('merom', '메롬 물가', -9, 4, 'end', 700),
                               ('hazor', '하솔', 8, -6, None, 400), ('shechem', '세겜', -8, 4, 'end', 400),
                               ('megiddo', '므깃도', -8, 4, 'end', 400)]:
        x, y = xy(P, k)
        s.append(text(x + dx, y + dy, t, 13.5 if w == 700 else 12, w, 'var(--ink)' if w == 700 else 'var(--ink-soft)', a))
    s.append('  </g>')
    s.append('  <g font-size="14" font-weight="800" paint-order="stroke" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round">')
    for p, n, col in [((31.80, 35.63), '①', 'accent'), ((31.96, 35.36), '②', 'accent'), ((31.67, 34.86), '③', 'warn'),
                      ((32.40, 35.36), '④', 'blue')]:
        x, y = P(*p); s.append(f'    <text x="{x:.0f}" y="{y:.0f}" fill="var(--{col})">{n}</text>')
    s.append('  </g>')
    s.append('''  <g transform="translate(578,250)">
    <rect x="0" y="0" width="310" height="262" rx="10" fill="var(--surface)" opacity=".94"/>
    <text x="16" y="30" font-size="14.5" font-weight="800" fill="var(--ink)">여호수아의 정복 순서</text>
    <path d="M16,56 L46,56" stroke="var(--accent)" stroke-width="4.5"/><text x="56" y="61" font-size="13" fill="var(--ink)">① 요단강을 건너 길갈에 진을 침 (3~4장)</text>
    <path d="M16,84 L46,84" stroke="var(--accent)" stroke-width="4"/><text x="56" y="89" font-size="13" fill="var(--ink)">② 여리고 · 아이 — 가운데 (6~8장)</text>
    <path d="M16,112 L46,112" stroke="var(--warn)" stroke-width="4"/><text x="56" y="117" font-size="13" fill="var(--ink)">③ 남쪽 — 기브온 전투 (10장)</text>
    <path d="M16,140 L46,140" stroke="var(--blue)" stroke-width="4"/><text x="56" y="145" font-size="13" fill="var(--ink)">④ 북쪽 — 메롬 물가 전투 (11장)</text>
    <rect x="16" y="160" width="30" height="14" rx="7" fill="var(--ink-soft)" opacity=".16"/><text x="56" y="172" font-size="13" fill="var(--ink-soft)">중앙 산지 (높은 땅)</text>
    <path d="M16,194 L46,194" stroke="var(--ink-soft)" stroke-width="2" stroke-dasharray="2 5"/><text x="56" y="199" font-size="13" fill="var(--ink-soft)">해변 길 (멀리 돌아가는 길)</text>
    <text x="16" y="230" font-size="12" fill="var(--ink-soft)">메롬 물가는 전통적 위치 · 경로는 대략의 방향</text>
    <text x="16" y="248" font-size="12" fill="var(--ink-soft)">③ 남부 전투 뒤 길갈로 돌아옴(10:43)</text>
  </g>''')
    s.append(scalebar(P, 30, 40, 528))
    s.append(compass().replace('translate(862,46)', 'translate(540,46)'))
    return wrap(s)


# ───────────── f9 : 열두 지파의 땅 나누기 ─────────────
def f9():
    return T.tribe_map('t7')


MAPS = dict(f8=f8, f9=f9)


if __name__ == '__main__':
    path = sys.argv[1]
    html = open(path, encoding='utf-8').read()
    for mid, fn in MAPS.items():
        html = splice(html, mid, fn())
    open(path, 'w', encoding='utf-8').write(html)
