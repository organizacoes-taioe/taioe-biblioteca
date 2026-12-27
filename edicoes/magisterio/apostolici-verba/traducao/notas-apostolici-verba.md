# Notas do tradutor: *Apostolici verba* e *Aliquantis diebus* (São Celestino I, cartas de 431 e de 430)

## Fonte
- O site da Santa Sé não tem os textos. Base: Migne, *Patrologia Latina* 50 (Paris, 1846), carta 21
  (*Apostolici verba*, aos bispos da Gália), col. 528-530, e carta 13 (*Aliquantis diebus*, a Nestório), col.
  469-485. Lido nas imagens do exemplar `patrologiae_cursus_completus_lat_vol_050` (todas as páginas,
  fac-símile Google: col. 469-486 e 527-530 de Migne) e conferido palavra a palavra, por script, com o OCR do
  segundo exemplar (`patrologiaecursu50hammuoft`); sobraram só erros de OCR.
- Conferência: Mansi, *Sacrorum conciliorum collectio* IV (`sacrorumconcilio0004phil`), col. 455-456 (carta 21)
  e 1026-1035 (carta 13), e o latim da versão antiga da carta 13 nos atos de Éfeso, que traz
  «catholica fides quietem habuit».
- Ordem: a do título (*Apostolici verba* primeiro, depois *Aliquantis diebus*, que é de 430). Documentos inteiros:
  a carta 21 é só a carta (Migne, cap. I e II, §§ 1-3); o *Indiculus* («Praeteritorum sedis apostolicae»), que a
  tradição ligou a ela, é obra à parte, já no site (`indiculus`). Ficaram de fora os sumários de Migne, as notas dos
  editores e o grego em coluna paralela da carta 13 (versão antiga).
- Numeração: os parágrafos de Migne (1 a 3 na carta 21; 1 a 11 na carta 13). Para a numeração correr sem buraco
  no documento todo (o `conferir.py` exige), a carta 13 leva 4 a 14 (soma 3 ao número de Migne).
- Blocos: 21 (3 títulos `##`, 2 títulos de carta, 2 saudações, 3 + 11 parágrafos e o fecho da carta 13). Original ~2.700 palavras;
  tradução ~3.600.
- Partida: o *Magistério temático* (eixo 4, §14 final da *Aliquantis diebus*; eixo 5, §3 da *Apostolici verba*)
  já tinha traduzido esses trechos; conferidos com o latim e retomados quase à letra (mudei: «dilectio» por «dileção»,
  «tantae scientiae… ante» como «já antes», a data em «terceiro dia», ver abaixo).

## Correções no original
- Carta 13, § 5: Migne imprime «Act. XX, 29» para «quos ille suo sanguine… quaesivit»; é At 20,28 (o próprio Migne,
  numa nota, remete a «Act. XX, 28»). Corrigido no original e na tradução.
- Nada mais: a leitura digital tinha só erros de máquina, e Migne não tem erro evidente no texto das duas cartas.
- «Sisinnius» (§ 1) e «Sisinius» (§ 8) na carta 13, o mesmo bispo (Sisínio, Constantinopla 426-427): ficaram como
  no impresso; a tradução diz «Sisínio» nos dois.
- «Filluccio» (Migne), «Sillucio»/«Fillucio» (outras edições): ficou Migne («Filúcio»).

## Onde Migne e Mansi divergem (seguimos Migne)
- Carta 13: a data, «III idus Augusti» (Migne; 11 de agosto) e «IV Iduum Augustarum» (Mansi; 10 de agosto); o
  *Magistério temático* usa «quarto dia». Seguimos o impresso de base; a nota de Migne diz «Augusti 11 anno 430»
  e registra que os manuscritos têm IV idus.
- Carta 13, § 1: «catholicam fidem quies habuit» (Migne, de acordo com o grego); Mansi, nos atos, «catholica fides
  quietem habuit». Mesmo sentido.
- Carta 21, § 2: Mansi traz «ut vitentur» e, no fecho, «Dominus incolumes vos custodiat» (Migne: «vitentur» e
  «Deus vos incolumes custodiat»).

## Passagens difíceis e termos
- Carta 13, § 3: «qui integrum certe restituit quod accepit» (todas as edições latinas): lido como concessiva,
  «ainda que restitua íntegro o que recebeu» (se até quem devolve íntegro, depois de esconder, tem pena, quanto mais
  quem nem devolveu). Migne nota que o grego diz outra coisa («τὸν μὴ ὁλόκληρον», o que não restitui por inteiro).
  Vai como decisão.
- Carta 13, § 9: «Nos contra fas etiam sacerdotes volumus esse correctos»: literal, «contra o que é lícito»;
  o grego e uma nota de Migne dão «com mais paciência do que convém». Decisão.
- Carta 13, § 7: «Paulus persecutorem praedicatore mutavit»: «mudou o perseguidor em pregador»; o grego e Migne
  (nota) esclarecem o sentido, que a tradução segue.
- *conventio*/*conventus* («conventum», «conventionis die») = intimação, interpelação (a advertência de dez dias);
  «interpelado» em § 5, «intimação» em § 9 e § 11.
- *consacerdos* = «co-sacerdote»; *coepiscopus* = «coepíscopo»; *dilectio* (amor) = «dileção».
- Carta 13, § 5: «quos ille suo sanguine… quaesivit» (At 20,28): Migne imprime *quaesivit*, e uma nota dele diz que
  o grego pede *acquisivit*; traduzido «adquiriu».
- Carta 21, § 3: «Unde resistatur talibus…?» (com interrogação em Migne): lido como exortação, como no *Magistério
  temático*: «Por isso, resista-se…».
- Salmo 138,22 = Sl 138,22 (Vulgata, 138); «1 Reg.» = 1Sm.
