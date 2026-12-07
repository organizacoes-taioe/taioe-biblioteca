# Notas do tradutor: Concílio de Toledo XVI (693), a profissão de fé

## Texto de base
- Base: Mansi, *Sacrorum conciliorum nova et amplissima collectio*, t. XII (Florença, 1766; o exemplar de
  archive.org `sacrorumconcilio0012vari` é a reimpressão de H. Welter, Paris), col. 64-68, transcrito das imagens das
  páginas, coluna a coluna (folhas 45 a 47 da imagem). Conferido com a *Collectio canonum Ecclesiae Hispanae* em Migne,
  *Patrologia Latina*, t. 84 (Paris, 1850), col. 531-536 (archive.org `patrologiaecursu0084mign`, folhas 273 a 275), que
  segue a edição de Loaysa e Aguirre. A comparação foi feita por script (palavra a palavra, com as grafias normalizadas)
  contra o OCR de Migne e contra o OCR independente de Mansi, e cada divergência foi decidida na imagem.
- Recorte: o concílio, reunido em Toledo em 2 de maio de 693 (59 bispos, na basílica de São Pedro e São Paulo), abre com
  o *tomus* do rei Égica, datado de 25 de abril, e responde com esta profissão de fé, que precede os treze capítulos
  disciplinares (contra os judeus, os idólatras, etc.) e as assinaturas. Entra tudo o que é a resposta dos Padres e a
  profissão: de «Reserato igitur tomo…» (col. 64) a «…decretis capitulis definiamus» (col. 68), que a fecha e anuncia
  os capítulos. É o texto que o Denzinger-Hünermann recorta em 568-575. Ficam de fora o *tomus* do rei (col. 61-64), os
  capítulos e as assinaturas.
- Mansi imprime a profissão em dois parágrafos corridos; foi dividida em 21 blocos, nos pontos em que o tema muda
  (a Trindade, o Filho e a Virgem, as duas vontades, a paixão e a ressurreição, o juízo e a Igreja). Não há numeração
  própria nem marcas `{§ n}`. Cita-se pelas colunas de Mansi (ou pela divisão do DH).
- Grafia modernizada (i no lugar de j, ae no lugar de æ, «et» no lugar de «&»); mantida a de Mansi em *nunquam*,
  *numquam*, *numquid*, *extitisse*, *existit*, *enunciari*. Pontuação e maiúsculas de Mansi, exceto nomes divinos.
  Ficaram de fora as notas marginais e os asteriscos de variantes de Mansi.

## Correções no texto de Mansi (todas pelo OCR de Migne e pelo sentido, e vistas na imagem)
- *immutabilem imperfectumque Filium* (bloco 8, col. 65): Mansi imprime *immutabilem*, que contradiz a frase («de um Pai
  imutável e perfeito, nem convinha que nascesse um Filho imutável e imperfeito»). Corrigido para *mutabilem*, como em
  Migne (conferido de novo nas duas imagens: Mansi col. 65 traz *immutabilem*, Migne col. 532 traz *mutabilem*). A emenda se mantém porque o contexto a exige sem dúvida: a frase nega que conviesse nascer de um Pai imutável e perfeito um Filho «imutável e imperfeito», o que é absurdo (e a mesma ideia vem na frase anterior, «nada imperfeito e mutável»). Muda o sentido de uma frase inteira. Decisão no `revisao-toledo-xvi.json`.
- *evangelio teste enixus, cui ait* (bloco 11, col. 65): *cui* é erro (não há a quem o Verbo «diga»); lido *qui ait*, como
  em Migne («o Evangelho, que diz»). Migne acrescenta *est* depois de *enixus*, que Mansi não tem e ficou de fora.
- *accommodans effectum* (bloco 12, col. 65): lido *affectum* («dando o seu afeto»), como Migne e como a própria margem
  de Mansi, que dá *affectum* como variante; *effectum* repetiria *effectu* da oração seguinte.
- *neque Filius sine Spiritu sancto subsisteret* (bloco 8, col. 65): em Mansi a oração vem repetida (*neque Filius sine
  Spiritu sancto subsisteret, neque Filius sine sancto Spiritu cum Patre aliquando regnaret*); o primeiro membro é
  repetição de composição e foi tirado; Migne tem só a segunda.
- Outras lições em que Mansi ficou, sem mudança de sentido: *tantummodo* (Migne: *tantum*), *effectu* (Migne:
  *affectu*, no bloco 2: «por obra nossa»), *spontanee* (Migne: *sponte*), *occubuerat*, *solavit* (nota de Mansi: *solidavit*),
  *ignivomam poenam* (nota de Mansi: *ignominiosam*), *rogis ignivomis*, *baptizantes* em Mt 28,19 (que Migne omite).
  Em «sicut ille vivificans nos post duos dies» Mansi pôs um ponto, que a frase não comporta, e ficou sem pontuação.

## Tradução
- Partiu do Magistério temático (eixo 2, «Concílio de Toledo XVI, símbolo, parte trinitária», arts. 1-4, 6, 10, 12-14,
  e eixo 6, o trecho da Virgem), que traduz o texto do DH. Mantido quase tudo; mudanças: *ineffabiliter genitus* «gerado
  inefavelmente do íntimo do Pai» (o temático diz «do seio»); *a quolibet* «por todos»; *trinis rerum machinis*
  «nas três estruturas das coisas» (o temático: «nas três ordens do mundo»: o texto parece dizer o céu, a terra e o
  inferno, mas não o declara). As partes que o DH omite (a abertura, a cristologia das duas vontades, a descida aos
  infernos, a ressurreição e o juízo, a Igreja e os concílios) são novas.
- *tomus* «tomo» (o escrito do rei); *reserato* «aberto»; *relativum* «relativo» (o que se diz das pessoas em
  relação umas às outras), como no temático; *indiscrete* / *discrete* «sem distinção» / «com distinção»;
  *sacramentum* (da Trindade) «mistério», como em Leão Magno; *deitas* «deidade», para distinguir de *divinitas*
  «divindade»; *persona* «pessoa»; *essentia* «essência»; *voluntas* «vontade».
- A frase «Pater voluntas genuit Filium voluntatem» é o ponto de Juliano de Toledo (Toledo XV, 688). Verteu-se pela
  letra, com vírgulas: «o Pai, vontade, gerou o Filho, vontade». Decisão no `revisao-toledo-xvi.json`.
- O período de abertura (*Reserato igitur tomo…*) é um único período no latim, com anacolutos (*depressa… incurrant
  decipula*, plural neutro sem sujeito claro); ficou longo, com as mesmas ligações. *Cernue* (João Batista) «de cabeça
  inclinada».
- No último parágrafo da profissão, *omnes qui… non crediderit* tem o sujeito no plural e o verbo no singular, como em
  Mansi; a tradução dá «todos os que… e quem não tiver crido».
- Citações (como as dá o texto): Rm 10,10 (bloco 2, sem referência), Mt 28,19; Jo 1,14; Lc 1,28.31.34-35; Jr 31,22;
  Jo 1,27; Mt 26,39; Jo 6,38; Os 13,14 (*O mors, ero mors tua*); Fl 2,6-7 e Santo Agostinho (Carta 137) em «Hic si
  ratio quaeritur…». Mansi traz as referências à margem; aqui não se transcrevem. Santo Ambrósio é citado de memória
  (*Expositio Evangelii secundum Lucam*, II).
