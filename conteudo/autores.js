/* Autores da biblioteca.
   Para acrescentar um autor, copie o modelo abaixo; o id é usado nas rotas (#/a/<id>)
   e no campo "autor" de cada obra. "ordem" (sobrenome, nome) não ordena mais a lista: desde 07/10/2026 ela segue o nome como está escrito. */

BIBLIOTECA.autor({
  id: 'machado-de-assis',
  nome: 'Machado de Assis',
  nomeCompleto: 'Joaquim Maria Machado de Assis',
  vida: '1839–1908',
  ordem: 'Assis, Machado de',
  nota: 'Romancista, contista, poeta e cronista carioca; fundador da Academia Brasileira de Letras.'
});

BIBLIOTECA.autor({
  id: 'graciliano-ramos',
  nome: 'Graciliano Ramos',
  nomeCompleto: 'Graciliano Ramos de Oliveira',
  vida: '1892–1953',
  ordem: 'Ramos, Graciliano',
  nota: 'Romancista, contista e memorialista alagoano.'
});

BIBLIOTECA.autor({
  id: 'lima-barreto',
  nome: 'Lima Barreto',
  nomeCompleto: 'Afonso Henriques de Lima Barreto',
  vida: '1881–1922',
  ordem: 'Barreto, Lima',
  nota: 'Romancista, contista e cronista carioca.'
});

BIBLIOTECA.autor({
  id: 'manuel-antonio-de-almeida',
  nome: 'Manuel Antônio de Almeida',
  nomeCompleto: 'Manuel Antônio de Almeida',
  vida: '1831–1861',
  ordem: 'Almeida, Manuel Antônio de',
  nota: 'Romancista e jornalista carioca; autor de um romance só, publicado sem o seu nome.'
});

BIBLIOTECA.autor({
  id: 'jose-de-alencar',
  nome: 'José de Alencar',
  nomeCompleto: 'José Martiniano de Alencar',
  vida: '1829–1877',
  ordem: 'Alencar, José de',
  nota: 'Romancista, dramaturgo e cronista cearense.'
});

BIBLIOTECA.autor({
  id: 'camilo-castelo-branco',
  nome: 'Camilo Castelo Branco',
  nomeCompleto: 'Camilo Ferreira Botelho Castelo Branco',
  vida: '1825–1890',
  ordem: 'Castelo Branco, Camilo',
  nota: 'Romancista português, o mais fecundo do seu século; autor de _Amor de Perdição_.'
});

BIBLIOTECA.autor({
  id: 'eca-de-queiros',
  nome: 'Eça de Queirós',
  nomeCompleto: 'José Maria de Eça de Queirós',
  vida: '1845–1900',
  ordem: 'Queirós, Eça de',
  nota: 'Romancista, contista e cronista português.'
});

BIBLIOTECA.autor({
  id: 'gil-vicente',
  nome: 'Gil Vicente',
  vida: '~1465–~1536',
  ordem: 'Vicente, Gil',
  nota: 'Dramaturgo português, autor de autos e farsas para a corte de D. Manuel e D. João III.'
});

/* Catolicismo ("area": a pasta da capa; sem ela, o autor fica em Literatura) */

BIBLIOTECA.autor({
  id: 'santa-teresinha',
  area: 'catolicismo',
  nome: 'Santa Teresinha',
  nomeCompleto: 'Teresa do Menino Jesus e da Sagrada Face (Thérèse Martin)',
  vida: '1873–1897',
  ordem: 'Teresinha do Menino Jesus, Santa',
  nota: 'Carmelita de Lisieux, doutora da Igreja. Obras em tradução do francês, com o original ao lado.'
});

BIBLIOTECA.autor({
  id: 'sao-clemente-romano',
  area: 'catolicismo',
  nome: 'São Clemente Romano',
  nomeCompleto: 'Clemente de Roma',
  vida: '~35–~99',
  ordem: 'Clemente Romano, São',
  nota: 'Bispo de Roma no fim do século I, Padre apostólico. Em tradução do grego.'
});

BIBLIOTECA.autor({
  id: 'santo-inacio-de-antioquia',
  area: 'catolicismo',
  nome: 'Santo Inácio de Antioquia',
  nomeCompleto: 'Inácio de Antioquia, também chamado Teóforo',
  vida: '~35–~107',
  ordem: 'Inácio de Antioquia, Santo',
  nota: 'Bispo de Antioquia, mártir em Roma sob Trajano, Padre apostólico. Em tradução do grego.'
});

BIBLIOTECA.autor({
  id: 'santo-inacio-de-loyola',
  area: 'catolicismo',
  nome: 'Santo Inácio de Loyola',
  nomeCompleto: 'Íñigo López de Oñaz y Loyola',
  vida: '1491–1556',
  ordem: 'Inácio de Loyola, Santo',
  lingua: 'es',
  nota: 'Fundador da Companhia de Jesus, autor dos _Exercícios espirituais_. Trechos na língua original.'
});

BIBLIOTECA.autor({
  id: 'santo-atanasio',
  area: 'catolicismo',
  nome: 'Santo Atanásio',
  nomeCompleto: 'Atanásio de Alexandria',
  vida: '~296–373',
  ordem: 'Atanásio, Santo',
  nota: 'Bispo de Alexandria, doutor da Igreja, defensor da fé de Niceia contra os arianos. Em tradução do grego.'
});

BIBLIOTECA.autor({
  id: 'santo-agostinho',
  area: 'catolicismo',
  nome: 'Santo Agostinho',
  nomeCompleto: 'Aurélio Agostinho de Hipona',
  vida: '354–430',
  ordem: 'Agostinho, Santo',
  nota: 'Bispo de Hipona, doutor da Igreja, convertido em Milão em 386. Em tradução do latim.'
});

BIBLIOTECA.autor({
  id: 'sulpicio-severo',
  area: 'catolicismo',
  nome: 'Sulpício Severo',
  nomeCompleto: 'Sulpício Severo (Sulpicius Severus)',
  vida: '~363–~420',
  ordem: 'Sulpício Severo',
  nota: 'Advogado da Aquitânia que deixou o mundo para a vida ascética, discípulo e biógrafo de São Martinho de Tours. Em tradução do latim.'
});

BIBLIOTECA.autor({
  id: 'santo-anselmo',
  area: 'catolicismo',
  nome: 'Santo Anselmo',
  nomeCompleto: 'Anselmo de Cantuária (Anselmus Cantuariensis)',
  vida: '1033–1109',
  ordem: 'Anselmo, Santo',
  lingua: 'la',
  nota: 'Monge beneditino nascido em Aosta, abade de Bec e arcebispo de Cantuária, doutor da Igreja. Na língua original, o latim.'
});

BIBLIOTECA.autor({
  id: 'tomas-de-kempis',
  area: 'catolicismo',
  nome: 'Tomás de Kempis',
  nomeCompleto: 'Thomas Hemerken a Kempis',
  vida: '~1380–1471',
  ordem: 'Kempis, Tomás de',
  lingua: 'la',
  nota: 'Cônego regular de Santo Agostinho nos Países Baixos, a quem se atribui a _Imitação de Cristo_. Na língua original, o latim.'
});

