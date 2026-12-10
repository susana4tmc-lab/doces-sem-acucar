"""Ilustrações retro das receitas do 6.º D e da prof.ª Elisa Gouveia.
Uso: python3 turma6d.py <pasta> [nome]"""
import importlib.util, sys, random, math
S = sys.argv[1]
ONLY = sys.argv[2] if len(sys.argv) > 2 else None
spec = importlib.util.spec_from_file_location("retro", S + "/retro.py")
r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
INK, MUSTARD, ORANGE, TEAL, CHERRY = r.INK, r.MUSTARD, r.ORANGE, r.TEAL, r.CHERRY
CHOC = "#5A321D"; CREAMW = "#FFF6EA"; CRUMB = "#D9A15A"

def shadow(rx=250):
    return f'<ellipse cx="400" cy="414" rx="{rx}" ry="16" fill="{INK}" opacity="0.18"/>'

def plate(cx, cy, rx, ry):
    return (f'<g stroke="{INK}" stroke-width="3.5"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{CREAMW}"/>'
            f'<ellipse cx="{cx}" cy="{cy-3}" rx="{rx*0.8:.0f}" ry="{ry*0.7:.0f}" fill="none" stroke-width="2" opacity="0.45"/></g>')

def strawberry(x, y, rot=0, s=1.0):
    seeds = "".join(f'<circle cx="{dx}" cy="{dy}" r="1.3" fill="#FFE9A8"/>' for dx, dy in [(-6, -2), (0, -4), (6, -2), (-3, 5), (3, 5), (0, 12)])
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round">'
            f'<path d="M0 22 Q-18 6 -14 -6 Q-10 -12 0 -10 Q10 -12 14 -6 Q18 6 0 22 Z" fill="{CHERRY}"/>{seeds}'
            f'<path d="M-10 -10 L-4 -16 L0 -11 L4 -16 L10 -10 Q0 -6 -10 -10 Z" fill="#4FA36A" stroke-width="2"/></g>')

def apple(x, y, s=1.0, color=None):
    color = color or CHERRY
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">'
            f'<path d="M0 -26 Q-34 -40 -40 -4 Q-42 34 -12 38 Q0 32 12 38 Q42 34 40 -4 Q34 -40 0 -26 Z" fill="{color}"/>'
            f'<path d="M0 -26 Q2 -40 8 -48" fill="none"/>'
            f'<path d="M6 -40 Q24 -54 34 -40 Q20 -32 6 -40 Z" fill="#4FA36A" stroke-width="2.5"/>'
            f'<path d="M-24 -12 Q-28 4 -22 18" stroke="#FFFFFF" stroke-width="5" fill="none" opacity="0.6"/></g>')

def blueberry(x, y, rr=6):
    return f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#4B4F9E" stroke="{INK}" stroke-width="2"/>'

def almond(x, y, a):
    return (f'<g transform="translate({x} {y}) rotate({a})"><path d="M-12 0 Q-4 -9 12 0 Q-4 9 -12 0 Z" fill="#B07040" stroke="{INK}" stroke-width="2.2"/></g>')

def date(x, y, a):
    return f'<g transform="translate({x} {y}) rotate({a})"><ellipse rx="14" ry="7" fill="#6B3A1E" stroke="{INK}" stroke-width="2.5"/></g>'

def carrot(x, y, rot, s=1.0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="3" stroke-linejoin="round">'
            f'<path d="M-6 -6 Q-30 -22 -26 -38 Q-10 -26 -2 -10 Z" fill="#4FA36A"/>'
            f'<path d="M0 -8 Q2 -34 14 -40 Q14 -22 6 -8 Z" fill="#3E8E5A"/>'
            f'<path d="M-16 -4 Q0 -14 16 -4 Q10 40 0 70 Q-10 40 -16 -4 Z" fill="#F08A2E"/>'
            f'<path d="M-9 14 l7 0 M-6 30 l6 0 M-4 46 l5 0" stroke-width="2"/></g>')

def lemon(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="3">'
            f'<circle r="30" fill="#F7D34A"/><circle r="23" fill="#FFF0A0" stroke-width="2"/>'
            + "".join(f'<path d="M0 0 L{23*math.cos(i*math.pi/4):.1f} {23*math.sin(i*math.pi/4):.1f}" stroke="#F7D34A" stroke-width="2.5"/>' for i in range(8))
            + '</g>')

