# Notas do tradutor: _Mit brennender Sorge_ (Pio XI, 14/3/1937)

Tradução nova, do alemão do vatican.va, conferido palavra a palavra com as AAS 29 (1937), n. 5,
pp. 145-167 (PDF `AAS-29-1937-ocr.pdf`; a página citada é a da edição impressa). O alemão é a língua
oficial da encíclica (nas AAS vem depois a versão italiana, pp. 168-188, que não se usou). 111 blocos
nos dois arquivos: 6 de cabeçalho, 53 parágrafos, 11 títulos de seção, 40 notas, data e assinatura.

Para o `obras.py` (não mexi nele): o original é alemão, como na _Tra le sollecitudini_ é italiano,
`'traducao': {'lingua': 'alemão', 'codigo': 'de', 'titulo': 'Mit brennender Sorge'}`; subtítulo
«Sobre a situação da Igreja Católica no Reich alemão»; fonte do texto, a página alemã do vatican.va;
texto oficial, AAS 29 (1937), pp. 145-167. O botão do original ao lado seria «Alemão».

## 1. O texto de base e a numeração

- **O texto do vatican.va não é a transcrição das AAS**: é outra edição, com os parágrafos numerados
  (1 a 53), as referências em notas no fim (as AAS as dão entre parênteses, no próprio texto), os
  títulos de seção sem parênteses e com «ß» (as AAS, compostas em Roma, escrevem «ss»: «dass»,
  «muss»). Ficou a base, como manda o § 1 das convenções, com a ortografia alemã de 1937 que ele tem
  («daß», «muß», «Mißtrauen»).
- **Numeração `{§ n}`**: a do próprio texto alemão do vatican.va (1 a 53), uma marca no começo de
  cada parágrafo, e não a da versão inglesa (1 a 43, que junta vários parágrafos alemães num só). As
  AAS não numeram. Ver a dúvida 1 no relatório.
- Títulos de seção: os 11 do original (nas AAS, entre parênteses, centrados), com «## ». Nas AAS há
  ainda um «* * *» antes do primeiro título («Reiner Gottesglaube»); o vatican.va não o tem, e não
  entrou.
- Cabeçalho: o do vatican.va («PIUS XI. / ENZYKLIKA / MIT BRENNENDER SORGE / destinatários e tema /
  VOM 14. MÄRZ 1937 / Ehrwürdige Brüder! Gruß und Apostolischen Segen!»). O das AAS é outro
  («RUNDSCHREIBEN AN DIE EHRWÜRDIGEN BRÜDER…», «PAPST PIUS XI»), sem a data.

## 2. Correções do texto de base (vatican.va → AAS)

Feitas no original e seguidas na tradução; todas conferidas nas AAS. As duas primeiras mudam o sentido.

- p. 159 (§ 35): **falta no vatican.va uma frase inteira**. O site lê «…„Recht ist, was dem Volke
  nützt“, gemessen werden, wenn man unterstellt, daß sittlich Unerlaubtes nie…», o que faz de uma
  concessão a condição da medida. As AAS: «…gemessen werden. **Zwar kann dem Satz ein rechter Sinn
  gegeben werden,** wenn man unterstellt…». Reposta (com «ß»/«ss» do site), traduzida «É verdade que
  se pode dar a esta frase um sentido correto, se se supõe…».
- p. 148 (§ 9): «wer das Wort **Gottes** rednerisch gebraucht» → «das Wort **Gott**» (quem usa
  retoricamente a palavra «Deus», e não «a palavra de Deus»).
- p. 148 (§ 10): «WeltalI gleich setzt» → «Weltall gleichsetzt».
- p. 153 (§ 22): «zur Kirche Christi zu zähle» → «zu zählen».
- p. 158 (§ 34): «ungenützt lassen oder ihnen den Weg … gar bewußt **zu** versperren» → «bewußt
  versperren» (os dois infinitivos são sujeito de «ist»; as AAS não têm «zu»).
