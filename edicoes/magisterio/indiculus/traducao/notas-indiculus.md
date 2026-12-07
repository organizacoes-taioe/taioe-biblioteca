# Notas do tradutor: *Indiculus* (Praeteritorum Sedis Apostolicae episcoporum auctoritates, c. 435-442)

## Texto de base
- Base: o latim de Mansi, *Sacrorum conciliorum nova et amplissima collectio*, t. 4 (Florença, 1760), col.
  458-462 (archive.org `sacrorumconcilio0004phil`, folhas 242-244 das imagens), lido nas imagens, coluna a
  coluna (o OCR do volume, com o s longo, não serve para conferir). Mansi o imprime depois da carta de
  Celestino I aos bispos da Gália (431), com as notas de Sirmond, de Binio e de Labbe, que ficaram de fora.
- Conferência: Migne, *Patrologia latina*, t. 51 (Paris, 1861), col. 205-212, entre as obras de Próspero de
  Aquitânia (archive.org `patrologiaecursu0051mign`), pelo OCR do archive.org, palavra a palavra, e nas
  passagens em que as duas edições divergem, pelas notas de variantes de Mansi e de Migne.
- Entram o título de abertura, o índice das dez sentenças (*tituli sententiarum*), o prefácio e as dez
  sentenças, que Mansi numera de I a X; é o texto inteiro, e não há fecho nem assinatura. Os números das
  sentenças são os do texto («cap. 1 a 10» nas citações do DH 238-249); não há marcas `{§ n}`.
- Autoria e data: não é ato de um papa. É uma coletânea de testemunhos da Sé Apostólica e dos concílios
  africanos sobre a graça, ligada desde o séc. IX à carta de Celestino I aos bispos da Gália e por isso
  chamada «Capítulos de Celestino»; compôs-se em Roma, c. 435-442, e a autoria mais aceita é de Próspero de
  Aquitânia.

## Correções e variantes
- **Lição escolhida que muda o sentido (IX):** Mansi imprime «ut et nos *operatores* simus gratiae Dei» e dá à
  margem «cooperatores», lição da Igreja de Lião (*De tribus epistolis*); Migne tem «cooperatores», e o
  contexto da sentença (Deus age em nós o querer e o fazer, e nos deu o que exercer) pede o «co-». Ficou
  «cooperatores» («cooperadores da graça de Deus»), no original e na tradução. Decisão no
  `revisao-indiculus.json`.
- Variantes de Migne que não pesam e não entraram (ficou Mansi): sent. II «Numquid nos de eorum post haec»
  (Migne «Nam quid nos de eorum posthac», e Migne diz que a edição de Mogúncia tem «Numquid»); V «placet»
  (Migne «placeat»), «sic accipimus» (Migne «accepimus»), «literis» (Migne «litteris»); IX «contemplamur» (Migne «contemplemur»); X
  «apparuit» (Migne «apparuerit»); em toda parte «caritas» de Mansi, «charitas» em Migne (grafia). Mansi
  imprime «pronunciante», onde Migne tem «pronuntiante».
- Grafia: «i» no lugar de «j», «ae» no lugar de «æ», «iungeremus», «iuvenes» etc.; «tanquam», «literis»,
  «eumdem», «adstruere» ficam como em Mansi.
- As citações de Inocêncio I, de Zósimo, dos africanos e do concílio de Cartago, que Mansi põe em itálico,
  vão em itálico; as passagens de dentro delas («Nos tamen instinctu Dei, et cetera», que os africanos citam,
  e «Scientia inflat…», «Qui docet…») ficam dentro do mesmo itálico, para não picotar a citação.
- A sent. VII cita os cânones 3 a 5 do concílio de Cartago de 418 (cânones CXI a CXIII em `cartago-418`), na
  recensão de Isidoro, a mesma de Mansi t. 4: «qua iustificamur» (no Codex, «qua iustificatur homo»), «propter
  hoc tantum nos adiuvare» sem o «dominum nostrum» do Codex, «cognovimus» (Codex: «cognoverimus») e «etiam
  facere diligamus atque valeamus», a frase que confirma a emenda feita no cân. CXII de `cartago-418`. A
  tradução usa as mesmas palavras portuguesas dos cânones de Cartago, salvo onde o latim muda.

## Tradução
- Partiu do Magistério temático, que tem as sent. V e VI (as duas citações de Zósimo, eixo 5) e a VIII
  (eixo 1 e eixo 11), e os cânones de Cartago do eixo 5. Mudanças: *instinctu Dei* → «por impulso de Deus»
  (temático: «por inspiração de Deus»; «inspiração» fica para *inspirationibus*, que Mansi usa pouco depois,
  e «impulso» guarda a força de *instinctus*); na VIII tirei as referências (Cl 1,13; Rm 9,22-23), que o
  texto não dá, e pus «do Filho da sua caridade», como o latim, e «que se conceda o remédio da penitência»
  (singular, como *remedium*). As demais sentenças são novas.
- Termos: *sedes apostolica* → «Sé Apostólica»; *antistes*, *praesul* → «prelado»; *rectores Romanae
  ecclesiae* → «os que governaram a Igreja romana»; *beatae memoriae* (Inocêncio), *beatae recordationis*
  (Zósimo) → «de bem-aventurada memória», «de bem-aventurada recordação» (a tabela não tem esses dois);
  *regularis auctoritas* → «autoridade normativa»; *constitutiones* → «constituições»; *indiculus* →
  «índice»; *Quod…* dos títulos → «Que…»; *laeserit* → «feriu»; *exsufflatio* → «insuflação»;
  *exorcismus* → «exorcismo»; *sacramenta obsecrationum sacerdotalium* → «os sacramentos das orações
  sacerdotais» (VIII; *sacramenta* é aqui o que se faz e se diz nas orações transmitidas pelos apóstolos,
  e o temático já dizia «sacramentos»); *legem credendi lex statuat supplicandi* → «a lei da oração
  estabeleça a lei da fé» (decisão no `revisao-indiculus.json`); *perpessus* (I) → «tendo experimentado»;
  *in aeternum libertate deceptus* → «para sempre enganado pela sua liberdade»; *frenis* → «freios»;
  *in possessionem translata* → «passados à posse»; *non otioso contemplamur intuitu* → «não o
  contemplamos com olhar ocioso»; *operatores* → ver acima.
- A sent. I diz «Que… todos os homens perderam…» porque, em latim, o acusativo com infinitivo depende do
  *pronunciante Innocentio*; as sent. I a X, no latim, são todas orações sem verbo principal, que continuam o
  título de cada uma, e a tradução mantém isso, com o título no início do parágrafo.
- Escritura como o documento a cita: Pr 8,35 (LXX: *praeparatur voluntas a Domino*), Rm 8,14, Ef 6,12,
  Rm 7,24-25, 1Cor 15,10, 1Cor 8,1, Sl 93,10, 1Jo 4,7, Jo 15,5, Jo 12,31, Mt 12,29, Ef 4,8, Cl 1,13, Rm
  9,22-23, Mt 6,13; as referências não aparecem no texto.
