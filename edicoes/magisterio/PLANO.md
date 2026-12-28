# Magistério na Biblioteca (desde 2026-10-26)

Pedido do Gere: os documentos do Magistério em domínio público, dentro de «Igreja Católica», dentro
do Catolicismo; do mais recente livre (Pio XI) para o mais antigo. Começa pelos 10 que já têm
português no vatican.va: essas traduções são protegidas (© Dicastério para a Comunicação), então a
nossa é nova, do texto oficial. A fila e o resto da lista estão em `taioe.com.br/admin/sugestoes/`
(categoria «Catolicismo: Magistério»; rotina em `../../../rotinas/sugestoes.md`).

## Decisões (com o Gere, 26/10)

- Autor «Igreja Católica» (`igreja-catolica`, coletivo), gênero «Magistério»; na página do gênero, os
  documentos por data, sob o nome do papa (`grupo`). Cada documento abre direto na leitura
  (`documento: True`), com «Anterior» e «Seguinte» entre eles.
- Tradução com o original ao lado (latim; italiano na *Tra le sollecitudini*); só as notas do próprio
  documento; sem comentários. Numeração: a da versão inglesa do vatican.va (marcas `{§ n}`), salvo
  quando o documento tem a sua.
- Termos fixos em `CONVENCOES.md`, sem fila de revisão para o Gere.

## Como se faz um documento

1. Original e tradução em `<doc>/original/<doc>.txt` e `<doc>/traducao/<doc>.txt` (um subagente
   forte por documento; notas do tradutor em `traducao/notas-<doc>.md`).
2. `python3 edicoes/magisterio/conferir.py <doc>` sem ✗; leitura de conferência pelo principal.
3. Correções do texto de base em `CORRECOES` de `obras.py`; `python3 edicoes/magisterio/obras.py <doc>`.
   Documento que não está nas _Acta_ (AAS/ASS), como os de antes de 1865 (Bullarium, Atti de Pio IX,
   Acta Gregorii XVI, edições avulsas): entrada em `BASE` (a frase do texto de base e as fontes, prontas);
   a citação em `DOCS` fica só como registro. Concílio: o 4º campo de `DOCS` leva o grupo («Concílio
   Vaticano I») e a `ABERTURA` diz o papa que promulgou.
4. `python3 ferramentas/traducoes.py magisterio/<doc>`, `node ferramentas/site/gerar.mjs`,
   `node ferramentas/site/conferir.mjs`; PR com `public/`, `enderecos.json` e `obras.sql`; Catálogo
   `ferramentas/sql/obras.sql` no teste e na produção; merge; conferir no site.
5. Na página de sugestões, o pedido sai de «Pedidos» quando entra no ar.

## Os 10 primeiros (pedidos de 26/10)

