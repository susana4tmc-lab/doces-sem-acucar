"""Gera a versão online (telemóvel) do livro 'Doces sem açúcar' a partir do markdown exportado."""
import re, sys, json, html
import markdown, os, importlib.util
_sp = importlib.util.spec_from_file_location("ingredientes", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ingredientes.py"))
ING = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(ING)

S, md_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
src = open(md_path, encoding="utf-8").read()
src = re.sub(r"&#91;image:[^\n]*\n", "", src)

IMG = [
    ("Bolo mole", "bolo-mole", "#3E9C9A"), ("Brownie", "brownie", "#E2703A"),
    ("Bolo de banana e canela", "bolo-banana", "#D9483B"), ("Bolo de banana com mel", "bolo-nozes", "#7A8B3C"),
    ("Mousse de chocolate", "mousse", "#2F5D7C"), ("Frutos secos", "afogados", "#B4527F"),
    ("Panquecas de banana", "panquecas", "#6C4F8C"), ("Bolinhas", "bolinhas", "#2E7D5B"),
    ("Muffins de aveia", "muffins", "#4F9FC4"), ("Ahhh", "nada", "#8C5A3C"),
    ("Tiramisu", "tiramisu", "#6B4A3A"), ("Bolo de chocolate e feijão", "feijao", "#556B2F"),
    ("Bolo Red Velvet", "redvelvet", "#C24A6A"),
    ("Salame", "salame", "#2F6B4F"),
    ("Doce de abóbora", "abobora", "#C8642A"),
    ("Pizza doce", "pizza", "#3E7CB1"),
    ("Minipizza", "minipizza", "#7B5EA7"),
    ("Bolo de cenoura e chocolate", "cenoura", "#4E8B3A"),
    ("Bolo de caneca", "caneca", "#C9667A"),
    ("Bolachas de amêndoa", "bolachas", "#2C4A7A"),
    ("Bolo de chocolate e banana", "chocolate6d", "#8E3B46"),
    ("Docinhos de abacaxi", "docinhos", "#2E8B57"),
    ("Mousse de iogurte", "mousseiogurte", "#E07A9A"),
    ("Granola", "granola", "#6B8E23"),
    ("Crumble", "crumble", "#A0522D"),
    ("Bolo de banana e amêndoa", "bananaamendoa", "#3A7CA5"),
    ("Tarte de maçã", "tartemaca", "#B5473A"),
    ("Bolo de espinafres", "espinafres", "#5B6ABF"),
    ("Cheesecake", "cheesecake", "#2A9D8F"),
    ("Panquecas de morango", "panquecasmorango", "#4A6FA5"),
    ("Bolo de cenoura, maçã", "cenouramaca", "#8E6C8A"),
    ("Pudim de aveia", "pudim", "#7A9E7E"),
    ("Bolo de brigadeiro", "brigadeiro", "#C95B4A"),
    ("Panquecas de aveia", "mateus", "#3E7A8C"),
    ("Muffins de batata-doce", "batata", "#5E8C4A"),
    ("Rodelas de maçã", "rodelas", "#4A7FA8"),
]


def md(t):
    return markdown.markdown(t, extensions=["tables", "sane_lists"])


def slug(t):
    t = t.lower()
    for a, b in zip("áàâãéêíóôõúçü", "aaaaeeiooouc u".replace(" ", "u")):
        t = t.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:48].strip("-")


def items(block):
    return [re.sub(r"^\s*(?:-|\d+\.)\s+", "", l).strip() for l in block.strip().split("\n") if l.strip()]


def inline(t):
    h = markdown.markdown(t)
    return h[3:-4] if h.startswith("<p>") else h


parts = re.split(r"^## ", src, flags=re.M)
sections = [(p.partition("\n")[0].strip(), p.partition("\n")[2].strip()) for p in parts[1:]]

# alergénios a partir da tabela
allerg = {}
m = re.search(r"\| Receita \| Glúten.*?\n\| ---.*?\n((?:\|.*\n?)+)", src)
if m:
    for row in m.group(1).strip().split("\n"):
        c = [x.strip() for x in row.strip("|").split("|")]
        allerg[c[0]] = {"gluten": c[1], "lactose": c[2], "ovo": c[3], "frutos": c[4]}

recipes, chapters = [], []
for title, body in sections:
    if title == "Índice":
        continue
    if title == "Receitas":
        for rp in re.split(r"^### ", body, flags=re.M)[1:]:
            rt, _, rb = rp.partition("\n")
            rt = rt.strip()
            mm = re.search(r"\*\*Ingredientes\*\*(.*?)\*\*Preparação\*\*(.*?)\*\*Dica:\*\*(.*)$", rb, re.S)
            intro = rb[: rb.find("**Ingredientes**")].strip()
            meta_line = next((l for l in intro.split("\n\n") if l.startswith("**Tempo")), "")
            desc = "\n\n".join(l for l in intro.split("\n\n") if not l.startswith("**Tempo"))
            meta = {}
            for it in meta_line.split("·"):
                k, _, v = it.partition(":**")
                if v:
                    meta[k.replace("**", "").strip()] = v.strip()
            rest = mm.group(3).strip()
            credit = ""
            cm = re.search(r"\n\s*\*([^*\n]+)\*\s*$", rest)
            if cm:
                credit, rest = cm.group(1), rest[: cm.start()].strip()
            tip = rest[:1].upper() + rest[1:]
            img, color = next(((f, c) for k, f, c in IMG if rt.startswith(k)), ("capa", "#E2703A"))
            need, opt = ING.needs(items(mm.group(1)))
            al = next((v for k, v in allerg.items() if k.split("…")[0][:18] == rt.split("…")[0][:18]), None)
            recipes.append({
                "id": slug(rt), "title": rt, "desc": inline(desc), "meta": meta, "img": f"img/{img}.jpg",
                "color": color, "ingr": [inline(x) for x in items(mm.group(1))],
                "prep": [inline(x) for x in items(mm.group(2))], "tip": inline(tip), "credit": credit,
                "allerg": al, "need": need, "opt": opt,
                "ashow": al, "time": meta.get("Tempo", ""), "noOven": bool(re.search(r"não precisa", meta.get("Forno", ""), re.I)),
            })
    else:
        chapters.append({"id": "ler-" + slug(title), "title": title, "html": md(body)})

from collections import Counter
_freq = Counter(k for r in recipes for grp in r["need"] + r["opt"] for k in grp)
for r in recipes:
    for grp in r["need"]:
        for k in grp:
            for x in ING.SATISFY.get(k, []):
                _freq.setdefault(x, 0)
PANTRY = [k for k, _ in sorted(_freq.items(), key=lambda kv: (-kv[1], kv[0]))]
# Na versão online, os alunos aparecem só com o primeiro nome (até haver autorização dos encarregados de educação).
ONLINE_NAMES = {
    # 6.º D: os encarregados de educação já autorizaram os nomes completos (11/12/2026).
}
# Receitas novas: id da receita e data em que entrou (AAAA-MM-DD). Durante 35 dias aparecem
# com a etiqueta "Nova" e numa linha de novidades no topo da página. Depois desaparecem sozinhas.
NOVAS = {
}
for r in recipes:
    if r["id"] in NOVAS:
        r["added"] = NOVAS[r["id"]]
def _short(t):
    for full, first in ONLINE_NAMES.items():
        t = t.replace(full, first)
    return t
for r in recipes:
    r["credit"], r["tip"] = _short(r["credit"]), _short(r["tip"])
SITE_LANG = os.environ.get("LANG_SITE", "pt")
SITE_ROOT = os.path.dirname(os.path.abspath(out))
if SITE_LANG == "en":
    SITE_ROOT = os.path.dirname(SITE_ROOT)
    _sp2 = importlib.util.spec_from_file_location("en_site", os.path.join(os.path.dirname(os.path.abspath(__file__)), "en_site.py"))
    EN = importlib.util.module_from_spec(_sp2); _sp2.loader.exec_module(EN)
    en_src = re.sub(r"&#91;image:[^\n]*\n", "", open(os.environ["EN_MD"], encoding="utf-8").read())
    en_rec, en_ch, en_al = EN.parse(en_src, inline, md)
    assert len(en_rec) == len(recipes), f"livro_en.md tem {len(en_rec)} receitas, livro.md tem {len(recipes)}"
    assert len(en_ch) == len(chapters), f"livro_en.md tem {len(en_ch)} capítulos, livro.md tem {len(chapters)}"
    assert len(en_al) == len(recipes), "tabela de alergénios em inglês incompleta"
    for r, e, a in zip(recipes, en_rec, en_al):
        r["ptitle"] = r["title"]
        r.update({k: e[k] for k in ("title", "desc", "meta", "ingr", "prep", "tip", "credit", "time")})
        r["ashow"] = a if r["allerg"] else None
        r["img"] = "/" + r["img"]
    for c, e in zip(chapters, en_ch):
        c["title"], c["html"] = e["title"], e["html"]
