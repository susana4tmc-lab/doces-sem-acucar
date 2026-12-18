"""Ilustração retro das rodelas de maçã com massa folhada. Uso: python3 rodelas.py <pasta>"""
import importlib.util, sys, random, math
S = sys.argv[1]
spec = importlib.util.spec_from_file_location("retro", S + "/retro.py")
r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
INK, CHERRY = r.INK, r.CHERRY; CREAMW = "#FFF6EA"
random.seed(23)
def ring(x, y, rx=34, ry=14):
    strips = "".join(f'<path d="M{x+rx*math.cos(a):.0f} {y+ry*math.sin(a)-6:.0f} l{8*math.cos(a+1.2):.0f} {10:.0f}" stroke="#B8783E" stroke-width="3"/>' for a in [i*math.pi/4 for i in range(8)])
    return (f'<g stroke="{INK}" stroke-width="3">'
            f'<ellipse cx="{x}" cy="{y+4}" rx="{rx+6}" ry="{ry+5}" fill="#D9A15A"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{rx+6}" ry="{ry+5}" fill="#E8B46E"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{rx-6}" ry="{ry-3}" fill="#F7E3A8" stroke="{CHERRY}" stroke-width="3"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="9" ry="4" fill="{CREAMW}" stroke-width="2.5"/></g>{strips}'
            + "".join(f'<circle cx="{x+random.uniform(-rx,rx):.0f}" cy="{y+random.uniform(-ry,ry):.0f}" r="1.6" fill="#9E5A2E"/>' for _ in range(8)))
def apple(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">'
            f'<path d="M0 -26 Q-34 -40 -40 -4 Q-42 34 -12 38 Q0 32 12 38 Q42 34 40 -4 Q34 -40 0 -26 Z" fill="{CHERRY}"/>'
            f'<path d="M0 -26 Q2 -40 8 -48" fill="none"/><path d="M6 -40 Q24 -54 34 -40 Q20 -32 6 -40 Z" fill="#4FA36A" stroke-width="2.5"/></g>')
scene = f'''<ellipse cx="400" cy="414" rx="250" ry="16" fill="{INK}" opacity="0.18"/>
  <g stroke="{INK}" stroke-width="3.5"><ellipse cx="410" cy="396" rx="160" ry="30" fill="{CREAMW}"/></g>
  {ring(350, 392)}{ring(440, 398)}{ring(395, 368)}{ring(480, 372)}
  {apple(160, 380, 0.9)}{apple(210, 398, 0.7)}
  <g transform="translate(650 396) rotate(-15)" stroke="{INK}" stroke-width="3" stroke-linejoin="round">
    <rect x="-40" y="-6" width="80" height="12" rx="6" fill="#9E5A2E"/><rect x="-36" y="5" width="76" height="12" rx="6" fill="#B8703C"/></g>
'''
svg = r.frame("Rodelas de maçã", "COM MASSA FOLHADA E CANELA", scene, accent="#4A7FA8")
svg = svg.replace('<text x="0" y="6" text-anchor="middle" font-family="Pacifico" font-size="38"', '<text x="0" y="0" text-anchor="middle" font-family="Pacifico" font-size="30"')
open(S + "/rodelas-retro.svg", "w").write(svg)
r.cairosvg.svg2png(bytestring=svg.encode(), write_to=S + "/rodelas-retro.png", output_width=1600)
print("ok")
