"""Profile README art in the portfolio site's design (near-white ground, black type, lime on dark only).

Writes assets/{hero,check-*}-{light,dark}.svg and assets/footer.svg.
Run: python tools/make_assets.py <font-dir>
<font-dir> holds Pretendard-{Regular,SemiBold,Bold} (.otf or .woff2) and Anton-Regular (.ttf or .woff).
Text is drawn as outlines, because GitHub shows SVG as an image and cannot load web fonts.
Text and figures in the cards are copied from README.md and the portfolio site; change them together.
"""
import glob, os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

THEMES = {
    'light': dict(ground='#FAFAFA', card='#FFFFFF', line='#EBEBEB', ink='#1A1A1A', muted='#4D4D4D', before='#808080',
                  after='#1A1A1A', chip='#D3FF4D', chip_ink='#1A1A1A', button='#333333', button_ink='#FFFFFF'),
    'dark': dict(ground='#1A1A1A', card='#23251F', line='#23251F', ink='#FFFFFF', muted='#B3B3B3', before='#B3B3B3',
                 after='#C6FF00', chip='#C6FF00', chip_ink='#1A1A1A', button='#FFFFFF', button_ink='#1A1A1A'),
}
PANEL = dict(ground='#1A1A1A', inner='#23251F', track='#3A3D33', ink='#FFFFFF', muted='#B3B3B3', lime='#C6FF00', grey='#808080')
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
FONTS = {}


def font(name):
    if name not in FONTS:
        path = sorted(glob.glob(os.path.join(sys.argv[1], name + '.*')))[0]
        f = TTFont(path)
        FONTS[name] = (f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm, f['hmtx'])
    return FONTS[name]


def text(s, x, y, size, face='Pretendard-Regular', track=-0.025, fill='#000', anchor='start'):
    """One line of text as an SVG path. Returns (svg, width). A character the face lacks falls back to Pretendard Bold."""
    runs = []
    for ch in s:
        gs, cmap, upm, hmtx = font(face)
        if ord(ch) not in cmap:
            gs, cmap, upm, hmtx = font('Pretendard-Bold')
        name = cmap.get(ord(ch), '.notdef')
        runs.append((gs, name, size / upm, hmtx[name][0] * size / upm + track * size))
    advance = sum(r[3] for r in runs) - track * size
    ox = x - advance if anchor == 'end' else x
    d = []
    cx = 0.0
    for gs, name, scale, adv in runs:
        pen = SVGPathPen(gs)  # one pen per glyph: composite glyphs resolve against their own font
        gs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, ox + cx, y)))
        d.append(pen.getCommands())
        cx += adv
    return f'<path fill="{fill}" d="{"".join(d)}"/>', advance


def hero(c):
    W, H = 1200, 460
    parts = [f'<rect width="{W}" height="{H}" rx="24" fill="{c["ground"]}"/>']
    if c['ground'] == '#FAFAFA':
        parts.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="24" fill="none" stroke="{c["line"]}"/>')
    # left: chip, headline, who, link
    chip, cw = text('ML 연구 · 추천 모델 재현과 평가', 0, 0, 17, 'Pretendard-SemiBold', fill=c['chip_ink'])
    parts.append(f'<rect x="56" y="64" width="{cw + 36:.1f}" height="40" rx="20" fill="{c["chip"]}"/>')
    parts.append(text('ML 연구 · 추천 모델 재현과 평가', 74, 90, 17, 'Pretendard-SemiBold', fill=c['chip_ink'])[0])
    p, w1 = text('추천 모델을 재현하고,', 56, 186, 54, 'Pretendard-Bold', fill=c['ink']); parts.append(p)
    p, w2 = text('어디서 틀리는지 검증합니다.', 56, 254, 54, 'Pretendard-Bold', fill=c['ink']); parts.append(p)
    p, w3 = text('김승윤 · 한성대학교 컴퓨터공학부 4학년', 56, 310, 19, fill=c['muted']); parts.append(p)
    p, w4 = text('한양대학교 BigDaS Lab 2027년 1학기 석사 입학 예정', 56, 340, 19, fill=c['muted']); parts.append(p)
    label, lw = text('seungyoon-portfolio.vercel.app', 0, 0, 18, 'Pretendard-SemiBold', fill=c['button_ink'])
    parts.append(f'<rect x="56" y="368" width="{lw + 56:.1f}" height="52" rx="26" fill="{c["button"]}"/>')
    parts.append(text('seungyoon-portfolio.vercel.app', 84, 400, 18, 'Pretendard-SemiBold', fill=c['button_ink'])[0])
    # right: the measured result, always on the dark panel
    px, pw = 760, 384
    assert 56 + max(w1, w2, w3, w4) < px - 24, 'left column runs into the panel'
    k = PANEL
    panel = k['inner'] if c['ground'] == k['ground'] else k['ground']
    cell = k['track'] if panel == k['inner'] else k['inner']
    parts.append(f'<rect x="{px}" y="56" width="{pw}" height="348" rx="24" fill="{panel}"/>')
    ix, iw = px + 32, pw - 64
    parts.append(text('SafeDrug (IJCAI\'21) 재현과 군집화', ix, 100, 15, 'Pretendard-SemiBold', fill=k['lime'])[0])
    rows = [('원 논문 · test Jaccard', '0.511', 0.511, k['muted'], k['grey']), ('재현 · 시드 0~3', '0.508~0.515', 0.515, k['lime'], k['lime'])]
    for i, (label, value, v, ink, bar) in enumerate(rows):
        y = 150 + i * 68
        parts.append(text(label, ix, y, 15, fill=k['ink'] if i else k['muted'])[0])
        parts.append(text(value, ix + iw, y, 28, 'Anton-Regular', 0, ink, 'end')[0])
        parts.append(f'<rect x="{ix}" y="{y + 14}" width="{iw}" height="12" rx="6" fill="{k["track"] if cell != k["track"] else "#4A4E41"}"/>')
        parts.append(f'<rect x="{ix}" y="{y + 14}" width="{iw * v / 0.6:.1f}" height="12" rx="6" fill="{bar}"/>')
    parts.append(f'<rect x="{ix}" y="284" width="{iw}" height="88" rx="16" fill="{cell}"/>')
    p, gw = text('0.061', ix + 20, 348, 52, 'Anton-Regular', 0, k['ink']); parts.append(p)
    parts.append(text('군집 간 Jaccard 격차', ix + 36 + gw, 322, 15, 'Pretendard-SemiBold', fill=k['ink'])[0])
    parts.append(text('보정 후 · p 0.003', ix + 36 + gw, 346, 15, fill=k['muted'])[0])
    return svg(W, H, '추천 모델을 재현하고, 어디서 틀리는지 검증합니다 · 김승윤, 한성대학교 컴퓨터공학부 4학년, 한양대학교 BigDaS Lab 2027년 1학기 석사 입학 예정 · SafeDrug 재현 test Jaccard 0.508~0.515 (원 논문 0.511), 군집 간 Jaccard 격차 0.061 (p 0.003) · seungyoon-portfolio.vercel.app', parts)


