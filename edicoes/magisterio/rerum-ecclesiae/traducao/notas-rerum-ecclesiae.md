# Notas do tradutor: Rerum Ecclesiae (Pio XI, 28 de fevereiro de 1926)

Carta encíclica, latim, sobre as missões. **O site da Santa Sé não tem o texto latino** (só o inglês; as
outras línguas dão 404): a base é o PDF das _Acta Apostolicae Sedis_ 18 (1926), p. 65-83, que é só o texto
do OCR, sem a imagem da página. Transcrição nossa (scripts em `~/.cache/claude-pedidos-0211b/magisterio-5/`,
só neste PC): o `pdftotext -raw` página a página deu o texto corrido e as chamadas coladas às palavras; o
`-layout`, os parágrafos pelo recuo (24, mais o fecho). 52 blocos, 21 notas (numeração contínua nossa:
nas AAS recomeçam a cada página; na p. 75 a mesma nota 1, _Maximum illud_, é chamada duas vezes, e aqui
são as notas 11 e 12), marcas `{§ 1}` a `{§ 34}` pela versão inglesa (o § 11 começa no meio de uma frase
latina, em «quem enim amiseritis», onde o inglês o abre). Um só testemunho: corrigiu-se só o evidente,
pela gramática, pelo sentido e pela versão inglesa; nada foi conferido em imagem.

## Correções no original (OCR → texto deste projeto)
- Letras: «propulsan» → «propulsari»; «inoessit» → «incessit»; «récusetis», «effìcite», «accèdent»,
  «indígenas», «finítimas», «cathédrales», «lánguidos», «circumstént», «aediculâ» (sem os acentos);
  «numeran» → «numerari»; «etlmicorum» (2) → «ethnicorum»; «innocentibiis»; «par^a» → «parva»;
  «incultura» → «incultum»; «quaiitaeque» → «quantaeque»; «munifificentia»; «reclimendis» → «redimendis»;
  «Oui quidem» → «Cui»; «Expopositione»; «persuaden» → «persuaderi»; «propagandes» → «propagandos»;
  «mcompositam» → «incompositam»; «temiinus» → «terminus»; «cmtem circuihant» → «autem circuibant»;
  «JSTe obliviscatur» → «Ne obliviscantur» (com _missionales_); «constituentis» → «constitueritis» (era «constituistis»; ver a reconferência); «ant
  … ant» → «aut … aut»; «pro vide» → «provide»; «Due* cti» → «Dilecti»; «demandava» → «demandavit»;
  «participans» → «participatis» (era «participantes»; ver a reconferência); «adiu- Vare» → «adiuvare»; «xxvin» → «XXVIII».
- Sentido: «Clamarne cesses» → «Clama, ne cesses» (Is 58,1); «officium delectare nullus … queat» →
  «detrectare» (a inglesa: «is exempt»); «praeter que omnem exspectationem» → «praeterque» (o _-que_ liga
  a _quam maxime_).
- Pontuação: travessões dos incisos; o «- et plurimos delegi omnino opus est -» (§ 25), que o OCR colava.
- Itálico: as citações da Escritura sem aspas (Is 58,1; Mc 16,15; Mt 9,37; Mt 8,16; 12,15; 14,14; Lc 10,8-9;
  9,6; 4,18; Rm 1,14) vão em itálico, como de costume nas AAS (não há imagem para conferir).
- Mantidos: «in dioecesi cuiusque vestra» (§ 10), «exterorum», «orphanothropheis», «scripto profectaque ex
  medullis eloquentia», «vixdum Deo placuerit»; notas como nas AAS (a 4 é «Ps. 29, 10», certa na Vulgata).

## Termos e passagens
- _indigenae_: «nativos» («clero nativo»; 1ª decisão de `../revisao-rerum-ecclesiae.json`); _ethnici_:
  «pagãos» (2ª decisão); _infideles_: «infiéis»; _missionales_: «missionários»; _evangelii praecones_:
  «arautos do Evangelho»; _sacri legati_: «enviados sagrados»; _stationes_: «estações» (missionárias).
- _Vicarii Praefectique Apostolici_: «Vigários e Prefeitos Apostólicos»; _Dilecti Filii_: «Diletos Filhos».
- _Opus a Fidei Propagatione_: «Obra da Propagação da Fé»; _a S. Infantia_: «da Santa Infância»; _a Petro
  Apostolo_: «de São Pedro Apóstolo»; _Consociatio cleri Missionalis_: «União Missionária do Clero»;
  _Sacrum Consilium christiano nomini propagando_: «Sagrada Congregação da Propagação da Fé».
- _Expositio Vaticana_ (1925): «Exposição Vaticana», «Exposição Missionária»; _Museum ad Lateranum_:
  «Museu no Palácio de Latrão»; _ad decies milies centena milia_: «a um bilhão».
- _Cistercienses Reformati de Trappa_: «Cistercienses Reformados da Trapa»; _Cartusiensis Ordo_: «Ordem
  dos Cartuxos»; _opportune importune_: «a tempo e fora de tempo» (2Tm 4,2).
- A frase de Bento XV (_Maximum illud_) foi traduzida do latim que o documento cita.

## Reconferência com o fac-símile (05/12/2026)
- Fac-símile: Internet Archive `sim_acta-apostolicae-sedis_1926-03-01_18_3` (AAS 18, n. 3, p. 65-83 = imagens n4-n22). Texto do `_djvu.txt` comparado palavra a palavra; cada divergência possivelmente nossa decidida na imagem.
- Corrigidos no original (o impresso mostra):
  - § 3: «alteramque» → «alterumque» (concorda com _utrumque_; tradução sem mudança);
  - § 4: «celebrarent» → «celebrarunt» (tradução sem mudança: «frequentaram»);
  - § 10: «consentendo» → «consentiendo» (sem mudança);
  - § 26: «distinctionis» → «disiunctionis» («nenhuma linha de separação», sem mudança);
  - § 32: «sacerdotii potiantur» → «sacerdotio potiantur» (sem mudança);
  - § 31: «constituistis» → «constitueritis» (**muda o sentido**; tradução: «estabelecestes a vossa sede» → «tiverdes estabelecido a vossa sede»);
  - § 34: «participantes» → «participatis» (a tradução já dizia «partilhais»).
- Correções antigas desfeitas: «constituistis» e «participantes» (partiram do PDF recomposto/da inferência; o impresso traz as formas acima).