| ordem | documento | papa | data | língua | palavras | estado |
|---|---|---|---|---|---|---|
| 1 | *Divini Redemptoris* | Pio XI | 1937 | latim | ~11 mil | no ar (PR #43) |
| 2 | *Quadragesimo Anno* | Pio XI | 1931 | latim | ~14,7 mil | no ar (2º lote) |
| 3 | *Divini Illius Magistri* | Pio XI | 1929 | latim | ~10,8 mil | no ar (PR #43) |
| 4 | *Mortalium Animos* | Pio XI | 1928 | latim | ~3,3 mil | no ar (PR #43) |
| 5 | *Maximum Illud* | Bento XV | 1919 | latim | ~4,3 mil | no ar (PR #43) |
| 6 | *Pascendi Dominici Gregis* | São Pio X | 1907 | latim | ~14,8 mil | no ar (2º lote) |
| 7 | *Tra le sollecitudini* | São Pio X | 1903 | italiano | ~3,2 mil | no ar (PR #43) |
| 8 | *Rerum Novarum* | Leão XIII | 1891 | latim | ~9,5 mil | no ar (2º lote) |
| 9 | *Immortale Dei* | Leão XIII | 1885 | latim | ~6,5 mil | no ar (2º lote) |
| 10 | *Humanum Genus* | Leão XIII | 1884 | latim | ~5,5 mil | no ar (2º lote) |

## Pedidos de 29/10 (3º lote)

| documento | papa | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Mit brennender Sorge* | Pio XI | 1937 | alemão | ~8 mil | no ar (3º lote); numeração do texto alemão (1–53) |
| *Casti Connubii* | Pio XI | 1930 | latim | ~13 mil | no ar (3º lote); parágrafos das _Acta_ |
| *Quas Primas* | Pio XI | 1925 | latim | ~5 mil | no ar (3º lote) |
| *Spiritus Paraclitus* | Bento XV | 1920 | latim | ~10 mil | no ar (3º lote) |

Uma decisão de cada nas pendências («Biblioteca: traduções»): `revisao-<documento>.json` nesta pasta.

## Pedidos de 02/11

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Lamentabili sane exitu* | Santo Ofício, aprovado por São Pio X | 1907 | latim | ~2,2 mil | pronto na branch `pedido-lamentabili`; numeração própria (1–65) |

- Decreto de congregação romana (não ato do próprio papa): fica sob «Igreja Católica», como os outros,
  no grupo do papa que o aprovou (São Pio X); a apresentação diz «Decreto do Santo Ofício… aprovado e
  confirmado por São Pio X» (`ABERTURA` em `obras.py`). Sem página no vatican.va: a base é o PDF das ASS
  (url do texto `None` em `DOCS`; a fonte do site fica só a das _Acta_). As notas «N. R.» das ASS
  (da redação) ficaram de fora (`SEM_NOTAS`); é a decisão de `revisao-lamentabili.json`.

## Pedidos de 02/11 (noite; branch `pedido-magisterio-5`)

| documento | papa | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Miserentissimus Redemptor* | Pio XI | 1928 | latim | ~3,8 mil | pronto na branch; fecha com a oração de reparação (`## `) |
| *Studiorum Ducem* | Pio XI | 1923 | latim | ~4,7 mil | pronto na branch; sem `{§}` (o vatican.va não tem a versão inglesa); fecha com a oração de Santo Tomás |
| *Rerum Ecclesiae* | Pio XI | 1926 | latim | ~5 mil | pronto na branch; o vatican.va só tem o inglês: base o PDF das AAS (url do texto `None`), notas em numeração contínua nossa |

Duas decisões de cada nas pendências (`revisao-<documento>.json`).

## Pedidos de 05/11 (branch `pedido-magisterio-6`)

| documento | papa | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Ad Catholici Sacerdotii* | Pio XI | 1935 | latim | ~13,4 mil (com 171 notas) | pronto na branch; partes I–IV do documento; a p. 35 das AAS falta no PDF (§ 57–60 só pelo vatican.va) |
| *Non Abbiamo Bisogno* | Pio XI | 1931 | italiano | ~9,4 mil | pronto na branch; partes I–V; grafia do vatican.va (moderniza a das AAS), palavras pelas AAS |

Duas decisões de cada nas pendências (`revisao-<documento>.json`). Método novo: comparação palavra a palavra do
texto do site com o OCR das AAS por script (as divergências apontam os erros dos dois lados) e tradução dividida
em partes entre tradutores com termos fixos, uniformizada no fim.

## Pedidos de 23/11

| documento | papa | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Ubi Arcano Dei Consilio* | Pio XI | 1922 | latim | ~7,1 mil (59 notas) | no ar; 67 parágrafos das _Acta_ (o site juntava dois), ~40 erros do site corrigidos; 2 decisões nas pendências |
| *Pacem, Dei Munus Pulcherrimum* | Bento XV | 1920 | latim | ~2,5 mil (24 notas) | no ar; o site e as _Acta_ vêm do mesmo OCR: ~40 erros corrigidos pela gramática e pelos textos citados; 2 decisões nas pendências |
| *Humani Generis Redemptionem* | Bento XV | 1917 | latim | ~3,1 mil (39 notas) | no ar; site conferido com o OCR das _Acta_, ~30 erros corrigidos (3 mudam o sentido); 2 decisões nas pendências |
| *Lacrimabili Statu* | São Pio X | 1912 | latim | ~1,2 mil (sem notas) | no ar; o site não tem o latim: transcrito do PDF das AAS, 12 erros corrigidos; 2 decisões nas pendências |
| *Quam Singulari* (decreto da Congregação dos Sacramentos) | São Pio X | 1910 | latim | ~2 mil (11 notas) | no ar; sem página no site: transcrito do PDF das AAS, 16 erros corrigidos; partiu dos trechos do Magistério temático; 2 decisões nas pendências |

## Pedidos de 30/11

Da lista de sugestões, em ordem cronológica reversa. Os 10 primeiros foram um PR cada (#137 a #146); os 12
seguintes, traduzidos em paralelo, foram juntos num só (branch `pedido-libertas`), e os 10 depois deles também
(branch `pedido-auctorem-fidei`). Duas decisões de cada nas pendências (`revisao-<documento>.json`); nas sessões
de Trento, a de _synodus_ («Concílio») fica só na da Sessão XIII e vale para as quatro e a _Dei Filius_. Palavras:
as do original. As sessões de Trento levam o título «Concílio de Trento, Sessão N» e o grupo «Concílio de Trento».

| documento | papa/concílio | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Sacra Tridentina Synodus* (decreto da Congregação do Concílio) | São Pio X | 1905 | latim | ~1,5 mil | pronto (no ar, PR #137) |
| *Acerbo Nimis* | São Pio X | 1905 | latim | ~3,5 mil | pronto (no ar, PR #138) |
| *Ad Diem Illum Laetissimum* | São Pio X | 1904 | latim | ~4,6 mil | pronto (no ar) |
| *E Supremi* | São Pio X | 1903 | latim | ~3,4 mil | pronto (no ar) |
| *Mirae Caritatis* | Leão XIII | 1902 | latim | ~4,4 mil | pronto (no ar) |
| *Annum Sacrum* | Leão XIII | 1899 | latim | ~2,1 mil | pronto (no ar) |
| *Divinum Illud Munus* | Leão XIII | 1897 | latim | ~5,1 mil | pronto (no ar) |
| *Apostolicae Curae* | Leão XIII | 1896 | latim | ~3,7 mil | pronto (no ar) |
| *Satis Cognitum* | Leão XIII | 1896 | latim | ~10,5 mil | pronto (no ar; sem página no site, do PDF das ASS) |
| *Providentissimus Deus* | Leão XIII | 1893 | latim | ~8 mil | pronto (no ar, PR #146) |
| *Libertas Praestantissimum* | Leão XIII | 1888 | latim | ~7,4 mil | pronto |
| *In Plurimis* | Leão XIII | 1888 | latim | ~4,9 mil | pronto (conferido com a Desclée, vol. III) |
| *Arcanum Divinae Sapientiae* | Leão XIII | 1880 | latim | ~6,3 mil | pronto; § 6 _plus una_ e § 5 _procreationibus_ confirmados pela Desclée, vol. I |
| *Aeterni Patris* | Leão XIII | 1879 | latim | ~6,1 mil | pronto (conferido com as _Acta Leonis XIII_, vol. I) |
| *Pastor Aeternus* | Concílio Vaticano I | 1870 | latim | ~2,3 mil | pronto |
| *Dei Filius* | Concílio Vaticano I | 1870 | latim | ~3,2 mil | pronto |
| *Quanta Cura* (com o _Syllabus_) | Pio IX | 1864 | latim | ~5,7 mil | pronto |
| *Ineffabilis Deus* | Pio IX | 1854 | latim | ~4,6 mil | pronto (fora das _Acta_: duas edições de 1855) |
| *Qui Pluribus* | Pio IX | 1846 | latim | ~4,4 mil | pronto (fora das _Acta_: _Atti_ de Pio IX) |
| *In Supremo Apostolatus* | Gregório XVI | 1839 | latim | ~1,3 mil | pronto (fora das _Acta_: _Acta Gregorii XVI_; frase central restituída) |
| *Mirari Vos* | Gregório XVI | 1832 | latim | ~3,7 mil | pronto (reimpressa nas ASS 4) |
| *Vix Pervenit* | Bento XIV | 1745 | latim | ~1,8 mil | pronto (fora das _Acta_: _Bullarium_; sem notas) |
| *Auctorem Fidei* | Pio VI | 1794 | latim | ~9,6 mil | pronto (impressão romana de 1794; 85 proposições) |
| *Immensa Pastorum* | Bento XIV | 1741 | latim | ~1,3 mil | pronto (_Bullarium_ de Bento XIV; sem notas) |
| *Unigenitus Dei Filius* | Clemente XI | 1713 | latim | ~3,5 mil | pronto (_Bullarium_ de Turim; 101 proposições) |
| *Iniunctum Nobis* (Profissão de fé tridentina) | Pio IV | 1564 | latim | ~0,9 mil | pronto (_Canones et decreta_, Leipzig 1854) |
| Sessão XXII (sacrifício da Missa) | Concílio de Trento | 1562 | latim | ~1,8 mil | pronto (base Leipzig 1854, conferida com 1564) |
| Sessão XIII (Eucaristia) | Concílio de Trento | 1551 | latim | ~1,9 mil | pronto (base Roma 1564) |
| Sessão VI (justificação) | Concílio de Trento | 1547 | latim | ~4,1 mil | pronto (base Roma 1564) |
| Sessão IV (Escrituras e tradições) | Concílio de Trento | 1546 | latim | ~0,8 mil | pronto (base Roma 1564) |
| *Sublimis Deus* | Paulo III | 1537 | latim | ~0,4 mil | pronto (a bula em fac-símile, Cuevas 1914) |
| *Exsurge Domine* | Leão X | 1520 | latim | ~4,2 mil | pronto (_Bullarium_ de Turim; 41 proposições) |

## Pedidos de 02/12

Os 10 seguintes da lista, traduzidos em paralelo e juntos num só PR (branch `pedido-cantate-domino`): os
primeiros do Magistério anteriores a 1500 e os primeiros em grego (`'grc': 'grego'` em `ADJETIVO`; o site já
tinha o grego das obras dos Padres). Duas decisões de cada nas pendências. Os concílios e os símbolos têm grupo
próprio («Concílio de Florença», «Símbolos da fé» etc.); documento sem papa nem concílio, como os símbolos,
leva a linha de datas em `DATAS` (`obras.py`). Palavras: as do original.

| documento | papa/concílio | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Cantate Domino* (união com os coptas) | Concílio de Florença | 1442 | latim | ~3,5 mil | pronto (_Bullarium_ de Turim) |
| *Laetentur Caeli* (união com os gregos) | Concílio de Florença | 1439 | latim | ~1,3 mil | pronto (_Bullarium_ de Turim + Mansi) |
| *Benedictus Deus* | Bento XII | 1336 | latim | ~1,1 mil | pronto (_Bullarium_ de Turim) |
| *Unam Sanctam* | Bonifácio VIII | 1302 | latim | ~0,8 mil | pronto (Friedberg, com as lições do registro) |
| Constituições 1, 2, 3 e 21 | Concílio de Latrão IV | 1215 | latim | ~2,3 mil | pronto (Mansi + _Decretales_) |
| Definição sobre as imagens, com os anátemas | Concílio de Niceia II | 787 | grego | ~1,8 mil | pronto (Mansi + Hardouin; sem os 22 cânones) |
| Cânones sobre a graça | Concílio de Orange II | 529 | latim | ~2,3 mil | pronto (Maassen, MGH) |
| Símbolo *Quicumque* (atanasiano) | Símbolos da fé | c. 500 | latim | ~0,7 mil | pronto (Ommanney 1897; 40 versículos) |
| *Famuli Vestrae Pietatis* (carta a Anastásio) | São Gelásio I | 494 | latim | ~2,1 mil | pronto (Thiel 1868) |
| Definição de fé e 27 cânones | Concílio de Calcedônia | 451 | grego | ~3,5 mil | pronto (Mansi + Bright; cân. 28 em nota) |

## Pedidos de 03/12

Os 6 que restavam na lista (menos o Catecismo Romano, que fica por último) e os 4 primeiros da reserva ainda não
feitos (`anexos/sugestoes-pesquisa.md`, «Reserva»), traduzidos em paralelo e juntos num só PR (branch
`pedido-tomus-ad-flavianum`; regras dos agentes em `/mnt/arquivos/claude-tmp/magisterio-0312/BRIEF.md`, só no desktop;
cada um grava `<doc>/entrada.py`, colado no `obras.py` pelo `scripts/integrar.py` dali). Duas decisões de cada nas
pendências. Constantinopla I tem o Símbolo em grego; o «Símbolo niceno-constantinopolitano» é a forma latina do Missal
(com o _Filioque_), no grupo «Símbolos da fé». Na reserva, os próximos são *Vehementer Nos* (1906) e
*Praestantia Scripturae* (1907), depois *Graves de Communi Re* etc.

| documento | papa/concílio | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Divini Cultus Sanctitatem* | Pio XI | 1928 | latim | ~2,3 mil | pronto (site conferido com as AAS 21) |
| *Providentissima Mater Ecclesia* (promulga o Código de 1917) | Bento XV | 1917 | latim | ~1 mil | pronto (só nas AAS 9, parte II; sem o Código) |
| *Divino Afflatu* | São Pio X | 1911 | latim | ~1,3 mil | pronto (sem as rubricas anexas) |
| Resposta sobre os três primeiros capítulos do Gênesis | Comissão Bíblica (São Pio X) | 1909 | latim | ~0,5 mil | pronto (AAS 1) |
| *Tomus ad Flavianum* | São Leão Magno | 449 | latim | ~2,5 mil | pronto (Ballerini/PL 54, conferido com Schwartz, ACO) |
| Cartas de Cirilo, sentença e decreto sobre a fé | Concílio de Éfeso | 431 | grego | ~4,6 mil | pronto (Mansi IV + Bindley 1906; com os 12 anatematismos) |
| Símbolo, mensagem a Teodósio e cânones 1-7 | Concílio de Constantinopla I | 381 | grego | ~1,3 mil | pronto (Mansi III e VI + Bright) |
| Símbolo niceno-constantinopolitano (Credo da Missa) | Símbolos da fé | 381 | latim | ~0,2 mil | pronto (Missal, Pustet 1894, conferido com 1570) |
| Símbolo e 20 cânones | Concílio de Niceia I | 325 | grego | ~1,7 mil | pronto (Mansi II + Bright) |
| Símbolo dos Apóstolos | Símbolos da fé | séc. III/VIII | latim | 76 | pronto (Breviário, Pustet 1888, conferido com 1568) |

Para uniformizar depois: o Símbolo dentro de `niceia-ii` usa outras palavras que `calcedonia` e `constantinopla-i`
(«Filho unigênito de Deus», «Senhor e que dá a vida», «Confesso/Espero»); no Magistério temático, o eixo 4 traduz o
§ 4 do *Tomus* por «nestas baixezas do mundo» (aqui, «regiões ínfimas»).

## Pedidos de 04/12

Os 10 seguintes da reserva, na ordem dela (branch `pedido-praestantia-scripturae`, mesmo método de 03/12, com o brief em
`/mnt/arquivos/claude-tmp/magisterio-0412/`). Duas decisões de cada. A *Au Milieu des Sollicitudes* é o primeiro em
francês (`'fr'` em `ADJETIVO`). Na reserva, os próximos são *Sapientiae Christianae* (1890), *Quamquam Pluries* (1889),
*Supremi Apostolatus Officio* (1883), *Diuturnum Illud* (1881), *Quod Apostolici Muneris* (1878) etc.

| documento | papa | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Praestantia Scripturae* | São Pio X | 1907 | latim | ~0,8 mil | pronto (grafia e notas pelo fac-símile das ASS 40) |
| *Vehementer Nos* | São Pio X | 1906 | latim | ~3,3 mil | pronto (dois erros do site mudavam o sentido) |
| *Graves de Communi Re* | Leão XIII | 1901 | latim | ~3,4 mil | pronto (sem latim no site: ASS 33 + Bonne Presse) |
| *Testem Benevolentiae* | Leão XIII | 1899 | latim | ~2,8 mil | pronto (metade partiu do Magistério temático) |
| *Officiorum ac Munerum* | Leão XIII | 1897 | latim | ~3,1 mil | pronto (com os _Decreta generalia_, arts. 1-49) |
| *Longinqua* | Leão XIII | 1895 | latim | ~3,6 mil | pronto |
| *Litteras a Vobis* (aos bispos do Brasil) | Leão XIII | 1894 | latim | ~1,3 mil | pronto (o site intercala outra carta no § 6: tirada) |
| *Praeclara Gratulationis Publicae* | Leão XIII | 1894 | latim | ~3,8 mil | pronto (~40 erros do site) |
| *Quarto Abeunte Saeculo* | Leão XIII | 1892 | latim | ~1,5 mil | pronto |
| *Au Milieu des Sollicitudes* | Leão XIII | 1892 | francês | ~5,4 mil | pronto (palavras das ASS, grafia do site) |

## Pedidos de 05/12

Os 10 seguintes da reserva (branch `pedido-sapientiae-christianae`, brief em `/mnt/arquivos/claude-tmp/magisterio-0512/`),
os primeiros conferidos só no fac-símile verdadeiro (Internet Archive), com a entrada em `FACSIMILE`, e com uma releitura
inteira de cada tradução por outro agente. Duas decisões de cada. Na reserva, os próximos são *Ex Quo Singulari* (1742),
*In Eminenti* (1738), *Cum Occasione* (1653), *Quo Primum* e *Regnans in Excelsis* (1570) e as sessões de Trento.

| documento | papa | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Sapientiae Christianae* | Leão XIII | 1890 | latim | ~6,5 mil | pronto (~40 erros do site) |
| *Quamquam Pluries* | Leão XIII | 1889 | latim | ~1,6 mil | pronto (sem a oração a São José, impressa à parte) |
| *Supremi Apostolatus Officio* | Leão XIII | 1883 | latim | ~1,9 mil | pronto (sem latim no site: das imagens das ASS 16) |
| *Diuturnum Illud* | Leão XIII | 1881 | latim | ~3,9 mil | pronto |
| *Quod Apostolici Muneris* | Leão XIII | 1878 | latim | ~2,9 mil | pronto (notas e parágrafos das ASS) |
| *Tuas Libenter* | Pio IX | 1863 | latim | ~2,1 mil | pronto (_Pii IX Acta_ I/3; três emendas pela ed. de 1865) |
| *Quanto Conficiamur Moerore* | Pio IX | 1863 | latim | ~2,7 mil | pronto (_Pii IX Acta_ I/3) |
| *Singulari Nos* | Gregório XVI | 1834 | latim | ~1,3 mil | pronto (_Acta Gregorii XVI_ I) |
| *Providas Romanorum* | Bento XIV | 1751 | latim | ~2,1 mil | pronto (_Bullarium_ III, Veneza; com a *In Eminenti* dentro) |
| *Quod Aliquantum* | Pio VI | 1791 | latim | ~14 mil | pronto (impressão de 1791, BSB; 117 notas) |

## Pedidos de 05/12 (2º lote)

Os 10 seguintes da reserva (branch `pedido-ex-quo-singulari`, brief em `/mnt/arquivos/claude-tmp/magisterio-0512b/`),
mesmo método do 1º lote do dia (fac-símile, releitura inteira por um segundo agente). Trento: só doutrina, cânones e
decretos doutrinais, sem os de reforma (na XXIV entra o *Tametsi*). Na reserva, os próximos são *Apostolici Regiminis*
(Latrão V), *Cum Praeexcelsa* (Sisto IV), *Exultate Deo* (Florença), *Fidei Catholicae* (Vienne) e a profissão de fé de
Miguel Paleólogo (Lyon II).

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Ex Quo Singulari* | Bento XIV | 1742 | latim | ~8,4 mil | pronto (com a *Ex Illa Die* de Clemente XI dentro) |
| *In Eminenti* | Clemente XII | 1738 | latim | ~0,9 mil | pronto (_Bullarium_ de Luxemburgo; partiu da `providas-romanorum`) |
| *Cum Occasione* | Inocêncio X | 1653 | latim | ~0,7 mil | pronto (_Bullarium_ de Turim XV + Cocquelines) |
| *Quo Primum* | São Pio V | 1570 | latim | ~1,2 mil | pronto (Turim VII; a cláusula final do Missal de Veneza de 1570) |
| *Regnans in Excelsis* | São Pio V | 1570 | latim | ~0,8 mil | pronto (Turim VII + Cocquelines) |
| Trento, Sessão XXV | Concílio de Trento | 1563 | latim | ~1,3 mil | pronto (purgatório, santos e imagens, indulgências) |
| Trento, Sessão XXIV | Concílio de Trento | 1563 | latim | ~1,5 mil | pronto (matrimônio e *Tametsi*) |
| Trento, Sessão XXIII | Concílio de Trento | 1563 | latim | ~1,1 mil | pronto (Ordem) |
| Trento, Sessão XXI | Concílio de Trento | 1562 | latim | ~1,0 mil | pronto (comunhão sob as duas espécies) |
| Trento, Sessão XIV | Concílio de Trento | 1551 | latim | ~4,4 mil | pronto (Penitência e Extrema-Unção) |

A decisão da XXIV sobre Ef 5,32 (*sacramentum*: «sacramento» ou «mistério») é a mesma da *Casti Connubii* § 80: a
resposta vale para as duas.

## Pedidos de 07/12

Os 10 últimos da reserva (branch `pedido-apostolici-regiminis`, brief em `/mnt/arquivos/claude-tmp/magisterio-0712/`),
mesmo método (fac-símile, releitura inteira por um segundo agente). **A reserva acabou**: o próximo lote pede um novo
levantamento (`../../../anexos/sugestoes-pesquisa.md`).

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Apostolici Regiminis* | Concílio de Latrão V (Leão X) | 1513 | latim | ~0,6 mil | pronto (_Bullarium_ de Turim V + Mansi 32) |
| *Cum Praeexcelsa* | Sisto IV | 1477 | latim | ~0,6 mil | pronto (_Extravagantes communes_, Friedberg 1881) |
| *Exultate Deo* | Concílio de Florença (Eugênio IV) | 1439 | latim | ~3,8 mil | pronto (Turim V + Mansi 31; o Símbolo, o *Quicumque* e a *Laetentur Caeli* no «etc.» do impresso) |
| *Fidei Catholicae* | Concílio de Vienne (Clemente V) | 1312 | latim | ~0,5 mil | pronto (_Clementinae_, Friedberg) |
| Profissão de fé de Miguel Paleólogo | Concílio de Lyon II | 1274 | latim | ~1,0 mil | pronto (Mansi 24 + Denzinger 1900) |
| *Eius Exemplo* | Inocêncio III | 1208 | latim | ~1,5 mil | pronto (Migne PL 215) |
| Constantinopla III, definição | Concílio de Constantinopla III | 681 | grego | ~1,8 mil | pronto (Mansi 11) |
| Constantinopla II, anátemas | Concílio de Constantinopla II | 553 | latim | ~2,1 mil | pronto (Mansi 9, com o fim da sentença) |
| Fórmula de Hormisdas | São Hormisdas | 517/519 | latim | ~0,3 mil | pronto (Thiel 1868, forma de 517) |
| 1 Clemente | São Clemente de Roma | c. 96 | grego | ~9,9 mil | pronto (Lightfoot-Harmer 1891, conferido com Lake 1912) |

O *Magistério temático* omite o «não» na *Fidei Catholicae* (§ 1), o que inverte a proposição condenada: corrigir lá.

## Pedidos de 07/12 (lote 4)

Nova reserva (`../../../anexos/sugestoes-pesquisa.md`, «Reserva 2»): os documentos que o *Magistério temático* cita e a
Biblioteca não tinha. Branch `pedido-cartago-418`, brief em `/mnt/arquivos/claude-tmp/magisterio-0712b/`; mesmo método.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Cânones sobre o pecado original e a graça | Concílio de Cartago | 418 | latim | ~1,1 mil | pronto (Mansi 3, conferido com Mansi 4, recensão de Isidoro) |
| *Indiculus* | atribuído a São Celestino I | c. 435–442 | latim | ~2 mil | pronto (Mansi 4 + Migne PL 51) |
| *Tomus Damasi* | Sínodo romano sob Dâmaso | 382 | latim | ~0,7 mil | pronto (Migne PL 13 + Mansi 3) |
| Símbolo de Toledo XI | Concílio de Toledo XI | 675 | latim | ~2,8 mil | pronto (Migne PL 84 + Mansi 11) |
| Cânones do Sínodo de Latrão | Sínodo de Latrão (Martinho I) | 649 | latim | ~2 mil | pronto (Mansi 10 + Hardouin 3) |
| *Humani generis* | Pelágio I | 557 | latim | ~1,2 mil | pronto (Migne PL 69 + Hardouin 3) |
| Erros de Abelardo | Concílio de Sens e Inocêncio II | 1140/41 | latim | ~0,8 mil | pronto (Mansi 21 + PL 179 + Denzinger 1900) |
| *Ad abolendam* | Lúcio III | 1184 | latim | ~0,9 mil | pronto (Mansi 22 + Friedberg) |
| *Ad nostrum qui* | Concílio de Vienne | 1312 | latim | ~0,5 mil | pronto (Friedberg, *Clementinae*) |
| *In agro dominico* | João XXII | 1329 | latim | ~1,3 mil | pronto (Denifle 1886 + Raynaldi) |

O *Magistério temático* traduziu o Toledo XI e o *Tomus Damasi* do texto crítico do DH, que difere das edições antigas
(«com os santos anjos e os homens» × *cum sanctis omnibus*; «é herege» × *anathema sit*): não é erro de lá.

## Pedidos de 07/12 (lote 5)

Da «Reserva 2». Branch `pedido-toledo-i`, brief em `/mnt/arquivos/claude-tmp/magisterio-0712c/`; mesmo método.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Regra de fé e anátemas | Concílio de Toledo I | 400 | latim | ~0,9 mil | pronto (Mansi 3, redação longa de 447, + Hahn 1842) |
| Anatematismos contra Orígenes | Sínodo de Constantinopla | 543 | grego | ~0,6 mil | pronto (Mansi 9) |
| Capítulos sobre a predestinação | Sínodo de Quiercy | 853 | latim | ~0,4 mil | pronto (Sirmond 1629 + Hincmar + Denzinger 1900) |
| Cânones sobre a predestinação (I–VI) | Sínodo de Valence | 855 | latim | ~1,7 mil | pronto (Sirmond 1629 + Denzinger 1900) |
| Cânones (I–XXVII) | Concílio de Constantinopla IV | 870 | latim (Anastácio) | ~7 mil | pronto (Mansi 16); o «Terminus» (definição, col. 179–189) ficou para outra rodada |
| *Eximiam tuam* | Pio IX | 1857 | latim | ~1,2 mil | pronto (*Acta* 1865 + Ratisbona) |
| *Gravissimas inter* | Pio IX | 1862 | latim | ~1,9 mil | pronto (*Acta* 1865 + *Pii IX Acta* + ASS 8) |
| *Inscrutabili Dei consilio* | Leão XIII | 1878 | latim | ~2,8 mil | pronto (ASS 10) |
| *Post obitum* | Santo Ofício | 1887 | latim | ~1,7 mil | pronto (ASS 20 + Denzinger 1900 e 1911) |
| *Lux veritatis* | Pio XI | 1931 | latim | ~6,6 mil | pronto (AAS 23, fac-símile) |

## Pedidos de 07/12 (lote 6)

Da «Reserva 2». Branch `pedido-arles-473`, brief em `/mnt/arquivos/claude-tmp/magisterio-0712d/`; mesmo método.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta de Lúcido | Concílio de Arles | c. 473 | latim | ~0,5 mil | pronto (Engelbrecht, CSEL 21, + Sirmond) |
| Discurso e símbolo de Paulino | Sínodo de Friuli | 796/797 | latim | ~5,2 mil | pronto (Werminghoff, MGH Concilia II,1); os 14 capítulos de disciplina ficaram fora |
| Símbolo de Toledo XVI | Concílio de Toledo XVI | 693 | latim | ~2,2 mil | pronto (Mansi 12 + Migne PL 84) |
| *Singulari quadam* | Pio IX | 1854 | latim | ~1,9 mil | pronto (*Acta* 1865) |
| *Nostis et nobiscum* | Pio IX | 1849 | latim | ~5,3 mil | pronto (*Acta* 1865) |
| *Commissum divinitus* | Gregório XVI | 1835 | latim | ~2,9 mil | pronto (*Acta Gregorii XVI* 1901) |
| *Militantis Ecclesiae* | Leão XIII | 1897 | latim | ~2,1 mil | pronto (ASS 30) |
| *Notre charge apostolique* | São Pio X | 1910 | francês | ~8,7 mil | pronto (AAS 2) |
| *Ad salutem humani* | Pio XI | 1930 | latim | ~10 mil | pronto (AAS 22) |
| *Caritate Christi compulsi* | Pio XI | 1932 | latim | ~4,8 mil | pronto (AAS 24) |

## Pedidos de 07/12 (lote 7)

Da «Reserva 2», documentos curtos do DH. Branch `pedido-braga-i`, brief em `/mnt/arquivos/claude-tmp/magisterio-0712e/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Consulenti tibi* | Santo Inocêncio I | 405 | latim | ~1,4 mil | pronto (Migne PL 20) |
| Anátemas contra os priscilianistas | Concílio de Braga I | 561 | latim | ~1,3 mil | pronto (Migne PL 84 + Denzinger 1911) |
| Atas do sínodo romano contra Aldeberto e Clemente | Sínodo romano (Zacarias) | 745 | latim | ~3 mil | pronto (Mansi 12) |
| Símbolo contra Gilberto Porretano | Concílio de Reims | 1148 | latim | ~0,2 mil | pronto (Mansi 21 + Denzinger 1900) |
| *Ne super his* | João XXII (bula de Bento XII) | 1334/35 | latim | ~0,9 mil | pronto (Raynaldi-Theiner + Mansi 25) |
| Artigos de Nicolau de Autrecourt | Clemente VI | 1346 | latim | ~4,9 mil | pronto (*Chartularium Univ. Paris.* II) |
| 65 proposições laxistas | Inocêncio XI (Santo Ofício) | 1679 | latim | ~2,1 mil | pronto (*Bullarium* de Turim 19 + Denzinger 1911) |
| *Caelestis Pastor* (Molinos) | Inocêncio XI | 1687 | latim | ~3,5 mil | pronto (*Bullarium* de Turim 19) |
| 31 proposições jansenistas | Alexandre VIII (Santo Ofício) | 1690 | latim | ~1 mil | pronto (*Bullarium* de Turim 20 + Denzinger 1900) |
| *Cum alias* (Fénelon) | Inocêncio XII | 1699 | latim | ~1,4 mil | pronto (*Bullarium* de Turim 20) |

## Pedidos de 07/12 (lote 8)

Documentos do DH, sobretudo curtos. Branch `pedido-toledo-iv`, brief em `/mnt/arquivos/claude-tmp/magisterio-0712f/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta a Dionísio de Alexandria (fragmento) | São Dionísio | c. 262 | grego | ~0,8 mil | pronto (Denzinger 1900, n. 48; Migne PG 25 não conferido) |
| Profissão de fé (cap. I) | Concílio de Toledo IV | 633 | latim | ~0,7 mil | pronto (Migne PL 84 + Mansi 10) |
| Símbolo (cap. I) | Concílio de Toledo VI | 638 | latim | ~0,9 mil | pronto (Migne PL 84 + Mansi 10) |
| Artigos de Wyclif e de Hus | Concílio de Constança | 1415 | latim | ~4,5 mil | pronto (Mansi 27, dois exemplares) |
| *Inter cunctas* | Martinho V | 1418 | latim | ~4 mil | pronto (*Bullarium* de Turim 4 + Mansi 27); os rols de Wyclif e Hus ficam no documento anterior |
| Teses de Bautain | — | 1840 | latim | ~0,2 mil | pronto (Denzinger 1900) |
| Teses de Bonnetty | Congregação do Índice | 1855 | latim | ~0,2 mil | pronto (Denzinger 1900 + ASS 3) |
| Proposições ontologistas | Santo Ofício | 1861 | latim | ~0,3 mil | pronto (ASS 3) |
| Respostas de 1905 | Pontifícia Comissão Bíblica | 1905 | latim | ~0,3 mil | pronto (ASS 37 e 38) |
| A ciência da alma de Cristo | Santo Ofício | 1918 | latim | ~0,2 mil | pronto (AAS 10) |

## Pedidos de 07/12 (lote 9)

Documentos do DH, sobretudo curtos. Branch `pedido-berengario`, brief em `/mnt/arquivos/claude-tmp/magisterio-0712g/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Congratulamur vehementer* | São Leão IX | 1053 | latim | — | pronto |
| Juramentos de Berengário | Sínodos romanos | 1059 e 1079 | latim | ~0,4 mil | pronto |
| *Maiores Ecclesiae causas* | Inocêncio III | 1201 | latim | ~1,4 mil | pronto |
| *Cum Marthae circa* | Inocêncio III | 1202 | latim | — | pronto |
| *Unigenitus Dei Filius* | Clemente VI | 1343 | latim | ~1,2 mil | pronto (Friedberg, *Extravagantes communes*) |
| *Execrabilis* | Pio II | 1460 | latim | ~0,5 mil | pronto (*Bullarium* de Turim 5) |
| *Ex omnibus afflictionibus* (Baio) | São Pio V | 1567 | latim | ~2,3 mil | pronto (Baio, *Opera* 1696 + Denzinger 1911) |
| *Ad sanctam beati Petri sedem* | Alexandre VII | 1656 | latim | ~1,2 mil | pronto (*Bullarium* de Turim 16) |
| *Regiminis apostolici* | Alexandre VII | 1665 | latim | ~0,7 mil | pronto (*Bullarium* de Turim 17) |
| 45 proposições laxistas | Alexandre VII (Santo Ofício) | 1665–1666 | latim | ~0,9 mil | pronto (Denzinger 1900) |

## Pedidos de 07/12 (lote 10)

Respostas da Comissão Bíblica e decretos curtos do Santo Ofício. Branch `pedido-comissao-1906`, brief em
`/mnt/arquivos/claude-tmp/magisterio-0712h/`. *Super soliditate* e Sínodo de Constantinopla 448 ficaram para outro
lote (reserva no `../../../anexos/sugestoes-pesquisa.md`).

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| A autenticidade mosaica do Pentateuco | Pontifícia Comissão Bíblica | 1906 | latim | ~0,5 mil | pronto (ASS 39) |
| O autor e a verdade histórica do Evangelho de João | Pontifícia Comissão Bíblica | 1907 | latim | ~0,5 mil | pronto (ASS 40) |
| O caráter e o autor do livro de Isaías | Pontifícia Comissão Bíblica | 1908 | latim | ~0,4 mil | pronto (ASS 41 + *Enchiridion Biblicum* 1927) |
| O Evangelho de Mateus | Pontifícia Comissão Bíblica | 1911 | latim | ~0,7 mil | pronto (AAS 3 + *Enchiridion Biblicum*) |
| Marcos, Lucas e a questão sinótica | Pontifícia Comissão Bíblica | 1912 | latim | — | pronto (AAS 4) |
| O espiritismo | Santo Ofício | 1917 | latim | ~0,2 mil | pronto (AAS 9) |
| O teosofismo | Santo Ofício | 1919 | latim | ~0,1 mil | pronto (AAS 11) |

## Pedidos de 07/12 (lote 11)

Branch `pedido-vineam-domini`, brief em `/mnt/arquivos/claude-tmp/magisterio-0712i/`. Também entrou em
`constantinopla-iv` o «Terminus» (a definição de fé, Mansi XVI col. 179–184; as col. 185–189 são aclamações e assinaturas).

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Fórmula de união e fala de Flaviano | Sínodo de Constantinopla | 22/11/448 | grego | ~0,5 mil | pronto (Mansi 6 + Schwartz, ACO II 1,1) |
| *Sollicitudo omnium Ecclesiarum* | Alexandre VII | 1661 | latim | ~1,5 mil | pronto (*Bullarium* de Turim 16) |
| *Vineam Domini Sabaoth* | Clemente XI | 1705 | latim | ~1,4 mil | pronto (*Bullarium* de Turim 21) |
| *Nuper ad nos* | Bento XIV | 1743 | latim | ~2,9 mil | pronto (*Bullarium* de Bento XIV, 1754) |
| *Super soliditate petrae* | Pio VI | 1786 | latim | ~3,5 mil | pronto (*Bullarii Romani continuatio* 7, 1845) |
| *Ubi primum* | Leão XII | 1824 | latim | ~2,6 mil | pronto (*Bullarii Romani continuatio* 8) |
| *Traditi humilitati* | Pio VIII | 1829 | latim | ~2,2 mil | pronto (*Bullarii Romani continuatio* 9) |
| *Inter praecipuas* | Gregório XVI | 1844 | latim | ~2,5 mil | pronto (*Acta Gregorii XVI* 3) |
| *Arcano divinae providentiae* | Pio IX | 1868 | latim | ~0,8 mil | pronto (ASS 4) |
| *Iam vos omnes* | Pio IX | 1868 | latim | ~1,1 mil | pronto (ASS 4) |
| *Comma* joanino | Santo Ofício | 12/1/1897 | latim | ~0,2 mil | pronto (ASS 29) |

## Pedidos de 14/12

Branch `pedido-trento-sessao-5`, brief em `~/.cache/claude-magisterio/` (`BRIEF-3011.md` e `BRIEF-PARALELO.md`),
20 tradutores em paralelo e um integrador. Grupo novo: «Santo Agatão». As Sessões 4, 6 e 13 de Trento
ganharam a linha `FACSIMILE` (a edição de base de cada uma), como as 14–25.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Consideranti mihi* (carta aos imperadores) | Santo Agatão | 27/3/680 | latim | ~10 mil | pronto (PL 87 + Mansi 11) |
| *Fideli ac devota* | Concílio de Lyon II | 1274 | latim | ~0,3 mil | pronto (Friedberg, *Liber Sextus* I,1 + Mansi 24) |
| *Cum dudum* (117 artigos) | Bento XII | 1/8/1341 | latim | ~14 mil | pronto (Raynaldi/Theiner 25 + Roma 1652 + Mansi 25) |
| *Super quibusdam* | Clemente VI | 29/9/1351 | latim | ~5,7 mil | pronto (Raynaldi/Theiner 25 + Roma 1652) |
| *Grave nimis* | Sisto IV | 4/9/1483 | latim | ~0,8 mil | pronto (Friedberg, *Extrav. comm.* III,12,2 + Veneza 1591) |
| *Cum postquam* | Leão X | 9/11/1518 | latim | ~0,8 mil | pronto (cópia de Linz, Lutero, *Tomus primus*, Jena 1612) |
| Concílio de Trento, Sessão V | Concílio de Trento | 17/6/1546 | latim | ~0,9 mil | pronto (Roma 1564 + Leipzig 1854) |
| Concílio de Trento, Sessão VII | Concílio de Trento | 3/3/1547 | latim | ~1,2 mil | pronto (Roma 1564, fol. 21r–23r + Leipzig 1854) |
| *Summo iugiter studio* | Gregório XVI | 27/5/1832 | latim | ~1,8 mil | pronto (*Acta Gregorii XVI* 1 + Roskovány) |
| *Grande munus* | Leão XIII | 30/9/1880 | latim | ~2,5 mil | pronto (ASS 13) |
| *Auspicato concessum* | Leão XIII | 17/9/1882 | latim | ~3 mil | pronto (ASS 15) |
| *Dall'alto dell'Apostolico seggio* | Leão XIII | 15/10/1890 | italiano | ~5,4 mil | pronto (ASS 23) |
| *Octobri mense* | Leão XIII | 22/9/1891 | latim | ~3,5 mil | pronto (ASS 24) |
| *Tametsi futura prospicientibus* | Leão XIII | 1/11/1900 | latim | ~4,2 mil | pronto (ASS 33) |
| *Communium rerum* | São Pio X | 21/4/1909 | latim | ~8,7 mil | pronto (AAS 1) |
| *Editae saepe* | São Pio X | 26/5/1910 | latim | ~6,7 mil | pronto (AAS 2) |
| *Doctoris Angelici* | São Pio X | 29/6/1914 | latim | ~1,6 mil | pronto (AAS 6) |
| As vinte e quatro teses tomistas | Congregação dos Estudos (São Pio X) | 27/7/1914 | latim | ~1,1 mil | pronto (AAS 6) |
| *In praeclara summorum* | Bento XV | 30/4/1921 | latim | ~2,3 mil | pronto (AAS 13) |
| *Rerum orientalium* | Pio XI | 8/9/1928 | latim | ~3,3 mil | pronto (AAS 20) |

## Pedidos de 14/12 (2º)

Branch `pedido-exeunte-iam-anno` (lote 13), mesmo brief, 20 tradutores em paralelo e um integrador. Tipo
novo: «Exortação apostólica» (*Haerent animo*; o tipo só entra na apresentação). Coerência fixada pelo
integrador (CONVENCOES § 3): *administra* das graças «dispensadora» (*Adiutricem* e *Fausto appetente die*,
como a *Supremi apostolatus officio*), «mistérios gozosos, dolorosos e gloriosos», «Auxiliadora dos Cristãos»
e «Mostra que és nossa Mãe!». *Pastoralis officii*: data do site e do Denzinger (12/9) em `DOCS`; o fecho
segue as *Acta* (22), e a apresentação explica. *Adiutricem* e *Fausto appetente die* não têm latim no
site da Santa Sé (`BASE`, transcritos da imagem); *Sacra propediem*, também sem página (url None).

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Exeunte iam anno* | Leão XIII | 25/12/1888 | latim | ~3,8 mil | pronto (ASS 21) |
| *Pastoralis officii* | Leão XIII | 12/9/1891 | latim | ~1,2 mil | pronto (ASS 24) |
| *Magnae Dei Matris* | Leão XIII | 8/9/1892 | latim | ~3,2 mil | pronto (ASS 25) |
| *Laetitiae sanctae* | Leão XIII | 8/9/1893 | latim | ~2,2 mil | pronto (ASS 26) |
| *Iucunda semper expectatione* | Leão XIII | 8/9/1894 | latim | ~2,3 mil | pronto (ASS 27) |
| *Adiutricem populi* | Leão XIII | 5/9/1895 | latim | ~2,6 mil | pronto (ASS 28, transcrito da imagem) |
| *Depuis le jour* | Leão XIII | 8/9/1899 | francês | ~8 mil | pronto (ASS 32) |
| *Iucunda sane* | São Pio X | 12/3/1904 | latim | ~5,2 mil | pronto (ASS 36) |
| *Il fermo proposito* | São Pio X | 11/6/1905 | italiano | ~5,2 mil | pronto (ASS 37) |
| *Gravissimo officii munere* | São Pio X | 10/8/1906 | latim | ~1 mil | pronto (ASS 39) |
| *Haerent animo* | São Pio X | 4/8/1908 | latim | ~5,9 mil | pronto (ASS 41) |
| *Principi Apostolorum Petro* | Bento XV | 5/10/1920 | latim | ~4,1 mil | pronto (AAS 12) |
| *Sacra propediem* | Bento XV | 6/1/1921 | latim | ~2,2 mil | pronto (AAS 13) |
| *Fausto appetente die* | Bento XV | 29/6/1921 | latim | ~1,7 mil | pronto (AAS 13, transcrito da imagem) |
| *Rerum omnium perturbationem* | Pio XI | 26/1/1923 | latim | ~3,7 mil | pronto (AAS 15) |
| *Ecclesiam Dei* | Pio XI | 12/11/1923 | latim | ~2,6 mil | pronto (AAS 15) |
| *Rite expiatis* | Pio XI | 30/4/1926 | latim | ~6,2 mil | pronto (AAS 18) |
| *Mens nostra* | Pio XI | 20/12/1929 | latim | ~4,7 mil | pronto (AAS 21) |
| *Nova impendet* | Pio XI | 2/10/1931 | latim | ~1,1 mil | pronto (AAS 23) |
| *Ingravescentibus malis* | Pio XI | 29/9/1937 | latim | ~2,1 mil | pronto (AAS 29) |

## Pedidos de 2026-12-22 (contínuo, L1)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`, fila e registro lá). Branch `pedido-dum-acerbissimas`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L1/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Dum acerbissimas* (Hermes) | Gregório XVI | 1835 | latim | ~1,3 mil | pronto (*Acta Gregorii XVI* 2) |
| *Inter sodalicia* | Bento XV | 1918 | latim | ~1,6 mil | pronto (AAS 10, microfilme); com as duas orações anexas |
| *Cum quorumdam hominum* | Paulo IV | 1555 | latim | ~1,2 mil | pronto (*Bullarium* de Turim 6) |
| *Cum sicut accepimus* (Zanino de Solcia) | Pio II | 1459 | latim | ~0,4 mil | pronto (Raynaldus-Theiner 29; só os trechos que ele transcreve) |
| *Licet ea quae* (Pedro de Osma) | Sisto IV | 1479 | latim | ~1,1 mil | pronto (*Bullarium* de Turim 5); data do fecho emendada (1478 → 1479) |

## Pedidos de 2026-12-23 (contínuo, L2)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-salvator-noster`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L2/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Fórmula *de auxiliis* | Paulo V | 1607 | latim | ~0,1 mil | pronto (Denzinger 1900, n. 964); a lacuna do Denzinger fica («…»): em Schneemann é frase do Geral Aquaviva |
| *Pastorale officium* | Paulo III | 1537 | latim | ~0,4 mil | pronto (Hernáez, *Colección de bulas* 1, 1879) |
| *Regimini universalis* (censo) | Calisto III | 1455 | latim | ~0,9 mil | pronto (Friedberg, *Corpus Iuris Canonici* 2, 1881); inscrição emendada (Numburgensis) |
| *Salvator noster* e *Romani Pontificis provida* | Sisto IV | 1476/1477 | latim | — | adiados: só trechos em domínio público (Köhler 1902); falta fac-símile do Amort (1735) ou de um Bullarium; rascunho em `mag-cont-L2/adiados/` |

## Pedidos de 2026-12-23 (contínuo, L3)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-cum-ad-aures`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L3/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Cum ad aures* (comunhão frequente) | Congregação do Concílio | 1679 | latim | ~1,2 mil | pronto (Pelella, ed. napolitana de Trento) |
| *Inter multiplices* (artigos galicanos) | Alexandre VIII | 1690 | latim | ~1,8 mil | pronto (*Bullarium Romanum* 9, 1734); dois erros de impressão corrigidos |
| *Detestabilem* (duelo) | Bento XIV | 1752 | latim | ~2,3 mil | pronto (*Bullarium* de Bento XIV 4, 1758, conferido com 1762) |
| *Deessemus nobis* | Pio VI | 1788 | latim | ~4,5 mil | pronto (Roskovány, conferido com Migne); «Alexandre II» como impresso (decisão); «Heina» não identificada |
| *Etsi fraternitatis* | Pio VII | 1803 | latim | ~1,7 mil | pronto (Roskovány, *De matrimoniis mixtis*) |

## Pedidos de 2026-12-23 (contínuo, L4)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-singulari-nobis`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L4/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Singulari nobis* (cardeal de York) | Bento XIV | 1749 | latim | ~2,8 mil | pronto (*Opera omnia* 17, Prato 1846); documento inteiro (o DH só traz §§ 12–16) |
| *Acerbissimum vobiscum* (alocução, Colômbia) | Pio IX | 1852 | latim | ~2,8 mil | pronto (*Acta… Syllabus*, Roma 1865); «Monsquera» emendado em Mosquera |
| *Mirabilis illa constantia* e declaração dos bispos alemães | Pio IX | 1875 | alemão e latim | ~2,3 mil | pronto (*Archiv für kath. Kirchenrecht* 33); data 2 de março, como impresso (o DH dá 4); meta em alemão |
| *Ab Aegyptiis argentea* | Gregório IX | 1228 | latim | ~0,9 mil | pronto (*Chartularium Univ. Paris.* I, n. 59); *contenti* confirmado em Bulaeus |
| *Transiturus de hoc mundo* | Urbano IV | 1264 | latim | ~1,6 mil | pronto (*Bullarium Taurinense* 3, com cinco lições de Friedberg, Clementinas); parágrafos nossos |

## Pedidos de 2026-12-23 (contínuo, L5)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-sub-catholicae-professione`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L5/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Sub catholicae professione* (gregos de Chipre) | Inocêncio IV | 1254 | latim | ~1,8 mil | pronto (*Bullarium* de Turim III); § 18 com o «non» de Raynaldus |
| *Gloriosam Ecclesiam* (fraticelli) | João XXII | 1318 | latim | ~3,5 mil | pronto (*Bullarium* de Turim IV); *percolendum* emendado |
| *Licet iuxta doctrinam* (Marsílio de Pádua) | João XXII | 1327 | latim | ~5 mil | pronto (Raynaldus, ed. Theiner XXIV); lacuna do impresso no § 31 mantida |
| *Antiquorum habet* (1º jubileu) | Bonifácio VIII | 1300 | latim | ~0,4 mil | pronto (Friedberg II, *Extrav. comm.* V,9,1) |
| *Ex gravi ad nos* (usura) | Concílio de Vienne | 1312 | latim | ~0,5 mil | pronto (Friedberg II, *Clem.* V,5,un.) |

## Pedidos de 2026-12-23 (contínuo, L6)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-constanca-sessao-13`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L6/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Cum in nonnullis* (sessão 13, comunhão sob uma só espécie) | Concílio de Constança | 1415 | latim | ~0,6 mil | pronto (Mansi 27) |
| *Quilibet tyrannus* (sessão 15, tiranicídio) | Concílio de Constança | 1415 | latim | ~0,2 mil | pronto (Mansi 27) |
| *Inter multiplices* (sessão 10, montes de piedade) | Concílio de Latrão V | 1515 | latim | ~1,1 mil | pronto (Mansi 32); *ne praefati montes* mantido |
| *In eam pro nostro* (câmbios) | São Pio V | 1571 | latim | ~0,7 mil | pronto (Cocquelines IV/3); *sive* por *sine*, como no *Bullarium* de Turim |
| *Gaudemus in Domino* (matrimônio dos infiéis convertidos) | Inocêncio III | 1201 | latim | ~0,8 mil | pronto (Friedberg II, X 4.19.8) |

## Pedidos de 2026-12-23 (contínuo, L7)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-quanto-te-magis`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L7/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Quanto te magis* (vínculo matrimonial e heresia) | Inocêncio III | 1199 | latim | ~0,4 mil | pronto (Friedberg II, X 4.19.7; Migne PL 214) |
| *Cum venisset* (unção e confirmação, ao arcebispo de Tarnovo) | Inocêncio III | 1204 | latim | ~1,5 mil | pronto (Migne PL 215, Registro VII, 3); 3 emendas pelas Decretais |
| *Debitum officii pontificalis* (batismo dado a si mesmo; bigamia) | Inocêncio III | 1206 | latim | ~0,6 mil | pronto (Migne PL 215); *indubitanter* mantido |
| *Sicut universitatis conditor* e *Novit ille* | Inocêncio III | 1198/1204 | latim | ~1,6 mil | pronto (Migne PL 214; Friedberg II, X 2.1.13); *deficit* e *sui primatus* pelo PL 216 |
| *Apostolicam Sedem* (batismo de desejo do presbítero) | Inocêncio II | c. 1140 | latim | ~0,1 mil | pronto (Friedberg II, X 3.43.2; Migne PL 179) |

## Pedidos de 2026-12-23 (contínuo, L8)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-regi-regum`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L8/`. A fila trocava as duas cartas de Adriano I; valem os incipits.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Regi regum* (a Constantino IV, confirmando Constantinopla III) | São Leão II | 682 | latim | ~2,1 mil | pronto (Mansi XI; Migne PL 96); *vobis* e *profana* pelo grego |
| *Si tamen licet* (aos bispos da Espanha, contra o adocionismo) | Adriano I | 793–794 | latim | ~3,8 mil | pronto (Werminghoff, MGH Concilia II/1) |
| *Institutio universalis* (aos bispos da Espanha; Egila) | Adriano I | c. 785–791 | latim | ~3,7 mil | pronto (Jaffé, Monumenta Carolina, ep. 99; Migne PL 98) |
| *Sicut aqua* (a Eulógio, contra os agnoetas) | São Gregório Magno | 600 | latim | ~1,4 mil | pronto (Hartmann, MGH Ep. II, X 21; Migne PL 77) |
| *Dilectionis vestrae* (aos bispos da Ístria, Três Capítulos) | Pelágio II | 585 | latim | ~2,0 mil | pronto (Hartmann, MGH Ep. II, apêndice III, 2; Migne PL 72) |

## Pedidos de 2026-12-23 (contínuo, L9)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-per-filium-nostrum`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L9/`. A fila trocava os destinatários das duas cartas de Hormisdas; valem os incipits.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Per filium nostrum* (a Cesário de Arles, confirmando Orange II) | Bonifácio II | 531 | latim | ~1,0 mil | pronto (Mansi VIII) |
| *Olim quidem* (aos senadores de Constantinopla, «um da Trindade padeceu») | João II | 534 | latim | ~1,7 mil | pronto (Mansi VIII) |
| *Inter ea quae* (ao imperador Justino) | São Hormisdas | 521 | latim | ~1,4 mil | pronto (Thiel I) |
| *Sicut rationi* (ao bispo Possessor, sobre Fausto de Riez) | São Hormisdas | 520 | latim | ~1,0 mil | pronto (Thiel I) |
| *Exordium pontificatus mei* (ao imperador Anastásio) | Anastásio II | 496 | latim | ~1,8 mil | pronto (Thiel I) |

## Pedidos de 2026-12-23 (contínuo, L10)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-quantum-presbyterorum`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L10/`. Da *Tractoria* de Zósimo só há fragmentos (os três de Coustant); de
Dâmaso, *Confidimus quidem* inteira e o fragmento I da ep. II (*Ea gratia*).

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Quantum presbyterorum* (a Acácio de Constantinopla) | São Simplício | 476 | latim | ~0,7 mil | pronto (Thiel I) |
| *Manet beatum* (a Rufo e aos bispos da Tessália) | São Bonifácio I | 422 | latim | ~1,6 mil | pronto (Migne PL 20) |
| *Cuperemus quidem* (aos bispos de Viena e Narbona) | São Celestino I | 428 | latim | ~1,7 mil | pronto (Migne PL 50) |
| *Epistula tractoria* (fragmentos) | São Zósimo | 418 | latim | ~0,3 mil | pronto (Migne PL 20) |
| *Confidimus quidem* e *Ea gratia* | São Dâmaso | c. 371–374 | latim | ~1,0 mil | pronto (Migne PL 13) |

## Pedidos de 2026-12-23 (contínuo, L11)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-ut-nobis-gratulationem`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L11/`. As cinco cartas de São Leão Magno, todas da edição dos Ballerini (Migne PL 54).

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Ut nobis gratulationem* (aos bispos da Campânia, Piceno e Toscana) | São Leão Magno | 443 | latim | ~0,9 mil | pronto (PL 54, ep. 4) |
| *Quanta fraternitati* (a Anastásio de Tessalônica) | São Leão Magno | 446 | latim | ~2,5 mil | pronto (PL 54, ep. 14) |
| *Sollicitudinis quidem tuae* (a Teodoro de Fréjus) | São Leão Magno | 452 | latim | ~0,9 mil | pronto (PL 54, ep. 108) |
| *Regressus ad nos* (a Nicetas de Aquileia) | São Leão Magno | 458 | latim | ~0,9 mil | pronto (PL 54, ep. 159) |
| *Magna indignatione* (aos bispos da Campânia, Sâmnio e Piceno) | São Leão Magno | 459 | latim | ~0,5 mil | pronto (PL 54, ep. 168) |

## Pedidos de 2026-12-23 (contínuo, L12)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-si-instituta`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L12/`. Inocêncio I e Sirício pelo Coustant (Migne PL 20 e 13; a *Directa* e a
*Optarem* conferidas com Mansi III); a carta a Juliano de Cós pelos Ballerini (PL 54).

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Si instituta ecclesiastica* (a Decêncio de Gubbio) | Santo Inocêncio I | 416 | latim | ~1,7 mil | pronto (PL 20, ep. 25) |
| *Inter ceteras Ecclesiae Romanae* (ao Concílio de Milevi) | Santo Inocêncio I | 417 | latim | ~1,4 mil | pronto (PL 20, ep. 30) |
| *Directa ad decessorem* (a Himério de Tarragona) | São Sirício | 385 | latim | ~2,8 mil | pronto (PL 13, ep. 1) |
| *Optarem semper* (contra Joviniano) | São Sirício | c. 390 | latim | ~0,7 mil | pronto (PL 13, ep. 7) |
| *Licet per nostros* (a Juliano de Cós) | São Leão Magno | 449 | latim | ~1,3 mil | pronto (PL 54, ep. 35) |

## Pedidos de 2026-12-23 (contínuo, L13)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-quam-laudabiliter`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L13/`. Leão Magno pelos Ballerini (PL 54); o *Constitutum* de Vigílio pelo Mansi IX
(revisado em duas metades); Leão XIII pelas ASS. *Fidentem piumque* saiu do lote: o vatican.va tem português.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Quam laudabiliter* (a Toríbio de Astorga) | São Leão Magno | 447 | latim | ~3,6 mil | pronto (PL 54, ep. 15) |
| *Promisisse me memini* (o Tomo II, ao imperador Leão) | São Leão Magno | 458 | latim | ~2,7 mil | pronto (PL 54, ep. 165) |
| *Constitutum* I (Três Capítulos) | Vigílio | 553 | latim | ~17,8 mil | pronto (Mansi IX, col. 61-106) |
| *Caritatis studium* (aos bispos da Escócia) | Leão XIII | 1898 | latim | ~2,7 mil | pronto (ASS 31) |

## Pedidos de 2026-12-23 (contínuo, L14)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-moyses-vir-dei`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L14/`. O último lote da fila montada em 22/12; depois, as encíclicas que faltam.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Moyses vir Dei* (contra o conciliábulo de Basileia) | Concílio de Florença (Eugênio IV) | 1439 | latim | ~2,5 mil | pronto (Labbe e Cossart) |
| *Etsi pastoralis* (sobre os ítalo-gregos) | Bento XIV | 1742 | latim | ~11,3 mil | pronto (*Bullarium* de Bento XIV) |
| *In terra pax hominibus* (a Miguel Cerulário e Leão de Ócrida) | São Leão IX | 1053 | latim | ~13,5 mil | pronto (PL 143, col. 656) |
| *De duabus naturis in Christo* | São Gelásio I | c. 495 | latim | ~10,7 mil | pronto (Thiel, 1868) |
| *Omnium bonorum spes* (carta sinodal aos imperadores) | Santo Agatão | 680 | latim | ~6 mil | pronto (PL 87) |

## Pedidos de 2026-12-23 (contínuo, L15)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-quod-iam-diu`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L15/`. As encíclicas que faltavam (lista de `anexos/sugestoes-pesquisa.md`);
*Augustissimae Virginis* ficou fora (português no vatican.va).

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Quod iam diu* (orações pela conferência de paz) | Bento XV | 1918 | latim | ~0,5 mil | pronto (AAS 10) |
| *Quod auctoritate* (jubileu extraordinário) | Leão XIII | 1885 | latim | ~1,8 mil | pronto (ASS 18) |
| *Acerba animi* (a perseguição no México) | Pio XI | 1932 | latim | ~3 mil | pronto (AAS 24) |
| *Nobilissima Gallorum gens* (a religião na França) | Leão XIII | 1884 | latim | ~1,8 mil | pronto (ASS 16) |
| *In hac tanta* (12º centenário de São Bonifácio) | Bento XV | 1919 | latim | ~3,4 mil | pronto (AAS 11) |

## Pedidos de 2026-12-23 (contínuo, L16)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-iniquis-afflictisque`, brief em
`/mnt/arquivos/claude-tmp/mag-cont-L16/`. Último lote da fila; os dois de Sisto IV seguem adiados (sem fonte inteira).

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Iniquis afflictisque* (a perseguição no México) | Pio XI | 1926 | latim | ~3,5 mil | pronto (AAS 18) |
| *Firmissimam constantiam* (aos bispos do México) | Pio XI | 1937 | latim | ~3,8 mil | pronto (AAS 29) |
| *Etsi nos* (a situação da Itália) | Leão XIII | 1882 | latim | ~2,8 mil | pronto (ASS 14) |
| *Quinquagesimo ante anno* (jubileu sacerdotal) | Pio XI | 1929 | latim | ~4,4 mil | pronto (AAS 21) |

## Pedidos de 2026-12-26 (contínuo, L17)

Trabalho contínuo, fila 2 (`~/Geremias/continuo/magisterio.md`: as encíclicas de Leão XIII a Pio XI que faltavam, sem
português no vatican.va). Branch `pedido-paternae-providaeque`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L17/`.
*Gravissimas* (Leão XIII, 1901, Portugal) adiada: o vatican.va só tem inglês e o original não foi achado.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Paternae providaeque* (aos bispos do Brasil) | Leão XIII | 1899 | latim | ~1,4 mil | pronto (ASS 32) |
| *Pergrata nobis* (aos bispos de Portugal: o Padroado) | Leão XIII | 1886 | latim | ~2,2 mil | pronto (ASS 19) |
| *Pastoralis vigilantiae* (aos bispos de Portugal) | Leão XIII | 1891 | latim | ~1,7 mil | pronto (ASS 24) |
| *Iamdudum* (a lei de separação em Portugal) | Pio X | 1911 | latim | ~2 mil | pronto (AAS 3) |

## Pedidos de 2026-12-26 (contínuo, L18)

Trabalho contínuo, fila 2. Branch `pedido-paterno-iam-diu`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L18/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Paterno iam diu* (as crianças da Europa Central) | Bento XV | 1919 | latim | ~0,7 mil | pronto (AAS 11) |
| *Spectata fides* (aos bispos da Inglaterra: as escolas) | Leão XIII | 1885 | latim | ~0,8 mil | pronto (ASS 18) |
| *Saepe nos* (aos bispos da Irlanda) | Leão XIII | 1888 | latim | ~1 mil | pronto (ASS 21) |
| *Christi nomen* (a Propagação da Fé) | Leão XIII | 1894 | latim | ~0,9 mil | pronto (ASS 27) |
| *Licet multa* (aos bispos da Bélgica) | Leão XIII | 1881 | latim | ~1 mil | pronto (ASS 14) |

## Pedidos de 2026-12-26 (contínuo, L19)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-quam-aerumnosa`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L19/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Quam aerumnosa* (os imigrantes italianos na América) | Leão XIII | 1888 | latim | ~1,1 mil | pronto (ASS 21) |
| *Annus iam plenus* (as crianças da Europa Central) | Bento XV | 1920 | latim | ~1,1 mil | pronto (AAS 12) |
| *Inimica vis* (a maçonaria na Itália) | Leão XIII | 1892 | latim | ~1,2 mil | pronto (ASS 25) |
| *Vi è ben noto* (aos bispos da Itália) | Leão XIII | 1887 | italiano | ~1,4 mil | pronto (ASS 20) |
| *Catholicae Ecclesiae* (a escravidão na África) | Leão XIII | 1890 | latim | ~1,3 mil | pronto (ASS 23) |

## Pedidos de 2026-12-26 (contínuo, L20)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-ad-extremas-orientis`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L20/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Ad extremas Orientis* (o clero nativo nas Índias) | Leão XIII | 1893 | latim | ~1,6 mil | pronto (ASS 25) |
| *Tribus circiter* (os mariavitas na Polônia) | Pio X | 1906 | latim | ~1,6 mil | pronto (ASS 39) |
| *In ipso* (aos bispos da Áustria) | Leão XIII | 1891 | latim | ~1,5 mil | pronto (ASS 23) |
| *Singulari quadam* (os sindicatos na Alemanha) | Pio X | 1912 | latim | ~1,6 mil | pronto (AAS 4) |
| *Inter graves* (aos bispos do Peru) | Leão XIII | 1894 | latim | ~1,7 mil | pronto (ASS 26) |

## Pedidos de 2026-12-26 (contínuo, L21)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-paterna-caritas`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L21/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Paterna caritas* (aos armênios católicos: a união com Roma) | Leão XIII | 1888 | latim | ~1,7 mil | pronto (ASS 21) |
| *Affari vos* (as escolas de Manitoba) | Leão XIII | 1897 | latim | ~1,8 mil | pronto (ASS 30) |
| *Maximam gravissimamque* (as associações diocesanas na França) | Pio XI | 1924 | latim | ~2 mil | pronto (AAS 16) |
| *Sancta Dei civitas* (as obras missionárias) | Leão XIII | 1880 | latim | ~1,7 mil | pronto (ASS 13) |
| *Insignes Deo* (o milênio da Hungria) | Leão XIII | 1896 | latim | ~2,5 mil | pronto (ASS 28) |

## Pedidos de 2026-12-26 (contínuo, L22)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-constanti-hungarorum`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L22/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Constanti Hungarorum* (aos bispos da Hungria) | Leão XIII | 1893 | latim | ~2,5 mil | pronto (ASS 26) |
| *Iampridem nobis* (aos bispos da Prússia) | Leão XIII | 1886 | latim | ~2,7 mil | pronto (ASS 18) |
| *Quod anniversarius* (o jubileu sacerdotal e o dia pelos defuntos) | Leão XIII | 1888 | latim | ~0,8 mil | pronto (ASS 20) |
| *Magni nobis* (a Universidade Católica de Washington) | Leão XIII | 1889 | latim | ~0,8 mil | pronto (ASS 21) |
| *Etsi cunctas* (Irlanda, 1888) | Leão XIII | 1888 | — | — | adiado (só o italiano do vatican.va) |

## Pedidos de 2026-12-26 (contínuo, L23)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-non-mediocri`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L23/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Non mediocri* (o Colégio Espanhol em Roma) | Leão XIII | 1893 | latim | ~1,2 mil | pronto (ASS 26) |
| *Pieni l'animo* (o clero na Itália) | Pio X | 1906 | italiano | ~2,8 mil | pronto (ASS 39) |
| *Cum multa sint* (aos bispos da Espanha) | Leão XIII | 1882 | latim | ~2,2 mil | pronto (ASS 15) |
| *Une fois encore* (a separação na França) | Pio X | 1907 | francês | ~2,7 mil | pronto (ASS 40) |
| *Custodi di quella fede* (aos italianos: a maçonaria) | Leão XIII | 1892 | italiano | ~3,1 mil | pronto (Acta Leonis XIII, Desclée, V) |

## Pedidos de 2026-12-26 (contínuo, L24)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-quod-votis`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L24/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Quod votis* (a universidade católica de Salzburgo) | Leão XIII | 1902 | latim | ~0,3 mil | pronto (Acta Leonis XIII 22) |
| *Quae ad nos* (a Boêmia e a Morávia) | Leão XIII | 1902 | latim | ~0,3 mil | pronto (Acta Leonis XIII 22) |
| *Quum diuturnum* (o Concílio Plenário da América Latina) | Leão XIII | 1898 | latim | ~0,5 mil | pronto (ASS 31) |
| *Dum multa* (o casamento civil no Equador) | Leão XIII | 1902 | latim | ~0,6 mil | pronto (Acta Leonis XIII 22) |
| *In amplissimo* (a Igreja nos Estados Unidos) | Leão XIII | 1902 | latim | ~0,8 mil | pronto (ASS 34) |

## Pedidos de 2026-12-26 (contínuo, L25)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-quam-religiosa`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L25/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Quam religiosa* (o casamento civil no Peru) | Leão XIII | 1898 | latim | ~1 mil | pronto (Acta Leonis XIII 18) |
| *Omnibus compertum* (os greco-melquitas) | Leão XIII | 1900 | latim | ~1 mil | pronto (ASS 33) |
| *Reputantibus* (a questão das línguas na Boêmia) | Leão XIII | 1901 | latim | ~0,9 mil | pronto (ASS 34) |
| *Urbanitatis veteris* (o seminário de Atenas) | Leão XIII | 1901 | latim | ~1,3 mil | pronto (ASS 34) |
| *Permoti nos* (a questão social na Bélgica) | Leão XIII | 1895 | latim | ~1,4 mil | pronto (ASS 28) |

## Pedidos de 2026-12-26 (contínuo, L26)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-quod-multum`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L26/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Quod multum* (aos bispos da Hungria) | Leão XIII | 1886 | latim | ~3,2 mil | pronto (ASS 19) |
| *Caritatis providentiaeque* (aos bispos da Polônia) | Leão XIII | 1894 | latim | ~3,4 mil | pronto (ASS 26) |
| *Dilectissima nobis* (a Igreja na Espanha) | Pio XI | 1933 | latim | ~3 mil | pronto (AAS 25) |
| *Officio sanctissimo* (aos bispos da Baviera) | Leão XIII | 1887 | latim | ~5,1 mil | pronto (ASS 20) |
| *Fin dal principio* (o clero na Itália) | Leão XIII | 1902 | italiano | ~2,9 mil | pronto (ASS 35) |
| *Spesse volte* (os ataques à Igreja na Itália) | Leão XIII | 1898 | italiano | ~3,1 mil | pronto (ASS 31) |

## Pedidos de 2026-12-26 (contínuo, L30)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-saepe-venerabiles-fratres`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L30/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Saepe venerabiles fratres* (ação de graças pelos 25 anos de pontificado) | Pio IX | 1871 | latim | ~0,9 mil | pronto (ASS 6) |
| *Beneficia Dei* (os 25 anos de pontificado) | Pio IX | 1871 | latim | ~1,3 mil | pronto (ASS 6) |
| *Ubi nos* (a lei das garantias) | Pio IX | 1871 | latim | ~2 mil | pronto (ASS 6) |
| *Respicientes* (a tomada de Roma) | Pio IX | 1870 | latim | ~2,8 mil | pronto (ASS 6) |
| *Levate* (a situação da Igreja) | Pio IX | 1867 | latim | ~1,6 mil | pronto (ASS 3) |

## Pedidos de 2026-12-26 (contínuo, L31)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-maximae-quidem`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L31/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Maximae quidem* (a Igreja na Baviera) | Pio IX | 1864 | latim | ~1,1 mil | pronto (Pii IX Acta I/3) |
| *Ubi urbaniano* (a insurreição polonesa) | Pio IX | 1864 | latim | ~1,5 mil | pronto (Pii IX Acta I/3) |
| *Incredibili* (a perseguição na Nova Granada) | Pio IX | 1863 | latim | ~1,4 mil | pronto (Pii IX Acta I/3) |
| *Amantissimus* (o cuidado das igrejas) | Pio IX | 1862 | latim | ~2,7 mil | pronto (Pii IX Acta I/3) |
| *Nullis certe verbis* (o principado civil da Santa Sé) | Pio IX | 1860 | latim | ~1,5 mil | pronto (Pii IX Acta I/3) |

## Pedidos de 2026-12-26 (contínuo, L29)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-omnem-sollicitudinem`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L29/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Omnem sollicitudinem* (o rito greco-ruteno) | Pio IX | 1874 | latim | ~1,4 mil | pronto (ASS 7) |
| *Vix dum a nobis* (a Igreja na Áustria) | Pio IX | 1874 | latim | ~2,5 mil | pronto (ASS 7) |
| *In magnis illis* (a Igreja na Holanda: os velhos católicos) | Pio IX | 1873 | latim | ~1 mil | pronto (Pii IX Acta I/6) |
| *Etsi multa* (a Igreja na Itália, na Alemanha e na Suíça) | Pio IX | 1873 | latim | ~4,1 mil | pronto (ASS 7) |
| *Quartus supra* (a Igreja armênia) | Pio IX | 1873 | latim | ~8,3 mil | pronto (ASS 7) |

## Pedidos de 2026-12-26 (contínuo, L28)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-quae-in-patriarchatu`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L28/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Quae in patriarchatu* (a Igreja caldeia) | Pio IX | 1876 | latim | ~9,4 mil | pronto (ASS 10) |
| *Exortae in ista* (a maçonaria nas irmandades do Brasil) | Pio IX | 1876 | latim | ~0,9 mil | pronto (ASS 9) |
| *Graves ac diuturnae* (a Igreja na Suíça) | Pio IX | 1875 | latim | ~1,4 mil | pronto (ASS 8) |
| *Quod nunquam* (a Igreja na Prússia) | Pio IX | 1875 | latim | ~1,7 mil | pronto (ASS 8) |
| *Gravibus Ecclesiae* (o jubileu de 1875) | Pio IX | 1874 | latim | ~2,9 mil | pronto (ASS 8) |

## Pedidos de 2026-12-26 (contínuo, L32)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-qui-nuper`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L32/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Qui nuper* (o principado civil, 1859) | Pio IX | 1859 | latim | ~0,5 mil | pronto (Pii IX Acta I/3) |
| *Cum Sancta Mater Ecclesia* (orações públicas) | Pio IX | 1859 | latim | ~0,6 mil | pronto (Pii IX Acta I/3) |
| *Amantissimi Redemptoris* (a Missa pelo povo) | Pio IX | 1858 | latim | ~2,2 mil | pronto (Pii IX Acta I/3) |
| *Cum nuper* (aos bispos das Duas Sicílias) | Pio IX | 1858 | latim | ~1,8 mil | pronto (Pii IX Acta I/3) |
| *Singulari quidem* (aos bispos da Áustria) | Pio IX | 1856 | latim | ~4,3 mil | pronto (Pii IX Acta I/2) |

## Pedidos de 2026-12-26 (contínuo, L33)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-optime-noscitis-1855`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L33/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Optime noscitis* (aos bispos da Áustria, sobre a execução da Convenção) | Pio IX | 1855 | latim | ~1,4 mil | pronto (Pii IX Acta I/2) |
| *Apostolicae Nostrae caritatis* (o jubileu de 1854) | Pio IX | 1854 | latim | ~1,3 mil | pronto (Atti di Pio IX, I) |
| *Optime noscitis* (aos bispos da Irlanda: a Universidade Católica) | Pio IX | 1854 | latim | ~1,4 mil | pronto (Atti di Pio IX, I) |
| *Neminem vestrum* (a perseguição dos armênios) | Pio IX | 1854 | latim | ~3,9 mil | pronto (Atti di Pio IX, I) |
| *Probe noscitis* (aos bispos da Espanha) | Pio IX | 1852 | latim | ~1 mil | pronto (Pii IX Acta I/1) |

## Pedidos de 2026-12-26 (contínuo, L34)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-ex-aliis-nostris`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L34/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Ex aliis Nostris* (o jubileu de 1851) | Pio IX | 1851 | latim | ~1 mil | pronto (Atti di Pio IX, I) |
| *Quibus quantisque* (alocução sobre os acontecimentos de Roma) | Pio IX | 1849 | latim | ~6 mil | pronto (Acta… ex quibus excerptus est Syllabus, 1865) |
| *Ubi primum* (a consulta sobre a Imaculada Conceição) | Pio IX | 1849 | latim | ~1 mil | pronto (Atti di Pio IX, I) |
| *Inter ea* (aos bispos da Suíça) | Gregório XVI | 1842 | latim | ~0,7 mil | pronto (Acta Gregorii XVI, III) |
| *Quas vestro* (aos prelados da Hungria: os casamentos mistos) | Gregório XVI | 1841 | latim | ~1,6 mil | pronto (Acta Gregorii XVI, III) |

## Pedidos de 2026-12-26 (contínuo, L35)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-augustissimam-beatissimi`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L35/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Augustissimam beatissimi* (a reconstrução de São Paulo fora dos Muros) | Gregório XVI | 1840 | latim | ~1,4 mil | pronto (Acta Gregorii XVI, III) |
| *Probe nostis* (a Propagação da Fé) | Gregório XVI | 1840 | latim | ~1,8 mil | pronto (Acta Gregorii XVI, III) |
| *Quo graviora* (os reformadores de Offenburg) | Gregório XVI | 1833 | latim | ~2,4 mil | pronto (Acta Gregorii XVI, I) |
| *Cum primum* (aos bispos da Polônia) | Gregório XVI | 1832 | latim | ~0,9 mil | pronto (Acta Gregorii XVI, I) |
| *Le armi valorose* (aos súditos das Legações) | Gregório XVI | 1831 | italiano | ~0,6 mil | pronto (Acta Gregorii XVI, I) |

## Pedidos de 2026-12-26 (contínuo, L36)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-quel-dio`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L36/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Quel Dio* (aos súditos dos Estados Pontifícios) | Gregório XVI | 1831 | italiano | ~1,5 mil | pronto (Acta Gregorii XVI, I) |
| *Quo graviora* (as sociedades secretas) | Leão XII | 1825 | latim | ~6,3 mil | pronto (Bullarii Romani Continuatio, VIII) |
| *Charitate Christi* (a extensão do jubileu) | Leão XII | 1825 | latim | ~4,1 mil | pronto (Bullarii Romani Continuatio, VIII) |
| *Ad plurimas* (a reconstrução de São Paulo fora dos Muros) | Leão XII | 1825 | latim | ~1,1 mil | pronto (Bullarii Romani Continuatio, VIII) |
| *Etsi iam diu* (América, 1824) | Leão XII | 1824 | — | — | adiado (latim sem fac-símile) |

## Pedidos de 2026-12-26 (contínuo, L37)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-quod-hoc-ineunte`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L37/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Quod hoc ineunte* (o jubileu de 1825) | Leão XII | 1824 | latim | ~2,3 mil | pronto (Bullarii Romani Continuatio, VIII) |
| *Il trionfo* (aos súditos, na volta a Roma) | Pio VII | 1814 | italiano | ~0,7 mil | pronto (Placucci, Memorie storiche, Forlì 1822) |
| *Diu satis* (o começo do pontificado) | Pio VII | 1800 | latim | ~2,6 mil | pronto (Bullarii Romani Continuatio, XI) |
| *Ad nostras manus* (o manifesto do exército da Vendeia) | Pio VI | 1793 | latim | ~0,9 mil | pronto (Bullarii Romani Continuatio, IX) |
| *Ex quo Ecclesiam* (o jubileu de 1800) | Pio VII | 1800 | — | — | adiado (original não achado) |

## Pedidos de 2026-12-26 (contínuo, L38)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-ignotae-nemini`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L38/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Ignotae nemini* (o clero francês exilado) | Pio VI | 1792 | latim | ~1 mil | pronto (Bullarii Romani Continuatio, IX) |
| *Ubi Lutetiam* (os bispos intrusos da França) | Pio VI | 1792 | latim | ~2,7 mil | pronto (Bullarii Romani Continuatio, IX) |
| *Dum nos* (Avinhão) | Pio VI | 1792 | latim | ~2,1 mil | pronto (Bullarii Romani Continuatio, IX) |
| *In gravissimis* (faculdades aos bispos da França) | Pio VI | 1792 | latim | ~1,7 mil | pronto (Bullarii Romani Continuatio, IX) |
| *Novae hae litterae* (a Constituição Civil do Clero) | Pio VI | 1792 | italiano | ~5,6 mil | pronto (Bullarii Romani Continuatio, IX) |

## Pedidos de 2026-12-26 (contínuo, L39)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-adeo-nota`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L39/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Adeo nota* (Avinhão e o Condado Venaissino) | Pio VI | 1791 | latim | ~4,8 mil | pronto (Bullarii Romani Continuatio, IX) |
| *Charitas* (a Constituição Civil do Clero) | Pio VI | 1791 | latim | ~4,7 mil | pronto (Bullarii Romani Continuatio, IX) |
| *Inscrutabile divinae sapientiae* (o começo do pontificado) | Pio VI | 1775 | latim | ~3,3 mil | pronto (Bullarii Romani Continuatio, V) |
| *Salutis nostrae* (o jubileu de 1775) | Clemente XIV | 1774 | latim | ~1,7 mil | pronto (Bullarii Romani Continuatio, IV) |
| *Cum summi apostolatus* (o começo do pontificado) | Clemente XIV | 1769 | latim | ~2,3 mil | pronto (Bullarii Romani Continuatio, IV) |

## Pedidos de 2026-12-26 (contínuo, L41)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-quam-graviter`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L41/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Quam graviter* (os decretos do Conselho Real da França) | Clemente XIII | 1766 | latim | ~0,5 mil | pronto (Bullarii Romani Continuatio, III) |
| *Quanta auxilii* (aos bispos da França em assembleia) | Clemente XIII | 1765 | latim | ~0,9 mil | pronto (Bullarii Romani Continuatio, III) |
| *Ubi primum accepimus* (a eleição do Rei dos Romanos) | Clemente XIII | 1764 | latim | ~0,4 mil | pronto (Bullarii Romani Continuatio, II) |
| *Quanto in dolore* (a perseguição à Sociedade de Jesus) | Clemente XIII | 1762 | latim | ~1,0 mil | pronto (Bullarii Romani Continuatio, II) |
| *In dominico agro* (o Catecismo Romano) | Clemente XIII | 1761 | latim | ~1,6 mil | pronto (Bullarii Romani Continuatio, II) |

## Pedidos de 2026-12-26 (contínuo, L40)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-inscrutabili-divinae-sapientiae`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L40/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Inscrutabili divinae sapientiae* (o jubileu universal de 1769) | Clemente XIV | 1769 | latim | ~1,1 mil | pronto (Bullarii Romani Continuatio, IV) |
| *Decet quam maxime* (as taxas das cúrias da Sardenha) | Clemente XIV | 1769 | latim | ~8,3 mil | pronto (Bullarii Romani Continuatio, IV) |
| *Accedamus cum fiducia* (o jubileu para Roma e o Estado Pontifício) | Clemente XIII | 1768 | latim | ~0,9 mil | pronto (Bullarii Romani Continuatio, III) |
| *Summa quae* (aos bispos da Polônia) | Clemente XIII | 1768 | latim | ~0,9 mil | pronto (Bullarii Romani Continuatio, III) |
| *Christianae reipublicae* (os livros contra a fé e os costumes) | Clemente XIII | 1766 | latim | ~1,0 mil | pronto (Bullarii Romani Continuatio, III) |

## Pedidos de 2026-12-26 (contínuo, L42)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-appetente-sacro`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L42/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Appetente sacro* (o jejum da Quaresma) | Clemente XIII | 1759 | latim | ~0,8 mil | pronto (Bullarii Romani Continuatio, I) |
| *Cum primum* (o comércio e os negócios seculares dos clérigos) | Clemente XIII | 1759 | latim | ~2,7 mil | pronto (Bullarii Romani Continuatio, I) |
| *Pastoralis officii* (o asilo eclesiástico na Sardenha) | Clemente XIII | 1759 | latim e italiano | ~1,5 mil | pronto (Bullarii Romani Continuatio, I) |
| *A quo die* (a primeira encíclica) | Clemente XIII | 1758 | latim | ~4,2 mil | pronto (Bullarii Romani Continuatio, I) |
| *Venimus in altitudinem* (o jubileu do início do pontificado) | Clemente XIII | 1758 | latim | ~1,3 mil | pronto (Bullarii Romani Continuatio, I) |

## Pedidos de 2026-12-26 (contínuo, L44)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-quod-provinciale`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L44/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Quod provinciale* (os cristãos da Albânia com nomes muçulmanos) | Bento XIV | 1754 | latim | ~1,0 mil | pronto (Bullarium de Bento XIV, Prato) |
| *Cum religiosi aeque* (o ensino da doutrina cristã) | Bento XIV | 1754 | latim | ~1,3 mil | pronto (Bullarium de Bento XIV, Prato) |
| *A quo primum* (os judeus nas cidades dos cristãos, Polônia) | Bento XIV | 1751 | latim | ~2,2 mil | pronto (Bullarium de Bento XIV, III) |
| *Magno cum animi* (os oratórios privados na Polônia) | Bento XIV | 1751 | latim | ~6,4 mil | pronto (Bullarium de Bento XIV, III) |
| *Elapso proxime anno* (os hereges que buscam asilo em igreja) | Bento XIV | 1751 | latim | ~1,0 mil | pronto (Bullarium de Bento XIV, III) |

## Pedidos de 2026-12-26 (contínuo, L43)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-quam-grave`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L43/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Quam grave* (os que celebram Missa sem ser sacerdotes) | Bento XIV | 1757 | latim | ~2,6 mil | pronto (Bullarium de Bento XIV, Prato) |
| *Ex omnibus Christiani orbis regionibus* (o Viático e a bula *Unigenitus*) | Bento XIV | 1756 | latim | ~1,7 mil | pronto (Bullarium de Bento XIV, Prato) |
| *Ex quo primum* (a nova edição do Eucológio grego) | Bento XIV | 1756 | latim | ~18,9 mil | pronto (Bullarium de Bento XIV, Prato) |
| *Allatae sunt* (os ritos orientais) | Bento XIV | 1755 | latim | ~14,7 mil | pronto (Bullarium de Bento XIV, Prato) |
| *Peregrinantes* (o Jubileu de 1750) | Bento XIV | 1749 | latim | ~2,7 mil | pronto (Bullarium de Bento XIV, Prato) |

## Pedidos de 2026-12-26 (contínuo, L45)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-prodiit-jamdudum`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L45/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Prodiit jamdudum* (o jejum de São Matias no fim do carnaval) | Bento XIV | 1751 | latim | ~2,3 mil | pronto (Bullarium de Bento XIV, III) |
| *Celebrationem magni* (a extensão do Jubileu a todo o mundo) | Bento XIV | 1751 | latim | ~4,7 mil | pronto (Bullarium de Bento XIV, III) |
| *Inter praeteritos* (as controvérsias do Jubileu e as faculdades dos confessores) | Bento XIV | 1749 | latim | ~20 mil | pronto (Bullarium de Bento XIV, III) |
| *Gravissimo animi* (o acesso aos mosteiros de monjas) | Bento XIV | 1749 | latim | ~1,0 mil | pronto (Bullarium de Bento XIV, III) |
| *Apostolica constitutio* (a preparação para o Ano Santo de 1750) | Bento XIV | 1749 | latim | ~9,1 mil | pronto (Bullarium de Bento XIV, III) |

## Pedidos de 2026-12-26 (contínuo, L46)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-annus-qui-hunc`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L46/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Annus qui hunc* (o asseio das igrejas e a música sacra) | Bento XIV | 1749 | latim | ~7,6 mil | pronto (Bullarium de Bento XIV, III) |
| *Magnae nobis* (as dispensas e os matrimônios com hereges) | Bento XIV | 1748 | latim | ~2,4 mil | pronto (Bullarium de Bento XIV, II) |
| *Inter caetera* (os abusos no carnaval) | Bento XIV | 1748 | latim | ~2,0 mil | pronto (Bullarium de Bento XIV, II) |
| *Accepimus praestantium* (a cruz nos altares) | Bento XIV | 1746 | latim | ~2,6 mil | pronto (Bullarium de Bento XIV, II) |
| *Gravissimum supremi* (as missões no Reino de Nápoles) | Bento XIV | 1745 | latim | ~3,9 mil | pronto (Bullarium de Bento XIV, I) |

## Pedidos de 2026-12-26 (contínuo, L47)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-libentissime-quidem`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L47/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Libentissime quidem* (a disciplina do jejum e as dispensas da Quaresma) | Bento XIV | 1745 | latim | ~3,4 mil | pronto (Bullarium de Bento XIV, I) |
| *Cum semper oblatas* (a Missa pelo povo e a conventual) | Bento XIV | 1744 | latim | ~3,6 mil | pronto (Bullarium de Bento XIV, I) |
| *Inter omnigenas* (a vida cristã sob os otomanos) | Bento XIV | 1744 | latim | ~3,1 mil | pronto (Bullarium de Bento XIV, I) |
| *Nimiam licentiam* (os matrimônios na Polônia) | Bento XIV | 1743 | latim | ~2,8 mil | pronto (Bullarium de Bento XIV, I) |
| *Quemadmodum preces* (as preces pelos príncipes) | Bento XIV | 1743 | latim | ~0,9 mil | pronto (Bullarium de Bento XIV, I) |

## Pedidos de 2026-12-26 (contínuo, L48)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-cum-illud-semper`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L48/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Cum illud semper* (os concursos para paróquias) | Bento XIV | 1742 | latim | ~3,9 mil | pronto (Bullarium de Bento XIV, I) |
| *Certiores effecti* (a comunhão durante a Missa) | Bento XIV | 1742 | latim | ~0,6 mil | pronto (Bullarium de Bento XIV, I) |
| *Etsi minime* (o ensino da doutrina cristã) | Bento XIV | 1742 | latim | ~3,4 mil | pronto (Bullarium de Bento XIV, I) |
| *Satis vobis compertum* (os matrimônios secretos) | Bento XIV | 1741 | latim | ~1,9 mil | pronto (Bullarium de Bento XIV, I) |
| *Quamvis paternae* (os juízes das causas delegadas) | Bento XIV | 1741 | latim | ~1,0 mil | pronto (Bullarium de Bento XIV, I) |

## Pedidos de 2026-12-26 (contínuo, L49)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pro-eximia-tua`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L49/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Ubi primum* (a primeira encíclica: recomendações aos bispos) | Bento XIV | 1740 | latim | ~1,9 mil | pronto (Bullarium de Bento XIV, I) |
| *Quanta cura* (o comércio de esmolas de missas) | Bento XIV | 1741 | latim | ~0,8 mil | pronto (Bullarium de Bento XIV, I) |
| *Pro eximia tua* (ao arcebispo de Turim, as esmolas de missas) | Bento XIV | 1741 | latim | ~0,3 mil | pronto (Bullarium de Bento XIV, I) |
| *Etsi longissimo terrarum* (aos bispos da América espanhola) | Pio VII | 1816 | latim | ~0,4 mil | pronto (pastoral do arcebispo de Lima, 1817) |
| *Vineam quam plantavit* (as dioceses da França) | Pio VII | 1817 | latim | ~0,4 mil | pronto (Bullarii Romani Continuatio, XIV) |

## Pedidos de 2026-12-26 (contínuo, L52)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-comissao-biblica-1913-1914`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L52/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Respostas da Comissão Bíblica de 1913 e 1914 (Atos, Epístolas pastorais, Hebreus) | Pontifícia Comissão Bíblica | 1913-1914 | latim | ~1,1 mil | pronto (AAS 5 e 6) |
| Resposta da Comissão Bíblica de 1915 (a Parúsia em São Paulo) | Pontifícia Comissão Bíblica | 1915 | latim | ~0,4 mil | pronto (AAS 7) |
| *Ne temere* (os esponsais e o matrimônio) | Congregação do Concílio | 1907 | latim | ~1,6 mil | pronto (ASS 40) |
| Proposições sobre o pecado filosófico | Santo Ofício (Alexandre VIII) | 1690 | latim | ~0,4 mil | pronto (Bullarium Romanum, Turim, XX) |
| Decreto sobre a atrição | Santo Ofício (Alexandre VII) | 1667 | latim | ~0,3 mil | pronto (Du Plessis d'Argentré, Collectio judiciorum, III) |

## Pedidos de 2026-12-26 (contínuo, L51)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-penitenciaria-uso-matrimonio-1880-1932`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L51/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Resposta da Comissão Bíblica de 1910 (os Salmos) | Pontifícia Comissão Bíblica | 1910 | latim | ~0,6 mil | pronto (AAS 2) |
| Instrução da Propaganda Fide sobre o lucro do mútuo (resoluções de 1780 a 1872) | Propaganda Fide | 1873 | latim e italiano | ~5,7 mil | pronto (Collectanea S. C. de Propaganda Fide, II) |

## Pedidos de 2026-12-26 (contínuo, L53)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-clemente-viii-confissao-ausente-1602`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L53/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Decreto sobre a confissão e a absolvição de ausente | Santo Ofício (Clemente VIII) | 1602 | latim | ~0,2 mil | pronto (Bullarium Romanum, Turim, X) |
| Decreto sobre a opinião mais provável | Santo Ofício (Inocêncio XI) | 1680 | latim | ~0,2 mil | pronto (Lehmkuhl, Probabilismus vindicatus) |
| Decreto sobre o uso da ciência adquirida em confissão | Santo Ofício (Inocêncio XI) | 1682 | latim | ~0,2 mil | pronto (Du Plessis d'Argentré, Collectio judiciorum, III) |
| *Regis pacifici* (a Imaculada Conceição), com os decretos de 1617 e 1622 | Paulo V; Gregório XV | 1616-1622 | latim | ~3,1 mil | pronto (Bullarium Romanum, Turim, XII) |
| *Cum inter nonnullos* (a pobreza de Cristo) | João XXII | 1323 | latim | ~0,3 mil | pronto (Friedberg, Corpus Iuris Canonici, II) |

## Pedidos de 2026-12-26 (contínuo, L54)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-nequaquam-sine-dolore`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L54/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Nequaquam sine dolore* (aos armênios, em trechos) | João XXII | 1321 | latim | ~0,8 mil | pronto (Raynaldi, Annales, ed. Mansi, XXIV) |
| *Ad conditorem canonum* (a posse dos bens dos Frades Menores) | João XXII | 1322 | latim | ~3,0 mil | pronto (Friedberg, Corpus Iuris Canonici, II) |
| *Consultationi tuae* e *Presbyter et diaconus* (as ordens sagradas) | Gregório IX | 1231-1232 | latim | ~0,1 mil | pronto (Friedberg, II) |
| *Si conditiones* (condições contra a substância do matrimônio) | Gregório IX | 1227-1234 | latim | ~0,1 mil | pronto (Friedberg, II) |
| *Apostolicae Sedis primatus* (o primado e a união com os gregos) | Inocêncio III | 1199 | latim | ~2,6 mil | pronto (PL 214) |

## Pedidos de 2026-12-26 (contínuo, L55)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-alexandre-iii-ex-litteris-tuis`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L55/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Ex litteris tuis* (a instrução da fé ao sultão de Icônio) | Alexandre III | c. 1169 | latim | ~2,7 mil | pronto (PL 207) |
| *Ex publico instrumento*, *Licet praeter solitum* e *Verum post* (matrimônio e vida religiosa) | Alexandre III | 1159-1181 | latim | ~0,5 mil | pronto (Friedberg, Corpus Iuris Canonici, II) |
| A forma do batismo e o batismo sob condição (a Pôncio de Clermont) | Alexandre III | 1159-1181 | latim | ~0,1 mil | pronto (Friedberg, II) |
| Cartas à Espanha (Constantinopla III e Honório) | São Leão II | 683 | latim | ~2,8 mil | pronto (Mansi 11) |

## Pedidos de 2026-12-26 (contínuo, L56)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-deus-qui-dixit`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L56/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Deus qui dixit* (aos imperadores, sobre as imagens) | Adriano I | 785 | latim | ~4,8 mil | pronto (Mansi 12) |
| Cartas a Sérgio de Constantinopla (as vontades em Cristo) | Honório I | 634 | latim (versão das atas) | ~1,6 mil | pronto (Mansi 11) |
| *Dominus qui dixit* (a defesa de Honório) | João IV | 641 | latim | ~1,8 mil | pronto (Mansi 10) |
| *Quia caritati nihil* (os nestorianos que voltam) | São Gregório Magno | 601 | latim | ~1,1 mil | pronto (MGH, Epistolae II) |
| Cartas a Sereno de Marselha (as imagens) | São Gregório Magno | 599-600 | latim | ~1,1 mil | pronto (MGH, Epistolae II) |

## Pedidos de 2026-12-26 (contínuo, L57)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-admonemus-ut`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L57/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| *Vas electionis* (a profissão de fé de Pelágio I) | Pelágio I | c. 557 | latim | ~0,8 mil | pronto (PL 69) |
| *Dum in sanctae* (à Igreja universal, depois da fuga para Calcedônia) | Vigílio | 552 | latim | ~2,7 mil | pronto (Mansi IX; PL 69) |
| Carta a Eutíquio (os Três Capítulos) | Vigílio | 553 | latim | ~0,4 mil | pronto (PL 69; Mansi IX) |
| Cartas aos bispos da Ístria (1ª e 3ª) | Pelágio II | 585-586 | latim | ~10,2 mil | pronto (MGH, Epistolae II, apêndice III) |

## Pedidos de 2026-12-27 (contínuo, L58)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-ad-augustae-memoriae`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L58/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Ad Augustae Memoriae | São Símaco | c. 512 | latim | 2489 | publicada |
| Bonum atque Iucundum | Anastásio II | 498 | latim | 1488 | publicada |
| Quamvis Patrum Traditio | São Zósimo | 418 | latim | 573 | publicada |
| Apostolici Verba e Aliquantis Diebus | São Celestino I | 430–431 | latim | 3636 | publicada |
| Carta 18 ao Concílio de Éfeso | São Celestino I | 431 | latim | 1149 | publicada |

## Pedidos de 2026-12-27 (contínuo, L59)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-omnem-quidem`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L59/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Omnem Quidem | São Leão Magno | 453 | latim | 478 | publicada |
| Frequenter Quidem | São Leão Magno | 458 | latim | 647 | publicada |
| Accepi Litteras Vestras | São Sirício | c. 392 | latim | 683 | publicada |
| Carta aos de Antioquia | São Júlio I | 341 | grego | 5453 | publicada |
| Cartas sobre o batismo dos hereges | Santo Estêvão I | 256 | latim | 104 | publicada |

## Pedidos de 2026-12-27 (contínuo, L60)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-cornelio-fabio-251`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L60/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta a Fábio de Antioquia | São Cornélio | 251 | grego | 1043 | publicada |
| Cartas do exílio | Libério | 357 | latim | 1079 | publicada |

## Pedidos de 2026-12-27 (contínuo, L61)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-niceia-carta-aos-egipcios`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L61/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta sinodal aos egípcios | Concílio de Niceia | 325 | grego | 935 | publicada |
| Concílio de Sárdica | Concílio de Sárdica | 343 | latim | 3791 | publicada |
| Carta sinodal aos bispos do Ocidente | Sínodo de Constantinopla | 382 | grego | 1373 | publicada |
| Sínodo de Arles | Sínodo de Arles | 314 | latim | 1377 | publicada |
| Concílio de Cartago III | Concílio de Cartago | 397 | latim | 4204 | publicada |

## Pedidos de 2026-12-27 (contínuo, L62)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-iii-798`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L62/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Sínodo romano contra Félix de Urgel | Leão III | 798 | latim | 713 | publicada |
| Concílio de Pavia | Concílio de Pavia | 850 | latim | 3505 | publicada |
| Concílio de Constança (Haec sancta e Frequens) | Concílio de Constança | 1415/1417 | latim | 2436 | publicada |
| Concílio de Basileia (sessão XXXVI) | Concílio de Basileia | 1439 | latim | 635 | publicada |

## Pedidos de 2026-12-27 (contínuo, L66)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-gregorio-vii-dictatus-papae`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L66/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Dictatus Papae | São Gregório VII | 1075 | latim | 368 | publicada |
| Carta a Hermann de Metz | São Gregório VII | 1081 | latim | 4104 | publicada |
| Clericis Laicos | Bonifácio VIII | 1296 | latim | 583 | publicada |
| Ausculta Fili | Bonifácio VIII | 1301 | latim | 3321 | publicada |
| Venerabilem | Inocêncio III | 1202 | latim | 1385 | publicada |

## Pedidos de 2026-12-27 (contínuo, L67)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-gregorio-ix-parens-scientiarum`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L67/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Parens Scientiarum | Gregório IX | 1231 | latim | 1388 | publicada |
| Sicut Dudum | Eugênio IV | 1435 | latim | 714 | publicada |
| Inter Caetera (1493) | Alexandre VI | 1493 | latim | 1549 | publicada |
| Cum ex Apostolatus Officio | Paulo IV | 1559 | latim | 2666 | publicada |
| Effraenatam | Sisto V | 1588 | latim | 1804 | publicada |

## Pedidos de 2026-12-27 (contínuo, L63)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-toledo-iii-589`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L63/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Toledo III | Concílio de Toledo III | 589 | latim | 7583 | publicada |
| Concílio de Toledo XV | Concílio de Toledo XV | 688 | latim | 7817 | publicada |
| Sínodo de Frankfurt | Sínodo de Frankfurt | 794 | latim | 2498 | publicada |

## Pedidos de 2026-12-27 (contínuo, L68)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-v-consueverunt`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L68/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Consueverunt Romani Pontifices | São Pio V | 1569 | latim | 1452 | publicada |
| Commissum Nobis | Urbano VIII | 1639 | latim | 867 | publicada |
| Ex Illa Die | Clemente XI | 1715 | latim | 3446 | publicada |
| Demissas Preces | Bento XIII | 1724 | latim | 876 | publicada |
| Licet ab Initio | Paulo III | 1542 | latim | 1530 | publicada |

## Pedidos de 2026-12-27 (contínuo, L80)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-nicolau-i-ad-consulta-vestra`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L80/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Ad Consulta Vestra | São Nicolau I | 866 | latim | 19933 | publicada |

## Pedidos de 2026-12-27 (contínuo, L70)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-clemente-xiii-apostolicum-pascendi-munus`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L70/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Apostolicum Pascendi Munus | Clemente XIII | 1765 | latim | 1343 | publicada |
| Dominus ac Redemptor | Clemente XIV | 1773 | latim | 8064 | publicada |
| Quare Lacrymae | Pio VI | 1793 | latim | 3976 | publicada |
| Ecclesia Christi | Pio VII | 1801 | latim | 3324 | publicada |
| Qui Christi Domini Vices | Pio VII | 1801 | latim | 2984 | publicada |

## Pedidos de 2026-12-27 (contínuo, L71)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-vii-quum-memoranda`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L71/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Sollicitudo Omnium Ecclesiarum (1814) | Pio VII | 1814 | latim | 1934 | publicada |
| Ecclesiam a Jesu Christo | Pio VII | 1821 | latim | 1792 | publicada |
| Litteris Altero Abhinc Anno | Pio VIII | 1830 | latim | 1635 | publicada |

## Pedidos de 2026-12-27 (contínuo, L69)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-bento-xiv-matrimonia-quae-in-locis`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L69/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Matrimonia Quae in Locis | Bento XIV | 1741 | latim | 1314 | publicada |
| Omnium Sollicitudinum | Bento XIV | 1744 | latim | 18309 | publicada |
| Probe Te Meminisse | Bento XIV | 1751 | latim | 8593 | publicada |
| Beatus Andreas | Bento XIV | 1755 | latim | 9585 | publicada |

## Pedidos de 2026-12-27 (contínuo, L83)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-xii-quod-divina-sapientia`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L83/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Quod Divina Sapientia | Leão XII | 1824 | latim | 14335 | publicada |

## Pedidos de 2026-12-27 (contínuo, L81)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-bento-xiv-postremo-mense`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L81/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Postremo Mense | Bento XIV | 1747 | latim | 17623 | publicada |

## Pedidos de 2026-12-27 (contínuo, L72)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-gregorio-xvi-sollicitudo-ecclesiarum`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L72/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Sollicitudo Ecclesiarum | Gregório XVI | 1831 | latim | 1289 | publicada |
| Jamdudum Cernimus | Pio IX | 1861 | latim | 2836 | publicada |
| Meminit Unusquisque | Pio IX | 1861 | latim | 1805 | publicada |
| Si Semper Antea | Pio IX | 1850 | latim | 2887 | publicada |
| Cum Catholica Ecclesia | Pio IX | 1860 | latim | 2705 | publicada |

## Pedidos de 2026-12-27 (contínuo, L73)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-ix-maxima-quidem-laetitia`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L73/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Reversurus | Pio IX | 1867 | latim | 3291 | publicada |
| Maxima Quidem Laetitia | Pio IX | 1862 | latim | 2955 | publicada |
| Quibus Luctuosissimis | Pio IX | 1851 | latim | 2427 | publicada |
| Multiplices Inter | Pio IX | 1865 | latim | 1323 | publicada |

## Pedidos de 2026-12-27 (contínuo, L75)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-xiii-augustissimae-virginis`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L75/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Etsi Cunctas | Leão XIII | 1888 | latim | 440 | publicada |
| Scripturae Sanctae | São Pio X | 1904 | latim | 802 | publicada |
| Arduum Sane Munus | São Pio X | 1904 | latim | 1038 | publicada |
| Augustissimae Virginis Mariae | Leão XIII | 1897 | latim | 2774 | publicada |
| Diuturni Temporis | Leão XIII | 1898 | latim | 1007 | publicada |

## Pedidos de 2026-12-27 (contínuo, L74)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-xiii-superiore-anno`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L74/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Superiore Anno | Leão XIII | 1884 | latim | 1222 | publicada |
| Fidentem Piumque Animum | Leão XIII | 1896 | latim | 2537 | publicada |
| Amantissimae Voluntatis | Leão XIII | 1895 | latim | 4692 | publicada |
| Notre Consolation | Leão XIII | 1892 | francês | 2161 | publicada |

## Pedidos de 2026-12-27 (contínuo, L76)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-x-vinea-electa`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L76/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Quantavis Diligentia | São Pio X | 1911 | latim | 343 | publicada |
| Cum Iuris Canonici | Bento XV | 1917 | latim | 628 | publicada |
| Ubi Primum | Bento XV | 1914 | latim | 628 | publicada |
| Vinea Electa | São Pio X | 1909 | latim | 2030 | publicada |
| Bonum Sane | Bento XV | 1920 | latim | 1475 | publicada |

## Pedidos de 2026-12-27 (contínuo, L84)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-vii-concordata-1801`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L84/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concordata de 1801 | Pio VII | 1801 | latim | 974 | publicada |

## Pedidos de 2026-12-27 (contínuo, L77)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-xi-umbratilem`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L77/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Umbratilem | Pio XI | 1924 | latim | 2278 | publicada |
| Vigilanti Cura | Pio XI | 1936 | latim | 4857 | publicada |
| Libellus Responsionum | São Gregório Magno | 601 | latim | 4690 | publicada |
| Exiit Qui Seminat | Nicolau III | 1279 | latim | 8452 | publicada |

## Pedidos de 2026-12-27 (contínuo, L78)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-bento-xiv-sollicita-ac-provida`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L78/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Conditae a Christo | Leão XIII | 1900 | latim | 2651 | publicada |
| Romanos Pontifices | Leão XIII | 1881 | latim | 8095 | publicada |

## Pedidos de 2026-12-27 (contínuo, L85)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-ix-apostolicae-sedis-moderationi`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L85/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Apostolicae Sedis Moderationi | Pio IX | 1869 | latim | 3252 | publicada |
| Sollicita ac Provida | Bento XIV | 1753 | latim | 5505 | publicada |

## Pedidos de 2026-12-27 (contínuo, L79)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-x-sapienti-consilio`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L79/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Sapienti Consilio | São Pio X | 1908 | latim | 9691 | publicada |
| Deus Scientiarum Dominus | Pio XI | 1931 | latim | 11954 | publicada |

## Pedidos de 2026-12-27 (contínuo, L86)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-ix-quisque-vestrum`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L86/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Quisque Vestrum | Pio IX | 1847 | latim | 1271 | publicada |
| Ubi Primum (1847) | Pio IX | 1847 | latim | 2005 | publicada |
| Multiplices Inter (1851) | Pio IX | 1851 | latim | 1223 | publicada |
| Ad Apostolicae | Pio IX | 1851 | latim | 2006 | publicada |
| Carta a Vítor Emanuel II | Pio IX | 1852 | italiano | 1951 | publicada |

## Pedidos de 2026-12-27 (contínuo, L64)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-latrao-ii-1139`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L64/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Latrão II | Concílio de Latrão II | 1139 | latim | 2607 | publicada |
| Decretais sobre a usura | vários papas | 1163–1234 | latim | 2423 | publicada |
| Sacramentum Poenitentiae | Bento XIV | 1741–1745 | latim | 4202 | publicada |
| Esquema «Supremi pastoris» | Concílio Vaticano I | 1870 | latim | 8116 | publicada |

## Pedidos de 2026-12-27 (contínuo, L87)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-ix-probe-memineritis`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L87/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Probe Memineritis | Pio IX | 1855 | latim | 969 | publicada |
| Cum Saepe | Pio IX | 1855 | latim | 1194 | publicada |
| Nemo Vestrum | Pio IX | 1855 | latim | 1481 | publicada |
| Dolore Haud Mediocri | Pio IX | 1860 | latim | 733 | publicada |
| Quum Non Sine | Pio IX | 1864 | latim | 1677 | publicada |

## Pedidos de 2026-12-27 (contínuo, L89)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-latrao-v-inter-sollicitudines`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L89/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| In Requirendis | Santo Inocêncio I | 417 | latim | 2015 | publicada |
| Carta a Possessor | São Hormisdas | 520 | latim | 1212 | publicada |
| Inter Sollicitudines (1515) | Concílio de Latrão V | 1515 | latim | 718 | publicada |

## Pedidos de 2026-12-27 (contínuo, L88)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-ix-singularis-nobisque`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L88/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Cum de Quibusdam Mulieribus | Concílio de Vienne | 1311–1312 | latim | 389 | publicada |
| Multorum Querela | Concílio de Vienne | 1311–1312 | latim | 1077 | publicada |
| Singularis Nobisque | Pio IX | 1864 | latim | 519 | publicada |
| Ad Apostolicae Dignitatis Apicem | Concílio de Lyon I | 1245 | latim | 3181 | publicada |
| Ad Providam | Clemente V | 1312 | latim | 1961 | publicada |

## Pedidos de 2026-12-27 (contínuo, L90)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-hormisdas-ad-iustinum`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L90/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta ao imperador Justino | São Hormisdas | 519 | latim | 736 | publicada |
| Carta sinodal aos patriarcas | São Gregório Magno | 591 | latim | 4650 | publicada |
| Carta a João de Constantinopla | São Gregório Magno | 595 | latim | 2456 | publicada |
| Carta a Eulógio de Alexandria | São Gregório Magno | 597 | latim | 653 | publicada |
| Carta ao rei Etelberto de Kent | São Gregório Magno | 601 | latim | 726 | publicada |

## Pedidos de 2026-12-27 (contínuo, L92)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-bonifacio-viii-periculoso`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L92/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Periculoso | Bonifácio VIII | 1298 | latim | 845 | publicada |
| Salvator Mundi | Bonifácio VIII | 1301 | latim | 920 | publicada |
| Rem Non Novam | Bonifácio VIII | 1303 | latim | 569 | publicada |
| Molesta Nobis | Clemente VI | 1349 | latim | 1168 | publicada |

## Pedidos de 2026-12-27 (contínuo, L91)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-ix-ao-imperador-constantino-monomaco`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L91/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Vergentis in Senium | Inocêncio III | 1199 | latim | 1033 | publicada |
| Detestandae Feritatis | Bonifácio VIII | 1300 | latim | 497 | publicada |
| Post Miserabile | Inocêncio III | 1198 | latim | 2417 | publicada |
| Licet Perfidia Judaeorum | Inocêncio III | 1199 | latim | 468 | publicada |
| Carta ao imperador Constantino IX Monômaco | São Leão IX | 1054 | latim | 2010 | publicada |

## Pedidos de 2026-12-27 (contínuo, L99)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-magno-remeantibus`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L99/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Remeantibus ad Nos Fratribus | São Leão Magno | 453 | latim | 2107 | publicada |
| Valde Mirati Sumus | São Gelásio I | 495 | latim | 7221 | publicada |

## Pedidos de 2026-12-27 (contínuo, L93)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-sisto-iv-exigit-sincerae-devotionis`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L93/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| In Consistoriali | Pio IX | 1850 | latim | 2666 | publicada |
| Nunquam Fore | Pio IX | 1856 | latim | 2803 | publicada |
| Novos et Ante | Pio IX | 1860 | latim | 2323 | publicada |
| Multis Gravibusque | Pio IX | 1860 | latim | 2581 | publicada |

## Pedidos de 2026-12-27 (contínuo, L94)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-latrao-i-1123`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L94/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Latrão I | Concílio de Latrão I | 1123 | latim | 1551 | publicada |
| Concílio de Latrão III | Concílio de Latrão III | 1179 | latim | 6063 | publicada |
| Concílio de Lyon I | Concílio de Lyon I | 1245 | latim | 5287 | publicada |
| Ubi Periculum | Concílio de Lyon II | 1274 | latim | 1776 | publicada |

## Pedidos de 2026-12-27 (contínuo, L98)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-latrao-v-supernae-dispositionis`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L98/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Supernae Dispositionis Arbitrio (1514) | Concílio de Latrão V | 1514 | latim | 6167 | publicada |

## Pedidos de 2026-12-27 (contínuo, L97)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-inocencio-iii-per-venerabilem`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L97/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Per Venerabilem | Inocêncio III | 1202 | latim | 1652 | publicada |
| Quia Maior | Inocêncio III | 1213 | latim | 2581 | publicada |
| Super Cathedram | Bonifácio VIII | 1300 | latim | 1866 | publicada |
| Concílio de Lyon II | Concílio de Lyon II | 1274 | latim | 6077 | publicada |
| Exivi de Paradiso | Concílio de Vienne | 1312 | latim | 5164 | publicada |

## Pedidos de 2026-12-27 (contínuo, L96)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-gelasio-i-ep-14-lucania`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L96/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta aos bispos da Lucânia, do Brútio e da Sicília | São Gelásio I | 494 | latim | 3894 | publicada |
| Etsi Tibi Frater | Santo Inocêncio I | 404 | latim | 2038 | publicada |
| Carta ao imperador Maurício | São Gregório Magno | 595 | latim | 1335 | publicada |
| Carta a João de Siracusa | São Gregório Magno | 598 | latim | 534 | publicada |
| In Terra Pax Hominibus | São Leão IX | 1053 | latim | 13480 | publicada |

## Pedidos de 2026-12-27 (contínuo, L95)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-latrao-v-pastor-aeternus-1516`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L95/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Pastor Aeternus (1516) | Concílio de Latrão V | 1516 | latim | 2805 | publicada |
| Dum Intra Mentis Arcana | Concílio de Latrão V | 1516 | latim | 2347 | publicada |
| Divinae Cultum | São Leão Magno | 445 | latim | 2588 | publicada |
| Carta a Rústico de Narbona | São Leão Magno | 458 | latim | 2425 | publicada |
| Tractatus de Anathematis Vinculo | São Gelásio I | c. 495 | latim | 4183 | publicada |

## Pedidos de 2026-12-27 (contínuo, L102)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-xiii-ao-cardeal-richard-ordenacoes-anglicanas-1896`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L102/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Religioni apud Anglos | Leão XIII | 1896 | latim | 388 | publicada |
| Abrogata | Leão XIII | 1897 | latim | 304 | publicada |
| Quam Religiosa | Leão XIII | 1898 | latim | 1100 | publicada |
| Gratae Vehementer | Leão XIII | 1899 | latim | 267 | publicada |
| Rite Auspicando | Leão XIII | 1899 | latim | 368 | publicada |

## Pedidos de 2026-12-27 (contínuo, L101)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-xiii-magni-discriminis`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L101/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Rem Magni Discriminis | Leão XIII | 1890 | latim | 1299 | publicada |
| Redditae Mihi Sunt | Leão XIII (card. Rampolla) | 1890 | latim | 755 | publicada |
| In Hoc Diuturno Crudelique Bello | Leão XIII | 1891 | latim | 412 | publicada |
| Quale Debba Essere Il Contegno | Leão XIII | 1895 | italiano | 307 | publicada |
| Unitatis Christianae | Leão XIII | 1895 | latim | 2041 | publicada |

## Pedidos de 2026-12-27 (contínuo, L100)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-ix-quemadmodum-deus`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L100/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Quemadmodum Deus | Pio IX | 1870 | latim | 482 | publicada |
| Aeterni Patris Unigenitus Filius | Pio IX | 1868 | latim | 2622 | publicada |
| Luctuosis Exagitati | Pio IX | 1877 | latim | 4527 | publicada |
| Multiplices Inter (1869) | Pio IX | 1869 | latim | 3584 | publicada |

## Pedidos de 2026-12-27 (contínuo, L104)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-x-maxima-cura`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L104/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Maxima Cura | São Pio X | 1910 | latim | 4008 | publicada |
| Cum Omnes Catholicos | São Pio X | 1912 | latim | 592 | publicada |
| Tradita ab Antiquis | São Pio X | 1912 | latim | 2704 | publicada |
| Dei Providentis | Bento XV | 1917 | latim | 742 | publicada |
| Dès le Début | Bento XV | 1917 | francês | 1202 | publicada |

## Pedidos de 2026-12-27 (contínuo, L103)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-xiii-vigilantiae`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L103/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Vigilantiae | Leão XIII | 1902 | latim | 1800 | publicada |
| Provida Sapientique | São Pio X | 1906 | latim | 1227 | publicada |
| Illibatae Custodiendae | São Pio X | 1910 | latim | 548 | publicada |
| Orientalium Dignitas | Leão XIII | 1894 | latim | 3069 | publicada |

## Pedidos de 2026-12-27 (contínuo, L105)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-xi-officiorum-omnium`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L105/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Officiorum Omnium | Pio XI | 1922 | latim | 3039 | publicada |
| Orbem Catholicum | Pio XI | 1923 | latim | 834 | publicada |
| Misericordia Domini | Pio XI | 1926 | latim | 4889 | publicada |
| Decreto sobre os «Amigos de Israel» | Santo Ofício | 1928 | latim | 395 | publicada |
| Pactos de Latrão | Pio XI | 1929 | italiano | 8886 | publicada |

## Pedidos de 2026-12-27 (contínuo, L106)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-x-decet-romanum-pontificem`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L106/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Decet Romanum Pontificem | Leão X | 1521 | latim | 1825 | publicada |
| Cum Nimis Absurdum | Paulo IV | 1555 | latim | 1165 | publicada |
| Cum Primum Apostolatus Officium | São Pio V | 1566 | latim | 2300 | publicada |
| De Salute Gregis Dominici | São Pio V | 1567 | latim | 780 | publicada |
| Quod a Nobis | São Pio V | 1568 | latim | 1825 | publicada |

## Pedidos de 2026-12-27 (contínuo, L108)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-paulo-iii-regimini-militantis-ecclesiae`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L108/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Regimini Militantis Ecclesiae | Paulo III | 1540 | latim | 2031 | publicada |
| Inter Gravissimas | Gregório XIII | 1582 | latim | 2302 | publicada |
| Immensa Aeterni Dei | Sisto V | 1588 | latim | 7587 | publicada |
| Zelo Domus Dei | Inocêncio X | 1648 | latim | 1832 | publicada |
| Encíclica sobre os abusos do magnetismo | Santo Ofício | 1856 | latim | 679 | publicada |

## Pedidos de 2026-12-27 (contínuo, L107)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-sisto-v-coeli-et-terrae`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L107/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Coeli et Terrae Creator | Sisto V | 1586 | latim | 2788 | publicada |
| Caeca et Obdurata | Clemente VIII | 1593 | latim | 1769 | publicada |
| Cum Hebraeorum Malitia | Clemente VIII | 1593 | latim | 1625 | publicada |
| Universa per Orbem | Urbano VIII | 1642 | latim | 1369 | publicada |
| Romanum Decet Pontificem | Inocêncio XII | 1692 | latim | 2872 | publicada |

## Pedidos de 2026-12-27 (contínuo, L110)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-santo-oficio-cremacao-1886`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L110/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Decretos sobre a cremação dos cadáveres | Santo Ofício | 1886 | latim | 487 | publicada |
| Decreto sobre o divórcio civil | Santo Ofício | 1886 | latim | 417 | publicada |
| Respostas sobre a craniotomia do feto vivo | Santo Ofício | 1884–1889 | latim | 340 | publicada |
| Respostas sobre o vinho da Missa | Santo Ofício | 1887–1890 | latim | 424 | publicada |
| Decreto sobre o batismo com sublimado | Santo Ofício | 1901 | latim | 304 | publicada |

## Pedidos de 2026-12-27 (contínuo, L109)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-santo-oficio-apuc-bispos-da-inglaterra-1864`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L109/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta aos Bispos da Inglaterra (APUC) | Santo Ofício | 1864 | latim | 1297 | publicada |
| Decisão sobre a transubstanciação | Santo Ofício | 1875 | latim | 432 | publicada |
| Decisão sobre o batismo dos convertidos | Santo Ofício | 1878 | latim | 184 | publicada |
| Instrução sobre a seita dos maçons | Santo Ofício | 1884 | latim | 2063 | publicada |
| Resposta sobre o médico num duelo | Santo Ofício | 1884 | latim | 233 | publicada |
| Decreto sobre a forma breve da Extrema-Unção | Santo Ofício | 1906 | latim | 153 | publicada |
| Supernae Maiestatis Praesidio | Latrão V | 1516 | latim | 2149 | publicada |

## Pedidos de 2026-12-27 (contínuo, L112)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-simplicio-cuperem-quidem`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L112/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Cuperem Quidem | Simplício | 476 | latim | 1402 | publicada |
| Carta ao rei Clóvis | Anastásio II | 497 | latim | 268 | publicada |
| Iustum Est | Hormisdas | 515 | latim | 854 | publicada |
| Multarum Transgressionum | Félix III | 484 | latim | 745 | publicada |
| Licet inter Varias | Gelásio I | 490? | latim | 942 | publicada |

## Pedidos de 2026-12-27 (contínuo, L113)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-gelasio-aos-bispos-orientais-492`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L113/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Post Quingentos | Gelásio I | 488–489 | latim | 9392 | publicada |
| Sínodo romano Palmar | Símaco | 502 | latim | 2529 | publicada |
| Carta do Concílio de Milevi | Concílio de Milevi | 416 | latim | 909 | publicada |
| Canonização de Santo Ulrico | João XV | 993 | latim | 779 | publicada |
| Proposueramus Quidem | Nicolau I | 865 | latim | 17615 | publicada |

## Pedidos de 2026-12-27 (contínuo, L114)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-orange-i-441`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L114/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Orange I | Concílio de Orange | 441 | latim | 1541 | publicada |
| Concílio de Vaison I | Concílio de Vaison | 442 | latim | 1084 | publicada |
| Concílio de Agde | Concílio de Agde | 506 | latim | 4532 | publicada |
| Concílio de Orléans I | Concílio de Orléans | 511 | latim | 2138 | publicada |
| Concílio de Sevilha II | Concílio de Sevilha | 619 | latim | 7202 | publicada |

## Pedidos de 2026-12-27 (contínuo, L115)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-toledo-viii-653`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L115/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Elvira | Concílio de Elvira | c. 306 | latim | 3199 | publicada |
| Concílio de Gangra | Concílio de Gangra | c. 340 | latim | 1659 | publicada |
| Concílio de Toledo VIII | Concílio de Toledo | 653 | latim | 11457 | publicada |
| Concílio de Toledo X | Concílio de Toledo | 656 | latim | 5103 | publicada |
| Concílio de Toledo XII | Concílio de Toledo | 681 | latim | 6961 | publicada |

## Pedidos de 2026-12-27 (contínuo, L117)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-clermont-1095`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L117/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Clermont (1095) | Urbano II | 1095 | latim | 1173 | publicada |
| Sínodo de Latrão de 1102 | Pascoal II | 1102 | latim | 481 | publicada |
| Concílio de Guastalla (1106) | Pascoal II | 1106 | latim | 549 | publicada |
| Concílio de Reims (1119) | Calisto II | 1119 | latim | 1066 | publicada |
| Concílio de Tours (1163) | Alexandre III | 1163 | latim | 3009 | publicada |

## Pedidos de 2026-12-27 (contínuo, L116)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-antioquia-341`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L116/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Sentenças dos bispos (Cartago 256) | Concílio de Cartago | 256 | latim | 5055 | publicada |
| Concílio de Antioquia | Concílio de Antioquia | 341 | grego | 2429 | publicada |
| Concílio de Laodiceia | Concílio de Laodiceia | c. 363 | grego | 1733 | publicada |
| Concílio de Roma de 1059 | Nicolau II | 1059 | latim | 2045 | publicada |
| Concílio de Benevento | Urbano II | 1091 | latim | 312 | publicada |

## Pedidos de 2026-12-27 (contínuo, L118)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-trento-sessao-3`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L118/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Trento, Sessão III | Concílio de Trento | 1546 | latim | 647 | publicada |
| Concílio de Trento, Sessão XVIII | Concílio de Trento | 1562 | latim | 1859 | publicada |
| Cum apud Sedem Apostolicam | Inocêncio III | 1198 | latim | 166 | publicada |
| Non ut Apponeres | Inocêncio III | 1206 | latim | 195 | publicada |
| Ex Parte Tua | Inocêncio III | 1206 | latim | 471 | publicada |

## Pedidos de 2026-12-27 (contínuo, L119)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-inocencio-iii-de-homine-qui`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L119/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| De Homine Qui | Inocêncio III | 1208 | latim | 472 | publicada |
| Decreto de 1647 sobre S. Pedro e S. Paulo | Santo Ofício | 1647 | latim | 154 | publicada |
| Instrução sobre os ritos dos ítalo-gregos | Clemente VIII | 1595 | latim | 1267 | publicada |
| Postquam Dei Munere | Pio IX | 1870 | latim | 765 | publicada |

## Pedidos de 2026-12-27 (contínuo, L120)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-xi-infinita-dei-misericordia`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L120/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Infinita Dei Misericordia | Pio XI | 1924 | latim | 2352 | publicada |
| Misericordiarum Deus | Pio XI | 1925 | latim | 7381 | publicada |
| Providentissimus Deus (1931) | Pio XI | 1931 | latim | 2346 | publicada |
| In Thesauris Sapientiae | Pio XI | 1931 | latim | 5238 | publicada |

## Pedidos de 2026-12-27 (contínuo, L121)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-girona-517`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L121/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Tarragona | Concílio de Tarragona | 516 | latim | 1132 | publicada |
| Concílio de Girona | Concílio de Girona | 517 | latim | 540 | publicada |
| Concílio de Valência (Espanha) | Concílio de Valência | 546 | latim | 1092 | publicada |
| Concílio de Carpentras | Concílio de Carpentras | 527 | latim | 715 | publicada |
| Concílio de Vaison II | Concílio de Vaison | 529 | latim | 712 | publicada |

## Pedidos de 2026-12-27 (contínuo, L122)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-arles-iv-524`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L122/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Arles IV | Concílio de Arles | 524 | latim | 652 | publicada |
| Concílio de Toledo II | Concílio de Toledo | 527 | latim | 1282 | publicada |
| Concílio de Lérida | Concílio de Lérida | 546 | latim | 1564 | publicada |
| Concílio de Epaone | Concílio de Epaone | 517 | latim | 2503 | publicada |
| Concílio de Orléans II | Concílio de Orléans | 533 | latim | 1079 | publicada |

## Pedidos de 2026-12-27 (contínuo, L123)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-clermont-535`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L123/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Clermont (535) | Concílio de Clermont | 535 | latim | 1872 | publicada |
| Concílio de Sevilha I | Concílio de Sevilha | 590 | latim | 748 | publicada |
| Concílio de Reims (625) | Concílio de Reims | 625 | latim | 1536 | publicada |
| Concílio de Toledo V | Concílio de Toledo | 636 | latim | 1798 | publicada |

## Pedidos de 2026-12-27 (contínuo, L124)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-paris-614`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L124/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Paris (614) | Concílio de Paris | 614 | latim | 2564 | publicada |
| Concílio de Toledo VII | Concílio de Toledo | 646 | latim | 3056 | publicada |
| Concílio de Toledo IX | Concílio de Toledo | 655 | latim | 2917 | publicada |
| Concílio de Mérida | Concílio de Mérida | 666 | latim | 5769 | publicada |
| Concílio de Braga III | Concílio de Braga | 675 | latim | 2821 | publicada |

## Pedidos de 2026-12-27 (contínuo, L125)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-autun-670`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L125/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Autun | Concílio de Autun | c. 670 | latim | 663 | publicada |
| Concílio de Hertford | Concílio de Hertford | 673 | latim | 900 | publicada |
| Concílio de Toledo XIII | Concílio de Toledo | 683 | latim | 8499 | publicada |
| Concílio de Toledo XIV | Concílio de Toledo | 684 | latim | 2032 | publicada |
| Concílio Quinissexto (Trulo) | Concílio in Trullo | 692 | grego | 12705 | publicada |

## Pedidos de 2026-12-27 (contínuo, L127)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-roma-1075`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L127/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio romano de 1075 | Gregório VII | 1075 | latim | 256 | publicada |
| Excomunhão de Henrique IV (1076) | Gregório VII | 1076 | latim | 846 | publicada |
| Concílio romano de 1080 | Gregório VII | 1080 | latim | 2525 | publicada |
| Concílio de Piacenza (1095) | Urbano II | 1095 | latim | 1864 | publicada |

## Pedidos de 2026-12-27 (contínuo, L126)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-braga-ii-572`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L126/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Braga II | Concílio de Braga | 572 | latim | 2369 | publicada |
| Concílio de Pavia (876) | Concílio de Pavia | 876 | latim | 2945 | publicada |
| Concílio de Troyes (878) | João VIII | 878 | latim | 2523 | publicada |
| Concílio de Mantaille | Concílio de Mantaille | 879 | latim | 1697 | publicada |
| Concílio Romano de 898 | João IX | 898 | latim | 2338 | publicada |

## Pedidos de 2026-12-27 (contínuo, L128)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-bari-1098`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L128/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Bari (1098) | Urbano II | 1098 | latim | 824 | publicada |
| Concílio de Troyes (1107) | Pascoal II | 1107 | latim | 902 | publicada |
| Sínodo de Latrão de 1112 | Pascoal II | 1112 | latim | 1256 | publicada |
| Concílio de Toulouse (1119) | Calisto II | 1119 | latim | 828 | publicada |
| Concílio de Soissons (1121) | Concílio de Soissons | 1121 | latim | 1704 | publicada |

## Pedidos de 2026-12-27 (contínuo, L129)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-worms-1122-concordata`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L129/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concordata de Worms (1122) | Calisto II | 1122 | latim | 829 | publicada |
| Concílio de Clermont (1130) | Inocêncio II | 1130 | latim | 1486 | publicada |
| Concílio de Reims (1131) | Inocêncio II | 1131 | latim | 1527 | publicada |
| Concílio de Pisa (1135) | Inocêncio II | 1135 | latim | 623 | publicada |
| Concílio de Westminster (1175) | Concílio de Westminster | 1175 | latim | 2419 | publicada |

## Pedidos de 2026-12-27 (contínuo, L131)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-gregorio-vii-a-anselmo-de-luca`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L131/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta a Anselmo de Luca | Gregório VII | 1073 | latim | 206 | publicada |
| Carta a Henrique IV (1074) | Gregório VII | 1074 | latim | 598 | publicada |
| Aos reis, condes e príncipes da Hispânia | Gregório VII | 1077 | latim | 1536 | publicada |
| Carta a Lanfranco | Gregório VII | 1079 | latim | 349 | publicada |
| Carta a Guilherme, rei dos ingleses | Gregório VII | 1080 | latim | 828 | publicada |

## Pedidos de 2026-12-27 (contínuo, L132)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-gregorio-vii-aos-armenios-sinada`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L132/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta ao arcebispo de Sinada, sobre os armênios | Gregório VII | 1080 | latim | 1227 | publicada |
| Carta a todos os cristãos, sobre a injúria à Sé Apostólica | Gregório VII | 1076 | latim | 315 | publicada |
| Carta a Henrique IV (1075) | Gregório VII | 1075 | latim | 1428 | publicada |
| Carta aos fiéis do reino dos teutônicos (1077) | Gregório VII | 1077 | latim | 614 | publicada |
| Carta aos príncipes teutônicos, de Canossa | Gregório VII | 1077 | latim | 829 | publicada |

## Pedidos de 2026-12-27 (contínuo, L130)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-oxford-1222`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L130/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Oxford (1222) | Concílio de Oxford | 1222 | latim | 6669 | publicada |
| Concílio de Lambeth (1281) | Concílio de Lambeth | 1281 | latim | 8421 | publicada |
| Movemur Ratione | Hilário | c. 464 | latim | 458 | publicada |
| Sínodo romano de 465 | Hilário | 465 | latim | 1623 | publicada |

## Pedidos de 2026-12-27 (contínuo, L133)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-gregorio-vii-aos-alemaes-henrique-e-rodolfo-1080`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L133/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta aos arcebispos e príncipes teutônicos (1080) | Gregório VII | c. 1080 | latim | 336 | publicada |
| Carta a Anselmo, arcebispo de Milão | Urbano II | 1088–1099 | latim | 74 | publicada |
| Carta a Hugo, arcebispo de Lyon | Urbano II | 1088–1099 | latim | 150 | publicada |
| Carta a Hugo, abade de Cluny | Urbano II | c. 1088 | latim | 271 | publicada |
| Concílio romano de 1089 | Urbano II | 1089 | latim | 550 | publicada |

## Pedidos de 2026-12-27 (contínuo, L134)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-melfi-1089`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L134/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Melfi | Urbano II | 1089 | latim | 1728 | publicada |
| Concílio de Nîmes | Urbano II | 1096 | latim | 1599 | publicada |
| Carta a Henrique V, imperador | Pascoal II | c. 1111 | latim | 617 | publicada |
| Carta a Anselmo, arcebispo de Cantuária | Pascoal II | 1100–1103 | latim | 358 | publicada |
| Carta a Henrique I, rei dos ingleses | Pascoal II | 1101–1105 | latim | 1214 | publicada |

## Pedidos de 2026-12-27 (contínuo, L135)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pascoal-ii-a-henrique-i-da-inglaterra-xcvii`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L135/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Segunda carta a Henrique I, rei dos ingleses | Pascoal II | 1101–1105 | latim | 354 | publicada |
| Concílio de Troyes (1128) e a Regra do Templo | Honório II | 1128 | latim | 7174 | publicada |
| Carta a Guilherme de Sens, sobre Pedro Lombardo | Alexandre III | 1170–1176 | latim | 343 | publicada |
| Concílio de Sens (1198) | Inocêncio III | 1198 | latim | 1934 | publicada |
| Concílio de Paris (1210) | Concílio de Paris | 1210 | latim | 2041 | publicada |

## Pedidos de 2026-12-27 (contínuo, L136)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-rouen-1214-roberto-de-courcon`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L136/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Rouen (1214), parte I | Roberto de Courçon | 1214 | latim | 2228 | publicada |
| Constituições sinodais de Odão, bispo de Paris | Odão de Sully | c. 1200 | latim | 5464 | publicada |
| Concílio de Montpellier (1215) | Pedro de Benevento | 1215 | latim | 3437 | publicada |
| Concílio de Salzburgo (1281) | Concílio de Salzburgo | 1281 | latim | 1974 | publicada |
| Concílio de Avinhão (1282) | Concílio de Avinhão | 1282 | latim | 2400 | publicada |

## Pedidos de 2026-12-27 (contínuo, L137)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-aquileia-1282`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L137/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Aquileia (1282) | Raimundo della Torre | 1282 | latim | 4416 | publicada |
| Concílio de Tours (1282) | Concílio de Tours | 1282 | latim | 1945 | publicada |
| Concílio de Tarragona (1282) | Concílio de Tarragona | 1282 | latim | 1253 | publicada |
| Concílio de Ravena (1286) | Concílio de Ravena | 1286 | latim | 3504 | publicada |
| Concílio de Rouen (1214), partes II e III | Roberto de Courçon | 1214 | latim | 8201 | publicada |

## Pedidos de 2026-12-27 (contínuo, L138)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-alexandre-iii-cum-christus`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L138/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Cum Christus | Alexandre III | 1177 | latim | 117 | publicada |
| In Quadam Nostra | Inocêncio III | 1209 | latim | 989 | publicada |
| Perniciosus Valde | Honório III | 1220 | latim | 82 | publicada |
| Carta a Leandro, bispo de Sevilha | Gregório Magno | 591 | latim | 711 | publicada |
| Carta a Virgílio de Arles e a Teodoro de Marselha | Gregório Magno | 591 | latim | 323 | publicada |
| Carta a Domingos, bispo de Cartago | Gregório Magno | 594 | latim | 303 | publicada |
| Carta à rainha Brunilda | Gregório Magno | 599 | latim | 787 | publicada |
| Carta a Agostinho, bispo dos ingleses | Gregório Magno | 601 | latim | 414 | publicada |

## Pedidos de 2026-12-27 (contínuo, L140)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-hormisdas-aos-ortodoxos-de-constantinopla`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L140/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta aos ortodoxos de Constantinopla | Hormisdas | 517 | latim | 414 | publicada |
| Carta aos arquimandritas da Síria | Hormisdas | 518 | latim | 667 | publicada |
| Carta aos bispos da província da Bética | Hormisdas | 521 | latim | 368 | publicada |
| Decretal aos bispos da Hispânia | Hormisdas | 517 | latim | 1323 | publicada |

## Pedidos de 2026-12-27 (contínuo, L141)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-magno-ep-7-italia-maniqueus`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L141/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta ao bispo de Aquileia (ep. 1) | Leão Magno | c. 442 | latim | 902 | publicada |
| Carta aos metropolitas do Ilírico (ep. 5) | Leão Magno | 444 | latim | 763 | publicada |
| Carta a Anastásio de Tessalônica (ep. 6) | Leão Magno | 444 | latim | 1227 | publicada |
| Carta aos bispos de toda a Itália (ep. 7) | Leão Magno | 444 | latim | 562 | publicada |
| Carta a Januário de Aquileia (ep. 18) | Leão Magno | 447 | latim | 441 | publicada |

## Pedidos de 2026-12-28 (contínuo, L142)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-magno-ep-9-dioscoro`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L142/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta a Dióscoro (ep. 9) | Leão Magno | 445 | latim | 887 | publicada |
| Carta aos bispos da Sicília (ep. 16) | Leão Magno | 447 | latim | 2455 | publicada |
| Carta a Anatólio sobre o cânon 28 (ep. 106) | Leão Magno | 452 | latim | 1500 | publicada |
| Carta a Máximo de Antioquia (ep. 119) | Leão Magno | 453 | latim | 1275 | publicada |
| Carta aos bispos da Mauritânia (ep. 12) | Leão Magno | 446 | latim | 2480 | publicada |

## Pedidos de 2026-12-28 (contínuo, L143)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-gregorio-magno-a-joao-de-ravena-monges`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L143/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta a João, bispo de Ravena | Gregório Magno | 594 | latim | 144 | publicada |
| Carta a Máximo, intruso em Salona | Gregório Magno | 594 | latim | 292 | publicada |
| Carta à imperatriz Constantina | Gregório Magno | 594 | latim | 944 | publicada |
| Carta aos bispos da Gália, sobre a simonia e os sínodos | Gregório Magno | 599 | latim | 2336 | publicada |

## Pedidos de 2026-12-28 (contínuo, L144)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-inocencio-i-a-rufo-de-tessalonica`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L144/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta a Anísio de Tessalônica | Inocêncio I | c. 402 | latim | 299 | publicada |
| Carta a Rufo de Tessalônica | Inocêncio I | 412 | latim | 530 | publicada |
| Comonitório aos seus legados | Zósimo | 418 | latim | 398 | publicada |
| Carta a Rufo, sobre Perigenes | Bonifácio I | c. 419 | latim | 497 | publicada |
| Carta a Cirilo de Alexandria | Celestino I | 430 | latim | 936 | publicada |

## Pedidos de 2026-12-28 (contínuo, L146)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-clemente-iv-turbato-corde`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L146/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Turbato Corde | Clemente IV | 1267 | latim | 248 | publicada |
| Impia Iudaeorum Perfidia | Inocêncio IV | 1244 | latim | 642 | publicada |
| Quo Elongati a Saeculo | Gregório IX | 1230 | latim | 1855 | publicada |
| Romani Pontificis (1256) | Alexandre IV | 1256 | latim | 1364 | publicada |
| Saepe Sanctam Ecclesiam | Bonifácio VIII | 1296 | latim | 700 | publicada |

## Pedidos de 2026-12-28 (contínuo, L145)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-celestino-i-aos-bispos-do-oriente-ep12`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L145/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta aos bispos do Oriente (ep. 12) | Celestino I | 430 | latim | 704 | publicada |
| Carta aos bispos da Hispânia (sínodo de Toledo) | Inocêncio I | c. 400 | latim | 1901 | publicada |
| Carta ao clero e ao povo de Constantinopla (c. 406) | Inocêncio I | c. 406 | latim | 718 | publicada |
| Carta aos bispos da Gália sobre Arles | Zósimo | 417 | latim | 513 | publicada |
| Carta ao clero e ao povo de Constantinopla (430) | Celestino I | 430 | latim | 2862 | publicada |

## Pedidos de 2026-12-28 (contínuo, L147)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-joao-xxii-super-illius-specula`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L147/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Super Illius Specula | João XXII | 1326 | latim | 572 | publicada |
| Apostolicae Sedis (1426) | Martinho V | 1426 | latim | 1168 | publicada |
| Redemptionem Misit | João XXII | 1323 | latim | 3696 | publicada |
| Supra Montem | Nicolau IV | 1289 | latim | 2703 | publicada |
| Fulgens Sicut Stella Matutina | Bento XII | 1335 | latim | 9489 | publicada |

## Pedidos de 2026-12-28 (contínuo, L148)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-inocencio-viii-dilectus-filius-pico`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L148/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Etsi ex Iniuncto Nobis | Inocêncio VIII | 1487 | latim | 1142 | publicada |
| In Minoribus Agentes | Pio II | 1463 | latim | 5069 | publicada |
| Ineffabilis Summi Providentia Patris | Pio II | 1464 | latim | 810 | publicada |
| Summis Desiderantes Affectibus | Inocêncio VIII | 1484 | latim | 1106 | publicada |
| Romanus Pontifex (1455) | Nicolau V | 1455 | latim | 3078 | publicada |

## Pedidos de 2026-12-28 (contínuo, L149)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-vaur-1368`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L149/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Vaur (1368) | Concílio de Vaur | 1368 | latim | 6340 | publicada |
| Concílio de Béziers (1351) | Concílio de Béziers | 1351 | latim | 5495 | publicada |
| Sínodo provincial de Praga (1355) | Ernesto de Pardubice | 1355 | latim | 4967 | publicada |
| Concílio de Londres (1382) | Guilherme Courtenay | 1382 | latim | 4189 | publicada |
| Constituições provinciais de Oxford (1408) | Tomás Arundel | 1408 | latim | 7852 | publicada |

## Pedidos de 2026-12-28 (contínuo, L150)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-sisto-iii-ep-7-perigenes-de-corinto`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L150/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta a Perigenes de Corinto (ep. 7) | Sisto III | 435 | latim | 278 | publicada |
| Carta ao sínodo de Tessalônica (ep. 8) | Sisto III | 435 | latim | 402 | publicada |
| Carta aos bispos do Ilírico (ep. 10) | Sisto III | 437 | latim | 789 | publicada |
| Carta a Doro de Benevento (ep. 19) | Leão Magno | 448 | latim | 762 | publicada |
| Carta aos arquimandritas de Constantinopla (ep. 32) | Leão Magno | 449 | latim | 304 | publicada |

## Pedidos de 2026-12-28 (contínuo, L151)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-magno-ep-17-sicilia-bens-das-igrejas`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L151/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta aos bispos da Sicília (ep. 17) | Leão Magno | 447 | latim | 307 | publicada |
| Cum Sicut Nuper (1561) | Pio IV | 1561 | latim | 485 | publicada |
| Mirabilis Deus in Sanctis Suis | São Pio V | 1567 | latim | 882 | publicada |
| Cum ad Tollenda | Júlio III | 1550 | latim | 626 | publicada |
| Cum Sicut Nuper (1554) | Júlio III | 1554 | latim | 624 | publicada |

## Pedidos de 2026-12-28 (contínuo, L152)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-pio-iv-benedictus-deus-1564`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L152/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Benedictus Deus (1564) | Pio IV | 1564 | latim | 1407 | publicada |
| Dominici Gregis Custodiae | Pio IV | 1564 | latim | 881 | publicada |
| Concílio de Basileia, Sessão II | Concílio de Basileia | 1432 | latim | 1045 | publicada |
| Concílio de Basileia, Sessão XIX | Concílio de Basileia | 1434 | latim | 1457 | publicada |
| Concílio de Basileia, Sessão XXXIII | Concílio de Basileia | 1439 | latim | 555 | publicada |

## Pedidos de 2026-12-28 (contínuo, L153)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-basileia-sessao-34-deposicao-de-eugenio-iv`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L153/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Constança, Sessão XLIV | Concílio de Constança | 1418 | latim | 1639 | publicada |
| Concílio de Constança, Sessão IV | Concílio de Constança | 1415 | latim | 995 | publicada |
| Carta a João de Antioquia (ep. 6) | Sisto III | 433 | latim | 898 | publicada |
| Carta a Proclo de Constantinopla (ep. 9) | Sisto III | 437 | latim | 506 | publicada |

## Pedidos de 2026-12-28 (contínuo, L154)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-basileia-sessoes-20-e-21`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L154/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Concílio de Basileia, Sessões XX e XXI | Concílio de Basileia | 1435 | latim | 3306 | publicada |
| Carta a Séptimo de Altino (ep. 2) | Leão Magno | c. 442 | latim | 321 | publicada |
| Carta ao segundo Sínodo de Éfeso (ep. 33) | Leão Magno | 449 | latim | 541 | publicada |
| Carta a Teodósio II depois do latrocínio (ep. 44) | Leão Magno | 449 | latim | 944 | publicada |
| Carta a Anatólio sobre os caídos (ep. 85) | Leão Magno | 451 | latim | 616 | publicada |

## Pedidos de 2026-12-28 (contínuo, L155)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-magno-ep-124-monges-da-palestina`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L155/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta aos monges da Palestina (ep. 124) | Leão Magno | 453 | latim | 2969 | publicada |
| Magnas Omnipotenti | Eugênio IV | 1437 | latim | 536 | publicada |
| Cum Tam Divino Quam Humano Iure | Júlio II | 1505 | latim | 1566 | publicada |
| Sacrosanctae Romanae Ecclesiae | Júlio II | 1511 | latim | 5409 | publicada |
| Ad Dominici Gregis Curam | Paulo III | 1536 | latim | 1430 | publicada |

## Pedidos de 2026-12-28 (contínuo, L156)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-julio-iii-exposcit-debitum`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L156/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Exposcit Debitum | Júlio III | 1550 | latim | 2658 | publicada |
| Circa Pastoralis Officii | Pio V | 1566 | latim | 2438 | publicada |
| Concílio de Constança, Sessão XII | Concílio de Constança | 1415 | latim | 5164 | publicada |
| Concílio de Constança, Sessão XXXVII | Concílio de Constança | 1417 | latim | 2864 | publicada |
| Concílio de Constança, Sessões XL e XLI | Concílio de Constança | 1417 | latim | 4599 | publicada |

## Pedidos de 2026-12-28 (contínuo, L158)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-magno-ep-20-eutiques`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L158/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta a Eutiques (ep. 20) | Leão Magno | 448 | latim | 128 | publicada |
| Exponi Nobis | Pio V | 1567 | latim | 1000 | publicada |
| Horrendum Illud Scelus | Pio V | 1568 | latim | 291 | publicada |
| Pervenit ad Aures Nostras | Nicolau V | 1448 | latim | 252 | publicada |
| Ex Supernae Dispositionis Arbitrio | Leão X | 1521 | latim | 1116 | publicada |

## Pedidos de 2026-12-28 (contínuo, L157)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-paulo-iii-etsi-cunctis-1543`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L157/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Etsi Cunctis | Paulo III | 1543 | latim | 2070 | publicada |
| Eius Qui Immobilis Permanens | Paulo III | 1535 | latim | 4965 | publicada |
| Initio Nostri Huius Pontificatus | Paulo III | 1542 | latim | 3678 | publicada |
| Concílio de Constança, Sessão XLIII | Concílio de Constança | 1418 | latim | 9067 | publicada |
| Concílio de Basileia, Sessão XXIII | Concílio de Basileia | 1436 | latim | 5874 | publicada |

## Pedidos de 2026-12-28 (contínuo, L159)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-gregorio-xiii-provisionis-nostrae`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L159/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Provisionis Nostrae | Gregório XIII | 1580 | latim | 225 | publicada |
| Cum Frequenter | Sisto V | 1587 | latim | 612 | publicada |
| Sicut ad Sacrorum Conciliorum Decreta | Pio IV | 1564 | latim | 479 | publicada |
| Carta a Pulquéria Augusta (ep. 60) | Leão Magno | 450 | latim | 315 | publicada |
| Profissão de Fé dos Gregos | Gregório XIII | 1575 | latim | 1353 | publicada |

## Pedidos de 2026-12-28 (contínuo, L160)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-eugenio-iv-gregis-nobis-crediti`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L160/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Gregis Nobis Crediti | Eugênio IV | 1447 | latim | 1238 | publicada |
| Cupientes Iudaeos | Paulo III | 1542 | latim | 1054 | publicada |
| Cum Nos Nuper | Pio V | 1567 | latim | 997 | publicada |
| Carta a Pulquéria Augusta (ep. 30) | Leão Magno | 449 | latim | 588 | publicada |
| Carta a Pulquéria Augusta (ep. 31) | Leão Magno | 449 | latim | 1396 | publicada |

## Pedidos de 2026-12-28 (contínuo, L161)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-eugenio-iv-non-mediocri-dolore`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L161/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Non Mediocri Dolore | Eugênio IV | 1439 | latim | 2764 | publicada |
| Illud Reputantes | Calisto III | 1456 | latim | 1168 | publicada |
| Dudum ad Nostram Audientiam | Eugênio IV | 1442 | latim | 1554 | publicada |
| Hebraeorum Gens Sola | Pio V | 1569 | latim | 1461 | publicada |
| Carta aos metropolitas do Ilírico (ep. 13) | Leão Magno | 446 | latim | 734 | publicada |

## Pedidos de 2026-12-28 (contínuo, L162)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-magno-ep-43-teodosio-concilio-na-italia`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L162/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta ao imperador Teodósio II (ep. 43) | Leão Magno | 449 | latim | 667 | publicada |
| Carta ao imperador Teodósio II (ep. 69) | Leão Magno | 450 | latim | 833 | publicada |
| Carta a Anatólio de Constantinopla (ep. 80) | Leão Magno | 451 | latim | 839 | publicada |
| Carta a Pulquéria Augusta (ep. 95) | Leão Magno | 451 | latim | 688 | publicada |
| Romanus Pontifex (1585) | Sisto V | 1585 | latim | 2074 | publicada |

## Pedidos de 2026-12-28 (contínuo, L163)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-magno-ep-105-pulqueria-ambicao-de-anatolio`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L163/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta a Pulquéria Augusta (ep. 105) | Leão Magno | 452 | latim | 996 | publicada |
| Carta a Juliano, bispo de Cós (ep. 109) | Leão Magno | 452 | latim | 860 | publicada |
| Carta a Cirilo de Alexandria (ep. 2) | Sisto III | 432 | grego | 393 | publicada |
| Alias Nos | Pio IV | 1564 | latim | 610 | publicada |
| Cum Secundum Apostolum | Paulo IV | 1558 | latim | 2056 | publicada |

## Pedidos de 2026-12-28 (contínuo, L164)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-magno-ep-104-marciano-ambicao-de-anatolio`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L164/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta ao imperador Marciano (ep. 104) | Leão Magno | 452 | latim | 1200 | publicada |
| Sancta Mater Ecclesia | Gregório XIII | 1584 | latim | 1077 | publicada |
| Detestabilis Avaritiae | Sisto V | 1586 | latim | 1562 | publicada |
| Lubricum Vitae Genus | Pio V | 1568 | latim | 996 | publicada |
| Carta a Cirilo de Alexandria (ep. 1) | Sisto III | 432 | grego | 878 | publicada |

## Pedidos de 2026-12-28 (contínuo, L166)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-magno-ep-37-teodosio-legados-a-efeso`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L166/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta ao imperador Teodósio II (ep. 37) | Leão Magno | 449 | latim | 264 | publicada |
| Carta a Flaviano de Constantinopla (ep. 38) | Leão Magno | 449 | latim | 364 | publicada |
| Carta a Flaviano de Constantinopla (ep. 39) | Leão Magno | 449 | latim | 213 | publicada |
| Carta a Pulquéria Augusta (ep. 112) | Leão Magno | 453 | latim | 496 | publicada |
| Carta aos bispos da Itália | Gregório Magno | 590/591 | latim | 145 | publicada |

## Pedidos de 2026-12-28 (contínuo, L165)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-magno-ep-59-clero-e-povo-de-constantinopla`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L165/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| In Sacrosancta Beati Petri | Pio IV | 1564 | latim | 2303 | publicada |
| Super Universas Orbis Ecclesias | Paulo IV | 1559 | latim | 3317 | publicada |
| Postquam Verus | Sisto V | 1586 | latim | 5088 | publicada |
| Carta ao clero e ao povo de Constantinopla (ep. 59) | Leão Magno | 450 | latim | 1961 | publicada |
| Carta a Cirilo de Alexandria (ep. 5) | Sisto III | 433 | latim | 1025 | publicada |

## Pedidos de 2026-12-28 (contínuo, L167)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-gregorio-magno-a-narses-atanasio-e-joao`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L167/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta ao conde Narses | Gregório Magno | 596 | latim | 546 | publicada |
| Fidei Digna Relatione | Eugênio IV | 1440 | latim | 454 | publicada |
| Olim | Nicolau V | 1451 | latim | 608 | publicada |
| Reddituri de Commisso | Calisto III | 1457 | latim | 1090 | publicada |
| Ineffabilis Divinae Providentiae | Paulo IV | 1558 | latim | 614 | publicada |

## Pedidos de 2026-12-28 (contínuo, L168)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-paulo-iv-ab-ea-ipsa-die-dispensas-matrimoniais`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L168/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Ab Ea Ipsa Die | Paulo IV | 1555 | latim | 447 | publicada |
| Alias Piae Memoriae | Gregório XIII | 1581 | latim | 999 | publicada |
| Cum Sacrorum Bibliorum | Clemente VIII | 1592 | latim | 570 | publicada |
| Etsi Alias | Clemente VIII | 1601 | latim | 761 | publicada |
| In Apostolici Culminis Specula | Paulo III | 1542 | latim | 883 | publicada |

## Pedidos de 2026-12-28 (contínuo, L170)

Trabalho contínuo (`~/Geremias/continuo/magisterio.md`). Branch `pedido-leao-magno-ep-82-marciano-fe-e-paz`, brief em `/mnt/arquivos/claude-tmp/mag-cont-L170/`.

| documento | autor | data | língua | palavras | estado |
|---|---|---|---|---|---|
| Carta ao imperador Marciano (ep. 82) | Leão Magno | 451 | latim | 427 | publicada |
| Carta ao imperador Marciano (ep. 83) | Leão Magno | 451 | latim | 592 | publicada |
| Carta a Anatólio de Constantinopla (ep. 91) | Leão Magno | 451 | latim | 227 | publicada |
| Carta ao imperador Marciano (ep. 94) | Leão Magno | 451 | latim | 384 | publicada |
| Carta a Jorge e a Teodoro, de Constantinopla | Gregório Magno | 597 | latim | 561 | publicada |

## Depois

Os próximos vêm da lista do Magistério em `/admin/sugestoes/`, quando o Gere pedir. O levantamento
(fontes, PDFs das *Acta*, dúvidas, reserva) está em `../../../anexos/sugestoes-pesquisa.md`, parte 2.
Os concílios gregos pedem o texto do Mansi (o latim on-line é de edição moderna).

## Armadilhas

- Os PDFs `ASS-*-ocr.pdf` e `AAS-*-ocr.pdf` do vatican.va não são fac-símiles: são o OCR do ABBYY recomposto em
  Times, sem a imagem das páginas, com erros próprios. Fac-símile verdadeiro: o microfilme do Internet Archive
  (`sim_acta-apostolicae-sedis_<data>_<vol>_<n>`, `sim_acta-sanctae-sedis-ephemerides-romanae_<anos>_<vol>`). Em
  05/12 os 50 documentos que se apoiavam nesses PDFs foram reconferidos com o microfilme (brief e relatórios em
  `/mnt/arquivos/claude-tmp/reconf/`, só no desktop; cada um com a seção «Reconferência» nas suas notas): ~150
  correções, umas 20 mudando o sentido, e a 2ª passada pôs as palavras do impresso onde o texto seguia outra edição
  (*Mit brennender Sorge*, *Immortale Dei*, *Libertas*). O link de cada fac-símile está em `FACSIMILE` (`obras.py`),
  e a página «Sobre» mostra os dois (versão digital e fac-símile). Documento novo das _Acta_: conferir já no microfilme.
- O vatican.va responde HTTP 200 a qualquer língua, mesmo sem tradução: conferir o texto da página.
- O texto do vatican.va vem de OCR das *Acta* e tem erros («f.. r.», «A. A. 5.»): corrigir só o evidente.
- O vatican.va às vezes põe parágrafos fora de `<p>`: o extrator os dá como `<solto>` desde 29/10 (a
  *Quas Primas* perdia o § 5). Os 10 primeiros foram conferidos: nada faltava.
- Texto que não é latim nem italiano: a língua entra em `ADJETIVO` (`obras.py`) e em `LINGUAS` (`gerar.mjs`).
- O Catecismo (PR #7, rascunho) também cria o autor `igreja-catolica`: ao juntar, ficar com uma
  entrada só em `conteudo/autores.js`.
