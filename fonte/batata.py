"""Ilustração retro dos muffins de batata-doce. Uso: python3 batata.py <pasta>"""
import importlib.util, sys, random
S = sys.argv[1]
spec = importlib.util.spec_from_file_location("retro", S + "/retro.py")
r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
INK = r.INK; CREAMW = "#FFF6EA"
random.seed(17)
def muffin(x, y, s=1.0):
    nuts = "".join(f'<ellipse cx="{x+random.uniform(-18,18)*s:.0f}" cy="{y-46*s+random.uniform(-6,6)*s:.0f}" rx="{5*s:.1f}" ry="{3.5*s:.1f}" fill="#B07040" stroke="{INK}" stroke-width="1.5"/>' for _ in range(4))
    return (f'<g stroke="{INK}" stroke-width="3" stroke-linejoin="round">'
            f'<path d="M{x-30*s} {y-30*s} L{x-22*s} {y} L{x+22*s} {y} L{x+30*s} {y-30*s} Z" fill="#E8EEF5"/>'
            + "".join(f'<path d="M{x+(i-2)*12*s} {y-30*s} L{x+(i-2)*9*s} {y}" stroke-width="1.5"/>' for i in range(5))
            + f'<path d="M{x-34*s} {y-30*s} Q{x-36*s} {y-62*s} {x} {y-64*s} Q{x+36*s} {y-62*s} {x+34*s} {y-30*s} Z" fill="#E0873A"/></g>{nuts}')
def sweetpotato(x, y, rot):
    return (f'<g transform="translate({x} {y}) rotate({rot})" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">'
            f'<path d="M-60 4 Q-50 -26 0 -24 Q52 -22 62 2 Q50 26 0 24 Q-50 28 -60 4 Z" fill="#B5543A"/>'
            f'<path d="M-30 -8 q6 -2 10 2 M10 6 q6 -2 10 2" stroke="#7A3424" stroke-width="2" fill="none"/></g>'
            f'<g transform="translate({x+70} {y+14})" stroke="{INK}" stroke-width="3"><ellipse rx="26" ry="16" fill="#B5543A"/><ellipse rx="20" ry="11" fill="#F2A24A" stroke-width="2"/></g>')
scene = f'''<ellipse cx="400" cy="414" rx="250" ry="16" fill="{INK}" opacity="0.18"/>
  <g stroke="{INK}" stroke-width="3.5"><ellipse cx="410" cy="402" rx="150" ry="22" fill="{CREAMW}"/></g>
  {muffin(350, 398)}{muffin(420, 404)}{muffin(488, 396)}{muffin(384, 360, 0.95)}{muffin(452, 358, 0.95)}
  {sweetpotato(150, 380, -10)}
  <g transform="translate(640 396) rotate(-15)" stroke="{INK}" stroke-width="3" stroke-linejoin="round">
    <rect x="-40" y="-6" width="80" height="12" rx="6" fill="#9E5A2E"/><rect x="-36" y="5" width="76" height="12" rx="6" fill="#B8703C"/></g>
'''
svg = r.frame("Muffins de batata-doce", "AVEIA, CANELA E FRUTOS SECOS", scene, accent="#5E8C4A")
svg = svg.replace('<text x="0" y="6" text-anchor="middle" font-family="Pacifico" font-size="38"', '<text x="0" y="0" text-anchor="middle" font-family="Pacifico" font-size="26"')
open(S + "/batata-retro.svg", "w").write(svg)
r.cairosvg.svg2png(bytestring=svg.encode(), write_to=S + "/batata-retro.png", output_width=1600)
print("ok")
