# Notas do tradutor: *Sacra Tridentina Synodus* (decreto da Sagrada Congregação do Concílio, 20/12/1905)

## Fonte
- O site da Santa Sé não tem página com o texto do decreto (a *Sacrosancta Tridentina Synodus* de
  16/7/1905 que lá está é outro documento, um motu proprio sobre os exames dos ordinandos). A base é o
  texto do PDF das *Acta Sanctae Sedis* 38 (1905-1906), p. 400-406
  (https://www.vatican.va/archive/ass/documents/ASS-38-1905-6-ocr.pdf), extraído com
  `pdftotext -layout` e conferido com o fac-símile das páginas (o itálico vem dele) e com a
  reimpressão oficial nas *Acta Apostolicae Sedis* 2 (1910), p. 894-898, apêndice
  (https://www.vatican.va/archive/aas/documents/AAS-02-1910-ocr.pdf).
- 28 blocos: o título da seção das ASS («Ex S. Congregatione Concilii»), «Decretum», a ementa, o
  título «De quotidiana SS. Eucharistiae sumptione», 11 parágrafos de exposição, as 9 normas
  (numeradas pelo próprio decreto, «1°» a «9°», aqui «1.» a «9.»; sem `{§ n}`), a aprovação do Papa,
  a data e as duas assinaturas. O «L. ✠ S.» (lugar do selo) ficou de fora.
- **Sem notas.** As oito notas das ASS são todas «(N. R.)», da redação da revista (Padres citados,
  o texto da proposição condenada em 1690, a passagem do Catecismo Romano, onde ler o *Cum ad
  aures* etc.); a reimpressão das AAS não as traz. Ficam de fora, como no *Lamentabili*. As
  referências entre parênteses no corpo são do decreto e ficaram.

## Magistério temático
- `magisterio-tematico/conteudo/eixo-09-sacramentos.md` (e `trabalho/eixo-09a/p06-2.md`) já traduzira
  o preâmbulo inteiro e as normas 1 a 6 e 9, da reimpressão das AAS. Esses trechos foram a base daqui,
  conferidos com o latim, com ajustes: «fiéis» por *Christifideles* (convenção da Biblioteca; lá,
  «fiéis de Cristo»); as maiúsculas do latim (Comunhão, Eucaristia, Sacramento, Sacramentos da Nova
  Lei), como no *Quam singulari*; as referências do texto, que lá foram omitidas; «contaminado» por
  «infeccionado»; «insistentes preces» por «instantes preces»; «exame muito cuidadoso» por «exame
  acuradíssimo»; o *Cum ad aures* e o *Sanctissimus Dominus noster* como títulos de decretos; a
  citação de Trento (Sess. 13, cap. 2) igual à do nosso *Quam singulari* («pelo qual somos
  libertados… e preservados…»). As normas 7 e 8, a aprovação e o fecho são tradução nova.

## Correções no original
- «accurabant» → «accurrebant» (erro de impressão das ASS; as AAS trazem «accurrebant»: «acorriam»).
- «Serm. /7» → «Serm. 57» (AAS: «LVII»); «Sess. ij, cap. 2» → «Sess. 13, cap. 2» (AAS: «XIII»).
- «Ioan., vi, 5 9» → «Ioan., VI, 59»; «Act., n, 42» → «Act., II, 42»; «Part ii» → «Part. II» (os
  romanos em versalete das ASS passaram a maiúsculas).
- «Ìntegri» → «integri»; «expédiant» → «expediant»; «.quibus» → «quibus»; «S. August.» com vírgula
  antes do título da obra.
- Não corrigido: a referência do Catecismo Romano na norma 6 é, nas ASS, «Part ii, cap. 4, n. 60», e
  nas AAS «Part. II, c. 63» (a nota da redação das ASS cita a passagem como n. 63). Fica a das ASS.
- Não corrigido: «propositio Baii». O decreto de Alexandre VIII de 7/12/1690 condenou 31 proposições
  jansenistas (a 23ª é a do amor puríssimo), não de Baio; as duas edições trazem «Baii». Decisão em
  `revisao-sacra-tridentina-synodus.json`.
- «per decretum _Sanctissimus Dominus noster_ Alexandri PP. VIII»: em itálico nas ASS, é o incipit
  do decreto de 1690 (não um nominativo solto); traduzido «pelo decreto *Sanctissimus Dominus noster*,
  do Papa Alexandre VIII».

## Termos
| original | tradução |
|---|---|
| Sacra Tridentina Synodus; S. Tridentinum Concilium | o sagrado Concílio de Trento; o santo Concílio de Trento |
| Communio frequens et quotidiana | Comunhão frequente e cotidiana |
| recta mens; recta piaque mens | intenção reta; intenção reta e piedosa (decisão em `revisao-sacra-tridentina-synodus.json`) |
| sacra mensa; caelestis mensa; eucharistica mensa | sagrada mesa; mesa celeste; mesa eucarística |
| sacrum convivium; coeleste convivium | sagrado banquete; banquete celeste |
| Sacer Ordo (a Congregação) | Sagrada Congregação |
| Confessarius | confessor |
| Ianseniana lues; virus iansenianum | peste jansenista; veneno jansenista |
| feria VI in Parasceve | Sexta-feira Santa |
| ephebea (christiana omne genus) | colégios cristãos de toda espécie |
| Religiosorum moderatores (singularum domorum) | os superiores de cada casa |
| Octava festivitatis Corporis Christi | Oitava da festa do Corpo de Cristo |
| ex opere operato | _ex opere operato_ (fica em latim) |
| Vincentius Card. Ep. Praenest. | Vicente, Cardeal Bispo de Palestrina (Vincenzo Vannutelli) |

## Passagens difíceis
- Norma 2, «Dei placito satisfacere velit»: «queira fazer o que agrada a Deus» (como o Magistério temático).
- «id quasi merces aut praemium sit»: o *id* é o receber o sacramento; traduzido «para que a Comunhão
  seja, para os que a recebem, como que recompensa…».
- Norma 7, «quorum alumni altaris inhiant servitio»: «cujos alunos anseiam pelo serviço do altar».

## Reconferência com o fac-símile (05/12/2026)
- Fac-símile usado: Internet Archive, `sim_acta-sanctae-sedis-ephemerides-romanae_1905-1906_38` (imagens das páginas das ASS 38; as p. 400-406 são as folhas 404-410 do item). Texto do original comparado palavra a palavra com o OCR independente do item; as divergências restantes são todas ruído do OCR do Archive.
- Nenhuma correção ao texto. Conferidas nas imagens: «accurrebant» (p. 401), «Serm. 57», «Sess. 13, cap. 2», «Act., II, 42» e «Sess. 22, cap. 6»; todas conferem com o original.
- Correção da nota antiga: o fac-símile impresso traz «accurrebant» (não «accurabant»); o «accurabant» era do PDF recomposto do vatican.va. Portanto não houve erro de impressão a corrigir nesse ponto; o texto do original já estava certo.