def check(c, question, before, after, verdict, label):
    # One full-width row per record, so the text stays readable on a phone.
    W, H = 1200, 140
    stroke = f' stroke="{c["line"]}"' if c['card'] == '#FFFFFF' else ''
    parts = [f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="{c["card"]}"{stroke}/>']
    p, wq = text(question, 40, 64, 26, 'Pretendard-SemiBold', fill=c['ink']); parts.append(p)
    p, wv = text(verdict, 40, 100, 19, fill=c['muted']); parts.append(p)
    p, wc = text(after, W - 40, 92, 56, 'Anton-Regular', 0, c['after'], 'end'); parts.append(p)
    p, wa = text('→', W - 40 - wc - 18, 86, 38, 'Pretendard-Bold', 0, c['muted'], 'end'); parts.append(p)
    p, wb = text(before, W - 40 - wc - wa - 36, 92, 56, 'Anton-Regular', 0, c['before'], 'end'); parts.append(p)
    assert 40 + max(wq, wv) < W - 40 - wc - wa - wb - 36 - 32, f'{question} runs into the figures'
    return svg(W, H, label, parts)


def footer():
    # One mid-grey ink that reads on GitHub's light and dark themes alike: the footer has no ground of its own.
    W, H = 1200, 200
    _, w = text('Seungyoon Kim', 0, 0, 200, 'Pretendard-Bold', -0.04, '#808080')
    size = 200 * (W - 80) / w
    p, _ = text('Seungyoon Kim', 40, 24 + size * 0.74, size, 'Pretendard-Bold', -0.04, '#808080')
    return svg(W, H, 'Seungyoon Kim', [p])


def svg(w, h, label, parts):
    body = '\n  '.join(parts)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">\n  {body}\n</svg>\n'


CHECKS = {
    'cluster': ('군집 격차의 원인: 방문 표현 부족 가설', '0.508', '0.518', '전체 Jaccard는 올랐지만 군집 격차 0.061은 그대로',
                '군집 격차의 원인이 방문 표현 부족이라는 가설: 입원 시점 텍스트 attention으로 전체 Jaccard는 0.508에서 0.518로 올랐지만 군집 간 격차 0.061은 줄지 않음'),
    'dcc': ('DCC 드문 증상 F1 개선', '0.5967', '0.6496', 'pos_weight 조정 · Macro F1@0.5 · 최종 제출 0.6599',
            'DCC 예선 증상 다중 라벨 분류 Macro F1@0.5, pos_weight 조정으로 0.5967에서 0.6496, 최종 제출 앙상블 Validation 0.6599'),
    'ddi': ('SafeDrug DDI 페널티의 군집별 영향', '0.030', '0.016', '페널티를 끄면 군집 간 초과 DDI 격차 감소 · 4시드',
            'SafeDrug DDI 페널티를 끄자 군집 간 초과 DDI 격차가 0.030에서 0.016으로 감소, k = 10, 4시드 모두'),
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for theme, c in THEMES.items():
        files = {f'hero-{theme}.svg': hero(c)}
        if theme == 'light':
            files['footer.svg'] = footer()
        for key, args in CHECKS.items():
            files[f'check-{key}-{theme}.svg'] = check(c, *args)
        for name, body in files.items():
            with open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(body)
            print(name, len(body) // 1024, 'KB')
