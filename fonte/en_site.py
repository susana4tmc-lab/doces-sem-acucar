"""English layer for the online book: parses livro_en.md and translates the page's interface.

The Portuguese book (livro.md) stays the source: recipe order, ids, images, allergen logic and the
ingredient search all come from it. livro_en.md must have the same recipes, in the same order.
"""
import re

PLABEL = {
    "ovos": "eggs", "aveia": "oats", "banana": "banana", "azeite": "olive oil", "cacau": "cocoa",
    "mel": "honey", "tâmaras": "dates", "óleo de coco": "coconut oil", "chocolate negro": "dark chocolate",
    "iogurte": "yoghurt", "baunilha": "vanilla", "bebida vegetal": "plant-based drink",
    "farinha de trigo": "wheat flour", "maçã": "apple", "nozes": "walnuts", "amêndoas": "almonds",
    "frutos secos": "nuts", "leite": "milk", "limão": "lemon", "manteiga": "butter", "morangos": "strawberries",
    "cenoura": "carrot", "coco ralado": "desiccated coconut", "frutos vermelhos": "berries", "passas": "raisins",
    "xarope de tâmara": "date syrup", "abacate": "avocado", "farinha de amêndoa": "almond flour",
    "farinha de espelta": "spelt flour", "laranja": "orange", "leite de coco": "coconut milk",
    "manteiga de amendoim": "peanut butter", "natas": "cream", "abacaxi": "pineapple", "abóbora": "pumpkin",
    "alperces secos": "dried apricots", "arroz tufado": "puffed rice", "base de pizza": "pizza base",
    "batata-doce": "sweet potato", "beterraba": "beetroot", "bolachas": "biscuits", "café": "coffee",
    "chia": "chia seeds", "espinafres": "spinach", "farinha de alfarroba": "carob flour",
    "feijão preto": "black beans", "hortelã": "mint", "massa folhada": "puff pastry", "noz-moscada": "nutmeg",
    "psílio": "psyllium", "queijo creme": "cream cheese", "sementes": "seeds", "xarope de agave": "agave syrup",
    "cajus": "cashews", "óleo": "vegetable oil",
}


def items(block):
    return [re.sub(r"^\s*(?:-|\d+\.)\s+", "", l).strip() for l in block.strip().split("\n") if l.strip()]


def parse(src, inline, md):
    """Returns (recipes, chapters, allergen table rows) from livro_en.md."""
    parts = re.split(r"^## ", src, flags=re.M)
    sections = [(p.partition("\n")[0].strip(), p.partition("\n")[2].strip()) for p in parts[1:]]
    allerg = []
    m = re.search(r"\| Recipe \| Gluten.*?\n\| ---.*?\n((?:\|.*\n?)+)", src)
    if m:
        for row in m.group(1).strip().split("\n"):
            c = [x.strip() for x in row.strip("|").split("|")]
            allerg.append({"gluten": c[1], "lactose": c[2], "ovo": c[3], "frutos": c[4]})
    recipes, chapters = [], []
    for title, body in sections:
        if title == "Contents":
            continue
        if title == "Recipes":
            for rp in re.split(r"^### ", body, flags=re.M)[1:]:
                rt, _, rb = rp.partition("\n")
                mm = re.search(r"\*\*Ingredients\*\*(.*?)\*\*Method\*\*(.*?)\*\*Tip:\*\*(.*)$", rb, re.S)
                assert mm, rt
                intro = rb[: rb.find("**Ingredients**")].strip()
                meta_line = next((l for l in intro.split("\n\n") if l.startswith("**Time")), "")
                desc = "\n\n".join(l for l in intro.split("\n\n") if not l.startswith("**Time"))
                meta = {}
                for it in meta_line.split("·"):
                    k, _, v = it.partition(":**")
                    if v:
                        meta[k.replace("**", "").strip()] = v.strip()
                rest = mm.group(3).strip()
                credit = ""
                cm = re.search(r"\n\s*\*([^*\n]+)\*\s*$", rest)
                if cm:  # same rule as the Portuguese page: the last italic line is the credit
                    credit, rest = cm.group(1), rest[: cm.start()].strip()
                tip = rest[:1].upper() + rest[1:]
                recipes.append({
                    "title": rt.strip(), "desc": inline(desc), "meta": meta,
                    "ingr": [inline(x) for x in items(mm.group(1))],
                    "prep": [inline(x) for x in items(mm.group(2))],
                    "tip": inline(tip), "credit": credit, "time": meta.get("Time", ""),
                })
        else:
            chapters.append({"title": title, "html": md(body)})
    return recipes, chapters, allerg