def leaf(x, y, a, s=1.0, color="#3E8E5A"):
    return (f'<g transform="translate({x} {y}) rotate({a}) scale({s})" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round">'
            f'<path d="M0 0 Q20 -22 48 -6 Q22 16 0 0 Z" fill="{color}"/><path d="M4 -1 Q24 -6 44 -6" fill="none" stroke-width="1.5"/></g>')

def cinnamon(x, y, a):
    return (f'<g transform="translate({x} {y}) rotate({a})" stroke="{INK}" stroke-width="3" stroke-linejoin="round">'
            f'<rect x="-40" y="-6" width="80" height="12" rx="6" fill="#9E5A2E"/><rect x="-36" y="5" width="76" height="12" rx="6" fill="#B8703C"/></g>')

def save(name, title, subtitle, scene, accent, size=32):
    if ONLY and ONLY != name:
        return
    svg = r.frame(title, subtitle, scene, accent=accent)
    svg = svg.replace('<text x="0" y="6" text-anchor="middle" font-family="Pacifico" font-size="38"',
                      f'<text x="0" y="0" text-anchor="middle" font-family="Pacifico" font-size="{size}"')
    open(f"{S}/{name}-retro.svg", "w").write(svg)
    r.cairosvg.svg2png(bytestring=svg.encode(), write_to=f"{S}/{name}-retro.png", output_width=1600)

random.seed(21)

# 1. Bolo de chocolate com banana (Gustavo)
s1 = f'''{shadow()}
  {plate(400, 398, 150, 26)}
  <g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <path d="M300 330 L300 386 Q400 410 500 386 L500 330 Z" fill="{CHOC}"/>
    <path d="M300 330 Q400 356 500 330 Q500 304 400 302 Q300 304 300 330 Z" fill="#B58A6A"/>
    <path d="M300 332 Q306 350 314 340 Q322 356 332 344 Q342 360 356 346 Q372 362 388 348 Q404 362 420 348 Q436 360 450 346 Q464 358 476 342 Q488 352 500 332" fill="#B58A6A"/>
  </g>
  {"".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#FFF1B8" stroke="{INK}" stroke-width="2"/>' for x,y in [(370,318),(400,322),(430,318),(400,310)])}
  {r.banana(130, 300, -5, 0.9)}{r.banana(150, 318, 8, 0.85)}
  <g stroke="{INK}" stroke-width="3"><path d="M600 340 L650 340 L646 404 L604 404 Z" fill="{CREAMW}"/><rect x="596" y="332" width="58" height="10" rx="3" fill="{TEAL}"/></g>
  <text x="625" y="380" text-anchor="middle" font-family="Fredoka SemiBold" font-size="11" fill="{INK}">SKYR</text>
'''
save("chocolate6d", "Bolo de chocolate", "COM BANANA · SEM AÇÚCAR", s1, "#8E3B46")

# 2. Docinhos de abacaxi e maçã (Maria Lobo)
def docinho(x, y):
    dots = "".join(f'<circle cx="{x+random.uniform(-10,10):.0f}" cy="{y-12+random.uniform(-9,6):.0f}" r="1.6" fill="#E8D9B8"/>' for _ in range(7))
    return (f'<g stroke="{INK}" stroke-width="2.5"><path d="M{x-17} {y-4} L{x-13} {y+10} L{x+13} {y+10} L{x+17} {y-4} Z" fill="{CHERRY}"/>'
            f'<circle cx="{x}" cy="{y-12}" r="15" fill="#FFFDF5"/></g>{dots}')
pine = f'''<g transform="translate(170 352)" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <path d="M-18 -52 L-30 -92 L-8 -66 L0 -104 L8 -66 L30 -92 L18 -52 Z" fill="#4FA36A"/>
    <clipPath id="pc"><ellipse cx="0" cy="0" rx="42" ry="58"/></clipPath>
    <ellipse cx="0" cy="0" rx="42" ry="58" fill="#E8A53A"/>
    <g clip-path="url(#pc)" stroke="#B8741E" stroke-width="2" fill="none">{"".join(f'<path d="M-60 {-70+i*22} L60 {-10+i*22}"/><path d="M60 {-70+i*22} L-60 {-10+i*22}"/>' for i in range(0,6))}</g>
    <ellipse cx="0" cy="0" rx="42" ry="58" fill="none"/>
  </g>'''
