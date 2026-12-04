"""Ilustrações retro das receitas da turma do 6.º E: pizza, minipizza, bolo de cenoura, bolo de caneca.
Uso: python3 turma6e.py <pasta>"""
import importlib.util, sys, random, math
S = sys.argv[1]
spec = importlib.util.spec_from_file_location("retro", S + "/retro.py")
r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
INK, MUSTARD, ORANGE, TEAL, CHERRY = r.INK, r.MUSTARD, r.ORANGE, r.TEAL, r.CHERRY
CHOC = "#5A321D"
CRUST = "#E6B46E"


def strawberry_slice(x, y, rot=0, s=1.0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="2">'
            f'<path d="M0 12 Q-13 2 -11 -6 Q-8 -13 0 -9 Q8 -13 11 -6 Q13 2 0 12 Z" fill="{CHERRY}"/>'
            f'<path d="M0 7 Q-6 1 -5 -4 Q0 -6 5 -4 Q6 1 0 7 Z" fill="#F7A3A0" stroke="none"/></g>')


def strawberry(x, y, rot=0, s=1.0):
    seeds = "".join(f'<circle cx="{dx}" cy="{dy}" r="1.3" fill="#FFE9A8"/>' for dx, dy in
                    [(-6, -2), (0, -4), (6, -2), (-3, 5), (3, 5), (0, 12)])
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round">'
            f'<path d="M0 22 Q-18 6 -14 -6 Q-10 -12 0 -10 Q10 -12 14 -6 Q18 6 0 22 Z" fill="{CHERRY}"/>{seeds}'
            f'<path d="M-10 -10 L-4 -16 L0 -11 L4 -16 L10 -10 Q0 -6 -10 -10 Z" fill="#4FA36A" stroke-width="2"/></g>')


def date(x, y, a):
    return (f'<g transform="translate({x} {y}) rotate({a})"><ellipse rx="14" ry="7" fill="#6B3A1E" stroke="{INK}" stroke-width="2.5"/>'
            f'<path d="M-8 -2 q8 -3 16 0" stroke="#8E5530" stroke-width="2" fill="none"/></g>')


def banana_round(x, y, rr=9):
    return (f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#FFF1B8" stroke="{INK}" stroke-width="2"/>'
            f'<circle cx="{x}" cy="{y}" r="{rr*0.35:.1f}" fill="none" stroke="#D9B85A" stroke-width="1.5"/>')