def _size(name):
    p = os.path.join(SITE_ROOT, name)
    try:
        return f"{os.path.getsize(p) / 1e6:.1f} MB".replace(".", ",")
    except OSError:
        return "PDF"
PDF_SIZES = {"a4": _size("doces-sem-acucar-A4.pdf"), "a5": _size("doces-sem-acucar-livrinho-A5.pdf")}
_extra = {"plabel": EN.PLABEL, "base": "/en"} if SITE_LANG == "en" else {}
DATA = json.dumps({"recipes": recipes, "chapters": chapters, "pantry": PANTRY, "sat": ING.SATISFY, **_extra}, ensure_ascii=False)

page = r'''<!doctype html>
<html lang="pt">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Doces sem açúcar — Receitas para a Família</title>
<meta name="description" content="Livro gratuito de receitas de doces sem açúcar para a família: bolos, bolachas e sobremesas adoçados com fruta. EB João Villaret e Saúde Escolar UCC Loures.">
<link rel="canonical" href="https://doces-sem-acucar-jv.vercel.app/">
<link rel="alternate" hreflang="en" href="https://doces-sem-acucar-jv.vercel.app/en/">
<meta property="og:title" content="Doces sem açúcar — Receitas para a Família">
<meta property="og:description" content="Livro gratuito de receitas de doces sem açúcar para a família, adoçadas com fruta.">
<meta property="og:image" content="https://doces-sem-acucar-jv.vercel.app/img/capa.jpg">
<meta name="theme-color" content="#2F8B89">
<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">
<link rel="icon" type="image/png" sizes="48x48" href="icons/favicon-48.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
<script>window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };</script>
<script defer src="/_vercel/insights/script.js" data-disable-auto-track="1"></script>
<meta name="apple-mobile-web-app-title" content="Doces">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Pacifico&family=Fredoka:wght@400;500;600&family=Nunito+Sans:opsz,wght@6..12,400;6..12,600;6..12,700&display=swap">
<style>
/* Layout: caderno de receitas retro de uma coluna, cartões de receita em grelha que passa a uma coluna no telemóvel */
:root {
  --paper: #FFF8EC; --card: #FFFFFF; --cream: #F6E8CC; --ink: #3B2414; --ink-soft: #6E5440;
  --teal: #2F8B89; --cherry: #C93A2E; --mustard: #E3A23A; --line: #E9D9BF; --chip: #F6E8CC;
  --display: "Pacifico", "Brush Script MT", cursive;
  --label: "Fredoka", "Trebuchet MS", system-ui, sans-serif;
  --body: "Nunito Sans", "Segoe UI", system-ui, sans-serif;
  --lift: 0%;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --paper: #22180F; --card: #2E2217; --cream: #3A2B1D; --ink: #F5E8D2; --ink-soft: #C9B396;
  --teal: #5FC2BF; --cherry: #F0705F; --mustard: #F0B95A; --line: #4A3826; --chip: #3A2B1D; --lift: 55%; color-scheme: dark } }
:root[data-theme="dark"] {
  --paper: #22180F; --card: #2E2217; --cream: #3A2B1D; --ink: #F5E8D2; --ink-soft: #C9B396;
  --teal: #5FC2BF; --cherry: #F0705F; --mustard: #F0B95A; --line: #4A3826; --chip: #3A2B1D; --lift: 55%; color-scheme: dark }

* { box-sizing: border-box; }
:root { padding-top: env(safe-area-inset-top, 0px); padding-bottom: env(safe-area-inset-bottom, 0px); }
html { color-scheme: light; }
img { max-width: 100%; }
[hidden] { display: none !important; }
body { margin: 0; background: var(--paper); color: var(--ink); font-family: var(--body); font-size: 17px; line-height: 1.55;
  -webkit-text-size-adjust: 100%; }
body::before { content: ""; position: fixed; inset: 0 0 auto; height: env(safe-area-inset-top, 0px); z-index: 10; background: var(--teal); }
.wrap { max-width: 760px; margin: 0 auto; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
h1, h2 { font-family: var(--display); font-weight: 400; color: var(--cherry); line-height: 1.25; text-wrap: balance; margin: 0; }
h3 { font-family: var(--label); font-weight: 600; color: var(--teal); margin: 1.4em 0 .4em; font-size: 1.08rem; }
a { color: var(--teal); }
button { font: inherit; color: inherit; cursor: pointer; }
:focus-visible { outline: 3px solid var(--mustard); outline-offset: 2px; border-radius: 6px; }

/* barra superior */
.bar { position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5; background: var(--teal); color: #fff;
  border-bottom: 4px solid var(--ink); }
.bar .wrap { display: flex; align-items: center; gap: 10px; min-height: 56px; }
.bar .brand { font-family: var(--display); font-size: 1.35rem; color: #fff; text-decoration: none; white-space: nowrap; }
.bar .lang { color: #fff; text-decoration: none; font: 600 .9rem var(--label); border: 2px solid rgba(255,255,255,.6); border-radius: 999px; padding: 3px 10px; margin-right: 8px; }
.bar .back { display: inline-flex; align-items: center; gap: 6px; background: rgba(255,255,255,.16); border: 0; border-radius: 999px;
  padding: 6px 14px 6px 10px; font-family: var(--label); font-weight: 500; color: #fff; }
.bar .back[hidden] { display: none; }
.bar .spacer { flex: 1; }

/* capa */
.hero { background: var(--teal); background-image: radial-gradient(rgba(255,255,255,.18) 1.6px, transparent 1.8px); background-size: 16px 16px;
  border-bottom: 4px solid var(--ink); }
.hero .wrap { padding-block: 26px 30px; display: grid; gap: 18px; justify-items: center; text-align: center; }
.badge { background: var(--cream); border: 4px solid var(--ink); border-radius: 44px; padding: 16px 26px 14px; box-shadow: 0 6px 0 rgba(0,0,0,.18); max-width: 100%; }
.badge h1 { font-size: clamp(2.3rem, 9vw, 3.4rem); }
.badge p { margin: 4px 0 0; font-family: var(--label); font-weight: 600; letter-spacing: .18em; text-transform: uppercase; font-size: .78rem; color: var(--ink); }
.ribbon { background: var(--cherry); color: #fff; border: 3px solid var(--ink); border-radius: 6px; padding: 6px 18px; font-family: var(--label); font-weight: 600; }
.hero .sub { color: #fff; font-family: var(--label); font-size: .95rem; margin: 0; }

section.block { padding-block: 26px 8px; }
.sechead { display: flex; align-items: baseline; justify-content: space-between; gap: 12px; margin-bottom: 14px; }
.sechead h2 { font-size: 1.9rem; }
.sechead span { font-family: var(--label); color: var(--ink-soft); font-size: .9rem; }

/* filtro */
.filters { display: flex; flex-wrap: wrap; gap: 8px; margin: 0 0 16px; }
.filters button { border: 2px solid var(--ink); background: var(--card); border-radius: 999px; padding: 5px 13px; font-family: var(--label); font-size: .88rem; }
.filters button[aria-pressed="true"] { background: var(--ink); color: var(--paper); }

/* o que tenho em casa */
.pantry { background: var(--card); border: 3px solid var(--ink); border-radius: 22px; padding: 16px 16px 14px; margin-bottom: 22px; }
.pantry h2 { font-size: 1.55rem; margin: 0 0 4px; }
.pantry p.lead { margin: 0 0 12px; color: var(--ink-soft); font-size: .92rem; }
.pantry .row { display: flex; gap: 8px; }
.pantry input[type=search] { flex: 1; min-width: 0; font: inherit; font-size: 1rem; padding: 10px 14px; border: 2px solid var(--ink); border-radius: 999px; background: var(--paper); color: var(--ink); }
.pantry input[type=search]:focus { outline: 3px solid var(--mustard); outline-offset: 1px; }
.pantry .clear { border: 2px solid var(--ink); background: var(--card); border-radius: 999px; padding: 6px 14px; font-family: var(--label); font-size: .85rem; color: var(--ink); }
.kit { margin-top: 12px; background: var(--paper); border: 2px dashed var(--line); border-radius: 16px; padding: 10px 14px; }
.kit p { margin: 0 0 8px; font-size: .9rem; color: var(--ink); }
.kit button { border: 2px solid var(--ink); background: var(--mustard); color: #3B2414; border-radius: 999px; padding: 6px 14px; font-family: var(--label); font-weight: 600; font-size: .88rem; }
.chips { display: flex; flex-wrap: wrap; gap: 7px; margin-top: 12px; }
.chips button { border: 2px solid var(--line); background: var(--paper); color: var(--ink); border-radius: 999px; padding: 5px 12px; font-family: var(--label); font-size: .86rem; }
.chips button[aria-pressed="true"] { background: var(--teal); border-color: var(--teal); color: #fff; }
.chips button[aria-pressed="true"]::before { content: "✓ "; }
.more { margin-top: 8px; border: 0; background: none; padding: 4px 0; font-family: var(--label); font-weight: 500; color: var(--cherry); text-decoration: underline; }
.pantry small.note { display: block; margin-top: 10px; color: var(--ink-soft); font-size: .8rem; }
.res { font-family: var(--label); font-size: .82rem; font-weight: 500; border-radius: 8px; padding: 2px 8px; justify-self: start; }
.res.ok { background: var(--teal); color: #fff; }
.res.miss { background: var(--chip); color: var(--ink); border: 1.5px solid var(--line); }
.grouphead { grid-column: 1 / -1; font-family: var(--label); font-weight: 600; font-size: 1rem; margin: 6px 0 -4px; color: var(--ink); }

.adj { color: var(--cherry); font-size: .92em; }
/* imprimir o livro */
.install { margin-top: 18px; }
.install details { background: var(--card); border: 3px solid var(--ink); border-radius: 22px; padding: 12px 16px; }
.install summary { list-style: none; cursor: pointer; display: flex; align-items: center; gap: 12px; }
.install summary::-webkit-details-marker { display: none; }
.install summary::after { content: "▾"; margin-left: auto; font-size: 1.2rem; transition: transform .2s; }
.install details[open] summary::after { transform: rotate(180deg); }
.install .ico { font-size: 1.8rem; }
.install summary b { display: block; font-size: 1.15rem; }
.install summary small { display: block; color: var(--ink-soft); }
.inst-body { padding-top: 10px; }
.inst-body .cta { margin: 4px 0 10px; }
.inst-os h3 { margin: 10px 0 4px; font-size: 1.05rem; }
.inst-os ol { margin: 0 0 6px; padding-left: 22px; }
.inst-os li { margin: 3px 0; }
.inst-note { font-size: .9rem; background: #F6E8CC; border-radius: 12px; padding: 8px 12px; margin: 10px 0 2px; }
@media (display-mode: standalone) { .install { display: none !important; } }
@media print { .install { display: none !important; } }
.credits .privacy { font-size: .8rem; opacity: .75; margin-top: 10px; }
.printbox { background: var(--card); border: 3px solid var(--ink); border-radius: 22px; padding: 18px; }
.printbox h2 { font-size: 1.6rem; margin: 0 0 4px; }
.printbox p { margin: 0 0 12px; color: var(--ink-soft); }
.dl { display: grid; gap: 10px; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); margin-bottom: 12px; }
.dl a { display: grid; gap: 2px; text-decoration: none; color: var(--ink); background: var(--paper); border: 2px solid var(--ink); border-radius: 16px; padding: 12px 16px 12px 52px; position: relative; }
.dl a::before { content: "⤓"; position: absolute; left: 16px; top: 50%; transform: translateY(-50%); font-size: 1.5rem; color: var(--cherry); }
.dl b { font-family: var(--label); font-weight: 600; }
.dl small { color: var(--ink-soft); font-size: .82rem; }
.printbox .howto { font-size: .85rem; margin: 0; }

@media print {
  @page { size: A4; margin: 14mm; }
  :root { --paper: #fff; --card: #fff; }
  body { background: #fff !important; color: #222 !important; }
  .bar, .tools, .pager, .hint, .ingr input, .al, .tried { display: none !important; }
  article.wrap { max-width: none; padding: 0; }
  .rhead img { max-width: 55%; max-height: 55mm; object-fit: contain; display: block; margin: 0 auto 6px; }
  .rhead h1 { font-size: 22pt; margin: 4px 0; }
  body { font-size: 10.5pt; }
  article.wrap { display: grid; grid-template-columns: 1fr 1.25fr; column-gap: 8mm; align-items: start; }
  .rhead, .tip, .credit { grid-column: 1 / -1; }
  .panel, .tip { border: 1.2px solid #999 !important; box-shadow: none !important; break-inside: avoid; margin: 5px 0; padding: 6px 10px; }
  .panel h2 { font-size: 12pt; margin: 0 0 4px; }
  .ingr li, .steps li { break-inside: avoid; padding: 2px 0 !important; min-height: 0 !important; border: 0 !important; }
  .ingr label { padding: 0 !important; min-height: 0 !important; }
  .steps li { margin: 0 0 3px !important; }
  .pills { margin: 4px 0 0; }
  .ingr label span { text-decoration: none !important; opacity: 1 !important; }
  .credit { margin-top: 6px; }
  a { color: inherit; text-decoration: none; }
}

/* cartões */
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 16px; }
.rcard { display: grid; grid-template-rows: auto 1fr; text-decoration: none; color: inherit; background: var(--card); border: 3px solid var(--ink);
  border-radius: 18px; overflow: hidden; transition: transform .15s ease; }
.rcard:hover { transform: translateY(-3px); }
.rcard { position: relative; }
.rcard .nova { position: absolute; top: 10px; left: 10px; background: var(--cherry); color: #fff; font: 600 .8rem var(--label); padding: 3px 11px; border-radius: 999px; border: 2px solid #fff; }
.news { display: flex; align-items: center; gap: 6px; margin-top: 14px; }
.news-go { flex: 1; min-width: 0; display: flex; align-items: center; gap: 8px; text-align: left; background: var(--card); border: 2px solid var(--mustard, #E9A23B); border-radius: 999px; padding: 8px 14px; font: inherit; color: inherit; cursor: pointer; }
.news-go .txt { flex: 1; min-width: 0; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.news-go b { font-weight: 700; }
.news-x { background: none; border: 0; font-size: 1.4rem; line-height: 1; color: var(--ink-soft); padding: 4px 8px; cursor: pointer; }
@media print { .news, .rcard .nova { display: none !important; } }
.rcard img { display: block; width: 100%; aspect-ratio: 800/460; object-fit: cover; border-bottom: 3px solid var(--ink); }
.rcard .t { padding: 10px 14px 14px; display: grid; gap: 6px; align-content: start; }
[style*="--c"] { --ct: color-mix(in srgb, var(--c), #fff var(--lift)); }
.rcard .t b { font-family: var(--label); font-weight: 600; font-size: 1.05rem; line-height: 1.25; color: var(--ct); }
.rcard .t small { color: var(--ink-soft); font-size: .86rem; }
.empty { padding: 16px; border: 2px dashed var(--line); border-radius: 14px; color: var(--ink-soft); }

.reads { display: grid; gap: 10px; }
.reads a { display: flex; align-items: center; justify-content: space-between; gap: 10px; background: var(--card); border: 2px solid var(--line);
  border-radius: 14px; padding: 14px 16px; text-decoration: none; color: var(--ink); font-family: var(--label); font-weight: 500; }
.reads a::after { content: "›"; font-size: 1.4rem; color: var(--cherry); line-height: 1; }
.partners { padding-block: 26px 40px; text-align: center; }
.partners img { width: min(420px, 100%); border-radius: 22px; }

/* receita */
.rhead { padding-block: 18px 6px; display: grid; gap: 12px; }
.rhead img { width: 100%; border-radius: 18px; border: 3px solid var(--ink); }
.rhead h1 { font-size: clamp(1.9rem, 7.5vw, 2.6rem); color: var(--ct); }
.desc { margin: 0; font-style: italic; color: var(--ink-soft); }
.pills { display: flex; flex-wrap: wrap; gap: 8px; }
.pill { background: var(--chip); border: 2px solid var(--ink); border-radius: 999px; padding: 3px 12px; font-size: .88rem; }
.pill b { font-family: var(--label); font-weight: 600; }
.al { display: flex; flex-wrap: wrap; gap: 6px; }
.al span { font-family: var(--label); font-size: .8rem; border-radius: 6px; padding: 2px 8px; border: 1.5px solid var(--line); color: var(--ink-soft); }
.al span.yes { border-color: var(--cherry); color: var(--cherry); }
.panel { background: var(--card); border: 2px solid var(--line); border-top: 6px solid var(--c); border-radius: 16px; padding: 14px 16px 10px; margin-top: 16px; }
.panel h2 { font-family: var(--label); font-weight: 600; font-size: .95rem; letter-spacing: .14em; text-transform: uppercase; color: var(--ct); margin-bottom: 8px; }
.panel .hint { font-size: .82rem; color: var(--ink-soft); margin: -4px 0 8px; }
.ingr { list-style: none; margin: 0; padding: 0; }
.ingr li + li { border-top: 1px dashed var(--line); }
.ingr label { display: flex; gap: 12px; align-items: flex-start; padding: 9px 2px; cursor: pointer; }
.ingr input { appearance: none; flex: none; width: 22px; height: 22px; margin-top: 2px; border: 2px solid var(--ct); border-radius: 6px; display: grid; place-items: center; background: var(--card); }
.ingr input:checked { background: var(--c); }
.ingr input:checked::after { content: ""; width: 6px; height: 11px; border: solid #fff; border-width: 0 3px 3px 0; transform: rotate(45deg) translate(-1px,-1px); }
.ingr input:checked + span { text-decoration: line-through; color: var(--ink-soft); }
.steps { margin: 0; padding: 0; list-style: none; counter-reset: s; }
.steps li { counter-increment: s; display: grid; grid-template-columns: 34px 1fr; gap: 10px; padding: 9px 0; }
.steps li + li { border-top: 1px dashed var(--line); }
.steps li::before { content: counter(s); width: 30px; height: 30px; border-radius: 50%; background: var(--c); color: #fff; display: grid; place-items: center;
  font-family: var(--label); font-weight: 600; }
.tip { margin-top: 16px; border: 2.5px dashed var(--ct); border-radius: 16px; padding: 12px 16px; }
.tip strong { display: inline-block; font-family: var(--label); font-weight: 600; background: var(--c); color: #fff; border-radius: 8px; padding: 1px 10px; font-size: .8rem; letter-spacing: .08em; text-transform: uppercase; margin-bottom: 6px; }
.tip p { margin: 0; }
.fam { margin: 18px 0 6px; background: var(--card); border: 2px solid var(--line); border-radius: 18px; padding: 12px 16px; }
.fam h2 { font-family: var(--label); font-size: 1.05rem; margin: 0 0 6px; }
.fam blockquote { margin: 8px 0; padding: 0 0 8px; border-bottom: 1px dashed var(--line); }
.fam blockquote:last-child { border-bottom: 0; padding-bottom: 0; }
.fam blockquote p { margin: 0; font-style: italic; }
.fam footer { font-size: .85rem; color: var(--ink-soft); margin-top: 2px; }
.tried { display: inline-block; margin: 12px 0 4px; background: var(--mustard); color: #3B2414; border: 2px solid var(--ink); border-radius: 999px; padding: 8px 16px; font-family: var(--label); font-weight: 600; text-decoration: none; }
.credit { text-align: right; font-family: var(--label); color: var(--ct); margin: 10px 0 0; }
.tools { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 18px; }
.tools button { border: 2px solid var(--ink); background: var(--card); border-radius: 999px; padding: 8px 16px; font-family: var(--label); font-weight: 500; }
.tools button[aria-pressed="true"] { background: var(--mustard); color: #3B2414; }
.tools small { flex-basis: 100%; color: var(--ink-soft); font-size: .82rem; }
.pager { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; padding-block: 22px 40px; }
.pager a { display: grid; gap: 2px; text-decoration: none; color: var(--ink); background: var(--card); border: 2px solid var(--line); border-radius: 14px; padding: 10px 14px; min-width: 0; }
.pager a small { font-family: var(--label); color: var(--ink-soft); font-size: .78rem; }
.pager a span { font-family: var(--label); font-weight: 500; overflow-wrap: anywhere; }
.pager a.next { text-align: right; grid-column: 2; }

/* capítulos */
.read { padding-block: 20px 40px; }
.read h1 { font-size: clamp(1.9rem, 7.5vw, 2.5rem); margin-bottom: 12px; }
.read p, .read li { max-width: 65ch; }
.read ul, .read ol { padding-left: 1.3em; }
.read li { margin-bottom: .35em; }
.tbl { overflow-x: auto; margin: 10px 0 16px; border: 2px solid var(--ink); border-radius: 12px; }
.tbl table { border-collapse: collapse; width: 100%; font-size: .9rem; min-width: 520px; }
.tbl th { background: var(--teal); color: #fff; font-family: var(--label); font-weight: 600; text-align: left; padding: 8px 10px; }
.tbl td { padding: 8px 10px; border-top: 1px solid var(--line); vertical-align: top; }
.tbl tr:nth-child(even) td { background: var(--chip); }
.share { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 14px 20px;
  background: var(--cream); border: 3px solid var(--ink); border-radius: 22px; padding: 18px 20px; }
.share > div { flex: 1 1 280px; min-width: 0; }
.share h2 { font-size: 1.6rem; }
.share p { margin: 6px 0 0; }
.cta { display: inline-block; background: var(--cherry); color: #fff; border: 3px solid var(--ink); border-radius: 999px; padding: 10px 20px;
  font-family: var(--label); font-weight: 600; text-decoration: none; box-shadow: 0 4px 0 var(--ink); }
.cta:active { transform: translateY(2px); box-shadow: 0 2px 0 var(--ink); }
.sharelink { flex-basis: 100%; font-family: var(--label); font-weight: 500; color: var(--ct); }
.credits { padding-block: 0 36px; text-align: center; color: var(--ink-soft); font-size: .86rem; line-height: 1.5; }
.credits p { margin: 0 auto 12px; max-width: 60ch; }
.credits b { font-family: var(--label); font-weight: 600; color: var(--ink); }
.foot { text-align: center; padding-block: 0 34px; color: var(--ink-soft); font-size: .85rem; font-family: var(--label); }
@media (prefers-reduced-motion: reduce) { .rcard { transition: none; } .rcard:hover { transform: none; } }
</style>

<header class="bar"><div class="wrap">
  <a class="brand" href="#">Doces sem açúcar</a>
  <span class="spacer"></span>
  <a class="lang" id="lang" href="/en/" hreflang="en" lang="en" aria-label="English version">EN</a>
  <button class="back" id="back" type="button" hidden>‹ Receitas</button>
</div></header>
<main id="app"><div class="wrap"><h1>Doces sem açúcar — Receitas para a Família</h1><p>Receitas de doces sem açúcar adicionado, adoçadas com fruta, da EB João Villaret e da Saúde Escolar UCC Loures.</p><ul>__SEOLIST__</ul></div></main>

<script>
const DATA = __DATA__;
const FORM = "https://forms.gle/4NQwqCLPMVdaoxg66";
const PDF_A4 = "__PDFA4__", PDF_A5 = "__PDFA5__";
// Dicas das famílias: formulário "Experimentei esta receita!" (link pré-preenchido com RECEITA) e separador publicado em CSV
const SUG_FORM = "https://docs.google.com/forms/d/e/1FAIpQLSdHCei54Lphq01YV51RhUhIiuwiz5xzPK3VvnF03Pokx8ZvgA/viewform?usp=pp_url&entry.584288529=RECEITA";
const SUG_CSV = "https://docs.google.com/spreadsheets/d/e/2PACX-1vR-nTOtH6vrMs1p2CJYnBZCybad--Qec3G9jaewUpBdLdGvgc-TNNwmLgqqW9Cm3ZEWyh1FgJjVj7r4/pub?gid=1089964243&single=true&output=csv";
const app = document.getElementById("app");
const back = document.getElementById("back");
back.addEventListener("click", () => { location.hash = ""; });
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const store = {
  get(k) { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch (e) { return null; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
};
const FILTERS = [["todas", "Todas"], ["gluten", "Sem glúten"], ["lactose", "Sem lactose"], ["ovo", "Sem ovo"], ["frutos", "Sem frutos secos"], ["forno", "Sem forno"]];
let filter = "todas";
let have = new Set((store.get("doces-tenho") || []).filter(k => DATA.pantry.includes(k)));
let chipsOpen = false;
const norm = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
const sat = k => DATA.sat[k] || [k];
const L = k => (DATA.plabel && DATA.plabel[k]) || k;
const BASE = DATA.base || "";
const hasGroup = g => g.some(k => sat(k).some(x => have.has(x)));
function rank(r) {
  const missing = r.need.filter(g => !hasGroup(g));
  return { missing, got: r.need.length - missing.length };
}
const ALN = { gluten: "Glúten", lactose: "Lactose", ovo: "Ovo", frutos: "Frutos secos" };
const NEW_DAYS = 35;
const isNew = r => !!r.added && (Date.now() - Date.parse(r.added)) / 864e5 <= NEW_DAYS;
const NEWS = DATA.recipes.filter(isNew);
const NEWS_SIG = NEWS.map(r => r.id).sort().join(",");
if (NEWS.length) FILTERS.splice(1, 0, ["novas", "✨ Novas"]);
function newsStrip() {
  if (!NEWS.length || store.get("doces-novas-visto") === NEWS_SIG) return "";
  const n = NEWS.length, names = NEWS.map(r => r.title).join(", ");
  return `<div class="wrap news" id="news"><button type="button" class="news-go" id="newsgo">
      <span class="ico" aria-hidden="true">✨</span>
      <span class="txt"><b>${n === 1 ? "1 receita nova" : n + " receitas novas"}</b> · ${esc(names)}</span>
      <span aria-hidden="true">›</span></button>
      <button type="button" class="news-x" id="newsx" aria-label="Fechar novidades">×</button></div>`;
}
const free = (r, k) => {
  if (k === "novas") return isNew(r);
  if (k === "forno") return r.noOven;
  if (!r.allerg) return false;
  const v = r.allerg[k] || "";
  if (k === "gluten" && v.startsWith("Aveia")) return true;
  return v === "—" || v === "Opcional";
};

function card(r, info) {
  const badge = !info ? "" : info.missing.length === 0
    ? `<span class="res ok">Tem tudo!</span>`
    : `<span class="res miss">Falta: ${esc(info.missing.map(g => g.map(L).join(" ou ")).join(", "))}</span>`;
  return `<a class="rcard" href="#${r.id}" style="--c:${r.color}">
        <img src="${r.img}" alt="" loading="lazy">${isNew(r) ? `<span class="nova">Nova</span>` : ""}
        <span class="t"><b>${esc(r.title)}</b><small>${esc(r.time || "")}</small>${badge}</span></a>`;
}

function renderChips() {
  const box = document.getElementById("chips");
  if (!box) return;
  const q = norm(document.getElementById("q").value.trim());
  const sel = DATA.pantry.filter(k => have.has(k));
  const rest = DATA.pantry.filter(k => !have.has(k) && (!q || norm(L(k)).includes(q)));
  const shown = (chipsOpen || q) ? rest : rest.slice(0, Math.max(0, 12 - sel.length));
  box.innerHTML = [...sel, ...shown].map(k => `<button type="button" data-k="${esc(k)}" aria-pressed="${have.has(k)}">${esc(L(k))}</button>`).join("") ||
    `<span class="note" style="color:var(--ink-soft);font-size:.88rem">Nenhum ingrediente com esse nome no livro.</span>`;
  document.getElementById("more").hidden = !!q;
  document.getElementById("more").textContent = chipsOpen ? "Mostrar menos" : "Ver todos os ingredientes";
  document.getElementById("clear").hidden = have.size === 0;
}

function renderGrid() {
  const pool = DATA.recipes.filter(r => filter === "todas" || free(r, filter));
  const grid = document.getElementById("grid");
  const count = document.getElementById("count");
  document.querySelectorAll("[data-f]").forEach(b => b.setAttribute("aria-pressed", b.dataset.f === filter));
  if (!have.size) {
    count.textContent = `${pool.length} de ${DATA.recipes.length}`;
    grid.innerHTML = pool.map(r => card(r)).join("") || `<p class="empty">Nenhuma receita com este filtro.</p>`;
    return;
  }
  const scored = pool.map(r => ({ r, i: rank(r) })).filter(x => x.i.got > 0 && x.i.missing.length <= 2)
    .sort((a, b) => a.i.missing.length - b.i.missing.length || b.i.got - a.i.got);
  const ready = scored.filter(x => !x.i.missing.length), near = scored.filter(x => x.i.missing.length);
  count.textContent = `${scored.length} receita${scored.length === 1 ? "" : "s"}`;
  grid.innerHTML = (ready.length ? `<p class="grouphead">Pode fazer já</p>` + ready.map(x => card(x.r, x.i)).join("") : "") +
    (near.length ? `<p class="grouphead">Falta só um ou dois ingredientes</p>` + near.map(x => card(x.r, x.i)).join("") : "") ||
    `<p class="empty">Ainda não há receitas com estes ingredientes. Experimente juntar mais alguns, como ovos, banana ou aveia.</p>`;
}

function toggle(k) {
  have.has(k) ? have.delete(k) : have.add(k);
  store.set("doces-tenho", [...have]);
  renderChips(); renderGrid();
}

function home() {
  back.hidden = true;
  app.innerHTML = `
  <div class="hero"><div class="wrap">
    <div class="badge"><h1>Doces sem açúcar</h1><p>Receitas para a família</p></div>
    <div class="ribbon">a fruta adoça, com casca e tudo!</div>
    <p class="sub">Dia da Alimentação 2026 · EB João Villaret · Saúde Escolar UCC Loures</p>
  </div></div>
  ${newsStrip()}
  <section class="wrap install" id="install" hidden>
    <details id="instd">
      <summary><span class="ico">📱</span><span><b>Ter o livro no telemóvel</b><small>Fica com um ícone no ecrã, como uma aplicação</small></span></summary>
      <div class="inst-body">
        <button type="button" class="cta" id="instbtn" hidden>Instalar agora</button>
        <div class="inst-os" data-os="android">
          <h3>Android</h3>
          <ol>
            <li>Abrir esta página no <b>Chrome</b>.</li>
            <li>Tocar nos <b>três pontinhos ⋮</b>, no canto de cima, à direita.</li>
            <li>Tocar em <b>Adicionar ao ecrã principal</b> (ou <b>Instalar aplicação</b>).</li>
            <li>Confirmar em <b>Adicionar</b> ou <b>Instalar</b>.</li>
          </ol>
        </div>
        <div class="inst-os" data-os="ios">
          <h3>iPhone</h3>
          <ol>
            <li>Abrir esta página no <b>Safari</b>.</li>
            <li>Tocar no botão <b>Partilhar</b> <span class="shr" aria-hidden="true">⬆︎</span> (o quadrado com uma seta para cima, em baixo ou junto ao endereço; se não o vir, tocar primeiro em <b>⋯</b>).</li>
            <li>Descer na lista e tocar em <b>Adicionar ao ecrã principal</b>.</li>
            <li>Tocar em <b>Adicionar</b>, no canto de cima.</li>
          </ol>
        </div>
        <p class="inst-note"><b>Abriu o link no WhatsApp, Facebook ou Instagram?</b> Aí não dá para instalar. Toque nos três pontinhos e escolha <b>Abrir no navegador</b> (ou <b>Abrir no Safari</b>, no iPhone), e depois siga os passos.</p>
      </div>
    </details>
  </section>
  <section class="block wrap" aria-labelledby="h-rec">
    <div class="pantry" role="search">
      <h2 id="h-tenho">O que tenho em casa?</h2>
      <p class="lead">Escolha os ingredientes que tem e vemos que receitas pode fazer.</p>
      <div class="row">
        <input type="search" id="q" placeholder="Procurar ingrediente (ex.: banana)" aria-labelledby="h-tenho" autocomplete="off" enterkeyhint="done">
        <button type="button" class="clear" id="clear" hidden>Limpar</button>
      </div>
      <div class="kit">
        <p><b>Ainda não tem nada em casa?</b> Comece por este kit: bananas bem maduras, tâmaras, cacau 100% sem açúcar, flocos de aveia e canela. Com ovos, leite, farinha e azeite, já dá para várias receitas.</p>
        <button type="button" id="kit">Ver o que se faz com o kit</button>
      </div>
      <div class="chips" id="chips" aria-label="Ingredientes"></div>
      <button type="button" class="more" id="more"></button>
      <small class="note">Contamos que tem água, sal, fermento e canela. O leite e a bebida vegetal trocam-se, tal como o azeite e o óleo de coco.</small>
    </div>
    <div class="sechead"><h2 id="h-rec">Receitas</h2><span id="count"></span></div>
    <div class="filters" role="group" aria-label="Filtrar receitas">
      ${FILTERS.map(([k, l]) => `<button type="button" data-f="${k}" aria-pressed="${k === filter}">${l}</button>`).join("")}
    </div>
    <p class="hint" id="ghint" style="margin:-6px 0 14px;font-size:.85rem;color:var(--ink-soft)" hidden>Inclui receitas com aveia: usar aveia certificada sem glúten.</p>
    <div class="grid" id="grid"></div>
  </section>
  <section class="block wrap" aria-labelledby="h-print"><div class="printbox">
    <h2 id="h-print">Imprimir o livro</h2>
    <p>Estes ficheiros estão sempre na versão mais recente do livro.</p>
    <div class="dl">
      <a href="doces-sem-acucar-A4.pdf" download data-track="/download/livro-a4"><b>Livro completo</b><small>PDF em A4 · ${PDF_A4}</small></a>
      <a href="doces-sem-acucar-livrinho-A5.pdf" download data-track="/download/livrinho-a5"><b>Livrinho para imprimir em casa</b><small>PDF em A4 deitado, para dobrar ao meio · ${PDF_A5}</small></a>
    </div>
    <p class="howto">Para o livrinho: imprimir em frente e verso, virando pela margem curta. Depois, empilhar as folhas pela ordem, dobrar ao meio e agrafar na dobra.</p>
  </div></section>
  <section class="block wrap"><div class="share">
    <div><h2>Tem uma receita sem açúcar?</h2>
    <p>Partilhe-a connosco. A equipa de Saúde Escolar lê todas as receitas e algumas entram na próxima edição do livro.</p></div>
    <a class="cta" href="${FORM}" target="_blank" rel="noopener">Partilhar a minha receita</a>
  </div></section>
  <section class="block wrap" aria-labelledby="h-ler">
    <div class="sechead"><h2 id="h-ler">Para saber mais</h2></div>
    <div class="reads">${DATA.chapters.map(c => `<a href="#${c.id}">${esc(c.title)}</a>`).join("")}</div>
  </section>
  <section class="partners wrap"><img src="img/contracapa.jpg" alt="Obrigado! Um livro feito em parceria: Agrupamento de Escolas João Villaret, Associação de Pais e UCC Loures."></section>
  <footer class="credits wrap">
    <p><b>Ideia, conceção e desenvolvimento do livro e da aplicação:</b><br>
    Enf.ª Susana Ferreira, Enfermeira Especialista em Enfermagem Comunitária, na área de Enfermagem de Saúde Familiar | Saúde Escolar – UCC Loures, ULS Loures-Odivelas</p>
    <p><b>Colaboração na recolha das receitas das turmas participantes (2026/2027):</b><br>
    Professoras Ana Galhardas e Elisa Gouveia – Agrupamento de Escolas João Villaret</p>
    <p class="privacy"><a href="/receitas/">Lista de todas as receitas</a></p>
    <p class="privacy">Esta página conta as visitas de forma anónima, sem cookies, só para sabermos quantas pessoas a usam.</p>
  </footer>`;
  const ng = document.getElementById("newsgo");
  if (ng) {
    ng.addEventListener("click", () => {
      filter = "novas"; renderGrid();
      document.getElementById("h-rec").scrollIntoView({ behavior: "smooth", block: "start" });
    });
    document.getElementById("newsx").addEventListener("click", () => {
      store.set("doces-novas-visto", NEWS_SIG); document.getElementById("news").remove();
    });
  }
  app.querySelectorAll("[data-f]").forEach(b => b.addEventListener("click", () => {
    filter = b.dataset.f; document.getElementById("ghint").hidden = filter !== "gluten"; renderGrid(); }));
  const q = document.getElementById("q");
  q.addEventListener("input", renderChips);
  q.addEventListener("keydown", e => {
    if (e.key !== "Enter") return;
    const first = document.querySelector('#chips button[aria-pressed="false"]');
    if (q.value.trim() && first) { toggle(first.dataset.k); q.value = ""; renderChips(); }
  });
  document.getElementById("chips").addEventListener("click", e => {
    const b = e.target.closest("button[data-k]"); if (!b) return;
    toggle(b.dataset.k); if (q.value) { q.value = ""; renderChips(); }
  });
  document.getElementById("kit").addEventListener("click", () => {
    have = new Set(["banana", "tâmaras", "cacau", "aveia", "ovos", "leite", "farinha de trigo", "azeite"].filter(k => DATA.pantry.includes(k)));
    store.set("doces-tenho", [...have]); renderChips(); renderGrid();
    document.getElementById("h-rec").scrollIntoView({ behavior: "smooth", block: "start" });
  });
  document.getElementById("more").addEventListener("click", () => { chipsOpen = !chipsOpen; renderChips(); });
  document.getElementById("clear").addEventListener("click", () => { have.clear(); store.set("doces-tenho", []); renderChips(); renderGrid(); });
  renderChips(); renderGrid();
  setupInstall();
}

let installEvt = null;
window.addEventListener("beforeinstallprompt", e => { e.preventDefault(); installEvt = e; const b = document.getElementById("instbtn"); if (b) b.hidden = false; });
window.addEventListener("appinstalled", () => { installEvt = null; const s = document.getElementById("install"); if (s) s.hidden = true; });
function setupInstall() {
  const sec = document.getElementById("install"); if (!sec) return;
  const standalone = window.matchMedia("(display-mode: standalone)").matches || navigator.standalone === true;
  if (standalone) return;
  sec.hidden = false;
  const ua = navigator.userAgent;
  const ios = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  const android = /Android/.test(ua);
  sec.querySelectorAll(".inst-os").forEach(d => {
    d.hidden = (ios && d.dataset.os !== "ios") || (android && d.dataset.os !== "android");
  });
  const b = document.getElementById("instbtn");
  b.hidden = !installEvt;
  b.onclick = async () => { if (!installEvt) return; installEvt.prompt(); try { await installEvt.userChoice; } catch (e) {} installEvt = null; b.hidden = true; };
}

let wake = null;
async function toggleWake(btn) {
  if (wake) { try { await wake.release(); } catch (e) {} wake = null; btn.setAttribute("aria-pressed", "false"); return; }
  try { wake = await navigator.wakeLock.request("screen"); btn.setAttribute("aria-pressed", "true");
    wake.addEventListener("release", () => { wake = null; btn.setAttribute("aria-pressed", "false"); });
  } catch (e) { btn.nextElementSibling.textContent = "Este telemóvel não permite manter o ecrã ligado a partir desta página."; }
}

let tipsCache = null;
function parseCSV(t) {
  const rows = []; let row = [], cell = "", q = false;
  for (let i = 0; i < t.length; i++) {
    const c = t[i];
    if (q) { if (c === '"') { if (t[i + 1] === '"') { cell += '"'; i++; } else q = false; } else cell += c; }
    else if (c === '"') q = true;
    else if (c === ",") { row.push(cell); cell = ""; }
    else if (c === "\n" || c === "\r") { if (c === "\r" && t[i + 1] === "\n") i++; row.push(cell); rows.push(row); row = []; cell = ""; }
    else cell += c;
  }
  if (cell || row.length) { row.push(cell); rows.push(row); }
  return rows;
}
async function loadTips() {
  if (!SUG_CSV) return [];
  if (tipsCache) return tipsCache;
  try {
    const res = await fetch(SUG_CSV + (SUG_CSV.includes("?") ? "&" : "?") + "t=" + Math.floor(Date.now() / 300000));
    const rows = parseCSV(await res.text()).slice(1).filter(x => (x[0] || "").trim() && (x[1] || "").trim());
    tipsCache = rows.map(([rec, tip, name]) => ({ rec: norm(rec.trim()), tip: tip.trim(), name: (name || "").trim() }));
  } catch (e) { tipsCache = []; }
  return tipsCache;
}
async function showTips(r) {
  const tips = (await loadTips()).filter(t => t.rec === norm(r.ptitle || r.title));
  const box = document.getElementById("fam");
  if (!box || !tips.length) return;
  document.getElementById("famlist").innerHTML = tips.map(t =>
    `<blockquote><p>“${esc(t.tip)}”</p>${t.name ? `<footer>— ${esc(t.name)}</footer>` : ""}</blockquote>`).join("");
  box.hidden = false;
}

function recipe(r) {
  back.hidden = false;
  const i = DATA.recipes.indexOf(r), prev = DATA.recipes[i - 1], next = DATA.recipes[i + 1];
  const done = store.get("chk-" + r.id) || [];
  const al = r.ashow ? Object.entries(ALN).map(([k, l]) => {
    const v = r.ashow[k]; const yes = v && v !== "—";
    return `<span class="${yes ? "yes" : ""}">${yes ? l + (v === "Sim" ? "" : ": " + esc(v)) : "Sem " + l.toLowerCase()}</span>`; }).join("") : "";
  app.innerHTML = `<article class="wrap" style="--c:${r.color}">
    <div class="rhead">
      <img src="${r.img}" alt="Ilustração: ${esc(r.title)}">
      <h1>${esc(r.title)}</h1>
      <p class="desc">${r.desc}</p>
      <div class="pills">${Object.entries(r.meta).map(([k, v]) => `<span class="pill"><b>${esc(k)}:</b> ${esc(v)}</span>`).join("")}</div>
      ${al ? `<div class="al" aria-label="Alergénios">${al}</div>` : ""}
    </div>
    <div class="panel"><h2>Ingredientes</h2><p class="hint">Toque para riscar o que já juntou.</p>
      <ul class="ingr">${r.ingr.map((x, n) => `<li><label><input type="checkbox" id="i-${r.id}-${n}" data-n="${n}" ${done.includes(n) ? "checked" : ""}><span>${x}</span></label></li>`).join("")}</ul>
    </div>
    <div class="panel"><h2>Preparação</h2><ol class="steps">${r.prep.map(x => `<li><span>${x}</span></li>`).join("")}</ol></div>
    <div class="tip"><strong>Dica</strong><p>${r.tip}</p></div>
    ${r.credit ? `<p class="credit">${esc(r.credit)}</p>` : ""}
    <section class="fam" id="fam" hidden aria-labelledby="h-fam"><h2 id="h-fam">💬 Dicas das famílias</h2><div id="famlist"></div></section>
    ${SUG_FORM ? `<a class="tried" href="${SUG_FORM.replace("RECEITA", encodeURIComponent(r.ptitle || r.title))}" target="_blank" rel="noopener">Experimentei! Tenho uma sugestão</a>` : ""}
    <div class="tools">
      <button type="button" id="wake" aria-pressed="${wake ? "true" : "false"}">Manter o ecrã ligado</button><small></small>
      <button type="button" id="clear">Limpar ingredientes riscados</button>
      <button type="button" id="print">Imprimir esta receita</button>
      <a class="sharelink" href="${FORM}" target="_blank" rel="noopener">Partilhar uma receita da minha família ›</a>
    </div>
    <nav class="pager" aria-label="Outras receitas">
      ${prev ? `<a href="#${prev.id}"><small>‹ Anterior</small><span>${esc(prev.title)}</span></a>` : "<span></span>"}
      ${next ? `<a class="next" href="#${next.id}"><small>Seguinte ›</small><span>${esc(next.title)}</span></a>` : ""}
    </nav>
  </article>`;
  app.querySelectorAll(".ingr input").forEach(cb => cb.addEventListener("change", () => {
    const sel = [...app.querySelectorAll(".ingr input:checked")].map(c => +c.dataset.n); store.set("chk-" + r.id, sel); }));
  document.getElementById("clear").addEventListener("click", () => {
    app.querySelectorAll(".ingr input").forEach(c => c.checked = false); store.set("chk-" + r.id, []); });
  document.getElementById("print").addEventListener("click", () => window.print());
  showTips(r);
  const wb = document.getElementById("wake");
  if (!("wakeLock" in navigator)) { wb.hidden = true; wb.nextElementSibling.hidden = true; }
  else wb.addEventListener("click", () => toggleWake(wb));
}

function chapter(c) {
  back.hidden = false;
  app.innerHTML = `<article class="read wrap"><h1>${esc(c.title)}</h1>${c.html}</article>`;
  app.querySelectorAll(".read table").forEach(t => { const d = document.createElement("div"); d.className = "tbl"; t.replaceWith(d); d.appendChild(t); });
  app.querySelectorAll(".read a[href^='http']").forEach(a => { a.target = "_blank"; a.rel = "noopener"; });
}

function route() {
  const id = decodeURIComponent(location.hash.slice(1));
  const r = DATA.recipes.find(x => x.id === id), c = DATA.chapters.find(x => x.id === id);
  if (r) recipe(r); else if (c) chapter(c); else home();
  window.scrollTo(0, 0);
  if (r || c) document.title = (r || c).title + " · Doces sem açúcar"; else document.title = "Doces sem açúcar — Receitas para a Família";
  track(BASE + (r ? "/receita/" + r.id : c ? "/ler/" + c.id : "/"), BASE + (r ? "/receita/[receita]" : c ? "/ler/[capitulo]" : "/"));
}
const IS_APP = window.matchMedia("(display-mode: standalone)").matches || navigator.standalone === true;
let firstView = true;
function track(path, routeName) {
  try {
    if (firstView) {
      firstView = false;
      path += location.search;
      if (IS_APP) window.va("pageview", { route: BASE + "/aberto-na-app", path: BASE + "/aberto-na-app" });
    }
    window.va("pageview", { route: routeName || path, path });
  } catch (e) {}
}
document.addEventListener("click", e => {
  const a = e.target.closest("[data-track]"); if (a) track(a.dataset.track);
});
window.addEventListener("appinstalled", () => track("/instalado"));
document.getElementById("lang").addEventListener("click", e => { e.currentTarget.href = e.currentTarget.getAttribute("href").split("#")[0] + location.hash; });
window.addEventListener("hashchange", route);
route();
</script>
'''
if SITE_LANG == "en":
    for a, b in EN.UI:
        assert a in page, "texto da interface não encontrado: " + a[:70]
        page = page.replace(a, b)
    missing_pl = [k for k in PANTRY if k not in EN.PLABEL]
    assert not missing_pl, "ingredientes sem tradução: " + ", ".join(missing_pl)
