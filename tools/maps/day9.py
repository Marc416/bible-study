"""9일차 지도. 실행: python3 tools/maps/day9.py 9일차/index.html"""
import sys
from mapkit import *
import tribes as T
import geo

ELIJAH = geo.Proj(30.0, 40.6, 33.85, 31.0)   # 시돈~호렙산 (위도 약 28.05~33.7)
SOUTH = ('judah', 'simeon', 'benjamin')     # 남유다 = 유다 + 베냐민(왕상 12:21). 시므온은 유다 안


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


def calf(P, p):
    """금송아지 제단 표시: 금색 마름모."""
    x, y = xy(P, p)
    return (f'  <path d="M{x:.1f},{y - 9:.1f} L{x + 9:.1f},{y:.1f} L{x:.1f},{y + 9:.1f} L{x - 9:.1f},{y:.1f} Z" '
            f'fill="var(--gold)" stroke="var(--surface)" stroke-width="2"/>')


# ───────────── f4 : 나라가 둘로 (왕상 12장) ─────────────
def two_kingdoms(P, clip):
    out = [f'  <g clip-path="url(#{clip})" stroke="var(--surface)" stroke-width="1.2" stroke-linejoin="round">']
    for key, *_ in T.TRIBES:
        if key == 'simeon':
            continue
        col = 'warn' if key in SOUTH else 'blue'
        out.append(f'    <path d="{T._path(P, T.POLY[key])}" fill="var(--{col})" fill-opacity=".30"/>')
    out.append('  </g>')
    return '\n'.join(out)


def f4():
    P = T.CANAAN
    s = [base_defs(P, 'k9'), base_use('k9', river_w=2.2, under=two_kingdoms(P, 'k9-clip'))]
    s.append(SEA_TXT)
    for p, t, a in [((32.35, 34.42), '지중해', 'end'), ((32.74, 35.66), '갈릴리 바다', None), ((31.30, 35.30), '사해', 'end')]:
        x, y = xy(P, p); s.append(text(x, y, t, 14.5 if t == '지중해' else 12, 400, 'var(--ink-soft)', a))
    s.append('  </g>')
    s.append(LAND_TXT)
    for p, t in [((31.22, 35.78), '모압'), ((31.92, 36.10), '암몬'), ((30.78, 35.55), '에돔'), ((33.30, 36.35), '아람')]:
        x, y = xy(P, p); s.append(text(x, y, t, 13, 700, 'var(--ink-soft)'))
    s.append('  </g>')
    s.append('  <g text-anchor="middle" paint-order="stroke" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round">')
    x, y = xy(P, (32.62, 35.15)); s.append(text(x, y, '북이스라엘', 19, 800, 'var(--blue)'))
    s.append(text(x, y + 19, '열 지파 · 여로보암', 12.5, 600, 'var(--ink-soft)'))
    x, y = xy(P, (30.93, 34.98)); s.append(text(x, y, '남유다', 19, 800, 'var(--warn)'))
    s.append(text(x, y + 19, '유다 · 베냐민 · 르호보암', 12.5, 600, 'var(--ink-soft)'))
    s.append('  </g>')
    s += [small_dot(P, n, 3.6) for n in ['shechem', 'beersheba']]
    s.append(dots(P, ['samaria', 'jerusalem'], r=5.5))
    s.append(calf(P, 'dan_city'))
    s.append(calf(P, 'bethel'))
    s.append(HALO)
    for k, t, dx, dy, a, w in [('dan_city', '단 — 금송아지', 12, 5, None, 700), ('bethel', '벧엘 — 금송아지', -12, -4, 'end', 700),
                               ('jerusalem', '예루살렘 (성전)', -9, 16, 'end', 700), ('samaria', '사마리아', -9, -6, 'end', 700),
                               ('shechem', '세겜', 7, 4, None, 400), ('beersheba', '브엘세바', 7, 14, None, 400)]:
        x, y = xy(P, k); s.append(text(x + dx, y + dy, t, 13 if w == 700 else 11.5, w, 'var(--ink)' if w == 700 else 'var(--ink-soft)', a))
    s.append('  </g>')
    s.append('''  <g transform="translate(578,22)">
    <rect x="0" y="0" width="310" height="318" rx="10" fill="var(--surface)" opacity=".94"/>
    <text x="16" y="30" font-size="14.5" font-weight="800" fill="var(--ink)">르호보암 때 나라가 둘로 (왕상 12장)</text>
    <rect x="16" y="48" width="26" height="16" rx="3" fill="var(--blue)" fill-opacity=".45"/><text x="52" y="61" font-size="13" fill="var(--ink)">북이스라엘 — 19왕 · 9왕조</text>
    <rect x="16" y="74" width="26" height="16" rx="3" fill="var(--warn)" fill-opacity=".45"/><text x="52" y="87" font-size="13" fill="var(--ink)">남유다 — 20왕 · 다윗 왕조 하나</text>
    <path d="M29,105 L38,114 L29,123 L20,114 Z" fill="var(--gold)"/><text x="52" y="119" font-size="13" fill="var(--ink)">금송아지 제단 (왕상 12:28~29)</text>
    <text x="16" y="154" font-size="13" font-weight="700" fill="var(--ink)">여로보암이 단과 벧엘에 세운 까닭</text>
    <text x="16" y="174" font-size="12.5" fill="var(--ink-soft)">백성이 예루살렘 성전에 제사하러 가면</text>
    <text x="16" y="192" font-size="12.5" fill="var(--ink-soft)">마음이 다시 다윗 집안으로 돌아갈까 봐</text>
    <text x="16" y="222" font-size="12.5" fill="var(--ink-soft)">북쪽 수도: 세겜 → 디르사 → 사마리아</text>
    <text x="16" y="240" font-size="12.5" fill="var(--ink-soft)">(사마리아는 오므리 때부터, 왕상 16:24)</text>
    <text x="16" y="272" font-size="12" fill="var(--ink-soft)">남유다는 유다와 베냐민(왕상 12:21)</text>
    <text x="16" y="290" font-size="12" fill="var(--ink-soft)">지파 경계는 지도책들의 근사값(7일차 그림 9)</text>
  </g>''')
    s.append(scalebar(P, 50, 40, 528))
    s.append(compass().replace('translate(862,46)', 'translate(540,46)'))
    return wrap(s)


