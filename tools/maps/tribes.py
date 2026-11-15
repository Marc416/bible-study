"""열두 지파의 땅 분배(수 13~19장) 지도 부품과 면적 계산.

지파 경계는 고고학으로 확정된 선이 아니다. 여호수아 13~19장의 경계 지명을
오늘날 위치에 맞춘 성서 지도책들의 일반적인 그림을 따라 위경도로 옮긴 근사값이다.
서쪽 경계는 바다까지, 요단강 쪽 경계는 강·호수 안쪽까지 조금 넘겨 그리고,
그림에서는 땅(clipPath) 안쪽만 칠하고 호수를 위에 덮어 실제 해안선·호숫가를 따른다.

실행(면적표 출력): python3 tools/maps/tribes.py
"""
import math
import geo
from mapkit import smooth, xy, text

CANAAN = geo.Proj(33.85, 39.15, 33.45, 32.0)   # 가나안 땅 확대 (위도 30.65~33.45). 오른쪽은 표 자리

# 요단강 → 갈릴리 바다 → 요단강 → 사해 가운데를 잇는 선(북→남, Natural Earth 요단강 중심선 기준).
# 서쪽 지파의 동쪽 경계와 동쪽 지파의 서쪽 경계가 이 선을 함께 쓴다.
JORDAN = [(33.50, 35.70), (33.27, 35.633), (33.18, 35.60), (32.90, 35.60), (32.80, 35.585), (32.72, 35.577),
          (32.64, 35.562), (32.52, 35.560), (32.40, 35.553), (32.25, 35.565), (32.15, 35.551),
          (32.09, 35.545), (32.01, 35.525), (31.93, 35.540), (31.83, 35.538), (31.765, 35.559),
          (31.60, 35.50), (31.45, 35.48), (31.30, 35.45), (31.10, 35.44), (30.98, 35.43)]


def _lon_at(lat):
    for (a, x1), (b, x2) in zip(JORDAN, JORDAN[1:]):
        if b <= lat <= a:
            return x1 + (lat - a) * (x2 - x1) / (b - a)
    raise ValueError(lat)


def river(lat_from, lat_to):
    """요단선 위의 두 위도 사이 점들(lat_from에서 lat_to 방향)."""
    lo, hi = sorted((lat_from, lat_to))
    mid = [p for p in JORDAN if lo < p[0] < hi]
    pts = [(lat_from, _lon_at(lat_from))] + sorted(mid, reverse=lat_from > lat_to) + [(lat_to, _lon_at(lat_to))]
    return pts