_seo_href = (lambda r: f"#{r['id']}") if SITE_LANG == "en" else (lambda r: f"/receitas/{r['id']}/")
page = page.replace("__SEOLIST__", "".join(f'<li><a href="{_seo_href(r)}">{r["title"]}</a></li>' for r in recipes))
page = page.replace("__DATA__", DATA).replace("__PDFA4__", PDF_SIZES["a4"]).replace("__PDFA5__", PDF_SIZES["a5"])
page = re.sub(r"\(((?:ajustado|adjusted): [^)]*)\)", r"<em class='adj'>(\1)<\/em>", page)
open(out, "w", encoding="utf-8").write(page)
print(len(recipes), "receitas;", len(chapters), "capítulos;", sum(1 for r in recipes if r["allerg"]), "com alergénios")
for r in recipes:
    print(r["id"], "|", r["meta"].get("Forno"), "|", r["allerg"] is not None)

# ---------------------------------------------------------------------------
# Páginas simples para os motores de pesquisa (Google): uma por receita,
# uma lista de receitas, sitemap.xml e robots.txt.
# ---------------------------------------------------------------------------
if SITE_LANG != "pt":
    sys.exit(0)
import html as _html, os as _os
SITE = "https://doces-sem-acucar-jv.vercel.app"
ROOT = _os.path.dirname(_os.path.abspath(out))
ALN_LABELS = {"Glúten": "Glúten", "Lactose": "Lactose", "Ovo": "Ovo", "Frutos secos": "Frutos secos"}

