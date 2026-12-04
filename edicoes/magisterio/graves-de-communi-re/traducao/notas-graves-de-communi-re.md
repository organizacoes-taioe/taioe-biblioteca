# Notas do tradutor: *Graves de communi re* (Leão XIII, 18 de janeiro de 1901)

Carta encíclica, latim, sobre a democracia cristã. **Base:** o texto das *Acta Sanctae Sedis* 33 (1900-1901),
p. 385-396, transcrito do PDF da Santa Sé (só texto de OCR, sem imagens). O site do Vaticano não tem página com o
latim (só inglês e francês; a página latina dá erro 404); o *Magistério temático* não traz trecho deste documento.
**Conferência:** a edição da Bonne Presse (*Lettres apostoliques de S. S. Léon XIII, encycliques, brefs, etc.*, texto
latino com a tradução francesa ao lado, Paris, tomo VI), no Internet Archive
(`lettres-apostoliques-de-s.-s.-leon-xiii-tome-6-000000872`), também lida só pelo OCR. Os dois OCR têm erros
diferentes; onde as ASS dão uma forma impossível e a Bonne Presse a correta, ficou a da Bonne Presse.

- **Como se transcreveu.** `pdftotext -layout` deu as linhas e o recuo de cada parágrafo; um script juntou as linhas,
  desfez a hifenização e as letras espaçadas do OCR («c r e b r e s c u n t»), e separou as notas de cada página;
  `pdftohtml -xml` deu os itálicos. Depois, comparação palavra a palavra com a Bonne Presse (por script) e leitura
  do texto inteiro, parágrafo a parágrafo. Os espaços antes de «: ;» saíram.
- **Parágrafos.** Os das ASS (22 blocos de texto). A numeração `{§ n}` é a da versão inglesa do vatican.va (1 a 29;
  lá o primeiro parágrafo não leva número); os §§ 6, 12, 14, 19, 20, 21 e 25 começam no meio de um parágrafo das ASS.
- **Cabeçalho.** O das ASS («Epistola encyclica Sanctissimi Domini Nostri Leonis divina providentia Papae XIII de
  democratia christiana»), em linhas, com a linha do título (*Graves de communi re*), que as ASS não têm, como na
  *Satis cognitum*. As ASS não têm destinatários nem saudação; a Bonne Presse e a versão inglesa têm («Venerabilibus
  Fratribus Patriarchis, Primatibus, Archiepiscopis, Episcopis aliisque locorum Ordinariis pacem et communionem cum
  Apostolica Sede habentibus»; «Venerabiles Fratres, salutem et apostolicam benedictionem»). Não se acrescentaram
  (decisão no `revisao-graves-de-communi-re.json`).
- **Notas.** 14, numeradas em sequência (nas ASS recomeçam a cada página). As ASS não têm nota na pergunta dos
  discípulos do Batista (§ 14, *Tu es qui venturus es*); a Bonne Presse e a versão inglesa têm (Mt XI, 3): ficou
  como nas ASS. A nota 14 dá só «XII, 1-17», porque o texto já diz «aos Romanos».

## 1. Correções do texto de base (OCR das ASS → original deste projeto)

Mudam o sentido (todas pela Bonne Presse; as duas primeiras também pela versão inglesa):