BIBLIOTECA.autor({
  id: 'sao-bernardo',
  area: 'catolicismo',
  nome: 'São Bernardo',
  nomeCompleto: 'Bernardo de Claraval (Bernardus Claraevallensis)',
  vida: '1090–1153',
  ordem: 'Bernardo, São',
  lingua: 'la',
  nota: 'Abade cisterciense de Claraval e doutor da Igreja. Na língua original, o latim.'
});

BIBLIOTECA.autor({
  id: 'sao-jeronimo',
  area: 'catolicismo',
  nome: 'São Jerônimo',
  nomeCompleto: 'Eusébio Jerônimo de Estridão (Eusebius Hieronymus)',
  vida: '~347–420',
  ordem: 'Jerônimo, São',
  nota: 'Presbítero, tradutor da Bíblia para o latim (a Vulgata) e doutor da Igreja; viveu como monge em Belém. Em tradução do latim.'
});

BIBLIOTECA.autor({
  id: 'sao-cipriano',
  area: 'catolicismo',
  nome: 'São Cipriano',
  nomeCompleto: 'Táscio Cecílio Cipriano (Thascius Caecilius Cyprianus)',
  vida: '~200–258',
  ordem: 'Cipriano, São',
  nota: 'Bispo de Cartago, mártir na perseguição de Valeriano. Em tradução do latim.'
});

BIBLIOTECA.autor({
  id: 'sao-patricio',
  area: 'catolicismo',
  nome: 'São Patrício',
  nomeCompleto: 'Patrício (Patricius)',
  vida: '~390–~461',
  ordem: 'Patrício, São',
  nota: 'Bispo e apóstolo da Irlanda, nascido na Britânia romana e levado cativo para a Irlanda na juventude. Em tradução do latim.'
});

BIBLIOTECA.autor({
  id: 'sao-possidio',
  area: 'catolicismo',
  nome: 'São Possídio',
  nomeCompleto: 'Possídio de Calama (Possidius)',
  vida: '~370–~440',
  ordem: 'Possídio, São',
  nota: 'Bispo de Calama, na Numídia, monge do mosteiro de Hipona e amigo de Santo Agostinho, com quem conviveu quase quarenta anos. Em tradução do latim.'
});

BIBLIOTECA.autor({
  id: 'sao-gregorio-magno',
  area: 'catolicismo',
  nome: 'São Gregório Magno',
  nomeCompleto: 'Gregório I, papa',
  vida: '~540–604',
  ordem: 'Gregório Magno, São',
  nota: 'Monge romano e papa de 590 a 604, doutor da Igreja, pastor e pregador. Em tradução do latim.'
});

BIBLIOTECA.autor({
  id: 'dom-chautard',
  area: 'catolicismo',
  nome: 'Dom Chautard',
  nomeCompleto: 'Jean-Baptiste Chautard',
  vida: '1858–1935',
  ordem: 'Chautard, Dom',
  nota: 'Monge trapista, abade de Sept-Fons. Em tradução do francês, com o original ao lado.'
});

BIBLIOTECA.autor({
  id: 'sao-francisco-de-sales',
  area: 'catolicismo',
  nome: 'São Francisco de Sales',
  nomeCompleto: 'Francisco de Sales (François de Sales)',
  vida: '1567–1622',
  ordem: 'Francisco de Sales, São',
  nota: 'Bispo de Genebra, com sede em Annecy, doutor da Igreja, fundador da Visitação com santa Joana de Chantal. Em tradução do francês, com o original ao lado.'
});

BIBLIOTECA.autor({
  id: 'joseph-tissot',
  area: 'catolicismo',
  nome: 'Joseph Tissot',
  nomeCompleto: 'Joseph Tissot',
  vida: '1840–1894',
  ordem: 'Tissot, Joseph',
  nota: 'Superior-geral dos Missionários de São Francisco de Sales, de Annecy. Em tradução do francês, com o original ao lado.'
});

BIBLIOTECA.autor({
  id: 'sao-john-henry-newman',
  area: 'catolicismo',
  nome: 'São John Henry Newman',
  nomeCompleto: 'John Henry Newman',
  vida: '1801–1890',
  ordem: 'Newman, John Henry, São',
  nota: 'Sacerdote anglicano de Oxford, convertido ao catolicismo em 1845, oratoriano e cardeal; canonizado em 2019. Em tradução do inglês, com o original ao lado.'
});

BIBLIOTECA.autor({
  id: 'g-k-chesterton',
  area: 'catolicismo',
  nome: 'G. K. Chesterton',
  nomeCompleto: 'Gilbert Keith Chesterton',
  vida: '1874–1936',
  ordem: 'Chesterton, G. K.',
  nota: 'Escritor e jornalista inglês, convertido ao catolicismo em 1922. Em tradução do inglês.'
});

/* As orações em latim, na língua original, com nota em cada palavra (edicoes/lingua-original), sob o
   nome «Orações»; «nome» logo depois de «id», como os Cards o leem. */
BIBLIOTECA.autor({
  id: 'oracoes',
  nome: 'Orações',
  area: 'catolicismo',
  nomeCompleto: 'Orações tradicionais da Igreja',
  coletivo: true,   // não é uma pessoa: as páginas não o dão como autor (schema.org Person)
  nota: 'Em latim, no texto do Missal e do Breviário romanos, com a forma em português rezada no Brasil.'
});

/* Textos cristãos antigos de autor desconhecido (a Didaqué), sob o nome «Anônimo». */
BIBLIOTECA.autor({
  id: 'anonimo',
  nome: 'Anônimo',
  area: 'catolicismo',
  nomeCompleto: 'Escritos cristãos de autor desconhecido',
  coletivo: true,   // não é uma pessoa: as páginas não o dão como autor (schema.org Person)
  nota: 'Textos cujo autor não se conhece: escritos dos primeiros séculos, em tradução do grego e do latim, e um soneto espanhol do século XVI, na língua original.'
});

/* Os documentos do Magistério (edicoes/magisterio/), em tradução nossa, com o original ao lado
   (pedido do Gere, 26/10/2026: «dentro de Igreja Católica, dentro de Catolicismo»). */
BIBLIOTECA.autor({
  id: 'igreja-catolica',
  nome: 'Igreja Católica',
  area: 'catolicismo',
  coletivo: true,   // não é uma pessoa
  nota: 'Documentos do Magistério, em tradução do original, com o texto oficial ao lado.'
});

/* Poetas (poemas publicados a partir do Versificador; ver ferramentas/poesia.py) */

BIBLIOTECA.autor({
  id: 'alberto-de-oliveira',
  nome: 'Alberto de Oliveira',
  nomeCompleto: 'Antônio Mariano Alberto de Oliveira',
  vida: '1857–1937',
  ordem: 'Oliveira, Alberto de',
  nota: 'Poeta parnasiano fluminense, da tríade com Olavo Bilac e Raimundo Correia.'
});

