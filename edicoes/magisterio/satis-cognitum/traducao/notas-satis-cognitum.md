# Notas do tradutor: *Satis cognitum* (Leão XIII, 29 de junho de 1896)

Carta encíclica, latim, sobre a unidade da Igreja. **Base:** o texto das *Acta Sanctae Sedis* 28 (1895-1896),
p. 708-739 (no volume, no «Appendix», depois dos documentos da Propaganda Fide), transcrito do PDF da Santa Sé. O site
do Vaticano não tem página com o latim (só inglês, espanhol e italiano); o *Magistério temático* também não o tinha
achado em HTML (eixo 1: «*Satis cognitum* 9, sem original obtido»).

- **Como se transcreveu.** O PDF é só texto (OCR), mas guarda o itálico: `pdftohtml -xml` deu as linhas com o
  itálico, o tamanho da letra (corpo e notas) e o recuo (início de parágrafo). Um script juntou as linhas, desfez a
  hifenização e as letras espaçadas do OCR («m a x i m e»), separou as notas de cada página e numerou as chamadas em
  sequência; o resto se corrigiu à mão, lendo o texto inteiro (lista abaixo). Os itálicos são os das ASS (as
  citações, quase sempre); os espaços antes de «: ; ?» saíram.
- **Parágrafos.** Os das ASS (35 blocos de texto). A numeração `{§ n}` é a da versão inglesa do vatican.va (1 a 16;
  lá o primeiro parágrafo não leva número); três caem no meio de um parágrafo das ASS (§ 5, 12 e 15), os outros
  no começo dele. Os intertítulos da versão inglesa (*Human Co-operation* etc.) não estão no latim e
  ficaram de fora.
- **Cabeçalho.** O das ASS («Epistola encyclica Sanctissimi Domini nostri Leonis divina providentia Papae XIII ad
  Patriarchas Primates Archiepiscopos Episcopos aliosque locorum ordinarios. De unitate Ecclesiae»), em linhas, com a
  linha do título (*Satis cognitum*), que as ASS não têm. Não há saudação («Venerabiles Fratres, salutem…») nas ASS;
  a versão inglesa tem, mas não se acrescentou.
- **Notas.** 132, numeradas em sequência (nas ASS recomeçam a cada página). Na p. 731 a chamada «(1)» saiu como «(i)»
  no OCR; na p. 739, a nota da última citação de Agostinho está no PDF, longe do corpo da página.

## 1. Correções do texto de base (OCR das ASS → original deste projeto)

Erros evidentes de OCR, corrigidos pela gramática, pelo texto citado ou pela versão inglesa (não há outra
transcrição para conferir):