s2 = f'''{shadow()}
  {pine}
  {plate(430, 396, 150, 28)}
  {docinho(370, 392)}{docinho(410, 398)}{docinho(450, 392)}{docinho(490, 386)}{docinho(390, 372)}{docinho(430, 370)}{docinho(470, 366)}
  {apple(640, 380, 0.85, "#9BC24A")}
'''
save("docinhos", "Docinhos de abacaxi", "ABACAXI, MAÇÃ E COCO", s2, "#2E8B57", size=30)

# 3. Mousse de iogurte e fruta (Íris)
def glass(x, y, layers):
    out = [f'<g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">']
    out.append(f'<path d="M{x-40} {y-100} L{x+40} {y-100} L{x+32} {y} Q{x} {y+10} {x-32} {y} Z" fill="#FFFFFF" opacity="0.5"/>')
    yy = y
    for h, col in layers:
        out.append(f'<path d="M{x-32+ (y-yy)*0.08:.1f} {yy} L{x-32+(y-yy+h)*0.08:.1f} {yy-h} L{x+32-(y-yy+h)*0.08:.1f} {yy-h} L{x+32-(y-yy)*0.08:.1f} {yy} Z" fill="{col}" stroke-width="2"/>')
        yy -= h
    out.append(f'<path d="M{x-40} {y-100} L{x+40} {y-100} L{x+32} {y} Q{x} {y+10} {x-32} {y} Z" fill="none"/></g>')
    return "".join(out)
s3 = f'''{shadow()}
  {glass(340, 404, [(28, "#F7A3A0"), (30, "#FFF8EC"), (26, "#F7A3A0")])}
  {strawberry(340, 302, -10, 1.0)}
  {glass(460, 404, [(28, "#F7A3A0"), (30, "#FFF8EC"), (26, "#F7A3A0")])}
  {strawberry(462, 302, 15, 1.0)}
  {strawberry(560, 394, 20)}{strawberry(590, 404, -15, 0.9)}
  {r.banana(140, 326, -8, 0.85)}
'''
save("mousseiogurte", "Mousse de iogurte", "BANANA E MORANGOS · SEM AÇÚCAR", s3, "#E07A9A", size=32)

# 4. Granola (Artur)
cl = "".join(f'<ellipse cx="{random.uniform(345,455):.0f}" cy="{random.uniform(270,385):.0f}" rx="{random.uniform(6,10):.0f}" ry="{random.uniform(4,7):.0f}" fill="{random.choice(["#D9A15A","#C98B52","#E8C07A","#8BAA4A","#B07040"])}" stroke="{INK}" stroke-width="1.5"/>' for _ in range(70))
s4 = f'''{shadow()}
  <defs><clipPath id="jar"><rect x="340" y="262" width="120" height="132" rx="18"/></clipPath></defs>
  <g stroke="{INK}" stroke-width="3.5"><rect x="340" y="262" width="120" height="132" rx="18" fill="#FFF8EC"/></g>
  <g clip-path="url(#jar)">{cl}</g>
  <g stroke="{INK}" stroke-width="3.5"><rect x="340" y="262" width="120" height="132" rx="18" fill="none"/>
    <rect x="348" y="240" width="104" height="26" rx="6" fill="{CHERRY}"/></g>
  <path d="M356 280 Q352 330 358 372" stroke="#FFFFFF" stroke-width="6" fill="none" opacity="0.7"/>
  <g stroke="{INK}" stroke-width="3.5"><path d="M540 360 Q600 420 660 360 Z" fill="{CREAMW}"/></g>
  {"".join(f'<ellipse cx="{random.uniform(556,644):.0f}" cy="{random.uniform(350,362):.0f}" rx="7" ry="4" fill="{random.choice(["#D9A15A","#C98B52","#8BAA4A"])}" stroke="{INK}" stroke-width="1.5"/>' for _ in range(14))}
  {"".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3" transform="rotate({a} {x} {y})" fill="#E8E0C8" stroke="{INK}" stroke-width="1.5"/>' for x,y,a in [(200,400,20),(214,408,-30),(230,398,60),(246,410,10),(190,412,-50)])}
  {"".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="4" transform="rotate({a} {x} {y})" fill="#7FA34A" stroke="{INK}" stroke-width="1.5"/>' for x,y,a in [(260,396,30),(274,406,-20),(284,394,70)])}
'''
save("granola", "Granola", "SEMENTES, AVEIA E CANELA", s4, "#6B8E23", size=36)