# (위도, 경도) 다각형. 바다 쪽은 일부러 넘겨 그린다(땅으로 잘라 냄).
POLY = {
    'judah': [(31.87, 34.30), (31.87, 34.72), (31.78, 34.90), (31.75, 35.05), (31.78, 35.20),
              (31.77, 35.30), (31.80, 35.42), (31.79, 35.50)] + river(31.765, 30.98) +
             [(30.85, 35.22), (30.66, 34.80), (30.66, 34.42), (30.90, 34.20), (31.15, 33.75), (31.30, 33.70)],
    'simeon': [(31.45, 34.50), (31.40, 34.72), (31.33, 34.92), (31.22, 35.02), (31.10, 34.98),
               (31.02, 34.85), (31.05, 34.62), (31.15, 34.42), (31.32, 34.38)],
    'benjamin': [(31.78, 35.20), (31.75, 35.05), (31.78, 34.98), (31.86, 35.02), (31.93, 35.10),
                 (31.95, 35.25), (31.92, 35.45)] + river(31.92, 31.765) + [(31.79, 35.50), (31.80, 35.42), (31.77, 35.30)],
    'dan': [(31.87, 34.30), (31.87, 34.72), (31.78, 34.90), (31.75, 35.05), (31.78, 34.98),
            (31.86, 35.02), (31.93, 35.02), (32.03, 34.95), (32.10, 34.85), (32.10, 34.30)],
    'ephraim': [(32.10, 34.30), (32.10, 34.85), (32.03, 34.95), (31.93, 35.02), (31.93, 35.10),
                (31.95, 35.25), (31.92, 35.45)] + river(31.92, 32.12) +
               [(32.15, 35.35), (32.17, 35.18), (32.16, 35.00), (32.18, 34.80), (32.18, 34.30)],
    'manasseh_w': [(32.18, 34.30), (32.18, 34.80), (32.16, 35.00), (32.17, 35.18), (32.15, 35.35)] +
                  river(32.12, 32.52) + [(32.50, 35.35), (32.55, 35.15), (32.70, 35.02),
                  (32.80, 34.95), (32.86, 34.70), (32.86, 34.30)],
    'issachar': [(32.50, 35.35), (32.55, 35.25), (32.68, 35.31), (32.70, 35.42)] + river(32.71, 32.52),
    'zebulun': [(32.55, 35.15), (32.55, 35.25), (32.68, 35.31), (32.70, 35.42), (32.80, 35.40),
                (32.85, 35.28), (32.82, 35.15), (32.72, 35.08), (32.70, 35.02)],
    'asher': [(32.86, 34.30), (32.86, 34.70), (32.80, 34.95), (32.70, 35.02), (32.72, 35.08),
              (32.82, 35.15), (32.85, 35.28), (32.95, 35.31), (33.10, 35.33), (33.30, 35.38),
              (33.50, 35.40), (33.50, 34.80)],
    'naphtali': [(32.70, 35.42)] + river(32.71, 33.50) + [(33.50, 35.40), (33.30, 35.38), (33.10, 35.33),
                 (32.95, 35.31), (32.85, 35.28), (32.80, 35.40)],
    'reuben': [(31.80, 35.60), (31.84, 35.75), (31.82, 35.92), (31.62, 35.97), (31.47, 35.95),
               (31.44, 35.82), (31.47, 35.70), (31.47, 35.62)] + river(31.47, 31.78),
    'gad': [(31.84, 35.75), (31.82, 35.92), (32.05, 35.86), (32.30, 35.95), (32.45, 35.95),
            (32.60, 35.75), (32.68, 35.66), (32.80, 35.65)] + river(32.80, 31.78) + [(31.80, 35.60)],
    'manasseh_e': [(32.80, 35.65), (32.68, 35.66), (32.60, 35.75), (32.45, 35.95), (32.42, 36.20),
                   (32.45, 36.45), (32.62, 36.62), (32.85, 36.55), (33.05, 36.35), (33.25, 36.05),
                   (33.38, 35.88), (33.30, 35.72)] + river(33.27, 32.80),
}

# 지파 정보: 이름, 2차 인구조사(민 26장, 20세 이상 남자), 무리, 색 번호, 라벨 위치(위도, 경도)
TRIBES = [
    ('reuben', '르우벤', 43730, 'east', 1, (31.66, 35.76)),
    ('gad', '갓', 40500, 'east', 2, (32.12, 35.74)),
    ('manasseh_e', '므낫세 반', 52700, 'east', 3, (32.98, 36.12)),
    ('judah', '유다', 76500, 'south', 4, (31.50, 34.98)),
    ('simeon', '시므온', 22200, 'south', 5, (31.16, 34.70)),
    ('benjamin', '베냐민', 45600, 'mid', 6, (31.88, 35.21)),
    ('dan', '단', 64400, 'mid', 7, (31.93, 34.83)),
    ('ephraim', '에브라임', 32500, 'mid', 8, (32.06, 35.12)),
    ('manasseh_w', '므낫세 반', 52700, 'mid', 3, (32.36, 35.18)),
    ('issachar', '잇사갈', 64300, 'north', 9, (32.60, 35.45)),
    ('zebulun', '스불론', 60500, 'north', 10, (32.74, 35.22)),
    ('asher', '아셀', 53400, 'north', 11, (33.12, 35.20)),
    ('naphtali', '납달리', 45400, 'north', 12, (33.10, 35.50)),
]