def _plain(h):
    return _html.unescape(re.sub(r"<[^>]+>", "", h)).strip()

def _adj(h):
    return re.sub(r"\((ajustado: [^)]*)\)", r"<em class='adj'>(\1)</em>", h)

def _cut(t, n=158):
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= n else t[: n - 1].rsplit(" ", 1)[0] + "…"

SEO_CSS = """
:root { --paper:#FFF8EC; --card:#fff; --cream:#F6E8CC; --ink:#3B2414; --soft:#6E5440; --teal:#2F8B89; --cherry:#C93A2E; --line:#E9D9BF; }
* { box-sizing: border-box; }
body { margin:0; background:var(--paper); color:var(--ink); font:17px/1.55 "Nunito Sans","Segoe UI",system-ui,sans-serif; }
.wrap { max-width:760px; margin:0 auto; padding:18px 18px 40px; }
.top { display:flex; align-items:center; justify-content:space-between; gap:10px; margin-bottom:14px; }
.brand { font-family:"Pacifico",cursive; color:var(--cherry); font-size:1.5rem; text-decoration:none; }
.open { background:var(--teal); color:#fff; text-decoration:none; border-radius:999px; padding:9px 16px; font:600 .95rem "Fredoka",system-ui,sans-serif; white-space:nowrap; }
h1 { font-family:"Fredoka",system-ui,sans-serif; font-weight:600; font-size:2rem; line-height:1.15; margin:14px 0 6px; }
h2 { font-family:"Fredoka",system-ui,sans-serif; font-weight:600; color:var(--teal); margin:22px 0 6px; }
.hero { width:100%; height:auto; border-radius:22px; border:3px solid var(--ink); display:block; background:var(--cream); }
.desc { font-size:1.08rem; color:var(--soft); }
.pills { display:flex; flex-wrap:wrap; gap:6px; margin:10px 0; }
.pills span { background:var(--cream); border-radius:999px; padding:4px 12px; font-size:.92rem; }
.panel { background:var(--card); border:2px solid var(--line); border-radius:18px; padding:6px 18px 12px; margin-top:16px; }
ul, ol { padding-left:22px; } li { margin:4px 0; }
.tip { background:var(--cream); border-radius:18px; padding:10px 18px; margin-top:16px; }
.credit { font-style:italic; color:var(--soft); }
.adj { color:var(--cherry); font-style:italic; }
.al { font-size:.92rem; color:var(--soft); }
.cta { display:block; text-align:center; margin:26px 0 8px; background:var(--teal); color:#fff; text-decoration:none; border-radius:18px; padding:14px; font:600 1.05rem "Fredoka",system-ui,sans-serif; }
.list { list-style:none; padding:0; display:grid; grid-template-columns:repeat(auto-fill,minmax(210px,1fr)); gap:12px; }
.list a { display:block; background:var(--card); border:2px solid var(--line); border-radius:16px; overflow:hidden; color:inherit; text-decoration:none; }
.list img { width:100%; height:auto; aspect-ratio:4/3; object-fit:cover; display:block; background:var(--cream); }
.list span { display:block; padding:8px 12px; font-weight:600; }
footer { margin-top:34px; font-size:.85rem; color:var(--soft); border-top:2px solid var(--line); padding-top:12px; }
footer a { color:var(--teal); }
"""

