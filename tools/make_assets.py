"""Profile README art in the portfolio site's design (charcoal ground, mint accent, wide lowercase names, 2px rules).

Writes assets/{hero,work-title,work-<id>,skills}-{light,dark}.svg.
Run: python tools/make_assets.py <font-dir>
<font-dir> holds unbounded-latin-{500,700}-normal.woff2, sora-latin-{400,600}-normal.woff2 (from @fontsource)
and Pretendard-{Regular,SemiBold,ExtraBold}.otf. Reading .woff2 needs the brotli package.
Text is drawn as outlines, because GitHub shows SVG as an image and cannot load web fonts.
Names and figures are copied from the portfolio site (index.html, the W array); change them together.
"""
import glob, os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

THEMES = {
    # hero ground and sphere tones, then the colours used on GitHub's own page background
    'dark': dict(ground='#1f2428', hi='#2a3137', lo='#15191c', ink='#eef1ee', muted='#aab4b0', acc='#9fe0c5'),
    'light': dict(ground='#f1f3ef', hi='#ffffff', lo='#dbe1d8', ink='#3f5a52', muted='#5b6f68', acc='#3f5a52'),
}
FACE = {'U5': 'unbounded-latin-500-normal', 'U7': 'unbounded-latin-700-normal', 'S4': 'sora-latin-400-normal',
        'S6': 'sora-latin-600-normal', 'P4': 'Pretendard-Regular', 'P6': 'Pretendard-SemiBold', 'P8': 'Pretendard-ExtraBold'}
FALLBACK = {'U5': 'P6', 'U7': 'P8', 'S4': 'P4', 'S6': 'P6'}
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
FONTS = {}
W = 1200

# (id, name, one line, right side, right side is a result -> accent colour, link)
WORK = [
    ('research', 'drug recommendation', 'SafeDrug, GAMENet, MICRON, HI-DR 재현', '격차 0.061', True, 'https://github.com/seung-oon/drug-recommendation-research'),
    ('dcc', 'dcc 2026', '119 신고 전화 음성 증상 분류', '장려상', True, 'https://github.com/KozzilzzilE/DCC_Problem'),
    ('runify', 'runify', '그린 도형을 러닝 코스로 바꾸는 서버', 'Backend', False, 'https://github.com/KozzilzzilE/Running-Sketch-Server'),
    ('safewalk', 'safe-walk', '보행 안전점수 API', 'Backend', False, 'https://github.com/safe-waalk/BE'),
    ('wayvi', 'wayvi', '쇼츠 링크에서 여행 동선까지', 'Full Stack', False, 'https://github.com/Reeltrip/Backend'),
    ('shiftrhythm', 'shiftrhythm', '근무표 OCR, 교대근무 리듬 코칭 앱', 'Backend', False, 'https://github.com/2026-1-midtone/Backend'),
    ('onroot', 'onroot ai', '자격증 학습 플래너', 'Backend', False, 'https://github.com/On-root-AI/BE'),
]
SKILLS = [
    ('ai, ml', 'Python, PyTorch, Transformers, Wav2Vec2, LangChain, RAG'),
    ('backend', 'Java, Spring Boot, PostgreSQL, PostGIS, pgRouting, MySQL, Redis, Kafka'),
    ('infra', 'AWS, GCP, Docker, GitHub Actions'),
]


def font(key):
    if key not in FONTS:
        path = sorted(glob.glob(os.path.join(sys.argv[1], '**', FACE[key] + '.*'), recursive=True))[0]
        f = TTFont(path)
        FONTS[key] = (f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm, f['hmtx'])
    return FONTS[key]


def text(s, x, y, size, face='P4', track=-0.012, fill='#000', anchor='start', outline=None):
    """One line of text as an SVG path. Returns (svg, width). A character the face lacks falls back to Pretendard.
    outline=<width> draws the letters as a stroke with no fill."""
    runs = []
    for ch in s:
        gs, cmap, upm, hmtx = font(face)
        if ord(ch) not in cmap:
            gs, cmap, upm, hmtx = font(FALLBACK.get(face, 'P4'))
        name = cmap.get(ord(ch), '.notdef')
        runs.append((gs, name, size / upm, hmtx[name][0] * size / upm + track * size))
    advance = sum(r[3] for r in runs) - track * size
    ox = x - advance if anchor == 'end' else x - advance / 2 if anchor == 'middle' else x
    d, cx = [], 0.0
    for gs, name, scale, adv in runs:
        pen = SVGPathPen(gs, ntos=lambda v: ('%.1f' % v).rstrip('0').rstrip('.'))
        gs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, ox + cx, y)))
        d.append(pen.getCommands())
        cx += adv
    paint = f'fill="none" stroke="{fill}" stroke-width="{outline}" stroke-linejoin="round"' if outline else f'fill="{fill}"'
    return f'<path {paint} d="{"".join(d)}"/>', advance