def blueberry(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="6" fill="#4B4F9E" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M{x-2} {y-3} l2 2 l2 -2" stroke="#C9CCF2" stroke-width="1.5" fill="none"/>')


def carrot(x, y, rot, s=1.0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="3" stroke-linejoin="round">'
            f'<path d="M-6 -6 Q-30 -22 -26 -38 Q-10 -26 -2 -10 Z" fill="#4FA36A"/>'
            f'<path d="M0 -8 Q2 -34 14 -40 Q14 -22 6 -8 Z" fill="#3E8E5A"/>'
            f'<path d="M-16 -4 Q0 -14 16 -4 Q10 40 0 70 Q-10 40 -16 -4 Z" fill="#F08A2E"/>'
            f'<path d="M-9 14 l7 0 M-6 30 l6 0 M-4 46 l5 0" stroke-width="2"/></g>')


def yogurt(x, y):
    return f'''<g transform="translate({x} {y})" stroke="{INK}" stroke-width="3" stroke-linejoin="round">
    <path d="M-26 -34 L26 -34 L20 24 L-20 24 Z" fill="#FFF6EA"/>
    <rect x="-29" y="-42" width="58" height="10" rx="3" fill="{TEAL}"/>
    <path d="M-23 -8 L23 -8" stroke="{TEAL}" stroke-width="4"/></g>
  <text x="{x}" y="{y+12}" text-anchor="middle" font-family="Fredoka SemiBold" font-size="9" fill="{INK}">IOGURTE</text>'''


def save(name, title, subtitle, scene, accent, size=32):
    svg = r.frame(title, subtitle, scene, accent=accent)
    svg = svg.replace('<text x="0" y="6" text-anchor="middle" font-family="Pacifico" font-size="38"',
                      f'<text x="0" y="0" text-anchor="middle" font-family="Pacifico" font-size="{size}"')
    open(f"{S}/{name}-retro.svg", "w").write(svg)
    r.cairosvg.svg2png(bytestring=svg.encode(), write_to=f"{S}/{name}-retro.png", output_width=1600)


# 1. Pizza doce de chocolate e morangos
random.seed(3)
berries = "".join(strawberry_slice(400 + 120 * math.cos(a) * rad, 368 + 34 * math.sin(a) * rad, random.uniform(-40, 40), 1.0)
                  for rad in (0.35, 0.72) for a in [i * 2 * math.pi / (5 if rad < 0.5 else 9) + rad for i in range(5 if rad < 0.5 else 9)])
pizza = f'''
  <ellipse cx="400" cy="412" rx="250" ry="18" fill="{INK}" opacity="0.18"/>
  <g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <ellipse cx="400" cy="380" rx="168" ry="50" fill="#C98B52"/>
    <ellipse cx="400" cy="372" rx="168" ry="50" fill="{CRUST}"/>
    <ellipse cx="400" cy="370" rx="146" ry="40" fill="{CHOC}" stroke-width="2.5"/>
  </g>
  <g fill="#7A4A2C" opacity="0.7">{"".join(f'<circle cx="{random.uniform(290,510):.0f}" cy="{random.uniform(350,392):.0f}" r="1.6"/>' for _ in range(30))}</g>
  {berries}
  {strawberry(150, 380, -15)}{strawberry(186, 398, 20, 0.85)}
  {date(620, 414, 15)}{date(648, 402, -25)}
  {yogurt(660, 360)}
'''
save("pizza", "Pizza doce", "CHOCOLATE E MORANGOS · SEM AÇÚCAR", pizza, "#3E7CB1")

# 2. Minipizza doce de banana (frigideira)
random.seed(5)
mini = f'''
  <ellipse cx="400" cy="414" rx="250" ry="16" fill="{INK}" opacity="0.18"/>
  <!-- frigideira -->
  <g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <rect x="640" y="356" width="96" height="14" rx="7" transform="rotate(-10 640 362)" fill="#3B2414"/>
    <ellipse cx="590" cy="380" rx="70" ry="22" fill="#4A4A52"/>
    <ellipse cx="590" cy="376" rx="58" ry="16" fill="#2E2E34" stroke-width="2.5"/>
    <ellipse cx="560" cy="392" rx="0" ry="0"/>
  </g>
  <!-- prato -->
  <g stroke="{INK}" stroke-width="3.5">
    <ellipse cx="380" cy="384" rx="150" ry="40" fill="#FFF6EA"/>
    <ellipse cx="380" cy="380" rx="118" ry="30" fill="none" stroke-width="2" opacity="0.5"/>
    <ellipse cx="380" cy="378" rx="104" ry="30" fill="#D9A15A"/>
    <ellipse cx="380" cy="374" rx="92" ry="25" fill="{CHOC}" stroke-width="2.5"/>
  </g>
  {banana_round(330, 372)}{banana_round(360, 384)}{banana_round(420, 366)}{banana_round(440, 382)}
  {strawberry_slice(380, 368, 10, 0.9)}{strawberry_slice(300, 380, -30, 0.8)}{strawberry_slice(400, 390, 25, 0.8)}
  {blueberry(345, 362)}{blueberry(395, 378)}{blueberry(460, 372)}{blueberry(318, 386)}{blueberry(375, 356)}
  <!-- banana inteira -->
  <g transform="translate(160 390) rotate(-12)" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <path d="M-70 -10 Q-10 30 60 -12 Q66 -20 72 -16 Q66 -6 60 0 Q-10 48 -74 0 Z" fill="#F7D04A"/>
    <path d="M-74 0 L-82 -2 L-78 -12 L-70 -10" fill="#6B4A1E"/>
    <path d="M-40 10 Q0 26 44 4" fill="none" stroke="#D9A82A" stroke-width="2"/>
  </g>
  {blueberry(690, 412)}{blueberry(706, 404)}{strawberry(668, 404, 25, 0.8)}
'''
# frigideira pequena por trás (simples)
mini = mini.replace('<ellipse cx="560" cy="392" rx="0" ry="0"/>',
                    '')
save("minipizza", "Minipizza doce", "BANANA, CACAU E FRUTA · NA FRIGIDEIRA", mini, "#7B5EA7")

# 3. Bolo de cenoura e chocolate
random.seed(9)
nuts = "".join(f'<g transform="translate({x} {y}) rotate({a})"><path d="M-7 -5 Q0 -10 7 -5 Q10 2 4 6 Q0 4 -4 6 Q-10 2 -7 -5 Z" fill="#C98B52" stroke="{INK}" stroke-width="1.8"/></g>'
               for x, y, a in [(340, 312, 10), (380, 306, -20), (430, 314, 30), (470, 308, 0), (400, 320, 15)])
cake = f'''
  <ellipse cx="400" cy="414" rx="250" ry="18" fill="{INK}" opacity="0.18"/>
  <g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <ellipse cx="400" cy="400" rx="160" ry="22" fill="#FFF6EA"/>
    <!-- corpo do bolo com fatia tirada (frente direita) -->
    <path d="M280 320 L280 384 Q400 418 520 384 L520 320 Z" fill="#E8913F"/>
    <path d="M280 320 Q400 354 520 320 Q520 290 400 288 Q280 290 280 320 Z" fill="{CHOC}"/>
  </g>
  <g fill="#C9622A" opacity="0.7">{"".join(f'<rect x="{random.uniform(290,430):.0f}" y="{random.uniform(345,395):.0f}" width="5" height="2.5" rx="1"/>' for _ in range(22))}</g>
  {nuts}
  <!-- fatia no prato à parte -->
  <g transform="translate(600 392)" stroke="{INK}" stroke-width="3" stroke-linejoin="round">
    <ellipse cx="0" cy="12" rx="56" ry="12" fill="#FFF6EA"/>
    <path d="M-40 4 L30 -8 L30 -46 L-40 -34 Z" fill="#E8913F"/>
    <path d="M-40 -34 L30 -46 L40 -40 L-30 -28 Z" fill="{CHOC}"/>
    <path d="M30 -46 L40 -40 L40 0 L30 -8 Z" fill="#C9622A"/>
  </g>
  {carrot(176, 330, -60, 1.0)}{carrot(150, 350, -75, 0.9)}
  {date(214, 416, 10)}{date(240, 408, -20)}
'''
save("cenoura", "Bolo de cenoura", "E CHOCOLATE · TURMA DO 6.º E", cake, "#4E8B3A", size=30)

# 4. Bolo de caneca de cenoura e alfarroba
random.seed(11)
mug = f'''
  <ellipse cx="400" cy="414" rx="250" ry="16" fill="{INK}" opacity="0.18"/>
  <g stroke="{INK}" stroke-width="3.5" stroke-linejoin="round">
    <path d="M462 330 Q510 330 508 366 Q506 398 462 396" fill="none" stroke-width="14"/>
    <path d="M462 330 Q510 330 508 366 Q506 398 462 396" fill="none" stroke="#F2B8A8" stroke-width="7"/>
    <path d="M328 300 L472 300 L462 404 Q400 418 338 404 Z" fill="#F2B8A8"/>
    <path d="M328 300 Q330 262 400 258 Q470 262 472 300 Q400 316 328 300 Z" fill="#E8913F"/>
    <path d="M352 290 Q370 272 400 276 Q430 270 448 290 Q430 300 400 296 Q372 302 352 290 Z" fill="#6B3A1E"/>
  </g>
  <g fill="#FFFFFF" opacity="0.8">{"".join(f'<circle cx="{345+i*20}" cy="{340+(i%2)*26}" r="4"/>' for i in range(6))}</g>
  <text x="400" y="384" text-anchor="middle" font-family="Pacifico" font-size="16" fill="{CHERRY}">800 W</text>
  {carrot(220, 360, -70, 1.0)}
  <!-- vagens de alfarroba -->
  <g transform="translate(610 392) rotate(-12)" stroke="{INK}" stroke-width="3" stroke-linejoin="round">
    <path d="M-60 0 Q-20 -14 30 -10 Q58 -8 64 4 Q40 6 30 8 Q-20 12 -60 8 Z" fill="#5A2E18"/>
    <path d="M-40 2 Q0 -6 40 -2" fill="none" stroke="#8E5530" stroke-width="2"/>
  </g>
  <g transform="translate(600 370) rotate(8)" stroke="{INK}" stroke-width="3" stroke-linejoin="round">
    <path d="M-54 0 Q-18 -12 26 -9 Q50 -7 56 3 Q36 5 26 7 Q-18 10 -54 7 Z" fill="#6B3A1E"/>
  </g>
'''
save("caneca", "Bolo de caneca", "CENOURA E ALFARROBA · MICRO-ONDAS", mug, "#C9667A")
print("ok")