def _head(title, desc, path, img=None, extra=""):
    t, d = _html.escape(title), _html.escape(desc)
    og = f'<meta property="og:image" content="{SITE}/{img}">' if img else ""
    return f"""<!doctype html>
<html lang="pt-PT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{SITE}{path}">
{og}
<meta name="theme-color" content="#2F8B89">
<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png">
<link rel="apple-touch-icon" href="/icons/apple-touch-icon.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Pacifico&family=Fredoka:wght@500;600&family=Nunito+Sans:wght@400;600;700&display=swap">
<style>{SEO_CSS}</style>
{extra}
<script>window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};</script>
<script defer src="/_vercel/insights/script.js"></script>
</head>
<body><div class="wrap">
<div class="top"><a class="brand" href="/">Doces sem açúcar</a><a class="open" href="/">Abrir o livro</a></div>
"""

FOOT = """<footer>
<p>Do livro <b>Doces sem açúcar — Receitas para a Família</b>, que nasceu no Dia da Alimentação de 2026 na EB João Villaret (Agrupamento de Escolas João Villaret, Loures), com a Saúde Escolar da UCC Loures, ULS Loures-Odivelas.</p>
<p><a href="/receitas/">Todas as receitas</a> · <a href="/">Livro interativo</a> · <a href="/doces-sem-acucar-A4.pdf">Livro em PDF</a></p>
<p>Esta página conta as visitas de forma anónima, sem cookies, só para sabermos quantas pessoas a usam.</p>
</footer>
</div></body></html>
"""