# ───────── 면적 계산: 위도 줄마다 다각형과 만나는 구간을 구해 땅 ∩ 지파 − 호수 길이를 더한다 ─────────
def _row_spans(rings, lat):
    """ring 목록(경도, 위도)과 위도 lat 수평선이 만나는 경도 구간(짝수-홀수 규칙)."""
    xs = []
    for r in rings:
        n = len(r)
        for i in range(n):
            (x1, y1), (x2, y2) = r[i - 1], r[i]
            if (y1 > lat) != (y2 > lat):
                xs.append(x1 + (lat - y1) * (x2 - x1) / (y2 - y1))
    xs.sort()
    return [(xs[i], xs[i + 1]) for i in range(0, len(xs) - 1, 2)]


def _inter(a, b):
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        lo, hi = max(a[i][0], b[j][0]), min(a[i][1], b[j][1])
        if lo < hi: out.append((lo, hi))
        if a[i][1] < b[j][1]: i += 1
        else: j += 1
    return out


def _minus(a, b):
    out = []
    for lo, hi in a:
        cur = lo
        for blo, bhi in b:
            if bhi <= cur or blo >= hi: continue
            if blo > cur: out.append((cur, blo))
            cur = max(cur, bhi)
        if cur < hi: out.append((cur, hi))
    return out


def _bbox_rings(features, box):
    lon0, lat0, lon1, lat1 = box
    out = []
    for ft in features:
        for r in geo.rings(ft['geometry']):
            if any(lon0 <= x <= lon1 and lat0 <= y <= lat1 for x, y in r):
                out.append([(x, y) for x, y in r])
    return out


def areas(step=0.004):
    box = (33.5, 30.5, 37.0, 33.6)
    land = _bbox_rings(geo.load('land'), box)
    lakes = [r for ft in geo.load('lakes') if ft['properties'].get('name') in ('Sea of Galilee', 'Dead Sea')
             for r in geo.rings(ft['geometry'])]
    res = {}
    for key, pts in POLY.items():
        ring = [(lon, lat) for lat, lon in pts]
        lats = [p[0] for p in pts]
        a = 0.0
        lat = min(lats) + step / 2
        while lat < max(lats):
            spans = _minus(_inter(_row_spans([ring], lat), _row_spans(land, lat)), _row_spans(lakes, lat))
            w = sum(hi - lo for lo, hi in spans)
            a += w * math.cos(math.radians(lat)) * 111.32 * step * 111.32
            lat += step
        res[key] = a
    return res


# ───────── 그리기 ─────────
def _path(P, pts):
    q = [xy(P, p) for p in pts]
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in q) + 'Z'


def fills(P, clip, only=None, fade=None):
    """지파 영역 색칠. base_use(under=...)로 넣어 해안선·강·호수 아래에 깐다.
    only: 이 지파만 진하게 칠하고 나머지는 흐리게(6일차용)."""
    out = [f'  <g clip-path="url(#{clip})" stroke="var(--surface)" stroke-width="1.6" stroke-linejoin="round">']
    for key, name, pop, grp, c, lab in TRIBES:
        op = '.62' if (only is None or key in only) else '.16'
        out.append(f'    <path d="{_path(P, POLY[key])}" fill="var(--tribe-{c})" fill-opacity="{op}"/>')
    out.append('  </g>')
    return '\n'.join(out)