- p. 165 (§ 49): «das Echo finden werden, **daß** der liebenden Sorge … entspricht» → «**das**».
- § 21: «[17],aus» → «[17], aus» (espaço).
- Nota 1: «3 _Joh_ 4,4» → «3 _Joh_ 4» (a 3ª carta de João tem um só capítulo; AAS p. 146: «3 Joh. 4»).
- Notas 11, 12, 14, 15, 16, 19, 27, 28, 36: espaços fora do lugar no itálico do site («1 _ Joh_»,
  «_Ps _2,4», «1 _ Tim _3,15») arrumados; nota 25, «Hebr» sem itálico → «_Hebr_», como as outras.

O extrator corrigido (`<solto>`) foi rodado de novo na página: os blocos soltos são só menu e título
da página, e nenhum falta no corpo, o que confere com a comparação palavra a palavra com as AAS.

**Variantes não corrigidas** (o site tem outra lição, mas não erro evidente; a tradução segue o site).
Ficam aqui para quem quiser conferir com o texto oficial: § 2 «Episkopates» (AAS «Episkopats»);
§ 8 «so wenden Wir Uns an Euch» (AAS «… Uns **heute** an Euch»), «liebevoll Besuch» (AAS
«liebevollen»); § 11 «von einem Ende der Welt zum anderen» (AAS «bis zum andern»); § 13 «Einer» (AAS
«einer»); § 14 «seinsgemäß» (AAS «seinsmässig»); § 15 «in die Grenze» (AAS «Grenzen»); § 16
«beachtet und befolgt» (AAS «geachtet»); § 17 «angrifflüsternes» (AAS «angriffslüsternes»); § 19
«Verheißungen» (AAS «Verheissung»), «ihre Augen» (AAS «ihr Auge»), «in dem Neuen Bunde» (AAS «im»); § 22 «den Balken»
(AAS «dem»), «in deren Händen» (AAS «Hände»), «Vorstellung» (AAS «Vorstellungen»); § 35 «Grundlagen
des Rechtslebens» (AAS «Grundlegung»); § 41 «allein» em outro lugar; § 43 «ihre unsterbliche Seele»
(AAS «ihrer unsterblichen Seele»), «Siegeskranz» (AAS «Siegerkranz»), «begleiten» (AAS
«begleiteten»); § 44 «haßverzehrten» (AAS «hassverzerrten»: deformado, e não consumido, pelo ódio),
«Die apostolische Liebe» (AAS «Diese»), «Sünde an der Wohlfahrt» (AAS «an der wahren Wohlfahrt»);
§ 45 «liebgewordener» (AAS «liebgewonnener»), «bemüht waren» (AAS «war»); § 48 «Kinderseele» (AAS «Kindesseele»),
«vergeßt es nicht» (AAS «vergesst eines
nicht»); § 51 «Verinnerlichung durch Buße» (AAS «und Buße»), «das sind Wir gewiß» (AAS «des»).
Diferenças só de grafia (Ä/Ae, maiúscula do pronome, hífen, «Knien/Knieen») não se listam.

## 3. Termos (para a tabela do § 3)