| OCR | corrigido | onde / observação |
|---|---|---|
| *opta vit*, *ingenera vit*, *advoca vit* | *optavit*, *ingeneravit*, *advocavit* | § 1, 3, 10 |
| *gentes ut edocerent ac Tegerent* | *regerent* | § 3 |
| *in magnoe od emq u e pernicioso* | *in magno eodemque* | § 3 |
| *Nestoriáni*, *perennità tem*, *Ecclesia Bei*, *nutav erit*, *Non ñútante* | *Nestoriani*, *perennitatem*, *Dei*, *nutaverit*, *nutante* | § 3 |
| *Credo unam.... Eeelesiam*; *eonstructionis*; *super ans* | *Ecclesiam*; *constructionis*; *superans* | § 4 (Clemente) |
| *catholicam Ecclesiam Ceterum* | *… Ecclesiam... Ceterum* | § 4: o OCR perdeu as reticências (há um vão na linha) |
| *Nee enim*; *praesigniflcavit* | *Nec*; *praesignificavit* | § 4 |
| *Me autem, mons non sic* | *Ille autem mons non sic* | § 4, Agostinho, *In Io. ep.* 1, 13 |
| *diseidio*; *divulsis laceratane visceribus* | *discidio*; *laceratione* | § 5, Cipriano, *De unitate* 23 |
| *quid eaveatis*; *Sie et homo*; *fìngi* | *caveatis*; *Sic*; *fingi* | § 5 |
| *Ecclesiam Christi Hanc unitatem* | *… Christi... Hanc* | § 5: reticências perdidas (Cipriano salta do c. 6 para adiante) |
| *N oti pro eis rogo* | *Non pro eis* | § 6 |
| *tuendarnque*; *vineta vel adstricta* | *tuendamque*; *vincta* | § 7 |
| *[37]..Si autem*; *prae" cipit* | *Si autem*; *praecipit* | § 8 |
| *gentes..^ Docentes*; *-SÍ autem abiero*; *ad vos Cum autem* | *gentes... Docentes*; *Si autem*; *ad vos... Cum* | § 8 |
| *vieturos*; *succédèrent*; *spiritu eum probassent*; *profltendique*; *spar gerent* | *victuros*; *succederent*; *cum probassent*; *profitendique*; *spargerent* | § 8 |
| *haereticos tamen declaratus* | *declaratos* | § 9 |
| *eireumferamur*; *canon/cas*; *Eeclesüs*; *tgpum*; *intra, quam* | *circumferamur*; *canonicas*; *Ecclesiis*; *typum*; *intra quam* | § 9 |
| *ista credere, illa reficere* | *reiicere* | § 9: «crer umas coisas e rejeitar outras» |
| *nee fallere*; *christana*; *obtempérant* | *nec*; *christiana*; *obtemperant* | § 9 |
| *Fide divino, et catholica* | *Fide divina* | § 9, Concílio Vaticano |
| *obtintati*; *impietatis eu*; *praecipiti^*; *quamquam ullis* | *obtinuit?*; *est*; *praecipitis*; *vilis* | § 9, Agostinho, *De util. cred.* 17, 35 |
| *velut incorporan*; *itemque e a* | *incorporari*; *ea* | § 9 |
| *ingenio ve*; *baptizantes eos..:.* | *ingeniove*; *eos...* | § 10 |
| *rebusque caducis immortalia sunt praestabilem bona* | *praestabiliora* | § 10: *praestabilem* não concorda com nada; o comparativo pede *praestabiliora* (o impresso tem *praestabiliora*: não é conjectura; conferido em 05/12/2026) |
| *pr otes tor*; *praeeidendae* | *protestor*; *praecidendae* | § 10 |
| *unum caput et imus pastor*; *venis sacerdos*; *dispensarci* | *unus pastor*; *verus*; *dispensaret* | § 11, S. Tomás |
| *f undaret*; *quemfundaturus* | *fundaret*; *quem fundaturus* | § 11 |
| *omnis aedificatio conabitur* | *collabitur* | § 12: «todo o edifício desaba» |
| *Tantum vero explere muniis* | *munus* | § 12 |
| *Quam autem eami an*; *eamdem' que*; *aedífieat* | *eam? an*; *eamdemque*; *aedificat* | § 12, Orígenes |
| *pasee oves*; *perfeetiores*; *salubrità te*; *ea vendo* | *pasce*; *perfectiores*; *salubritate*; *cavendo* | § 12 |
| *pro-te*; *quem eum petram dicit*; *ineoncussa*; *confirmât* | *pro te*; *cum*; *inconcussa*; *confirmat* | § 12 (Ambrósio, *De fide* IV, 56: *quem cum petram dicit*) |
| *nee exhauritur Sacerdos est, facit sacerdotes petra est* | *nec exhauritur... Sacerdos est, facit sacerdotes... petra est* | § 12, reticências perdidas |
| *disp ositio*; *Lateranense I V*; *mide unitas*; *consoeior*; *ner am fidem* | *dispositio*; *IV*; *unde*; *consocior*; *veram* | § 13 |
| *satisfacía*; *salietis synodis*; *prineipatur*; *dieta*; *tegetur* | *satisfacta*; *sanctis*; *principatur*; *dicta*; *tenetur* | § 13 |
| *mulfiludo*; *effieientur*; *dig natio*; *potestas 1 uni* | *multitudo*; *efficientur*; *dignatio*; *potestas uni* | § 14 |
| *elaves*; *non Vincent*; *militatisi* | *claves*; *vincent*; *militatis?* | § 15 |
| *colligagatus*; *pa sed filios*; *Tu es, ad claves traditae*; *omnes ì Nihil* | *colligatus*; *pascit filios*; *cui claves*; *omnes? Nihil* | § 15 (S. Bruno; S. Bernardo) |
| *singtdis*; *confieri voluit*; *com munitati* | *singulis*; *confici*; *communitati* | § 15 |
| *probaverai*; *LeoX*; *indieendorum, transfer endor um, ae dissolvendorum* | *probaverat*; *Leo X*; *indicendorum, transferendorum, ac dissolvendorum* | § 15 |
| *vigilantiâque*; *députant* | *vigilantiaque*; *deputant* | § 15 |
| *non est cur dubitamus* | *dubitemus* | § 16 |
| *Amemas… ctmemus*; *sortílegos eonsulo*; *ador anda*; *Fdium*; *unitali* | *Amemus… amemus*; *sortilegos consulo*; *adoranda*; *Filium*; *unitati* | § 16, Agostinho |

