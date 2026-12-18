# Fonte do livro "Doces sem açúcar"

Tudo o que é preciso para refazer as três versões do livro, mantendo o mesmo estilo.
Esta pasta não é publicada no site (ver `.vercelignore` na raiz).

## Onde está cada versão

| Versão | Onde |
| --- | --- |
| Documento editável (fonte do texto) | Claude Docs: https://claude.ai/code/artifact/f3fa9970-6f66-4690-8a29-eb4c9c3833f3 |
| Página online para os pais | https://doces-sem-acucar-jv.vercel.app (publicada pelo Vercel a partir da raiz deste repositório) |
| PDF A4 | gerado com `livro.py` |
| Livrinho A5 para imprimir em casa | gerado com `livro.py ... a5` + `impor.py` |
| Formulário "Experimentei esta receita!" (dicas das famílias) | criado com `formulario-sugestoes.gs`; respostas no separador "Sugestões" da mesma folha; a coluna "Publicar" = sim faz a dica aparecer na página (separador "Sugestões publicadas", publicado na Web em CSV; links em `SUG_FORM` e `SUG_CSV` no gen_web.py) |
| Formulário "Partilhe a sua receita" | https://forms.gle/4NQwqCLPMVdaoxg66 (conta Google da escola; respostas na folha "Receitas recebidas — Doces sem açúcar") |

Regra combinada: **sempre que o livro muda, atualizam-se as três versões** (A4, livrinho A5 e página online). Os dois PDFs também se descarregam na página online (secção "Imprimir o livro"), por isso copiam-se sempre para a raiz.

## Como atualizar

1. Editar o documento no Claude Docs (receitas novas: secção `## Receitas`, uma `###` por receita; acrescentar também ao índice e à tabela de alergénios).
2. Exportar o documento em Markdown e guardar como `livro.md` nesta pasta.
3. Para uma receita nova: criar `<nome>.py` a partir de um dos scripts de ilustração (ex.: `tiramisu.py`), gerar `<nome>-retro.png`,
   e acrescentar a entrada em `IMAGES` (livro.py) e em `IMG` (gen_web.py), com a cor de fundo.
4. Gerar:
   ```
   python3 fit.py <pasta> livro.md "Doces sem açúcar - Receitas para a Família.pdf"   # A4; encolhe a ilustração de quem passar de uma página
   python3 livro.py <pasta> livro.md a5.pdf a5
   python3 impor.py a5.pdf "Doces sem açúcar - Livrinho A5 para imprimir.pdf"
   cp "Doces sem açúcar - Receitas para a Família.pdf" ../doces-sem-acucar-A4.pdf
   cp "Doces sem açúcar - Livrinho A5 para imprimir.pdf" ../doces-sem-acucar-livrinho-A5.pdf
   python3 gen_web.py <pasta> livro.md ../index.html   # depois dos PDFs: mostra o tamanho de cada um
   ```
   Para o site, copiar também as ilustrações novas para `../img/` em JPG (1200 px, qualidade 84).
   O ícone da app (queque retro) gera-se com `python3 icone.py <pasta> ../icons`; o `manifest.webmanifest` na raiz dá o nome "Doces" e as cores quando os pais põem o site no ecrã do telemóvel.
   A pesquisa "O que tenho em casa?" da página online usa `ingredientes.py`: reconhece os ingredientes de cada receita
   (alternativas com "ou", opcionais, básicos de despensa). Se aparecer um ingrediente novo, acrescentá-lo a `VOCAB`.
5. Fazer commit e push: o Vercel publica sozinho.

Verificar sempre: cada receita cabe numa página no A4 (`.long` reduz a imagem quando há mais de 9 ingredientes);
o A5 tem de ter um número de páginas múltiplo de 4 (ajustar a página "As nossas notas" se for preciso);
os códigos QR leem os links certos.

## Requisitos

- Python 3 com `cairosvg`, `weasyprint`, `markdown`, `pypdf`, `Pillow`, `qrcode`.
- Fontes (licença OFL) em `fontes-letra/`: copiar para `~/.fonts/` e correr `fc-cache -f`.

## Estilo e critérios

- Ilustrações retro anos 60 (`retro.py`): sol de raios, fundo às bolinhas, toalha aos quadrados vermelhos, etiqueta creme com título em Pacifico e subtítulo em Fredoka. Cada receita tem uma cor de fundo própria.
- Formato de cada receita: descrição curta; Tempo · Forno · Doses; Ingredientes; Preparação numerada; Dica; crédito em itálico no fim, quando há.
- Adoça-se com fruta; mel e xaropes naturais (tâmara, ácer) só com moderação. Sem açúcar, adoçantes nem xilitol.
- Cacau sempre "100%, sem açúcar"; chocolate negro 70% ou mais; bebidas vegetais "sem açúcar".
- Assinalar glúten (espelta tem glúten; aveia só sem glúten se certificada), lactose, ovo e frutos secos.
- Receitas de alunos: "Adaptado da receita de <nome>, <turma>", com nota sobre o que foi mudado.

## Versão em inglês (só online, em /en/)

- `livro_en.md` é a tradução de `livro.md`, com as mesmas receitas pela mesma ordem (o gerador confirma).
- `en_site.py` tem os textos da interface em inglês e os nomes dos ingredientes da pesquisa.
- Sempre que entrar ou mudar uma receita, atualizar também `livro_en.md` e gerar as duas páginas:
  `python3 gen_web.py $W livro.md $R/index.html`
  `LANG_SITE=en EN_MD=$W/livro_en.md python3 gen_web.py $W livro.md $R/en/index.html`

## Receitas novas (etiqueta "Nova" e linha de novidades)

- Ao juntar uma receita, acrescentar em `gen_web.py`, no dicionário `NOVAS`, o id da receita e a data de entrada, por exemplo `"bolo-de-laranja": "2027-01-10",`.
- Durante 35 dias a receita aparece com a etiqueta "Nova", no filtro "✨ Novas" e numa linha discreta no topo da página (que cada pessoa pode fechar). Depois desaparece sozinha.