| original | tradução |
|---|---|
| Ehrwürdige Brüder | Veneráveis Irmãos |
| Gruß und Apostolischen Segen | Saúde e bênção apostólica |
| Wir, Uns, Unser (o papa; também onde o site põe minúscula: «uns», «unsere Schuld», «senden wir») | Nós, Nos, Nosso |
| Ihr, Euch, Euer (aos bispos, com maiúscula de carta) | vós, vosso, com minúscula, como para os fiéis |
| Er, Seine (Deus, Cristo) | ele, seu, com minúscula |
| Enzyklika; Schreiben, Sendschreiben | Encíclica; carta |
| Oberhirten (no cabeçalho) | Ordinários («aos demais Ordinários») |
| Episkopat (hochwürdigster) | episcopado (reverendíssimo) |
| Reich; Deutsches Reich; Reichsregierung | Reich; Reich alemão; governo do Reich (sem itálico: nome próprio corrente em português) |
| Reich Gottes, Gottesreich | Reino de Deus |
| Konkordat, Vereinbarung, Abkommen, Vertrag | Concordata (a de 1933, com maiúscula); acordo; acordo; tratado |
| Vertragstreue, Vereinbarungstreue | fidelidade ao tratado; fidelidade ao acordo |
| Volk; Volksgemeinschaft; Volkserziehung | povo; comunidade do povo (no § 21, plural: comunidades dos povos); educação do povo |
| Rasse; Blut und Rasse; Mythus von Blut und Rasse | raça; o sangue e a raça; mito do sangue e da raça |
| Gottesglaube; gottgläubig, die Gottgläubigen | fé em Deus; crente em Deus, os crentes em Deus |
| Christusglaube; Kirchenglaube | fé em Cristo; fé na Igreja |
| gläubig (o cristão), Gläubige | crente; fiéis |
| Neuheidentum | neopaganismo |
| Nationalkirche; Weltkirche | Igreja nacional; Igreja universal |
| Kirchenaustritt | saída da Igreja |
| Bekenntnisschule | escola confessional |
| Staatsjugend; Pflichtorganisation | juventude do Estado; organização obrigatória |
| Bekenner | confessores |
| Heiland; Erlöser | Salvador; Redentor |
| Weltanschauung | visão do mundo |
| Ertüchtigung (sittliche, körperliche, des Leibes) | fortalecimento (moral, físico, do corpo) |
| heldisch, Heldentum | heroico, heroísmo |
| Naturrecht; positives Recht | direito natural; direito positivo |
| Katholische Aktion; Laienapostolat | Ação Católica; apostolado dos leigos |
| Ordensleute; Orden; Ordensgenossenschaften | religiosos; ordens religiosas; congregações religiosas |
| Gegeben im Vatikan, am Passionssonntag | Dado no Vaticano, no Domingo da Paixão |
| PIUS PP. XI. | PIO PP. XI. |

Escolhas que pesam:

- **gottgläubig**: era o rótulo oficial do regime para quem saía das Igrejas mas se dizia «crente em
  Deus». O documento o desmonta nos §§ 9-12 («Não é crente em Deus quem…»). «Crente em Deus», sempre
  igual, guarda a palavra e a ironia; e no § 28 «gläubig» entre aspas («crente») retoma o jogo.
- **Volksgemeinschaft**: termo da propaganda; «comunidade do povo», literal, em vez de «comunidade
  nacional», para que o leitor reconheça a palavra quando o papa a devolve (§ 43: «verdadeira
  comunidade do povo»).
- **Reich** fica Reich (o título dado pelo pedido); «Reiche Gottes», no § 1, é «Reino de Deus».
- **Totalität** (§ 14): «totalidade», de propósito (o eco do Estado total).
- «Recht ist, was dem Volke nützt» (§ 35), lema jurídico do regime: «Direito é o que é útil ao povo».
- «Mutterkirche» (§ 4): «Igreja Mãe».

## 4. Passagens e soluções

- Título e subtítulo ficam em alemão no cabeçalho («_MIT BRENNENDER SORGE_», como «_DIVINI
  REDEMPTORIS_»); o incipit, na tradução, é «Com ardente preocupação».
- § 2: «Apostel der Liebe» (São João): «Apóstolo do amor».
- § 5: «inimicus homo» fica em latim, em itálico e entre aspas, como o original o cita; «Oberhaupt»
  (da Igreja): «Chefe»; «Anschauungsunterricht»: «lição prática»; «Schildhalter»: «escudeiros».
- § 6: «Gewährenlassen oder gar … Begünstigung»: «tolerância … ou até o favor que se lhes concedesse».
- § 7: «katholischen Erziehungsberechtigten»: «católicos a quem cabe o direito de educar»;
  «verbrieftes Recht»: «direito garantido por escrito».
- § 13: «dreipersönlich»: «tripessoal».
- § 14: «Menschensatzung / Gottessatzung»: «ordenação humana / ordenação divina».
- § 19: «Heilsführung»: «condução salvadora»; «Meintat»: «crime».
- § 20: «Wahnprophet»: «profeta insensato» («Wahnversuch», § 15: «tentativa insensata»).
- § 22: «zur Kirche Christi zu zählen»: «figurar na Igreja de Cristo»; «über den Splitter … den
  Balken übersehen»: «por causa do cisco no olho do irmão não veem a trave no próprio olho».