# Interface text: (Portuguese, English). Each Portuguese string must appear in the page template.
UI = [
    ('<html lang="pt">', '<html lang="en">'),
    ('<title>Doces sem açúcar — Receitas para a Família</title>', '<title>Sugar-free treats — Recipes for the Family</title>'),
    ('content="Livro gratuito de receitas de doces sem açúcar para a família: bolos, bolachas e sobremesas adoçados com fruta. EB João Villaret e Saúde Escolar UCC Loures."',
     'content="Free book of sugar-free treats for the family: cakes, biscuits and desserts sweetened with fruit. EB João Villaret school and School Health, UCC Loures (Portugal)."'),
    ('<link rel="canonical" href="https://doces-sem-acucar-jv.vercel.app/">', '<link rel="canonical" href="https://doces-sem-acucar-jv.vercel.app/en/">\n<link rel="alternate" hreflang="pt" href="https://doces-sem-acucar-jv.vercel.app/">'),
    ('<meta property="og:title" content="Doces sem açúcar — Receitas para a Família">', '<meta property="og:title" content="Sugar-free treats — Recipes for the Family">'),
    ('<meta property="og:description" content="Livro gratuito de receitas de doces sem açúcar para a família, adoçadas com fruta.">', '<meta property="og:description" content="Free book of sugar-free treats for the family, sweetened with fruit.">'),
    ('href="icons/', 'href="/icons/'),
    ('href="manifest.webmanifest"', 'href="/manifest.webmanifest"'),
    ('<a class="brand" href="#">Doces sem açúcar</a>', '<a class="brand" href="#">Sugar-free treats</a>'),
    ('<a class="lang" id="lang" href="/en/" hreflang="en" lang="en" aria-label="English version">EN</a>',
     '<a class="lang" id="lang" href="/" hreflang="pt" lang="pt" aria-label="Versão em português">PT</a>'),
    ('‹ Receitas</button>', '‹ Recipes</button>'),
    ('<h1>Doces sem açúcar — Receitas para a Família</h1><p>Receitas de doces sem açúcar adicionado, adoçadas com fruta, da EB João Villaret e da Saúde Escolar UCC Loures.</p>',
     '<h1>Sugar-free treats — Recipes for the Family</h1><p>Treats with no added sugar, sweetened with fruit, from EB João Villaret school and School Health, UCC Loures.</p>'),
    ('[["todas", "Todas"], ["gluten", "Sem glúten"], ["lactose", "Sem lactose"], ["ovo", "Sem ovo"], ["frutos", "Sem frutos secos"], ["forno", "Sem forno"]]',
     '[["todas", "All"], ["gluten", "Gluten-free"], ["lactose", "Lactose-free"], ["ovo", "Egg-free"], ["frutos", "Nut-free"], ["forno", "No oven"]]'),
    ('const ALN = { gluten: "Glúten", lactose: "Lactose", ovo: "Ovo", frutos: "Frutos secos" };',
     'const ALN = { gluten: "Gluten", lactose: "Lactose", ovo: "Egg", frutos: "Nuts" };'),
    ('`<span class="res ok">Tem tudo!</span>`', '`<span class="res ok">You have it all!</span>`'),
    ('`<span class="res miss">Falta: ${esc(info.missing.map(g => g.map(L).join(" ou ")).join(", "))}</span>`',
     '`<span class="res miss">Missing: ${esc(info.missing.map(g => g.map(L).join(" or ")).join(", "))}</span>`'),
    ('>Nenhum ingrediente com esse nome no livro.</span>', '>No ingredient with that name in the book.</span>'),
    ('chipsOpen ? "Mostrar menos" : "Ver todos os ingredientes"', 'chipsOpen ? "Show fewer" : "See all ingredients"'),
    ('count.textContent = `${pool.length} de ${DATA.recipes.length}`;', 'count.textContent = `${pool.length} of ${DATA.recipes.length}`;'),
    ('`<p class="empty">Nenhuma receita com este filtro.</p>`', '`<p class="empty">No recipes with this filter.</p>`'),
    ('count.textContent = `${scored.length} receita${scored.length === 1 ? "" : "s"}`;', 'count.textContent = `${scored.length} recipe${scored.length === 1 ? "" : "s"}`;'),
    ('<p class="grouphead">Pode fazer já</p>', '<p class="grouphead">You can make these now</p>'),
    ('<p class="grouphead">Falta só um ou dois ingredientes</p>', '<p class="grouphead">Just one or two ingredients missing</p>'),
    ('`<p class="empty">Ainda não há receitas com estes ingredientes. Experimente juntar mais alguns, como ovos, banana ou aveia.</p>`',
     '`<p class="empty">No recipes with these ingredients yet. Try adding a few more, such as eggs, banana or oats.</p>`'),
    ('<div class="badge"><h1>Doces sem açúcar</h1><p>Receitas para a família</p></div>', '<div class="badge"><h1>Sugar-free treats</h1><p>Recipes for the family</p></div>'),
    ('<div class="ribbon">a fruta adoça, com casca e tudo!</div>', '<div class="ribbon">fruit sweetens, skin and all!</div>'),
    ('<p class="sub">Dia da Alimentação 2026 · EB João Villaret · Saúde Escolar UCC Loures</p>', '<p class="sub">Food Day 2026 · EB João Villaret · School Health UCC Loures</p>'),
    ('<b>Ter o livro no telemóvel</b><small>Fica com um ícone no ecrã, como uma aplicação</small>', '<b>Get the book on your phone</b><small>It gets an icon on your screen, like an app</small>'),
    ('id="instbtn" hidden>Instalar agora</button>', 'id="instbtn" hidden>Install now</button>'),
    ('''            <li>Abrir esta página no <b>Chrome</b>.</li>
            <li>Tocar nos <b>três pontinhos ⋮</b>, no canto de cima, à direita.</li>
            <li>Tocar em <b>Adicionar ao ecrã principal</b> (ou <b>Instalar aplicação</b>).</li>
            <li>Confirmar em <b>Adicionar</b> ou <b>Instalar</b>.</li>''',
     '''            <li>Open this page in <b>Chrome</b>.</li>
            <li>Tap the <b>three dots ⋮</b>, in the top right corner.</li>
            <li>Tap <b>Add to Home screen</b> (or <b>Install app</b>).</li>
            <li>Confirm with <b>Add</b> or <b>Install</b>.</li>'''),
    ('''            <li>Abrir esta página no <b>Safari</b>.</li>
            <li>Tocar no botão <b>Partilhar</b> <span class="shr" aria-hidden="true">⬆︎</span> (o quadrado com uma seta para cima, em baixo ou junto ao endereço; se não o vir, tocar primeiro em <b>⋯</b>).</li>
            <li>Descer na lista e tocar em <b>Adicionar ao ecrã principal</b>.</li>
            <li>Tocar em <b>Adicionar</b>, no canto de cima.</li>''',
     '''            <li>Open this page in <b>Safari</b>.</li>
            <li>Tap the <b>Share</b> button <span class="shr" aria-hidden="true">⬆︎</span> (the square with an arrow pointing up, at the bottom or next to the address; if you can't see it, tap <b>⋯</b> first).</li>
            <li>Scroll down the list and tap <b>Add to Home Screen</b>.</li>
            <li>Tap <b>Add</b>, in the top corner.</li>'''),
    ('<p class="inst-note"><b>Abriu o link no WhatsApp, Facebook ou Instagram?</b> Aí não dá para instalar. Toque nos três pontinhos e escolha <b>Abrir no navegador</b> (ou <b>Abrir no Safari</b>, no iPhone), e depois siga os passos.</p>',
     '<p class="inst-note"><b>Did you open the link in WhatsApp, Facebook or Instagram?</b> You can\'t install it from there. Tap the three dots and choose <b>Open in browser</b> (or <b>Open in Safari</b>, on iPhone), then follow the steps.</p>'),
    ('<h2 id="h-tenho">O que tenho em casa?</h2>', '<h2 id="h-tenho">What do I have at home?</h2>'),
    ('<p class="lead">Escolha os ingredientes que tem e vemos que receitas pode fazer.</p>', '<p class="lead">Pick the ingredients you have and we\'ll show you which recipes you can make.</p>'),
    ('placeholder="Procurar ingrediente (ex.: banana)"', 'placeholder="Search for an ingredient (e.g. banana)"'),
    ('id="clear" hidden>Limpar</button>', 'id="clear" hidden>Clear</button>'),
    ('<p><b>Ainda não tem nada em casa?</b> Comece por este kit: bananas bem maduras, tâmaras, cacau 100% sem açúcar, flocos de aveia e canela. Com ovos, leite, farinha e azeite, já dá para várias receitas.</p>',
     '<p><b>Nothing at home yet?</b> Start with this kit: very ripe bananas, dates, 100% unsweetened cocoa, oat flakes and cinnamon. With eggs, milk, flour and olive oil, you can already make several recipes.</p>'),
    ('<button type="button" id="kit">Ver o que se faz com o kit</button>', '<button type="button" id="kit">See what you can make with the kit</button>'),
    ('aria-label="Ingredientes"></div>', 'aria-label="Ingredients"></div>'),
    ('<small class="note">Contamos que tem água, sal, fermento e canela. O leite e a bebida vegetal trocam-se, tal como o azeite e o óleo de coco.</small>',
     '<small class="note">We assume you have water, salt, baking powder and cinnamon. Milk and plant-based drink can be swapped, as can olive oil and coconut oil.</small>'),
    ('<div class="sechead"><h2 id="h-rec">Receitas</h2>', '<div class="sechead"><h2 id="h-rec">Recipes</h2>'),
    ('aria-label="Filtrar receitas"', 'aria-label="Filter recipes"'),
    ('hidden>Inclui receitas com aveia: usar aveia certificada sem glúten.</p>', 'hidden>Includes recipes with oats: use certified gluten-free oats.</p>'),
    ('<h2 id="h-print">Imprimir o livro</h2>\n    <p>Estes ficheiros estão sempre na versão mais recente do livro.</p>',
     '<h2 id="h-print">Print the book</h2>\n    <p>The printable book is in Portuguese. These files always have the latest version.</p>'),
    ('<a href="doces-sem-acucar-A4.pdf" download data-track="/download/livro-a4"><b>Livro completo</b><small>PDF em A4 · ${PDF_A4}</small></a>',
     '<a href="/doces-sem-acucar-A4.pdf" download data-track="/en/download/livro-a4"><b>Full book (Portuguese)</b><small>A4 PDF · ${PDF_A4}</small></a>'),
    ('<a href="doces-sem-acucar-livrinho-A5.pdf" download data-track="/download/livrinho-a5"><b>Livrinho para imprimir em casa</b><small>PDF em A4 deitado, para dobrar ao meio · ${PDF_A5}</small></a>',
     '<a href="/doces-sem-acucar-livrinho-A5.pdf" download data-track="/en/download/livrinho-a5"><b>Booklet to print at home (Portuguese)</b><small>Landscape A4 PDF, to fold in half · ${PDF_A5}</small></a>'),
    ('<p class="howto">Para o livrinho: imprimir em frente e verso, virando pela margem curta. Depois, empilhar as folhas pela ordem, dobrar ao meio e agrafar na dobra.</p>',
     '<p class="howto">For the booklet: print double-sided, flipping on the short edge. Then stack the sheets in order, fold in half and staple along the fold.</p>'),
    ('<div><h2>Tem uma receita sem açúcar?</h2>\n    <p>Partilhe-a connosco. A equipa de Saúde Escolar lê todas as receitas e algumas entram na próxima edição do livro.</p></div>\n    <a class="cta" href="${FORM}" target="_blank" rel="noopener">Partilhar a minha receita</a>',
     '<div><h2>Do you have a sugar-free recipe?</h2>\n    <p>Share it with us. The School Health team reads every recipe and some go into the next edition of the book. The form is in Portuguese, but you can write in English.</p></div>\n    <a class="cta" href="${FORM}" target="_blank" rel="noopener">Share my recipe</a>'),
    ('<div class="sechead"><h2 id="h-ler">Para saber mais</h2></div>', '<div class="sechead"><h2 id="h-ler">Find out more</h2></div>'),
    ('<img src="img/contracapa.jpg" alt="Obrigado! Um livro feito em parceria: Agrupamento de Escolas João Villaret, Associação de Pais e UCC Loures.">',
     '<img src="/img/contracapa.jpg" alt="Thank you! A book made in partnership: João Villaret School Group, Parents\' Association and UCC Loures.">'),
    ('''    <p><b>Ideia, conceção e desenvolvimento do livro e da aplicação:</b><br>
    Enf.ª Susana Ferreira, Enfermeira Especialista em Enfermagem Comunitária, na área de Enfermagem de Saúde Familiar | Saúde Escolar – UCC Loures, ULS Loures-Odivelas</p>
    <p><b>Colaboração na recolha das receitas das turmas participantes (2026/2027):</b><br>
    Professoras Ana Galhardas e Elisa Gouveia – Agrupamento de Escolas João Villaret</p>
    <p class="privacy"><a href="/receitas/">Lista de todas as receitas</a></p>
    <p class="privacy">Esta página conta as visitas de forma anónima, sem cookies, só para sabermos quantas pessoas a usam.</p>''',
     '''    <p><b>Idea, design and development of the book and the app:</b><br>
    Nurse Susana Ferreira, Specialist Nurse in Community Nursing, Family Health Nursing | School Health – UCC Loures, ULS Loures-Odivelas</p>
    <p><b>Collaboration in collecting recipes from the participating classes (2026/2027):</b><br>
    Teachers Ana Galhardas and Elisa Gouveia – João Villaret School Group</p>
    <p class="privacy">This page counts visits anonymously, with no cookies, just so we know how many people use it.</p>'''),
    ('"Este telemóvel não permite manter o ecrã ligado a partir desta página."', '"This phone doesn\'t allow this page to keep the screen on."'),
    ('alt="Ilustração: ${esc(r.title)}"', 'alt="Illustration: ${esc(r.title)}"'),
    ('aria-label="Alergénios"', 'aria-label="Allergens"'),
    ('(v === "Sim" ? "" : ": " + esc(v)) : "Sem " + l.toLowerCase()}', '(v === "Yes" ? "" : ": " + esc(v)) : "No " + l.toLowerCase()}'),
    ('<h2>Ingredientes</h2><p class="hint">Toque para riscar o que já juntou.</p>', '<h2>Ingredients</h2><p class="hint">Tap to tick off what you\'ve got ready.</p>'),
    ('<h2>Preparação</h2>', '<h2>Method</h2>'),
    ('<div class="tip"><strong>Dica</strong>', '<div class="tip"><strong>Tip</strong>'),
    ('<h2 id="h-fam">💬 Dicas das famílias</h2>', '<h2 id="h-fam">💬 Tips from families</h2>'),
    ('rel="noopener">Experimentei! Tenho uma sugestão</a>', 'rel="noopener">I tried it! I have a suggestion</a>'),
    ('>Manter o ecrã ligado</button>', '>Keep the screen on</button>'),
    ('id="clear">Limpar ingredientes riscados</button>', 'id="clear">Clear ticked ingredients</button>'),
    ('id="print">Imprimir esta receita</button>', 'id="print">Print this recipe</button>'),
    ('rel="noopener">Partilhar uma receita da minha família ›</a>', 'rel="noopener">Share a recipe from my family ›</a>'),
    ('aria-label="Outras receitas"', 'aria-label="Other recipes"'),
    ('<small>‹ Anterior</small>', '<small>‹ Previous</small>'),
    ('<small>Seguinte ›</small>', '<small>Next ›</small>'),
    ('(r || c).title + " · Doces sem açúcar"; else document.title = "Doces sem açúcar — Receitas para a Família";',
     '(r || c).title + " · Sugar-free treats"; else document.title = "Sugar-free treats — Recipes for the Family";'),
    ('FILTERS.splice(1, 0, ["novas", "✨ Novas"]);', 'FILTERS.splice(1, 0, ["novas", "✨ New"]);'),
    ('<b>${n === 1 ? "1 receita nova" : n + " receitas novas"}</b>', '<b>${n === 1 ? "1 new recipe" : n + " new recipes"}</b>'),
    ('aria-label="Fechar novidades"', 'aria-label="Close news"'),
    ('`<span class="nova">Nova</span>`', '`<span class="nova">New</span>`'),
]
