"""Reconhece os ingredientes de cada receita, para a pesquisa "O que tenho em casa?" da página online.

needs(linhas) devolve (obrigatórios, opcionais): listas de grupos; cada grupo é uma lista de
ingredientes alternativos (basta ter um). Os básicos de despensa não contam.
"""
import re

# (nome mostrado, expressões) — os mais específicos primeiro: o texto reconhecido é retirado da linha
VOCAB = [
    ("manteiga de amendoim", [r"manteiga de amendoim"]),
    ("leite de coco", [r"leite de coco"]),
    ("bebida vegetal", [r"bebida vegetal", r"bebida de aveia", r"leite vegetal"]),
    ("farinha de amêndoa", [r"farinha de am[eê]ndoa"]),
    ("farinha de alfarroba", [r"farinha de alfarroba", r"alfarroba"]),
    ("sementes", [r"sementes de (?:girassol|ab[oó]bora|c[aâ]nhamo)"]),
    ("chia", [r"sementes de chia", r"\bchia\b"]),
    ("aveia", [r"farinha de aveia", r"flocos de aveia", r"\baveia\b", r"farelo de aveia"]),
    ("farinha de espelta", [r"farinha de espelta", r"espelta"]),
    ("farinha de trigo", [r"farinha de trigo", r"\bfarinha\b"]),
    ("xarope de tâmara", [r"xarope de t[aâ]mara"]),
    ("xarope de agave", [r"agave"]),
    ("tâmaras", [r"t[aâ]maras?"]),
    ("passas", [r"passas", r"sultanas", r"uvas-passas"]),
    ("alperces secos", [r"alperces?"]),
    ("banana", [r"bananas?"]),
    ("maçã", [r"ma[çc][ãa]s?"]),
    ("abacaxi", [r"abacaxi", r"anan[aá]s"]),
    ("morangos", [r"morangos?"]),
    ("frutos vermelhos", [r"mirtilos?", r"framboesas?"]),
    ("laranja", [r"laranja"]),
    ("limão", [r"lim[aã]o"]),
    ("batata-doce", [r"batata[- ]doce"]),
    ("abóbora", [r"ab[oó]bora"]),
    ("cenoura", [r"cenouras?"]),
    ("beterraba", [r"beterraba"]),
    ("espinafres", [r"espinafres"]),
    ("abacate", [r"abacates?"]),
    ("feijão preto", [r"feij[aã]o preto"]),
    ("óleo de coco", [r"[oó]leo de coco"]),
    ("coco ralado", [r"coco ralado", r"coco em lascas", r"\bcoco\b"]),
    ("ovos", [r"\bovos?\b"]),
    ("iogurte", [r"iogurte", r"skyr"]),
    ("natas", [r"natas"]),
    ("queijo creme", [r"queijo creme"]),
    ("manteiga", [r"manteiga"]),
    ("leite", [r"\bleite\b"]),
    ("chocolate negro", [r"chocolate negro", r"chocolate 9\d%", r"chocolate de culin[aá]ria", r"\bchocolate\b"]),
    ("cacau", [r"cacau"]),
    ("arroz tufado", [r"arroz tufado"]),
    ("massa folhada", [r"massa folhada"]),
    ("base de pizza", [r"base (?:fina )?de pizza"]),
    ("bolachas", [r"bolachas"]),
    ("nozes", [r"\bnozes\b"]),
    ("amêndoas", [r"am[eê]ndoas?", r"miolo de am[eê]ndoa"]),
    ("cajus", [r"cajus?"]),
    ("frutos secos", [r"frutos secos"]),
    ("mel", [r"\bmel\b"]),
    ("azeite", [r"azeite"]),
    ("óleo", [r"[oó]leo vegetal", r"\b[oó]leo\b"]),
    ("café", [r"caf[eé]"]),
    ("psílio", [r"ps[ií]lio"]),
    ("hortelã", [r"hortel[aã]"]),
    ("baunilha", [r"baunilha"]),
    ("noz-moscada", [r"noz-moscada"]),
    # básicos de despensa (não contam para a pesquisa)
    ("_basico", [r"[aá]gua", r"\bsal\b", r"fermento", r"bicarbonato", r"canela", r"curcuma", r"pimenta"]),
]

# um ingrediente pedido pela receita fica resolvido com qualquer um destes
SATISFY = {
    "leite": ["leite", "bebida vegetal"],
    "bebida vegetal": ["bebida vegetal", "leite"],
    "farinha de espelta": ["farinha de espelta", "farinha de trigo"],
    "frutos secos": ["frutos secos", "nozes", "amêndoas", "cajus"],
    "óleo": ["óleo", "azeite", "óleo de coco"],
    "azeite": ["azeite", "óleo de coco", "óleo"],
    "óleo de coco": ["óleo de coco", "azeite", "óleo"],
    "xarope de tâmara": ["xarope de tâmara", "tâmaras", "mel"],
    "xarope de agave": ["xarope de agave", "mel"],
}

OPTIONAL = re.compile(r"opcional|para a forma|para o tabuleiro|para a frigideira|a gosto(?!:)|q\.b\. para", re.I)
DECOR = re.compile(r"para decorar|para polvilhar", re.I)
ALT = re.compile(r"\bou\b|à escolha|, ", re.I)


def parse_line(line):
    t = " " + re.sub(r"<[^>]+>", " ", line).lower() + " "
    t = re.sub(r"\([^)]*a gosto:[^)]*\)", " ", t)
    t = re.sub(r"\(?\d+\s*% (?:de )?cacau(?: ou mais)?\)?", " ", t)  # "(a gosto: mais café…)" não torna a linha opcional
    found = []
    for name, pats in VOCAB:
        for p in pats:
            if re.search(p, t):
                if name not in found:
                    found.append(name)
                t = re.sub(p, " ", t)
    return found


def needs(lines):
    req, opt = [], []
    for line in lines:
        plain = re.sub(r"<[^>]+>", " ", line)
        found = parse_line(plain)
        if not found:
            continue
        optional = bool(OPTIONAL.search(plain)) or (bool(DECOR.search(plain)) and not re.match(r"\s*[\d¼½⅓⅔¾]", plain))
        low = re.sub(r"\(?\d+\s*% (?:de )?cacau(?: ou mais)?\)?", " ", plain.lower())
        is_alt = bool(re.search(r"\bou\b|à escolha", low))
        if is_alt:
            groups = [found]
        else:
            groups = [[f] for f in found]
        for g in groups:
            if "_basico" in g:
                if is_alt:
                    continue  # "água morna ou leite": a água resolve
                g = [x for x in g if x != "_basico"]
                if not g:
                    continue
            dest = opt if optional else req
            if g not in dest:
                dest.append(g)
    opt = [g for g in opt if g not in req]
    return req, opt