def _title_seo(t):
    return t if "sem açúcar" in t.lower() else f"{t} sem açúcar"

_os.makedirs(_os.path.join(ROOT, "receitas"), exist_ok=True)
for r in recipes:
    path = f"/receitas/{r['id']}/"
    title = f"{_title_seo(r['title'])} · Doces sem açúcar"
    desc = _cut(f"{_plain(r['desc'])} Receita doce sem açúcar adicionado, para fazer em família.")
    ld = {
        "@context": "https://schema.org", "@type": "Recipe", "name": r["title"],
        "image": [f"{SITE}/{r['img']}"], "description": _plain(r["desc"]),
        "recipeCategory": "Sobremesa", "recipeCuisine": "Portuguesa", "inLanguage": "pt-PT",
        "keywords": "sem açúcar, doces saudáveis, receitas para crianças, receitas em família",
        "author": {"@type": "Organization", "name": "Saúde Escolar – UCC Loures, ULS Loures-Odivelas"},
        "recipeIngredient": [_plain(x) for x in r["ingr"]],
        "recipeInstructions": [{"@type": "HowToStep", "text": _plain(x)} for x in r["prep"]],
    }
    if r["meta"].get("Doses"):
        ld["recipeYield"] = r["meta"]["Doses"]
    extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    al = ""
    if r["allerg"]:
        _lab = {"gluten": "glúten", "lactose": "lactose", "ovo": "ovo", "frutos": "frutos secos"}
        def _q(v):
            v = re.sub(r"^Sim\s*", "", v).strip()
            if not v: return ""
            return " " + (v if v.startswith("(") else "(" + v[0].lower() + v[1:] + ")")
        tem = [_lab.get(k, k) + _q(v) for k, v in r["allerg"].items() if v and v != "—"]
        tem = [t.replace("\\*", "*") for t in tem]
        star = any("*" in t for t in tem)
        al = f'<p class="al"><b>Alergénios:</b> {_html.escape(", ".join(tem)) if tem else "não tem glúten, lactose, ovo nem frutos secos"}.' + ('<br>* Sem glúten apenas se a aveia for certificada "sem glúten".' if star else '') + '</p>'
    pills = "".join(f"<span><b>{_html.escape(k)}:</b> {_html.escape(v)}</span>" for k, v in r["meta"].items())
    body = f"""<img class="hero" src="/{r['img']}" alt="Ilustração: {_html.escape(r['title'])}" width="1200" height="690">
<h1>{_html.escape(r['title'])}</h1>
<p class="desc">{r['desc']}</p>
<div class="pills">{pills}</div>
{al}
<div class="panel"><h2>Ingredientes</h2><ul>{''.join(f'<li>{x}</li>' for x in r['ingr'])}</ul></div>
<div class="panel"><h2>Preparação</h2><ol>{''.join(f'<li>{x}</li>' for x in r['prep'])}</ol></div>
<div class="tip"><h2>Dica</h2><p>{r['tip']}</p></div>
{f'<p class="credit">{_html.escape(r["credit"])}</p>' if r['credit'] else ''}
<a class="cta" href="/#{r['id']}">Abrir esta receita no livro interativo ›<br><small>riscar ingredientes, manter o ecrã ligado, dicas das famílias</small></a>
"""
    d = _os.path.join(ROOT, "receitas", r["id"])
    _os.makedirs(d, exist_ok=True)
    open(_os.path.join(d, "index.html"), "w", encoding="utf-8").write(_adj(_head(title, desc, path, r["img"], extra) + body + FOOT))