# 5. Crumble de maçã (Lara)
crumbs = "".join(f'<circle cx="{random.uniform(300,500):.0f}" cy="{random.uniform(318,340):.0f}" r="{random.uniform(5,9):.0f}" fill="{random.choice([CRUMB,"#E8C07A","#C98B52"])}" stroke="{INK}" stroke-width="1.8"/>' for _ in range(55))
s5 = f'''{shadow()}
  <g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <path d="M280 324 L520 324 L508 396 Q400 408 292 396 Z" fill="#E8EEF5"/>
    <path d="M296 330 L504 330 L500 344 L300 344 Z" fill="#F3D9A0"/>
    <rect x="266" y="318" width="22" height="14" rx="6" fill="#E8EEF5"/><rect x="512" y="318" width="22" height="14" rx="6" fill="#E8EEF5"/>
  </g>
  {crumbs}
  {apple(160, 380, 0.9)}{apple(630, 380, 0.85, "#9BC24A")}
  {cinnamon(690, 404, -15)}
'''
save("crumble", "Crumble de maçã", "AVEIA, MEL E CANELA", s5, "#A0522D", size=32)

# 6. Bolo de banana e amêndoa (Gabriela)
s6 = f'''{shadow()}
  <g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <path d="M290 332 L510 332 L510 398 L290 398 Z" fill="#C98B52"/>
    <path d="M290 332 Q300 300 400 298 Q500 300 510 332 Z" fill="#A86A36"/>
    <path d="M510 332 L540 320 L540 386 L510 398 Z" fill="#E8C07A"/>
    <path d="M290 332 L320 320 Q400 290 540 320" fill="none"/>
  </g>
  {"".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="7" fill="#FFF1B8" stroke="{INK}" stroke-width="2"/>' for x,y in [(340,318),(380,310),(420,308),(460,312)])}
  {almond(600, 404, 20)}{almond(622, 396, -30)}{almond(640, 408, 60)}{almond(580, 392, -10)}
  {r.banana(120, 310, -4, 0.85)}
'''
save("bananaamendoa", "Bolo de banana", "E AMÊNDOA · SEM GLÚTEN", s6, "#3A7CA5")

# 7. Tarte de maçã (Eduardo)
slices = ""
for ring, rx, ry, n in [(1, 120, 32, 16), (2, 78, 20, 11)]:
    for i in range(n):
        a = i * 2 * math.pi / n
        x = 400 + rx * math.cos(a); y = 362 + ry * math.sin(a)
        slices += (f'<g transform="translate({x:.0f} {y:.0f}) rotate({math.degrees(a)+90:.0f})"><path d="M-14 4 Q0 -10 14 4 Z" fill="#F7E3A8" stroke="{INK}" stroke-width="1.8"/>'
                   f'<path d="M-14 4 Q0 -10 14 4" fill="none" stroke="#C0392B" stroke-width="2.5"/></g>')
s7 = f'''{shadow()}
  <g stroke="{INK}" stroke-width="3.5">
    <ellipse cx="400" cy="372" rx="172" ry="48" fill="#C98B52"/>
    <ellipse cx="400" cy="364" rx="166" ry="44" fill="#E8B46E"/>
    <ellipse cx="400" cy="362" rx="146" ry="36" fill="#F3D9A0" stroke-width="2.5"/>
  </g>
  {slices}
  <circle cx="400" cy="362" r="10" fill="#F7E3A8" stroke="{INK}" stroke-width="2"/>
  {apple(140, 384, 0.8)}{cinnamon(660, 400, 20)}
'''
save("tartemaca", "Tarte de maçã", "MAÇÃ E CANELA · SEM AÇÚCAR", s7, "#B5473A")

# 8. Bolo de espinafres (Ana Galhardas)
s8 = f'''{shadow()}
  {plate(400, 398, 150, 26)}
  <g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <path d="M300 326 L300 384 Q400 408 500 384 L500 326 Z" fill="#C98B52"/>
    <path d="M300 326 Q400 352 500 326 Q500 300 400 298 Q300 300 300 326 Z" fill="#B07A44"/>
    <ellipse cx="400" cy="320" rx="30" ry="8" fill="{CREAMW}"/>
    <path d="M436 340 L476 330 L476 388 L436 398 Z" fill="#7DB34A"/>
  </g>
  <g fill="#5E9A32">{"".join(f'<circle cx="{random.uniform(440,472):.0f}" cy="{random.uniform(345,388):.0f}" r="2"/>' for _ in range(10))}</g>
  {leaf(160, 390, -20, 1.2)}{leaf(180, 400, 15, 1.1, "#4FA36A")}{leaf(130, 380, -60, 1.0)}
  {lemon(640, 384, 0.9)}
'''
save("espinafres", "Bolo de espinafres", "MEL E LIMÃO · VERDE E FOFO", s8, "#5B6ABF", size=30)