BIBLIOTECA.autor({
  id: 'alphonsus-de-guimaraens',
  nome: 'Alphonsus de Guimaraens',
  nomeCompleto: 'Afonso Henriques da Costa Guimarães',
  vida: '1870–1921',
  ordem: 'Guimaraens, Alphonsus de',
  nota: 'Poeta simbolista mineiro, o poeta da morte da amada.'
});

BIBLIOTECA.autor({
  id: 'alvares-de-azevedo',
  nome: 'Álvares de Azevedo',
  nomeCompleto: 'Manuel Antônio Álvares de Azevedo',
  vida: '1831–1852',
  ordem: 'Azevedo, Álvares de',
  nota: 'Poeta da segunda geração romântica, morto aos vinte anos.'
});

BIBLIOTECA.autor({
  id: 'antero-de-quental',
  nome: 'Antero de Quental',
  nomeCompleto: 'Antero Tarquínio de Quental',
  vida: '1842–1891',
  ordem: 'Quental, Antero de',
  nota: 'Poeta e pensador açoriano, da Geração de 70; sonetista.'
});

BIBLIOTECA.autor({
  id: 'antonio-nobre',
  nome: 'António Nobre',
  nomeCompleto: 'António Pereira Nobre',
  vida: '1867–1900',
  ordem: 'Nobre, António',
  nota: 'Poeta portuense, autor de um só livro publicado em vida, _Só_.'
});

BIBLIOTECA.autor({
  id: 'augusto-dos-anjos',
  nome: 'Augusto dos Anjos',
  nomeCompleto: 'Augusto de Carvalho Rodrigues dos Anjos',
  vida: '1884–1914',
  ordem: 'Anjos, Augusto dos',
  nota: 'Poeta paraibano, autor de um livro único, _Eu_.'
});

BIBLIOTECA.autor({
  id: 'bocage',
  nome: 'Bocage',
  nomeCompleto: 'Manuel Maria Barbosa du Bocage',
  vida: '1765–1805',
  ordem: 'Bocage',
  nota: 'Poeta de Setúbal, o grande sonetista do arcadismo português.'
});

BIBLIOTECA.autor({
  id: 'camilo-pessanha',
  nome: 'Camilo Pessanha',
  nomeCompleto: 'Camilo de Almeida Pessanha',
  vida: '1867–1926',
  ordem: 'Pessanha, Camilo',
  nota: 'Poeta simbolista português, que viveu em Macau; autor da _Clepsidra_.'
});

BIBLIOTECA.autor({
  id: 'casimiro-de-abreu',
  nome: 'Casimiro de Abreu',
  nomeCompleto: 'Casimiro José Marques de Abreu',
  vida: '1839–1860',
  ordem: 'Abreu, Casimiro de',
  nota: 'Poeta romântico fluminense, autor de _As Primaveras_.'
});

BIBLIOTECA.autor({
  id: 'castro-alves',
  nome: 'Castro Alves',
  nomeCompleto: 'Antônio Frederico de Castro Alves',
  vida: '1847–1871',
  ordem: 'Alves, Castro',
  nota: 'Poeta romântico baiano, o poeta dos escravos.'
});

BIBLIOTECA.autor({
  id: 'cesario-verde',
  nome: 'Cesário Verde',
  nomeCompleto: 'José Joaquim Cesário Verde',
  vida: '1855–1886',
  ordem: 'Verde, Cesário',
  nota: 'Poeta lisboeta, pintor da cidade e do campo.'
});

BIBLIOTECA.autor({
  id: 'claudio-manuel-da-costa',
  nome: 'Cláudio Manuel da Costa',
  nomeCompleto: 'Cláudio Manuel da Costa',
  vida: '1729–1789',
  ordem: 'Costa, Cláudio Manuel da',
  nota: 'Poeta árcade mineiro, da Inconfidência.'
});

BIBLIOTECA.autor({
  id: 'cruz-e-sousa',
  nome: 'Cruz e Sousa',
  nomeCompleto: 'João da Cruz e Sousa',
  vida: '1861–1898',
  ordem: 'Sousa, Cruz e',
  nota: 'Poeta catarinense, o maior nome do simbolismo brasileiro.'
});

BIBLIOTECA.autor({
  id: 'fagundes-varela',
  nome: 'Fagundes Varela',
  nomeCompleto: 'Luís Nicolau Fagundes Varela',
  vida: '1841–1875',
  ordem: 'Varela, Fagundes',
  nota: 'Poeta romântico fluminense.'
});

BIBLIOTECA.autor({
  id: 'fernando-pessoa',
  nome: 'Fernando Pessoa',
  nomeCompleto: 'Fernando António Nogueira Pessoa',
  vida: '1888–1935',
  ordem: 'Pessoa, Fernando',
  nota: 'Poeta lisboeta; escreveu em seu nome e no de heterônimos, como Alberto Caeiro, Ricardo Reis e Álvaro de Campos.'
});

BIBLIOTECA.autor({
  id: 'florbela-espanca',
  nome: 'Florbela Espanca',
  nomeCompleto: 'Flor Bela de Alma da Conceição Espanca',
  vida: '1894–1930',
  ordem: 'Espanca, Florbela',
  nota: 'Poeta alentejana, sonetista.'
});

BIBLIOTECA.autor({
  id: 'francisca-julia',
  nome: 'Francisca Júlia',
  nomeCompleto: 'Francisca Júlia da Silva',
  vida: '1871–1920',
  ordem: 'Júlia, Francisca',
  nota: 'Poeta parnasiana paulista, autora de _Mármores_.'
});

BIBLIOTECA.autor({
  id: 'goncalves-dias',
  nome: 'Gonçalves Dias',
  nomeCompleto: 'Antônio Gonçalves Dias',
  vida: '1823–1864',
  ordem: 'Dias, Gonçalves',
  nota: 'Poeta romântico maranhense, da poesia indianista e da «Canção do exílio».'
});

BIBLIOTECA.autor({
  id: 'gregorio-de-matos',
  nome: 'Gregório de Matos',
  nomeCompleto: 'Gregório de Matos e Guerra',
  vida: '1636–1696',
  ordem: 'Matos, Gregório de',
  nota: 'Poeta barroco baiano, o Boca do Inferno; a obra chegou até nós em manuscritos.'
});

BIBLIOTECA.autor({
  id: 'junqueira-freire',
  nome: 'Junqueira Freire',
  nomeCompleto: 'Luís José Junqueira Freire',
  vida: '1832–1855',
  ordem: 'Freire, Junqueira',
  nota: 'Poeta romântico baiano, monge beneditino.'
});

BIBLIOTECA.autor({
  id: 'luis-de-camoes',
  nome: 'Luís de Camões',
  nomeCompleto: 'Luís Vaz de Camões',
  vida: '~1524–1580',
  ordem: 'Camões, Luís de',
  nota: 'Poeta de _Os Lusíadas_ e o maior lírico da língua.'
});