# ───────────── f6 : 엘리야의 이동 (왕상 17~19장) ─────────────
def f6():
    P = ELIJAH
    s = [base_defs(P, 'e9'), base_use('e9', river_w=2.0)]
    s.append(SEA_TXT)
    for p, t, a in [((33.0, 33.3), '지중해', 'middle'), ((28.75, 32.85), '수에즈만', 'end'), ((28.45, 34.95), '아카바만', None)]:
        x, y = xy(P, p); s.append(text(x, y, t, 14.5 if t == '지중해' else 12, 400, 'var(--ink-soft)', a))
    s.append('  </g>')
    s.append(LAND_TXT)
    for p, t in [((29.9, 31.05), '나일강'), ((29.55, 33.55), '시나이 반도'), ((31.35, 30.5), '애굽'), ((32.0, 37.6), '아라비아 사막')]:
        x, y = xy(P, p); s.append(text(x, y, t, 12.5, 400, 'var(--ink-soft)'))
    x, y = xy(P, (31.30, 35.47)); s.append(text(x + 6, y, '사해', 11.5, 400, 'var(--ink-soft)'))
    s.append('  </g>')
    s.append(f'  <defs>{marker("a6a", "accent", 3.4)}{marker("a6w", "warn", 3.4)}</defs>')
    r1 = [(32.37, 35.69), (32.30, 35.60), (32.6, 35.45), (33.0, 35.30), (33.35, 35.27)]     # 그릿 시내 → 사르밧
    r2 = [(33.36, 35.25), (33.10, 35.12), (32.85, 35.06), (32.69, 35.08)]                   # 사르밧 → 갈멜산
    r3 = [(32.66, 35.12), (32.60, 35.24), (32.565, 35.32)]                                   # 갈멜산 → 이스르엘
    r4 = [(32.54, 35.32), (32.2, 35.25), (31.8, 35.20), (31.45, 35.0), (31.26, 34.85)]      # 이스르엘 → 브엘세바
    r5 = [(31.23, 34.84), (30.8, 34.65), (30.2, 34.45), (29.5, 34.15), (28.62, 33.98)]       # 브엘세바 → 광야 → 호렙산
    for r, col in [(r1, 'accent'), (r2, 'accent'), (r3, 'accent'), (r4, 'warn'), (r5, 'warn')]:
        m = 'a6a' if col == 'accent' else 'a6w'
        s.append(f'  <path d="{smooth(P, r)}" fill="none" stroke="var(--{col})" stroke-width="3.4" stroke-linecap="round" marker-end="url(#{m})"/>')
    s += [small_dot(P, n, 3.4) for n in ['sidon', 'samaria', 'jerusalem']]
    s.append(dots(P, ['tishbe', 'zarephath', 'carmel', 'jezreel', 'beersheba', 'sinai'], r=4.8))
    x, y = P(30.9, 34.70); s.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="4.8" fill="var(--warn)" stroke="var(--surface)" stroke-width="2"/>')
    s.append(HALO)
    for k, t, dx, dy, a, w in [('sidon', '시돈', 8, -4, None, 400), ('zarephath', '사르밧', 9, 5, None, 700),
                               ('carmel', '갈멜산', -9, 0, 'end', 700), ('jezreel', '이스르엘', 9, -2, None, 700),
                               ('tishbe', '디셉 (길르앗)', 9, 6, None, 700), ('samaria', '사마리아', -8, 6, 'end', 400),
                               ('jerusalem', '예루살렘', -8, 6, 'end', 400), ('beersheba', '브엘세바', -9, 5, 'end', 700),
                               ('sinai', '호렙산 (시내산)', -10, 5, 'end', 700)]:
        x, y = xy(P, k); s.append(text(x + dx, y + dy, t, 13 if w == 700 else 11.5, w, 'var(--ink)' if w == 700 else 'var(--ink-soft)', a))
    x, y = P(30.9, 34.70); s.append(text(x + 9, y + 5, '로뎀 나무 (광야 하룻길)', 12.5, 700, 'var(--ink)'))
    s.append('  </g>')
    s += nums(P, [((33.05, 35.55), '①', 'accent'), ((33.0, 34.80), '②', 'accent'), ((32.45, 35.40), '③', 'accent'),
                  ((31.75, 35.38), '④', 'warn'), ((29.8, 34.45), '⑤', 'warn')])
    s.append('''  <g transform="translate(560,250)">
    <rect x="0" y="0" width="328" height="274" rx="10" fill="var(--surface)" opacity=".94"/>
    <text x="16" y="28" font-size="14.5" font-weight="800" fill="var(--ink)">엘리야의 길 (왕상 17~19장)</text>
    <text x="16" y="54" font-size="12.5" fill="var(--accent)">① 가뭄 선포 · 그릿 시냇가 → 시돈 땅 사르밧</text>
    <text x="16" y="76" font-size="12.5" fill="var(--accent)">② 3년 만에 아합 앞으로 · 갈멜산 대결</text>
    <text x="16" y="98" font-size="12.5" fill="var(--accent)">③ 비가 오자 아합보다 먼저 이스르엘로</text>
    <text x="16" y="120" font-size="12.5" fill="var(--warn)">④ 이세벨의 위협 · 남쪽 브엘세바로 도망</text>
    <text x="16" y="142" font-size="12.5" fill="var(--warn)">⑤ 광야 로뎀 나무 → 40일 걸어 호렙산</text>
    <text x="16" y="164" font-size="12.5" fill="var(--warn)">    세미한 소리를 듣고 사명을 받음</text>
    <text x="16" y="198" font-size="12" fill="var(--ink-soft)">그릿 시내 · 디셉 · 로뎀 나무 자리 · 호렙산은</text>
    <text x="16" y="216" font-size="12" fill="var(--ink-soft)">위치가 확정되지 않아 전통적 위치나 대략의</text>
    <text x="16" y="234" font-size="12" fill="var(--ink-soft)">위치를 썼습니다. 화살표는 대략의 방향입니다.</text>
    <text x="16" y="258" font-size="12" fill="var(--ink-soft)">강의에서 짚은 곳: 시돈 · 갈멜산 · 브엘세바 · 시내산</text>
  </g>''')
    s.append(scalebar(P, 100, 40, 528))
    s.append(compass())
    return wrap(s)


MAPS = dict(f4=f4, f5=f6)


if __name__ == '__main__':
    path = sys.argv[1]
    html = open(path, encoding='utf-8').read()
    for mid, fn in MAPS.items():
        html = splice(html, mid, fn())
    open(path, 'w', encoding='utf-8').write(html)