# 9. Cheesecake de limão (Miguel)
def cup(x, y):
    return (f'<g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">'
            f'<path d="M{x-38} {y-96} L{x+38} {y-96} L{x+34} {y} L{x-34} {y} Z" fill="#FFFFFF" opacity="0.5"/>'
            f'<path d="M{x-35} {y-24} L{x+35} {y-24} L{x+34} {y} L{x-34} {y} Z" fill="#C98B52" stroke-width="2"/>'
            f'<path d="M{x-37} {y-80} L{x+37} {y-80} L{x+35} {y-24} L{x-35} {y-24} Z" fill="#FFF3C4" stroke-width="2"/>'
            f'<path d="M{x-38} {y-96} L{x+38} {y-96} L{x+34} {y} L{x-34} {y} Z" fill="none"/></g>'
            f'{blueberry(x-12, y-86)}{blueberry(x+4, y-90)}{blueberry(x+16, y-84)}{leaf(x-4, y-92, -40, 0.5, "#4FA36A")}')
s9 = f'''{shadow()}
  {cup(340, 404)}{cup(460, 404)}
  {lemon(610, 388, 0.95)}
  {blueberry(170, 404)}{blueberry(186, 396)}{blueberry(200, 408)}{blueberry(216, 400)}
'''
save("cheesecake", "Cheesecake de limão", "EM COPOS · SEM FORNO", s9, "#2A9D8F", size=30)

# 10. Panquecas de morango (Madalena)
stack = "".join(f'<g stroke="{INK}" stroke-width="3"><ellipse cx="400" cy="{384-i*16}" rx="96" ry="22" fill="#D9A15A"/><ellipse cx="400" cy="{380-i*16}" rx="96" ry="22" fill="#F2B8A8"/></g>' for i in range(5))
s10 = f'''{shadow()}
  {plate(400, 398, 150, 26)}
  {stack}
  {strawberry(380, 300, -15)}{strawberry(414, 304, 20)}{strawberry(398, 292, 0, 0.9)}
  {strawberry(600, 396, 15)}{strawberry(630, 404, -10, 0.9)}
  <g stroke="{INK}" stroke-width="3.5"><path d="M150 360 Q200 420 250 360 Z" fill="{CREAMW}"/></g>
  {"".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="4" fill="#E8D7A8" stroke="{INK}" stroke-width="1.5"/>' for x,y in [(180,358),(200,354),(220,358),(194,364),(212,364)])}
'''
save("panquecasmorango", "Panquecas de morango", "MORANGO E AVEIA", s10, "#4A6FA5", size=28)

# 11. Bolo de cenoura, maçã e aveia (Elisa)
oats = "".join(f'<ellipse cx="{random.uniform(310,490):.0f}" cy="{random.uniform(306,330):.0f}" rx="6" ry="3.5" transform="rotate({random.randint(0,180)} 400 318)" fill="#F3E6C4" stroke="{INK}" stroke-width="1.4"/>' for _ in range(0))
oats = "".join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="6" ry="3.5" fill="#F3E6C4" stroke="{INK}" stroke-width="1.4"/>' for x, y in [(random.uniform(320,480), random.uniform(308,334)) for _ in range(22)])
s11 = f'''{shadow()}
  {plate(400, 398, 150, 26)}
  <g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <path d="M300 328 L300 384 Q400 408 500 384 L500 328 Z" fill="#E8913F"/>
    <path d="M300 328 Q400 354 500 328 Q500 302 400 300 Q300 302 300 328 Z" fill="#D9853A"/>
  </g>
  {oats}
  <g fill="#C9622A" opacity="0.7">{"".join(f'<rect x="{random.uniform(310,490):.0f}" y="{random.uniform(345,392):.0f}" width="5" height="2.5" rx="1"/>' for _ in range(22))}</g>
  {carrot(170, 330, -60)}{carrot(150, 350, -75, 0.9)}
  {apple(630, 378, 0.9, "#9BC24A")}
'''
save("cenouramaca", "Bolo de cenoura", "MAÇÃ E AVEIA", s11, "#8E6C8A")
print("ok")