BIBLIOTECA.autor({
  id: 'mario-de-andrade',
  nome: 'Mário de Andrade',
  nomeCompleto: 'Mário Raul de Morais Andrade',
  vida: '1893–1945',
  ordem: 'Andrade, Mário de',
  nota: 'Poeta, romancista e musicólogo paulistano, figura central do modernismo.'
});

BIBLIOTECA.autor({
  id: 'oswald-de-andrade',
  nome: 'Oswald de Andrade',
  nomeCompleto: 'José Oswald de Sousa Andrade',
  vida: '1890–1954',
  ordem: 'Andrade, Oswald de',
  nota: 'Poeta, romancista e dramaturgo paulistano, um dos líderes do modernismo; autor dos manifestos da poesia pau-brasil e antropófago.'
});

BIBLIOTECA.autor({
  id: 'olavo-bilac',
  nome: 'Olavo Bilac',
  nomeCompleto: 'Olavo Brás Martins dos Guimarães Bilac',
  vida: '1865–1918',
  ordem: 'Bilac, Olavo',
  nota: 'Poeta parnasiano carioca, o Príncipe dos Poetas Brasileiros.'
});

BIBLIOTECA.autor({
  id: 'raimundo-correia',
  nome: 'Raimundo Correia',
  nomeCompleto: 'Raimundo da Mota de Azevedo Correia',
  vida: '1859–1911',
  ordem: 'Correia, Raimundo',
  nota: 'Poeta parnasiano maranhense.'
});

BIBLIOTECA.autor({
  id: 'raul-de-leoni',
  nome: 'Raul de Leoni',
  nomeCompleto: 'Raul de Leoni Ramos',
  vida: '1895–1926',
  ordem: 'Leoni, Raul de',
  nota: 'Poeta fluminense, autor de _Luz Mediterrânea_.'
});

BIBLIOTECA.autor({
  id: 'tomas-antonio-gonzaga',
  nome: 'Tomás Antônio Gonzaga',
  nomeCompleto: 'Tomás Antônio Gonzaga',
  vida: '1744–1810',
  ordem: 'Gonzaga, Tomás Antônio',
  nota: 'Poeta árcade, o Dirceu de _Marília de Dirceu_; inconfidente.'
});

BIBLIOTECA.autor({
  id: 'basilio-da-gama',
  nome: 'Basílio da Gama',
  nomeCompleto: 'José Basílio da Gama',
  vida: '1741–1795',
  ordem: 'Gama, Basílio da',
  nota: 'Poeta árcade mineiro, autor de _O Uraguai_.'
});

BIBLIOTECA.autor({
  id: 'vicente-de-carvalho',
  nome: 'Vicente de Carvalho',
  nomeCompleto: 'Vicente Augusto de Carvalho',
  vida: '1866–1924',
  ordem: 'Carvalho, Vicente de',
  nota: 'Poeta parnasiano santista, o poeta do mar.'
});

/* Literatura em tradução: nenhuma. O Beowulf (tradução por IA) saiu em 23/10/2026: o Gere não põe
   tradução de IA na Literatura e combina a do Beowulf com um tradutor. Os poemas traduzidos pelo
   Versificador saíram em 20/10/2026 (PUBLICAR_TRADUCOES em ferramentas/poesia.py). */

/* Na língua original, sem tradução nossa ("lingua": a língua em que o autor aparece na Literatura;
   cada palavra dos poemas abre uma nota, ver edicoes/lingua-original/README.md). Poe, Baudelaire
   e Verlaine voltaram assim em 20/10/2026; uma tradução em domínio público, quando há, fica ao lado. */
BIBLIOTECA.autor({
  id: 'jorge-manrique',
  nome: 'Jorge Manrique',
  nomeCompleto: 'Jorge Manrique',
  vida: '~1440–1479',
  lingua: 'es',
  nota: 'Poeta e cavaleiro castelhano do século XV, autor das Coplas pela morte do pai, a elegia mais célebre da língua espanhola.'
});

BIBLIOTECA.autor({
  id: 'garcilaso-de-la-vega',
  nome: 'Garcilaso de la Vega',
  nomeCompleto: 'Garcilaso de la Vega',
  vida: '~1500–1536',
  lingua: 'es',
  nota: 'Poeta do Renascimento espanhol, que aclimatou no castelhano o soneto e o verso italiano.'
});

BIBLIOTECA.autor({
  id: 'francisco-de-quevedo',
  nome: 'Francisco de Quevedo',
  nomeCompleto: 'Francisco Gómez de Quevedo y Santibáñez Villegas',
  vida: '1580–1645',
  lingua: 'es',
  nota: 'Poeta e prosador do Século de Ouro espanhol.'
});

BIBLIOTECA.autor({
  id: 'sao-joao-da-cruz',
  area: 'catolicismo',
  nome: 'São João da Cruz',
  nomeCompleto: 'Juan de Yepes Álvarez (San Juan de la Cruz)',
  vida: '1542–1591',
  ordem: 'João da Cruz, São',
  lingua: 'es',
  nota: 'Carmelita, doutor da Igreja e poeta místico do Século de Ouro espanhol. Em tradução do espanhol; o poema, na língua original.'
});

BIBLIOTECA.autor({
  id: 'william-shakespeare',
  nome: 'William Shakespeare',
  nomeCompleto: 'William Shakespeare',
  vida: '1564–1616',
  lingua: 'en',
  nota: 'Dramaturgo e poeta inglês.'
});

BIBLIOTECA.autor({
  id: 'john-donne',
  nome: 'John Donne',
  nomeCompleto: 'John Donne',
  vida: '1572–1631',
  lingua: 'en',
  nota: 'Poeta e pregador inglês, o maior dos poetas metafísicos.'
});

BIBLIOTECA.autor({
  id: 'john-milton',
  nome: 'John Milton',
  nomeCompleto: 'John Milton',
  vida: '1608–1674',
  lingua: 'en',
  nota: 'Poeta inglês, autor de _Paraíso Perdido_ e de _Paraíso Reconquistado_.'
});

BIBLIOTECA.autor({
  id: 'john-keats',
  nome: 'John Keats',
  nomeCompleto: 'John Keats',
  vida: '1795–1821',
  lingua: 'en',
  nota: 'Poeta romântico inglês.'
});

BIBLIOTECA.autor({
  id: 'gerard-manley-hopkins',
  nome: 'Gerard Manley Hopkins',
  nomeCompleto: 'Gerard Manley Hopkins',
  vida: '1844–1889',
  lingua: 'en',
  nota: 'Poeta inglês e padre jesuíta; os poemas dele só saíram em livro em 1918.'
});

BIBLIOTECA.autor({
  id: 'edgar-allan-poe',
  nome: 'Edgar Allan Poe',
  nomeCompleto: 'Edgar Allan Poe',
  vida: '1809–1849',
  lingua: 'en',
  nota: 'Poeta e contista norte-americano.'
});

