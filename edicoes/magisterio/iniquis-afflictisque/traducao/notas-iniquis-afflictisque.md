# Notas do tradutor: *Iniquis afflictisque* (Pio XI, 18 de novembro de 1926)

Carta encíclica, latim, sobre a perseguição à Igreja no México. Base: o texto latino do vatican.va, conferido palavra a
palavra, por script, com o OCR das *Acta Apostolicae Sedis* 18 (1926), n. 12, p. 465-477 (archive.org,
`sim_acta-apostolicae-sedis_1926-12-01_18_12`, folhas n4 a n16) e, nos pontos em que as duas fontes divergiam ou o
sentido pedia, na **imagem** da página (pp. 465, 467, 469, 472, 473, 474; as outras só pelo OCR). O vatican.va não
tem a versão inglesa (404): sem numeração, **não há marcas `{§ n}`**. O documento não tem títulos de seção. 15
parágrafos de texto, mais o cabeçalho, a bênção, o fecho e a assinatura; 9 notas (a numeração das AAS recomeça a cada
página; aqui é contínua, como no site). O extrator só deu blocos `<solto>` de menu e rodapé.

## 1. Correções do texto de base (vatican.va → original deste projeto)

O site traz uns sessenta erros de digitalização (letras trocadas: *c/e*, *h/l*, *t/c*; palavras partidas). Os de letra
evidente foram corrigidos pelas AAS e não se listam um a um. Os que merecem registro:

| vatican.va | corrigido (AAS) | onde |
|---|---|---|
| *quam inlustres viri* | *quam inlustres **ii** viri* (o site perdeu o «ii» no fim da linha) | p. 467 (imagem) |
| *repugnandique facilitate* | *facultate* («a faculdade de resistir») | p. 469 (imagem) |
| *ausilio*, *esco*, *atgne*, *esempli*, *essulatum*, *mesicanis* | *auxilio*, *esto*, *atque*, *exempli*, *exsulatum*, *mexicanis* | vários |
| *Hue / Mie / lime accedit… conatus* | *Huc*, *huc* | pp. 467, 473 |
| *Statu sen*, *ab hae Apostolica Sede*, *clerum* (*derum*) | *seu*, *hac*, *clerum* | pp. 470-472 |
| *arbitrinm*, *den.untiandum*, *Ecelesiam*, *Ilarissime* | *arbitrium*, *denuntiandum*, *Ecclesiam*, *clarissime* | vários |
| *pepercerint.Cum* (ponto sem espaço, já no impresso) | espaço posto | p. 467 |

Outras escolhas de forma:
- A chamada «[4]» (Ap 3,4): o site a põe depois de «omnes in Mexico artes adhibitae sunt»; as AAS a trazem depois de
  «quia digni sunt», que é a citação a que a nota se refere (o OCR das AAS tem «sunt ».'»). Voltou ao lugar das AAS.
- A nota 2 diz «Ezech., XIII, 3» no impresso e no site; o texto citado («non ascendistis ex adverso, neque
  opposuistis murum pro domo Israel, ut staretis in proelio») é **Ez 13,5** na Vulgata. Corrigido nas duas colunas.
- As AAS põem circunflexo nos ablativos em «-a» (*curâ*, *personâ iuridicâ*); o site os dá com grave. Tirados
  (como em *Acerba animi*).
- Itálico: *Constitutionem Politicam* e *passive* (as AAS os põem em itálico).
- Espaço antes de «;», «:» e dentro de «», e antes de vírgula («sacerdotibus , qui», «etiam , Venerabiles»): tirados.
- Cabeçalho pelas AAS, com a linha do título (*Iniquis afflictisque*), que as AAS não têm.
- Mantido como impresso: *conlegia*, *inlustres*, *unquam*, *Mexicum* (acusativo, «ao México»), *sons* («réu»).

## 2. Termos e escolhas

- **Foederatae Mexici Civitates** (endereço) → «Estados Unidos do México»; **Mexicana respublica** → «República
  Mexicana»; **Civitas / Status** (no interior da federação) → «Estado», «Cidade federada» (o texto usa os dois).
- **Purpurati Patres** → «Padres Purpurados» (os Cardeais, no Consistório de dezembro de 1925).
- **Numen** → «Divindade» (como em *Acerba animi*).
- **Decessor proximus** (que ratificou o protesto de 1917) → «Nosso Predecessor imediato» (Bento XV).
- **postridie calendas Februarias / Iulias** → «no dia 2 de fevereiro» (a carta consoladora, *Paterna sane sollicitudo*)
  e «no dia 2 de julho» (a lei Calles): as datas romanas passadas ao modo moderno.
- **Foedus religiosae libertati vindicandae** → «Liga para reivindicar a liberdade religiosa» (decisão 2 abaixo, junto
  de **Consilium Publicum** → «Conselho Público» e **Conventus nationis** → «Assembleia da nação»).
- **veluti capite deminutae** → «como se, por assim dizer, tivesse sido diminuída na sua condição jurídica» (decisão 1).
- **Sodalitates religiosae** → «Congregações religiosas»; **Societas Equitum Columbi** → «Sociedade dos Cavaleiros de
  Colombo»; **corona precatoria** → «terço»; **Matronae** → «Senhoras»; **Foedus socialisticum «Regionale Operarium
  Mexicanum»** → «Federação socialista … Regional Operária Mexicana».
- **Purpuratos… Gallicae eversionis martyribus** → «mártires da subversão da França» (os beatificados de outubro de 1926).
- **dilaudamus «quia digni sunt»** → «louvamo-los… “porque são dignos”»; aspas «…» do texto de base mantidas.
- Aspas «…» do próprio documento mantidas como no latim.
- Referências: Lc 22,53; Ez 13,5; At 5,29; Ap 3,4; Pr 21,30; Mt 16,18; At 10,38; Mt 10,17-25; Hilário de Poitiers,
  *Sobre a Trindade* VII, 4 (PL 10, 202), tal como no documento.

## 3. Passagens difíceis

- «Quod Nosmet ipsi… in luce totius catholici orbis iure meritoque collocemus»: oração consecutiva (tal exemplo que
  Nós o ponhamos à luz…): ficou «deram de si tal exemplo e espetáculo que Nós mesmos… o ponhamos… à luz de todo o orbe».
- «Huc accedit quod, cum civibus decem coniunctim, magistratui significare iubeantur…»: *cum* é preposição («juntamente
  com dez cidadãos»); o sujeito, os ministros sagrados, vem da frase anterior.
- «ex… Hilario teste»: citação livre de Hilário; ficou como o documento a dá.
- «quam quidem nobilissimam… ultionem… petere» (o perdão como vingança): «essa misericórdia como vingança nobilíssima».
- «Graviora quidem… minitentur; verum quo pacto superes…»: concessiva seguida de pergunta retórica na 2.ª pessoa do
  singular, mantida.
- O período latino longo foi partido em frases quando, inteiro, ficaria confuso (§ 2 e § 3 do texto).
