# Notas do tradutor: *Praeclara gratulationis publicae* (Leão XIII, 20 de junho de 1894)

Carta apostólica, latim, aos príncipes e povos de todo o mundo, no fim do jubileu episcopal do Papa: convite à
unidade da fé dirigido aos orientais, aos eslavos e aos protestantes; advertência aos católicos (a Igreja, sociedade
perfeita; a maçonaria); os bens que a unidade traria. **Base:** o latim do vatican.va (leo-xiii/la/apost_letters),
conferido com as *Acta Sanctae Sedis* 26 (1893-1894), p. 705-717 (citação confirmada: a última página é a 717, onde
começa um decreto da Congregação do Concílio).

- **O PDF das ASS no vatican.va não é fac-símile.** `ASS-26-1893-94-ocr.pdf` não tem imagem nenhuma (`pdfimages`
  vazio; fontes Type 1 sem embutir): é o texto do OCR recomposto em Times, com os erros do OCR («redigerei», «est i»,
  «munere»…) e as letras espaçadas. Por isso a conferência se fez com o fac-símile verdadeiro do volume, no Internet
  Archive (`actasanctaesedis0026vict_q9p5`, folhas n708 a n720 = p. 705-717), lido nas imagens; e, por script, letra a
  letra, o site contra as duas leituras de OCR (a do PDF e a do Internet Archive). Onde as duas divergem do site, o
  site errou; onde o PDF diverge e o Internet Archive concorda com o site, o PDF errou. Os casos de dúvida foram lidos
  nas imagens. Vale para os outros documentos das ASS: os «PDF das ASS» citados nas notas dos lotes anteriores são
  essa recomposição.
- **Numeração.** Sem `{§ n}`: o documento não numera os parágrafos, e a página «inglesa» do vatican.va traz o
  italiano, sem números (o site não tem a carta em inglês). Proposta para `NUMERACAO` em `entrada.py`.
- **Parágrafos.** Os do site, que são os das ASS (22 blocos de texto; conferido nas imagens).
- **Cabeçalho.** O das ASS («Epistola apostolica SSmi D. N. Leonis XIII ad Principes populosque universos,
  occasione sui iubilaei episcopalis»), em linhas, com a linha do título (*Praeclara gratulationis publicae*), que as
  ASS não têm, como na *Satis cognitum*. Não há saudação nas ASS (o italiano do site tem «Salute e pace nel Signore»,
  que não se acrescentou).
- **Notas.** As 8 das ASS (lá recomeçam a cada página). O site do Vaticano omite as notas: põe as referências
  bíblicas entre parênteses no texto e, nas duas citações da liturgia de São Basílio (notas 3 e 4), troca o grego
  da nota por «(In liturg. S. Basilii)» e «(Ibid.)». O grego das notas 3 e 4 foi transcrito das imagens das ASS (só
  se acrescentou o espírito em *Ἐκκλησίᾳ*). Na tradução, as notas gregas ficam em grego (são a fonte da citação que o
  texto já dá em latim e a tradução dá em português), com a referência traduzida; as bíblicas, com as abreviaturas
  portuguesas.

## 1. Correções do texto de base (vatican.va → original deste projeto)

Todas conferidas nas imagens das ASS. As referências entre parênteses viraram chamadas `[n]` com as notas das ASS.

| vatican.va | corrigido | observação |
|---|---|---|
| *fìerent*, *fìdei*, *fìdentibus* | *fierent*, *fidei*, *fidentibus* | acento espúrio do OCR |
| *gentes adducere?* | *adduceret?* | «senão em levar os povos à verdade»: *quid egit… quam ut… adduceret* |
| *sacramentimi*, *divinimi*, *animimi*, *nominimi generi* | *sacramentum*, *divinum*, *animum*, *hominum generi* | |
| *provividentissimi* | *providentissimi* | |
| *easdemque cantate paterna* | *caritate* | |
| *expectatio de sidera Nostri* | *desiderii* | |
| *incohare* | *inchoare* | grafia das ASS |
| *ut redeant, mule discessere* | *unde discessere* | «voltem para onde se afastaram» |
| *Veruni*, *graecosqne*, *homiuum*, *comumnis*, *vira habet*, *fondamenta*, *ex ventate*, *suni*, *lesa Christi* | *Verum*, *graecosque*, *hominum*, *communis*, *vim habet*, *fundamenta*, *veritate*, *sunt*, *Iesu Christi* | |
| *descendit de coelo* | *de caelo* | grafia das ASS |
| *nihil amplius in ducati quam* | *inducat, quam* | |
| *illustrarint Igitur boruin* | *illustrarint. Igitur horum* | |
| *doctrinam repudiati officia* | *repudiat; officia* | |
| *quanta honorum copia*; *consequentium honorum*; *maximorum honorum* | *bonorum* (três vezes) | **muda o sentido**: «bens», não «honras» |
| *in pericula traditur vitae militaris* | *truditur* | **muda o sentido**: a juventude «é empurrada» (não «entregue») aos perigos da vida militar |
| *Iustitia elevat gentes* | *gentem* | Pr 14, 34, como nas ASS e na Vulgata |
| *idem pro profiteri* | *idem profiteri* | palavra a mais no site |
| *studiosius inquirere* | *anquirere* | ASS; mesmo sentido |
| *spem omnem atque plane* | *ac plane* | ASS |
| *humani generis Senatore* | *Servatore* | **muda o sentido**: Cristo «Salvador» do gênero humano |
| *Incidentibus discordiae caussis* | *Insidentibus* | «como persistem as causas da discórdia» |
| *quanti sit re dire* | *redire* | |
| *consecrarent —Plane* | *consecrarent. — Plane* | |
| *in Consilio disciplinaque*, *sed Consilio divino*, *aeternae mentis Consilia*, *Consilia Nostra* | *consilio*, *consilia* | minúscula das ASS |
| *Christiana*, *Christianae* | *christiana*, *christianae* | minúscula das ASS, em todo o texto |
| *Datum Romae apud S. Petrum die XX Iunii anno MDCCCXCIV, Pontificatus Nostri decimoseptimo.* | *Datum Romae, apud S. Petrum die XX Iunii an. MDCCCXCIV, Pontificatus Nostri decimo septimo.* | fecho das ASS |
| espaço antes de «: ;» | sem espaço | como nos outros originais |