BIBLIOTECA.autor({
  id: 'pierre-de-ronsard',
  nome: 'Pierre de Ronsard',
  nomeCompleto: 'Pierre de Ronsard',
  vida: '1524–1585',
  lingua: 'fr',
  nota: 'Poeta do Renascimento francês, o principal da Plêiade.'
});

BIBLIOTECA.autor({
  id: 'victor-hugo',
  nome: 'Victor Hugo',
  nomeCompleto: 'Victor-Marie Hugo',
  vida: '1802–1885',
  lingua: 'fr',
  nota: 'Poeta, romancista e dramaturgo francês.'
});

BIBLIOTECA.autor({
  id: 'jean-de-la-fontaine',
  nome: 'Jean de La Fontaine',
  nomeCompleto: 'Jean de La Fontaine',
  vida: '1621–1695',
  lingua: 'fr',
  nota: 'Poeta francês, autor das _Fábulas_.'
});

BIBLIOTECA.autor({
  id: 'moliere',
  nome: 'Molière',
  nomeCompleto: 'Jean-Baptiste Poquelin, dito Molière',
  vida: '1622–1673',
  lingua: 'fr',
  nota: 'Comediógrafo e ator francês.'
});

BIBLIOTECA.autor({
  id: 'arthur-rimbaud',
  nome: 'Arthur Rimbaud',
  nomeCompleto: 'Jean Nicolas Arthur Rimbaud',
  vida: '1854–1891',
  lingua: 'fr',
  nota: 'Poeta francês; escreveu toda a sua obra antes dos 21 anos.'
});

BIBLIOTECA.autor({
  id: 'charles-baudelaire',
  nome: 'Charles Baudelaire',
  nomeCompleto: 'Charles-Pierre Baudelaire',
  vida: '1821–1867',
  lingua: 'fr',
  nota: 'Poeta francês, autor de _As Flores do Mal_.'
});

BIBLIOTECA.autor({
  id: 'paul-verlaine',
  nome: 'Paul Verlaine',
  nomeCompleto: 'Paul-Marie Verlaine',
  vida: '1844–1896',
  lingua: 'fr',
  nota: 'Poeta simbolista francês.'
});

BIBLIOTECA.autor({
  id: 'gustavo-adolfo-becquer',
  nome: 'Gustavo Adolfo Bécquer',
  nomeCompleto: 'Gustavo Adolfo Claudio Domínguez Bastida',
  vida: '1836–1870',
  lingua: 'es',
  nota: 'Poeta e prosador do romantismo espanhol, autor das _Rimas_ e das _Leyendas_.'
});

BIBLIOTECA.autor({
  id: 'antonio-machado',
  nome: 'Antonio Machado',
  nomeCompleto: 'Antonio Cipriano José María y Francisco de Santa Ana Machado Ruiz',
  vida: '1875–1939',
  lingua: 'es',
  nota: 'Poeta espanhol da Geração de 98, autor de _Soledades_ e _Campos de Castilla_.'
});

BIBLIOTECA.autor({
  id: 'cervantes',
  nome: 'Miguel de Cervantes',
  nomeCompleto: 'Miguel de Cervantes Saavedra',
  vida: '1547–1616',
  lingua: 'es',
  nota: 'Romancista, poeta e dramaturgo espanhol, soldado em Lepanto e cativo em Argel, autor do _Dom Quixote_ e das _Novelas exemplares_.'
});

BIBLIOTECA.autor({
  id: 'jose-marti',
  nome: 'José Martí',
  nomeCompleto: 'José Julián Martí Pérez',
  vida: '1853–1895',
  lingua: 'es',
  nota: 'Poeta, jornalista e herói da independência de Cuba, autor de _Ismaelillo_ e dos _Versos sencillos_.'
});

BIBLIOTECA.autor({
  id: 'emily-dickinson',
  nome: 'Emily Dickinson',
  nomeCompleto: 'Emily Elizabeth Dickinson',
  vida: '1830–1886',
  lingua: 'en',
  nota: 'Poeta norte-americana; quase toda a obra saiu depois da morte dela.'
});

BIBLIOTECA.autor({
  id: 'robert-louis-stevenson',
  nome: 'Robert Louis Stevenson',
  nomeCompleto: 'Robert Louis Balfour Stevenson',
  vida: '1850–1894',
  lingua: 'en',
  nota: 'Escritor escocês, autor de _A Ilha do Tesouro_ e de poemas.'
});

BIBLIOTECA.autor({
  id: 'oscar-wilde',
  nome: 'Oscar Wilde',
  nomeCompleto: 'Oscar Fingal O’Flahertie Wills Wilde',
  vida: '1854–1900',
  lingua: 'en',
  nota: 'Escritor irlandês, autor de _O Retrato de Dorian Gray_, de comédias e de contos de fadas.'
});

BIBLIOTECA.autor({
  id: 'marcial',
  nome: 'Marcial',
  nomeCompleto: 'Marco Valério Marcial',
  vida: '~40–~104',
  lingua: 'la',
  nota: 'Poeta latino nascido na Hispânia, que viveu em Roma; mestre do epigrama.'
});

BIBLIOTECA.autor({
  id: 'catulo',
  nome: 'Catulo',
  nomeCompleto: 'Caio Valério Catulo',
  vida: '~84–~54 a.C.',
  lingua: 'la',
  nota: 'Poeta latino de Verona; os seus poemas a Lésbia estão entre os mais pessoais da poesia antiga.'
});

BIBLIOTECA.autor({
  id: 'fedro',
  nome: 'Fedro',
  nomeCompleto: 'Fedro',
  vida: '~15 a.C.–~50',
  lingua: 'la',
  nota: 'Escravo liberto de Augusto, pôs em verso latino as fábulas de Esopo.'
});

/* Não-ficção (área ainda sem link na capa, até o Gere aprovar a primeira obra) */
BIBLIOTECA.autor({
  id: 'platao',
  nome: 'Platão',
  nomeCompleto: 'Platão de Atenas',
  vida: '~428–348 a.C.',
  ordem: 'Platão',
  area: 'nao-ficcao',
  nota: 'Filósofo ateniense, discípulo de Sócrates e mestre de Aristóteles.'
});

BIBLIOTECA.autor({
  id: 'pero-vaz-de-caminha',
  nome: 'Pero Vaz de Caminha',
  nomeCompleto: 'Pero Vaz de Caminha',
  vida: '~1450–1500',
  ordem: 'Caminha, Pero Vaz de',
  area: 'nao-ficcao',
  nota: 'Escrivão da armada de Pedro Álvares Cabral, autor da carta que deu notícia do achamento do Brasil.'
});

