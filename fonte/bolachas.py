"""Ilustração retro das bolachas de amêndoa. Uso: python3 bolachas.py <pasta>"""
import importlib.util, sys, random
S = sys.argv[1]
spec = importlib.util.spec_from_file_location("retro", S + "/retro.py")
r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
INK, CHERRY = r.INK, r.CHERRY
random.seed(4)

def cookie(x, y, rx=34, ry=14, rot=0):
    crumbs = "".join(f'<circle cx="{random.uniform(-rx*0.6, rx*0.6):.0f}" cy="{random.uniform(-ry*0.5, ry*0.4):.0f}" r="1.8" fill="#B8783E"/>' for _ in range(6))
    return (f'<g transform="translate({x} {y}) rotate({rot})" stroke="{INK}" stroke-width="3">'
            f'<ellipse cx="0" cy="5" rx="{rx}" ry="{ry}" fill="#C98B52"/>'
            f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" fill="#E8B878"/>'
            f'<g stroke="none">{crumbs}</g></g>')

def almond(x, y, a):
    return (f'<g transform="translate({x} {y}) rotate({a})"><path d="M-12 0 Q-4 -9 12 0 Q-4 9 -12 0 Z" fill="#B07040" stroke="{INK}" stroke-width="2.2"/>'
            f'<path d="M-6 0 Q2 -2 8 0" stroke="#8A5430" stroke-width="1.5" fill="none"/></g>')

def date(x, y, a):
    return (f'<g transform="translate({x} {y}) rotate({a})"><ellipse rx="14" ry="7" fill="#6B3A1E" stroke="{INK}" stroke-width="2.5"/>'
            f'<path d="M-8 -2 q8 -3 16 0" stroke="#8E5530" stroke-width="2" fill="none"/></g>')

scene = f'''
  <ellipse cx="400" cy="414" rx="250" ry="16" fill="{INK}" opacity="0.18"/>
  <g stroke="{INK}" stroke-width="3.5">
    <ellipse cx="400" cy="392" rx="150" ry="34" fill="#FFF6EA"/>
    <ellipse cx="400" cy="388" rx="120" ry="24" fill="none" stroke-width="2" opacity="0.5"/>
  </g>
  {cookie(340, 384)}{cookie(420, 392)}{cookie(470, 376)}{cookie(380, 364)}{cookie(440, 352, rot=-6)}
  <!-- saco de farinha de amêndoa -->
  <g transform="translate(180 360)" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <path d="M-44 -50 L44 -50 L50 48 L-50 48 Z" fill="#F3E2C0"/>
    <path d="M-44 -50 Q-30 -62 -18 -50 Q-4 -62 8 -50 Q22 -62 34 -50 Q40 -56 44 -50" fill="#E8D2A6" stroke-width="2.5"/>
    <rect x="-34" y="-20" width="68" height="40" rx="8" fill="#FFF6EA" stroke-width="2.5"/>
  </g>
  <text x="180" y="357" text-anchor="middle" font-family="Fredoka SemiBold" font-size="10" fill="{INK}">FARINHA DE</text>
  <text x="180" y="372" text-anchor="middle" font-family="Fredoka SemiBold" font-size="12" fill="{CHERRY}">AMÊNDOA</text>
  {almond(246, 412, 20)}{almond(266, 404, -15)}{almond(232, 400, 70)}
  {date(600, 404, 15)}{date(628, 394, -25)}{date(616, 418, 5)}
  {almond(660, 412, 30)}
'''
svg = r.frame("Bolachas de amêndoa", "SÓ 3 INGREDIENTES · SEM AÇÚCAR", scene, accent="#2C4A7A")
svg = svg.replace('<text x="0" y="6" text-anchor="middle" font-family="Pacifico" font-size="38"', '<text x="0" y="0" text-anchor="middle" font-family="Pacifico" font-size="28"')
open(S + "/bolachas-retro.svg", "w").write(svg)
r.cairosvg.svg2png(bytestring=svg.encode(), write_to=S + "/bolachas-retro.png", output_width=1600)
print("ok")