**Onde ficou o site, contra as ASS:** no § «Pertinet primum…», as ASS têm *ad dignitatem ac munere Ecclesiae*, erro
evidente de impressão (o ablativo não se constrói com *ad*); ficou *munera*, como no site. Também ficaram as lições do
site que o PDF recomposto lia mal e o fac-símile confirma: *progressuri*, *destinandos*, *investigarent*, *redigeret*,
*impetrabitur*, *abundantissimus*.

## 2. Termos e soluções

- **principes** (cabeçalho; *Principum legationes*; *populorum ac principum parens*; *Principes vero et rectores
  civitatum*): «príncipes». A carta fala aos chefes de Estado de 1894, reis e imperadores na maioria; nos dois lugares
  em que o latim junta *principes* e *rectores civitatum*, «os príncipes e os que governam os Estados». Decisão 1.
- **humanitas** (a obra civilizadora: *parta… humanitas et salus*; *lumen veritatis humanitatisque*; *christianam
  gentium humanitatem*; *excultas humanitate gentes*): «civilização» («povos civilizados»). Decisão 2.
- **imperium** (o poder civil diante da Igreja): «poder civil»; *imperia et civitates*: «os governos e os Estados»;
  *pacta… cum imperiis conventa*: «convenções… firmadas com os governos».
- **Ecclesia romana**: «Igreja romana», como na *Satis cognitum*; *romanus pontifex*: «Romano Pontífice»;
  *Pontifex maximus*: «Sumo Pontífice».
- **sacramentum unitatis**: «o mistério desta unidade».
- **numen** (*providentissimi numinis*): «a providentíssima Divindade»; *Dei numen lacessitura*: «para desafiar a
  majestade de Deus».
- **regalistae**: «regalistas» (como o eixo 9b do *Magistério temático*).
- **secta… quae Massonica nominatur**: «seita… que se chama _maçônica_» (itálico do original).
- **sacrae expeditiones**: «as missões sagradas»; **currus et navigia**: «os trens e os navios» (*currus*, em 1894, são
  os comboios das ferrovias; «carros» levaria o leitor ao automóvel).
- **veluti procincta pax**: «esta paz… como que em pé de guerra».
- **Lugdunense II**: «II de Lião», como na maioria dos documentos já traduzidos (dois usam «Lyon»).
- **_Rogo… ut omnes unum sint_**: «_Rogo… que todos sejam um…_», como a *Satis cognitum*.
- **nisi personam eius recte iusteque gesserint** (dos que governam, diante de Deus): «se não fizerem as suas vezes
  com retidão e justiça».
- **agimus et habemus gratias**: «damos as maiores graças, e as guardamos no coração» (*agere* = dizê-las; *habere* =
  senti-las).

## 3. Passagens difíceis

- **Bessarião** (§ «Ista quidem…»): a citação é um trecho do discurso de Bessarião no Concílio de Florença; ficou em
  itálico, como nas ASS, e a pergunta «quos ut uniret…» se traduziu «que ele mesmo, para os unir…, desceu do céu».
- **Fócio** (*oratores de rebus suis Romam destinandos curavit*): «cuidou de mandar a Roma delegados para tratar dos
  seus negócios»; o PDF recomposto tem *designandos*, mas o fac-símile tem *destinandos*, como o site.
- **«Hac de re, quamquam alias a Nobis gravissimeque est dictum»**: alusão à *Humanum genus* (1884) e às cartas aos
  italianos; não se acrescentou referência.
- **«De sociali causa… a Nobis non multo ante… tractatum est»**: a *Rerum novarum* (1891); idem.
- **Extrema saeculi superioris**: «os últimos anos do século passado» (a Revolução; o Papa escreve em 1894).