BIBLIOTECA.autor({
  id: 'joaquim-nabuco',
  nome: 'Joaquim Nabuco',
  nomeCompleto: 'Joaquim Aurélio Barreto Nabuco de Araújo',
  vida: '1849–1910',
  ordem: 'Nabuco, Joaquim',
  area: 'nao-ficcao',
  nota: 'Político, diplomata e escritor pernambucano; líder do movimento abolicionista e fundador da Academia Brasileira de Letras.'
});

BIBLIOTECA.autor({
  id: 'pero-lopes-de-sousa',
  nome: 'Pero Lopes de Sousa',
  nomeCompleto: 'Pero Lopes de Sousa',
  vida: 'c. 1497–1539',
  ordem: 'Sousa, Pero Lopes de',
  area: 'nao-ficcao',
  nota: 'Fidalgo português, irmão de Martim Afonso de Sousa, de quem foi capitão na armada de 1530 ao Brasil; donatário das capitanias de Santo Amaro, Itamaracá e Santana. Morreu em 1539, num naufrágio, na volta da Índia.'
});

BIBLIOTECA.autor({
  id: 'jose-de-anchieta',
  nome: 'São José de Anchieta',
  nomeCompleto: 'José de Anchieta y Llarena',
  vida: '1534–1597',
  ordem: 'Anchieta, São José de',
  area: 'nao-ficcao',
  nota: 'Jesuíta nascido em Tenerife, nas Canárias, missionário no Brasil por 44 anos, um dos fundadores de São Paulo e do Rio de Janeiro, provincial da Companhia e autor da primeira gramática do tupi; canonizado em 2014.'
});

BIBLIOTECA.autor({
  id: 'pero-rodrigues',
  nome: 'Pero Rodrigues',
  nomeCompleto: 'Pero Rodrigues',
  vida: '1542–1628',
  ordem: 'Rodrigues, Pero',
  area: 'nao-ficcao',
  nota: 'Jesuíta português, nascido em Évora, provincial da Companhia de Jesus no Brasil e primeiro biógrafo de José de Anchieta.'
});

BIBLIOTECA.autor({
  id: 'plutarco',
  nome: 'Plutarco',
  nomeCompleto: 'Plutarco de Queroneia',
  vida: '~46–~120',
  ordem: 'Plutarco',
  area: 'nao-ficcao',
  nota: 'Escritor grego da Beócia, sacerdote de Apolo em Delfos, autor das Vidas paralelas de gregos e romanos.'
});

BIBLIOTECA.autor({
  id: 'fernao-lopes',
  nome: 'Fernão Lopes',
  nomeCompleto: 'Fernão Lopes',
  vida: '~1380–~1460',
  ordem: 'Lopes, Fernão',
  area: 'nao-ficcao',
  nota: 'Guarda-mor da Torre do Tombo e primeiro cronista-mor de Portugal, autor das crônicas de D. Pedro I, D. Fernando e D. João I.'
});

BIBLIOTECA.autor({
  id: 'herodoto',
  nome: 'Heródoto',
  nomeCompleto: 'Heródoto de Halicarnasso',
  vida: '~484–~425 a.C.',
  ordem: 'Heródoto',
  area: 'nao-ficcao',
  nota: 'Historiador grego da Ásia Menor, autor das Histórias sobre as guerras entre gregos e persas.'
});

BIBLIOTECA.autor({
  id: 'seneca',
  nome: 'Sêneca',
  nomeCompleto: 'Lúcio Aneu Sêneca',
  vida: '~4 a.C.–65 d.C.',
  ordem: 'Sêneca',
  area: 'nao-ficcao',
  nota: 'Filósofo estoico romano, nascido em Córdova, preceptor e conselheiro de Nero.'
});

BIBLIOTECA.autor({
  id: 'liev-tolstoi',
  nome: 'Liev Tolstói',
  nomeCompleto: 'Liev Nikoláievitch Tolstói',
  vida: '1828–1910',
  ordem: 'Tolstói, Liev',
  area: 'nao-ficcao',
  nota: 'Romancista russo, autor de Guerra e paz e Anna Kariênina; na maturidade, escritor religioso e moralista.'
});

BIBLIOTECA.autor({
  id: 'frederick-douglass',
  nome: 'Frederick Douglass',
  nomeCompleto: 'Frederick Douglass',
  vida: '~1818–1895',
  ordem: 'Douglass, Frederick',
  area: 'nao-ficcao',
  nota: 'Nascido escravo em Maryland, com o nome de Frederick Augustus Washington Bailey, fugiu em 1838 e tornou-se o maior orador do abolicionismo americano.'
});

BIBLIOTECA.autor({
  id: 'benjamin-franklin',
  nome: 'Benjamin Franklin',
  nomeCompleto: 'Benjamin Franklin',
  vida: '1706–1790',
  ordem: 'Franklin, Benjamin',
  area: 'nao-ficcao',
  nota: 'Tipógrafo, cientista e político de Filadélfia, um dos fundadores dos Estados Unidos.'
});

BIBLIOTECA.autor({
  id: 'vergilio',
  nome: 'Vergílio',
  nomeCompleto: 'Públio Vergílio Marão',
  vida: '70–19 a.C.',
  lingua: 'la',
  nota: 'Poeta latino de Mântua, autor das Bucólicas, das Geórgicas e da Eneida.'
});

BIBLIOTECA.autor({
  id: 'horacio',
  nome: 'Horácio',
  nomeCompleto: 'Quinto Horácio Flaco',
  vida: '65–8 a.C.',
  lingua: 'la',
  nota: 'Poeta latino de Venúsia, filho de um liberto; autor das Odes, das Sátiras e das Epístolas.'
});

BIBLIOTECA.autor({
  id: 'ovidio',
  nome: 'Ovídio',
  nomeCompleto: 'Públio Ovídio Nasão',
  vida: '43 a.C.–17/18 d.C.',
  lingua: 'la',
  nota: 'Poeta latino de Sulmona, autor das Metamorfoses, dos Fastos e das Heroides; morreu no exílio, em Tomis, no mar Negro.'
});

BIBLIOTECA.autor({
  id: 'gustave-flaubert',
  nome: 'Gustave Flaubert',
  nomeCompleto: 'Gustave Flaubert',
  vida: '1821–1880',
  lingua: 'fr',
  nota: 'Romancista francês de Rouen, autor de _Madame Bovary_, de _A Educação Sentimental_ e dos _Três Contos_.'
});

BIBLIOTECA.autor({
  id: 'giacomo-leopardi',
  nome: 'Giacomo Leopardi',
  nomeCompleto: 'Giacomo Taldegardo Francesco di Sales Saverio Pietro Leopardi',
  vida: '1798–1837',
  lingua: 'it',
  nota: 'Poeta e pensador italiano de Recanati, autor dos Canti e das Operette morali.'
});

BIBLIOTECA.autor({
  id: 'giosue-carducci',
  nome: 'Giosuè Carducci',
  nomeCompleto: 'Giosuè Alessandro Giuseppe Carducci',
  vida: '1835–1907',
  lingua: 'it',
  nota: 'Poeta e professor italiano da Toscana, Prêmio Nobel de Literatura de 1906.'
});

