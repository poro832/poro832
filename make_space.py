"""프로필 맨 위의 우주 그림(space.svg)을 만든다. 행성 하나가 프로젝트 하나다."""
import pathlib
import random
import xml.dom.minidom

W, H, CX, CY = 900, 440, 450, 220
# 이름, 궤도 가로·세로 반지름, 행성 크기, 밝은색, 어두운색, 한 바퀴(초), 시작 위치(0~1)
PLANETS = [
    ("늘봄", 105, 44, 15, "#bfe6ff", "#0F66FF", 26, 0.10),
    ("LittleBoss", 180, 76, 13, "#d9fbff", "#22a6b8", 38, 0.62),
    ("StudyReel", 255, 108, 12, "#ffd9a8", "#e8590c", 52, 0.33),
    ("FlowTimer", 330, 140, 10, "#d3f9d8", "#2b8a3e", 68, 0.86),
    ("YourConnect", 405, 172, 11, "#eebefa", "#7048e8", 86, 0.50),
]

rnd = random.Random(832)
out = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
    "<style>.t{animation:tw 3s ease-in-out infinite}@keyframes tw{50%{opacity:.15}}"
    "@media (prefers-reduced-motion:reduce){.t{animation:none}}"
    "text{font:700 14px 'Segoe UI','Noto Sans KR',sans-serif;fill:#e7ecff;text-anchor:middle}</style><defs>",
    '<radialGradient id="bg" cx="50%" cy="50%" r="75%"><stop offset="0" stop-color="#1b1f4b"/><stop offset="1" stop-color="#05060f"/></radialGradient>',
    '<radialGradient id="neb1"><stop offset="0" stop-color="#7048e8" stop-opacity=".45"/><stop offset="1" stop-color="#7048e8" stop-opacity="0"/></radialGradient>',
    '<radialGradient id="neb2"><stop offset="0" stop-color="#0F66FF" stop-opacity=".4"/><stop offset="1" stop-color="#0F66FF" stop-opacity="0"/></radialGradient>',
    '<radialGradient id="sun"><stop offset="0" stop-color="#fffdf0"/><stop offset=".5" stop-color="#ffd43b"/><stop offset="1" stop-color="#ff922b"/></radialGradient>',
    '<radialGradient id="glow"><stop offset="0" stop-color="#ffd43b" stop-opacity=".7"/><stop offset="1" stop-color="#ffd43b" stop-opacity="0"/></radialGradient>',
    '<linearGradient id="tail" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>',
]
for i, p in enumerate(PLANETS):
    out.append(f'<radialGradient id="p{i}" cx="35%" cy="35%" r="70%"><stop offset="0" stop-color="{p[4]}"/><stop offset="1" stop-color="{p[5]}"/></radialGradient>')
out.append(f'</defs><rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>')
out.append('<ellipse cx="190" cy="120" rx="260" ry="150" fill="url(#neb1)"/><ellipse cx="720" cy="330" rx="280" ry="160" fill="url(#neb2)"/>')

for _ in range(170):
    x, y, r = rnd.uniform(8, W - 8), rnd.uniform(8, H - 8), rnd.choice([0.6, 0.6, 0.9, 1.2, 1.7])
    out.append(f'<circle class="t" cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" style="animation-delay:-{rnd.uniform(0, 3):.1f}s"/>')

for delay, x, y in ((1, 40, 30), (6, 560, 20)):  # 별똥별
    out.append(
        f'<g opacity="0"><rect x="-90" y="-1" width="90" height="2" fill="url(#tail)" transform="rotate(22)"/>'
        f'<animateTransform attributeName="transform" type="translate" values="{x} {y};{x + 300} {y + 120};{x + 300} {y + 120}" keyTimes="0;0.14;1" dur="9s" begin="{delay}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;0.05;0.14;1" dur="9s" begin="{delay}s" repeatCount="indefinite"/></g>'
    )

for _, rx, ry, *_ in PLANETS:
    out.append(f'<ellipse cx="{CX}" cy="{CY}" rx="{rx}" ry="{ry}" fill="none" stroke="#aab8ff" stroke-opacity=".22" stroke-dasharray="3 6"/>')

out.append(
    f'<circle cx="{CX}" cy="{CY}" r="62" fill="url(#glow)"><animate attributeName="r" values="56;70;56" dur="5s" repeatCount="indefinite"/></circle>'
    f'<circle cx="{CX}" cy="{CY}" r="27" fill="url(#sun)"/>'
)

for i, (name, rx, ry, r, _, dark, dur, phase) in enumerate(PLANETS):
    orbit = f"M{CX + rx},{CY} a{rx},{ry} 0 1,1 {-2 * rx},0 a{rx},{ry} 0 1,1 {2 * rx},0"
    ring = f'<ellipse rx="{r * 1.9:.0f}" ry="{r * 0.55:.0f}" fill="none" stroke="#ffe8cc" stroke-opacity=".8" stroke-width="2" transform="rotate(-18)"/>' if i == 2 else ""
    out.append(
        f'<g><circle r="{r + 5}" fill="{dark}" opacity=".25"/><circle r="{r}" fill="url(#p{i})"/>{ring}'
        f'<text y="{r + 17}">{name}</text>'
        f'<animateMotion dur="{dur}s" begin="-{dur * phase:.1f}s" repeatCount="indefinite" path="{orbit}"/></g>'
    )

out.append("</svg>")
svg = "".join(out)
xml.dom.minidom.parseString(svg.encode("utf-8"))  # 깨진 SVG면 여기서 멈춘다
pathlib.Path(__file__).with_name("space.svg").write_text(svg, encoding="utf-8")
print(len(svg), "bytes")