# lista de todas as receitas
lst = "".join(f'<li><a href="/receitas/{r["id"]}/"><img src="/{r["img"]}" alt="" loading="lazy" width="1200" height="690"><span>{_html.escape(r["title"])}</span></a></li>' for r in recipes)
open(_os.path.join(ROOT, "receitas", "index.html"), "w", encoding="utf-8").write(
    _head("Receitas de doces sem açúcar para a família · Doces sem açúcar",
          f"{len(recipes)} receitas de doces sem açúcar adicionado, adoçadas com fruta: bolos, bolachas, mousses, panquecas e muito mais. Do livro Doces sem açúcar da EB João Villaret e da Saúde Escolar UCC Loures.",
          "/receitas/", "img/capa.jpg")
    + f"""<h1>Receitas de doces sem açúcar</h1>
<p class="desc">{len(recipes)} receitas doces sem açúcar adicionado, adoçadas com fruta, partilhadas por alunos, famílias, professores e profissionais de saúde. Fazem parte do livro <b>Doces sem açúcar — Receitas para a Família</b>, que começou na EB João Villaret no Dia da Alimentação de 2026 e continua a crescer.</p>
<ul class="list">{lst}</ul>
<a class="cta" href="/">Abrir o livro interativo ›<br><small>procurar receitas pelo que tem em casa, filtrar por alergias</small></a>
""" + FOOT)

# sitemap e robots
urls = [SITE + "/", SITE + "/en/", SITE + "/receitas/"] + [f"{SITE}/receitas/{r['id']}/" for r in recipes] + [SITE + "/doces-sem-acucar-A4.pdf"]
open(_os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
open(_os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print("SEO:", len(recipes), "páginas de receitas + lista + sitemap + robots")