BIBLIOTECA.autor({
  id: 'giovanni-pascoli',
  nome: 'Giovanni Pascoli',
  nomeCompleto: 'Giovanni Placido Agostino Pascoli',
  vida: '1855–1912',
  lingua: 'it',
  nota: 'Poeta italiano da Romanha, autor de Myricae e dos Canti di Castelvecchio.'
});

BIBLIOTECA.autor({
  id: 'carlo-collodi',
  nome: 'Carlo Collodi',
  nomeCompleto: 'Carlo Lorenzini',
  vida: '1826–1890',
  lingua: 'it',
  nota: 'Escritor e jornalista florentino, autor de As aventuras de Pinóquio.'
});

BIBLIOTECA.autor({
  id: 'albert-einstein',
  nome: 'Albert Einstein',
  vida: '1879–1955',
  ordem: 'Einstein, Albert',
  area: 'nao-ficcao',
  nota: 'Físico alemão, autor da teoria da relatividade especial (1905) e da geral (1915); Prêmio Nobel de Física de 1921.'
});

BIBLIOTECA.autor({
  id: 'alexis-de-tocqueville',
  nome: 'Alexis de Tocqueville',
  nomeCompleto: 'Alexis-Charles-Henri Clérel de Tocqueville',
  vida: '1805–1859',
  ordem: 'Tocqueville, Alexis de',
  area: 'nao-ficcao',
  nota: 'Pensador político e historiador francês, autor de A democracia na América e de O Antigo Regime e a Revolução.'
});

BIBLIOTECA.autor({
  id: 'manuel-da-nobrega',
  nome: 'Manuel da Nóbrega',
  nomeCompleto: 'Manuel da Nóbrega',
  vida: '1517–1570',
  ordem: 'Nóbrega, Manuel da',
  area: 'nao-ficcao',
  nota: 'Jesuíta português, chefe da primeira missão da Companhia de Jesus ao Brasil (1549) e primeiro provincial; fundou o colégio de São Paulo de Piratininga e escreveu as primeiras cartas e relatos sobre os índios e a colônia.'
});

BIBLIOTECA.autor({
  id: 'santa-teresa-de-jesus',
  area: 'catolicismo',
  nome: 'Santa Teresa de Jesus',
  nomeCompleto: 'Teresa de Jesus (Teresa de Cepeda y Ahumada)',
  vida: '1515–1582',
  ordem: 'Teresa de Jesus, Santa',
  nota: 'Carmelita de Ávila, reformadora do Carmelo e fundadora das carmelitas descalças, doutora da Igreja. A prosa está em tradução do castelhano, com o original ao lado; os versos, no original, com glossário.'
});

BIBLIOTECA.autor({
  id: 'santa-catarina-de-sena',
  area: 'catolicismo',
  nome: 'Santa Catarina de Sena',
  nomeCompleto: 'Catarina Benincasa',
  vida: '1347–1380',
  ordem: 'Catarina de Sena, Santa',
  nota: 'Terciária dominicana de Sena, mística e conselheira de papas, doutora da Igreja e padroeira da Itália e da Europa. Em tradução do italiano, com o original ao lado.'
});

BIBLIOTECA.autor({
  id: 'sao-joao-climaco',
  area: 'catolicismo',
  nome: 'São João Clímaco',
  nomeCompleto: 'João do Sinai, chamado Clímaco',
  vida: '~579–~649',
  ordem: 'João Clímaco, São',
  nota: 'Monge e superior do mosteiro do Sinai, autor da Escada do Paraíso. Em tradução do grego.'
});

BIBLIOTECA.autor({
  id: 'lope-de-vega',
  nome: 'Lope de Vega',
  nomeCompleto: 'Félix Lope de Vega y Carpio',
  vida: '1562–1635',
  lingua: 'es',
  nota: 'Dramaturgo e poeta do Século de Ouro espanhol, autor de centenas de comédias e de sonetos famosos.'
});

BIBLIOTECA.autor({
  id: 'luis-de-gongora',
  nome: 'Luis de Góngora',
  nomeCompleto: 'Luis de Góngora y Argote',
  vida: '1561–1627',
  lingua: 'es',
  nota: 'Poeta do Século de Ouro espanhol, mestre do estilo culto, de sintaxe e imagens elaboradas.'
});

BIBLIOTECA.autor({
  id: 'ruben-dario',
  nome: 'Rubén Darío',
  nomeCompleto: 'Félix Rubén García Sarmiento',
  vida: '1867–1916',
  lingua: 'es',
  nota: 'Poeta nicaraguense, a figura central do modernismo em língua espanhola.'
});

BIBLIOTECA.autor({
  id: 'percy-bysshe-shelley',
  nome: 'Percy Bysshe Shelley',
  nomeCompleto: 'Percy Bysshe Shelley',
  vida: '1792–1822',
  lingua: 'en',
  nota: 'Poeta romântico inglês, autor de _Ozymandias_ e _Prometeu Libertado_.'
});

BIBLIOTECA.autor({
  id: 'william-blake',
  nome: 'William Blake',
  nomeCompleto: 'William Blake',
  vida: '1757–1827',
  lingua: 'en',
  nota: 'Poeta, gravador e pintor inglês, autor das _Songs of Innocence and of Experience_.'
});

BIBLIOTECA.autor({
  id: 'joachim-du-bellay',
  nome: 'Joachim du Bellay',
  nomeCompleto: 'Joachim du Bellay',
  vida: '1522–1560',
  lingua: 'fr',
  nota: 'Poeta do Renascimento francês, da Plêiade, autor de _Les Regrets_ e da _Défense et illustration de la langue française_.'
});

BIBLIOTECA.autor({
  id: 'jose-maria-de-heredia',
  nome: 'José-Maria de Heredia',
  nomeCompleto: 'José-Maria de Heredia',
  vida: '1842–1905',
  lingua: 'fr',
  nota: 'Poeta francês de origem cubana, parnasiano, autor dos sonetos de _Les Trophées_.'
});

BIBLIOTECA.autor({
  id: 'dante-alighieri',
  nome: 'Dante Alighieri',
  nomeCompleto: 'Durante degli Alighieri',
  vida: '1265–1321',
  lingua: 'it',
  nota: 'Poeta florentino, autor da Vita nuova e da Divina Comédia.'
});

BIBLIOTECA.autor({
  id: 'francesco-petrarca',
  nome: 'Francesco Petrarca',
  nomeCompleto: 'Francesco Petrarca',
  vida: '1304–1374',
  lingua: 'it',
  nota: 'Poeta e humanista toscano, autor do Canzoniere.'
});

BIBLIOTECA.autor({
  id: 'ugo-foscolo',
  nome: 'Ugo Foscolo',
  nomeCompleto: 'Niccolò Ugo Foscolo',
  vida: '1778–1827',
  lingua: 'it',
  nota: 'Poeta e escritor italiano, nascido em Zacinto, autor dos Sonetti e de Dei Sepolcri.'
});