| OCR das ASS | corrigido | onde / observação |
|---|---|---|
| *intimorum ... prospiciens utilitatibus*; *intimorum curare sortem* | *infimorum* | § 6 e § 19: «os mais humildes» (inglês: *the masses*, *those beneath them*); *intimi* («os íntimos») não faz sentido |
| *Id etiam monet maiorum lues* | *malorum lues* | § 19: «a peste dos males» (inglês: *widespread disaster*); o mesmo erro *maiorum*/*malorum* de outras encíclicas |
| *haud immerito absolverunt* | *obsoleverunt* | § 4: os nomes «caíram em desuso» |
| *quantacumque plebi adnotandae diligentia* | *adiutandae* | § 8: «a diligência ... que se dedica a ajudar o povo» |
| *quae ad exuendam Numinis reverentiam adiciant* | *alliciant* | § 11: doutrinas e exemplos que «induzem» a despir o respeito a Deus |
| *nemo unus studium illud reprehendent* | *reprehenderit* | § 10: o sujeito é singular |
| *externae tantum commemorant officia* | *commemorarit* | § 14: o sujeito é Cristo (*ille*) |
| *corporis bona ... consectetur, ... beatitatem constituant* | *constituat* | § 5: o sujeito é *Altera* (a democracia social) |
| *sane proprios bene constitutae; civitatis eam demum* | *bene constitutae civitatis; eam demum* | § 6: o ponto e vírgula estava uma palavra antes («classes próprias de um Estado bem constituído») |
| *laboribus circumveniat Quae* | *circumventae. Quae* | § 4: concorda com *plebis* |
| *ruricularum* | *ruricolarum* | § 3: os lavradores (as caixas rurais de empréstimo) |
| *redemptus Servatore* | *redemptos* | § 8: concorda com *homines* |

Erros evidentes do OCR, sem mudança de sentido: *crebrescunt* e as outras palavras de letras espaçadas;
*insistèrent*, *interquieverini* (§ 3); *acatholicis* → *a catholicis* (§ 4); *demoeratta*, *Sanctius* (§ 5-6);
*manenlque* (§ 7); *Prae cavet* (§ 8); *antecedimi*, *Quae. dicta* (§ 9); *ethnichos* (§ 10); *huberiorem*, *Derne*
(§ 12); *gratifican*, *memoresquae* (= *memoresque quae*), *clilexi*, *diligcdis*, *eognoseent* (§ 13); *Basptistae*,
*excitatà*, *infirmus^* (§ 14); *exempla,.* (§ 15); *locupletimi* (§ 17); *ae rum narum*, *ae de religione* (§ 21);
*collaudavim us*, *causae, studiosi* (vírgula a mais, que a Bonne Presse não tem), *fastidian t*, *asperitàtibus*
(§ 24-25); *commonernus*, *vehernentiore*, *volunptatum* (§ 26); *la xe tur* (§ 27); *Obsecro vos Reformamini*
(as reticências da Bonne Presse), *eum gaudentibus*, *fiere cum ftentibus* (§ 28). Notas: «(5)» por «(3)» e
«55-36» por «35-36» (Mt XXV); nota 13, *MDGCCLXXXYIII* → *MDCCCLXXXXVIII* (assim a Bonne Presse; a carta ao Ministro
Geral dos Frades Menores é de 25 de novembro de 1898, como diz a versão inglesa).

Onde as duas edições divergem sem erro evidente, ficou o das ASS: *captandis fruendis* (BP *captandis ac fruendis*,
§ 5); *Tum nova, quae tulit aetas* (BP *qua*, § 1); *diffusae* (BP *diffusi*, § 1); *probandae* (BP *probandi*,
§ 15); *quin pariter moneremus, ut* (BP sem *ut*, § 12); a data, *die 18 ianuarii* (BP, no OCR, *xvii*).

## 2. Termos e escolhas

| original | tradução |
|---|---|
| democratia christiana; democratici christiani | democracia cristã; democratas cristãos |
| democratia socialis | democracia social (decisão no `revisao-…json`) |
| socialismus christianus; sociales christiani | socialismo cristão; cristãos sociais |
| actio christiana popularis; actio christiano more socialis | ação popular cristã; ação social no sentido cristão |
| plebs; plebs christiana | o povo; o povo cristão (como na *Rerum Novarum*) |
| infimi; inferiores / superiores ordines | os mais humildes; as classes inferiores / superiores |
| locupletes ac proletarii; locupletes ac tenues | os ricos e os proletários; os ricos e os pobres |
| qui operas locant; mercenarius; domini | os que alugam o seu trabalho; assalariado; patrões |
| eorum qui rem et eorum qui operam conferunt | os que contribuem com os bens e os que contribuem com o trabalho (como na *Rerum Novarum*) |
| secretariatus populi | secretariados do povo (os escritórios de assistência gratuita) |
| mensae ad ruricolarum mutuationes | caixas de empréstimo para os lavradores |
| opificum sodalitia | associações de operários |
| institutum a Congressibus coetibusque catholicis | a instituição dos Congressos e Comitês Católicos (a *Opera dei Congressi*) |
| popularis civitas | o regime popular |
| sacrorum Antistites; Ecclesiae praesides | os sagrados Prelados; os que presidem à Igreja |
| ephemerides; conciones populares | jornais; discursos ao povo |
| erogatio stipis, eleemosynae causa | a doação de dinheiro a título de esmola |
| utriusque ordinis clerici | os clérigos de um e de outro clero |

## 3. Passagens difíceis e a leitura adotada

- **§ 4, *in praesidium plebis ... circumventae*:** o povo «cercado» de ciladas, perigos, pobreza e fadigas.
- **§ 4, *popularis civitas*:** o regime democrático (a «cidade popular»); ficou «o regime popular», que repete a
  palavra do § 7 (*regimen populare*).
- **§ 6, *infimorum sic prospiciens utilitatibus, ut animos ... perficiat*:** a democracia cristã cuida dos
  interesses materiais dos mais humildes de modo a aperfeiçoar as almas; o *sic ... ut* ficou «de tal modo que».
- **§ 12, *Periclitatione atque usu*:** «a experiência e o uso».
- **§ 14, *demandati sibi ... muneris arguisse causam ex hoc caritatis capite*:** «tirou deste ponto da caridade a
  prova da missão que lhe fora confiada».
- **§ 16, *foveat societatem coniunctionis humanae, officiorum ... fovendo necessitudinem*:** «favorece a união da
  sociedade humana, alimentando entre os homens o vínculo dos deveres recíprocos».
- **§ 17, *locupletium in proletarios officium elevat*:** *elevare* no sentido de «aliviar» (o dever dos ricos fica
  mais leve quando os operários aprendem a prover a si).
- **§ 25, *optime de ipsa ... mereantur*:** «podem prestar-lhe um ótimo serviço» (à causa popular).
- **§ 28 (Rm XII):** traduzido do latim como o Papa o cita, com as reticências dele.