def svg(h, label, parts):
    body = '\n  '.join(parts)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" '
            f'aria-label="{label}">\n  {body}\n</svg>\n')


def rule(y, c):
    return f'<rect x="0" y="{y}" width="{W}" height="2" fill="{c["ink"]}"/>'


def hero(c):
    H = 420
    balls = [(90, 60, 150), (1120, 90, 170), (240, 440, 190), (600, -50, 100), (960, 410, 150), (1165, 330, 78), (432, 92, 40)]
    parts = [f'<defs><radialGradient id="g" cx="34%" cy="28%" r="78%"><stop offset="0" stop-color="{c["hi"]}"/>'
             f'<stop offset="1" stop-color="{c["lo"]}"/></radialGradient><clipPath id="r"><rect width="{W}" height="{H}" rx="48"/></clipPath></defs>',
             f'<rect width="{W}" height="{H}" rx="48" fill="{c["ground"]}"/>',
             '<g clip-path="url(#r)">' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#g)"/>' for x, y, r in balls) + '</g>']
    # two headline lines: outlined lead-in, filled name, centred as one line each
    for y, lead, name in ((178, "HEY, I'M ", 'KIM SEUNGYOON'), (234, 'I RESEARCH ', 'MEDICAL AI')):
        _, w1 = text(lead, 0, 0, 44, 'U7', 0.005)
        _, w2 = text(name, 0, 0, 44, 'U7', 0.005)
        x0 = (W - w1 - w2) / 2
        parts.append(text(lead, x0, y, 44, 'U7', 0.005, c['acc'], outline=1.6)[0])
        parts.append(text(name, x0 + w1, y, 44, 'U7', 0.005, c['acc'])[0])
    parts.append(text('의료 데이터로 의약품 추천과 시계열 예측을 연구합니다', W / 2, 282, 20, 'P6', fill=c['ink'], anchor='middle')[0])
    parts.append(text('한성대학교 컴퓨터공학부 4학년 · 한양대학교 BigDaS Lab 2027년 3월 석사 입학 예정', W / 2, 312, 16, 'P4', fill=c['muted'], anchor='middle')[0])
    parts.append(text('→ seungyoon-portfolio.vercel.app', W / 2, 364, 17, 'U5', fill=c['ink'], anchor='middle')[0])
    return svg(H, "Hey, I'm Kim Seungyoon. I research medical AI.", parts)


def title(c, word, count=''):
    parts = [text(word, 0, 52, 40, 'U7', 0, c['ink'])[0]]
    if count:
        parts.append(text(count, W, 52, 22, 'S4', fill=c['ink'], anchor='end')[0])
    parts.append(rule(80, c))
    return svg(82, word, parts)


def row(c, name, line, right, result):
    parts = [text(name, 0, 44, 22, 'U5', fill=c['ink'])[0], text(line, 400, 43, 18, 'P4', fill=c['muted'])[0],
             text(right, W, 44, 18, 'U5' if result else 'S4', fill=c['acc'] if result else c['ink'], anchor='end')[0], rule(70, c)]
    return svg(72, f'{name}: {line}, {right}', parts)


def skills(c):
    parts = [text('SKILLS', 0, 52, 40, 'U7', 0, c['ink'])[0], rule(80, c)]
    y = 82
    for label, items in SKILLS:
        parts += [text(label, 0, y + 40, 18, 'U5', fill=c['ink'])[0], text(items, 400, y + 39, 18, 'P4', fill=c['muted'])[0], rule(y + 62, c)]
        y += 64
    return svg(y, 'Skills', parts)


def main():
    os.makedirs(OUT, exist_ok=True)
    for theme, c in THEMES.items():
        files = {'hero': hero(c), 'work-title': title(c, 'WORK', str(len(WORK))), 'skills': skills(c)}
        for wid, name, line, right, result, _ in WORK:
            files['work-' + wid] = row(c, name, line, right, result)
        for stem, body in files.items():
            with open(os.path.join(OUT, f'{stem}-{theme}.svg'), 'w', encoding='utf-8') as f:
                f.write(body)
    print('wrote', len(THEMES) * (3 + len(WORK)), 'files to', OUT)


if __name__ == '__main__':
    main()
