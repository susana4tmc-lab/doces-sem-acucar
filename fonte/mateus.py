"""Ilustração retro das panquecas de aveia com chocolate. Uso: python3 mateus.py <pasta>"""
import importlib.util, sys, random
S = sys.argv[1]
spec = importlib.util.spec_from_file_location("retro", S + "/retro.py")
r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
INK = r.INK; CREAMW = "#FFF6EA"
random.seed(13)
stack = "".join(f'<g stroke="{INK}" stroke-width="3"><ellipse cx="400" cy="{384-i*16}" rx="96" ry="22" fill="#4A2716"/><ellipse cx="400" cy="{380-i*16}" rx="96" ry="22" fill="#7A4A2C"/></g>' for i in range(5))
cin = "".join(f'<circle cx="{random.uniform(330,470):.0f}" cy="{random.uniform(306,326):.0f}" r="1.8" fill="#C98B52"/>' for _ in range(30))
scene = f'''<ellipse cx="400" cy="414" rx="250" ry="16" fill="{INK}" opacity="0.18"/>
  <g stroke="{INK}" stroke-width="3.5"><ellipse cx="400" cy="398" rx="150" ry="26" fill="{CREAMW}"/></g>
  {stack}{cin}
  <path d="M372 312 Q400 300 428 314 Q440 330 430 346" fill="none" stroke="#F2B53A" stroke-width="6" stroke-linecap="round"/>
  {r.banana(140, 316, -6, 0.85)}
  <g transform="translate(640 396) rotate(-15)" stroke="{INK}" stroke-width="3" stroke-linejoin="round">
    <rect x="-40" y="-6" width="80" height="12" rx="6" fill="#9E5A2E"/><rect x="-36" y="5" width="76" height="12" rx="6" fill="#B8703C"/></g>
  <g stroke="{INK}" stroke-width="3"><path d="M590 352 Q600 330 620 332 L660 332 Q680 330 690 352 Z" fill="#F2B53A"/>
    <rect x="606" y="316" width="68" height="18" rx="6" fill="#E8C07A"/></g>
  <text x="640" y="348" text-anchor="middle" font-family="Fredoka SemiBold" font-size="10" fill="{INK}">MEL</text>
'''
svg = r.frame("Panquecas de chocolate", "BANANA, AVEIA E CANELA", scene, accent="#3E7A8C")
svg = svg.replace('<text x="0" y="6" text-anchor="middle" font-family="Pacifico" font-size="38"', '<text x="0" y="0" text-anchor="middle" font-family="Pacifico" font-size="26"')
open(S + "/mateus-retro.svg", "w").write(svg)
r.cairosvg.svg2png(bytestring=svg.encode(), write_to=S + "/mateus-retro.png", output_width=1600)
print("ok")