- § 24: «mir soll die Zunge am Gaumen kleben»: «que a minha língua se pegue ao paladar» (evitei
  «pegue-se-me»).
- § 31: «In seinem Kusse sterben wir»: «Beijando-a morremos».
- § 34: «das Können und Vollbringen»: «o poder e o realizar».
- § 36: «unverlierbares Recht»: «direito imprescritível» («inalienável» ficou para «unveräußerlich»,
  §§ 30 e 42).
- § 42: «der sei ausgeschlossen» (o anátema de Gl 1,9 na tradução alemã): «seja excluído».
- § 44: «Nachkriegszeit»: «desde o fim da guerra»; o período final («folgt … der Dank») virou passiva
  («são acompanhados … pela gratidão»).
- § 48: «Ersatzglauben»: «fé substituta»; «von Unberufenen»: «por quem não tem autoridade para isso».
- § 51: «Te Deum» em itálico na tradução (o original não o destaca); «Dulder»: «sofredor paciente».
- § 53: «erteilen … den Apostolischen Segen»: «concedemos … a Bênção Apostólica».
- Citações bíblicas traduzidas do alemão do documento (Sl na numeração da Vulgata, como ele: 13,1;
  42,4); nas notas, as abreviaturas portuguesas (3Jo, 2Pd, Sb, Is, Hb, Tt, At, Gl, Cl…), «Vgl.» →
  «Cf.», «Cicero de officiis» → «Cícero, _De officiis_».

## Reconferência com o fac-símile (05/12/2026)
- Fac-símile: Internet Archive `sim_acta-apostolicae-sedis_1937-04-10_29_5` (AAS 29, n. 5, p. 145-167 = imagens n4-n26; texto alemão, que é o oficial). `_djvu.txt` comparado palavra a palavra (esqueleto de consoantes, para ignorar o ruído de ä/ö/ü do OCR) e as divergências possivelmente nossas decididas na imagem (pp. 151, 164 e 165 vistas).
- As correções antigas (§§ 35, 9, 10, 22, 34, 49 e nota 1) coincidem com o impresso; nenhuma desfeita.
- Variantes do site que o impresso mostra de outro modo e que eram só «variantes não corrigidas», agora corrigidas por serem erro do site:
  - § 19: «Fehde» → «Fehle» (impresso, p. 151; tradução: «sobre toda contenda e todo pecado» → «sobre toda falta e todo pecado»; o sentido muda);
  - § 48: «geliebte katholische Christen» → «geliebte katholische Eltern» (p. 165; tradução: «amados cristãos católicos» → «amados pais católicos»; o sentido muda);
  - § 47: «Abkommen der Kirche ihnen» → «Abkommen der Kirche und ihnen» (p. 164; tradução: «um acordo solene da Igreja lhes tinha garantido» → «um acordo solene entre a Igreja e eles tinha garantido»).
- As outras variantes da lista acima ficam como estão (o site traz outra lição, também possível; decisão à parte).