def labels(P, only=None, sizes=None):
    s = ['  <g text-anchor="middle" paint-order="stroke" stroke="var(--surface)" stroke-width="3.5" stroke-linejoin="round">']
    for key, name, pop, grp, c, lab in TRIBES:
        if only is not None and key not in only:
            continue
        x, y = xy(P, lab)
        big = key in ('judah', 'manasseh_e', 'manasseh_w', 'gad', 'reuben', 'asher', 'naphtali', 'ephraim')
        s.append(text(x, y, name, 15 if big else 13, 800, 'var(--ink)'))
        if sizes:
            s.append(text(x, y + 16, sizes[key], 11.5, 400, 'var(--ink-soft)'))
    s.append('  </g>')
    return s


def merged_areas(split=False):
    """시므온을 뺀 유다, 동서를 합친 므낫세로 정리한 면적(km²). split=True면 므낫세를 동서로 나눈다."""
    a = areas()
    a['judah'] -= a['simeon']
    if not split:
        a['manasseh'] = a.pop('manasseh_w') + a.pop('manasseh_e')
    return a


NAMES = dict(reuben='르우벤', gad='갓', manasseh='므낫세', judah='유다', simeon='시므온', benjamin='베냐민',
             dan='단', ephraim='에브라임', manasseh_e='므낫세 반(동)', manasseh_w='므낫세 반(서)', issachar='잇사갈', zebulun='스불론', asher='아셀', naphtali='납달리')
COLOR = {k: c for k, _, _, _, c, _ in TRIBES}
COLOR['manasseh'] = 3
POP = {k: p for k, _, p, *_ in TRIBES}
POP['manasseh'] = 52700


def panel(a, x=578, y=22, w=310, only=None):
    """오른쪽 막대 표: 땅 크기 순서."""
    rows = sorted(a.items(), key=lambda kv: -kv[1])
    mx = rows[0][1]
    h = 70 + 27 * len(rows) + 56
    s = [f'  <g transform="translate({x},{y})">',
         f'    <rect x="0" y="0" width="{w}" height="{h}" rx="10" fill="var(--surface)" opacity=".94"/>',
         '    <text x="16" y="28" font-size="14.5" font-weight="800" fill="var(--ink)">지파별 땅 크기 (근사)</text>',
         '    <text x="16" y="48" font-size="11.5" fill="var(--ink-soft)">지도에 칠한 넓이를 잰 값 · 큰 순서</text>']
    bw = w - 108 - 62
    for i, (k, v) in enumerate(rows):
        yy = 70 + 27 * i
        op = '1' if (only is None or k in only) else '.35'
        s.append(f'    <g opacity="{op}">')
        s.append(f'    <text x="16" y="{yy + 13}" font-size="13" font-weight="700" fill="var(--ink)">{NAMES[k]}</text>')
        s.append(f'    <rect x="108" y="{yy + 1}" width="{max(2, bw * v / mx):.1f}" height="15" rx="3" fill="var(--tribe-{COLOR[k]})"/>')
        s.append(f'    <text x="{w - 14}" y="{yy + 13}" font-size="12" text-anchor="end" fill="var(--ink-soft)">{round(v, -2):,.0f}</text>')
        s.append('    </g>')
    yy = 70 + 27 * len(rows) + 8
    s.append(f'    <text x="16" y="{yy + 12}" font-size="12" fill="var(--ink-soft)">단위 km² · 레위 지파는 땅 대신 성읍 48개</text>')
    s.append(f'    <text x="16" y="{yy + 32}" font-size="12" fill="var(--ink-soft)">경계는 지도책들의 일반적인 그림을 옮긴 근사값</text>')
    s.append('  </g>')
    return '\n'.join(s)


if __name__ == '__main__':
    a = areas()
    tot = sum(a.values())
    for key, name, pop, *_ in TRIBES:
        print(f'{name:8s} {a[key]:7.0f} km²  {a[key] / tot * 100:5.1f}%  인구 {pop}')
    print('합계', round(tot))


# ───────── 지도 한 장 ─────────
CITY = dict(jerusalem=(31.778, 35.235), jericho=(31.871, 35.444), shechem=(32.213, 35.282),
            shiloh=(32.055, 35.289), hebron=(31.532, 35.095),
            beersheba=(31.245, 34.84), dan_city=(33.249, 35.652))


