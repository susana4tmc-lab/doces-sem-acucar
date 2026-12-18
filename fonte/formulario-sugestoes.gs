/**
 * Cria o formulário "Experimentei esta receita!" do livro Doces sem açúcar
 * e liga-o à folha que já existe ("Receitas recebidas — Doces sem açúcar"):
 *   - separador "Sugestões": as respostas, com uma coluna "Publicar" (sim/não), só para si;
 *   - separador "Sugestões publicadas": preenche-se sozinho com as dicas marcadas "sim"
 *     (só receita, dica e nome escolhido). É este separador que a página online lê.
 *
 * Como usar (com a conta Google da escola):
 * 1. Abra https://script.google.com e carregue em "Novo projeto".
 * 2. Apague o que lá estiver, cole este código todo e guarde (ícone da disquete).
 * 3. Em cima, escolha a função "criarFormularioSugestoes" e carregue em "Executar".
 * 4. Autorize o acesso quando o Google pedir (é a sua própria conta).
 * 5. Abra "Registo de execução" (em baixo) e copie o link que começa por "LINK PARA A PÁGINA".
 */
function criarFormularioSugestoes() {
  const NOME_FOLHA = 'Receitas recebidas — Doces sem açúcar';
  const ficheiros = DriveApp.getFilesByName(NOME_FOLHA);
  if (!ficheiros.hasNext()) {
    throw new Error('Não encontrei a folha "' + NOME_FOLHA + '" nesta conta. Confirme que está na conta da escola.');
  }
  const ss = SpreadsheetApp.open(ficheiros.next());

  // --- Formulário ---
  const form = FormApp.create('Experimentei esta receita!');
  form.setDescription(
    'Fez uma receita do livro "Doces sem açúcar"? Conte-nos como correu!\n\n' +
    'A equipa de Saúde Escolar lê todas as dicas. Algumas são publicadas na página do livro, ' +
    'junto à receita, na secção "Dicas das famílias".\n\n' +
    'Não é preciso conta Google para responder.'
  );
  form.setCollectEmail(false);
  form.setAllowResponseEdits(false);
  form.setShowLinkToRespondAgain(true);
  form.setConfirmationMessage(
    'Obrigado pela vossa dica! A equipa de Saúde Escolar vai lê-la com atenção. ' +
    'Se for escolhida, aparece na página do livro, junto à receita.'
  );
  try { form.setRequireLogin(false); } catch (e) { /* só existe em contas Google Workspace */ }

  const receita = form.addTextItem()
    .setTitle('Receita')
    .setHelpText('Já vem preenchido quando carrega no botão "Experimentei!" da receita.')
    .setRequired(true);

  const gostaram = form.addMultipleChoiceItem();
  gostaram.setTitle('Lá em casa, gostaram?')
    .setChoices([
      gostaram.createChoice('Adoraram'),
      gostaram.createChoice('Gostaram'),
      gostaram.createChoice('Mais ou menos'),
      gostaram.createChoice('Não gostaram')
    ]);

  form.addParagraphTextItem()
    .setTitle('A vossa dica ou sugestão')
    .setHelpText('Por exemplo: o que mudaram, um truque para correr bem, com que fruta ficou melhor.')
    .setRequired(true);

  const ident = form.addMultipleChoiceItem();
  ident.setTitle('Se a dica for publicada, como quer ser identificado?')
    .setChoices([
      ident.createChoice('Com o nome que indico abaixo'),
      ident.createChoice('Sem nome (dica anónima)')
    ])
    .setRequired(true);

  form.addTextItem()
    .setTitle('Nome a publicar')
    .setHelpText('Por exemplo: "Família do Tomás, 6.º D". Não indique apelidos nem dados de saúde das crianças.');

  const consent = form.addCheckboxItem();
  consent.setTitle('Autorização')
    .setChoices([consent.createChoice(
      'Autorizo que esta dica seja publicada, eventualmente resumida, na página e no livro "Doces sem açúcar".')])
    .setRequired(true);

  // --- Respostas na folha que já existe ---
  form.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());
  SpreadsheetApp.flush();
  Utilities.sleep(4000);

  let sh = null;
  for (let i = 0; i < 5 && !sh; i++) {
    sh = ss.getSheets().find(s => (s.getFormUrl() || '').indexOf(form.getId()) >= 0) || null;
    if (!sh) { Utilities.sleep(2000); SpreadsheetApp.flush(); }
  }
  if (!sh) throw new Error('O formulário foi criado, mas não encontrei o separador das respostas. Tente executar outra vez.');
  sh.setName('Sugestões');

  // Coluna "Publicar" (sim/não), a seguir às perguntas
  const cab = sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0];
  const colPub = cab.length + 1;
  sh.getRange(1, colPub).setValue('Publicar').setFontWeight('bold').setBackground('#F9EEDA');
  sh.getRange(2, colPub, 999, 1).setDataValidation(
    SpreadsheetApp.newDataValidation().requireValueInList(['sim', 'não'], true).setAllowInvalid(false).build());

  const letra = n => { let s = ''; while (n > 0) { const m = (n - 1) % 26; s = String.fromCharCode(65 + m) + s; n = Math.floor((n - 1) / 26); } return s; };
  const col = titulo => letra(cab.indexOf(titulo) + 1);
  const R = col('Receita'), D = col('A vossa dica ou sugestão'),
        I = col('Se a dica for publicada, como quer ser identificado?'), N = col('Nome a publicar'), P = letra(colPub);
  const ref = c => "'Sugestões'!" + c + '2:' + c;

  // --- Separador que a página lê ---
  let pub = ss.getSheetByName('Sugestões publicadas');
  if (!pub) pub = ss.insertSheet('Sugestões publicadas');
  pub.clear();
  pub.getRange('A1:C1').setValues([['Receita', 'Dica', 'Nome']]).setFontWeight('bold');
  // Folhas em português usam ";" entre argumentos e "\\" entre colunas de uma matriz
  const pt = /^(pt|es|fr|it|de|nl)/.test(ss.getSpreadsheetLocale());
  const a = pt ? ';' : ',', c = pt ? '\\' : ',';
  pub.getRange('A2').setFormula(
    '=IFERROR(FILTER({' + ref(R) + c + ref(D) + c + 'ARRAYFORMULA(IF(' + ref(I) + '="Com o nome que indico abaixo"' + a + ref(N) + a + '""))}' + a +
    'LOWER(TRIM(' + ref(P) + '))="sim")' + a + '"")');
  pub.getRange('E1').setValue('Este separador preenche-se sozinho. Não escreva aqui: marque "sim" na coluna Publicar do separador Sugestões.');

  // --- Links ---
  const preenchido = form.createResponse()
    .withItemResponse(receita.createResponse('RECEITA'))
    .toPrefilledUrl();
  let curto = form.getPublishedUrl();
  try { curto = form.shortenFormUrl(curto); } catch (e) {}

  Logger.log('Formulário criado!');
  Logger.log('LINK PARA A PÁGINA (copie e envie ao Claude): ' + preenchido);
  Logger.log('Formulário para partilhar: ' + curto);
  Logger.log('Editar o formulário (para pôr o banner): ' + form.getEditUrl());
  Logger.log('Folha das respostas: ' + ss.getUrl());
  Logger.log('Falta só: na folha, Ficheiro > Partilhar > Publicar na Web > escolher o separador "Sugestões publicadas" e "Valores separados por vírgulas (.csv)" > Publicar. Copie esse link e envie-o também.');
}
