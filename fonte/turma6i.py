"""Ilustrações retro das receitas do 6.º I: pudim de aveia e bolo de brigadeiro.
Uso: python3 turma6i.py <pasta>"""
import importlib.util, sys, random
S = sys.argv[1]
spec = importlib.util.spec_from_file_location("retro", S + "/retro.py")
r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
INK, CHERRY, TEAL = r.INK, r.CHERRY, r.TEAL
CHOC = "#4A2716"; CREAMW = "#FFF6EA"
random.seed(61)

def shadow():
    return f'<ellipse cx="400" cy="414" rx="250" ry="16" fill="{INK}" opacity="0.18"/>'

def plate(cx, cy, rx, ry):
    return (f'<g stroke="{INK}" stroke-width="3.5"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{CREAMW}"/>'
            f'<ellipse cx="{cx}" cy="{cy-3}" rx="{rx*0.8:.0f}" ry="{ry*0.7:.0f}" fill="none" stroke-width="2" opacity="0.45"/></g>')

def lemon(x, y, s=1.0):
    import math
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="3">'
            f'<circle r="30" fill="#F7D34A"/><circle r="23" fill="#FFF0A0" stroke-width="2"/>'
            + "".join(f'<path d="M0 0 L{23*math.cos(i*math.pi/4):.1f} {23*math.sin(i*math.pi/4):.1f}" stroke="#F7D34A" stroke-width="2.5"/>' for i in range(8))
            + '</g>')

def save(name, title, subtitle, scene, accent, size=32):
    svg = r.frame(title, subtitle, scene, accent=accent)
    svg = svg.replace('<text x="0" y="6" text-anchor="middle" font-family="Pacifico" font-size="38"',
                      f'<text x="0" y="0" text-anchor="middle" font-family="Pacifico" font-size="{size}"')
    open(f"{S}/{name}-retro.svg", "w").write(svg)
    r.cairosvg.svg2png(bytestring=svg.encode(), write_to=f"{S}/{name}-retro.png", output_width=1600)

# Pudim de aveia: pudim em coroa, polvilhado com canela e raspa de limão
zest = "".join(f'<path d="M{x:.0f} {y:.0f} q4 -3 8 0" stroke="#E8B820" stroke-width="2.5" fill="none"/>'
               for x, y in [(random.uniform(330, 462), random.uniform(282, 300)) for _ in range(12)])
cin = "".join(f'<circle cx="{random.uniform(320,480):.0f}" cy="{random.uniform(280,304):.0f}" r="1.6" fill="#9E5A2E"/>' for _ in range(40))
pudim = f'''{shadow()}
  {plate(400, 398, 160, 28)}
  <g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <path d="M296 392 L318 300 Q400 280 482 300 L504 392 Q400 412 296 392 Z" fill="#E8C07A"/>
    <path d="M318 300 Q400 320 482 300" fill="none" stroke-width="2.5"/>
    <ellipse cx="400" cy="293" rx="82" ry="16" fill="#F3D9A0"/>
    <ellipse cx="400" cy="293" rx="24" ry="5" fill="#FFF6EA"/>
    <path d="M330 340 Q340 370 336 392 M372 330 Q378 370 376 400 M428 330 Q422 370 424 400 M470 340 Q460 370 464 392" fill="none" stroke="#D9A15A" stroke-width="3"/>
  </g>
  {cin}{zest}
  {lemon(170, 386, 0.95)}
  <g stroke="{INK}" stroke-width="3"><path d="M600 344 Q640 330 680 344 L672 402 Q640 410 608 402 Z" fill="#F3E6C4"/></g>
  {"".join(f'<ellipse cx="{random.uniform(612,668):.0f}" cy="{random.uniform(340,350):.0f}" rx="6" ry="3.5" fill="#F3E6C4" stroke="{INK}" stroke-width="1.4"/>' for _ in range(9))}
'''
save("pudim", "Pudim de aveia", "MEL, LIMÃO E NOZ-MOSCADA", pudim, "#7A9E7E")

# Bolo de brigadeiro: bolo escuro com chocolate ralado e meio abacate
shav = "".join(f'<rect x="{random.uniform(312,486):.0f}" y="{random.uniform(286,318):.0f}" width="5" height="2.5" rx="1" fill="#2A140A" transform="rotate({random.randint(0,170)} 400 300)"/>' for _ in range(0))
shav = "".join(f'<rect x="{x:.0f}" y="{y:.0f}" width="6" height="2.6" rx="1.2" fill="#1E0E06"/>' for x, y in [(random.uniform(312, 484), random.uniform(288, 318)) for _ in range(46)])
brig = f'''{shadow()}
  {plate(400, 398, 150, 26)}
  <g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <path d="M300 320 L300 384 Q400 408 500 384 L500 320 Z" fill="{CHOC}"/>
    <path d="M300 320 Q400 346 500 320 Q500 290 400 288 Q300 290 300 320 Z" fill="#6B3A22"/>
    <path d="M300 322 Q310 344 320 330 Q332 350 346 334 Q360 352 378 336 Q396 354 414 336 Q432 352 450 334 Q466 348 480 330 Q492 342 500 322" fill="#6B3A22"/>
  </g>
  {shav}
  <g transform="translate(626 380) rotate(-12)" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <path d="M0 -50 Q34 -50 40 0 Q44 44 0 46 Q-44 44 -40 0 Q-34 -50 0 -50 Z" fill="#3F6B2A"/>
    <path d="M0 -42 Q28 -42 32 0 Q35 36 0 38 Q-35 36 -32 0 Q-28 -42 0 -42 Z" fill="#CFE08A" stroke-width="2"/>
    <circle cx="0" cy="10" r="15" fill="#8E5530"/>
  </g>
  <g stroke="{INK}" stroke-width="3"><rect x="150" y="360" width="70" height="40" rx="4" fill="#3B1E10"/>
    <path d="M150 372 L220 372 M150 386 L220 386 M174 360 L174 400 M198 360 L198 400" stroke="#5A321D" stroke-width="2"/></g>
'''
save("brigadeiro", "Bolo de brigadeiro", "CACAU, TÂMARAS E ABACATE", brig, "#C95B4A", size=30)
print("ok")