def tribe_map(pid, only=None, show_panel=True, cities=True, dan_move=True, defs=True):
    """열두 지파 땅 분배 지도. only=['reuben','gad','manasseh_e']처럼 주면 그 지파만 진하게."""
    from mapkit import base_defs, base_use, HALO, SEA_TXT, LAND_TXT, compass, scalebar, wrap
    P = CANAAN
    s = [base_defs(P, pid)] if defs else []
    s.append(base_use(pid, river_w=2.2, under=fills(P, f'{pid}-clip', only)))
    # 바다·호수·이웃 나라
    s.append(SEA_TXT)
    for p, t, a in [((32.35, 34.42), '지중해', 'end'), ((32.74, 35.66), '갈릴리 바다', None), ((31.30, 35.30), '사해', 'end')]:
        x, y = xy(P, p); s.append(text(x, y, t, 14.5 if t == '지중해' else 12, 400, 'var(--ink-soft)', a))
    s.append('  </g>')
    s.append(LAND_TXT)
    for p, t in [((31.22, 35.78), '모압'), ((31.92, 36.10), '암몬'), ((30.78, 35.55), '에돔'), ((33.30, 36.35), '아람')]:
        x, y = xy(P, p); s.append(text(x, y, t, 13, 700, 'var(--ink-soft)'))
    x, y = xy(P, (32.43, 35.60)); s.append(text(x - 3, y, '요단강', 12, 400, 'var(--ink-soft)', 'end'))
    x, y = xy(P, (33.33, 35.24)); s.append(text(x, y, '두로', 12, 400, 'var(--ink-soft)', 'end'))
    s.append('  </g>')
    if dan_move:
        a, b = xy(P, (32.02, 34.98)), xy(P, CITY['dan_city'])
        s.append(f'''  <defs><marker id="{pid}-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="var(--tribe-7)"/></marker></defs>
  <path d="M{a[0]:.0f},{a[1]:.0f} C{a[0] - 40:.0f},{a[1] - 150:.0f} {b[0] - 120:.0f},{b[1] + 60:.0f} {b[0] - 6:.0f},{b[1] + 6:.0f}" fill="none" stroke="var(--tribe-7)" stroke-width="2.6" stroke-dasharray="7 5" marker-end="url(#{pid}-ar)" opacity=".95"/>''')
    if cities:
        shown = {k: v for k, v in CITY.items() if dan_move or k != 'dan_city'}
        c = ''.join(f'<circle cx="{xy(P, p)[0]:.1f}" cy="{xy(P, p)[1]:.1f}" r="3.6"/>' for p in shown.values())
        s.append(f'  <g fill="var(--ink)" stroke="var(--surface)" stroke-width="1.5">{c}</g>')
    s += labels(P, only)
    if cities:
        s.append('  <g paint-order="stroke" stroke="var(--surface)" stroke-width="3" stroke-linejoin="round">')
        for k, t, dx, dy, a in [('jerusalem', '예루살렘', -7, 13, 'end'), ('jericho', '여리고', 7, 16, None),
                                ('shechem', '세겜', 7, -4, None), ('shiloh', '실로', 7, 5, None),
                                ('hebron', '헤브론', -7, 4, 'end'),
                                ('beersheba', '브엘세바', 7, 14, None), ('dan_city', '단(라이스)', 7, -4, None)]:
            if k in shown:
                x, y = xy(P, CITY[k]); s.append(text(x + dx, y + dy, t, 11.5, 600, 'var(--ink-soft)', a))
        s.append('  </g>')
    if show_panel:
        s.append(panel(merged_areas(split=only is not None), only=only))
    s.append(scalebar(P, 50, 40, 528))
    s.append(compass() if not show_panel else compass().replace('translate(862,46)', 'translate(540,46)'))
    return wrap(s)