BIBLIOTECA.autor({
  id: 'publilio-siro',
  nome: 'Publílio Siro',
  nomeCompleto: 'Publílio Siro',
  vida: '~85–~43 a.C.',
  lingua: 'la',
  nota: 'Escravo sírio levado a Roma e liberto, autor de mimos, dos quais ficaram só as Sentenças: máximas de um verso cada, tiradas deles.'
});

BIBLIOTECA.autor({
  id: 'inscricoes',
  nome: 'Inscrições',
  nomeCompleto: 'Inscrições latinas antigas',
  coletivo: true,   // não é uma pessoa: as páginas não o dão como autor (schema.org Person)
  lingua: 'la',
  nota: 'Grafites e epitáfios romanos, riscados em paredes e gravados em túmulos, pelo número do Corpus Inscriptionum Latinarum (CIL).'
});

BIBLIOTECA.autor({
  id: 'cancoes-estudantis',
  nome: 'Canções estudantis',
  nomeCompleto: 'Canções estudantis em latim, de autor desconhecido',
  coletivo: true,   // não é uma pessoa
  lingua: 'la',
  nota: 'Canções em latim das universidades europeias, cantadas há séculos pelos estudantes.'
});

BIBLIOTECA.autor({
  id: 'carmina-burana',
  nome: 'Carmina Burana',
  nomeCompleto: 'Carmina Burana, as canções de Benediktbeuern',
  coletivo: true,   // não é uma pessoa: uma coletânea
  lingua: 'la',
  nota: 'Coletânea de poemas e canções em latim, e alguns em alemão, dos séculos XI a XIII, num manuscrito copiado por volta de 1230 e achado em 1803 no mosteiro de Benediktbeuern, na Baviera.'
});

BIBLIOTECA.autor({
  id: 'cesar',
  nome: 'César',
  nomeCompleto: 'Caio Júlio César',
  vida: '100–44 a.C.',
  lingua: 'la',
  nota: 'General e político romano, que contou as próprias campanhas nos Comentários sobre a Guerra das Gálias e sobre a Guerra Civil.'
});

BIBLIOTECA.autor({
  id: 'cicero',
  nome: 'Cícero',
  nomeCompleto: 'Marco Túlio Cícero',
  vida: '106–43 a.C.',
  lingua: 'la',
  nota: 'Orador, político e filósofo romano, o modelo da prosa latina clássica.'
});

BIBLIOTECA.autor({
  id: 'federico-garcia-lorca',
  nome: 'Federico García Lorca',
  nomeCompleto: 'Federico del Sagrado Corazón de Jesús García Lorca',
  vida: '1898–1936',
  lingua: 'es',
  nota: 'Poeta e dramaturgo espanhol da Geração de 27, autor do _Romancero gitano_ e de _Bodas de sangre_.'
});

BIBLIOTECA.autor({
  id: 'alfonsina-storni',
  nome: 'Alfonsina Storni',
  nomeCompleto: 'Alfonsina Storni',
  vida: '1892–1938',
  lingua: 'es',
  nota: 'Poeta argentina de origem suíça, autora de _La inquietud del rosal_ e de _Irremediablemente..._.'
});

BIBLIOTECA.autor({
  id: 'cesar-vallejo',
  nome: 'César Vallejo',
  nomeCompleto: 'César Abraham Vallejo Mendoza',
  vida: '1892–1938',
  lingua: 'es',
  nota: 'Poeta peruano, autor de _Los heraldos negros_, _Trilce_ e _Poemas humanos_.'
});

BIBLIOTECA.autor({
  id: 'amado-nervo',
  nome: 'Amado Nervo',
  nomeCompleto: 'Juan Crisóstomo Ruiz de Nervo',
  vida: '1870–1919',
  lingua: 'es',
  nota: 'Poeta mexicano do modernismo, autor de _Serenidad_, _Elevación_ e _La amada inmóvil_.'
});

BIBLIOTECA.autor({
  id: 'horacio-quiroga',
  nome: 'Horacio Quiroga',
  nomeCompleto: 'Horacio Silvestre Quiroga Forteza',
  vida: '1878–1937',
  lingua: 'es',
  nota: 'Contista uruguaio, radicado na Argentina e em Misiones; mestre do conto de selva e de terror.'
});

BIBLIOTECA.autor({
  id: 'jose-bonifacio',
  nome: 'José Bonifácio',
  nomeCompleto: 'José Bonifácio de Andrada e Silva',
  vida: '1763–1838',
  ordem: 'Bonifácio, José',
  area: 'nao-ficcao',
  nota: 'Naturalista e estadista paulista, ministro de D. Pedro I e principal articulador da Independência do Brasil, chamado o Patriarca da Independência. Deputado à Constituinte de 1823, foi preso e exilado quando ela foi dissolvida.'
});

BIBLIOTECA.autor({
  id: 'monteiro-lobato',
  nome: 'Monteiro Lobato',
  nomeCompleto: 'José Bento Renato Monteiro Lobato',
  vida: '1882–1948',
  ordem: 'Lobato, Monteiro',
  nota: 'Contista, editor e escritor paulista, de Taubaté; criou o Sítio do Picapau Amarelo e os seus livros para crianças.'
});

BIBLIOTECA.autor({
  id: 'tomas-de-iriarte',
  nome: 'Tomás de Iriarte',
  nomeCompleto: 'Tomás de Iriarte y Nieves Ravelo',
  vida: '1750–1791',
  lingua: 'es',
  nota: 'Escritor espanhol do século XVIII, autor das _Fábulas literarias_.'
});

BIBLIOTECA.autor({
  id: 'fray-luis-de-leon',
  nome: 'Fray Luis de León',
  nomeCompleto: 'Luis de León',
  vida: '1527–1591',
  lingua: 'es',
  nota: 'Frade agostiniano, professor em Salamanca e um dos grandes poetas do Século de Ouro espanhol.'
});

BIBLIOTECA.autor({
  id: 'miguel-de-unamuno',
  nome: 'Miguel de Unamuno',
  nomeCompleto: 'Miguel de Unamuno y Jugo',
  vida: '1864–1936',
  lingua: 'es',
  nota: 'Escritor e filósofo basco da Geração de 98, reitor da Universidade de Salamanca.'
});

BIBLIOTECA.autor({
  id: 'vicente-huidobro',
  nome: 'Vicente Huidobro',
  nomeCompleto: 'Vicente García-Huidobro Fernández',
  vida: '1893–1948',
  lingua: 'es',
  nota: 'Poeta chileno de vanguarda, criador do criacionismo.'
});

BIBLIOTECA.autor({
  id: 'miguel-hernandez',
  nome: 'Miguel Hernández',
  nomeCompleto: 'Miguel Hernández Gilabert',
  vida: '1910–1942',
  lingua: 'es',
  nota: 'Poeta espanhol de Orihuela, pastor na juventude; morreu na prisão depois da guerra civil.'
});