## Segunda passada: palavras do impresso (05/12/2026)
Todas as variantes «site × impresso» da lista do § 2 («Variantes não corrigidas») e as que a comparação palavra a palavra com o `_djvu.txt` do AAS acrescentou foram conferidas na imagem (pp. 145, 148-151, 153-154, 156-158, 161-166 de `sim_acta-apostolicae-sedis_1937-04-10_29_5`). Regra: palavra → vale o impresso; grafia (ß/ss, Rechtschreibung) fica a do site. Adotadas 36 no original; mudaram a tradução 10.
- § 8: «liebevoll Besuch» → «liebevollen» (p. 148); «so wenden Wir Uns an Euch» → «Uns **heute** an Euch» (tradução: «assim Nós Nos dirigimos» → «assim hoje Nós Nos dirigimos»).
- § 11: «zum anderen» → «bis zum andern» (tradução igual: «de uma extremidade do mundo à outra»).
- § 14: «seinsgemäß» → «seinsmäßig» (p. 149; tradução igual).
- § 15: «in die Grenze» → «Grenzen» (tradução já em plural: «nos limites»).
- § 16: «beachtet» → «geachtet» (tradução: «observados e cumpridos» → «respeitados e cumpridos»).
- § 17: «angrifflüsternes» → «angriffslüsternes» (p. 150; erro de grafia do site, sem efeito).
- § 19: «die Verheißungen» → «die Verheißung» (tradução: «das promessas de Deus» → «da promessa de Deus»); «ihre Augen» → «ihr Auge»; «in dem Neuen Bunde» → «im» (p. 151; tradução igual).
- § 22: «über den Splitter» → «über dem Splitter»; «in deren Händen» → «in deren Hände» (p. 153; tradução igual).
- § 22: «alle Vorstellung» → «alle Vorstellungen» (p. 154; tradução igual: «toda imaginação»).
- § 28: «Glauben ist das sichere» → «Glaube ist»; «gegen das andere auszuspielen» → «ausspielen» (p. 156; tradução igual).
- § 29: «Grundwahrheiten des christlichen Glaubens» → «Grundwahrheiten christlichen Glaubens» (p. 157).
- § 32: «im Geiste des Evangeliums» → «im Geist»; «jüngste Gegenwart herein» → «hinein»; § 42: «bis in die Gegenwart herein» → «hinein» (pp. 157, 161); § 33: «uns der Vater erwiesen hat» → «der Vater uns erwiesen hat» (tradução igual).
- § 34: «die Sittenlehre und sittliche Ordnung» → «und die sittliche Ordnung» (p. 158, texto corrido; o título da seção não muda).
- § 35 (p. 159): «Grundlagen» → «Grundlegung».
- § 41: «Trost findet allein» → «Trost allein findet» (p. 161).
- § 43: «ihre unsterbliche Seele» → «ihrer unsterblichen Seele»; «begleiten» → «begleiteten» (tradução: «acompanham» → «acompanharam»); «Siegeskranz» → «Siegerkranz» (tradução: «coroa da vitória» → «coroa do vencedor») (p. 162).
- §§ 44-45: «haßverzehrten» → «haßverzerrten» (tradução: «consumido pelo ódio» → «deformado pelo ódio»); «Die apostolische Liebe» → «Diese» (tradução: «O amor apostólico» → «Este amor apostólico»); «Sünde an der Wohlfahrt» → «an der wahren Wohlfahrt» (tradução: «contra o bem do vosso povo» → «contra o verdadeiro bem»); «liebgewordener» → «liebgewonnener»; «bemüht waren» → «bemüht war» (concorda com «Ueberzahl»); «denen zweifellos» → «dem» (pp. 163-164; tradução igual nesses três).
- § 48: «an ihre Statt» → «an ihrer Statt»; «Kinderseele» → «Kindesseele»; «vergeßt es nicht» → «vergeßt eines nicht» (tradução: «não vos esqueçais: do vínculo» → «não vos esqueçais de uma coisa: do vínculo») (pp. 164-165).
- § 51: «durch Buße» → «und Buße» (tradução: «interiorização pela penitência» → «interiorização e a penitência»); «das sind Wir gewiß» → «des» (tradução já «disto estamos certos»); «aus dem Herzen» → «aus den Herzen» (tradução: «do coração» → «dos corações») (p. 166).
- **Mantidas**, por serem grafia ou variação do próprio impresso: «Episkopates» (§ 2; o impresso traz «Episkopats» na p. 145 e «Episkopates» na p. 148, § 8), «Einer/einer» (§ 13), «Rechtes/Rechts» (§ 8), «zurzeit/zur Zeit», «an Stelle/anstelle», «Knien/Knieen», «in demselben/dem selben».
- **Erro do próprio impresso, não seguido**: p. 156, «wachsames **Ange**» (§ 31 aprox., o nosso texto tem «Auge») segue «Auge»; p. 164, «Abkommen» borrado, lido «Abkommen».