Nas notas: *Ep. lac.* → *Iac.*; *Corinto.* → *Corinth.*; *Mare.* → *Marc.*; *Serai.*/*Serro.* → *Serm.*; *Horn.* →
*Hom.*; numerais romanos espaçados juntados; *Psal. CHI* → *CIII*; *Ioan. XVII, 20-21-25* → *20-21-23* (a última frase
citada é Jo 17, 23); *Ioan. XIX, 16-17* → *XIV, 16-17* (*Et ego rogabo Patrem*); *Apoc. TU, 7* → *III, 7*;
*Eist. Ecd. lib. Il* → *Hist. Eccl. lib. II*; *n, io.* → *II, 10.* (Tg 2, 10); *n. i*, *n. H*, *n. S6* → *n. 1*,
*n. 11*, *n. 56*; *S. Basila.* → *S. Basilii.*; saiu a assinatura de caderno das ASS («Acta, Tom. XXVIII, fasc.
CCCXXXVI. 46/47»), que o OCR pôs no fim de duas notas.

**Não se mexeu** no que pode ser das ASS: *quae modum naturae transibunt* (§ 2, futuro estranho, mas possível);
*sed reddere in eius successores* (§ 13; traduzido «passar aos seus sucessores»); *omnibus anteferetur* (§ 12,
Ambrósio); *recessurum?* (§ 8, Jerônimo; na tradução, ponto final); *Comment. in Matth. XXXI* (§ 9, Hilário: o lugar
é o c. 13); *Epist. XLVIII, ad Cornelium, n. 3* (nota 98; corrigido em 05/12/2026 pelo impresso); *Cum successore piscatoris… loquor
Beatitudini tuae* (§ 13, Jerônimo: na tradução, ponto depois de *loquor*, como em Jerônimo).

## 2. Trechos já traduzidos (Magistério temático)

O *Magistério temático* traduziu, do texto das ASS, cinco trechos: eixo 7 (n. 1-3 inteiros; n. 3 de novo; n. 4-5 e
o fim do n. 9) e eixo 8 (a seção sobre Pedro, n. 11-12; e o recorte do DH dos n. 13-15 sobre os bispos). Entraram
aqui quase sem mudança, conferidos com o latim. Mudanças:

- «Nós», «Nosso» com maiúscula; «Apóstolos» com maiúscula, como no latim;
- as citações em itálico, como nas ASS, e as chamadas de nota; os autores dos Padres, que o eixo 8 punha entre
  parênteses no texto, voltaram para as notas;
- § 2: «assim como na ordem das coisas naturais costuma dar ao homem a perfeição devida por meio de homens, assim,
  nas que ultrapassam o modo da natureza, não costuma comunicar-lhe a santidade e a salvação senão…» (o eixo tinha um
  inciso com travessões que deixava a frase difícil);
- § 3: *eiusmodi… eiusmodi*: «sendo a Igreja _tal_… deve permanecer _tal_» (o eixo omitia o segundo);
- § 4: Clemente, *In unius naturae sortem cooptatur*: «é incluída na sorte da natureza una» (lá, «é associada à
  condição»);
- § 5: *Aliud igitur simile Christo incohetur caput*: «Que se forje, pois, outra cabeça» (lá, «Procure-se»);
- § 9: *Quicumque… offendat… in uno*: igual; *imo de opinionis errore, multo magis*: «mais ainda: do erro de
  opinião, muito mais»;
- § 12: *pseudo-Basílio*, ponto antes da citação, como no latim;
- § 13-15: os trechos que o recorte do DH omitia (as reticências do eixo 8) foram traduzidos aqui;
- § 16 (Tomás): *Inconveniens est*: «É inconveniente» (lá, «Não é conveniente»);
- o *rector* de Pedro ficou «reitor supremo», como no eixo 8.

O texto daqui pode voltar ao *Magistério temático* nesses trechos, e o n. 9 que o eixo 1 dava como «sem original
obtido» agora tem original (§ 9 desta edição).

## 3. Termos e decisões

- *unica* / *una* (§ 4-6): «única» (só uma Igreja) e «una» (unida em si): *qui unicam condidit, is idem condidit
  unam* = «aquele que a fundou única fundou-a também una». Decisão no `revisao-satis-cognitum.json`.
- *potiorem principalitatem* (§ 13, Ireneu): «por causa da sua mais alta preeminência»; *convenire*: «concorde».
  Decisão no `revisao-satis-cognitum.json`.
- *respublica christiana*: «república cristã» (como o *Magistério temático*); *coetus fidelium*: «assembleia dos
  fiéis»; *unitas regiminis*, *unitas communionis*: «unidade de governo», «unidade da comunhão»; *iurisdictio*,
  *directio*: «jurisdição», «direção»; *vicarii* (os bispos não o são): «vigários»; *antistites ordinarii*: «prelados
  ordinários»; *magisterium vivum, authenticum, perenne*: «magistério vivo, autêntico e perene».
- *Actio* (dos concílios, nas notas): «Sessão».
- Mesóclise evitada: *Si autem abiero, mittam eum* → «eu o enviarei»; *tibi dabo claves* → «Eu te darei»;
  *remittuntur eis* → «ficam-lhes perdoados».

## Reconferência com o fac-símile (05/12/2026)
- Fac-símile: ASS 28 (1895-1896), Internet Archive `sim_acta-sanctae-sedis-ephemerides-romanae_1895-1896_28`, p. 708-739 (folhas 711-742), conferido nas imagens (texto e todas as 132 notas).
- Texto: nenhuma divergência nossa. A «conjectura» *praestabiliora* (§ 10) é o que o impresso traz; as demais correções antigas conferem.
- Nota 75: «ad Semproniam» → «ad Sempronium» (impresso); tradução: «a Semproniano» → «a Semprônio».
- Nota 88: «n. 1» → «n. 4» (impresso; tradução idem).
- Nota 98: «n. 5» → «n. 3» (impresso; tradução idem; concorda com a versão inglesa).
- Nota 42: o impresso traz «Ioan. XIX, 16-17» (erro dele; é Jo 14, 16-17): mantida a correção «XIV», como manda a § 1 das CONVENCOES. Nota 30 («20-21-23») e nota 58 («XXXI», como impresso) conferem.
