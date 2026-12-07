# Notas do tradutor: Dionísio de Roma, carta a Dionísio de Alexandria (c. 262)

## O que entra
- O fragmento que Atanásio cita em *Sobre os decretos do sínodo de Niceia*, 26, do ponto em que Dionísio passa a falar «contra os que dividem a monarquia» até o fim da citação. É tudo o que se conserva da carta (DH 112-115). Ficam de fora a introdução de Atanásio e o resto da carta, perdido. Cerca de 800 palavras no grego e 920 na tradução.
- 7 blocos: a linha do título (acrescentada, como no *Famuli vestrae pietatis*: a carta não conserva saudação) e seis parágrafos. Sem notas e sem `{§ n}` (nenhuma numeração própria). Os parágrafos são nossos (os manuais dividem em três, com os números (1), (2), (3), que não entram).

## Texto de base e conferência
- O grego é o de Denzinger, *Enchiridion symbolorum*, n. 48, lido na transcrição digital do impresso (leitura por máquina) e passado a limpo; a leitura por máquina confunde γ com τ etc., e todas as leituras foram refeitas pelo sentido e pela versão latina que o mesmo livro traz. Conferido com o grego dos Beneditinos de São Mauro (Atanásio, *Opera omnia*, Pádua, 1777, t. I, em archive.org `gri_33125011205750`), cujo OCR grego é quase ilegível: serviu para as passagens em que o OCR se pôde ler (a abertura e a conclusão, e a mesma lição «ποιήσει κωλύειν»).
- Não consegui o fac-símile de Migne (PG 25, col. 461-465), nem do volume de Opitz (não é domínio público): o texto de base não é, portanto, uma edição crítica conferida página a página. Está em dúvida para o revisor.
- Ortografia: acentuação e pontuação modernas; «πλάσιν» e as demais formas como no impresso.

## Correções ao texto lido (erros do impresso e do OCR, nenhuma muda o sentido)
- γραφαί, γεγονέναι, γέννησιν, γεγεννῆσθαι, λέγουσι, διαλεγοίμην, γαστρός: restituídos (o OCR dá τ por γ, ou «ταστρός»).
- «Αἷς» (dativo, «às quais», os absurdos) em lugar do «Alc» do OCR.
- «ἦν ὅτε οὐκ ἦν ταῦτα·»: pontuação refeita.

## Termos e passagens
| original | tradução |
|---|---|
| μοναρχία | monarquia |
| ὑπόστασις | hipóstase |
| μονάς | mônada |
| τριάς | Trindade |
| ποίημα, ποίησις | coisa feita, feitura |
| γέννησις, γεγεννῆσθαι | geração, ser gerado |
| ἔκτισεν (Pr 8,22 LXX) | criou (entre aspas, como palavra em discussão) |
| χειροποίητον | obra de mãos |
| κύριος (do Filho) | Senhor |

- «Οὔτε ποιήσει κωλύειν τὸ ἀξίωμα»: a lição impressa, «κωλύειν», é «impedir»; a versão latina de Denzinger traz «diminuenda» e o sentido pede «reduzir, tolher» (κολούειν). Traduzido «tolher», que serve às duas (decisão no `revisao-dionisio-262.json`).
- Pr 8,22 e 25, Dt 32,6 e Sl 109,3 («do seio antes da estrela da manhã»; Sl 110,3 na numeração hebraica) estão na forma da Septuaginta, que é a de Dionísio; por isso «criou» e «me gera», e não o «possuiu» do hebraico. Sl 109,3 e Cl 1,15, Jo 10,30 e 14,10 vão entre aspas, como citações.
- Tradução única: partiu-se do *Magistério temático* (eixo 2, a carta inteira), conferido frase a frase com o grego. Mudanças: «Seria natural que eu falasse» → «Com razão falaria eu em seguida» (ἑξῆς … ἂν εἰκότως λέγοιμι); «ouvi dizer» → «soube» (πέπυσμαι); «diminuir» → «tolher»; as palavras em discussão (criou, pôs à frente, fez) entre aspas e não em itálico.

## Conferência do grego na imagem (07/12/2026)
- O Denzinger (9.ª ed., 1900, p. 430-431; `enchiridionsymbo00denz_0`, imagem vista) imprime **só o latim**: o grego do arquivo não vem dele, ao contrário do que as notas acima dizem. Estas passam a valer assim: o grego foi lido da imagem da edição dos Beneditinos (Atanásio, *Opera omnia*, Pádua, 1777, t. I, p. 182-183, `gri_33125011205750`, folhas 407-408), coluna grega, palavra por palavra; o Denzinger ficou só como versão latina de apoio.
- Resultado: o texto confere com os Beneditinos em tudo, salvo duas correções: «ὃν» → «ὄν» («παίδευμα ὂν διαβολικόν», particípio de εἰμί, não relativo) e «γεγεννημένος» → «γεννηθείς» em «ὁ ἐκ γαστρὸς πρὸ ἑωσφόρου γεννηθείς» (Sl 109,3; é a lição dos Beneditinos; o sentido da tradução, «gerado», não muda).
- Continua sem conferência o texto de Opitz e o de Migne (imagem não vista): se divergirem dos Beneditinos, a lição de Opitz é a crítica.
- Aviso ao integrador: `BASE` e a nota «Texto de base» em `obras.py` dizem que o grego é o de Denzinger; deveria dizer Beneditinos de São Mauro (1777, p. 182-183) conferido na imagem.
