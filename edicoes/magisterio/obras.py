"""Grava o obra.py de cada documento do Magistério (os dados que ferramentas/traducoes.py lê).

    python3 edicoes/magisterio/obras.py [documento ...]

Os dados de cada documento ficam em DOCS, abaixo; as correções feitas no texto de base, em
CORRECOES (resumo do que está nas notas do tradutor, traducao/notas-<documento>.md). Publicar:
python3 ferramentas/traducoes.py magisterio/<documento>.
"""
import os
import pprint
import sys

RAIZ = os.path.dirname(os.path.abspath(__file__))

# id: (título, subtítulo, tipo, papa, data por extenso, ano, língua, código, citação, url do texto, url do PDF)
DOCS = {
    'divini-redemptoris': ('Divini Redemptoris', 'Sobre o comunismo ateu', 'Carta encíclica', 'Pio XI',
        '19 de março de 1937', 1937, 'latim', 'la', 'AAS 29 (1937), p. 65-106',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19370319_divini-redemptoris.html',
        'https://www.vatican.va/archive/aas/documents/AAS-29-1937-ocr.pdf'),
    'mit-brennender-sorge': ('Mit brennender Sorge', 'Sobre a situação da Igreja Católica no Reich alemão', 'Carta encíclica', 'Pio XI',
        '14 de março de 1937', 1937, 'alemão', 'de', 'AAS 29 (1937), p. 145-167',
        'https://www.vatican.va/content/pius-xi/de/encyclicals/documents/hf_p-xi_enc_14031937_mit-brennender-sorge.html',
        'https://www.vatican.va/archive/aas/documents/AAS-29-1937-ocr.pdf'),
    'ad-catholici-sacerdotii': ('Ad Catholici Sacerdotii', 'Sobre o sacerdócio católico', 'Carta encíclica', 'Pio XI',
        '20 de dezembro de 1935', 1935, 'latim', 'la', 'AAS 28 (1936), p. 5-53',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19351220_ad-catholici-sacerdotii.html',
        'https://www.vatican.va/archive/aas/documents/AAS-28-1936-ocr.pdf'),
    'non-abbiamo-bisogno': ('Non Abbiamo Bisogno', 'Sobre a Ação Católica Italiana', 'Carta encíclica', 'Pio XI',
        '29 de junho de 1931', 1931, 'italiano', 'it', 'AAS 23 (1931), p. 285-312',
        'https://www.vatican.va/content/pius-xi/it/encyclicals/documents/hf_p-xi_enc_19310629_non-abbiamo-bisogno.html',
        'https://www.vatican.va/archive/aas/documents/AAS-23-1931-ocr.pdf'),
    'quadragesimo-anno': ('Quadragesimo Anno', 'Sobre a restauração da ordem social', 'Carta encíclica', 'Pio XI',
        '15 de maio de 1931', 1931, 'latim', 'la', 'AAS 23 (1931), p. 177-228',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19310515_quadragesimo-anno.html',
        'https://www.vatican.va/archive/aas/documents/AAS-23-1931-ocr.pdf'),
    'casti-connubii': ('Casti Connubii', 'Sobre o matrimônio cristão', 'Carta encíclica', 'Pio XI',
        '31 de dezembro de 1930', 1930, 'latim', 'la', 'AAS 22 (1930), p. 539-592',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19301231_casti-connubii.html',
        'https://www.vatican.va/archive/aas/documents/AAS-22-1930-ocr.pdf'),
    'divini-illius-magistri': ('Divini Illius Magistri', 'Sobre a educação cristã da juventude', 'Carta encíclica', 'Pio XI',
        '31 de dezembro de 1929', 1929, 'latim', 'la', 'AAS 22 (1930), p. 49-86',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_31121929_divini-illius-magistri.html',
        'https://www.vatican.va/archive/aas/documents/AAS-22-1930-ocr.pdf'),
    'miserentissimus-redemptor': ('Miserentissimus Redemptor', 'Sobre a expiação devida ao Sacratíssimo Coração de Jesus', 'Carta encíclica', 'Pio XI',
        '8 de maio de 1928', 1928, 'latim', 'la', 'AAS 20 (1928), p. 165-179',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19280508_miserentissimus-redemptor.html',
        'https://www.vatican.va/archive/aas/documents/AAS-20-1928-ocr.pdf'),
    'mortalium-animos': ('Mortalium Animos', 'Sobre a promoção da verdadeira unidade religiosa', 'Carta encíclica', 'Pio XI',
        '6 de janeiro de 1928', 1928, 'latim', 'la', 'AAS 20 (1928), p. 5 e seguintes',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19280106_mortalium-animos.html',
        'https://www.vatican.va/archive/aas/documents/AAS-20-1928-ocr.pdf'),
    # o site da Santa Sé só tem o texto em inglês: a base é o PDF das AAS (url do texto: None), como no Lamentabili
    'rerum-ecclesiae': ('Rerum Ecclesiae', 'Sobre as missões católicas', 'Carta encíclica', 'Pio XI',
        '28 de fevereiro de 1926', 1926, 'latim', 'la', 'AAS 18 (1926), p. 65-83', None,
        'https://www.vatican.va/archive/aas/documents/AAS-18-1926-ocr.pdf'),
    'quas-primas': ('Quas Primas', 'Sobre a festa de Cristo Rei', 'Carta encíclica', 'Pio XI',
        '11 de dezembro de 1925', 1925, 'latim', 'la', 'AAS 17 (1925), p. 593-610',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_11121925_quas-primas.html',
        'https://www.vatican.va/archive/aas/documents/AAS-17-1925-ocr.pdf'),
    'ubi-arcano': ('Ubi Arcano Dei Consilio', 'Sobre a paz de Cristo no reino de Cristo', 'Carta encíclica', 'Pio XI',
        '23 de dezembro de 1922', 1922, 'latim', 'la', 'AAS 14 (1922), p. 673-700',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19221223_ubi-arcano-dei-consilio.html',
        'https://www.vatican.va/archive/aas/documents/AAS-14-1922-ocr.pdf'),
    'studiorum-ducem': ('Studiorum Ducem', 'Sobre Santo Tomás de Aquino', 'Carta encíclica', 'Pio XI',
        '29 de junho de 1923', 1923, 'latim', 'la', 'AAS 15 (1923), p. 309-326',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19230629_studiorum-ducem.html',
        'https://www.vatican.va/archive/aas/documents/AAS-15-1923-ocr.pdf'),
    'pacem-dei-munus': ('Pacem, Dei Munus Pulcherrimum', 'Sobre o restabelecimento cristão da paz', 'Carta encíclica', 'Bento XV',
        '23 de maio de 1920', 1920, 'latim', 'la', 'AAS 12 (1920), p. 209-218',
        'https://www.vatican.va/content/benedict-xv/la/encyclicals/documents/hf_ben-xv_enc_23051920_pacem-dei-munus-pulcherrimum.html',
        'https://www.vatican.va/archive/aas/documents/AAS-12-1920-ocr.pdf'),
    'humani-generis-redemptionem': ('Humani Generis Redemptionem', 'Sobre a pregação da palavra divina', 'Carta encíclica', 'Bento XV',
        '15 de junho de 1917', 1917, 'latim', 'la', 'AAS 9 (1917), p. 305-317',
        'https://www.vatican.va/content/benedict-xv/la/encyclicals/documents/hf_ben-xv_enc_15061917_humani-generis-redemptionem.html',
        'https://www.vatican.va/archive/aas/documents/AAS-09-I-1917-ocr.pdf'),
    'spiritus-paraclitus': ('Spiritus Paraclitus', 'Sobre São Jerônimo e a Sagrada Escritura', 'Carta encíclica', 'Bento XV',
        '15 de setembro de 1920', 1920, 'latim', 'la', 'AAS 12 (1920), p. 385-422',
        'https://www.vatican.va/content/benedict-xv/la/encyclicals/documents/hf_ben-xv_enc_15091920_spiritus-paraclitus.html',
        'https://www.vatican.va/archive/aas/documents/AAS-12-1920-ocr.pdf'),
    'maximum-illud': ('Maximum Illud', 'Sobre a propagação da fé católica no mundo', 'Carta apostólica', 'Bento XV',
        '30 de novembro de 1919', 1919, 'latim', 'la', 'AAS 11 (1919), p. 440-455',
        'https://www.vatican.va/content/benedict-xv/la/apost_letters/documents/hf_ben-xv_apl_19191130_maximum-illud.html',
        'https://www.vatican.va/archive/aas/documents/AAS-11-1919-ocr.pdf'),
    'ad-beatissimi': ('Ad Beatissimi Apostolorum', 'Sobre a paz, a caridade e a concórdia entre os católicos', 'Carta encíclica', 'Bento XV',
        '1º de novembro de 1914', 1914, 'latim', 'la', 'AAS 6 (1914), p. 565-581',
        'https://www.vatican.va/content/benedict-xv/la/encyclicals/documents/hf_ben-xv_enc_01111914_ad-beatissimi-apostolorum.html',
        'https://www.vatican.va/archive/aas/documents/AAS-06-1914-ocr.pdf'),
    # o site da Santa Sé só tem inglês e italiano: a base é o PDF das AAS (url do texto: None)
    'lacrimabili-statu': ('Lacrimabili Statu', 'Sobre os índios da América do Sul', 'Carta encíclica', 'São Pio X',
        '7 de junho de 1912', 1912, 'latim', 'la', 'AAS 4 (1912), p. 521-525', None,
        'https://www.vatican.va/archive/aas/documents/AAS-04-1912-ocr.pdf'),
    # decreto de congregação, como o Lamentabili; o site da Santa Sé não o tem: base no PDF das AAS (url do texto: None)
    'quam-singulari': ('Quam Singulari', 'Sobre a idade da primeira comunhão', 'Decreto', 'São Pio X',
        '8 de agosto de 1910', 1910, 'latim', 'la', 'AAS 2 (1910), p. 577-583', None,
        'https://www.vatican.va/archive/aas/documents/AAS-02-1910-ocr.pdf'),
    'sacrorum-antistitum': ('Sacrorum Antistitum', 'O juramento antimodernista', 'Motu proprio', 'São Pio X',
        '1º de setembro de 1910', 1910, 'latim', 'la', 'AAS 2 (1910), p. 655-680',
        'https://www.vatican.va/content/pius-x/la/motu_proprio/documents/hf_p-x_motu-proprio_19100901_sacrorum-antistitum.html',
        'https://www.vatican.va/archive/aas/documents/AAS-02-1910-ocr.pdf'),
    'pascendi': ('Pascendi Dominici Gregis', 'Sobre as doutrinas dos modernistas', 'Carta encíclica', 'São Pio X',
        '8 de setembro de 1907', 1907, 'latim', 'la', 'ASS 40 (1907), p. 593 e seguintes',
        'https://www.vatican.va/content/pius-x/la/encyclicals/documents/hf_p-x_enc_19070908_pascendi-dominici-gregis.html',
        'https://www.vatican.va/archive/ass/documents/ASS-40-1907-ocr.pdf'),
    # decreto do Santo Ofício aprovado pelo papa: fica sob «Igreja Católica», no grupo de São Pio X, como os outros
    # (decisão de 02/11); o site da Santa Sé não tem o texto latino, e a base é o PDF das ASS (url do texto: None)
    'lamentabili': ('Lamentabili sane exitu', 'Sobre os erros dos modernistas',
        'Decreto do Santo Ofício', 'São Pio X',
        '3 de julho de 1907', 1907, 'latim', 'la', 'ASS 40 (1907), p. 470-478', None,
        'https://www.vatican.va/archive/ass/documents/ASS-40-1907-ocr.pdf'),
    # decreto de congregação aprovado pelo papa, como o Quam singulari; o site da Santa Sé não o tem: base no PDF das ASS
    'sacra-tridentina-synodus': ('Sacra Tridentina Synodus', 'Sobre a comunhão frequente e cotidiana', 'Decreto', 'São Pio X',
        '20 de dezembro de 1905', 1905, 'latim', 'la', 'ASS 38 (1905-1906), p. 400-406', None,
        'https://www.vatican.va/archive/ass/documents/ASS-38-1905-6-ocr.pdf'),
    'ad-diem-illum': ('Ad Diem Illum Laetissimum', 'Sobre a Imaculada Conceição', 'Carta encíclica', 'São Pio X',
        '2 de fevereiro de 1904', 1904, 'latim', 'la', 'ASS 36 (1903-1904), p. 449-462',
        'https://www.vatican.va/content/pius-x/la/encyclicals/documents/hf_p-x_enc_02021904_ad-diem-illum-laetissimum.html',
        'https://www.vatican.va/archive/ass/documents/ASS-36-1903-4-ocr.pdf'),
    'e-supremi': ('E Supremi', 'Sobre a restauração de todas as coisas em Cristo', 'Carta encíclica', 'São Pio X',
        '4 de outubro de 1903', 1903, 'latim', 'la', 'ASS 36 (1903-1904), p. 129-139',
        'https://www.vatican.va/content/pius-x/la/encyclicals/documents/hf_p-x_enc_04101903_e-supremi.html',
        'https://www.vatican.va/archive/ass/documents/ASS-36-1903-4-ocr.pdf'),
    'acerbo-nimis': ('Acerbo Nimis', 'Sobre o ensino da doutrina cristã', 'Carta encíclica', 'São Pio X',
        '15 de abril de 1905', 1905, 'latim', 'la', 'ASS 37 (1904-1905), p. 613-625',
        'https://www.vatican.va/content/pius-x/la/encyclicals/documents/hf_p-x_enc_15041905_acerbo-nimis.html',
        'https://www.vatican.va/archive/ass/documents/ASS-37-1904-5-ocr.pdf'),
    'tra-le-sollecitudini': ('Tra le sollecitudini', 'Sobre a música sacra', 'Motu proprio', 'São Pio X',
        '22 de novembro de 1903', 1903, 'italiano', 'it', 'ASS 36 (1903-1904), p. 329-339',
        'https://www.vatican.va/content/pius-x/it/motu_proprio/documents/hf_p-x_motu-proprio_19031122_sollecitudini.html',
        'https://www.vatican.va/archive/ass/documents/ASS-36-1903-4-ocr.pdf'),
    'rerum-novarum': ('Rerum Novarum', 'Sobre a condição dos operários', 'Carta encíclica', 'Leão XIII',
        '15 de maio de 1891', 1891, 'latim', 'la', 'ASS 23 (1890-1891), p. 641-670',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_15051891_rerum-novarum.html',
        'https://www.vatican.va/archive/ass/documents/ASS-23-1890-91-ocr.pdf'),
    'immortale-dei': ('Immortale Dei', 'Sobre a constituição cristã dos Estados', 'Carta encíclica', 'Leão XIII',
        '1º de novembro de 1885', 1885, 'latim', 'la', 'ASS 18 (1885), p. 161 e seguintes',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_01111885_immortale-dei.html',
        'https://www.vatican.va/archive/ass/documents/ASS-18-1885-ocr.pdf'),
    'humanum-genus': ('Humanum Genus', 'Sobre a seita dos maçons', 'Carta encíclica', 'Leão XIII',
        '20 de abril de 1884', 1884, 'latim', 'la', 'ASS 16 (1883-1884), p. 417 e seguintes',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_18840420_humanum-genus.html',
        'https://www.vatican.va/archive/ass/documents/ASS-16-1883-84-1-576+supplemento-17-96-ocr.pdf'),
    'mirae-caritatis': ('Mirae Caritatis', 'Sobre a santíssima Eucaristia', 'Carta encíclica', 'Leão XIII',
        '28 de maio de 1902', 1902, 'latim', 'la', 'ASS 34 (1901-1902), p. 641-654',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_28051902_mirae-caritatis.html',
        'https://www.vatican.va/archive/ass/documents/ASS-34-1901-2-ocr.pdf'),
    'annum-sacrum': ('Annum Sacrum', 'Sobre a consagração do gênero humano ao Sacratíssimo Coração de Jesus',
        'Carta encíclica', 'Leão XIII', '25 de maio de 1899', 1899, 'latim', 'la', 'ASS 31 (1898-1899), p. 646-652',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_25051899_annum-sacrum.html',
        'https://www.vatican.va/archive/ass/documents/ASS-31-1898-99-ocr.pdf'),
    'divinum-illud-munus': ('Divinum Illud Munus', 'Sobre o Espírito Santo', 'Carta encíclica', 'Leão XIII',
        '9 de maio de 1897', 1897, 'latim', 'la', 'ASS 29 (1896-1897), p. 644-658',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_09051897_divinum-illud-munus.html',
        'https://www.vatican.va/archive/ass/documents/ASS-29-1896-97-ocr.pdf'),
    'apostolicae-curae': ('Apostolicae Curae', 'Sobre as ordenações anglicanas', 'Carta apostólica', 'Leão XIII',
        '13 de setembro de 1896', 1896, 'latim', 'la', 'ASS 29 (1896-1897), p. 193-203',
        'https://www.vatican.va/content/leo-xiii/la/apost_letters/documents/litterae-apostolicae-apostolicae-curae-13-septembris-1896.html',
        'https://www.vatican.va/archive/ass/documents/ASS-29-1896-97-ocr.pdf'),
    'satis-cognitum': ('Satis Cognitum', 'Sobre a unidade da Igreja', 'Carta encíclica', 'Leão XIII',
        '29 de junho de 1896', 1896, 'latim', 'la', 'ASS 28 (1895-1896), p. 708-739', None,
        'https://www.vatican.va/archive/ass/documents/ASS-28-1895-96-ocr.pdf'),
    'providentissimus-deus': ('Providentissimus Deus', 'Sobre os estudos da Sagrada Escritura', 'Carta encíclica',
        'Leão XIII', '18 de novembro de 1893', 1893, 'latim', 'la', 'ASS 26 (1893-1894), p. 269-292',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_18111893_providentissimus-deus.html',
        'https://www.vatican.va/archive/ass/documents/ASS-26-1893-94-ocr.pdf'),
    'libertas': ('Libertas Praestantissimum', 'Sobre a liberdade humana', 'Carta encíclica', 'Leão XIII',
        '20 de junho de 1888', 1888, 'latim', 'la', 'ASS 20 (1887-1888), p. 593-613',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_20061888_libertas.html',
        'https://www.vatican.va/archive/ass/documents/ASS-20-1887-ocr.pdf'),
    'in-plurimis': ('In Plurimis', 'Sobre a abolição da escravidão no Brasil', 'Carta encíclica', 'Leão XIII',
        '5 de maio de 1888', 1888, 'latim', 'la', 'ASS 20 (1887-1888), p. 545-559',
        'https://www.vatican.va/content/leo-xiii/la/letters/documents/hf_l-xiii_let_18880505_in-plurimis.html',
        'https://www.vatican.va/archive/ass/documents/ASS-20-1887-ocr.pdf'),
    'arcanum': ('Arcanum Divinae Sapientiae', 'Sobre o matrimônio cristão', 'Carta encíclica', 'Leão XIII',
        '10 de fevereiro de 1880', 1880, 'latim', 'la', 'ASS 12 (1879-1880), p. 385-402',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_10021880_arcanum.html',
        'https://www.vatican.va/archive/ass/documents/ASS-12-1879-ocr.pdf'),
    'aeterni-patris': ('Aeterni Patris', 'Sobre a restauração da filosofia cristã', 'Carta encíclica', 'Leão XIII',
        '4 de agosto de 1879', 1879, 'latim', 'la', 'ASS 12 (1879), p. 97-115',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_04081879_aeterni-patris.html',
        'https://www.vatican.va/archive/ass/documents/ASS-12-1879-ocr.pdf'),
    'pastor-aeternus': ('Pastor Aeternus', 'Sobre a Igreja de Cristo: o primado e a infalibilidade do Papa',
        'Constituição dogmática', 'Concílio Vaticano I',
        '18 de julho de 1870', 1870, 'latim', 'la', 'ASS 6 (1870-1871), p. 40-47',
        'https://www.vatican.va/archive/hist_councils/i-vatican-council/documents/vat-i_const_18700718_pastor-aeternus_la.html',
        'https://www.vatican.va/archive/ass/documents/ASS-06-1870-71-ocr.pdf'),
    'dei-filius': ('Dei Filius', 'Constituição dogmática sobre a fé católica', 'Constituição dogmática',
        'Concílio Vaticano I', '24 de abril de 1870', 1870, 'latim', 'la', 'ASS 5 (1869-1870), p. 460-471',
        'https://www.vatican.va/archive/hist_councils/i-vatican-council/documents/vat-i_const_18700424_dei-filius_la.html',
        'https://www.vatican.va/archive/ass/documents/ASS-05-1869-70-ocr.pdf'),
    'quanta-cura': ('Quanta Cura', 'Sobre os principais erros do nosso tempo, com o Syllabus', 'Carta encíclica',
        'Pio IX', '8 de dezembro de 1864', 1864, 'latim', 'la', 'ASS 3 (1867), p. 160-176',
        'https://www.vatican.va/content/pius-ix/la/documents/encyclica-quanta-cura-8-decembris-1864.html',
        'https://www.vatican.va/archive/ass/documents/ASS-03-1867-ocr.pdf'),
    'ineffabilis-deus': ('Ineffabilis Deus', 'Sobre a Imaculada Conceição da Virgem Maria', 'Carta apostólica', 'Pio IX',
        '8 de dezembro de 1854', 1854, 'latim', 'la', 'Pii IX P. M. Acta, parte I, vol. 1, p. 597-619', None,
        'https://archive.org/details/cihm_93378'),
    'qui-pluribus': ('Qui Pluribus', 'Sobre a fé e a religião', 'Carta encíclica', 'Pio IX',
        '9 de novembro de 1846', 1846, 'latim', 'la', 'Atti del Sommo Pontefice Pio IX, vol. I, p. 4-24', None,
        'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme'),
    'in-supremo-apostolatus': ('In Supremo Apostolatus', 'Contra o comércio de escravos', 'Carta apostólica', 'Gregório XVI',
        '3 de dezembro de 1839', 1839, 'latim', 'la', 'vol. 2 (1901), n. CCLVII, p. 387-388', None,
        'https://archive.org/details/actagregoriipapa0002vinc'),
    'mirari-vos': ('Mirari Vos', 'Sobre os erros do tempo', 'Carta encíclica', 'Gregório XVI',
        '15 de agosto de 1832', 1832, 'latim', 'la', 'ASS 4 (1868), p. 336-345',
        'https://www.vatican.va/content/gregorius-xvi/en/documents/encyclica-mirari-vos-15-augusti-1832.html',
        'https://www.vatican.va/archive/ass/documents/ASS-04-1868-ocr.pdf'),
    'auctorem-fidei': ('Auctorem Fidei', 'Contra os erros do sínodo de Pistoia', 'Constituição apostólica', 'Pio VI',
        '28 de agosto de 1794', 1794, 'latim', 'la', 'Roma, Typographia Rev. Camerae Apostolicae, 1794', None,
        'https://archive.org/details/bub_gb_Cb2mRqdVrPcC'),
    'vix-pervenit': ('Vix Pervenit', 'Sobre a usura e outros lucros injustos', 'Carta encíclica', 'Bento XIV',
        '1º de novembro de 1745', 1745, 'latim', 'la', 'Bullarium, t. I (Veneza, 1754), const. CXLIII, p. 353-355', None,
        'https://archive.org/details/bub_gb_tcu6AnCfsqsC'),
    'immensa-pastorum': ('Immensa Pastorum', 'Sobre a liberdade dos índios do Brasil e de outras partes da América',
        'Carta apostólica', 'Bento XIV', '20 de dezembro de 1741', 1741, 'latim', 'la',
        'Bullarium, t. I (Veneza, 1754), const. XXXVIII, p. 60-62', None,
        'https://archive.org/details/bub_gb_tcu6AnCfsqsC'),
    # constituição apostólica de Clemente XI; o site da Santa Sé não tem o texto: base no _Bullarium_ de Turim
    'unigenitus': ('Unigenitus Dei Filius', 'Contra as proposições de Pasquier Quesnel', 'Constituição apostólica',
        'Clemente XI', '8 de setembro de 1713', 1713, 'latim', 'la',
        'Bullarium Romanum, t. XXI (Turim, 1871), const. CLXXXVII, p. 567-575', None,
        'https://archive.org/details/bub_gb_ljX5faJthEEC'),
    'profissao-de-fe-tridentina': ('Profissão de fé tridentina', 'Bula Iniunctum Nobis, sobre a fórmula da profissão de fé',
        'Bula', 'Pio IV', '13 de novembro de 1564', 1564, 'latim', 'la',
        'Canones et decreta (Leipzig, 1854), p. 226-228', None,
        'https://archive.org/details/canonesetdecreta0000coun'),
    'trento-sessao-22': ('Concílio de Trento, Sessão XXII', 'Sobre o sacrifício da Missa',
        'Decretos', 'Concílio de Trento', '17 de setembro de 1562', 1562, 'latim', 'la',
        'Canones et decreta (Roma, 1834; Leipzig, 1854), p. 116-123', None,
        'https://archive.org/details/canonesetdecreta0000coun'),
    'trento-sessao-13': ('Concílio de Trento, Sessão XIII', 'Sobre o santíssimo sacramento da Eucaristia',
        'Decretos', 'Concílio de Trento', '11 de outubro de 1551', 1551, 'latim', 'la',
        'Canones et decreta (Roma, 1564), p. 71-79', None,
        'https://archive.org/details/bub_gb_r8JnbonCTFwC'),
    'trento-sessao-6': ('Concílio de Trento, Sessão VI', 'Sobre a justificação',
        'Decretos', 'Concílio de Trento', '13 de janeiro de 1547', 1547, 'latim', 'la',
        'Canones et decreta (Roma, 1564), fol. 13v-19v', None,
        'https://archive.org/details/gri_canonesetdec00coun'),
    'trento-sessao-4': ('Concílio de Trento, Sessão IV', 'Sobre as Escrituras canônicas, as tradições e a Vulgata',
        'Decretos', 'Concílio de Trento', '8 de abril de 1546', 1546, 'latim', 'la',
        'Canones et decreta (Roma, 1564), p. 20-23', None,
        'https://archive.org/details/bub_gb_r8JnbonCTFwC'),
    'sublimis-deus': ('Sublimis Deus', 'Sobre a liberdade dos índios', 'Bula', 'Paulo III',
        '2 de junho de 1537', 1537, 'latim', 'la', 'fac-símile da bula original, em Cuevas, Documentos inéditos (México, 1914), diante da p. 88', None,
        'https://archive.org/details/ajl4375.0001.001.umich.edu'),
    'exsurge-domine': ('Exsurge Domine', 'Contra os erros de Martinho Lutero', 'Bula', 'Leão X',
        '15 de junho de 1520', 1520, 'latim', 'la',
        'Bullarium Romanum, t. V (Turim, 1860), const. XLIV, p. 748-757', None,
        'https://archive.org/details/BR-Tomo-05'),
    # bula de união com os coptas (jacobitas), do Concílio de Florença; o site da Santa Sé não tem o texto: base no _Bullarium_ de Turim
    'cantate-domino': ('Cantate Domino', 'Decreto de união com os coptas (jacobitas)', 'Bula', 'Concílio de Florença',
        '4 de fevereiro de 1442', 1442, 'latim', 'la',
        'Bullarium Romanum, t. V (Turim, 1860), const. XXVII de Eugênio IV, p. 58-65', None,
        'https://archive.org/details/BR-Tomo-05'),
    # bula de união com os gregos, do Concílio de Florença; o site da Santa Sé não tem o texto: base no _Bullarium_ de Turim
    'laetentur-caeli': ('Laetentur Caeli', 'Decreto de união com os gregos', 'Bula', 'Concílio de Florença',
        '6 de julho de 1439', 1439, 'latim', 'la',
        'Bullarium Romanum, t. V (Turim, 1860), const. XXI de Eugênio IV, p. 39-42', None,
        'https://archive.org/details/BR-Tomo-05'),
    # constituição de Bento XII; o site da Santa Sé só tem o latim do registro (1958): base no _Bullarium_ de Turim
    'benedictus-deus': ('Benedictus Deus', 'Sobre a visão de Deus depois da morte', 'Constituição apostólica',
        'Bento XII', '29 de janeiro de 1336', 1336, 'latim', 'la',
        'Bullarium Romanum, t. IV (Turim, 1859), const. V, p. 345-347', None,
        'https://archive.org/details/BR-Tomo-04'),
    # bula de Bonifácio VIII; o site da Santa Sé não tem o texto: base no Corpus iuris canonici de Friedberg
    'unam-sanctam': ('Unam Sanctam', 'Sobre a unidade da Igreja e o poder do Romano Pontífice', 'Bula',
        'Bonifácio VIII', '18 de novembro de 1302', 1302, 'latim', 'la',
        'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Extravagantes communes I,8,1, col. 1245-1246',
        None, 'https://archive.org/details/BD1141952'),
    'latrao-iv': ('Concílio de Latrão IV', 'A fé católica, o erro de Joaquim de Fiore, os hereges e a confissão anual',
        'Constituições', 'Concílio de Latrão IV', '30 de novembro de 1215', 1215, 'latim', 'la',
        'Mansi, t. 22 (Veneza, 1778), col. 981-990 e 1007-1010', None,
        'https://archive.org/details/sacrorumconcilio0000joan_u1u8'),
    # definição (horos) do Concílio de Niceia II, sessão VII; o site da Santa Sé não tem o texto: base em Mansi
    'niceia-ii': ('Concílio de Niceia II', 'Definição sobre as sagradas imagens, com os anátemas', 'Definição de fé',
        'Concílio de Niceia II', '13 de outubro de 787', 787, 'grego', 'grc',
        'Mansi, t. 13 (Florença, 1767), col. 373-380 e 397-400', None,
        'https://archive.org/details/bub_gb_2R_lqw91wXYC'),
    # concílio provincial da Gália (529), confirmado por Bonifácio II (531); o site da Santa Sé não tem o texto
    'orange-ii': ('Concílio de Orange II', 'Sobre a graça e o livre-arbítrio', 'Cânones',
        'Concílio de Orange II', '3 de julho de 529', 529, 'latim', 'la',
        'Maassen, Concilia aevi Merovingici (Hannover, 1893), p. 44-54', None,
        'https://archive.org/details/conciliaaevimero01maas'),
    # símbolo de fé de autor desconhecido (atribuído a Santo Atanásio); base na edição de Ommanney (1897)
    'simbolo-quicumque': ('Símbolo Quicumque', 'O Símbolo atanasiano, sobre a Trindade e a encarnação', 'Símbolo de fé',
        'Símbolos da fé', 'c. 500', 500, 'latim', 'la',
        'Ommanney, A critical dissertation on the Athanasian Creed (Oxford, 1897), apêndice E, p. 473-478', None,
        'https://archive.org/details/criticaldisserta00omma'),
    # carta de São Gelásio I ao imperador Anastásio; o site da Santa Sé não tem o texto: base em Thiel (1868)
    'gelasio-famuli-vestrae-pietatis': ('Famuli Vestrae Pietatis', 'Sobre a autoridade dos pontífices e o poder real',
        'Carta', 'São Gelásio I', '494', 494, 'latim', 'la',
        'Thiel, Epistolae Romanorum pontificum genuinae, t. I (Braunsberg, 1868), ep. 12, p. 349-358', None,
        'https://archive.org/details/epistolaeromanor01cath'),
    # definição de fé e cânones do Concílio de Calcedônia; o site da Santa Sé não tem o texto: base em Mansi, t. VII
    'calcedonia': ('Concílio de Calcedônia', 'A definição de fé e os cânones', 'Definição de fé e cânones',
        'Concílio de Calcedônia', '22 de outubro de 451', 451, 'grego', 'grc',
        'Mansi, Sacrorum conciliorum collectio, t. VII (Florença, 1762), col. 108-117 e 357-370', None,
        'https://archive.org/details/sacrorumconcilio0007joan'),
    'tomus-ad-flavianum': ('Tomus ad Flavianum', 'Sobre a encarnação do Verbo e as duas naturezas de Cristo',
        'Carta dogmática', 'São Leão Magno', '13 de junho de 449', 449, 'latim', 'la',
        'Ballerini (Veneza, 1753), na Patrologia Latina, vol. 54, ep. 28, col. 755-782', None,
        'https://archive.org/details/patrologiaecursu0054mign'),
    'niceia-i': ('Concílio de Niceia I', 'O símbolo de fé e os cânones', 'Símbolo e cânones',
        'Concílio de Niceia I', '19 de junho de 325', 325, 'grego', 'grc',
        'Mansi, Sacrorum conciliorum collectio, t. II (Florença, 1759), col. 665-678', None,
        'https://archive.org/details/sacrorumconcilio0002phil'),
    'simbolo-niceno-constantinopolitano': ('Símbolo niceno-constantinopolitano', 'O Credo da Missa, na forma latina do Missal Romano',
        'Símbolo de fé', 'Símbolos da fé', '381', 381, 'latim', 'la',
        'Missale Romanum (Ratisbona, Pustet, 1894), Ordo Missae, p. 270', None,
        'https://archive.org/details/missaleromanume01churgoog'),
    'simbolo-dos-apostolos': ('Símbolo dos Apóstolos', 'O Credo batismal da Igreja de Roma', 'Símbolo de fé',
        'Símbolos da fé', 'séc. VIII', 200, 'latim', 'la',
        'Breviarium Romanum, pars hiemalis (Ratisbona, Pustet, 1888), Psalterium, p. 1', None,
        'https://archive.org/details/p1breviariumroma00cathuoft'),
    'divini-cultus': ('Divini Cultus Sanctitatem', 'Sobre a liturgia, o canto gregoriano e a música sacra',
        'Constituição apostólica', 'Pio XI',
        '20 de dezembro de 1928', 1928, 'latim', 'la', 'AAS 21 (1929), p. 33-41',
        'https://www.vatican.va/content/pius-xi/la/apost_constitutions/documents/hf_p-xi_apc_19281220_divini-cultus-sanctitatem.html',
        'https://www.vatican.va/archive/aas/documents/AAS-21-1929-ocr.pdf'),
    'providentissima-mater-ecclesia': ('Providentissima Mater Ecclesia', 'Sobre a promulgação do Código de Direito Canônico',
        'Constituição apostólica', 'Bento XV',
        '27 de maio de 1917', 1917, 'latim', 'la', 'AAS 9 (1917), parte II, p. 5-8', None,
        'https://www.vatican.va/archive/aas/documents/AAS-09-II-1917-ocr.pdf'),
    'divino-afflatu': ('Divino Afflatu', 'Sobre a nova disposição do Saltério no Breviário Romano',
        'Constituição apostólica', 'São Pio X',
        '1º de novembro de 1911', 1911, 'latim', 'la', 'AAS 3 (1911), p. 633-638',
        'https://www.vatican.va/content/pius-x/la/apost_constitutions/documents/hf_p-x_apc_19111101_divino-afflatu.html',
        'https://www.vatican.va/archive/aas/documents/AAS-03-1911-ocr.pdf'),
    'comissao-biblica-genesis': ('O caráter histórico do Gênesis',
        'Sobre os três primeiros capítulos do Gênesis',
        'Resposta da Pontifícia Comissão Bíblica', 'São Pio X',
        '30 de junho de 1909', 1909, 'latim', 'la', 'AAS 1 (1909), p. 567-569', None,
        'https://www.vatican.va/archive/aas/documents/AAS-01-1909-ocr.pdf'),
    'constantinopla-i': ('Concílio de Constantinopla I', 'O Símbolo dos cento e cinquenta Padres e os cânones',
        'Símbolo e cânones', 'Concílio de Constantinopla I', '9 de julho de 381', 381, 'grego', 'grc',
        'Mansi, Sacrorum conciliorum collectio, t. VI (Florença, 1761), col. 957, e t. III (Florença, 1759), '
        'col. 557-564', None,
        'https://archive.org/details/sacrorumconcilio0003phil'),
    'efeso': ('Concílio de Éfeso', 'As cartas de Cirilo a Nestório, a sentença e o decreto sobre a fé',
        'Cartas, sentença e decreto', 'Concílio de Éfeso', '22 de junho de 431', 431, 'grego', 'grc',
        'Mansi, Sacrorum conciliorum collectio, t. IV (Florença, 1760), col. 888-892, 1068-1084, 1211-1212 e 1361-1364',
        None, 'https://archive.org/details/sacrorumconcilio0004phil'),
    'officiorum-ac-munerum': ('Officiorum ac Munerum', 'Sobre a proibição e a censura dos livros',
        'Constituição apostólica', 'Leão XIII',
        '25 de janeiro de 1897', 1897, 'latim', 'la', 'ASS 29 (1896-1897), p. 388-400',
        'https://www.vatican.va/content/leo-xiii/la/apost_constitutions/documents/hf_l-xiii_apc_18970125_officiorum-ac-munerum.html',
        'https://www.vatican.va/archive/ass/documents/ASS-29-1896-97-ocr.pdf'),
    'quarto-abeunte-saeculo': ('Quarto Abeunte Saeculo', 'Sobre Cristóvão Colombo', 'Carta encíclica', 'Leão XIII',
        '16 de julho de 1892', 1892, 'latim', 'la', 'ASS 25 (1892-1893), p. 3-7',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_16071892_quarto-abeunte-saeculo.html',
        'https://www.vatican.va/archive/ass/documents/ASS-25-1892-93-ocr.pdf'),
    'longinqua': ('Longinqua', 'Sobre a Igreja Católica nos Estados Unidos', 'Carta encíclica', 'Leão XIII',
        '6 de janeiro de 1895', 1895, 'latim', 'la', 'ASS 27 (1894-1895), p. 387-399',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_06011895_longinqua.html',
        'https://www.vatican.va/archive/ass/documents/ASS-27-1894-95-ocr.pdf'),
    'litteras-a-vobis': ('Litteras a Vobis', 'Sobre o clero e o progresso da fé no Brasil', 'Carta encíclica',
        'Leão XIII', '2 de julho de 1894', 1894, 'latim', 'la', 'ASS 27 (1894-1895), p. 3-7',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_02071894_litteras-a-vobis.html',
        'https://www.vatican.va/archive/ass/documents/ASS-27-1894-95-ocr.pdf'),
    'praestantia-scripturae': ('Praestantia Scripturae', 'Sobre as sentenças da Comissão Bíblica e as censuras contra o modernismo',
        'Motu proprio', 'São Pio X',
        '18 de novembro de 1907', 1907, 'latim', 'la', 'ASS 40 (1907), p. 723-726',
        'https://www.vatican.va/content/pius-x/la/motu_proprio/documents/hf_p-x_motu-proprio_19071118_praestantia-scripturae.html',
        'https://www.vatican.va/archive/ass/documents/ASS-40-1907-ocr.pdf'),
    'vehementer-nos': ('Vehementer Nos', 'Sobre a lei francesa de separação entre a Igreja e o Estado', 'Carta encíclica', 'São Pio X',
        '11 de fevereiro de 1906', 1906, 'latim', 'la', 'ASS 39 (1906), p. 3-16',
        'https://www.vatican.va/content/pius-x/la/encyclicals/documents/hf_p-x_enc_11021906_vehementer-nos.html',
        'https://www.vatican.va/archive/ass/documents/ASS-39-1906-ocr.pdf'),
    'graves-de-communi-re': ('Graves de Communi Re', 'Sobre a democracia cristã', 'Carta encíclica', 'Leão XIII',
        '18 de janeiro de 1901', 1901, 'latim', 'la', 'ASS 33 (1900-1901), p. 385-396', None,
        'https://www.vatican.va/archive/ass/documents/ASS-33-1900-1-ocr.pdf'),
    'testem-benevolentiae': ('Testem Benevolentiae', 'Sobre o americanismo', 'Carta', 'Leão XIII',
        '22 de janeiro de 1899', 1899, 'latim', 'la', 'ASS 31 (1898-1899), p. 470-479',
        'https://www.vatican.va/content/leo-xiii/la/letters/documents/hf_l-xiii_let_18990122_testem-benevolentiae.html',
        'https://www.vatican.va/archive/ass/documents/ASS-31-1898-99-ocr.pdf'),
    'praeclara-gratulationis': ('Praeclara Gratulationis Publicae', 'Aos príncipes e povos, sobre a unidade da Igreja',
        'Carta apostólica', 'Leão XIII', '20 de junho de 1894', 1894, 'latim', 'la', 'ASS 26 (1893-1894), p. 705-717',
        'https://www.vatican.va/content/leo-xiii/la/apost_letters/documents/hf_l-xiii_apl_18940620_praeclara-gratulationis.html',
        'https://archive.org/details/actasanctaesedis0026vict_q9p5/page/n708/mode/2up'),
    'au-milieu-des-sollicitudes': ('Au Milieu des Sollicitudes', 'Aos católicos da França, sobre a Igreja e o Estado',
        'Carta encíclica', 'Leão XIII', '16 de fevereiro de 1892', 1892, 'francês', 'fr', 'ASS 24 (1891-1892), p. 519-529',
        'https://www.vatican.va/content/leo-xiii/fr/encyclicals/documents/hf_l-xiii_enc_16021892_au-milieu-des-sollicitudes.html',
        'https://archive.org/details/actasanctaesedis0024vict/page/n522/mode/2up'),
    'sapientiae-christianae': ('Sapientiae Christianae', 'Sobre os principais deveres dos cidadãos cristãos', 'Carta encíclica',
        'Leão XIII', '10 de janeiro de 1890', 1890, 'latim', 'la', 'ASS 22 (1889-1890), p. 385-405',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_10011890_sapientiae-christianae.html',
        'https://www.vatican.va/archive/ass/documents/ASS-22-1889-90-ocr.pdf'),
    'quamquam-pluries': ('Quamquam Pluries', 'Sobre a devoção a São José', 'Carta encíclica', 'Leão XIII',
        '15 de agosto de 1889', 1889, 'latim', 'la', 'ASS 22 (1889-1890), p. 65-69',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_15081889_quamquam-pluries.html',
        'https://www.vatican.va/archive/ass/documents/ASS-22-1889-90-ocr.pdf'),
    'supremi-apostolatus-officio': ('Supremi Apostolatus Officio', 'Sobre o Rosário', 'Carta encíclica', 'Leão XIII',
        '1º de setembro de 1883', 1883, 'latim', 'la', 'ASS 16 (1883-1884), p. 143-148',
        None,
        'https://www.vatican.va/archive/ass/documents/ASS-16-1883-84-1-576+supplemento-17-96-ocr.pdf'),
    'diuturnum': ('Diuturnum Illud', 'Sobre a origem do poder civil', 'Carta encíclica', 'Leão XIII',
        '29 de junho de 1881', 1881, 'latim', 'la', 'ASS 14 (1881), p. 3-14',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_29061881_diuturnum.html',
        'https://www.vatican.va/archive/ass/documents/ASS-14-1881-ocr.pdf'),
    'quod-apostolici-muneris': ('Quod Apostolici Muneris', 'Sobre o socialismo, o comunismo e o niilismo', 'Carta encíclica',
        'Leão XIII', '28 de dezembro de 1878', 1878, 'latim', 'la', 'ASS 11 (1878), p. 372-379',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_28121878_quod-apostolici-muneris.html',
        'https://www.vatican.va/archive/ass/documents/ASS-11-1878-ocr.pdf'),
    'tuas-libenter': ('Tuas Libenter', 'Sobre a teologia e o magistério da Igreja', 'Carta', 'Pio IX',
        '21 de dezembro de 1863', 1863, 'latim', 'la', 'Pii IX Pontificis Maximi Acta, pars I, vol. 3, p. 636-645',
        'https://www.vatican.va/content/pius-ix/la/documents/epistola-tuas-libenter-21-decembris-1863.html',
        'https://archive.org/details/piiixpontificis00ixgoog'),
    'quanto-conficiamur': ('Quanto Conficiamur Moerore', 'Sobre os males da Igreja na Itália e o indiferentismo',
        'Carta encíclica', 'Pio IX', '10 de agosto de 1863', 1863, 'latim', 'la',
        'Pii IX Pontificis Maximi Acta, pars I, vol. 3, p. 609-621', None,
        'https://archive.org/details/piiixpontificis00ixgoog'),
    'singulari-nos': ('Singulari Nos', 'Contra os erros de Lamennais', 'Carta encíclica', 'Gregório XVI',
        '25 de junho de 1834', 1834, 'latim', 'la', 'vol. 1 (1901), n. CCCLI, p. 433-434', None,
        'https://archive.org/details/actagregoriipapa0001vinc'),
    'providas-romanorum': ('Providas Romanorum', 'Sobre a maçonaria', 'Constituição apostólica', 'Bento XIV',
        '18 de março de 1751', 1751, 'latim', 'la', 'Bullarium, t. III (Veneza, 1754), const. XLVII, p. 214-216', None,
        'https://archive.org/details/bub_gb_utWTk6mywSIC'),
    'quod-aliquantum': ('Quod Aliquantum', 'Sobre a Constituição Civil do Clero', 'Breve', 'Pio VI',
        '10 de março de 1791', 1791, 'latim', 'la',
        'Breve Summi Pontificis Pii VI. ad E. S. R. Eccles. Cardinalem de la Rochefoucault…, s. l., 1791', None,
        'https://archive.org/details/10543872bsb'),
    'trento-sessao-14': ('Concílio de Trento, Sessão XIV', 'Sobre os sacramentos da penitência e da extrema-unção',
        'Decretos', 'Concílio de Trento', '25 de novembro de 1551', 1551, 'latim', 'la',
        'Canones et decreta (Roma, 1834; Leipzig, 1854), p. 70-85', None,
        'https://archive.org/details/canonesetdecreta0000coun'),
    'trento-sessao-21': ('Concílio de Trento, Sessão XXI', 'Sobre a comunhão sob as duas espécies e a das crianças',
        'Decretos', 'Concílio de Trento', '16 de julho de 1562', 1562, 'latim', 'la',
        'Canones et decreta (Roma, 1834; Leipzig, 1854), p. 107-110', None,
        'https://archive.org/details/canonesetdecreta0000coun'),
    'trento-sessao-23': ('Concílio de Trento, Sessão XXIII', 'Sobre o sacramento da Ordem',
        'Decretos', 'Concílio de Trento', '15 de julho de 1563', 1563, 'latim', 'la',
        'Canones et decreta (Roma, 1834; Leipzig, 1854), p. 129-132', None,
        'https://archive.org/details/canonesetdecreta0000coun'),
    'trento-sessao-24': ('Concílio de Trento, Sessão XXIV', 'Sobre o sacramento do Matrimônio e o decreto Tametsi',
        'Decretos', 'Concílio de Trento', '11 de novembro de 1563', 1563, 'latim', 'la',
        'Canones et decreta (Roma, 1834; Leipzig, 1854), p. 145-150', None,
        'https://archive.org/details/canonesetdecreta0000coun'),
    'trento-sessao-25': ('Concílio de Trento, Sessão XXV', 'Sobre o purgatório, os santos, as imagens e as indulgências',
        'Decretos', 'Concílio de Trento', '3 e 4 de dezembro de 1563', 1563, 'latim', 'la',
        'Canones et decreta (Roma, 1834; Leipzig, 1854), p. 173-176 e 204-205', None,
        'https://archive.org/details/canonesetdecreta0000coun'),
    'in-eminenti': ('In Eminenti Apostolatus Specula', 'Sobre a maçonaria', 'Constituição apostólica', 'Clemente XII',
        '28 de abril de 1738', 1738, 'latim', 'la', 'Bullarium Romanum, t. XIV (Roma, 1744), const. CCXXIX, p. 236-237', None,
        'https://archive.org/details/A210103'),
    'cum-occasione': ('Cum Occasione', 'Condenação das cinco proposições de Jansênio', 'Constituição apostólica',
        'Inocêncio X', '31 de maio de 1653', 1653, 'latim', 'la',
        'Bullarium Romanum, t. XV (Turim, 1868), const. CLXVII, p. 720-721', None,
        'https://archive.org/details/bullarumdiplomat15cath'),
    'quo-primum': ('Quo Primum', 'Promulgação do Missal Romano', 'Bula', 'São Pio V', '14 de julho de 1570', 1570,
        'latim', 'la', 'Bullarium Romanum, t. VII (Turim, 1862), const. CLXVI, p. 839-841', None,
        'https://archive.org/details/bullarumdiplomat07cath'),
    'regnans-in-excelsis': ('Regnans in Excelsis', 'Contra Isabel I da Inglaterra', 'Bula', 'Pio V',
        '25 de fevereiro de 1570', 1570, 'latim', 'la',
        'Bullarum… Taurinensis editio, t. VII (Turim, 1862), const. CLV, p. 810-811', None,
        'https://archive.org/details/bullarumdiplomat0007vari_t2g0'),
    'ex-quo-singulari': ('Ex Quo Singulari', 'Sobre os ritos chineses', 'Constituição apostólica', 'Bento XIV',
        '11 de julho de 1742', 1742, 'latim', 'la', 'Bullarium, t. I (Veneza, 1754), const. LIX, p. 114-124', None,
        'https://archive.org/details/bub_gb_tcu6AnCfsqsC'),
    'profissao-de-miguel-paleologo': (
        'Profissão de fé de Miguel Paleólogo',
        'A fé católica e o primado romano, lidos no Concílio de Lyon II',
        'Profissão de fé', 'Concílio de Lyon II', '6 de julho de 1274', 1274, 'latim', 'la',
        'Mansi, t. 24 (Veneza, 1780), col. 70-71 e 73-74', None,
        'https://archive.org/details/sacrorumconcilio0024joan'),
    'eius-exemplo': (
        'Eius exemplo',
        'A profissão de fé e o propósito de vida de Durando de Huesca e dos valdenses que voltavam à Igreja',
        'Carta', 'Inocêncio III', '18 de dezembro de 1208', 1208, 'latim', 'la',
        'Migne, Patrologia Latina, t. 215 (Paris, 1855), Registro XI, carta 196, col. 1510-1513', None,
        'https://archive.org/details/patrologiaecursu0215mign_f2r4'),
    'apostolici-regiminis': ('Apostolici Regiminis', 'Sobre a imortalidade da alma e o ensino da filosofia', 'Bula',
        'Concílio de Latrão V', '19 de dezembro de 1513', 1513, 'latim', 'la',
        'Bullarium Romanum, t. V (Turim, 1860), Leão X, const. VI, p. 601-602', None,
        'https://archive.org/details/BR-Tomo-05'),
    'fidei-catholicae': ('Fidei Catholicae Fundamento', 'Sobre a alma, forma do corpo humano, e o batismo',
        'Constituição', 'Concílio de Vienne', '6 de maio de 1312', 1312, 'latim', 'la',
        'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Clementinae I,1, col. 1135-1136', None,
        'https://archive.org/details/BD1141952'),
    'formula-de-hormisdas': ('Fórmula de Hormisdas', 'Profissão de fé e de comunhão com a Sé Apostólica',
        'Profissão de fé', 'São Hormisdas', '515-519 (subscrita no Oriente em 28 de março de 519)', 519, 'latim', 'la',
        'Thiel, Epistolae Romanorum pontificum genuinae, t. I (Braunsberg, 1868), ep. 26, n. 4, p. 795-796', None,
        'https://archive.org/details/epistolaeromanor01cath'),
    'constantinopla-ii': ('Concílio de Constantinopla II', 'Os catorze anátemas sobre os Três Capítulos',
        'Anátemas', 'Concílio de Constantinopla II', '2 de junho de 553', 553, 'latim', 'la',
        'Mansi, Sacrorum conciliorum collectio, t. IX (Florença, 1763), col. 375-388', None,
        'https://archive.org/details/sancrorumconcili0009joan'),
    'constantinopla-iii': ('Concílio de Constantinopla III', 'A definição de fé sobre as duas vontades e as duas operações de Cristo',
        'Definição de fé', 'Concílio de Constantinopla III', '16 de setembro de 681', 681, 'grego', 'grc',
        'Mansi, Sacrorum conciliorum collectio, t. XI (Florença, 1765), col. 631-640', None,
        'https://archive.org/details/sacrorumconcilio0000vari_m7f6'),
    'exultate-deo': ('Exultate Deo', 'Decreto de união com os armênios', 'Bula', 'Concílio de Florença',
        '22 de novembro de 1439', 1439, 'latim', 'la',
        'Bullarium Romanum, t. V (Turim, 1860), const. XXIII de Eugênio IV, p. 44-52', None,
        'https://archive.org/details/BR-Tomo-05'),
    'cum-praeexcelsa': ('Cum Praeexcelsa', 'Sobre a missa e o ofício da Conceição da Virgem Maria',
        'Constituição apostólica', 'Sisto IV', '27 de fevereiro de 1477', 1477, 'latim', 'la',
        'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Extravagantes communes III,12,1, col. 1285-1286',
        None, 'https://archive.org/details/BD1141952'),
    'clemente-romano-aos-corintios': ('Primeira Carta aos Coríntios',
        'Da Igreja de Roma à Igreja de Corinto, sobre a sedição contra os presbíteros',
        'Carta', 'São Clemente I', 'c. 96', 96, 'grego', 'grc',
        'Lightfoot, The Apostolic Fathers, parte I, S. Clement of Rome (2 vols., Londres, 1890), na edição de Harmer '
        '(Londres, 1891), p. 5-40',
        None, 'https://archive.org/details/apostolicfathers00lighuoft'),
    'erros-de-abelardo': ('Testante Apostolo (Erros de Abelardo)',
        'A condenação de Pedro Abelardo depois do Concílio de Sens, com os 19 capítulos de erros',
        'Cartas', 'Inocêncio II', 'julho de 1140', 1140, 'latim', 'la',
        'Mansi, t. 21 (Veneza, 1776), «Concilium Senonense», col. 564-565 e 568-570', None,
        'https://archive.org/details/sacrorumconcilio0021joan'),
    'ad-abolendam': ('Ad abolendam', 'Contra os hereges: cátaros, valdenses e outros',
        'Decretal', 'Lúcio III', 'novembro de 1184', 1184, 'latim', 'la',
        'Mansi, t. 22 (Veneza, 1778), col. 475-478', None,
        'https://archive.org/details/sacrorumconcilio0000joan_u1u8'),
    'ad-nostrum-qui': ('Ad Nostrum Qui', 'Sobre os erros dos begardos e das beguinas', 'Constituição', 'Concílio de Vienne',
        '6 de maio de 1312', 1312, 'latim', 'la',
        'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Clementinae V,3,3, col. 1183-1184', None,
        'https://archive.org/details/BD1141952'),
    'in-agro-dominico': ('In Agro Dominico', 'Sobre os erros de Mestre Eckhart', 'Bula', 'João XXII',
        '27 de março de 1329', 1329, 'latim', 'la',
        'Denifle, Archiv für Literatur- und Kirchengeschichte des Mittelalters, t. II (Berlim, 1886), p. 636-640', None,
        'https://archive.org/details/archivfurlitera01ggoog'),
    'cartago-418': ('Concílio de Cartago', 'Os cânones contra Pelágio e Celéstio, sobre o pecado original e a graça',
        'Cânones', 'Concílio de Cartago', '1º de maio de 418', 418, 'latim', 'la',
        'Mansi, t. 3 (Florença, 1759), col. 810-816', None,
        'https://archive.org/details/sacrorumconcilio0003phil'),
    'indiculus': ('Indiculus', 'Sentenças dos antigos bispos da Sé Apostólica sobre a graça e o livre-arbítrio',
        'Coletânea', 'Atribuído a São Celestino I', 'c. 435-442', 440, 'latim', 'la',
        'Mansi, t. 4 (Florença, 1760), col. 458-462', None,
        'https://archive.org/details/sacrorumconcilio0004phil'),
    'latrao-649': ('Sínodo de Latrão (649)', 'A fé nas duas vontades e nas duas operações de Cristo, contra o monotelismo',
        'Cânones', 'São Martinho I', '31 de outubro de 649', 649, 'latim', 'la',
        'Mansi, t. 10 (Florença, 1764), col. 1149-1162', None,
        'https://archive.org/details/sacrorumconcilio0010vari'),
    'pelagio-humani-generis': ('Humani generis', 'Carta ao rei Childeberto I, com a profissão de fé do papa',
        'Carta', 'Pelágio I', '557', 557, 'latim', 'la',
        'Migne, Patrologia Latina, vol. 69, Pelágio I, ep. 15, col. 408-410', None,
        'https://archive.org/details/patrologiaecursu69mign'),
    'tomus-damasi': ('Tomus Damasi', 'Confissão de fé do sínodo romano, com os vinte e quatro anatematismos',
        'Confissão de fé e anatematismos', 'São Dâmaso I', '382', 382, 'latim', 'la',
        'Migne, Patrologia Latina, t. 13 (Paris, 1845), col. 358-364', None,
        'https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_13'),
    'toledo-xi': ('Concílio de Toledo XI', 'A profissão de fé do concílio dos bispos da Espanha visigótica',
        'Proêmio e profissão de fé', 'Concílio de Toledo XI', '7 de novembro de 675', 675, 'latim', 'la',
        'Migne, Patrologia Latina, t. 84 (Paris, 1850), col. 451-457', None,
        'https://archive.org/details/patrologiaecursu0084mign'),
    'toledo-i': ('Concílio de Toledo I', 'A regra de fé contra os priscilianistas e os dezoito anátemas', 'Regra de fé e anátemas',
        'Concílio de Toledo I', 'ano 400', 400, 'latim', 'la',
        'Mansi, Sacrorum conciliorum collectio, t. III (Florença, 1759), col. 1002-1004', None,
        'https://archive.org/details/sacrorumconcilio0003phil'),
    'constantinopla-543': ('Sínodo de Constantinopla (543)', 'Os anatematismos contra Orígenes', 'Anatematismos',
        'Sínodo de Constantinopla', 'ano 543', 543, 'grego', 'grc',
        'Mansi, Sacrorum conciliorum collectio, t. IX (Florença, 1763), col. 533-534', None,
        'https://archive.org/details/sancrorumconcili0009joan'),
    'quiercy-853': ('Sínodo de Quiercy', 'Os quatro capítulos sobre a predestinação', 'Capítulos',
        'Sínodo de Quiercy', '853', 853, 'latim', 'la',
        'Sirmond, Concilia antiqua Galliae, t. III (Paris, 1629), p. 66-67', None,
        'https://archive.org/details/bub_gb_gc0HcJ5UyE8C'),
    'valence-855': ('Sínodo de Valence', 'Os cânones doutrinais sobre a predestinação, a redenção e a graça', 'Cânones',
        'Sínodo de Valence', '8 de janeiro de 855', 855, 'latim', 'la',
        'Sirmond, Concilia antiqua Galliae, t. III (Paris, 1629), p. 95-100', None,
        'https://archive.org/details/bub_gb_gc0HcJ5UyE8C'),
    'constantinopla-iv': ('Concílio de Constantinopla IV', 'Os vinte e sete cânones e a definição de fé (Terminus), na versão latina de Anastácio Bibliotecário', 'Cânones e definição', 'Concílio de Constantinopla IV', '28 de fevereiro de 870', 870, 'latim', 'la', 'Mansi, Sacrorum conciliorum collectio, t. XVI (Florença, 1771), col. 159-184', None, 'https://archive.org/details/sacrorumconcilio0016vari'),
    'eximiam-tuam': ('Eximiam Tuam', 'Sobre os erros de Anton Günther', 'Carta', 'Pio IX',
        '15 de junho de 1857', 1857, 'latim', 'la', 'Acta SS. D. N. Pii PP. IX (Roma, 1865), p. 165-168', None,
        'https://archive.org/details/actassdnpiippixe00romeuoft'),
    'gravissimas-inter': ('Gravissimas Inter', 'Sobre os erros de Jacó Froschhammer', 'Carta', 'Pio IX',
        '11 de dezembro de 1862', 1862, 'latim', 'la', 'Acta SS. D. N. Pii PP. IX (Roma, 1865), p. 219-225', None,
        'https://archive.org/details/actassdnpiippixe00romeuoft'),
    'inscrutabili-dei': ('Inscrutabili Dei Consilio', 'Sobre os males da sociedade', 'Carta encíclica', 'Leão XIII',
        '21 de abril de 1878', 1878, 'latim', 'la', 'ASS 10 (1877-78), p. 585-592', None,
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1877_10'),
    'post-obitum': ('Post Obitum', 'Sobre quarenta proposições de Rosmini', 'Decreto do Santo Ofício', 'Leão XIII',
        '14 de dezembro de 1887', 1887, 'latim', 'la', 'ASS 20 (1887-88), p. 397-410', None,
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1887_20'),
    'lux-veritatis': ('Lux Veritatis', 'Sobre o Concílio Ecumênico de Éfeso, no seu décimo quinto centenário', 'Carta encíclica', 'Pio XI',
        '25 de dezembro de 1931', 1931, 'latim', 'la', 'AAS 23 (1931), p. 493-517',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19311225_lux-veritatis.html',
        'https://www.vatican.va/archive/aas/documents/AAS-23-1931-ocr.pdf'),
    'arles-473': ('Concílio de Arles', 'A submissão do presbítero Lúcido sobre a predestinação',
        'Carta de submissão', 'Concílio de Arles', 'c. 473', 473, 'latim', 'la',
        'Engelbrecht, Fausti Reiensis opera (CSEL 21; Viena, 1891), p. 165-168', None,
        'https://archive.org/details/corpusscriptorum21fausuoft'),
    'friuli-796': ('Sínodo de Friuli', 'O símbolo de fé de Paulino de Aquileia',
        'Símbolo de fé', 'Sínodo de Friuli', '796 ou 797', 796, 'latim', 'la',
        'Werminghoff, Concilia aevi Karolini I (MGH, Concilia II, 1; Hannover, 1906), p. 177-190', None,
        'https://archive.org/details/conciliaaevikaro2pt1werm'),
    'toledo-xvi': ('Concílio de Toledo XVI', 'A profissão de fé dos Padres: a Trindade, as duas vontades de Cristo e a Igreja',
        'Profissão de fé', 'Concílio de Toledo XVI', '2 de maio de 693', 693, 'latim', 'la',
        'Mansi, t. XII (Florença, 1766), col. 64-68', None,
        'https://archive.org/details/sacrorumconcilio0012vari'),
    'singulari-quadam': ('Singulari quadam', 'Sobre o racionalismo, o indiferentismo e a salvação dos que ignoram a fé',
        'Alocução', 'Pio IX', '9 de dezembro de 1854', 1854, 'latim', 'la',
        'Acta SS. D. N. Pii PP. IX (Roma, 1865), p. 120-128', None,
        'https://archive.org/details/actassdnpiippix00piusgoog'),
    'nostis-et-nobiscum': ('Nostis et Nobiscum', 'Sobre o socialismo e o comunismo', 'Carta encíclica', 'Pio IX',
        '8 de dezembro de 1849', 1849, 'latim', 'la', 'Acta SS. D. N. Pii PP. IX (Roma, 1865), p. 50-69', None,
        'https://archive.org/details/actassdnpiippixe00romeuoft'),
    'commissum-divinitus': ('Commissum Divinitus', 'Sobre a Igreja e o Estado', 'Carta encíclica', 'Gregório XVI',
        '17 de maio de 1835', 1835, 'latim', 'la', 'vol. 2 (1901), n. XXIX, p. 32-36', None,
        'https://archive.org/details/actagregoriipapa0002vinc'),
    'militantis-ecclesiae': ('Militantis Ecclesiae', 'No terceiro centenário de São Pedro Canísio', 'Carta encíclica',
        'Leão XIII', '1º de agosto de 1897', 1897, 'latim', 'la', 'ASS 30 (1897-1898), p. 3-9',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_01081897_militantis-ecclesiae.html',
        'https://www.vatican.va/archive/ass/documents/ASS-30-1897-98-ocr.pdf'),
    'notre-charge-apostolique': ('Notre charge apostolique', 'Sobre o Sillon', 'Carta', 'São Pio X',
        '25 de agosto de 1910', 1910, 'francês', 'fr', 'AAS 2 (1910), p. 607-633', None,
        'https://www.vatican.va/archive/aas/documents/AAS-02-1910-ocr.pdf'),
    'ad-salutem': ('Ad Salutem Humani', 'No décimo quinto centenário da morte de Santo Agostinho', 'Carta encíclica',
        'Pio XI', '20 de abril de 1930', 1930, 'latim', 'la', 'AAS 22 (1930), p. 201-234',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19300420_ad-salutem-humani.html',
        'https://www.vatican.va/archive/aas/documents/AAS-22-1930-ocr.pdf'),
    'caritate-christi-compulsi': ('Caritate Christi Compulsi', 'Sobre a oração e a reparação diante da crise',
        'Carta encíclica', 'Pio XI', '3 de maio de 1932', 1932, 'latim', 'la', 'AAS 24 (1932), p. 177-194', None,
        'https://archive.org/details/sim_acta-apostolicae-sedis_1932-06-01_24_6'),
    'consulenti-tibi': ('Consulenti Tibi', 'Sobre a continência do clero, a penitência, a pena capital e o cânon da Escritura',
        'Carta', 'Santo Inocêncio I', '20 de fevereiro de 405', 405, 'latim', 'la',
        'Migne, Patrologia Latina, t. 20 (Paris, 1845), col. 495-502 (ep. 6)', None,
        'https://archive.org/details/patrologiaecursu20mign'),
    'braga-i': ('Concílio de Braga I', 'Os dezessete anatematismos contra os priscilianistas',
        'Anatematismos', 'Concílio de Braga I', '1º de maio de 561', 561, 'latim', 'la',
        'Migne, Patrologia Latina, t. 84 (Paris, 1850), col. 561-564', None,
        'https://archive.org/details/patrologiaecursu0084mign'),
    'zacarias-745': ('Sínodo de Roma (745)', 'As atas contra os hereges Aldeberto e Clemente',
        'Atas sinodais', 'Sínodo de Roma', '25 de outubro de 745', 745, 'latim', 'la',
        'Mansi, t. 12 (Florença, 1766), «Concilium Romanum II», col. 384 (série intercalada, com letras)', None,
        'https://archive.org/details/sacrorumconcilio0012vari'),
    'reims-1148': ('Concílio de Reims (1148)', 'A profissão de fé contra Gilberto Porretano',
        'Símbolo de fé', 'Concílio de Reims', 'março de 1148', 1148, 'latim', 'la',
        'Mansi, t. 21 (Veneza, 1776), «Concilium Remense», col. 712-713', None,
        'https://archive.org/details/sacrorumconcilio0021joan'),
    'ne-super-his': ('Ne super his', 'A retratação de João XXII sobre a visão de Deus das almas separadas',
        'Bula', 'João XXII', '3 de dezembro de 1334', 1334, 'latim', 'la',
        'Raynaldi, Annales ecclesiastici, ed. Theiner, t. 25 (Bar-le-Duc, 1872), ano 1334, nn. 35-37, p. 15-16', None,
        'https://archive.org/details/annalesecclesias25barouoft'),
    'autrecourt': ('Nicolau de Autrecourt', 'Os artigos retratados por Nicolau de Autrecourt', 'Sentença',
        'Clemente VI', 'antes de 19 de maio de 1346', 1346, 'latim', 'la',
        'Chartularium Universitatis Parisiensis, t. II (Paris, 1891), n. 1124, p. 576-586', None,
        'https://archive.org/details/chartulariumuniv02univuoft'),
    'proposicoes-laxistas-1679': ('Proposições laxistas condenadas',
        'Decreto do Santo Ofício contra sessenta e cinco proposições de moral laxista',
        'Decreto do Santo Ofício', 'Inocêncio XI', '2 de março de 1679', 1679, 'latim', 'la',
        'Bullarium Romanum, t. XIX (Turim, 1870), const. LIV, p. 445-449', None,
        'https://archive.org/details/bullariumromanum0019aloy'),
    'caelestis-pastor': ('Caelestis Pastor', 'Condenação de sessenta e oito proposições de Miguel de Molinos', 'Constituição apostólica',
        'Inocêncio XI', '20 de novembro de 1687', 1687, 'latim', 'la',
        'Bullarium Romanum, t. XIX (Turim, 1870), const. CXCI, p. 774-782', None,
        'https://archive.org/details/bullarumdiplomat19cath'),
    'proposicoes-jansenistas-1690': ('Proposições jansenistas (1690)', 'Condenação de trinta e uma proposições jansenistas',
        'Decreto do Santo Ofício', 'Alexandre VIII', '7 de dezembro de 1690', 1690, 'latim', 'la',
        'Bullarium Romanum, t. XX (Turim, 1870), const. XXXVI, p. 158-160', None,
        'https://archive.org/details/bullarumdiplomat20cath'),
    'cum-alias': ('Cum Alias', 'Condenação do livro de Fénelon sobre as máximas dos santos', 'Breve',
        'Inocêncio XII', '12 de março de 1699', 1699, 'latim', 'la',
        'Bullarium Romanum, t. XX (Turim, 1870), const. CLXXVII, p. 870-872', None,
        'https://archive.org/details/bullarumdiplomat20cath'),
    'toledo-iv-633': ('Concílio de Toledo IV', 'A profissão de fé do concílio de 633, aberto por Santo Isidoro de Sevilha',
        'Profissão de fé', 'Concílio de Toledo IV', '5 de dezembro de 633', 633, 'latim', 'la',
        'Migne, Patrologia Latina, t. 84 (Paris, 1850), col. 365-366', None,
        'https://archive.org/details/patrologiaecursu0084mign'),
    'toledo-vi-638': ('Concílio de Toledo VI', 'A profissão de fé do concílio de 638, sob o rei Chintila',
        'Profissão de fé', 'Concílio de Toledo VI', '5 de janeiro de 638', 638, 'latim', 'la',
        'Migne, Patrologia Latina, t. 84 (Paris, 1850), col. 400-402', None,
        'https://archive.org/details/patrologiaecursu0084mign'),
    'dionisio-262': ('Carta a Dionísio de Alexandria', 'Contra os sabelianos e os triteístas',
        'Carta', 'São Dionísio', 'c. 262', 262, 'grego', 'grc',
        'Atanásio, Sobre os decretos do sínodo de Niceia, 26 (Migne, PG 25, col. 461-465)', None,
        'https://archive.org/details/gri_33125011205750'),
    'comissao-biblica-1905': ('Respostas da Comissão Bíblica de 1905', 'Citações implícitas e narrações só na aparência históricas',
        'Respostas da Pontifícia Comissão Bíblica', 'São Pio X',
        '13 de fevereiro e 23 de junho de 1905', 1905, 'latim', 'la',
        'ASS 37 (1904-1905), p. 666, e ASS 38 (1905-1906), p. 124-125', None,
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1904-1905_37'),
    'constanca-wyclif-hus': ('Concílio de Constança', 'Os artigos condenados de Wyclif e de Hus, com as sentenças',
        'Sentenças e artigos condenados', 'Concílio de Constança', '4 de maio e 6 de julho de 1415', 1415, 'latim', 'la',
        'Mansi, t. 27 (Veneza, 1784), col. 632-636 e 752-756', None,
        'https://archive.org/details/sacrorumconcilio0027joan'),
    'inter-cunctas': ('Inter cunctas', 'Aos suspeitos de wiclefismo e hussitismo: as perguntas do interrogatório', 'Bula',
        'Martinho V', '22 de fevereiro de 1418', 1418, 'latim', 'la',
        'Bullarium Romanum, t. IV (Turim, 1859), p. 665-677', None,
        'https://archive.org/details/BR-Tomo-04'),
    'bautain-1840': ('As teses subscritas por Bautain (1840)',
        'As seis teses sobre a razão e a fé que Louis-Eugène Bautain subscreveu',
        'Teses subscritas', 'Louis-Eugène Bautain', '8 de setembro de 1840', 1840, 'latim', 'la',
        'Denzinger, Enchiridion symbolorum, 9ª ed. (Würzburgo, 1900), n. CXXIV, p. 352', None,
        'https://archive.org/details/enchiridionsymbo00denz_0'),
    'bonnetty-1855': ('As teses subscritas por Bonnetty (1855)',
        'As quatro teses sobre a razão e a fé que a Congregação do Índice propôs a Augustin Bonnetty',
        'Teses e decreto do Índice', 'Congregação do Índice', '11 de junho de 1855', 1855, 'latim', 'la',
        'Denzinger, Enchiridion symbolorum, 9ª ed. (Würzburgo, 1900), n. CXXX, p. 360', None,
        'https://archive.org/details/enchiridionsymbo00denz_0'),
    'ontologismo-1861': ('Propositiones reprobatae circa ontologismum', 'Sobre o ontologismo e o modo de explicar a criação',
        'Decreto do Santo Ofício', 'Pio IX',
        '18 de setembro de 1861', 1861, 'latim', 'la', 'ASS 3 (1867), p. 204-205', None,
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1867_3'),
    'ciencia-alma-cristo-1918': ('Circa quasdam propositiones de scientia animae Christi', 'Sobre a ciência da alma de Cristo',
        'Decreto do Santo Ofício', 'Bento XV',
        '5 de junho de 1918', 1918, 'latim', 'la', 'AAS 10 (1918), p. 282', None,
        None),
    'berengario': ('Juramentos de Berengário de Tours', 'A presença real na eucaristia: as profissões de fé de Berengário',
        'Juramentos', 'Nicolau II e Gregório VII', '1059 e 1079', 1059, 'latim', 'la',
        'Mansi, t. 19 (Veneza, 1774), col. 900, e t. 20 (Veneza, 1775), col. 524', None,
        'https://archive.org/details/sacrorumconcilio0019joan'),
    'congratulamur-vehementer': ('Congratulamur vehementer', 'A carta a Pedro de Antioquia: o primado romano e a profissão de fé',
        'Carta', 'Leão IX', '13 de abril de 1053', 1053, 'latim', 'la',
        'Migne, Patrologia Latina, t. 143 (Paris, 1853), col. 769-773; Mansi, t. 19 (Veneza, 1774), col. 660-664', None,
        'https://archive.org/details/patrologiaecur143mign'),
    'maiores-ecclesiae': ('Maiores Ecclesiae Causas', 'Sobre o batismo das crianças e o caráter sacramental', 'Carta',
        'Inocêncio III', 'fins de 1201', 1201, 'latim', 'la',
        'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Decretais de Gregório IX, X 3.42.3, col. 644-646',
        None, 'https://archive.org/details/BD1141952'),
    'cum-marthae': ('Cum Marthae Circa', 'Sobre a forma da Eucaristia: o «mistério da fé», a água no cálice e a oração por São Leão',
        'Carta', 'Inocêncio III', '29 de novembro de 1202', 1202, 'latim', 'la',
        'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Decretais de Gregório IX, X 3.41.6, col. 637-640',
        None, 'https://archive.org/details/BD1141952'),
    'unigenitus-1343': ('Unigenitus Dei Filius', 'Sobre o tesouro da Igreja e as indulgências do Jubileu', 'Bula',
                        'Clemente VI', '27 de janeiro de 1343', 1343, 'latim', 'la',
                        'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Extravagantes communes V,9,2, col. 1304-1306',
                        None, 'https://archive.org/details/BD1141952'),
    'execrabilis': ('Execrabilis', 'Contra a apelação do Papa ao concílio', 'Bula', 'Pio II',
                    '18 de janeiro de 1460', 1460, 'latim', 'la',
                    'Bullarium Romanum, ed. Cherubini, t. III, p. 97-98', None,
                    'https://la.wikisource.org/wiki/Execrabilis'),
    'ex-omnibus-afflictionibus': ('Ex omnibus afflictionibus', 'Condenação de setenta e nove proposições de Miguel Baio', 'Bula', 'Pio V',
        '1.º de outubro de 1567', 1567, 'latim', 'la',
        'Baio, Opera (Colônia, 1696), «Baiana», p. 49-58; Denzinger, Enchiridion (1911), n. 1001-1080', None,
        'https://archive.org/details/bub_gb_otOQfLpDWtsC'),
    'ad-sanctam-beati-petri': ('Ad Sanctam Beati Petri Sedem', 'Confirmação da condenação das cinco proposições de Jansênio',
        'Constituição apostólica', 'Alexandre VII', '16 de outubro de 1656', 1656, 'latim', 'la',
        'Bullarium Romanum, t. XVI (Turim, 1869), const. CXXXVIII, p. 245-247', None,
        'https://archive.org/details/bullarumdiplomat16cath'),
    'regiminis-apostolici': ('Regiminis Apostolici', 'Fórmula de submissão contra as cinco proposições de Jansênio',
        'Constituição apostólica', 'Alexandre VII', '15 de fevereiro de 1665', 1665, 'latim', 'la',
        'Bullarium Romanum, t. XVII (Turim, 1870), const. DIV, p. 335-337', None,
        'https://archive.org/details/bullarumdiplomat17cath'),
    'proposicoes-laxistas-1665': ('Proposições laxistas',
        'As 45 proposições de moral laxista condenadas por Alexandre VII em 1665 e 1666',
        'Decretos do Santo Ofício', 'Alexandre VII', '24 de setembro de 1665 e 18 de março de 1666', 1665,
        'latim', 'la',
        'Denzinger, Enchiridion symbolorum, 9ª ed. (Würzburgo, 1900), n. XCII, p. 254-257', None,
        'https://archive.org/details/enchiridionsymbo00denz_0'),
    'comissao-biblica-1906': ('Resposta da Comissão Bíblica de 1906',
 'A autenticidade mosaica do Pentateuco',
 'Resposta da Pontifícia Comissão Bíblica',
 'São Pio X',
 '27 de junho de 1906',
 1906,
 'latim',
 'la',
 'ASS 39 (1906), p. 377-378',
 None,
 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1906_39'),
    'comissao-biblica-1907': ('Resposta da Comissão Bíblica de 1907',
 'O autor e a verdade histórica do quarto Evangelho',
 'Resposta da Pontifícia Comissão Bíblica',
 'São Pio X',
 '29 de maio de 1907',
 1907,
 'latim',
 'la',
 'ASS 40 (1907), p. 383-384',
 None,
 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1907_40'),
    'comissao-biblica-1908': ('O livro de Isaías', 'Sobre o caráter e o autor do livro de Isaías',
        'Resposta da Pontifícia Comissão Bíblica', 'São Pio X',
        '29 de junho de 1908', 1908, 'latim', 'la', 'ASS 41 (1908), p. 613-614', None,
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1908_41'),
    'comissao-biblica-1911': ('O Evangelho segundo Mateus', 'Sobre o autor, a data e a verdade histórica do Evangelho segundo Mateus',
        'Resposta da Pontifícia Comissão Bíblica', 'São Pio X',
        '19 de junho de 1911', 1911, 'latim', 'la', 'AAS 3 (1911), p. 294-296', None,
        'https://www.vatican.va/archive/aas/documents/AAS-03-1911-ocr.pdf'),
    'comissao-biblica-1912': ('Respostas da Comissão Bíblica de 1912', 'Marcos e Lucas; a questão sinótica',
        'Respostas da Pontifícia Comissão Bíblica', 'São Pio X',
        '26 de junho de 1912', 1912, 'latim', 'la',
        'AAS 4 (1912), p. 463-465', None,
        'https://archive.org/details/sim_acta-apostolicae-sedis_acta-apostolicae-sedis_1912-07-01_4_12'),
    'espiritismo-1917': ('De spiritismo', 'O espiritismo',
        'Resposta do Santo Ofício', 'Bento XV',
        '24 de abril de 1917', 1917, 'latim', 'la', 'AAS 9 (1917), p. 268', None,
        None),
    'teosofismo-1919': ('Dubium de theosophismo', 'O teosofismo',
        'Decreto do Santo Ofício', 'Bento XV',
        '16 de julho de 1919', 1919, 'latim', 'la', 'AAS 11 (1919), p. 317', None,
        None),
    'inter-praecipuas': ('Inter Praecipuas', 'Contra as sociedades bíblicas', 'Carta encíclica', 'Gregório XVI',
        '8 de maio de 1844', 1844, 'latim', 'la', 'vol. 3 (1901), n. CCLXXVII, p. 332-336', None,
        'https://archive.org/details/actagregoriipapa0003vinc'),
    'iam-vos-omnes': ('Iam Vos Omnes', 'Aos protestantes e demais acatólicos, por ocasião do Concílio do Vaticano',
        'Carta apostólica', 'Pio IX', '13 de setembro de 1868', 1868, 'latim', 'la', 'ASS 4 (1868), p. 131-135', None,
        'https://www.vatican.va/archive/ass/documents/ASS-04-1868-ocr.pdf'),
    'arcano-divinae-providentiae': ('Arcano Divinae Providentiae',
        'Aos bispos orientais separados de Roma, convidando-os ao Concílio do Vaticano',
        'Carta apostólica', 'Pio IX', '8 de setembro de 1868', 1868, 'latim', 'la', 'ASS 4 (1868), p. 129-131', None,
        'https://www.vatican.va/archive/ass/documents/ASS-04-1868-ocr.pdf'),
    'nuper-ad-nos': ('Nuper ad Nos', 'Sobre o Patriarca dos maronitas e a profissão de fé prescrita aos orientais',
        'Constituição apostólica', 'Bento XIV', '16 de março de 1743', 1743, 'latim', 'la',
        'Bullarium, t. I (Veneza, 1754), const. LXXVIII, p. 155-158', None,
        'https://archive.org/details/bub_gb_tcu6AnCfsqsC'),
    'comma-joanino-1897': ('De authenticitate textus s. Ioannis epist. I, c. 5, vers. 7', 'O _comma_ joanino (1Jo 5,7)',
        'Resposta do Santo Ofício', 'Leão XIII',
        '12 de janeiro de 1897', 1897, 'latim', 'la', 'ASS 29 (1896-1897), p. 637', None,
        None),
    'flaviano-448': ('Sínodo de Constantinopla (448)', 'A fórmula de união e a fala de Flaviano', 'Ata do sínodo',
        'Sínodo de Constantinopla', '22 de novembro de 448', 448, 'grego', 'grc',
        'Mansi, Sacrorum conciliorum collectio, t. VI (Florença, 1761), col. 733-737', None,
        'https://archive.org/details/sacrorumconcilio0006joan'),
    'sollicitudo-omnium-ecclesiarum': ('Sollicitudo omnium Ecclesiarum',
        'Sobre a Imaculada Conceição da Virgem Maria',
        'Constituição apostólica',
        'Alexandre VII',
        '8 de dezembro de 1661',
        1661,
        'latim',
        'la',
        'Bullarium Romanum, t. XVI (Turim, 1869), const. CCCLXVI, p. 739-742',
        None,
        'https://archive.org/details/bullarumdiplomat16cath'),
    'vineam-domini': ('Vineam Domini Sabaoth',
        'Contra o «silêncio obsequioso» dos jansenistas',
        'Constituição apostólica',
        'Clemente XI',
        '16 de julho de 1705',
        1705,
        'latim',
        'la',
        'Bullarium Romanum, t. XXI (Turim, 1871), const. LXXVI, p. 233-236',
        None,
        'https://archive.org/details/bullarumdiplomat21cath'),
    'ubi-primum-1824': ('Ubi Primum', 'Sobre o indiferentismo e as sociedades bíblicas', 'Carta encíclica', 'Leão XII',
        '5 de maio de 1824', 1824, 'latim', 'la', 'Bullarii Romani continuatio, t. VIII (Prato, 1854), const. XXX, p. 53-57', None,
        'https://archive.org/details/bub_gb_LyRTtyaBPxoC'),
    'traditi-humilitati': ('Traditi Humilitati', 'Primeira encíclica de Pio VIII', 'Carta encíclica', 'Pio VIII',
        '24 de maio de 1829', 1829, 'latim', 'la', 'Bullarii Romani continuatio, t. IX (Prato, 1856), const. XVII, p. 25-29', None,
        'https://archive.org/details/bub_gb_HesOxVqHSV4C'),
    'super-soliditate': ('Super Soliditate Petrae', 'Contra o livro de Eybel sobre o papa', 'Breve', 'Pio VI',
        '28 de novembro de 1786', 1786, 'latim', 'la',
        'Bullarii Romani continuatio, t. VII (Roma, 1845), const. DCXXVIII, p. 671-677', None,
        'https://archive.org/details/BRC-Tomo-07'),
    'trento-sessao-5': ('Concílio de Trento, Sessão V', 'Sobre o pecado original',
        'Decretos', 'Concílio de Trento', '17 de junho de 1546', 1546, 'latim', 'la',
        'Canones et decreta (Roma, 1564), p. 23-25', None,
        'https://archive.org/details/bub_gb_r8JnbonCTFwC'),
    'trento-sessao-7': ('Concílio de Trento, Sessão VII', 'Sobre os sacramentos em geral, o batismo e a confirmação',
        'Decretos', 'Concílio de Trento', '3 de março de 1547', 1547, 'latim', 'la',
        'Canones et decreta (Roma, 1564), fol. 21r-23r', None,
        'https://archive.org/details/gri_canonesetdec00coun'),
    'cum-dudum': ('Cum dudum', 'Os erros atribuídos aos armênios', 'Libelo',
                  'Bento XII', '1º de agosto de 1341', 1341, 'latim', 'la',
                  'Raynaldi, Annales ecclesiastici, ed. Theiner, t. 25 (Bar-le-Duc, 1872), ano 1341, nn. 48-69, p. 248-266', None,
                  'https://archive.org/details/annalesecclesias25barouoft'),
    'agatao-680': ('Consideranti mihi', 'Carta aos imperadores sobre as duas vontades e as duas operações de Cristo',
        'Carta dogmática', 'Santo Agatão', '27 de março de 680', 680, 'latim', 'la',
        'Patrologia Latina, vol. 87 (Paris, 1851), Agatão, ep. 1, col. 1161-1214', None,
        'https://archive.org/details/patrologiaecursu0087mign'),
    'fideli-ac-devota': (
        'Fideli ac devota',
        'A processão do Espírito Santo do Pai e do Filho, como de um só princípio',
        'Constituição', 'Concílio de Lyon II', '1274 (publicada em 1º de novembro de 1274)', 1274, 'latim', 'la',
        'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Liber Sextus I,1, col. 937', None,
        'https://archive.org/details/BD1141952'),
    'super-quibusdam': ('Super quibusdam', 'Perguntas ao católicos dos armênios sobre o primado, a fé e os sacramentos', 'Carta',
                        'Clemente VI', '29 de setembro de 1351', 1351, 'latim', 'la',
                        'Raynaldi, Annales ecclesiastici, ed. Theiner, t. 25 (Bar-le-Duc, 1872), ano 1351, nn. 2-17, p. 502-509', None,
                        'https://archive.org/details/annalesecclesias25barouoft'),
    'grave-nimis': ('Grave Nimis', 'Sobre as acusações de heresia na questão da Conceição da Virgem Maria',
        'Constituição apostólica', 'Sisto IV', '4 de setembro de 1483', 1483, 'latim', 'la',
        'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Extravagantes communes III,12,2, col. 1285-1286',
        None, 'https://archive.org/details/BD1141952'),
    'cum-postquam': ('Cum Postquam', 'Sobre as indulgências', 'Decretal', 'Leão X',
        '9 de novembro de 1518', 1518, 'latim', 'la',
        'Tomus primus omnium operum D. Martini Lutheri (Jena, 1612), fol. 178r-v', None,
        'https://archive.org/details/bub_gb_f9jqMJXoWd4C'),
    'summo-iugiter': ('Summo Iugiter Studio', 'Sobre os matrimônios mistos', 'Carta encíclica', 'Gregório XVI',
        '27 de maio de 1832', 1832, 'latim', 'la', 'vol. 1 (1901), n. CXXXVIII, p. 140-142', None,
        'https://archive.org/details/actagregoriipapa0001vinc'),
    'tametsi-futura': ('Tametsi Futura Prospicientibus', 'Sobre Jesus Cristo Redentor', 'Carta encíclica', 'Leão XIII',
        '1º de novembro de 1900', 1900, 'latim', 'la', 'ASS 33 (1900-1901), p. 273-285',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_01111900_tametsi-futura-prospicientibus.html',
        'https://www.vatican.va/archive/ass/documents/ASS-33-1900-1-ocr.pdf'),
    'octobri-mense': ('Octobri Mense', 'Sobre o Rosário', 'Carta encíclica', 'Leão XIII',
        '22 de setembro de 1891', 1891, 'latim', 'la', 'ASS 24 (1891-1892), p. 193-203',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_22091891_octobri-mense.html',
        'https://www.vatican.va/archive/ass/documents/ASS-24-1891-92-ocr.pdf'),
    'dall-alto': ('Dall’alto dell’Apostolico seggio', 'Sobre a maçonaria na Itália', 'Carta encíclica', 'Leão XIII',
        '15 de outubro de 1890', 1890, 'italiano', 'it', 'ASS 23 (1890-1891), p. 193-206',
        'https://www.vatican.va/content/leo-xiii/it/encyclicals/documents/hf_l-xiii_enc_18901015_apostolico-seggio.html',
        'https://www.vatican.va/archive/ass/documents/ASS-23-1890-91-ocr.pdf'),
    'auspicato-concessum': ('Auspicato Concessum', 'Sobre São Francisco de Assis e a Ordem Terceira', 'Carta encíclica',
        'Leão XIII', '17 de setembro de 1882', 1882, 'latim', 'la', 'ASS 15 (1882), p. 145-153', None,
        'https://www.vatican.va/archive/ass/documents/ASS-15-1882-ocr.pdf'),
    'grande-munus': ('Grande Munus', 'Sobre os santos Cirilo e Metódio', 'Carta encíclica', 'Leão XIII',
        '30 de setembro de 1880', 1880, 'latim', 'la', 'ASS 13 (1880), p. 145-153',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_30091880_grande-munus.html',
        'https://www.vatican.va/archive/ass/documents/ASS-13-1880-ocr.pdf'),
    'communium-rerum': ('Communium Rerum', 'No oitavo centenário da morte de Santo Anselmo', 'Carta encíclica',
        'São Pio X', '21 de abril de 1909', 1909, 'latim', 'la', 'AAS 1 (1909), p. 333-388', None,
        'https://archive.org/details/sim_acta-apostolicae-sedis_1909-04-21_1_8'),
    'editae-saepe': ('Editae Saepe', 'Sobre São Carlos Borromeu', 'Carta encíclica', 'São Pio X',
        '26 de maio de 1910', 1910, 'latim', 'la', 'AAS 2 (1910), p. 357-380',
        'https://www.vatican.va/content/pius-x/la/encyclicals/documents/hf_p-x_enc_26051910_editae-saepe.html',
        'https://www.vatican.va/archive/aas/documents/AAS-02-1910-ocr.pdf'),
    # motu proprio; o site da Santa Sé não o tem: base no PDF das AAS (url do texto: None), conferido no microfilme
    'doctoris-angelici': ('Doctoris Angelici', 'Sobre o estudo da doutrina de Santo Tomás de Aquino nas escolas católicas',
        'Motu proprio', 'São Pio X', '29 de junho de 1914', 1914, 'latim', 'la', 'AAS 6 (1914), p. 336-341', None,
        'https://www.vatican.va/archive/aas/documents/AAS-06-1914-ocr.pdf'),
    'teses-tomistas-1914': ('As vinte e quatro teses tomistas', 'Os princípios maiores de Santo Tomás na filosofia',
        'Decreto da Sagrada Congregação dos Estudos', 'São Pio X',
        '27 de julho de 1914', 1914, 'latim', 'la', 'AAS 6 (1914), p. 383-386', None,
        None),
    'in-praeclara-summorum': ('In Praeclara Summorum', 'Sobre Dante Alighieri, no sexto centenário da sua morte',
        'Carta encíclica', 'Bento XV', '30 de abril de 1921', 1921, 'latim', 'la', 'AAS 13 (1921), p. 209-217',
        'https://www.vatican.va/content/benedict-xv/la/encyclicals/documents/hf_ben-xv_enc_30041921_in-praeclara-summorum.html',
        'https://www.vatican.va/archive/aas/documents/AAS-13-1921-ocr.pdf'),
    'rerum-orientalium': ('Rerum Orientalium', 'Sobre a promoção dos estudos orientais', 'Carta encíclica', 'Pio XI',
        '8 de setembro de 1928', 1928, 'latim', 'la', 'AAS 20 (1928), p. 277-288',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19280908_rerum-orientalium.html',
        'https://www.vatican.va/archive/aas/documents/AAS-20-1928-ocr.pdf'),
    'exeunte-iam-anno': ('Exeunte iam anno', 'Sobre a vida cristã', 'Carta encíclica', 'Leão XIII',
        '25 de dezembro de 1888', 1888, 'latim', 'la', 'ASS 21 (1888), p. 323-334',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_25121888_exeunte-iam-anno.html',
        'https://www.vatican.va/archive/ass/documents/ASS-21-1888-ocr.pdf'),
    'pastoralis-officii': ('Pastoralis Officii', 'Sobre o duelo', 'Carta encíclica', 'Leão XIII',
        '12 de setembro de 1891', 1891, 'latim', 'la', 'ASS 24 (1891-1892), p. 203-207',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_12091891_pastoralis-officii.html',
        'https://www.vatican.va/archive/ass/documents/ASS-24-1891-92-ocr.pdf'),
    'magnae-dei-matris': ('Magnae Dei Matris', 'Sobre o Rosário', 'Carta encíclica', 'Leão XIII',
        '8 de setembro de 1892', 1892, 'latim', 'la', 'ASS 25 (1892-1893), p. 139-148',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_08091892_magnae-dei-matris.html',
        'https://www.vatican.va/archive/ass/documents/ASS-25-1892-93-ocr.pdf'),
    'laetitiae-sanctae': ('Laetitiae Sanctae', 'Sobre o Rosário', 'Carta encíclica', 'Leão XIII',
        '8 de setembro de 1893', 1893, 'latim', 'la', 'ASS 26 (1893-1894), p. 193-199',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_08091893_laetitiae-sanctae.html',
        'https://www.vatican.va/archive/ass/documents/ASS-26-1893-94-ocr.pdf'),
    'iucunda-semper': ('Iucunda Semper Expectatione', 'Sobre o Rosário', 'Carta encíclica', 'Leão XIII',
        '8 de setembro de 1894', 1894, 'latim', 'la', 'ASS 27 (1894-1895), p. 177-184',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_08091894_iucunda-semper-expectatione.html',
        'https://www.vatican.va/archive/ass/documents/ASS-27-1894-95-ocr.pdf'),
    'adiutricem': ('Adiutricem Populi', 'Sobre o Rosário e a unidade cristã', 'Carta encíclica', 'Leão XIII',
        '5 de setembro de 1895', 1895, 'latim', 'la', 'ASS 28 (1895-1896), p. 129-136',
        None,
        'https://www.vatican.va/archive/ass/documents/ASS-28-1895-96-ocr.pdf'),
    'depuis-le-jour': ('Depuis le jour', 'Aos bispos e ao clero da França, sobre a formação do clero', 'Carta encíclica',
        'Leão XIII', '8 de setembro de 1899', 1899, 'francês', 'fr', 'ASS 32 (1899-1900), p. 193-213',
        'https://www.vatican.va/content/leo-xiii/fr/encyclicals/documents/hf_l-xiii_enc_08091899_depuis-le-jour.html',
        'https://www.vatican.va/archive/ass/documents/ASS-32-1899-900-ocr.pdf'),
    'iucunda-sane': ('Iucunda Sane', 'No décimo terceiro centenário da morte de São Gregório Magno', 'Carta encíclica',
        'São Pio X', '12 de março de 1904', 1904, 'latim', 'la', 'ASS 36 (1903-1904), p. 513-529',
        'https://www.vatican.va/content/pius-x/la/encyclicals/documents/hf_p-x_enc_12031904_iucunda-sane.html',
        'https://www.vatican.va/archive/ass/documents/ASS-36-1903-4-ocr.pdf'),
    'il-fermo-proposito': ('Il fermo proposito', 'Sobre a ação católica na Itália', 'Carta encíclica', 'São Pio X',
        '11 de junho de 1905', 1905, 'italiano', 'it', 'ASS 37 (1904-1905), p. 741-767',
        'https://www.vatican.va/content/pius-x/it/encyclicals/documents/hf_p-x_enc_11061905_il-fermo-proposito.html',
        'https://www.vatican.va/archive/ass/documents/ASS-37-1904-5-ocr.pdf'),
    'gravissimo-officii': ('Gravissimo Officii Munere', 'Sobre as associações cultuais da lei francesa', 'Carta encíclica', 'São Pio X',
        '10 de agosto de 1906', 1906, 'latim', 'la', 'ASS 39 (1906), p. 385-390',
        'https://www.vatican.va/content/pius-x/la/encyclicals/documents/hf_p-x_enc_10081906_gravissimo-officii-munere.html',
        'https://www.vatican.va/archive/ass/documents/ASS-39-1906-ocr.pdf'),
    'haerent-animo': ('Haerent Animo', 'Sobre a santidade da vida sacerdotal', 'Exortação apostólica', 'São Pio X',
        '4 de agosto de 1908', 1908, 'latim', 'la', 'ASS 41 (1908), p. 555-577',
        'https://www.vatican.va/content/pius-x/la/apost_exhortations/documents/hf_p-x_exh_19080804_haerent-animo.html',
        'https://www.vatican.va/archive/ass/documents/ASS-41-1908-ocr.pdf'),
    'principi-apostolorum-petro': ('Principi Apostolorum Petro', 'Sobre Santo Efrém, o Sírio, proclamado Doutor da Igreja',
        'Carta encíclica', 'Bento XV', '5 de outubro de 1920', 1920, 'latim', 'la', 'AAS 12 (1920), p. 457-471',
        'https://www.vatican.va/content/benedict-xv/la/encyclicals/documents/hf_ben-xv_enc_05101920_principi-apostolorum-petro.html',
        'https://www.vatican.va/archive/aas/documents/AAS-12-1920-ocr.pdf'),
    'sacra-propediem': ('Sacra Propediem', 'Sobre a Ordem Terceira de São Francisco, no sétimo centenário da sua fundação',
        'Carta encíclica', 'Bento XV', '6 de janeiro de 1921', 1921, 'latim', 'la', 'AAS 13 (1921), p. 33-41', None,
        'https://www.vatican.va/archive/aas/documents/AAS-13-1921-ocr.pdf'),
    'fausto-appetente-die': ('Fausto Appetente Die', 'Sobre São Domingos, no sétimo centenário da sua morte',
        'Carta encíclica', 'Bento XV', '29 de junho de 1921', 1921, 'latim', 'la', 'AAS 13 (1921), p. 329-335',
        None,
        'https://www.vatican.va/archive/aas/documents/AAS-13-1921-ocr.pdf'),
    'rerum-omnium-perturbationem': ('Rerum Omnium Perturbationem', 'Sobre São Francisco de Sales', 'Carta encíclica', 'Pio XI',
        '26 de janeiro de 1923', 1923, 'latim', 'la', 'AAS 15 (1923), p. 49-63',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_26011923_rerum-omnium-perturbationem.html',
        'https://www.vatican.va/archive/aas/documents/AAS-15-1923-ocr.pdf'),
    'ecclesiam-dei': ('Ecclesiam Dei', 'No terceiro centenário do martírio de São Josafá', 'Carta encíclica', 'Pio XI',
        '12 de novembro de 1923', 1923, 'latim', 'la', 'AAS 15 (1923), p. 573-582',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19231112_ecclesiam-dei.html',
        'https://www.vatican.va/archive/aas/documents/AAS-15-1923-ocr.pdf'),
    'rite-expiatis': ('Rite Expiatis', 'Sobre São Francisco de Assis', 'Carta encíclica', 'Pio XI',
        '30 de abril de 1926', 1926, 'latim', 'la', 'AAS 18 (1926), p. 153-175',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19260430_rite-expiatis.html',
        'https://www.vatican.va/archive/aas/documents/AAS-18-1926-ocr.pdf'),
    'mens-nostra': ('Mens Nostra', 'Sobre os Exercícios Espirituais', 'Carta encíclica', 'Pio XI',
        '20 de dezembro de 1929', 1929, 'latim', 'la', 'AAS 21 (1929), p. 689-706',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19291220_mens-nostra.html',
        'https://www.vatican.va/archive/aas/documents/AAS-21-1929-ocr.pdf'),
    'nova-impendet': ('Nova Impendet', 'Sobre a crise econômica, a falta de trabalho e a corrida aos armamentos',
        'Carta encíclica', 'Pio XI', '2 de outubro de 1931', 1931, 'latim', 'la', 'AAS 23 (1931), p. 393-397',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19311002_nova-impendet.html',
        'https://www.vatican.va/archive/aas/documents/AAS-23-1931-ocr.pdf'),
    'ingravescentibus-malis': ('Ingravescentibus Malis', 'Sobre o santo Rosário', 'Carta encíclica', 'Pio XI',
        '29 de setembro de 1937', 1937, 'latim', 'la', 'AAS 29 (1937), p. 373-380',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19370929_ingravescentibus-malis.html',
        'https://www.vatican.va/archive/aas/documents/AAS-29-1937-ocr.pdf'),
    'dum-acerbissimas': ('Dum Acerbissimas', 'Condenação das obras de Georg Hermes', 'Breve', 'Gregório XVI',
        '26 de setembro de 1835', 1835, 'latim', 'la', 'vol. 2 (1901), n. LXIX, p. 85-87', None,
        'https://archive.org/details/actagregoriipapa0002vinc'),
    'inter-sodalicia': ('Inter Sodalicia', 'Indulgências ao Sodalício de Nossa Senhora da Boa Morte', 'Carta apostólica',
        'Bento XV', '22 de março de 1918', 1918, 'latim', 'la', 'AAS 10 (1918), p. 181-185', None,
        'https://archive.org/details/sim_acta-apostolicae-sedis_1918-05-01_10_5'),
    'cum-quorumdam': ('Cum quorumdam hominum', 'Contra os antitrinitários', 'Constituição apostólica', 'Paulo IV',
                      '7 de agosto de 1555', 1555, 'latim', 'la',
                      'Bullarium Romanum, ed. de Turim, t. VI, p. 500-502', None,
                      'https://archive.org/details/bullarumdiplomat06cath'),
    'cum-sicut-accepimus': ('Cum sicut accepimus', 'Erros de Zanino de Solcia', 'Carta', 'Pio II',
                            '14 de novembro de 1459', 1459, 'latim', 'la',
                            'Raynaldus, Annales ecclesiastici, ano 1459, n. 31 (ed. Baronius-Theiner, t. XXIX, p. 192-193)', None,
                            'https://archive.org/details/annalesecclesias29barouoft'),
    'licet-ea-quae': ('Licet ea quae', 'Condenação dos erros de Pedro de Osma sobre a confissão', 'Bula', 'Sisto IV',
        '9 de agosto de 1479', 1479, 'latim', 'la',
        'Bullarium Romanum, t. V (Turim, 1860), const. XIX de Sisto IV, p. 263-266', None,
        'https://archive.org/details/bullarumdiplomat0005ssdn'),
    'formula-de-auxiliis': ('Fórmula de Auxiliis', 'Sobre as disputas de auxiliis', 'Fórmula', 'Paulo V',
        '5 de setembro de 1607', 1607, 'latim', 'la',
        'Denzinger, Enchiridion symbolorum (Herder, 1900), n. 964', None,
        'https://archive.org/details/enchiridionsymbo00denz_0'),
    'pastorale-officium': ('Pastorale officium', 'Contra a escravização dos índios', 'Breve', 'Paulo III',
        '29 de maio de 1537', 1537, 'latim', 'la',
        'Hernáez, Colección de bulas (Bruxelas, 1879), t. I, p. 101-102', None,
        'https://archive.org/details/afz1341.0001.001.umich.edu'),
    'regimini-universalis': ('Regimini Universalis', 'Sobre o contrato de censo', 'Constituição', 'Calisto III',
        '6 de maio de 1455', 1455, 'latim', 'la',
        'Corpus Iuris Canonici, ed. Friedberg, II, Extravag. commun. III, 5, 2, col. 1271-1272', None,
        'https://archive.org/details/BD1141952'),
    'cum-ad-aures': ('Cum ad aures', 'Sobre a comunhão frequente e cotidiana', 'Decreto da Congregação do Concílio',
        'Inocêncio XI', '12 de fevereiro de 1679', 1679, 'latim', 'la',
        'Canones et decreta Concilii Tridentini, ed. Pelella (Nápoles, 1859), sessão XIII, declaração 1, p. 67-69', None,
        'https://archive.org/details/canonesetdecreta0000scon'),
    'inter-multiplices-1690': ('Inter Multiplices', 'Contra a Declaração do clero galicano de 1682',
        'Constituição apostólica', 'Alexandre VIII', '4 de agosto de 1690', 1690, 'latim', 'la',
        'Bullarium Romanum, t. IX (Roma, 1734), const. XXII, p. 38-40', None,
        'https://archive.org/details/bub_gb_2n3WzmPPEGkC'),
    'detestabilem': ('Detestabilem', 'Sobre o duelo: cinco proposições condenadas e as penas renovadas',
        'Constituição apostólica', 'Bento XIV', '10 de novembro de 1752', 1752, 'latim', 'la',
        'Bullarium de Bento XIV, t. IV (Roma, 1758), const. VI, p. 22-25', None,
        'https://archive.org/details/bub_gb_msV45BIvmX4C'),
    'deessemus-nobis': ('Deessemus Nobis', 'Sobre a competência exclusiva da Igreja nas causas matrimoniais', 'Carta',
        'Pio VI', '16 de setembro de 1788', 1788, 'latim', 'la',
        'Roskovány, Matrimonium in ecclesia catholica, t. I (Pest, 1870), Mon. 136, p. 420-432 (ex Bullario Pii VI)', None,
        'https://archive.org/details/bub_gb_UeyvPPp_JOgC'),
    'etsi-fraternitatis': ('Etsi Fraternitatis', 'Sobre o divórcio civil e as segundas núpcias dos protestantes',
        'Breve', 'Pio VII', '8 de outubro de 1803', 1803, 'latim', 'la',
        'Roskovány, De matrimoniis mixtis, t. II (Pest, 1842), n. 77, p. 86-90', None,
        'https://archive.org/details/bub_gb_g76NNdGSBTgC'),
    'singulari-nobis': ('Singulari Nobis', 'Sobre a validade do matrimônio entre um judeu e uma herege', 'Breve', 'Bento XIV',
        '9 de fevereiro de 1749', 1749, 'latim', 'la',
        'Bullarium, t. III (Prato, 1846), p. 10-14', None,
        'https://archive.org/details/benedictixivdela0003unse'),
    'acerbissimum-vobiscum': ('Acerbissimum Vobiscum', 'Contra as leis da República da Nova Granada', 'Alocução',
        'Pio IX', '27 de setembro de 1852', 1852, 'latim', 'la',
        'Acta SS. D. N. Pii PP. IX (Roma, 1865), p. 110-119', None,
        'https://archive.org/details/actassdnpiippixe00romeuoft'),
    'mirabilis-illa-constantia': ('Mirabilis illa constantia',
        'A declaração dos bispos alemães sobre a circular de Bismarck, e a aprovação de Pio IX',
        'Carta apostólica', 'Pio IX', '2 de março de 1875', 1875, 'alemão', 'de',
        'Archiv für katholisches Kirchenrecht 33 (1875), p. 344-348 e 465-466', None,
        'https://archive.org/details/archivfurkathol01verigoog'),
    'ab-aegyptiis': ('Ab Aegyptiis argentea', 'Sobre o uso da filosofia na teologia', 'Carta', 'Gregório IX',
        '7 de julho de 1228', 1228, 'latim', 'la',
        'Denifle e Chatelain, Chartularium Universitatis Parisiensis, t. I (Paris, 1889), n. 59, p. 114-116', None,
        'https://archive.org/details/chartulariumuniv01univuoft'),
    'transiturus': ('Transiturus de hoc mundo', 'Sobre a instituição da festa de Corpus Christi', 'Bula',
        'Urbano IV', '11 de agosto de 1264', 1264, 'latim', 'la',
        'Bullarium Taurinense, t. III (Turim, 1858), Urbano IV, const. XIX, p. 705-708', None,
        'https://archive.org/details/bullarumdiplomat03cath_0'),
    'sub-catholicae-professione': ('Sub Catholicae Professione',
        'Sobre os ritos dos gregos de Chipre e a união com a Igreja Romana', 'Carta',
        'Inocêncio IV', '6 de março de 1254', 1254, 'latim', 'la',
        'Bullarium Romanum, ed. de Turim, t. III (1858), const. XXXV, p. 580-583',
        None, 'https://archive.org/details/bullarumdiplomat03cath'),
    'gloriosam-ecclesiam': ('Gloriosam Ecclesiam', 'Contra os fraticelos e os seus cinco erros', 'Constituição apostólica',
        'João XXII', '23 de janeiro de 1318', 1318, 'latim', 'la',
        'Bullarium Romanum, t. IV (Turim, 1859), const. XIII de João XXII, p. 261-268', None,
        'https://archive.org/details/BR-Tomo-04'),
    'licet-iuxta-doctrinam': ('Licet iuxta doctrinam', 'Contra os erros de Marsílio de Pádua e João de Jandun', 'Constituição apostólica',
        'João XXII', '23 de outubro de 1327', 1327, 'latim', 'la',
        'Raynaldus, Annales ecclesiastici, ano 1327, n. 28-35 (ed. Baronius-Theiner, t. XXIV, Bar-le-Duc, 1872, p. 322-329)', None,
        'https://archive.org/details/annalesecclesias24barouoft'),
    'antiquorum-habet': ('Antiquorum habet', 'Sobre o primeiro jubileu: a indulgência plenária do ano 1300', 'Bula',
        'Bonifácio VIII', '22 de fevereiro de 1300', 1300, 'latim', 'la',
        'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Extravagantes communes V,9,1, col. 1303-1304',
        None, 'https://archive.org/details/BD1141952'),
    'ex-gravi-ad-nos': ('Ex gravi ad nos', 'Sobre a usura: os estatutos usurários e o erro de quem a tem por lícita', 'Constituição',
        'Concílio de Vienne', '6 de maio de 1312', 1312, 'latim', 'la',
        'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Clementinae V,5,un., col. 1184',
        None, 'https://archive.org/details/BD1141952'),
    'constanca-sessao-13': ('Concílio de Constança', 'Cum in nonnullis: a comunhão sob uma só espécie',
        'Decreto', 'Concílio de Constança', '15 de junho de 1415', 1415, 'latim', 'la',
        'Mansi, t. 27 (Veneza, 1784), col. 727-728', None,
        'https://archive.org/details/sacrorumconcilio0027joan'),
    'quilibet-tyrannus': ('Concílio de Constança', 'Quilibet tyrannus: a condenação do tiranicídio',
        'Decreto', 'Concílio de Constança', '6 de julho de 1415', 1415, 'latim', 'la',
        'Mansi, t. 27 (Veneza, 1784), col. 765-766', None,
        'https://archive.org/details/sacrorumconcilio0027joan'),
    'inter-multiplices-1515': ('Inter multiplices', 'Sobre os montes de piedade: o empréstimo aos pobres com módica indenização é lícito',
        'Constituição', 'Concílio de Latrão V', '4 de maio de 1515', 1515, 'latim', 'la',
        'Sacrorum conciliorum collectio, t. 32 (Paris, 1901), Latrão V, sessão 10, col. 905-907', None,
        'https://archive.org/details/sacrorumconcilio0032joan'),
    'in-eam-pro-nostro': ('In eam pro nostro', 'Sobre os câmbios: os câmbios secos e as práticas que encobrem a usura',
        'Constituição', 'Pio V', '28 de janeiro de 1571', 1571, 'latim', 'la',
        'Bullarum privilegiorum… collectio (Cocquelines), t. IV, parte 3 (Roma, 1746), const. CLXII, p. 145-146', None,
        'https://archive.org/details/A210083'),
    'gaudemus-in-domino': ('Gaudemus in Domino', 'Sobre o matrimônio dos infiéis que se convertem',
        'Carta decretal', 'Inocêncio III', '1201', 1201, 'latim', 'la',
        'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Decretales Gregorii IX, X 4.19.8, col. 723-724',
        None, 'https://archive.org/details/BD1141952'),
    'debitum-officii': ('Debitum officii pontificalis', 'Sobre o batismo de quem se batiza a si mesmo e a bigamia dos candidatos ao sacerdócio',
        'Carta decretal', 'Inocêncio III', '28 de agosto de 1206', 1206, 'latim', 'la',
        'Inocêncio III, Registro IX, 159, em Migne, Patrologia Latina, t. 215 (Paris, 1855), col. 985-987', None,
        'https://archive.org/details/patrologiaecur215mign'),
    'apostolicam-sedem': ('Apostolicam Sedem', 'Sobre o presbítero que morreu sem o batismo de água: o batismo de desejo',
        'Carta decretal', 'Inocêncio II', 'entre 1130 e 1143', 1140, 'latim', 'la',
        'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Decretales Gregorii IX, X 3.43.2, col. 648', None,
        'https://archive.org/details/BD1141952'),
    'sicut-universitatis-conditor': ('Sicut universitatis conditor e Novit ille',
        'Os dois luzeiros e o julgamento da Igreja em razão do pecado', 'Cartas',
        'Inocêncio III', '30 de outubro de 1198 e 1204', 1198, 'latim', 'la',
        'Patrologia latina, t. 214, col. 377-378; Corpus iuris canonici, ed. Friedberg, parte II, X 2.1.13, col. 242-244',
        None, 'https://archive.org/details/patrologiaecurs202unkngoog'),
    'quanto-te-magis': ('Quanto te magis', 'Sobre o matrimônio: a heresia de um dos cônjuges fiéis não dissolve o vínculo',
        'Carta decretal', 'Inocêncio III', '1º de maio de 1199', 1199, 'latim', 'la',
        'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Decretales Gregorii IX, X 4.19.7, col. 722-723',
        None, 'https://archive.org/details/BD1141952'),
    'cum-venisset': ('Cum venisset', 'Sobre a unção do bispo e o ministro da confirmação', 'Carta', 'Inocêncio III',
        '25 de fevereiro de 1204', 1204, 'latim', 'la',
        'Patrologia Latina 215 (Paris, 1855), Registro de Inocêncio III, livro VII, carta 3, col. 282-288', None,
        'https://archive.org/details/patrologiaecursu0215mign_f2r4'),
    'regi-regum': ('Regi regum', 'Sobre a confirmação do Concílio de Constantinopla III', 'Carta', 'São Leão II',
        '7 de maio de 682', 682, 'latim', 'la',
        'Mansi, Sacrorum conciliorum collectio, t. 11 (Florença, 1765), col. 725-736', None,
        'https://archive.org/details/sacrorumconcilio0000vari_m7f6'),
    'sicut-aqua': ('Sicut aqua', 'Sobre a ciência humana de Cristo, contra os agnoetas', 'Carta', 'São Gregório Magno',
        'agosto de 600', 600, 'latim', 'la',
        'Hartmann, Gregorii I Registrum epistolarum, t. II, pars II (MGH, Berlim, 1895), livro X, ep. 21, p. 256-258', None,
        'https://archive.org/details/gregoriiipapaer00greggoog'),
    'dilectionis-vestrae': ('Dilectionis vestrae', 'Sobre a unidade da Igreja e os Três Capítulos, aos bispos da Ístria', 'Carta',
        'Pelágio II', '585 ou 586', 585, 'latim', 'la',
        'Hartmann, Gregorii I Registrum epistolarum, t. II, pars II (MGH, Berlim, 1895), apêndice III, ep. 2, p. 445-449', None,
        'https://archive.org/details/gregoriiipapaer00greggoog'),
    'si-tamen-licet': ('Si Tamen Licet', 'Contra o adocionismo de Elipando e Félix', 'Carta', 'Adriano I',
        '793 ou 794', 793, 'latim', 'la',
        'Werminghoff, Concilia aevi Karolini, t. I, pars 1 (MGH, Concilia II/1, 1906), n. 19 C, p. 122-130', None,
        'https://archive.org/details/conciliaaevikaro2pt1werm'),
    'institutio-universalis': ('Institutio Universalis', 'Contra o adocionismo de Elipando e as novidades da Igreja espanhola', 'Carta', 'Adriano I',
        'entre 785 e 791', 785, 'latim', 'la',
        'Jaffé, Monumenta Carolina (Bibliotheca rerum Germanicarum IV, Berlim, 1867), Codex Carolinus, ep. 99, p. 292-306', None,
        'https://archive.org/details/monumentacaroli00unkngoog'),
    'per-filium-nostrum': ('Per filium nostrum', 'A confirmação do segundo Concílio de Orange', 'Carta',
        'Bonifácio II', '25 de janeiro de 531', 531, 'latim', 'la',
        'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 8 (Florença, 1762), col. 735-737', None,
        'https://archive.org/details/sacrorumconcilio0008joan'),
    'olim-quidem': ('Olim quidem', 'A fórmula «um da Trindade padeceu na carne»', 'Carta',
        'João II', 'março de 534', 534, 'latim', 'la',
        'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 8 (Florença, 1762), col. 803-806', None,
        'https://archive.org/details/sacrorumconcilio0008joan'),
    'inter-ea-quae': ('Inter Ea Quae', 'Sobre a fé em Cristo, Deus e homem, e a Trindade',
        'Carta', 'São Hormisdas', '25 de março de 521', 521, 'latim', 'la',
        'Thiel, Epistolae Romanorum pontificum genuinae, t. I (Braunsberg, 1868), ep. 137, p. 959-965', None,
        'https://archive.org/details/epistolaeromanor01cath'),
    'sicut-rationi': ('Sicut Rationi', 'Sobre os monges citas, os livros de Fausto de Riez e a graça',
        'Carta', 'São Hormisdas', '13 de agosto de 520', 520, 'latim', 'la',
        'Thiel, Epistolae Romanorum pontificum genuinae, t. I (Braunsberg, 1868), ep. 124, p. 926-931', None,
        'https://archive.org/details/epistolaeromanor01cath'),
    'exordium-pontificatus': ('Exordium Pontificatus Mei', 'Sobre o cisma de Acácio e a validade dos sacramentos que ele deu',
        'Carta', 'Anastásio II', '496', 496, 'latim', 'la',
        'Thiel, Epistolae Romanorum pontificum genuinae, t. I (Braunsberg, 1868), Anastásio II, ep. 1, p. 615-623', None,
        'https://archive.org/details/epistolaeromanor01cath'),
    'quantum-presbyterorum': ('Quantum Presbyterorum', 'Contra a convocação de um novo sínodo sobre Calcedônia', 'Carta',
        'São Simplício', '9 de janeiro de 476', 476, 'latim', 'la',
        'Thiel, Epistolae Romanorum pontificum genuinae, t. I (Braunsberg, 1868), ep. 2, p. 177-179', None,
        'https://archive.org/details/epistolaeromanor01cath'),
    'manet-beatum': ('Manet Beatum', 'Sobre o vicariato da Sé Apostólica na Ilíria e o caso de Perigenes', 'Carta',
        'São Bonifácio I', '11 de março de 422', 422, 'latim', 'la',
        'Migne, Patrologia Latina 20 (Paris, 1845), col. 779-784 (ep. 15)', None,
        'https://archive.org/details/patrologiaecursu20mign'),
    'cuperemus-quidem': ('Cuperemus Quidem', 'Sobre as ordenações e a penitência dos moribundos',
        'Carta', 'São Celestino I', '428', 428, 'latim', 'la',
        'Migne, Patrologia Latina, t. 50 (Paris, 1846), ep. 4, col. 429-436', None,
        'https://archive.org/details/patrologiaecursu50hammuoft'),
    'epistula-tractoria': ('Epistula Tractoria', 'Os fragmentos da carta que condenou Pelágio e Celéstio',
        'Carta (fragmentos)', 'São Zósimo', '418', 418, 'latim', 'la',
        'Migne, Patrologia Latina, t. 20 (Paris, 1845), col. 693-696', None,
        'https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_20'),
    'confidimus-quidem': ('Confidimus quidem e Ea gratia',
        'Rímini sem valor, a fé de Niceia e a divindade do Espírito Santo', 'Cartas',
        'São Dâmaso I', 'c. 371 e c. 374', 371, 'latim', 'la',
        'Migne, Patrologia Latina, t. 13 (Paris, 1845), col. 347-349 (Confidimus quidem) e 350-352 (Ea gratia)',
        None, 'https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_13'),
    'ut-nobis-gratulationem': ('Ut nobis gratulationem', 'Sobre as ordenações indignas e a usura dos clérigos',
        'Carta decretal', 'São Leão Magno', '10 de outubro de 443', 443, 'latim', 'la',
        'Ballerini (Veneza, 1753), na Patrologia Latina, vol. 54, ep. 4, col. 610-614', None,
        'https://archive.org/details/patrologiaecursu0054mign'),
    'quanta-fraternitati': ('Quanta fraternitati', 'Sobre o vicariato de Tessalônica e a ordem entre os bispos',
        'Carta', 'São Leão Magno', '446', 446, 'latim', 'la',
        'Ballerini (Veneza, 1753), na Patrologia Latina, vol. 54, ep. 14, col. 668-677', None,
        'https://archive.org/details/patrologiaecursu0054mign'),
    'sollicitudinis-quidem': ('Sollicitudinis quidem tuae', 'Sobre a penitência e a reconciliação dos que estão em perigo de morte',
        'Carta', 'São Leão Magno', '11 de junho de 452', 452, 'latim', 'la',
        'Ballerini (Veneza, 1753), na Patrologia Latina, vol. 54, ep. 108, col. 1011-1014', None,
        'https://archive.org/details/patrologiaecursu0054mign'),
    'regressus-ad-nos': ('Regressus ad nos', 'Sobre os cativos de guerra: casamentos, alimentos imolados e batismo repetido',
        'Carta', 'São Leão Magno', '21 de março de 458', 458, 'latim', 'la',
        'Ballerini (Veneza, 1753), na Patrologia Latina, vol. 54, ep. 159, col. 1135-1140', None,
        'https://archive.org/details/patrologiaecursu0054mign'),
    'magna-indignatione': ('Magna indignatione', 'Sobre o tempo do batismo e a confissão secreta',
        'Carta', 'São Leão Magno', '6 de março de 459', 459, 'latim', 'la',
        'Ballerini (Veneza, 1753), na Patrologia Latina, vol. 54, ep. 168, col. 1209-1211', None,
        'https://archive.org/details/patrologiaecursu0054mign'),
    'si-instituta': ('Si Instituta Ecclesiastica',
        'Sobre vários usos litúrgicos: a paz, os nomes, a confirmação, o jejum do sábado e a unção dos enfermos',
        'Carta', 'Santo Inocêncio I', '19 de março de 416', 416, 'latim', 'la',
        'Migne, Patrologia Latina, t. 20 (Paris, 1845), col. 551-561 (ep. 25)', None,
        'https://archive.org/details/patrologiaecursu20mign'),
    'inter-ceteras': ('Inter Ceteras',
        'Resposta ao Concílio de Milevi: o recurso a Pedro e a condenação de Pelágio e Celéstio',
        'Carta', 'Santo Inocêncio I', '27 de janeiro de 417', 417, 'latim', 'la',
        'Migne, Patrologia Latina, t. 20 (Paris, 1845), col. 589-594 (ep. 30)', None,
        'https://archive.org/details/patrologiaecursu20mign'),
    'directa-ad-decessorem': ('Directa ad decessorem', 'Sobre o batismo, a penitência e a continência do clero', 'Carta decretal',
        'São Sirício', '11 de fevereiro de 385', 385, 'latim', 'la',
        'Migne, Patrologia Latina, t. 13 (Paris, 1845), ep. 1, col. 1132-1147', None,
        'https://archive.org/details/patrologiaecur13mign'),
    'optarem-semper': ('Optarem semper', 'Contra Joviniano e os seus companheiros, que o Papa e o presbitério condenaram', 'Carta',
        'São Sirício', 'c. 390', 390, 'latim', 'la',
        'Migne, Patrologia Latina, t. 13 (Paris, 1845), ep. 7, col. 1168-1172', None,
        'https://archive.org/details/patrologiaecur13mign'),
    'licet-per-nostros': ('Licet per nostros', 'Sobre a verdade da carne de Cristo, contra a fórmula de Eutiques',
        'Carta', 'São Leão Magno', '13 de junho de 449', 449, 'latim', 'la',
        'Ballerini (Veneza, 1753), na Patrologia Latina, vol. 54, ep. 35, col. 803-809', None,
        'https://archive.org/details/patrologiaecursu0054mign'),
    'caritatis-studium': ('Caritatis Studium', 'Aos Bispos da Escócia, sobre a volta à unidade da Igreja',
        'Carta encíclica', 'Leão XIII', '25 de julho de 1898', 1898, 'latim', 'la',
        'ASS 31 (1898-1899), p. 6-14',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_25071898_caritatis-studium.html',
        'https://www.vatican.va/archive/ass/documents/ASS-31-1898-99-ocr.pdf'),
    'quam-laudabiliter': ('Quam laudabiliter', 'A Toríbio de Astorga, sobre os erros dos priscilianistas',
        'Carta', 'São Leão Magno', '21 de julho de 447', 447, 'latim', 'la',
        'Ballerini (Veneza, 1753), na Patrologia Latina, vol. 54, ep. 15, col. 678-692', None,
        'https://archive.org/details/patrologiaecursu0054mign'),
    'promisisse-me': ('Promisisse me memini', 'Ao imperador Leão I, sobre a verdade da carne de Cristo (o Tomo II)',
        'Carta', 'São Leão Magno', '17 de agosto de 458', 458, 'latim', 'la',
        'Ballerini (Veneza, 1753), na Patrologia Latina, vol. 54, ep. 165, col. 1155-1174', None,
        'https://archive.org/details/patrologiaecursu0054mign'),
    'constitutum-vigilii': ('Constitutum I', 'Sobre os Três Capítulos', 'Constituição', 'Vigílio',
        '14 de maio de 553', 553, 'latim', 'la',
        'Mansi, Sacrorum conciliorum collectio, t. IX (Florença, 1763), col. 61-106', None,
        'https://archive.org/details/sancrorumconcili0009joan'),
    'moyses-vir-dei': ('Moyses vir Dei', 'Contra o conciliábulo de Basileia e as três «verdades da fé» conciliaristas',
        'Bula', 'Concílio de Florença', '4 de setembro de 1439', 1439, 'latim', 'la',
        'Labbe e Cossart, Sacrosancta concilia, t. XIII (Paris, 1672), col. 1186-1190', None,
        'https://archive.org/details/gri_33125010890511'),
    'etsi-pastoralis': ('Etsi Pastoralis', 'Sobre as doutrinas e os ritos dos ítalo-gregos', 'Constituição apostólica',
        'Bento XIV', '26 de maio de 1742', 1742, 'latim', 'la', 'Bullarium, t. I (Veneza, 1754), const. LVII, p. 101-113',
        None, 'https://archive.org/details/bub_gb_tcu6AnCfsqsC'),
    'in-terra-pax': ('In terra pax hominibus', 'Carta a Miguel Cerulário e a Leão de Ócrida sobre o primado romano e os ázimos',
        'Carta', 'São Leão IX', '1053', 1053, 'latim', 'la',
        'Patrologia Latina, vol. 143 (Paris, 1853), São Leão IX, col. 744-769', None,
        'https://archive.org/details/patrologiaecursu0143mign'),
    'de-duabus-naturis': ('De Duabus Naturis in Christo', 'Contra Êutiques e Nestório', 'Tratado', 'São Gelásio I',
        'c. 495', 495, 'latim', 'la', 'Thiel, Epistolae Romanorum pontificum genuinae, t. I (Braunsberg, 1868), Tractatus III, p. 530-557',
        None, 'https://archive.org/details/epistolaeromanor01cath'),
    'omnium-bonorum-spes': ('Omnium bonorum spes', 'Carta sinodal do concílio romano aos imperadores sobre a fé apostólica',
        'Carta sinodal', 'Santo Agatão', '680', 680, 'latim', 'la',
        'Patrologia Latina, vol. 87 (Paris, 1851), Agatão, ep. 3, col. 1216-1248', None,
        'https://archive.org/details/patrologiaecursu0087mign'),
    'quod-iam-diu': ('Quod Iam Diu', 'Orações públicas pela conferência de paz', 'Carta encíclica', 'Bento XV',
        '1º de dezembro de 1918', 1918, 'latim', 'la', 'AAS 10 (1918), p. 473-474',
        'https://www.vatican.va/content/benedict-xv/la/encyclicals/documents/hf_ben-xv_enc_01121918_quod-iam-diu.html',
        'https://www.vatican.va/archive/aas/documents/AAS-10-1918-ocr.pdf'),
    'quod-auctoritate': ('Quod Auctoritate', 'Sobre o jubileu extraordinário de 1886', 'Carta encíclica', 'Leão XIII',
        '22 de dezembro de 1885', 1885, 'latim', 'la', 'ASS 18 (1885), p. 257-262',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_22121885_quod-auctoritate.html',
        'https://www.vatican.va/archive/ass/documents/ASS-18-1885-ocr.pdf'),
    'acerba-animi': ('Acerba animi', 'Sobre a injusta condição da religião católica no México', 'Carta encíclica', 'Pio XI',
        '29 de setembro de 1932', 1932, 'latim', 'la', 'AAS 24 (1932), p. 321-332',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19320929_acerba-animi.html',
        'https://www.vatican.va/archive/aas/documents/AAS-24-1932-ocr.pdf'),
    'nobilissima-gallorum-gens': ('Nobilissima Gallorum Gens', 'Aos Bispos da França, sobre a questão religiosa',
        'Carta encíclica', 'Leão XIII', '8 de fevereiro de 1884', 1884, 'latim', 'la',
        'ASS 16 (1883-1884), p. 241-248',
        'https://www.vatican.va/content/leo-xiii/en/encyclicals/documents/hf_l-xiii_enc_08021884_nobilissima-gallorum-gens.html',
        'https://www.vatican.va/archive/ass/documents/ASS-16-1883-84-1-576+supplemento-17-96-ocr.pdf'),
    'in-hac-tanta': ('In hac tanta', 'Sobre São Bonifácio, Apóstolo da Germânia', 'Carta encíclica', 'Bento XV',
        '14 de maio de 1919', 1919, 'latim', 'la', 'AAS 11 (1919), p. 209-221',
        'https://www.vatican.va/content/benedict-xv/la/encyclicals/documents/hf_ben-xv_enc_14051919_in-hac-tanta.html',
        'https://www.vatican.va/archive/aas/documents/AAS-11-1919-ocr.pdf'),
    'iniquis-afflictisque': ('Iniquis afflictisque', 'Sobre a asperíssima condição da religião católica no México',
        'Carta encíclica', 'Pio XI', '18 de novembro de 1926', 1926, 'latim', 'la', 'AAS 18 (1926), p. 465-477',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19261118_iniquis-afflictisque.html',
        'https://www.vatican.va/archive/aas/documents/AAS-18-1926-ocr.pdf'),
    'firmissimam-constantiam': ('Firmissimam constantiam', 'Aos Bispos do México, sobre a Ação Católica e a situação da religião',
        'Carta encíclica', 'Pio XI', '28 de março de 1937', 1937, 'latim', 'la', 'AAS 29 (1937), p. 189-199',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19370328_firmissimam-constantiam.html',
        'https://www.vatican.va/archive/aas/documents/AAS-29-1937-ocr.pdf'),
    'etsi-nos': ('Etsi Nos', 'Sobre a situação da Igreja na Itália', 'Carta encíclica', 'Leão XIII',
        '15 de fevereiro de 1882', 1882, 'latim', 'la', 'ASS 14 (1881-1882), p. 337-345',
        'https://www.vatican.va/content/leo-xiii/it/encyclicals/documents/hf_l-xiii_enc_15021882_etsi-nos.html',
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1881_14'),
    'quinquagesimo-ante-anno': ('Quinquagesimo ante anno', 'Sobre o quinquagésimo ano do sacerdócio do Papa e a prorrogação do Jubileu',
        'Carta encíclica', 'Pio XI', '23 de dezembro de 1929', 1929, 'latim', 'la', 'AAS 21 (1929), p. 707-722',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_19291223_quinquagesimo-ante-anno.html',
        'https://www.vatican.va/archive/aas/documents/AAS-21-1929-ocr.pdf'),
    'paternae-providaeque': ('Paternae providaeque', 'Sobre a situação da Igreja e do clero no Brasil', 'Carta encíclica',
        'Leão XIII', '18 de setembro de 1899', 1899, 'latim', 'la', 'ASS 32 (1899-1900), p. 214-217',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_18091899_paternae.html',
        'https://www.vatican.va/archive/ass/documents/ASS-32-1899-900-ocr.pdf'),
    'pergrata-nobis': ('Pergrata nobis', 'Sobre a Igreja em Portugal', 'Carta encíclica', 'Leão XIII',
        '14 de setembro de 1886', 1886, 'latim', 'la', 'ASS 19 (1886-1887), p. 209-215',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_14091886_pergrata.html',
        'https://www.vatican.va/archive/ass/documents/ASS-19-1886-87-ocr.pdf'),
    'pastoralis-vigilantiae': ('Pastoralis vigilantiae', 'Sobre as reuniões anuais dos bispos de Portugal', 'Carta encíclica',
        'Leão XIII', '25 de junho de 1891', 1891, 'latim', 'la', 'ASS 24 (1891-1892), p. 65-70',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_18910625_pastoralis.html',
        'https://www.vatican.va/archive/ass/documents/ASS-24-1891-92-ocr.pdf'),
    'iamdudum': ('Iamdudum', 'Sobre a lei portuguesa de separação entre a Igreja e o Estado', 'Carta encíclica', 'São Pio X',
        '24 de maio de 1911', 1911, 'latim', 'la', 'AAS 3 (1911), p. 217-224',
        'https://www.vatican.va/content/pius-x/la/encyclicals/documents/hf_p-x_enc_24051911_iamdudum.html',
        'https://www.vatican.va/archive/aas/documents/AAS-03-1911-ocr.pdf'),
    'paterno-iam-diu': ('Paterno iam diu', 'Sobre o socorro às crianças da Europa central', 'Carta encíclica', 'Bento XV',
        '24 de novembro de 1919', 1919, 'latim', 'la', 'AAS 11 (1919), p. 437-439',
        'https://www.vatican.va/content/benedict-xv/la/encyclicals/documents/hf_ben-xv_enc_24111919_paterno-iam-diu.html',
        'https://www.vatican.va/archive/aas/documents/AAS-11-1919-ocr.pdf'),
    'spectata-fides': ('Spectata fides', 'Aos bispos da Inglaterra, sobre as escolas cristãs', 'Carta', 'Leão XIII',
        '27 de novembro de 1885', 1885, 'latim', 'la', 'ASS 18 (1885-1886), p. 305-307',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_27111885_spectata-fides.html',
        'https://www.vatican.va/archive/ass/documents/ASS-18-1885-ocr.pdf'),
    'saepe-nos': ('Saepe Nos', 'Sobre a agitação na Irlanda', 'Carta encíclica', 'Leão XIII',
        '24 de junho de 1888', 1888, 'latim', 'la', 'ASS 21 (1888), p. 3-5',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_24061888_saepe-nos.html',
        'https://www.vatican.va/archive/ass/documents/ASS-21-1888-ocr.pdf'),
    'christi-nomen': ('Christi Nomen', 'Sobre a Obra da Propagação da Fé', 'Carta encíclica', 'Leão XIII',
        '24 de dezembro de 1894', 1894, 'latim', 'la', 'ASS 27 (1894-1895), p. 385-387',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_24121894_christi-nomen.html',
        'https://www.vatican.va/archive/ass/documents/ASS-27-1894-95-ocr.pdf'),
    'licet-multa': ('Licet multa', 'Aos bispos da Bélgica: escolas e concórdia entre católicos', 'Carta', 'Leão XIII',
        '3 de agosto de 1881', 1881, 'latim', 'la', 'ASS 14 (1881), p. 145-147',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_03081881_licet-multa.html',
        'https://www.vatican.va/archive/ass/documents/ASS-14-1881-ocr.pdf'),
    'quam-aerumnosa': ('Quam Aerumnosa', 'Sobre os emigrantes italianos na América', 'Carta encíclica', 'Leão XIII',
        '10 de dezembro de 1888', 1888, 'latim', 'la', 'ASS 21 (1888), p. 258-260',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_10121888_quam-aerumnosa.html',
        'https://www.vatican.va/archive/ass/documents/ASS-21-1888-ocr.pdf'),
    'annus-iam-plenus': ('Annus iam plenus', 'Sobre o socorro às crianças necessitadas por causa da guerra',
        'Carta encíclica', 'Bento XV',
        '1 de dezembro de 1920', 1920, 'latim', 'la', 'AAS 12 (1920), p. 553-556',
        'https://www.vatican.va/content/benedict-xv/la/encyclicals/documents/hf_ben-xv_enc_01121920_annus-iam-plenus.html',
        'https://www.vatican.va/archive/aas/documents/AAS-12-1920-ocr.pdf'),
    'inimica-vis': ('Inimica Vis', 'Sobre a luta contra a maçonaria na Itália', 'Carta encíclica', 'Leão XIII',
        '8 de dezembro de 1892', 1892, 'latim', 'la', 'ASS 25 (1892-1893), p. 274-277',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_08121892_inimica-vis.html',
        'https://www.vatican.va/archive/ass/documents/ASS-25-1892-93-ocr.pdf'),
    'vi-e-ben-noto': ('Vi è ben noto', 'Sobre o Rosário', 'Carta encíclica', 'Leão XIII',
        '20 de setembro de 1887', 1887, 'italiano', 'it', 'ASS 20 (1887), p. 209-215',
        'https://www.vatican.va/content/leo-xiii/it/encyclicals/documents/hf_l-xiii_enc_20091887_vi-e-ben-noto.html',
        'https://www.vatican.va/archive/ass/documents/ASS-20-1887-ocr.pdf'),
    'catholicae-ecclesiae': ('Catholicae Ecclesiae', 'Sobre as missões na África e o fim da escravidão', 'Carta encíclica', 'Leão XIII',
        '20 de novembro de 1890', 1890, 'latim', 'la', 'ASS 23 (1890-1891), p. 257-260',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_20111890_catholicae-ecclesiae.html',
        'https://www.vatican.va/archive/ass/documents/ASS-23-1890-91-ocr.pdf'),
    'ad-extremas-orientis': ('Ad Extremas Orientis', 'Sobre os seminários para o clero nativo das Índias Orientais', 'Carta',
        'Leão XIII', '24 de junho de 1893', 1893, 'latim', 'la', 'ASS 25 (1892-1893), p. 716-721',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_24061893_ad-extremas.html',
        'https://www.vatican.va/archive/ass/documents/ASS-25-1892-93-ocr.pdf'),
    'tribus-circiter': ('Tribus Circiter', 'Sobre a condenação dos Mariavitas', 'Carta encíclica', 'São Pio X',
        '5 de abril de 1906', 1906, 'latim', 'la', 'ASS 39 (1906), p. 129-134',
        'https://www.vatican.va/content/pius-x/la/encyclicals/documents/hf_p-x_enc_05041906_tribus-circiter.html',
        'https://www.vatican.va/archive/ass/documents/ASS-39-1906-ocr.pdf'),
    'in-ipso': ('In ipso', 'Aos bispos da Áustria sobre os congressos episcopais anuais', 'Carta', 'Leão XIII',
        '3 de março de 1891', 1891, 'latim', 'la', 'ASS 23 (1890-1891), p. 518-522',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_03031891_in-ipso.html',
        'https://www.vatican.va/archive/ass/documents/ASS-23-1890-91-ocr.pdf'),
    'singulari-quadam-1912': ('Singulari quadam', 'Sobre as associações de operários, católicas e mistas', 'Carta encíclica', 'São Pio X',
        '24 de setembro de 1912', 1912, 'latim', 'la', 'AAS 4 (1912), p. 657-662',
        'https://www.vatican.va/content/pius-x/la/encyclicals/documents/hf_p-x_enc_24091912_singulari-quadam.html',
        'https://www.vatican.va/archive/aas/documents/AAS-04-1912-ocr.pdf'),
    'inter-graves': ('Inter graves', 'Aos bispos do Peru sobre a situação da Igreja', 'Carta', 'Leão XIII',
        '1º de maio de 1894', 1894, 'latim', 'la', 'ASS 26 (1893-1894), p. 648-652',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_01051894_inter-graves.html',
        'https://www.vatican.va/archive/ass/documents/ASS-26-1893-94-ocr.pdf'),
    'paterna-caritas': ('Paterna caritas', 'Sobre a união dos armênios com a Sé Apostólica', 'Carta encíclica', 'Leão XIII',
        '25 de julho de 1888', 1888, 'latim', 'la', 'ASS 21 (1888), p. 67-72',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_25071888_paterna-caritas.html',
        'https://www.vatican.va/archive/ass/documents/ASS-21-1888-ocr.pdf'),
    'affari-vos': ('Affari Vos', 'Sobre as escolas católicas de Manitoba (Canadá)', 'Carta encíclica', 'Leão XIII',
        '8 de dezembro de 1897', 1897, 'latim', 'la', 'ASS 30 (1897-1898), p. 356-362',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_08121897_affari-vos.html',
        'https://www.vatican.va/archive/ass/documents/ASS-30-1897-98-ocr.pdf'),
    'maximam-gravissimamque': ('Maximam gravissimamque', 'Sobre as Associações Diocesanas na França', 'Carta encíclica',
        'Pio XI', '18 de janeiro de 1924', 1924, 'latim', 'la', 'AAS 16 (1924), p. 5-11',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_18011924_maximam-gravissimamque.html',
        'https://www.vatican.va/archive/aas/documents/AAS-16-1924-ocr.pdf'),
    'sancta-dei-civitas': ('Sancta Dei civitas', 'Sobre as obras de ajuda às missões', 'Carta encíclica', 'Leão XIII',
        '3 de dezembro de 1880', 1880, 'latim', 'la', 'ASS 13 (1880), p. 241-248',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_03121880_sancta-dei-civitas.html',
        'https://www.vatican.va/archive/ass/documents/ASS-13-1880-ocr.pdf'),
    'insignes-deo': ('Insignes Deo', 'Sobre o milenário da nação húngara', 'Carta encíclica', 'Leão XIII',
        '1º de maio de 1896', 1896, 'latim', 'la', 'ASS 28 (1895-1896), p. 641-648',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_01051896_insignes.html',
        'https://www.vatican.va/archive/ass/documents/ASS-28-1895-96-ocr.pdf'),
    'constanti-hungarorum': ('Constanti Hungarorum', 'Sobre a situação da Igreja na Hungria', 'Carta encíclica',
        'Leão XIII', '2 de setembro de 1893', 1893, 'latim', 'la', 'ASS 26 (1893-1894), p. 129-136',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_02091893_constanti-hungarorum.html',
        'https://www.vatican.va/archive/ass/documents/ASS-26-1893-94-ocr.pdf'),
    'iampridem-nobis': ('Iampridem Nobis', 'Aos bispos da Prússia, sobre a situação da causa católica na Alemanha',
        'Carta encíclica', 'Leão XIII', '6 de janeiro de 1886', 1886, 'latim', 'la',
        'ASS 18 (1885-1886), p. 387-394',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_06011886_iampridem.html',
        'https://www.vatican.va/archive/ass/documents/ASS-18-1885-ocr.pdf'),
    'quod-anniversarius': ('Quod Anniversarius', 'Sobre o jubileu sacerdotal e o dia de expiação pelos defuntos',
        'Carta encíclica', 'Leão XIII', '1º de abril de 1888', 1888, 'latim', 'la',
        'ASS 20 (1887-1888), p. 417-419',
        'https://www.vatican.va/content/leo-xiii/it/encyclicals/documents/hf_l-xiii_enc_01041888_quod-anniversarius.html',
        'https://www.vatican.va/archive/ass/documents/ASS-20-1887-ocr.pdf'),
    'magni-nobis': ('Magni Nobis', 'Sobre a Universidade Católica de Washington', 'Carta', 'Leão XIII',
        '7 de março de 1889', 1889, 'latim', 'la', 'ASS 21 (1888-1889), p. 517-519',
        'https://www.vatican.va/content/leo-xiii/it/encyclicals/documents/hf_l-xiii_enc_07031889_magni-nobis.html',
        'https://www.vatican.va/archive/ass/documents/ASS-21-1888-ocr.pdf'),
    'non-mediocri': ('Non mediocri', 'Sobre o Colégio dos clérigos espanhóis em Roma', 'Carta encíclica', 'Leão XIII',
        '25 de outubro de 1893', 1893, 'latim', 'la', 'ASS 26 (1893-1894), p. 199-203',
        None,
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1893-1894_26'),
    'pieni-l-animo': ('Pieni l\'animo', 'Sobre a disciplina e a formação do clero na Itália', 'Carta encíclica', 'São Pio X',
        '28 de julho de 1906', 1906, 'italiano', 'it', 'ASS 39 (1906), p. 321-330',
        'https://www.vatican.va/content/pius-x/it/encyclicals/documents/hf_p-x_enc_28071906_pieni-l-animo.html',
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1906_39'),
    'cum-multa-sint': ('Cum multa sint', 'Sobre a concórdia dos católicos espanhóis', 'Carta encíclica', 'Leão XIII',
        '8 de dezembro de 1882', 1882, 'latim', 'la', 'ASS 15 (1882), p. 241-246',
        '',
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1882_15'),
    'une-fois-encore': ('Une Fois Encore', 'Aos católicos da França, sobre a perseguição religiosa', 'Carta encíclica',
        'São Pio X', '6 de janeiro de 1907', 1907, 'francês', 'fr', 'ASS 40 (1907), p. 3-11',
        'https://www.vatican.va/content/pius-x/fr/encyclicals/documents/hf_p-x_enc_06011907_une-fois-encore.html',
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1907_40/page/n4/mode/2up'),
    'custodi-di-quella-fede': ('Custodi di quella fede', 'Sobre a maçonaria, aos italianos', 'Carta encíclica', 'Leão XIII',
        '8 de dezembro de 1892', 1892, 'italiano', 'it', None,
        'https://www.vatican.va/content/leo-xiii/it/encyclicals/documents/hf_l-xiii_enc_08121892_custodi-di-quella-fede.html',
        None),
    'quod-votis': ('Quod votis', 'Sobre a universidade católica projetada na Áustria', 'Carta encíclica', 'Leão XIII',
        '30 de abril de 1902', 1902, 'latim', 'la', 'Acta Leonis XIII 22 (1902), p. 104-105',
        None,
        'https://archive.org/details/leonis13pontific0013vari'),
    'quae-ad-nos': ('Quae ad nos', 'Sobre a Igreja na Boêmia e na Morávia', 'Carta encíclica', 'Leão XIII',
        '22 de novembro de 1902', 1902, 'latim', 'la', 'Acta Leonis XIII 22 (1902), p. 239-240',
        None,
        'https://archive.org/details/leonis13pontific0013vari'),
    'quum-diuturnum': ('Quum diuturnum', 'Sobre o Concílio Plenário da América Latina', 'Carta encíclica', 'Leão XIII',
        '25 de dezembro de 1898', 1898, 'latim', 'la', 'ASS 31 (1898-1899), p. 321-322',
        None,
        'https://www.vatican.va/archive/ass/documents/ASS-31-1898-99-ocr.pdf'),
    'dum-multa': ('Dum multa', 'Sobre a legislação matrimonial do Equador', 'Carta encíclica', 'Leão XIII',
        '24 de dezembro de 1902', 1902, 'latim', 'la', 'Acta Leonis XIII 22 (1902), p. 260-263',
        None,
        'https://archive.org/details/leonis13pontific0013vari'),
    'in-amplissimo': ('In amplissimo', 'Sobre a Igreja Católica nos Estados Unidos', 'Carta encíclica', 'Leão XIII',
        '15 de abril de 1902', 1902, 'latim', 'la', 'ASS 34 (1901-1902), p. 623-625',
        None,
        'https://www.vatican.va/archive/ass/documents/ASS-34-1901-2-ocr.pdf'),
    'quam-religiosa': ('Quam religiosa', 'Sobre a lei do casamento civil no Peru', 'Carta', 'Leão XIII',
        '16 de agosto de 1898', 1898, 'latim', 'la', 'Acta Leonis XIII, vol. XVIII (1898), p. 140-144', None,
        'https://archive.org/details/leonisxiiipontif0018unse'),
    'omnibus-compertum': ('Omnibus compertum', 'Sobre a unidade entre os greco-melquitas', 'Carta', 'Leão XIII',
        '21 de julho de 1900', 1900, 'latim', 'la', 'ASS 33 (1900-1901), p. 65-67', None,
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1900-1901_33'),
    'reputantibus': ('Reputantibus', 'Sobre a questão das línguas na Boêmia e na Morávia', 'Carta', 'Leão XIII',
        '20 de agosto de 1901', 1901, 'latim', 'la', 'ASS 34 (1901-1902), p. 321-323', None,
        'https://www.vatican.va/archive/ass/documents/ASS-34-1901-2-ocr.pdf'),
    'urbanitatis-veteris': ('Urbanitatis Veteris', 'Sobre o seminário de clérigos em Atenas', 'Carta', 'Leão XIII',
        '20 de novembro de 1901', 1901, 'latim', 'la', 'ASS 34 (1901-1902), p. 257-260', None,
        'https://www.vatican.va/archive/ass/documents/ASS-34-1901-2-ocr.pdf'),
    'permoti-nos': ('Permoti Nos', 'Sobre a causa social na Bélgica', 'Carta encíclica', 'Leão XIII',
        '10 de julho de 1895', 1895, 'latim', 'la', 'ASS 28 (1895-1896), p. 4-7', None,
        'https://www.vatican.va/archive/ass/documents/ASS-28-1895-96-ocr.pdf'),
    'quod-multum': ('Quod multum', 'Sobre a liberdade da Igreja', 'Carta encíclica', 'Leão XIII',
        '22 de agosto de 1886', 1886, 'latim', 'la', 'ASS 19 (1886-1887), p. 97-106',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_22081886_quod-multum.html',
        'https://www.vatican.va/archive/ass/documents/ASS-19-1886-87-ocr.pdf'),
    'caritatis-providentiaeque': ('Caritatis providentiaeque', 'Aos bispos da Polônia: perseguições e constância na fé',
        'Carta encíclica', 'Leão XIII', '19 de março de 1894', 1894, 'latim', 'la', 'ASS 26 (1893-1894), p. 523-532',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_19031894_caritatis.html',
        'https://www.vatican.va/archive/ass/documents/ASS-26-1893-94-ocr.pdf'),
    'dilectissima-nobis': ('Dilectissima nobis', 'Sobre a injusta condição da Igreja Católica na Espanha', 'Carta encíclica', 'Pio XI',
        '3 de junho de 1933', 1933, 'latim', 'la', 'AAS 25 (1933), p. 261-274',
        'https://www.vatican.va/content/pius-xi/la/encyclicals/documents/hf_p-xi_enc_03061933_dilectissima-nobis.html',
        'https://www.vatican.va/archive/aas/documents/AAS-25-1933-ocr.pdf'),
    'officio-sanctissimo': ('Officio sanctissimo', 'Aos bispos da Baviera, sobre a situação da Igreja', 'Carta encíclica',
        'Leão XIII', '22 de dezembro de 1887', 1887, 'latim', 'la', 'ASS 20 (1887-1888), p. 257-271',
        'https://www.vatican.va/content/leo-xiii/la/encyclicals/documents/hf_l-xiii_enc_22121887_officio-sanctissimo.html',
        'https://www.vatican.va/archive/ass/documents/ASS-20-1887-ocr.pdf'),
    'fin-dal-principio': ('Fin dal principio', 'Sobre a formação do clero italiano', 'Carta encíclica', 'Leão XIII',
        '8 de dezembro de 1902', 1902, 'italiano', 'it', 'ASS 35 (1902-1903), p. 257-265',
        'https://www.vatican.va/content/leo-xiii/it/encyclicals/documents/hf_l-xiii_enc_08121902_fin-dal-principio.html',
        'https://www.vatican.va/archive/ass/documents/ASS-35-1902-3-ocr.pdf'),
    'spesse-volte': ('Spesse volte', 'Sobre a supressão das associações católicas na Itália', 'Carta encíclica',
        'Leão XIII', '5 de agosto de 1898', 1898, 'italiano', 'it', 'ASS 31 (1898-1899), p. 129-137',
        'https://www.vatican.va/content/leo-xiii/it/encyclicals/documents/hf_l-xiii_enc_05081898_spesse-volte.html',
        'https://www.vatican.va/archive/ass/documents/ASS-31-1898-99-ocr.pdf'),
    'saepe-venerabiles-fratres': ('Saepe, Venerabiles Fratres', 'Ação de graças pelos vinte e cinco anos de pontificado',
        'Carta encíclica', 'Pio IX', '5 de agosto de 1871', 1871, 'latim', 'la', 'ASS 6 (1870-1871), p. 337-340',
        'https://www.vatican.va/content/pius-ix/la/documents/epistola-encyclica-saepe-venerabiles-5-augusti-1871.html',
        'https://www.vatican.va/archive/ass/documents/ASS-06-1870-71-ocr.pdf'),
    'beneficia-dei': ('Beneficia Dei', 'Sobre os vinte e cinco anos de pontificado', 'Carta encíclica', 'Pio IX',
        '4 de junho de 1871', 1871, 'latim', 'la', 'ASS 6 (1870-1871), p. 269-273',
        'https://www.vatican.va/content/pius-ix/la/documents/epistola-encyclica-beneficia-dei-4-iunii-1871.html',
        'https://www.vatican.va/archive/ass/documents/ASS-06-1870-71-ocr.pdf'),
    'ubi-nos': ('Ubi Nos', 'Sobre o Principado civil e as pretensas garantias do Governo italiano', 'Carta encíclica',
        'Pio IX', '15 de maio de 1871', 1871, 'latim', 'la', 'ASS 6 (1870-1871), p. 257-263',
        'https://www.vatican.va/content/pius-ix/la/documents/epistola-encyclica-ubi-nos-15-maii-1871.html',
        'https://www.vatican.va/archive/ass/documents/ASS-06-1870-71-ocr.pdf'),
    'respicientes': ('Respicientes ea', 'Protesto contra a tomada de Roma', 'Carta encíclica',
        'Pio IX', '1.º de novembro de 1870', 1870, 'latim', 'la', 'ASS 6 (1870-1871), p. 136-145',
        'https://www.vatican.va/content/pius-ix/la/documents/epistola-encyclica-respicientes-ea-1-novembris-1870.html',
        'https://www.vatican.va/archive/ass/documents/ASS-06-1870-71-ocr.pdf'),
    'levate': ('Levate', 'Sobre a situação da Igreja na Itália e na Rússia', 'Carta encíclica', 'Pio IX',
        '17 de outubro de 1867', 1867, 'latim', 'la', 'ASS 3 (1867), p. 197-202',
        'https://www.vatican.va/content/pius-ix/la/documents/epistola-encyclica-levate-17-octobris-1867.html',
        'https://www.vatican.va/archive/ass/documents/ASS-03-1867-ocr.pdf'),
    'maximae-quidem': ('Maximae quidem', 'Sobre a Igreja na Baviera', 'Carta', 'Pio IX',
        '18 de agosto de 1864', 1864, 'latim', 'la', 'Pii IX P. M. Acta, parte I, vol. 4, p. 674-680', None,
        'https://archive.org/details/piiixpontificis00ixgoog'),
    'ubi-urbaniano': ('Ubi urbaniano', 'Sobre a perseguição à Igreja na Polônia e no Império russo', 'Carta', 'Pio IX',
        '30 de julho de 1864', 1864, 'latim', 'la', 'Pii IX P. M. Acta, parte I, vol. 4, p. 657-664', None,
        'https://archive.org/details/piiixpontificis00ixgoog'),
    'incredibili': ('Incredibili', 'Sobre a perseguição à Igreja na Nova Granada', 'Carta encíclica', 'Pio IX',
        '17 de setembro de 1863', 1863, 'latim', 'la', 'Pii IX P. M. Acta, parte I, vol. 4, p. 622-628', None,
        'https://archive.org/details/piiixpontificis00ixgoog'),
    'amantissimus': ('Amantissimus', 'Sobre o cuidado das Igrejas de rito oriental', 'Carta encíclica', 'Pio IX',
        '8 de abril de 1862', 1862, 'latim', 'la', 'Pii IX P. M. Acta, parte I, vol. 4, p. 424-436', None,
        'https://archive.org/details/piiixpontificis00ixgoog'),
    'nullis-certe-verbis': ('Nullis certe verbis', 'Sobre o principado civil da Santa Sé', 'Carta encíclica', 'Pio IX',
    '19 de janeiro de 1860', 1860, 'latim', 'la', 'Pii IX P. M. Acta, parte I, vol. 3, p. 129-136', None,
    'https://archive.org/details/piiixpontificis00ixgoog'),
    'omnem-sollicitudinem': ('Omnem Sollicitudinem', 'Sobre o rito greco-rutênio e a Diocese de Chelm', 'Carta', 'Pio IX',
        '13 de maio de 1874', 1874, 'latim', 'la', 'ASS 7 (1872-1873), p. 629-634', None,
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1872-1873_7'),
    'vix-dum-a-nobis': ('Vix Dum a Nobis', 'Sobre as leis eclesiásticas do Império Austríaco', 'Carta encíclica', 'Pio IX',
        '7 de março de 1874', 1874, 'latim', 'la', 'ASS 7 (1872-1873), p. 565-573', None,
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1872-1873_7'),
    'in-magnis-illis': ('In Magnis Illis', 'Sobre o pseudobispo de Haarlem, consagrado pelo jansenista de Deventer', 'Carta encíclica',
        'Pio IX', '27 de dezembro de 1873', 1873, 'latim', 'la', 'Pii IX P. M. Acta, parte I, vol. 6, p. 287-291', None,
        'https://archive.org/details/piiixpontificis01_5'),
    'etsi-multa': ('Etsi Multa', 'A Igreja na Itália, Alemanha e Suíça', 'Carta encíclica', 'Pio IX',
        '21 de novembro de 1873', 1873, 'latim', 'la', 'ASS 7 (1872-1873), p. 496-512', None,
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1872-1873_7'),
    'quartus-supra': ('Quartus supra', 'Sobre o cisma da Igreja armênia', 'Carta encíclica', 'Pio IX',
        '6 de janeiro de 1873', 1873, 'latim', 'la', 'ASS 7 (1872-1873), p. 244-274',
        'https://www.vatican.va/content/pius-ix/la/documents/enciclica-quartus-supra-6-gennaio-1873.html',
        'https://www.vatican.va/archive/ass/documents/ASS-07-1872-73-ocr.pdf'),
    'quae-in-patriarchatu': ('Quae in Patriarchatu', 'Sobre a Igreja caldeia e o Patriarca José Audo', 'Carta encíclica', 'Pio IX',
        '1.º de setembro de 1876', 1876, 'latim', 'la', 'ASS 10 (1877), p. 3-37', None,
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1877_10'),
    'exortae-in-ista': ('Exortae in ista', 'Sobre a maçonaria nas irmandades do Brasil', 'Carta apostólica', 'Pio IX',
        '29 de abril de 1876', 1876, 'latim', 'la', 'ASS 9 (1876), p. 338-342', None,
        'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1876_9'),
    'graves-ac-diuturnae': ('Graves ac diuturnae', 'Sobre a Igreja na Suíça', 'Carta apostólica', 'Pio IX',
        '23 de março de 1875', 1875, 'latim', 'la', 'ASS 8 (1874-1875), p. 369-373',
        'https://www.vatican.va/content/pius-ix/la/documents/litterae-apostolicae-graves-ac-diuturnae-23-martii-1875.html',
        'https://www.vatican.va/archive/ass/documents/ASS-08-1874-75-ocr.pdf'),
    'quod-nunquam': ('Quod nunquam', 'Sobre a Igreja na Prússia', 'Carta encíclica', 'Pio IX',
        '5 de fevereiro de 1875', 1875, 'latim', 'la', 'ASS 8 (1874-1875), p. 251-255', None,
        'https://www.vatican.va/archive/ass/documents/ASS-08-1874-75-ocr.pdf'),
    'gravibus-ecclesiae': ('Gravibus Ecclesiae', 'Sobre o Jubileu de 1875', 'Carta encíclica', 'Pio IX',
        '24 de dezembro de 1874', 1874, 'latim', 'la', 'ASS 8 (1874-1875), p. 181-192',
        'https://www.vatican.va/content/pius-ix/la/documents/epistola-encyclica-gravibus-ecclesiae-24-decembris-1874.html',
        'https://www.vatican.va/archive/ass/documents/ASS-08-1874-75-ocr.pdf'),
    'qui-nuper': ('Qui Nuper', 'Sobre a sedição nos Estados Pontifícios', 'Carta encíclica', 'Pio IX',
        '18 de junho de 1859', 1859, 'latim', 'la', 'Pii IX P. M. Acta, parte I, vol. 3, p. 82-83', None,
        'https://archive.org/details/piiixpontificis00ixgoog'),
    'cum-sancta-mater-ecclesia': ('Cum Sancta Mater Ecclesia', 'Sobre a oração pública pela paz da Igreja',
        'Carta encíclica', 'Pio IX', '27 de abril de 1859', 1859, 'latim', 'la',
        'Pii IX P. M. Acta, parte I, vol. 3, p. 64-66', None,
        'https://archive.org/details/piiixpontificis00ixgoog'),
    'amantissimi-redemptoris': ('Amantissimi Redemptoris', 'Sobre a Missa que os párocos devem aplicar pelo povo',
        'Carta encíclica', 'Pio IX', '3 de maio de 1858', 1858, 'latim', 'la',
        'Pii IX P. M. Acta, parte I, vol. 4, p. 17-27', None, 'https://archive.org/details/piiixpontificis00ixgoog'),
    'cum-nuper': ('Cum Nuper', 'Aos bispos das Duas Sicílias, sobre o clero e a formação da juventude', 'Carta encíclica',
        'Pio IX', '20 de janeiro de 1858', 1858, 'latim', 'la', 'Pii IX P. M. Acta, parte I, vol. 4, p. 8-16', None,
        'https://archive.org/details/piiixpontificis00ixgoog'),
    'singulari-quidem': ('Singulari Quidem', 'Sobre a Igreja na Áustria', 'Carta encíclica', 'Pio IX',
        '17 de março de 1856', 1856, 'latim', 'la', 'Pii IX Pontificis Maximi Acta, pars I, vol. II, p. 510-530', None,
        'https://archive.org/details/ActaPiiIXII'),
    'optime-noscitis-1855': ('Optime noscitis', 'Aos bispos da Áustria, sobre a execução da Convenção', 'Carta encíclica',
        'Pio IX', '5 de novembro de 1855', 1855, 'latim', 'la',
        'Pii IX Pontificis Maximi Acta, parte I, vol. 2, p. 485-491', None,
        'https://archive.org/details/ActaPiiIXII'),
    'apostolicae-nostrae-caritatis': ('Apostolicae Nostrae Caritatis', 'Sobre as orações pela paz e o Jubileu de 1854',
        'Carta encíclica', 'Pio IX', '1º de agosto de 1854', 1854, 'latim', 'la',
        'Pii IX P. M. Acta, parte I, vol. 1, p. 587-593', None,
        'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme'),
    'optime-noscitis-1854': ('Optime noscitis', 'Sobre a Universidade Católica da Irlanda', 'Carta encíclica', 'Pio IX',
        '20 de março de 1854', 1854, 'latim', 'la', 'Atti del Sommo Pontefice Pio IX, vol. I, p. 580-586', None,
        'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme'),
    'neminem-vestrum': ('Neminem Vestrum', 'Sobre as divisões entre os armênios católicos', 'Carta encíclica', 'Pio IX',
        '2 de fevereiro de 1854', 1854, 'latim', 'la', 'Pii IX P. M. Acta, parte I, vol. 1, p. 561-579', None,
        'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme'),
    'probe-noscitis-venerabiles': ('Probe Noscitis Venerabiles', 'Sobre a disciplina do clero', 'Carta encíclica', 'Pio IX',
        '17 de maio de 1852', 1852, 'latim', 'la', 'Pii IX P. M. Acta, parte I, vol. 1, p. 361-365', None,
        'https://archive.org/details/1846-1878-ss-pius-ix-pontificis-maximi-acta-pars-i-vol-01-lt'),
    'ex-aliis-nostris': ('Ex Aliis Nostris', 'Sobre a indulgência em forma de Jubileu', 'Carta encíclica', 'Pio IX',
        '21 de novembro de 1851', 1851, 'latim', 'la', 'Atti del Sommo Pontefice Pio IX, vol. I, p. 348-352', None,
        'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme'),
    'quibus-quantisque': ('Quibus Quantisque', 'Sobre os males da Itália e dos Estados Pontifícios',
        'Alocução', 'Pio IX', '20 de abril de 1849', 1849, 'latim', 'la',
        'Acta SS. D. N. Pii PP. IX (Roma, 1865), p. 29-49', None,
        'https://archive.org/details/actassdnpiippixe00romeuoft'),
    'ubi-primum-1849': ('Ubi Primum', 'Consulta aos bispos sobre a Imaculada Conceição', 'Carta encíclica', 'Pio IX',
        '2 de fevereiro de 1849', 1849, 'latim', 'la', 'Atti del Sommo Pontefice Pio IX, vol. I, p. 162-166', None,
        'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme'),
    'inter-ea': ('Inter Ea', 'Contra as leis que suprimem mosteiros na Suíça', 'Carta encíclica', 'Gregório XVI',
        '1º de abril de 1842', 1842, 'latim', 'la', 'Acta Gregorii Papae XVI, vol. 3, n. CXLVIII, p. 208-209', None,
        'https://archive.org/details/actagregoriipapa0003vinc'),
    'quas-vestro': ('Quas Vestro', 'Sobre os matrimônios mistos na Hungria', 'Carta', 'Gregório XVI',
        '30 de abril de 1841', 1841, 'latim', 'la', 'Acta Gregorii Papae XVI, vol. 3, n. LXXXIV, p. 122-124', None,
        'https://archive.org/details/actagregoriipapa0003vinc'),
    'augustissimam-beatissimi': ('Augustissimam Beatissimi', 'Sobre a restauração da basílica de São Paulo fora dos Muros', 'Carta encíclica',
        'Gregório XVI', '21 de dezembro de 1840', 1840, 'latim', 'la',
        'Acta Gregorii Papae XVI, vol. 3 (1902), n. LVIII, p. 95-97', None,
        'https://archive.org/details/actagregoriipapa0003vinc'),
    'probe-nostis': ('Probe Nostis', 'Sobre a propagação da fé', 'Carta encíclica', 'Gregório XVI',
        '18 de setembro de 1840', 1840, 'latim', 'la', 'Acta Gregorii Papae XVI, vol. 3 (1902), n. XLIV, p. 83-86', None,
        'https://archive.org/details/actagregoriipapa0003vinc'),
    'quo-graviora-1833': ('Quo Graviora', 'Contra os novadores da província do Alto Reno', 'Carta encíclica', 'Gregório XVI',
        '4 de outubro de 1833', 1833, 'latim', 'la', 'vol. 1 (1901), n. CCLXXIII, p. 307-310', None,
        'https://archive.org/details/actagregoriipapa0001vinc'),
    'cum-primum-1832': ('Cum Primum', 'Sobre a obediência aos poderes constituídos (a insurreição polonesa)', 'Carta encíclica',
        'Gregório XVI', '9 de junho de 1832', 1832, 'latim', 'la', 'vol. 1 (1901), n. CXL, p. 143-144', None,
        'https://archive.org/details/actagregoriipapa0001vinc'),
    'le-armi-valorose': ('Le Armi Valorose', 'Aos súditos das Legações, na retirada das tropas austríacas', 'Carta encíclica',
        'Gregório XVI', '12 de julho de 1831', 1831, 'italiano', 'it',
        'Acta Gregorii Papae XVI, vol. 1 (1901), n. XLII, p. 31-32', None,
        'https://archive.org/details/actagregoriipapa0001vinc'),
    'quel-dio': ('Quel Dio', 'Sobre o fim da insurreição nos Estados Pontifícios', 'Carta encíclica', 'Gregório XVI',
        '5 de abril de 1831', 1831, 'italiano', 'it', 'Acta Gregorii Papae XVI, vol. I (1901), p. 11-13',
        None,
        None),
    'quo-graviora-1825': ('Quo Graviora', 'Contra as sociedades secretas', 'Constituição apostólica', 'Leão XII',
        '13 de março de 1825', 1825, 'latim', 'la', 'Bullarii Romani Continuatio, t. VIII (Prato, 1854), const. CIII, p. 327-338', None,
        'https://archive.org/details/bub_gb_LyRTtyaBPxoC'),
    'charitate-christi': ('Charitate Christi', 'Sobre a extensão do jubileu a todo o orbe católico', 'Carta encíclica', 'Leão XII',
        '25 de dezembro de 1825', 1825, 'latim', 'la',
        'Bullarii Romani continuatio, t. VIII (Prato, 1854), const. CXIV, p. 351-357', None,
        'https://archive.org/details/bub_gb_LyRTtyaBPxoC'),
    'ad-plurimas': ('Ad Plurimas', 'Sobre a reconstrução da basílica de São Paulo', 'Carta encíclica', 'Leão XII',
        '25 de janeiro de 1825', 1825, 'latim', 'la',
        'Bullarii Romani continuatio, t. VIII (Prato, 1854), const. LXXIX, p. 278-280', None,
        'https://archive.org/details/bub_gb_LyRTtyaBPxoC'),
    'quod-hoc-ineunte': ('Quod Hoc Ineunte', 'Anúncio do Jubileu de 1825', 'Bula', 'Leão XII',
        '24 de maio de 1824', 1824, 'latim', 'la', 'Bullarii Romani continuatio, t. VIII (Prato, 1854), const. XXXVI, p. 64-68',
        None, 'https://archive.org/details/bub_gb_LyRTtyaBPxoC'),
    'il-trionfo': ('Il Trionfo', 'Derrota de Napoleão: o regresso do Papa aos seus súditos', 'Proclamação', 'Pio VII',
        '4 de maio de 1814', 1814, 'italiano', 'it', 'Cesena, 4 de maio de 1814 (Placucci, Forlì, 1822, p. 50-52)',
        'https://www.vatican.va/content/pius-vii/it/documents/enciclica-il-trionfo-4-maggio-1814.html',
        'https://archive.org/details/bub_gb_GT2zfL2aP9UC'),
    'diu-satis': ('Diu Satis', 'Sobre a situação difícil da Igreja', 'Carta encíclica', 'Pio VII',
        '15 de maio de 1800', 1800, 'latim', 'la', 'Bullarium, t. XI (Roma, 1846), p. 21-25', None, None),
    'ad-nostras-manus': ('Ad Nostras Manus', 'Contra o falso bispo de Agra, «vigário apostólico»', 'Carta apostólica',
        'Pio VI', '31 de julho de 1793', 1793, 'latim', 'la',
        'Bullarii Romani continuatio, t. IX (Roma, 1845), const. CMXLIX, p. 334-335', None,
        'https://archive.org/details/BRC-Tomo-09'),
    'ignotae-nemini': ('Ignotae Nemini', 'Em socorro dos clérigos franceses exilados, aos eclesiásticos da Alemanha',
        'Carta encíclica', 'Pio VI', '21 de novembro de 1792', 1792, 'latim', 'la',
        'Bullarii Romani continuatio, t. IX (Roma, 1845), const. CMXVIII, p. 252-253', None,
        'https://archive.org/details/bub_gb_OUU--dWw46EC'),
    'ubi-lutetiam': ('Ubi Lutetiam', 'Ampliação das faculdades de absolver os que prestaram o juramento cívico e os intrusos',
        'Breve', 'Pio VI', '13 de junho de 1792', 1792, 'latim', 'la',
        'Bullarii Romani continuatio, t. IX (Roma, 1845), const. CMI, p. 222-226', None,
        'https://archive.org/details/bub_gb_OUU--dWw46EC'),
    'dum-nos': ('Dum Nos', 'Contra as leis francesas em Avinhão e no Condado Venaissino', 'Breve', 'Pio VI',
        '19 de abril de 1792', 1792, 'latim', 'la',
        'Bullarii Romani continuatio, t. IX (Roma, 1845), const. DCCCXCIII, p. 197-200', None,
        'https://archive.org/details/BRC-Tomo-09'),
    'in-gravissimis': ('In Gravissimis', 'Faculdades concedidas aos bispos da França', 'Breve', 'Pio VI',
        '19 de março de 1792', 1792, 'latim', 'la',
        'Bullarii Romani continuatio, t. IX (Roma, 1845), const. DCCCLXXXIII, p. 168-171', None,
        'https://archive.org/details/BRC-Tomo-09'),
    'novae-hae-litterae': ('Novae Hae Litterae', 'Contra a constituição civil do clero', 'Carta encíclica', 'Pio VI',
        '19 de março de 1792', 1792, 'italiano', 'it',
        'Bullarii Romani continuatio, t. IX (Roma, 1845), const. DCCCLXXXIV, p. 171-179', None,
        'https://archive.org/details/BRC-Tomo-09'),
    'adeo-nota': ('Adeo Nota', 'Sobre a rebelião de Avinhão e do Condado Venaissino', 'Carta encíclica', 'Pio VI',
        '23 de abril de 1791', 1791, 'latim', 'la',
        'Bullarii Romani continuatio, t. IX (Roma, 1845), const. DCCCXXXIX, p. 19-27', None,
        'https://archive.org/details/BRC-Tomo-09'),
    'charitas': ('Charitas', 'Condena o juramento cívico do clero da França', 'Carta encíclica', 'Pio VI',
        '13 de abril de 1791', 1791, 'latim', 'la',
        'Bullarii Romani continuatio, t. IX (Roma, 1845), const. DCCCXXXVIII, p. 11-19', None,
        'https://archive.org/details/BRC-Tomo-09'),
    'inscrutabile-divinae-sapientiae': ('Inscrutabile Divinae Sapientiae', 'Sobre os deveres dos bispos e os erros do tempo',
        'Carta encíclica', 'Pio VI', '25 de dezembro de 1775', 1775, 'latim', 'la',
        'Bullarii Romani continuatio, t. V (Roma, 1842), const. LXXII, p. 176-180', None,
        'https://archive.org/details/BRC-Tomo-05'),
    'salutis-nostrae': ('Salutis Nostrae', 'Proclamação do jubileu do ano santo de 1775', 'Bula',
        'Clemente XIV', '30 de abril de 1774', 1774, 'latim', 'la',
        'Bullarii Romani continuatio, t. IV (Roma, 1841), const. CCCVII, p. 704-707', None,
        'https://archive.org/details/BRC-Tomo-04'),
    'cum-summi-apostolatus': ('Cum Summi Apostolatus', 'Aos bispos, no começo do pontificado', 'Carta encíclica',
        'Clemente XIV', '12 de dezembro de 1769', 1769, 'latim', 'la',
        'Bullarii Romani continuatio, t. IV (Roma, 1841), const. XXI, p. 63-66', None,
        'https://archive.org/details/BRC-Tomo-04'),
    'quam-graviter': ('Quam Graviter', 'Contra os decretos do Conselho Real da França sobre o poder da Igreja',
        'Carta encíclica', 'Clemente XIII', '25 de junho de 1766', 1766, 'latim', 'la',
        'Bullarii Romani continuatio, t. III (Roma, 1838), const. DXLVII, p. 196-197', None,
        'https://archive.org/details/BRC-Tomo-03'),
    'quanta-auxilii': ('Quanta Auxilii', 'Aos bispos da França reunidos em assembleia, sobre os males da Igreja',
        'Carta apostólica', 'Clemente XIII', '8 de maio de 1765', 1765, 'latim', 'la',
        'Bullarii Romani continuatio, t. III (Roma, 1838), const. CDLXVI, p. 69-71', None,
        'https://archive.org/details/BRC-Tomo-03'),
    'ubi-primum-accepimus': ('Ubi Primum Accepimus', 'Aos príncipes eleitores, sobre a eleição do Rei dos Romanos',
        'Carta apostólica', 'Clemente XIII', '14 de janeiro de 1764', 1764, 'latim', 'la',
        'Bullarii Romani continuatio, t. II (Roma, 1837), const. CCCXCV, p. 435-436', None,
        'https://archive.org/details/BRC-Tomo-02'),
    'quanto-in-dolore': ('Quanto in Dolore', 'Aos bispos da França, sobre as injúrias à Igreja e a perseguição à Sociedade de Jesus',
        'Carta apostólica', 'Clemente XIII', '9 de junho de 1762', 1762, 'latim', 'la',
        'Bullarii Romani continuatio, t. II (Roma, 1837), const. CCLXXXIII, p. 247-248', None,
        'https://archive.org/details/BRC-Tomo-02'),
    'in-dominico-agro': ('In Dominico Agro', 'Sobre o Catecismo Romano e a instrução uniforme dos fiéis',
        'Carta encíclica', 'Clemente XIII', '14 de junho de 1761', 1761, 'latim', 'la',
        '_Bullarii Romani continuatio_, t. II (Roma, 1837), const. CCXXIX, p. 134-136', None,
        'https://archive.org/details/BRC-Tomo-02'),
    'inscrutabili-divinae-sapientiae': ('Inscrutabili Divinae Sapientiae', 'Jubileu universal no início do pontificado',
        'Carta apostólica', 'Clemente XIV', '12 de dezembro de 1769', 1769, 'latim', 'la',
        'Bullarii Romani continuatio, t. IV (Roma, 1840), const. XX, p. 61-63', None,
        'https://archive.org/details/BRC-Tomo-04'),
    'decet-quam-maxime': ('Decet Quam Maxime', 'Sobre os abusos das taxas nas cúrias eclesiásticas', 'Carta encíclica',
        'Clemente XIV', '21 de setembro de 1769', 1769, 'latim', 'la',
        'Bullarii Romani continuatio, t. IV (Roma, 1841), const. XIV, p. 40-53', None,
        'https://archive.org/details/BRC-Tomo-04'),
    'accedamus-cum-fiducia': ('Accedamus Cum Fiducia', 'Sobre o jubileu extraordinário para Roma e o Estado Pontifício',
        'Carta apostólica', 'Clemente XIII', '25 de junho de 1768', 1768, 'latim', 'la',
        'Bullarii Romani continuatio, t. III (Roma, 1838), const. DCLXXI, p. 519-520', None,
        'https://archive.org/details/BRC-Tomo-03'),
    'summa-quae': ('Summa Quae', 'Aos bispos da Polônia',
        'Carta apostólica', 'Clemente XIII', '6 de janeiro de 1768', 1768, 'latim', 'la',
        'Bullarii Romani continuatio, t. III (Roma, 1838), const. DCLII, p. 480-481', None,
        'https://archive.org/details/BRC-Tomo-03'),
    'christianae-reipublicae': ('Christianae Reipublicae', 'Contra os livros que atacam a fé e os costumes',
        'Carta encíclica', 'Clemente XIII', '25 de novembro de 1766', 1766, 'latim', 'la',
        'Bullarii Romani continuatio, t. III (Roma, 1838), const. DLXVI, p. 225-227', None,
        'https://archive.org/details/BRC-Tomo-03'),
    'appetente-sacro': ('Appetente Sacro', 'Sobre o jejum da Quaresma', 'Carta encíclica',
        'Clemente XIII', '20 de dezembro de 1759', 1759, 'latim', 'la',
        'Bullarii Romani continuatio, t. I (Roma, 1835), const. CIV, p. 270-271', None,
        'https://archive.org/details/BRC-Tomo-01'),
    'cum-primum-1759': ('Cum Primum', 'Sobre o comércio e os negócios seculares dos clérigos', 'Carta encíclica',
        'Clemente XIII', '17 de setembro de 1759', 1759, 'latim', 'la',
        'Bullarii Romani continuatio, t. I (Roma, 1835), const. LXXXVII, p. 227-231', None,
        'https://archive.org/details/BRC-Tomo-01'),
    'pastoralis-officii-1759': ('Pastoralis Officii', 'Sobre o asilo eclesiástico no Reino da Sardenha', 'Breve',
        'Clemente XIII', '21 de março de 1759', 1759, 'latim', 'la',
        'Bullarii Romani continuatio, t. I (Roma, 1835), const. XLVI, p. 105-107', None,
        'https://archive.org/details/BRC-Tomo-01'),
    'a-quo-die': ('A Quo Die', 'Recomendações gerais aos bispos', 'Carta encíclica', 'Clemente XIII',
        '14 de setembro de 1758', 1758, 'latim', 'la', 'Bullarii Romani continuatio, t. I (Roma, 1835), const. IX, p. 27-34', None,
        'https://archive.org/details/BRC-Tomo-01'),
    'venimus-in-altitudinem': ('Venimus in Altitudinem', 'Jubileu universal para o início do pontificado', 'Breve',
        'Clemente XIII', '11 de setembro de 1758', 1758, 'latim', 'la',
        'Bullarii Romani continuatio, t. I (Roma, 1835), const. VIII, p. 25-27', None,
        'https://archive.org/details/BRC-Tomo-01'),
    'quod-provinciale': ('Quod Provinciale', 'Sobre os cristãos da Albânia que usam nomes muçulmanos', 'Carta encíclica',
        'Bento XIV', '1º de agosto de 1754', 1754, 'latim', 'la', 'Bullarium, t. III (Prato, 1846), const. XXXVII, p. 199-201',
        None, 'https://archive.org/details/benedictixivdela0003unse'),
    'cum-religiosi-aeque': ('Cum Religiosi Aeque', 'Sobre o ensino da doutrina cristã', 'Carta encíclica',
        'Bento XIV', '26 de junho de 1754', 1754, 'latim', 'la', 'Bullarium, t. III (Prato, 1846), const. XXXV, p. 196-198',
        None, 'https://archive.org/details/benedictixivdela0003unse'),
    'a-quo-primum': ('A Quo Primum', 'Sobre os judeus que vivem nas mesmas cidades que os cristãos', 'Carta encíclica',
        'Bento XIV', '14 de junho de 1751', 1751, 'latim', 'la', 'Bullarium, t. III (1753), const. XLIX, p. 390-393', None,
        'https://archive.org/details/A210106'),
    'magno-cum-animi': ('Magno Cum Animi', 'Sobre os oratórios privados em casas de leigos', 'Carta encíclica',
        'Bento XIV', '2 de junho de 1751', 1751, 'latim', 'la',
        'Bullarium, t. III (Roma, 1753), const. XLVIII, p. 377-390', None,
        'https://archive.org/details/A210106'),
    'elapso-proxime-anno': ('Elapso Proxime Anno', 'Sobre a retirada, da igreja, dos hereges e de outros foragidos',
        'Carta encíclica', 'Bento XIV', '20 de fevereiro de 1751', 1751, 'latim', 'la',
        'Bullarium, t. III (Roma, 1753), const. XL, p. 331-335', None,
        'https://archive.org/details/A210106'),
    'quam-grave': ('Quam Grave', 'Sobre os que celebram Missa sem terem recebido a ordem sacerdotal',
        'Carta encíclica', 'Bento XIV', '2 de agosto de 1757', 1757, 'latim', 'la',
        'Bullarium, ed. de Prato (1846), t. III, const. LXX, p. 425-429', None,
        'https://archive.org/details/benedictixivdela0003unse'),
    'ex-omnibus-christiani': ('Ex Omnibus Christiani Orbis Regionibus',
        'Sobre o Viático negado aos refratários à bula Unigenitus', 'Carta encíclica',
        'Bento XIV', '16 de outubro de 1756', 1756, 'latim', 'la',
        'Bullarium, t. III (Prato, 1846), const. LXII, p. 384-386', None,
        'https://archive.org/details/benedictixivdela0003unse'),
    'ex-quo-primum': ('Ex Quo Primum', 'Sobre a nova edição do Eucológio grego', 'Carta encíclica', 'Bento XIV',
        '1º de março de 1756', 1756, 'latim', 'la',
        'Bullarium, t. 3 (Prato, 1846), const. LIV, p. 299-329', None,
        'https://archive.org/details/benedictixivdela0003unse'),
    'allatae-sunt': ('Allatae Sunt', 'Sobre os ritos orientais, aos missionários do Oriente', 'Carta encíclica',
        'Bento XIV', '26 de julho de 1755', 1755, 'latim', 'la',
        'Bullarium, t. III, parte II (= Opera omnia, t. XVII, parte II; Prato, 1847), const. LVII, p. 249-272', None,
        'https://archive.org/details/benedictixivdela0003unse'),
    'peregrinantes': ('Peregrinantes', 'Proclamação do Jubileu universal do ano santo de 1750', 'Bula',
        'Bento XIV', '5 de maio de 1749', 1749, 'latim', 'la',
        'Bullarium, t. III (Prato, 1846), const. XVII, p. 108-112', None,
        'https://archive.org/details/benedictixivdela0003unse'),
}
TITULO_ORIGINAL = {  # id: o título do original, quando não é o de DOCS
    'profissao-de-fe-tridentina': 'Iniunctum Nobis',
    'trento-sessao-22': 'Concilium Tridentinum, Sessio XXII',
    'trento-sessao-13': 'Concilium Tridentinum, Sessio XIII',
    'trento-sessao-6': 'Concilium Tridentinum, Sessio VI',
    'trento-sessao-4': 'Concilium Tridentinum, Sessio IV',
    'latrao-iv': 'Concilium Lateranense IV',
    'niceia-ii': 'Ὅρος τῆς ἁγίας μεγάλης καὶ οἰκουμενικῆς ἐν Νικαίᾳ συνόδου τὸ δεύτερον',
    'orange-ii': 'Concilium Arausicanum II',
    'simbolo-quicumque': 'Symbolum Quicumque',
    'calcedonia': 'Ἡ ἐν Χαλκηδόνι Σύνοδος',
    'niceia-i': 'Ἡ ἐν Νικαίᾳ Σύνοδος',
    'simbolo-niceno-constantinopolitano': 'Symbolum Nicaenum-Constantinopolitanum',
    'simbolo-dos-apostolos': 'Symbolum Apostolorum',
    'comissao-biblica-genesis': 'De charactere historico trium priorum capitum Geneseos',
    'constantinopla-i': 'Ἡ ἐν Κωνσταντινουπόλει Σύνοδος',
    'efeso': 'Ἡ ἐν Ἐφέσῳ Σύνοδος',
    'trento-sessao-14': 'Concilium Tridentinum, Sessio XIV',
    'trento-sessao-21': 'Concilium Tridentinum, Sessio XXI',
    'trento-sessao-23': 'Concilium Tridentinum, Sessio XXIII',
    'trento-sessao-24': 'Concilium Tridentinum, Sessio XXIV',
    'trento-sessao-25': 'Concilium Tridentinum, Sessio XXV',
    'in-eminenti': 'In eminenti apostolatus specula',
    'regnans-in-excelsis': 'Regnans in excelsis',
    'profissao-de-miguel-paleologo': 'Professio fidei Michaelis Palaeologi imperatoris',
    'eius-exemplo': 'Eius exemplo',
    'formula-de-hormisdas': 'Libellus fidei',
    'constantinopla-ii': 'Concilium Constantinopolitanum II',
    'constantinopla-iii': 'Ἡ ἁγία καὶ μεγάλη καὶ οἰκουμενικὴ σύνοδος',
    'clemente-romano-aos-corintios': 'Πρὸς Κορινθίους',
    'erros-de-abelardo': 'Testante Apostolo',
    'ad-nostrum-qui': 'Ad nostrum qui',
    'in-agro-dominico': 'In agro dominico',
    'cartago-418': 'Concilium Carthaginense (a. 418)',
    'indiculus': 'Praeteritorum Sedis Apostolicae episcoporum auctoritates',
    'latrao-649': 'Concilium Lateranense Romanum sub Martino I',
    'tomus-damasi': 'Confessio fidei catholicæ',
    'toledo-xi': 'Concilium Toletanum XI',
    'toledo-i': 'Concilium Toletanum I',
    'constantinopla-543': 'Ἀναθεματισμὸς κατὰ Ὠριγένους',
    'quiercy-853': 'Capitula quatuor apud Carisiacum contra Praedestinatianos constituta',
    'valence-855': 'Concilium Valentinum III',
    'constantinopla-iv': 'Concilium Constantinopolitanum IV',
    'arles-473': 'Epistola Lucidi presbyteri',
    'friuli-796': 'Concilium Foroiuliense',
    'toledo-xvi': 'Concilium Toletanum XVI',
    'consulenti-tibi': 'Epistola Innocentii I ad Exsuperium episcopum Tolosanum',
    'braga-i': 'Concilium Bracarense primum',
    'zacarias-745': 'Concilium Romanum II. De haereticis Aldeberto et Clemente',
    'reims-1148': 'Fidei symbolum contra praecedentes errores Giliberti',
    'autrecourt': 'Discussio et reprobatio errorum magistri Nicolai de Ultricuria',
    'proposicoes-laxistas-1679': 'Decretum Sancti Officii',
    'proposicoes-jansenistas-1690': 'Triginta et una propositiones damnatae',
    'toledo-iv-633': 'Concilium Toletanum IV',
    'toledo-vi-638': 'Concilium Toletanum VI',
    'dionisio-262': 'Ἐπιστολὴ Διονυσίου πρὸς Διονύσιον',
    'comissao-biblica-1905': 'Ex Commissione Biblica',
    'constanca-wyclif-hus': 'Concilium Constantiense: articuli Joannis Wicleff et Joannis Hus damnati',
    'bautain-1840': 'Theses a Bautainio subscriptae',
    'bonnetty-1855': 'Theses contra Traditionalismum',
    'berengario': 'Iusiurandum Berengarii',
    'proposicoes-laxistas-1665': 'Propositiones damnatae ab Alexandro VII',
    'comissao-biblica-1906': 'De Mosaica authentia Pentateuchi',
    'comissao-biblica-1907': 'De auctore et veritate historica quarti Evangelii',
    'comissao-biblica-1908': 'Ex Commissione de Re Biblica',
    'comissao-biblica-1911': 'De auctore, de tempore compositionis et de historica veritate Evangelii secundum Matthaeum',
    'comissao-biblica-1912': 'Commissio Pontificia de re Biblica',
    'flaviano-448': 'Ἡ ἐν Κωνσταντινουπόλει Σύνοδος (448)',
    'trento-sessao-5': 'Concilium Tridentinum, Sessio V',
    'trento-sessao-7': 'Concilium Tridentinum, Sessio VII',
    'teses-tomistas-1914': 'Theses quaedam, in doctrina S. Thomae Aquinatis contentae, et a philosophiae magistris propositae, adprobantur',
    'licet-ea-quae': 'Licet ea quae de nostro mandato',
    'inter-multiplices-1690': 'Inter Multiplices',
    'etsi-fraternitatis': 'Etsi Fraternitatis',
    'constanca-sessao-13': 'Concilium Constantiense, sessio XIII: decretum Cum in nonnullis',
    'quilibet-tyrannus': 'Concilium Constantiense, sessio XV: condemnatio illius propositionis, Quilibet tyrannus',
    'sicut-universitatis-conditor': 'Sicut universitatis conditor; Novit ille',
    'confidimus-quidem': 'Confidimus quidem; Ea gratia',
    'inter-ceteras': 'Inter Caeteras',
    'constitutum-vigilii': 'Constitutum Vigilii papae de tribus capitulis',
    'omnium-bonorum-spes': 'Epistola Agathonis et Romanae synodi',
    'quum-diuturnum': 'Cum diuturnum',
    'quo-graviora-1825': 'Quo graviora',
}
DATAS = {  # id: a linha de datas, quando «<papa>, <ano>» não serve (símbolos sem autor conhecido)
    'simbolo-quicumque': 'c. 500, autor anônimo',
    'simbolo-niceno-constantinopolitano': 'Concílio de Constantinopla I, 381; forma latina do Missal Romano',
    'simbolo-dos-apostolos': 'séc. III (o antigo símbolo romano); forma atual, séc. VIII',
    'clemente-romano-aos-corintios': 'São Clemente I, c. 96',
    'indiculus': 'c. 435-442, atribuído a São Celestino I',
    'quiercy-853': 'Sínodo de Quiercy, 853',
    'valence-855': 'Sínodo de Valence, 855',
    'friuli-796': 'Sínodo de Friuli, 796 ou 797',
    'zacarias-745': 'Sínodo de Roma sob o papa Zacarias, 745',
    'reims-1148': 'Concílio de Reims, 1148',
    'ne-super-his': 'João XXII, 1334 (publicada por Bento XII, 1335)',
    'autrecourt': 'Cardeal Guilherme Court, por mandato de Clemente VI, 1346',
    'dionisio-262': 'São Dionísio, papa de 259 a 268; carta de c. 262',
    'comissao-biblica-1905': 'São Pio X, 1905',
    'constanca-wyclif-hus': 'Concílio de Constança, sessão VIII (4 de maio de 1415) e sessão XV (6 de julho de 1415)',
    'bautain-1840': 'Louis-Eugène Bautain, 1840',
    'bonnetty-1855': 'Congregação do Índice, 1855',
    'berengario': 'Sínodos romanos de 1059 e de 1079',
    'proposicoes-laxistas-1665': 'Alexandre VII, 1665 e 1666',
    'comissao-biblica-1906': 'São Pio X, 1906',
    'comissao-biblica-1907': 'São Pio X, 1907',
    'comissao-biblica-1908': 'São Pio X, 1908',
    'comissao-biblica-1911': 'São Pio X, 1911',
    'comissao-biblica-1912': 'São Pio X, 1912',
    'mirabilis-illa-constantia': 'Episcopado alemão, janeiro e fevereiro de 1875; Pio IX, 2 de março de 1875',
    'constanca-sessao-13': 'Concílio de Constança, sessão XIII (15 de junho de 1415)',
    'quilibet-tyrannus': 'Concílio de Constança, sessão XV (6 de julho de 1415)',
    'apostolicam-sedem': 'Inocêncio II, 1130-1143',
    'sicut-universitatis-conditor': 'Inocêncio III, 1198 e 1204',
    'dilectionis-vestrae': 'Pelágio II, 585-586',
    'si-tamen-licet': 'Adriano I, 793-794',
    'institutio-universalis': 'Adriano I, 785-791',
    'confidimus-quidem': 'São Dâmaso I, c. 371 e c. 374',
    'optarem-semper': 'São Sirício, c. 390',
    'de-duabus-naturis': 'São Gelásio I, c. 495',
}
ADJETIVO = {'la': 'latino', 'it': 'italiano', 'de': 'alemão', 'grc': 'grego', 'fr': 'francês'}
ACTA = {'AAS': '_Acta Apostolicae Sedis_', 'ASS': '_Acta Sanctae Sedis_'}
BASE = {  # id: (frase sobre o texto de base, fontes), para os documentos que não estão nas _Acta_ (AAS e ASS)
    'ineffabilis-deus': (
        'O texto de base é o latim oficial, publicado nas _Pii IX Pontificis Maximi Acta_ (parte I, vol. 1, '
        'p. 597-619); como o site da Santa Sé não tem o texto latino e esse volume não está em fac-símile livre, '
        'seguimos duas edições de 1855, a de Roma, em latim e francês, e a de Baltimore, conferidas uma com a '
        'outra (da de Baltimore vêm a grafia e os parágrafos). ',
        [{'nome': 'Litterae apostolicae de dogmatica definitione Immaculatae Conceptionis (Roma, 1855)',
          'url': 'https://archive.org/details/cihm_93378', 'nota': 'latim e francês, em fac-símile'},
         {'nome': 'Official documents connected with the definition of the dogma of the Immaculate Conception '
                  '(Baltimore, 1855)',
          'url': 'https://archive.org/details/DogmaOfTheImmaculateConception', 'nota': 'o latim, em fac-símile'}]),
    'qui-pluribus': (
        'O texto de base é o latim dos _Atti del Sommo Pontefice Pio IX_ (vol. I, p. 4-24), transcrito das '
        'imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Atti del Sommo Pontefice Pio IX, vol. I, p. 4-24',
          'url': 'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme',
          'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Acta SS. D. N. Pii PP. IX ex quibus excerptus est Syllabus (Roma, 1865), p. 3-17',
          'url': 'https://archive.org/details/actassdnpiippix00piusgoog', 'nota': 'a edição usada na conferência'}]),
    'in-supremo-apostolatus': (
        'O texto de base é o latim das _Acta Gregorii Papae XVI_ (vol. 2, Roma, 1901, n. CCLVII, p. 387-388), '
        'transcrito das imagens do volume (o site da Santa Sé só tem o documento em italiano). ',
        [{'nome': 'Acta Gregorii Papae XVI, vol. 2 (Roma, 1901), n. CCLVII, p. 387-388',
          'url': 'https://archive.org/details/actagregoriipapa0002vinc', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Letters of the late Bishop England to the Hon. John Forsyth (Baltimore, 1844), p. vii-viii',
          'url': 'https://archive.org/details/lettersoflatebis00engl_0',
          'nota': 'a impressão romana de 1840, em fac-símile, usada na conferência'}]),
    'auctorem-fidei': (
        'O texto de base é a impressão romana oficial de 1794 (Roma, Tipografia da Reverenda Câmara Apostólica), '
        'transcrita das imagens do volume e conferida com outra impressão do mesmo ano e com o _Bullarii Romani '
        'continuatio_ (t. IX, Roma, 1845, const. CMLXXXV, p. 395 e seguintes); o site da Santa Sé não tem o texto. ',
        [{'nome': 'Damnatio quamplurium propositionum… (Roma, Typographia Rev. Camerae Apostolicae, 1794)',
          'url': 'https://archive.org/details/bub_gb_Cb2mRqdVrPcC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. IX (Roma, 1845), const. CMLXXXV, p. 395 e seguintes',
          'url': 'https://archive.org/details/BRC-Tomo-09', 'nota': 'a edição usada na conferência'}]),
    'vix-pervenit': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV (t. I, Veneza, 1754, const. CXLIII, p. 353-355), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto). ',
        [{'nome': 'Bullarium de Bento XIV, t. I (Veneza, 1754), const. CXLIII, p. 353-355',
          'url': 'https://archive.org/details/bub_gb_tcu6AnCfsqsC', 'nota': 'o texto de base, em fac-símile'}]),
    'immensa-pastorum': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV (t. I, Veneza, 1754, const. XXXVIII, p. 60-62), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com a reimpressão '
        'de Prato (1845). ',
        [{'nome': 'Bullarium de Bento XIV, t. I (Veneza, 1754), const. XXXVIII, p. 60-62',
          'url': 'https://archive.org/details/bub_gb_tcu6AnCfsqsC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Benedicti XIV Opera omnia, t. 15 = Bullarium, t. I (Prato, 1845), const. XXXVIII, p. 123-125',
          'url': 'https://archive.org/details/bub_gb_LN9U_pXq0skC', 'nota': 'a edição usada na conferência'}]),
    'unigenitus': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. XXI, 1871, const. CLXXXVII de '
        'Clemente XI, p. 567-575), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e '
        'conferido com o _Bullarium_ de Roma (t. X, parte 1, 1735) e com a impressão da constituição em '
        'Bolonha (1723). ',
        [{'nome': 'Bullarium Romanum, t. XXI (Turim, 1871), const. CLXXXVII, p. 567-575',
          'url': 'https://archive.org/details/bub_gb_ljX5faJthEEC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium Romanum, t. X, parte 1 (Roma, 1735), const. CLXXXVII, p. 340 e seguintes',
          'url': 'https://archive.org/details/bub_gb_9NqqlzjfsEQC', 'nota': 'a edição usada na conferência'},
         {'nome': 'L. Andruzzi, Clementina constitutio Unigenitus Ecclesiae traditionum vindex (Bolonha, 1723)',
          'url': 'https://archive.org/details/bub_gb_YI_yoTZizAkC',
          'nota': 'a constituição impressa por inteiro, usada na conferência'}]),
    'profissao-de-fe-tridentina': (
        'O texto de base é o latim da bula na edição dos _Canones et decreta_ do Concílio de Trento de Leipzig '
        '(Tauchnitz, 1854, p. 226-228, que repete a romana de 1834), conferido com o _Bullarium Romanum_ de Turim '
        '(t. VII, 1862, const. CVI, p. 327-329) e com outra edição dos _Canones et decreta_ (1845); o site da Santa '
        'Sé não tem o texto. É o texto de 1564, sem os acréscimos feitos à fórmula em 1877, depois do Concílio '
        'Vaticano I. ',
        [{'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (Leipzig, Tauchnitz, 1854), p. 226-228',
          'url': 'https://archive.org/details/canonesetdecreta0000coun', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium Romanum, ed. de Turim, t. VII (1862), const. CVI, p. 327-329',
          'url': 'https://archive.org/details/bullarumdiplomat07cath', 'nota': 'a edição usada na conferência'},
         {'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (1845), p. 263-266',
          'url': 'https://archive.org/details/bub_gb_JKRwbaxjTawC', 'nota': 'outra edição, usada na conferência'}]),
    'trento-sessao-22': (
        'O texto de base é o latim dos _Canones et decreta_ do Concílio na edição romana de 1834 (Propaganda '
        'Fide), reimpressa em Leipzig (Tauchnitz, 1854, p. 116-123), a mesma que Richter reproduz (1853), '
        'conferido palavra a palavra com a edição oficial de 1564 (Roma, Paulo Manúcio, p. 139-147); os '
        'títulos dos capítulos são os da edição de 1834 (a de 1564 só os numera). ',
        [{'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (Leipzig, Tauchnitz, 1854), p. 116-123',
          'url': 'https://archive.org/details/canonesetdecreta0000coun', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Canones, et decreta sacrosancti oecumenici, et generalis Concilii Tridentini (Roma, 1564), p. 139-147',
          'url': 'https://archive.org/details/bub_gb_r8JnbonCTFwC', 'nota': 'a edição oficial, usada na conferência'}]),
    'trento-sessao-13': (
        'O texto de base é o latim da edição oficial dos _Canones et decreta_ do Concílio (Roma, Paulo Manúcio, '
        '1564, p. 71-79), transcrito das imagens do volume e conferido palavra a palavra com a edição de Leipzig '
        '(Tauchnitz, 1854, que repete a romana de 1834); as palavras e a forma dos nomes são as de 1564, e a '
        'grafia foi modernizada (_u_ e _v_, _ae_). ',
        [{'nome': 'Canones, et decreta sacrosancti oecumenici, et generalis Concilii Tridentini (Roma, 1564), p. 71-79',
          'url': 'https://archive.org/details/bub_gb_r8JnbonCTFwC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (Leipzig, Tauchnitz, 1854), p. 55-65',
          'url': 'https://archive.org/details/canonesetdecreta0000coun', 'nota': 'a edição usada na conferência'}]),
    'trento-sessao-6': (
        'O texto de base é o latim da edição oficial dos _Canones et decreta_ do Concílio (Roma, Paulo Manúcio, '
        '1564, fol. 13v-19v), transcrito das imagens do volume e conferido palavra a palavra com a edição de Leipzig '
        '(Tauchnitz, 1854, que repete a romana de 1834); as palavras, a forma dos nomes e as maiúsculas são as de '
        '1564, a grafia foi modernizada (_u_ e _v_, _ae_) e a pontuação é a de Leipzig. ',
        [{'nome': 'Canones et decreta sacrosancti oecumenici et generalis Concilii Tridentini (Roma, 1564), fol. 13v-19v',
          'url': 'https://archive.org/details/gri_canonesetdec00coun', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (Leipzig, Tauchnitz, 1854), p. 25-39',
          'url': 'https://archive.org/details/canonesetdecreta0000coun', 'nota': 'a edição usada na conferência'}]),
    'trento-sessao-4': (
        'O texto de base é o latim da edição oficial dos _Canones et decreta_ do Concílio (Roma, Paulo Manúcio, '
        '1564, p. 20-23), transcrito das imagens do volume e conferido palavra a palavra com a edição de Leipzig '
        '(Tauchnitz, 1854, que repete a romana de 1834); as palavras e a forma dos nomes são as de 1564, e a '
        'grafia foi modernizada (_u_ e _v_, _ae_). ',
        [{'nome': 'Canones, et decreta sacrosancti oecumenici, et generalis Concilii Tridentini (Roma, 1564), p. 20-23',
          'url': 'https://archive.org/details/bub_gb_r8JnbonCTFwC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (Leipzig, Tauchnitz, 1854), p. 15-18',
          'url': 'https://archive.org/details/canonesetdecreta0000coun', 'nota': 'a edição usada na conferência'}]),
    'sublimis-deus': (
        'O texto de base é a própria bula, o pergaminho com o selo de chumbo, que Mariano Cuevas publicou em '
        'fac-símile nos _Documentos inéditos del siglo XVI para la historia de México_ (México, 1914, diante da '
        'p. 88), na transcrição da revista _La Ciencia Tomista_ (1930), conferida com o fac-símile (o site da '
        'Santa Sé não tem o documento). ',
        [{'nome': 'Mariano Cuevas, Documentos inéditos del siglo XVI para la historia de México (México, 1914), '
                  'lâmina diante da p. 88',
          'url': 'https://archive.org/details/ajl4375.0001.001.umich.edu', 'nota': 'a bula original, em fac-símile'},
         {'nome': 'La Ciencia Tomista 42 (1930), p. 57-58',
          'url': 'https://archive.org/details/ciencia-tomista_july-august-1930_42_124',
          'nota': 'a transcrição do fac-símile, que seguimos'},
         {'nome': 'Carlos Gutiérrez, Fray Bartolomé de las Casas (Madrid, 1878), p. 425-429',
          'url': 'https://archive.org/details/fraybartolomdel00castgoog', 'nota': 'outra edição, usada na conferência'}]),
    'exsurge-domine': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. V, 1860, const. XLIV de Leão X, '
        'p. 748-757), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com a '
        'edição romana de Cocquelines (t. III, parte III, 1743) e com o texto da Wikisource latina. ',
        [{'nome': 'Bullarium Romanum, t. V (Turim, 1860), const. XLIV, p. 748-757',
          'url': 'https://archive.org/details/BR-Tomo-05', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarum privilegiorum ac diplomatum Romanorum pontificum amplissima collectio, t. III, parte III '
                  '(Roma, 1743), const. XLIV, p. 487-493',
          'url': 'https://archive.org/details/bub_gb_ToYm2SO0V9kC', 'nota': 'a edição usada na conferência'},
         {'nome': 'Wikisource latina, «Exsurge, Domine»', 'url': 'https://la.wikisource.org/wiki/Exsurge,_Domine',
          'nota': 'outra tradição do texto, usada na conferência'}]),
    'cantate-domino': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. V, 1860, const. XXVII de Eugênio IV, '
        'p. 58-65), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com outro '
        'exemplar do mesmo tomo e com a edição romana de Cocquelines (t. III, parte III, 1743). A bula transcrevia, '
        'depois do § 23, os decretos de união com os gregos (_Laetentur Caeli_) e com os armênios; os dois '
        '_Bullaria_ não os repetem aqui, e eles também ficaram de fora. ',
        [{'nome': 'Bullarium Romanum, t. V (Turim, 1860), const. XXVII, p. 58-65',
          'url': 'https://archive.org/details/BR-Tomo-05', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarum privilegiorum ac diplomatum Romanorum pontificum amplissima collectio, t. III, parte III '
                  '(Roma, 1743), const. XXVII, p. 36-41',
          'url': 'https://archive.org/details/bub_gb_ToYm2SO0V9kC', 'nota': 'a edição usada na conferência'}]),
    'laetentur-caeli': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. V, 1860, const. XXI de Eugênio IV, '
        'p. 39-42), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com a '
        'coleção de Mansi (t. XXXI, Veneza, 1798), que dá o latim ao lado do grego oficial: o decreto foi lido e '
        'assinado nas duas línguas, e traduzimos o latim. Das assinaturas ficam a do Papa e as dos cardeais, como '
        'no _Bullarium_; as dos outros bispos latinos e as dos gregos, a começar pelo imperador João VIII '
        'Paleólogo, ficaram de fora. ',
        [{'nome': 'Bullarium Romanum, t. V (Turim, 1860), const. XXI, p. 39-42',
          'url': 'https://archive.org/details/BR-Tomo-05', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'J. D. Mansi, Sacrorum conciliorum nova et amplissima collectio, t. XXXI (Veneza, 1798), '
                  'col. 1026-1035',
          'url': 'https://archive.org/details/sacrorumconcilio0031jonn',
          'nota': 'a edição usada na conferência, com o texto grego'}]),
    'benedictus-deus': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. IV, 1859, const. V de Bento XII, '
        'p. 345-347), transcrito das imagens do volume e conferido com a edição romana de Cocquelines (t. III, '
        'parte II, 1741), que a de Turim repete, e com os _Annales ecclesiastici_ de Raynaldus (ano de 1336, n. 3), '
        'que trazem a constituição sem o proêmio; nos pontos duvidosos, também com o texto do registro vaticano, '
        'publicado nas _Acta Benedicti XII_ (1958) e no site da Santa Sé. ',
        [{'nome': 'Bullarium Romanum, t. IV (Turim, 1859), const. V, p. 345-347',
          'url': 'https://archive.org/details/BR-Tomo-04', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarum privilegiorum ac diplomatum Romanorum pontificum amplissima collectio, t. III, parte II '
                  '(Roma, 1741), const. V',
          'url': 'https://archive.org/details/A210079', 'nota': 'a edição usada na conferência'},
         {'nome': 'Raynaldus, Annales ecclesiastici, ano de 1336, n. 3 (ed. de Bar-le-Duc, t. 25, p. 50-51)',
          'url': 'https://archive.org/details/annalesecclesias25barouoft',
          'nota': 'outra edição, sem o proêmio, usada na conferência'},
         {'nome': 'Site da Santa Sé, texto em latim (do registro, Acta Benedicti XII, 1958)',
          'url': 'https://www.vatican.va/content/benedictus-xii/la/documents/constitutio-benedictus-deus-29-ian-1336.html',
          'nota': 'usado nas emendas'}]),
    'unam-sanctam': (
        'O texto de base é o latim do _Corpus iuris canonici_ na edição de Emil Friedberg (parte II, Leipzig, '
        '1881, _Extravagantes communes_ I,8,1, col. 1245-1246), transcrito das imagens do volume (o site da '
        'Santa Sé não tem o texto), com as lições do registro original da bula que o aparato de Friedberg dá, '
        'conferidas com o texto do registro publicado por Raynaldus nos _Annales ecclesiastici_ (ano 1302, '
        'n. 13-15). ',
        [{'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), '
                  'Extravagantes communes I,8,1, col. 1245-1246',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'O. Raynaldus, Annales ecclesiastici, ano 1302, n. 13-15, em Baronius, Annales ecclesiastici, '
                  'ed. Theiner, t. 23 (Bar-le-Duc, 1871), p. 303-304',
          'url': 'https://archive.org/details/annalesecclesias23barouoft',
          'nota': 'o texto do registro, usado na conferência'}]),
    'latrao-iv': (
        'O texto de base é o latim da coleção de concílios de Mansi (t. 22, Veneza, 1778, col. 981-990 e '
        '1007-1010), que o dá ao lado de uma tradução grega antiga, transcrito das imagens do volume (o site da '
        'Santa Sé não tem o texto) e conferido com as _Decretales_ de Gregório IX, que recolhem as quatro '
        'constituições, na edição de Friedberg; as palavras são as de Mansi, e a grafia foi modernizada. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 22 (Veneza, 1778), col. 981-990 e 1007-1010',
          'url': 'https://archive.org/details/sacrorumconcilio0000joan_u1u8', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Corpus iuris canonici, ed. Friedberg, t. II, Decretales de Gregório IX (Leipzig, 1879-1881; '
                  'reimpressão de Graz, 1955), X 1.1.1-2, 5.7.13 e 5.38.12',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'a edição usada na conferência'}]),
    'niceia-ii': (
        'O texto de base é o grego da coleção de Mansi (t. 13, Florença, 1767, col. 373-380 e 397-400), '
        'transcrito das imagens do volume e conferido palavra a palavra com o da coleção de Hardouin (t. 4, '
        'Paris, 1714, col. 451-456 e 469-472); o site da Santa Sé não tem o texto. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 13 (Florença, 1767), col. 373-380 e 397-400',
          'url': 'https://archive.org/details/bub_gb_2R_lqw91wXYC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Hardouin, Acta conciliorum et epistolae decretales, t. 4 (Paris, 1714), col. 451-456 e 469-472',
          'url': 'https://archive.org/details/bub_gb_GaOg7ZDWMQ0C', 'nota': 'a edição usada na conferência'}]),
    'orange-ii': (
        'O texto de base é o latim da edição crítica de Friedrich Maassen (_Monumenta Germaniae Historica_, '
        '_Concilia_, t. I, Hannover, 1893, p. 44-54), feita sobre oito manuscritos, transcrito das imagens do '
        'volume e conferido com a edição de Mansi (t. 8, Florença, 1762, col. 711-720, que repete a de Sirmond, '
        '1629); o site da Santa Sé não tem o texto. ',
        [{'nome': 'F. Maassen, Concilia aevi Merovingici (MGH, Concilia, t. I; Hannover, 1893), p. 44-54',
          'url': 'https://archive.org/details/conciliaaevimero01maas', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'J. D. Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 8 (Florença, 1762), '
                  'col. 711-720',
          'url': 'https://archive.org/details/sacrorumconcilio0008joan', 'nota': 'a edição usada na conferência'}]),
    'simbolo-quicumque': (
        'O texto de base é o latim publicado por G. D. W. Ommanney (_A critical dissertation on the Athanasian '
        'Creed_, Oxford, 1897, apêndice E, p. 473-478), que reproduz o texto de Waterland (1724) com as variantes '
        'dos manuscritos, transcrito das imagens do volume e conferido com o de A. E. Burn (_The Athanasian Creed '
        'and its early commentaries_, Cambridge, 1896, p. 4-6), que reconstrói o texto dos manuscritos dos '
        'séculos VIII e IX. ',
        [{'nome': 'G. D. W. Ommanney, A critical dissertation on the Athanasian Creed (Oxford, 1897), apêndice E, p. 473-478',
          'url': 'https://archive.org/details/criticaldisserta00omma', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'A. E. Burn, The Athanasian Creed and its early commentaries (Cambridge, 1896), p. 4-6',
          'url': 'https://archive.org/details/athanasiancreediv4n1burn', 'nota': 'a edição usada na conferência'}]),
    'gelasio-famuli-vestrae-pietatis': (
        'O texto de base é o latim da edição crítica de Andreas Thiel, _Epistolae Romanorum pontificum genuinae_ '
        '(t. I, Braunsberg, 1868, ep. 12 de Gelásio, p. 349-358), transcrito das imagens do volume (o site da Santa '
        'Sé não tem o texto) e conferido com o texto da _Patrologia Latina_ de Migne (vol. 59, col. 41-47). ',
        [{'nome': 'A. Thiel, Epistolae Romanorum pontificum genuinae, t. I (Braunsberg, 1868), ep. 12, p. 349-358',
          'url': 'https://archive.org/details/epistolaeromanor01cath', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Patrologia Latina, vol. 59 (Paris, 1847), col. 41-47 (ep. 8)',
          'url': 'https://archive.org/details/patrologiaecursu0059mign', 'nota': 'a edição usada na conferência'},
         {'nome': 'Wikisource latina, «Epistolae et decreta (Gelasius I)»',
          'url': 'https://la.wikisource.org/wiki/Epistolae_et_decreta_(Gelasius_I)',
          'nota': 'o texto da Patrologia Latina, transcrito'}]),
    'calcedonia': (
        'O texto de base é o grego da coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, '
        't. VII, Florença, 1762: a definição na ação V, col. 108-117; os cânones na ação XV, col. 357-370), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido palavra a palavra com '
        'a edição de W. Bright (Oxford, 1880); as palavras são as de Mansi, e a acentuação, as maiúsculas e a '
        'pontuação seguem o uso moderno de Bright. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. VII (Florença, 1762), '
                  'col. 108-117 e 357-370',
          'url': 'https://archive.org/details/sacrorumconcilio0007joan', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'W. Bright, The Canons of the First Four General Councils (Oxford, 1880), p. 31-47',
          'url': 'https://archive.org/details/canonsoffirstfou00oxfouoft', 'nota': 'a edição usada na conferência'}]),
    'tomus-ad-flavianum': (
        'O texto de base é o latim da edição dos irmãos Pedro e Jerônimo Ballerini (_S. Leonis Magni opera_, '
        'Veneza, 1753-1757, ep. 28), reproduzida por Migne na _Patrologia Latina_ (vol. 54, col. 755-782), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido palavra a palavra com '
        'a edição crítica de E. Schwartz (_Acta conciliorum oecumenicorum_, t. II, vol. 2, parte 1, 1932, '
        'p. 24-33). ',
        [{'nome': 'Patrologia Latina, vol. 54 (Paris, Garnier, 1881), ep. 28, col. 755-782',
          'url': 'https://archive.org/details/patrologiaecursu0054mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'E. Schwartz, Acta conciliorum oecumenicorum, t. II, vol. 2, parte 1 (Berlim e Leipzig, 1932), '
                  'p. 24-33',
          'url': 'https://archive.org/details/ActaConciliorumOecumenicorum.ConciliumUniversaleChalcedonensiscomplete',
          'nota': 'a edição usada na conferência'}]),
    'niceia-i': (
        'O texto de base é o grego da coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, '
        't. II, Florença, 1759, col. 665-678, onde vem ao lado da versão latina de Gentien Hervet), transcrito das '
        'imagens do volume (o site da Santa Sé não tem o texto) e conferido palavra a palavra com a edição de '
        'W. Bright (Oxford, 1880); as palavras são as de Mansi, e a acentuação, as maiúsculas e a pontuação seguem o '
        'uso moderno de Bright. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. II (Florença, 1759), col. 665-678',
          'url': 'https://archive.org/details/sacrorumconcilio0002phil', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'W. Bright, The Canons of the First Four General Councils (Oxford, 1880), p. 5 e 7-13',
          'url': 'https://archive.org/details/canonsoffirstfou00oxfouoft', 'nota': 'a edição usada na conferência'}]),
    'simbolo-niceno-constantinopolitano': (
        'O texto de base é o latim do Ordinário da Missa no _Missale Romanum_ de Pustet (Ratisbona, 1894, «editio '
        'octava juxta editionem typicam», p. 270), transcrito das imagens do volume e conferido com o do Missal de '
        'São Pio V impresso em Veneza em 1570. ',
        [{'nome': 'Missale Romanum, editio octava juxta editionem typicam (Ratisbona, F. Pustet, 1894), Ordo Missae, '
                  'p. 270',
          'url': 'https://archive.org/details/missaleromanume01churgoog', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Missale Romanum ex decreto sacrosancti concilii Tridentini restitutum (Veneza, 1570), Ordinarium '
                  'Missae',
          'url': 'https://archive.org/details/bub_gb_adC-aRGza70C', 'nota': 'a edição usada na conferência'}]),
    'simbolo-dos-apostolos': (
        'O texto de base é o latim do _Breviarium Romanum_ de Pustet (Ratisbona, 1888, parte de inverno, Saltério, '
        'p. 1), que o manda dizer no começo das Matinas e da Prima e no fim das Completas, transcrito das imagens do '
        'volume e conferido com o do Breviário de São Pio V impresso em 1568. ',
        [{'nome': 'Breviarium Romanum, pars hiemalis (Ratisbona, F. Pustet, 1888), Psalterium, p. 1',
          'url': 'https://archive.org/details/p1breviariumroma00cathuoft', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Breviarium Romanum ex decreto sacrosancti Concilii Tridentini restitutum (1568), Psalterium, p. 1',
          'url': 'https://archive.org/details/breviarium-romanum-1568', 'nota': 'a edição usada na conferência'}]),
    'constantinopla-i': (
        'O texto de base é o grego da coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_): '
        'o Símbolo como foi lido no Concílio de Calcedônia, na ação II (t. VI, Florença, 1761, col. 957), e a '
        'mensagem a Teodósio e os cânones como Mansi os dá entre os documentos do próprio concílio (t. III, '
        'Florença, 1759, col. 557-564). Foi transcrito das imagens dos volumes (o site da Santa Sé não tem o '
        'texto) e conferido: o Símbolo, com o que Mansi dá no t. III e na definição de Calcedônia; a mensagem, '
        'com a coleção de Hardouin (t. 1, Paris, 1715); os cânones, palavra a palavra, com a edição de '
        'W. Bright (Oxford, 1880). As palavras são as de Mansi, e a acentuação, as maiúsculas e a pontuação '
        'seguem o uso moderno de Bright. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. VI (Florença, 1761), col. 957',
          'url': 'https://archive.org/details/sacrorumconcilio0006joan', 'nota': 'o texto de base do Símbolo, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. III (Florença, 1759), col. 557-565',
          'url': 'https://archive.org/details/sacrorumconcilio0003phil', 'nota': 'o texto de base dos cânones, em fac-símile'},
         {'nome': 'W. Bright, The Canons of the First Four General Councils (Oxford, 1880), p. 19-22',
          'url': 'https://archive.org/details/canonsoffirstfou00oxfouoft', 'nota': 'a edição usada na conferência dos cânones'},
         {'nome': 'Hardouin, Acta conciliorum et epistolae decretales, t. 1 (Paris, 1715), col. 807-808',
          'url': 'https://archive.org/details/bub_gb_ul6dX1qT_EQC', 'nota': 'a edição usada na conferência da mensagem'}]),
    'efeso': (
        'O texto de base é o grego da coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, '
        't. IV, Florença, 1760: a segunda carta de Cirilo, col. 888-892; a terceira, col. 1068-1084; a sentença, '
        'col. 1211-1212; o decreto, col. 1361-1364), transcrito das imagens do volume (o site da Santa Sé não tem '
        'o texto) e conferido palavra a palavra com as edições de T. H. Bindley (as duas cartas), de Labbe e '
        'Cossart (a sentença) e de W. Bright (o decreto); as palavras são as de Mansi, e a acentuação, as '
        'maiúsculas e a pontuação seguem o uso moderno de Bindley. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. IV (Florença, 1760), '
                  'col. 888-892, 1068-1084, 1211-1212 e 1361-1364',
          'url': 'https://archive.org/details/sacrorumconcilio0004phil', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'T. H. Bindley, The Oecumenical Documents of the Faith, 2ª ed. (Londres, 1906), p. 104-107 e 121-133',
          'url': 'https://archive.org/details/theoecumenicaldo00unknuoft', 'nota': 'a edição usada na conferência das cartas'},
         {'nome': 'Labbe e Cossart, Sacrosancta concilia, t. III (Paris, 1671), col. 534',
          'url': 'https://archive.org/details/gri_33125010892988', 'nota': 'a edição usada na conferência da sentença'},
         {'nome': 'W. Bright, The Canons of the First Four General Councils (Oxford, 1880)',
          'url': 'https://archive.org/details/canonsoffirstfou00oxfouoft', 'nota': 'a edição usada na conferência do decreto'}]),
    'supremi-apostolatus-officio': (
        'O texto de base é o latim oficial, publicado nas _Acta Sanctae Sedis_ (vol. 16, 1883-1884, p. 143-148), '
        'transcrito das imagens das páginas impressas (o site da Santa Sé não tem o texto latino, só o inglês e o '
        'italiano). ',
        [{'nome': 'Acta Sanctae Sedis, vol. 16 (1883-1884), p. 143-148',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1883-1884_16',
          'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Acta Sanctae Sedis, vol. 16 (1883-1884), p. 143-148',
          'url': 'https://www.vatican.va/archive/ass/documents/ASS-16-1883-84-1-576+supplemento-17-96-ocr.pdf',
          'nota': 'o texto oficial, em versão digital (o texto relido por máquina, sem a imagem das páginas)'}]),
    'tuas-libenter': (
        'O texto de base é o latim dos _Pii IX Pontificis Maximi Acta_ (parte I, vol. 3, Roma, p. 636-645), '
        'transcrito das imagens do volume e conferido com o texto latino do site da Santa Sé, com as _Acta Sanctae '
        'Sedis_ (vol. 8, 1874-1875) e com a edição romana de 1865 (_Acta SS. D. N. Pii PP. IX_). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, pars I, vol. 3, p. 636-645',
          'url': 'https://archive.org/details/piiixpontificis00ixgoog', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Site da Santa Sé, texto em latim',
          'url': 'https://www.vatican.va/content/pius-ix/la/documents/epistola-tuas-libenter-21-decembris-1863.html',
          'nota': 'o texto do Denzinger, usado na conferência'},
         {'nome': 'Acta Sanctae Sedis, vol. 8 (1874-1875), p. 436-442',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1874-1875_8',
          'nota': 'a carta reimpressa, em fac-símile'},
         {'nome': 'Acta SS. D. N. Pii PP. IX ex quibus excerptus est Syllabus (Roma, 1865), p. 242-248',
          'url': 'https://archive.org/details/actassdnpiippixe00romeuoft',
          'nota': 'a edição usada na conferência'}]),
    'quanto-conficiamur': (
        'O texto de base é o latim dos _Pii IX Pontificis Maximi Acta_ (parte I, vol. 3, Roma, p. 609-621), '
        'transcrito das imagens do volume (o site da Santa Sé só tem a encíclica em italiano) e conferido com a '
        'edição romana de 1865 (_Acta SS. D. N. Pii PP. IX_). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, pars I, vol. 3, p. 609-621',
          'url': 'https://archive.org/details/piiixpontificis00ixgoog', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Acta SS. D. N. Pii PP. IX ex quibus excerptus est Syllabus (Roma, 1865), p. 226-235',
          'url': 'https://archive.org/details/actassdnpiippixe00romeuoft', 'nota': 'a edição usada na conferência'},
         {'nome': 'Wikisource latina, «Quanto conficiamur»',
          'url': 'https://la.wikisource.org/wiki/Quanto_conficiamur', 'nota': 'o texto do mesmo volume, transcrito'}]),
    'singulari-nos': (
        'O texto de base é o latim das _Acta Gregorii Papae XVI_ (vol. 1, Roma, 1901, n. CCCLI, p. 433-434), '
        'transcrito das imagens do volume (o site da Santa Sé só tem a tradução italiana). ',
        [{'nome': 'Acta Gregorii Papae XVI, vol. 1 (Roma, 1901), n. CCCLI, p. 433-434',
          'url': 'https://archive.org/details/actagregoriipapa0001vinc', 'nota': 'o texto de base, em fac-símile'}]),
    'providas-romanorum': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV (t. III, Veneza, 1754, const. XLVII, p. 214-216), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com a reimpressão de Prato '
        '(_Opera omnia_, t. 17, 1846, p. 285-288). ',
        [{'nome': 'Bullarium de Bento XIV, t. III (Veneza, 1754), const. XLVII, p. 214-216',
          'url': 'https://archive.org/details/bub_gb_utWTk6mywSIC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium de Bento XIV, t. III (Prato, 1846), const. XLVII, p. 285-288',
          'url': 'https://archive.org/details/benedictixivdela0003unse', 'nota': 'a edição usada na conferência'}]),
    'quod-aliquantum': (
        'O texto de base é a impressão de 1791 do breve (sem indicação de local, no exemplar da Biblioteca Estatal da '
        'Baviera, em Munique), transcrita das imagens do volume e conferida com a _Collection générale des brefs et '
        'instructions_ de Pio VI (t. I, Paris, 1798, p. 105 e seguintes); o site da Santa Sé não tem o texto. ',
        [{'nome': 'Breve Summi Pontificis Pii VI. ad E. S. R. Eccles. Cardinalem de la Rochefoucault… (s. l., 1791)',
          'url': 'https://archive.org/details/10543872bsb', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Collection générale des brefs et instructions de Pie VI, t. I (Paris, 1798), p. 105 e seguintes',
          'url': 'https://archive.org/details/bub_gb_hX4omQ__z_AC', 'nota': 'a edição usada na conferência'}]),
    'trento-sessao-14': (
        'O texto de base é o latim dos _Canones et decreta_ do Concílio na edição romana de 1834 (Propaganda '
        'Fide), reimpressa em Leipzig (Tauchnitz, 1854, p. 70-85), a mesma que Richter reproduz (1853), '
        'lida nas imagens de dois exemplares da impressão e conferida, onde os dois divergiam, na imagem da '
        'página; os títulos dos capítulos são os da edição de 1834 (a de 1564 só os numera). ',
        [{'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (Leipzig, Tauchnitz, 1854), p. 70-85',
          'url': 'https://archive.org/details/canonesetdecreta0000coun', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (Leipzig, Tauchnitz, 1854), outro exemplar',
          'url': 'https://archive.org/details/conciliitridenti0000unse', 'nota': 'segundo exemplar da mesma impressão, usado na conferência'}]),
    'trento-sessao-21': (
        'O texto de base é o latim dos _Canones et decreta_ do Concílio na edição romana de 1834 (Propaganda '
        'Fide), reimpressa em Leipzig (Tauchnitz, 1854, p. 107-110), a mesma que Richter reproduz (1853), '
        'lida nas imagens de dois exemplares da impressão e conferida, onde os dois divergiam, na imagem da '
        'página; os títulos dos capítulos são os da edição de 1834 (a de 1564 só os numera). ',
        [{'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (Leipzig, Tauchnitz, 1854), p. 107-110',
          'url': 'https://archive.org/details/canonesetdecreta0000coun', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (Leipzig, Tauchnitz, 1854), outro exemplar',
          'url': 'https://archive.org/details/conciliitridenti0000unse', 'nota': 'segundo exemplar da mesma impressão, usado na conferência'}]),
    'trento-sessao-23': (
        'O texto de base é o latim dos _Canones et decreta_ do Concílio na edição romana de 1834 (Propaganda '
        'Fide), reimpressa em Leipzig (Tauchnitz, 1854, p. 129-132), conferido com a edição oficial de 1564 '
        '(Roma, Paulo Manúcio, p. 153-157); os títulos dos capítulos são os da edição de 1834 (a de 1564 só os numera). ',
        [{'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (Leipzig, Tauchnitz, 1854), p. 129-132',
          'url': 'https://archive.org/details/canonesetdecreta0000coun', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Canones, et decreta sacrosancti oecumenici, et generalis Concilii Tridentini (Roma, 1564), p. 153-157',
          'url': 'https://archive.org/details/bub_gb_r8JnbonCTFwC', 'nota': 'a edição oficial, usada na conferência'}]),
    'trento-sessao-24': (
        'O texto de base é o latim dos _Canones et decreta_ do Concílio na edição romana de 1834 (Propaganda '
        'Fide), reimpressa em Leipzig (Tauchnitz, 1854, p. 145-150), conferido com a edição oficial de 1564 '
        '(Roma, Paulo Manúcio, p. 171-176); o título do capítulo do _Tametsi_ é o da edição de 1834 (a de 1564 só o numera). ',
        [{'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (Leipzig, Tauchnitz, 1854), p. 145-150',
          'url': 'https://archive.org/details/canonesetdecreta0000coun', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Canones, et decreta sacrosancti oecumenici, et generalis Concilii Tridentini (Roma, 1564), p. 171-176',
          'url': 'https://archive.org/details/bub_gb_r8JnbonCTFwC', 'nota': 'a edição oficial, usada na conferência'}]),
    'trento-sessao-25': (
        'O texto de base é o latim dos _Canones et decreta_ do Concílio na edição romana de 1834 (Propaganda '
        'Fide), reimpressa em Leipzig (Tauchnitz, 1854, p. 173-176 e 204-205), a mesma que Richter reproduz (1853), '
        'conferido com a edição oficial de 1564 (Roma, Paulo Manúcio, p. 201-204 e 233-234); os títulos dos '
        'decretos são os das edições. ',
        [{'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (Leipzig, Tauchnitz, 1854), p. 173-176 e 204-205',
          'url': 'https://archive.org/details/canonesetdecreta0000coun', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Canones, et decreta sacrosancti oecumenici, et generalis Concilii Tridentini (Roma, 1564), p. 201-204 e 233-234',
          'url': 'https://archive.org/details/bub_gb_r8JnbonCTFwC', 'nota': 'a edição oficial, usada na conferência'}]),
    'in-eminenti': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Luxemburgo, t. XIV, Roma, 1744, const. CCXXIX, '
        'p. 236-237), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e comparado com a transcrição '
        'que o próprio Bento XIV faz da bula na _Providas Romanorum_ (_Bullarium_ de Bento XIV, t. III, Veneza, 1754, '
        'p. 214). ',
        [{'nome': 'Bullarium Romanum, t. XIV (Roma, 1744), const. CCXXIX, p. 236-237',
          'url': 'https://archive.org/details/A210103', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium de Bento XIV, t. III (Veneza, 1754), const. XLVII, § 2, p. 214',
          'url': 'https://archive.org/details/bub_gb_utWTk6mywSIC', 'nota': 'a transcrição de Bento XIV, usada na conferência'}]),
    'cum-occasione': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. XV, 1868, const. CLXVII de '
        'Inocêncio X, p. 720-721), lido nas imagens do volume (o site da Santa Sé não tem o texto) e conferido com '
        'o _Bullarium_ de Cocquelines (t. VI, parte III, Roma, 1760, p. 248-249). ',
        [{'nome': 'Bullarium Romanum, t. XV (Turim, 1868), const. CLXVII, p. 720-721',
          'url': 'https://archive.org/details/bullarumdiplomat15cath', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarum privilegiorum ac diplomatum Romanorum pontificum amplissima collectio, de C. Cocquelines, '
                  't. VI, parte III (Roma, 1760), const. CLXVII, p. 248-249',
          'url': 'https://archive.org/details/bub_gb_AYZ3DvKqEcsC', 'nota': 'a edição usada na conferência'}]),
    'quo-primum': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. VII, 1862, const. CLXVI de São Pio V, '
        'p. 839-841), lido nas imagens do volume (o site da Santa Sé não tem o texto). O _Bullarium_ abrevia a '
        'cláusula final («Nulli ergo etc.»); ela foi tomada da bula como vem impressa no começo do _Missale '
        'Romanum_ de 1570 (Veneza), que se leu na imagem. ',
        [{'nome': 'Bullarium Romanum, t. VII (Turim, 1862), const. CLXVI, p. 839-841',
          'url': 'https://archive.org/details/bullarumdiplomat07cath', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Missale Romanum ex decreto sacrosancti concilii Tridentini restitutum, Pii V iussu editum '
                  '(Veneza, 1570), a bula no começo do volume',
          'url': 'https://archive.org/details/bub_gb_adC-aRGza70C',
          'nota': 'a bula impressa no Missal, usada para a cláusula final e na conferência'}]),
    'regnans-in-excelsis': (
        'O texto de base é o latim do _Bullarum diplomatum et privilegiorum_, edição de Turim (t. VII, 1862, const. CLV, '
        'p. 810-811), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com o _Bullarum_ de '
        'Cocquelines (t. IV, parte III, Roma, 1746, const. CXXXVIII, p. 98-99). ',
        [{'nome': 'Bullarum… Taurinensis editio, t. VII (Turim, 1862), const. CLV, p. 810-811',
          'url': 'https://archive.org/details/bullarumdiplomat0007vari_t2g0', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarum… (Cocquelines), t. IV, parte III (Roma, 1746), const. CXXXVIII, p. 98-99',
          'url': 'https://archive.org/details/bub_gb_WBoVRnMtpxIC', 'nota': 'a edição usada na conferência'}]),
    'ex-quo-singulari': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV (t. I, Veneza, 1754, const. LIX, p. 114-124), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido, por script, com a edição '
        'de Veneza de 1777. ',
        [{'nome': 'Bullarium de Bento XIV, t. I (Veneza, 1754), const. LIX, p. 114-124',
          'url': 'https://archive.org/details/bub_gb_tcu6AnCfsqsC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium de Bento XIV, t. I (Veneza, 1777), «editio recentior auctior et emendatior»',
          'url': 'https://archive.org/details/bub_gb_mBUX_AGi_ggC', 'nota': 'a edição usada na conferência'}]),
    'profissao-de-miguel-paleologo': (
        'O texto de base é o latim da coleção de concílios de Mansi (t. 24, Veneza, 1780, col. 70-71 e 73-74), '
        'que dá a carta do imperador em latim e em grego, transcrito das imagens do volume (o site da Santa Sé não '
        'tem o texto) e conferido com o _Enchiridion symbolorum_ de Denzinger (9ª ed., Würzburgo, 1900, n. LIX); '
        'a grafia foi modernizada. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 24 (Veneza, 1780), col. 70-71 e 73-74',
          'url': 'https://archive.org/details/sacrorumconcilio0024joan', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Denzinger, Enchiridion symbolorum, 9ª ed. (Würzburgo, 1900), n. LIX',
          'url': 'https://archive.org/details/enchiridionsymbo00denz_0', 'nota': 'a edição usada na conferência'}]),
    'eius-exemplo': (
        'O texto de base é o latim da _Patrologia Latina_ de Migne (t. 215, Paris, 1855, Registro XI, carta 196, '
        'col. 1510-1513), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido, na '
        'profissão de fé, com a forma de 1210 que dá o _Enchiridion symbolorum_ de Denzinger (9ª ed., Würzburgo, '
        '1900, n. LIII); a grafia foi modernizada. ',
        [{'nome': 'Migne, Patrologia Latina, t. 215 (Paris, 1855), Registro XI, carta 196, col. 1510-1513',
          'url': 'https://archive.org/details/patrologiaecursu0215mign_f2r4', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Denzinger, Enchiridion symbolorum, 9ª ed. (Würzburgo, 1900), n. LIII',
          'url': 'https://archive.org/details/enchiridionsymbo00denz_0',
          'nota': 'a edição usada na conferência (a profissão na carta de 1210)'}]),
    'apostolici-regiminis': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. V, 1860, Leão X, const. VI, p. 601-602), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com a ata da sessão VIII na '
        'coleção de Mansi (t. 32, col. 842-843), que traz a sanção inteira. ',
        [{'nome': 'Bullarium Romanum, t. V (Turim, 1860), Leão X, const. VI, p. 601-602',
          'url': 'https://archive.org/details/BR-Tomo-05', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'J. D. Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 32 (Veneza, 1798; reimpressão '
                  'de Paris, 1901), col. 842-843',
          'url': 'https://archive.org/details/sacrorumconcilio0032joan',
          'nota': 'a edição usada na conferência'}]),
    'fidei-catholicae': (
        'O texto de base é o latim do _Corpus iuris canonici_ na edição de Emil Friedberg (parte II, Leipzig, 1881, '
        '_Clementinae_ I, 1, col. 1135-1136), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e '
        'conferido com o excerto da constituição que Mansi traz nas notas ao Concílio de Vienne (t. 25, col. 411-412). ',
        [{'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), '
                  'Clementinae I, 1, col. 1135-1136',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'J. D. Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 25 (Veneza, 1782), '
                  'col. 411-412',
          'url': 'https://archive.org/details/sacrorumconcilio0025joan',
          'nota': 'o excerto usado na conferência'}]),
    'formula-de-hormisdas': (
        'O texto de base é o latim da edição de Andreas Thiel (_Epistolae Romanorum pontificum genuinae_, t. I, '
        'Braunsberg, 1868, ep. 26, n. 4, p. 795-796), que dá a fórmula na forma que Roma mandou aos bispos da Espanha '
        'em 517, transcrita das imagens do volume (o site da Santa Sé não tem o texto) e conferida com a forma de 515 '
        '(Thiel, ep. 7, n. 9), com a que João de Constantinopla subscreveu em 519 (ep. 61) e com a edição da _Collectio '
        'Avellana_ de Otto Günther (CSEL 35, 1895-1898). ',
        [{'nome': 'Thiel, Epistolae Romanorum pontificum genuinae, t. I (Braunsberg, 1868), ep. 26, n. 4, p. 795-796',
          'url': 'https://archive.org/details/epistolaeromanor01cath', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'O. Günther, Epistulae imperatorum pontificum aliorum… Avellana quae dicitur collectio, vol. II '
                  '(CSEL 35, Viena, 1898), ep. 116 b e apêndice IV',
          'url': 'https://archive.org/details/epistulaeimperat02gnth', 'nota': 'a edição usada na conferência'}]),
    'constantinopla-ii': (
        'O texto de base é o latim da versão antiga das atas, na coleção de Mansi (_Sacrorum conciliorum nova et '
        'amplissima collectio_, t. IX, Florença, 1763, col. 375-388), transcrito das imagens do volume (o site da Santa '
        'Sé não tem o texto) e conferido com o grego dos catorze anátemas e do fecho, que Mansi imprime em coluna '
        'paralela; as palavras são as de Mansi, e a grafia foi modernizada. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. IX (Florença, 1763), col. 375-388',
          'url': 'https://archive.org/details/sancrorumconcili0009joan', 'nota': 'o texto de base, em fac-símile'}]),
    'constantinopla-iii': (
        'O texto de base é o grego da coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, t. XI, '
        'Florença, 1765, col. 631-640: a definição de fé lida e aprovada na ação XVIII), transcrito das imagens do '
        'volume (o site da Santa Sé não tem o texto) e conferido, quanto ao sentido, com a versão latina antiga que '
        'Mansi imprime ao lado; as palavras são as de Mansi, e a acentuação, os espíritos, a pontuação e as maiúsculas '
        'seguem o uso moderno. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. XI (Florença, 1765; reimpressão de Paris, 1901), col. 631-640',
          'url': 'https://archive.org/details/sacrorumconcilio0000vari_m7f6', 'nota': 'o texto de base, em fac-símile'}]),
    'exultate-deo': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. V, 1860, const. XXIII de Eugênio IV, '
        'p. 44-52), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido, nas imagens, '
        'com a coleção de Mansi (t. XXXI, Veneza, 1798, col. 1048-1060). A bula entra inteira, como o _Bullarium_ a '
        'imprime, com as definições de Calcedônia e de Constantinopla III por extenso; o Símbolo de Constantinopla '
        '(com o _Filioque_), o Símbolo de Atanásio e o decreto _Laetentur Caeli_ o _Bullarium_ só os indica pelas '
        'primeiras palavras e «etc.», e assim ficam (os três estão na Biblioteca, em documentos próprios). ',
        [{'nome': 'Bullarium Romanum, t. V (Turim, 1860), const. XXIII, p. 44-52',
          'url': 'https://archive.org/details/BR-Tomo-05', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Sacrorum conciliorum nova et amplissima collectio, t. XXXI (Veneza, 1798), col. 1048-1060',
          'url': 'https://archive.org/details/sacrorumconcilio0031jonn', 'nota': 'a edição usada na conferência'}]),
    'cum-praeexcelsa': (
        'O texto de base é o latim do _Corpus iuris canonici_ na edição de Emil Friedberg (parte II, Leipzig, '
        '1881, _Extravagantes communes_ III,12,1, col. 1285-1286), lido nas imagens do volume (o site da Santa '
        'Sé não tem o texto, e a constituição não está no _Bullarium Romanum_ de Turim) e conferido com as edições '
        'romanas do _Corpus_ (Veneza, 1591; Lião, 1613). O _Corpus_ dá só o corpo da constituição, sem a '
        'intitulação nem o «Nulli ergo» final. ',
        [{'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), '
                  'Extravagantes communes III,12,1, col. 1285-1286',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Liber sextus decretalium… Extravagantes tum viginti Ioannis XXII tum communes, t. II (Veneza, 1591), '
                  'p. 226-227',
          'url': 'https://archive.org/details/cualibersextusde02xxxx', 'nota': 'a edição romana usada na conferência'},
         {'nome': 'Corpus iuris canonici emendatum et notis illustratum Gregorii XIII… (Lião, 1613), p. 373-374',
          'url': 'https://archive.org/details/bub_gb_eKIviWBEQAEC', 'nota': 'a outra edição usada na conferência'}]),
    'clemente-romano-aos-corintios': (
        'O texto de base é o grego de J. B. Lightfoot (_The Apostolic Fathers_, parte I, _S. Clement of Rome_, '
        '2 vols., Londres, 1890), na reimpressão compacta de J. R. Harmer (Londres, 1891, p. 5-40), transcrito das '
        'imagens do volume (o site da Santa Sé não tem o texto) e conferido, palavra a palavra, com o texto grego de '
        'K. Lake (Loeb, Londres, 1912), na leitura digital do First1KGreek. Lightfoot edita a carta sobre o códice '
        'Alexandrino, o de Constantinopla e a versão siríaca; os colchetes e as cruzes que ele põe no texto '
        '(palavra duvidosa, passagem corrompida) ficam no original. ',
        [{'nome': 'J. B. Lightfoot, The Apostolic Fathers, parte I (Londres, 1890), ed. J. R. Harmer (Londres, 1891), p. 5-40',
          'url': 'https://archive.org/details/apostolicfathers00lighuoft', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'J. B. Lightfoot, The Apostolic Fathers, parte I, S. Clement of Rome, t. II (Londres, 1890)',
          'url': 'https://archive.org/details/apostolicfathers0000jbli_w4e4',
          'nota': 'a edição grande de Lightfoot, com o aparato crítico e o comentário'},
         {'nome': 'K. Lake, The Apostolic Fathers, t. I (Loeb, Londres, 1912)',
          'url': 'https://github.com/OpenGreekAndLatin/First1KGreek/tree/master/data/tlg1271/tlg001',
          'nota': 'o texto usado na conferência (leitura digital)'}]),
    'erros-de-abelardo': (
        'O texto de base é o latim da coleção conciliar de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, '
        't. 21, Veneza, 1776, «Concilium Senonense», col. 564-565 e 568-570), transcrito das imagens do volume (o site '
        'da Santa Sé não tem o texto) e conferido com a _Patrologia Latina_ de Migne (t. 179, col. 515-518) e, nos '
        '19 capítulos, com o _Enchiridion symbolorum_ de Denzinger (9ª ed., Würzburgo, 1900, n. XLV); a grafia foi '
        'modernizada. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 21 (Veneza, 1776), col. 564-565 e 568-570',
          'url': 'https://archive.org/details/sacrorumconcilio0021joan', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Migne, Patrologia Latina, t. 179, col. 515-518',
          'url': 'https://archive.org/details/patrologiaecur179mign', 'nota': 'a edição usada na conferência das cartas'},
         {'nome': 'Denzinger, Enchiridion symbolorum, 9ª ed. (Würzburgo, 1900), n. XLV',
          'url': 'https://archive.org/details/enchiridionsymbo00denz_0',
          'nota': 'a edição usada na conferência dos capítulos'}]),
    'ad-abolendam': (
        'O texto de base é o latim da coleção conciliar de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, '
        't. 22, Veneza, 1778, col. 475-478), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e '
        'conferido com as _Decretales_ de Gregório IX (X 5.7.9) na edição de Friedberg (_Corpus iuris canonici_, t. II, '
        'Leipzig, 1881); a grafia foi modernizada. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 22 (Veneza, 1778), col. 475-478',
          'url': 'https://archive.org/details/sacrorumconcilio0000joan_u1u8', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Friedberg, Corpus iuris canonici, t. II (Leipzig, 1881), Decretales de Gregório IX, X 5.7.9',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'a edição usada na conferência'}]),
    'ad-nostrum-qui': (
        'O texto de base é o latim do _Corpus iuris canonici_ na edição de Emil Friedberg (parte II, Leipzig, 1881, '
        '_Clementinae_ V, 3, 3, col. 1183-1184), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e '
        'conferido, quanto às oito proposições, com o _Enchiridion symbolorum_ de Denzinger (9ª ed., 1900). ',
        [{'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), '
                  'Clementinae V, 3, 3, col. 1183-1184',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'H. Denzinger, Enchiridion symbolorum, 9ª ed. (Würzburg, 1900), nn. 399-406',
          'url': 'https://archive.org/details/enchiridionsymbo00denz_0',
          'nota': 'o texto usado na conferência das oito proposições'}]),
    'in-agro-dominico': (
        'O texto de base é o latim da edição de Heinrich Denifle (_Archiv für Literatur- und Kirchengeschichte des '
        'Mittelalters_, t. II, Berlim, 1886, p. 636-640), que o publica do original do Arquivo Vaticano, transcrito das '
        'imagens do volume (o site da Santa Sé não tem o texto), e conferido com o texto de Odorico Raynaldi nos _Annales '
        'ecclesiastici_ (ed. Mansi, t. XXIV, Lucca, 1750, ad ann. 1329, p. 450-452), que diverge em alguns pontos. ',
        [{'nome': 'H. Denifle, «Acten zum Processe Meister Eckeharts», Archiv für Literatur- und Kirchengeschichte '
                  'des Mittelalters, t. II (Berlim, 1886), n. IV, p. 636-640',
          'url': 'https://archive.org/details/archivfurlitera01ggoog', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'O. Raynaldi, Annales ecclesiastici, ed. Mansi, t. XXIV (Lucca, 1750), ad ann. 1329, n. LXX-LXXII, '
                  'p. 450-452',
          'url': 'https://archive.org/details/bub_gb_Zb-jkahPiJAC',
          'nota': 'o texto usado na conferência (sem o proêmio)'}]),
    'cartago-418': (
        'O texto de base é o latim do _Codex canonum Ecclesiae Africanae_ na coleção de Mansi (t. 3, Florença, '
        '1759, col. 810-816, cânones 108 a 116 do Codex), que o dá ao lado do grego, transcrito das imagens do '
        'volume e conferido com a recensão de Isidoro, que o mesmo Mansi imprime como «Concílio de Milevi II» '
        '(t. 4, Florença, 1760, col. 325-330); o site da Santa Sé não tem o texto. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 3 (Florença, 1759), col. 810-816',
          'url': 'https://archive.org/details/sacrorumconcilio0003phil', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 4 (Florença, 1760), col. 325-330',
          'url': 'https://archive.org/details/sacrorumconcilio0004phil', 'nota': 'a edição usada na conferência'}]),
    'indiculus': (
        'O texto de base é o latim da coleção de concílios de Mansi (t. 4, Florença, 1760, col. 458-462), onde vem '
        'depois da carta de Celestino I aos bispos da Gália, transcrito das imagens do volume e conferido com o da '
        'Patrologia latina de Migne (t. 51, Paris, 1861, col. 205-212), entre as obras de Próspero de Aquitânia; o '
        'site da Santa Sé não tem o texto. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 4 (Florença, 1760), col. 458-462',
          'url': 'https://archive.org/details/sacrorumconcilio0004phil', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Migne, Patrologia latina, t. 51 (Paris, 1861), col. 205-212',
          'url': 'https://archive.org/details/patrologiaecursu0051mign', 'nota': 'a edição usada na conferência'}]),
    'latrao-649': (
        'O texto de base é o latim da coleção de concílios de Mansi (t. 10, Florença, 1764, col. 1149-1162), '
        'que o dá ao lado da versão grega, transcrito das imagens do volume (o site da Santa Sé não tem o texto) '
        'e conferido com a coleção de Hardouin (t. 3, Paris, 1714, col. 919-924); as palavras são as de Mansi, e a '
        'grafia foi modernizada. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 10 (Florença, 1764), col. 1149-1162',
          'url': 'https://archive.org/details/sacrorumconcilio0010vari', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Hardouin, Acta conciliorum et epistolae decretales, t. 3 (Paris, 1714), col. 919-924',
          'url': 'https://archive.org/details/bub_gb_8iDIO9MJ9cAC', 'nota': 'a edição usada na conferência'}]),
    'pelagio-humani-generis': (
        'O texto de base é o latim da _Patrologia Latina_ de Migne (vol. 69, Paris, 1848, Pelágio I, ep. 15, '
        'col. 408-410), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com a '
        'coleção de Hardouin (t. 3, Paris, 1714, col. 331-334). ',
        [{'nome': 'Patrologia Latina, vol. 69 (Paris, 1848), Pelágio I, ep. 15, col. 408-410',
          'url': 'https://archive.org/details/patrologiaecursu69mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Hardouin, Acta conciliorum et epistolae decretales, t. 3 (Paris, 1714), col. 331-334',
          'url': 'https://archive.org/details/bub_gb_8iDIO9MJ9cAC', 'nota': 'a edição usada na conferência'}]),
    'tomus-damasi': (
        'O texto de base é o latim da epístola IV de Dâmaso na _Patrologia Latina_ (t. 13, Paris, 1845, col. 358-364), '
        'que segue a edição de P. Coustant (_Epistolae Romanorum pontificum_, 1721), transcrito das imagens do volume '
        '(o site da Santa Sé não tem o texto) e conferido com o texto de Mansi (t. III, Florença, 1759, col. 482-484). ',
        [{'nome': 'Migne, Patrologia Latina, t. 13 (Paris, 1845), col. 358-364',
          'url': 'https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_13',
          'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. III (Florença, 1759), col. 482-484',
          'url': 'https://archive.org/details/sacrorumconcilio0003phil', 'nota': 'a edição usada na conferência'}]),
    'toledo-xi': (
        'O texto de base é o latim do XI Concílio de Toledo na _Patrologia Latina_ (t. 84, Paris, 1850, col. 451-457), '
        'na coleção de cânones atribuída a Santo Isidoro, transcrito das imagens do volume (o site da Santa Sé não tem '
        'o texto) e conferido com Mansi (t. XI, Florença, 1765, col. 131-138). ',
        [{'nome': 'Migne, Patrologia Latina, t. 84 (Paris, 1850), col. 451-457',
          'url': 'https://archive.org/details/patrologiaecursu0084mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. XI (Florença, 1765), col. 131-138',
          'url': 'https://archive.org/details/sacrorumconcilio0000vari_m7f6', 'nota': 'a edição usada na conferência'}]),
    'toledo-i': (
        'O texto de base é o latim da «regra de fé contra os priscilianistas» na coleção de Mansi (_Sacrorum conciliorum '
        'nova et amplissima collectio_, t. III, Florença, 1759, col. 1002-1004), transcrito das imagens do volume e '
        'conferido com Hahn (_Bibliothek der Symbole und Glaubensregeln_, Breslau, 1842, p. 131-134) e com a forma da '
        '_Hispana_ citada por Künstle (1900); o site da Santa Sé não tem o texto. É a redação longa, com o _Filioque_ e '
        'dezoito anátemas, ligada ao papa Leão e ao ano de 447, e não a forma curta de 400; os cânones disciplinares do '
        'concílio ficaram de fora. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. III (Florença, 1759), col. 1002-1004',
          'url': 'https://archive.org/details/sacrorumconcilio0003phil', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Hahn, Bibliothek der Symbole und Glaubensregeln der apostolisch-katholischen Kirche (Breslau, 1842), '
                  'p. 131-134',
          'url': 'https://archive.org/details/bibliothekdersy00hahngoog', 'nota': 'a edição usada na conferência'}]),
    'constantinopla-543': (
        'O texto de base é o grego da coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, t. IX, '
        'Florença, 1763, col. 533-534: o fim do _Liber adversus Origenem_ de Justiniano), transcrito das imagens do '
        'volume (o site da Santa Sé não tem o texto) e conferido com a versão latina que Mansi imprime ao lado; as '
        'palavras são as de Mansi, e a acentuação, os espíritos, a pontuação e as maiúsculas seguem o uso moderno. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. IX (Florença, 1763), col. 533-534',
          'url': 'https://archive.org/details/sancrorumconcili0009joan', 'nota': 'o texto de base, em fac-símile'}]),
    'quiercy-853': (
        'O texto de base é o latim de Jacques Sirmond (_Concilia antiqua Galliae_, t. III, Paris, 1629, p. 66-67), '
        'transcrito das imagens do volume e conferido com a edição das obras de Hincmar de Reims, também de Sirmond '
        '(_Hincmari opera_, t. I, Paris, 1645, Praefatio ao _De praedestinatione_) e com o _Enchiridion_ de Denzinger '
        '(8ª ed., 1900); o site da Santa Sé não tem o texto. ',
        [{'nome': 'J. Sirmond, Concilia antiqua Galliae, t. III (Paris, 1629), p. 66-67',
          'url': 'https://archive.org/details/bub_gb_gc0HcJ5UyE8C', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Hincmari archiepiscopi Remensis opera, t. I (Paris, 1645), Praefatio ao De praedestinatione',
          'url': 'https://archive.org/details/hincmariarchiepi01hinc_0', 'nota': 'a edição usada na conferência'}]),
    'valence-855': (
        'O texto de base é o latim de Jacques Sirmond (_Concilia antiqua Galliae_, t. III, Paris, 1629, p. 95-100), '
        'transcrito das imagens do volume e conferido com o _Enchiridion_ de Denzinger (8ª ed., 1900), que traz os '
        'cânones I a VI; o site da Santa Sé não tem o texto. ',
        [{'nome': 'J. Sirmond, Concilia antiqua Galliae, t. III (Paris, 1629), p. 95-100',
          'url': 'https://archive.org/details/bub_gb_gc0HcJ5UyE8C', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'H. Denzinger, Enchiridion symbolorum et definitionum (Würzburg, 1900), n. 283-288',
          'url': 'https://archive.org/details/enchiridionsymbo00denz_0', 'nota': 'a edição usada na conferência'}]),
    'constantinopla-iv': ('O texto de base é o latim da versão de Anastácio Bibliotecário, na coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, t. XVI, Florença, 1771; reimpressão anastática de Paris, 1902, col. 159-184: os cânones lidos na ação X e, depois deles, a definição de fé, o «Terminus»), transcrito das imagens do volume (o site da Santa Sé não tem o texto); as atas gregas só sobrevivem em resumo, e a versão de Anastácio é a única forma completa dos cânones e da definição. As palavras são as de Mansi, e a grafia foi modernizada. ', [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. XVI (Florença, 1771; reimpressão de Paris, 1902), col. 159-184', 'url': 'https://archive.org/details/sacrorumconcilio0016vari', 'nota': 'o texto de base, em fac-símile'}]),
    'eximiam-tuam': (
        'O texto de base é o latim da coletânea romana _Acta SS. D. N. Pii PP. IX, ex quibus excerptus est Syllabus_ '
        '(Roma, 1865, p. 165-168), transcrito das imagens do volume e conferido com a edição de Ratisbona (Pustet, '
        '1865); o site da Santa Sé não tem o texto latino desta carta. ',
        [{'nome': 'Acta SS. D. N. Pii PP. IX, ex quibus excerptus est Syllabus (Roma, 1865), p. 165-168',
          'url': 'https://archive.org/details/actassdnpiippixe00romeuoft', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Sanctissimi D. N. Pii PP. IX Epistola encyclica… unacum Syllabo… et actis pontificiis (Ratisbona, 1865)',
          'url': 'https://archive.org/details/sanctissimidnpii00cath', 'nota': 'a edição usada na conferência'}]),
    'gravissimas-inter': (
        'O texto de base é o latim da coletânea romana _Acta SS. D. N. Pii PP. IX, ex quibus excerptus est Syllabus_ '
        '(Roma, 1865, p. 219-225), transcrito das imagens do volume e conferido com os _Pii IX Pontificis Maximi Acta_ '
        '(parte I, vol. 3, p. 548-557), com a edição de Ratisbona (Pustet, 1865) e com as _Acta Sanctae Sedis_ (vol. 8, '
        '1874-1875, p. 429-435); o site da Santa Sé não tem o texto latino desta carta. ',
        [{'nome': 'Acta SS. D. N. Pii PP. IX, ex quibus excerptus est Syllabus (Roma, 1865), p. 219-225',
          'url': 'https://archive.org/details/actassdnpiippixe00romeuoft', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Pii IX Pontificis Maximi Acta, pars I, vol. 3, p. 548-557',
          'url': 'https://archive.org/details/piiixpontificis00ixgoog', 'nota': 'a edição usada na conferência'},
         {'nome': 'Sanctissimi D. N. Pii PP. IX Epistola encyclica… unacum Syllabo… et actis pontificiis (Ratisbona, 1865)',
          'url': 'https://archive.org/details/sanctissimidnpii00cath', 'nota': 'a edição usada na conferência'},
         {'nome': 'Acta Sanctae Sedis, vol. 8 (1874-1875), p. 429-435',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1874-1875_8',
          'nota': 'a edição usada na conferência'}]),
    'inscrutabili-dei': (
        'O texto de base é o latim oficial, publicado nas _Acta Sanctae Sedis_ (ASS 10 (1877-78), p. 585-592), transcrito '
        'das imagens das páginas do volume; o site da Santa Sé não tem a encíclica em latim. ',
        [{'nome': 'Acta Sanctae Sedis, ASS 10 (1877-78), p. 585-592',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1877_10',
          'nota': 'o texto oficial, em fac-símile'}]),
    'post-obitum': (
        'O texto de base é o latim oficial, publicado nas _Acta Sanctae Sedis_ (ASS 20 (1887-88), p. 397-410), transcrito '
        'das imagens das páginas do volume; o site da Santa Sé não tem o decreto. Entram só o decreto e as quarenta '
        'proposições em latim: ficam de fora a carta do cardeal Monaco que o antecede no impresso (de 7 de março de 1888) '
        'e o texto italiano de Rosmini, impresso depois de cada proposição. ',
        [{'nome': 'Acta Sanctae Sedis, ASS 20 (1887-88), p. 397-410',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1887_20',
          'nota': 'o texto oficial, em fac-símile'}]),
    'arles-473': (
        'O texto de base é o latim da edição crítica de August Engelbrecht (_Fausti Reiensis opera_, _Corpus '
        'scriptorum ecclesiasticorum Latinorum_, vol. 21, Viena, 1891, p. 165-168), feita sobre vários '
        'manuscritos, transcrito das imagens do volume e conferido com o de Sirmond (_Concilia antiqua Galliae_, '
        't. I, Paris, 1629); o site da Santa Sé não tem o texto. ',
        [{'nome': 'A. Engelbrecht (ed.), Fausti Reiensis praeter sermones pseudo-eusebianos opera (CSEL 21; '
                  'Viena, 1891), p. 165-168',
          'url': 'https://archive.org/details/corpusscriptorum21fausuoft',
          'nota': 'o texto de base, em fac-símile'},
         {'nome': 'J. Sirmond, Concilia antiqua Galliae, t. I (Paris, 1629)',
          'url': 'https://archive.org/details/bub_gb_vhTaoWbxhzIC',
          'nota': 'a edição usada na conferência'}]),
    'friuli-796': (
        'O texto de base é o latim da edição crítica de Albert Werminghoff (_Monumenta Germaniae Historica_, '
        '_Concilia_ II, 1, Hannover, 1906, p. 177-190), feita sobre o códice de Roma (Vat. lat. 3827, do século X) '
        'e o de Munique (lat. 14468, de 821), transcrito das imagens do volume; a edição de Mansi (t. 13, col. 833 e '
        'seguintes) foi consultada, mas não serviu para decidir leituras. O site da Santa Sé não tem o texto. ',
        [{'nome': 'A. Werminghoff (ed.), Concilia aevi Karolini, t. I, parte 1 (MGH, Concilia II; Hannover, 1906), '
                  'p. 177-190',
          'url': 'https://archive.org/details/conciliaaevikaro2pt1werm', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'J. D. Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 13, col. 833 e seguintes',
          'url': 'https://archive.org/details/bub_gb_2R_lqw91wXYC', 'nota': 'edição consultada'}]),
    'toledo-xvi': (
        'O texto de base é o latim da coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, t. XII, '
        'Florença, 1766, col. 64-68), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido, '
        'palavra a palavra, com a _Collectio canonum Ecclesiae Hispanae_ na _Patrologia Latina_ de Migne (t. 84, Paris, '
        '1850, col. 531-536). ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. XII (Florença, 1766), col. 64-68',
          'url': 'https://archive.org/details/sacrorumconcilio0012vari', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Migne, Patrologia Latina, t. 84 (Paris, 1850), col. 531-536',
          'url': 'https://archive.org/details/patrologiaecursu0084mign', 'nota': 'a edição usada na conferência'}]),
    'singulari-quadam': (
        'O texto de base é o latim das _Acta SS. D. N. Pii PP. IX ex quibus excerptus est Syllabus_ (Roma, 1865, '
        'p. 120-128), transcrito das imagens do volume; o site da Santa Sé não tem a alocução, e o volume dos _Pii IX '
        'Pontificis Maximi Acta_ em que ela saiu em 1854 (parte I, vol. 1) não está em fac-símile livre. Foi conferido, '
        'palavra a palavra, com o texto latino da la.wikisource, que é o OCR de outra edição. ',
        [{'nome': 'Acta SS. D. N. Pii PP. IX ex quibus excerptus est Syllabus (Roma, 1865), p. 120-128',
          'url': 'https://archive.org/details/actassdnpiippix00piusgoog', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Wikisource latina, «Singulari quadam»',
          'url': 'https://la.wikisource.org/wiki/Singulari_quadam', 'nota': 'o texto de outra edição, transcrito'}]),
    'nostis-et-nobiscum': (
        'O texto de base é o latim das _Acta SS. D. N. Pii PP. IX ex quibus excerptus est Syllabus_ (Roma, 1865, '
        'p. 50-69), transcrito das imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Acta SS. D. N. Pii PP. IX ex quibus excerptus est Syllabus (Roma, 1865), p. 50-69',
          'url': 'https://archive.org/details/actassdnpiippixe00romeuoft', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Acta SS. D. N. Pii PP. IX ex quibus excerptus est Syllabus, outro exemplar (Google Livros)',
          'url': 'https://archive.org/details/actassdnpiippix00piusgoog',
          'nota': 'a mesma edição, usada na conferência'}]),
    'commissum-divinitus': (
        'O texto de base é o latim das _Acta Gregorii Papae XVI_ (vol. 2, Roma, 1901, n. XXIX, p. 32-36), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto). ',
        [{'nome': 'Acta Gregorii Papae XVI, vol. 2 (Roma, 1901), n. XXIX, p. 32-36',
          'url': 'https://archive.org/details/actagregoriipapa0002vinc', 'nota': 'o texto de base, em fac-símile'}]),
    'notre-charge-apostolique': (
        'O texto de base é o francês oficial, publicado nas _Acta Apostolicae Sedis_ (AAS 2 (1910), n. 16, '
        'p. 607-633), transcrito das imagens das páginas, com o texto de reconhecimento do Internet Archive como '
        'rascunho e conferido com ele palavra por palavra (o site da Santa Sé não tem página com esta carta, e o PDF '
        'das AAS que ele oferece é só o texto relido por máquina, sem a imagem das páginas). ',
        [{'nome': 'Acta Apostolicae Sedis 2 (1910), n. 16 (31 de agosto), p. 607-633',
          'url': 'https://archive.org/details/sim_acta-apostolicae-sedis_1910-08-31_2_16',
          'nota': 'o texto de base, em fac-símile'}]),
    'caritate-christi-compulsi': (
        'O texto de base é o latim oficial, publicado nas _Acta Apostolicae Sedis_ (AAS 24 (1932), p. 177-194), '
        'transcrito das imagens das páginas do volume; o site da Santa Sé não tem a encíclica em latim. ',
        [{'nome': 'Acta Apostolicae Sedis, AAS 24 (1932), p. 177-194',
          'url': 'https://archive.org/details/sim_acta-apostolicae-sedis_1932-06-01_24_6',
          'nota': 'o texto oficial, em fac-símile'}]),
    'consulenti-tibi': (
        'O texto de base é o latim da edição de Migne (_Patrologia Latina_, vol. 20, Paris, 1845, col. 495-502, ep. 6), '
        'que reimprime a de Pierre Coustant (1721), transcrito das imagens do volume (o site da Santa Sé não tem o '
        'texto) e consultado, por amostragem, no de Mansi (_Sacrorum conciliorum collectio_, t. 3, Florença, 1759). ',
        [{'nome': 'Patrologia Latina, vol. 20 (Paris, 1845), col. 495-502 (ep. 6)',
          'url': 'https://archive.org/details/patrologiaecursu20mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 3 (Florença, 1759)',
          'url': 'https://archive.org/details/sacrorumconcilio0003phil', 'nota': 'consultado por amostragem (só o OCR)'}]),
    'braga-i': (
        'O texto de base é o latim da _Collectio canonum Ecclesiae Hispanae_ (a «Hispana», atribuída a Isidoro de '
        'Sevilha), na edição de Migne (_Patrologia Latina_, vol. 84, Paris, 1850, col. 561-564), transcrito das imagens '
        'do volume (o site da Santa Sé não tem o texto) e conferido com a transcrição dos anatematismos no _Enchiridion '
        'symbolorum_ de Denzinger, que remete a Mansi (t. 9, col. 774 ss.). ',
        [{'nome': 'Patrologia Latina, vol. 84 (Paris, 1850), col. 561-564',
          'url': 'https://archive.org/details/patrologiaecursu0084mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Denzinger, Enchiridion symbolorum (ed. Bannwart), n. 231-247',
          'url': 'https://archive.org/details/enchiridionsymbo00denz', 'nota': 'a edição usada na conferência'}]),
    'zacarias-745': (
        'O texto de base é o latim da coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, t. 12, '
        'Florença, 1766, «Concilium Romanum II», col. 384, na série intercalada com letras), transcrito das imagens '
        'do volume (o site da Santa Sé não tem o texto); a grafia foi modernizada. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 12 (Florença, 1766), «Concilium Romanum II»',
          'url': 'https://archive.org/details/sacrorumconcilio0012vari', 'nota': 'o texto de base, em fac-símile'}]),
    'reims-1148': (
        'O texto de base é o latim da coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, t. 21, '
        'Veneza, 1776, «Concilium Remense», col. 712-713), transcrito das imagens do volume (o site da Santa Sé não '
        'tem o texto) e conferido com o _Enchiridion symbolorum_ de Denzinger (9ª ed., Würzburgo, 1900, n. XLVI); a '
        'grafia foi modernizada. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 21 (Veneza, 1776), col. 712-713',
          'url': 'https://archive.org/details/sacrorumconcilio0021joan', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Denzinger, Enchiridion symbolorum, 9ª ed. (Würzburgo, 1900), n. XLVI',
          'url': 'https://archive.org/details/enchiridionsymbo00denz_0',
          'nota': 'a edição usada na conferência'}]),
    'ne-super-his': (
        'O texto de base é o latim dos _Annales ecclesiastici_ de Raynaldi, na edição de Theiner (t. 25, Bar-le-Duc, '
        '1872, ano 1334, nn. 35-37, p. 15-16), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e '
        'conferido com a coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, t. 25, Veneza, 1782, '
        'col. 569-570), que traz uma recensão mais curta; a grafia foi modernizada. ',
        [{'nome': 'Raynaldi, Annales ecclesiastici, ed. Theiner, t. 25 (Bar-le-Duc, 1872), ano 1334, nn. 35-37, p. 15-16',
          'url': 'https://archive.org/details/annalesecclesias25barouoft', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 25 (Veneza, 1782), col. 569-570',
          'url': 'https://archive.org/details/sacrorumconcilio0025joan',
          'nota': 'a edição usada na conferência (recensão mais curta)'}]),
    'autrecourt': (
        'O texto de base é o latim do _Chartularium Universitatis Parisiensis_ (t. II, Paris, 1891, n. 1124, '
        'p. 576-586), lido nas imagens do volume (o site da Santa Sé não tem o texto): a carta de sentença do '
        'cardeal Guilherme Court, por mandato de Clemente VI, com as duas cédulas de Nicolau e as censuras aos '
        'artigos, tal como o Arquivo Vaticano a guarda, incompleta no fim. ',
        [{'nome': 'Chartularium Universitatis Parisiensis, t. II (Paris, 1891), n. 1124, p. 576-586',
          'url': 'https://archive.org/details/chartulariumuniv02univuoft', 'nota': 'o texto de base, em fac-símile'}]),
    'proposicoes-laxistas-1679': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. XIX, 1870, const. LIV de Inocêncio XI, '
        'p. 445-449), lido nas imagens do volume (o site da Santa Sé não tem o texto) e conferido, proposição por '
        'proposição, com o _Enchiridion symbolorum_ de Denzinger (11ª ed., Friburgo, 1911, n. 1151-1215). ',
        [{'nome': 'Bullarium Romanum, t. XIX (Turim, 1870), const. LIV, p. 445-449',
          'url': 'https://archive.org/details/bullariumromanum0019aloy', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Denzinger, Enchiridion symbolorum, 11ª ed. (Friburgo, 1911), n. 1151-1215',
          'url': 'https://archive.org/details/enchiridionsymbo01denz', 'nota': 'a edição usada na conferência'}]),
    'caelestis-pastor': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. XIX, 1870, const. CXCI de '
        'Inocêncio XI, p. 774-782), lido nas imagens do volume (o site da Santa Sé não tem o texto) e conferido com '
        'as variantes de outras edições e da de Mainardi que os editores de Turim registram em nota. ',
        [{'nome': 'Bullarium Romanum, t. XIX (Turim, 1870), const. CXCI, p. 774-782',
          'url': 'https://archive.org/details/bullarumdiplomat19cath', 'nota': 'o texto de base, em fac-símile'}]),
    'proposicoes-jansenistas-1690': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. XX, 1870, const. XXXVI de '
        'Alexandre VIII, p. 158-160), lido nas imagens do volume (o site da Santa Sé não tem o texto) e conferido, '
        'nas proposições, com o _Enchiridion symbolorum_ de Denzinger (9ª ed., Würzburg, 1900, nn. 1158-1188). ',
        [{'nome': 'Bullarium Romanum, t. XX (Turim, 1870), const. XXXVI, p. 158-160',
          'url': 'https://archive.org/details/bullarumdiplomat20cath', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Enchiridion symbolorum, de H. Denzinger (9ª ed., 1900), nn. 1158-1188',
          'url': 'https://archive.org/details/enchiridionsymbo00denz_0', 'nota': 'a edição usada na conferência das proposições'}]),
    'cum-alias': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. XX, 1870, const. CLXXVII de '
        'Inocêncio XII, p. 870-872), lido nas imagens do volume (o site da Santa Sé não tem o texto) e conferido com '
        'as variantes da edição de Mainardi que os editores de Turim registram em nota. ',
        [{'nome': 'Bullarium Romanum, t. XX (Turim, 1870), const. CLXXVII, p. 870-872',
          'url': 'https://archive.org/details/bullarumdiplomat20cath', 'nota': 'o texto de base, em fac-símile'}]),
    'toledo-iv-633': (
        'O texto de base é o latim do IV Concílio de Toledo na _Patrologia Latina_ (t. 84, Paris, 1850, col. 365-366), '
        'na coleção de cânones atribuída a Santo Isidoro, transcrito das imagens do volume (o site da Santa Sé não tem '
        'o texto) e conferido com Mansi (t. X, Florença, 1764, col. 611-612). ',
        [{'nome': 'Migne, Patrologia Latina, t. 84 (Paris, 1850), col. 365-366',
          'url': 'https://archive.org/details/patrologiaecursu0084mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. X (Florença, 1764), col. 611-612',
          'url': 'https://archive.org/details/sacrorumconcilio0010vari', 'nota': 'a edição usada na conferência'}]),
    'toledo-vi-638': (
        'O texto de base é o latim do VI Concílio de Toledo na _Patrologia Latina_ (t. 84, Paris, 1850, col. 400-402), '
        'na coleção de cânones atribuída a Santo Isidoro, transcrito das imagens do volume (o site da Santa Sé não tem '
        'o texto) e conferido com Mansi (t. X, Florença, 1764, col. 662-663). ',
        [{'nome': 'Migne, Patrologia Latina, t. 84 (Paris, 1850), col. 400-402',
          'url': 'https://archive.org/details/patrologiaecursu0084mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. X (Florença, 1764), col. 662-663',
          'url': 'https://archive.org/details/sacrorumconcilio0010vari', 'nota': 'a edição usada na conferência'}]),
    'dionisio-262': (
        'A carta de Dionísio só se conserva no fragmento que Santo Atanásio cita em _Sobre os decretos do sínodo de '
        'Niceia_, 26. O texto de base é o grego da edição dos Beneditinos de São Mauro (Atanásio, _Opera omnia_, t. I, '
        'Pádua, 1777, p. 182-183), conferido palavra a palavra na imagem das páginas. A edição de Migne (PG 25) não pôde ser conferida. ',
        [{'nome': 'Atanásio, Opera omnia, ed. dos Beneditinos de São Mauro, t. I (Pádua, 1777)',
          'url': 'https://archive.org/details/gri_33125011205750', 'nota': 'o texto de base, p. 182-183'}]),
    'comissao-biblica-1905': (
        'O texto de base é o latim oficial publicado nas _Acta Sanctae Sedis_ (37, 1904-1905, p. 666; 38, 1905-1906, '
        'p. 124-125), lido da transcrição por máquina do fac-símile do Internet Archive (o site da Santa Sé não tem o texto) '
        'e conferido com a imagem das páginas e com o _Enchiridion Biblicum_ (Roma, 1927). ',
        [{'nome': 'Acta Sanctae Sedis 37 (1904-1905), p. 666 (as citações implícitas)',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1904-1905_37',
          'nota': 'o texto oficial, em fac-símile'},
         {'nome': 'Acta Sanctae Sedis 38 (1905-1906), p. 124-125 (as narrações só na aparência históricas)',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1905-1906_38',
          'nota': 'o texto oficial, em fac-símile'}]),
    'constanca-wyclif-hus': (
        'O texto de base é o latim da coleção de Mansi (t. 27, Veneza, 1784, col. 632-636 para a sessão VIII e '
        '752-756 para a sessão XV), transcrito das imagens do volume e conferido com outro exemplar do mesmo tomo; '
        'o site da Santa Sé não tem o texto. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 27 (Veneza, 1784), col. 632-636 e 752-756',
          'url': 'https://archive.org/details/sacrorumconcilio0027joan', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 27 (outro exemplar)',
          'url': 'https://archive.org/details/bub_gb_ksm48LXlHUEC', 'nota': 'o exemplar usado na conferência'}]),
    'inter-cunctas': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. IV, 1859, p. 665-677), transcrito '
        'das imagens do volume (o site da Santa Sé não tem o texto) e conferido, nos interrogatórios, com o texto '
        'do Concílio de Constança no tomo XXVII de Mansi. Dos dois rols de artigos que a bula transcreve (os 45 de '
        'Wyclif e os 30 de Hus), só fica o aviso que os anuncia, porque são os que o Concílio condenou e estão '
        'no documento próprio. ',
        [{'nome': 'Bullarium Romanum, t. IV (Turim, 1859), p. 665-677',
          'url': 'https://archive.org/details/BR-Tomo-04', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. XXVII',
          'url': 'https://archive.org/details/sacrorumconcilio0027joan', 'nota': 'usado na conferência dos interrogatórios'}]),
    'bautain-1840': (
    'O texto de base é o latim do _Enchiridion symbolorum_ de Denzinger (9ª ed., Würzburgo, 1900, n. CXXIV, p. 352), '
    'lido na imagem da página (o site da Santa Sé não tem o texto). ',
    [{'nome': 'Denzinger, Enchiridion symbolorum, 9ª ed. (Würzburgo, 1900), n. CXXIV, p. 352',
      'url': 'https://archive.org/details/enchiridionsymbo00denz_0', 'nota': 'o texto de base, em fac-símile'}]),
    'bonnetty-1855': (
    'O texto de base é o latim do _Enchiridion symbolorum_ de Denzinger (9ª ed., Würzburgo, 1900, n. CXXX, p. 360), '
    'lido na imagem da página (o site da Santa Sé não tem o texto) e conferido, pelo OCR das imagens, com as _Acta '
    'Sanctae Sedis_ (t. 3, 1867, p. 224). ',
    [{'nome': 'Denzinger, Enchiridion symbolorum, 9ª ed. (Würzburgo, 1900), n. CXXX, p. 360',
      'url': 'https://archive.org/details/enchiridionsymbo00denz_0', 'nota': 'o texto de base, em fac-símile'},
     {'nome': 'Acta Sanctae Sedis, t. 3 (1867), p. 224',
      'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1867_3',
      'nota': 'a conferência, em fac-símile'}]),
    'ontologismo-1861': (
        'O texto de base é o latim das _Acta Sanctae Sedis_ (vol. 3, 1867, p. 204-205), transcrito das imagens das '
        'páginas no fac-símile do Internet Archive (o site da Santa Sé não tem o decreto). ',
        [{'nome': 'Acta Sanctae Sedis, vol. 3 (1867), p. 204-205',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1867_3',
          'nota': 'o texto de base, em fac-símile'}]),
    'ciencia-alma-cristo-1918': (
        'O texto de base é o latim oficial, publicado nas _Acta Apostolicae Sedis_ (vol. 10, 1918, p. 282), transcrito '
        'da imagem da página no fac-símile do Internet Archive (o site da Santa Sé não tem o decreto). ',
        [{'nome': 'Acta Apostolicae Sedis, vol. 10 (1918), p. 282',
          'url': 'https://archive.org/details/sim_acta-apostolicae-sedis_1918-07-01_10_7',
          'nota': 'o texto de base, em fac-símile'}]),
    'berengario': (
        'O texto de base é o latim da coleção de concílios de Mansi (t. 19, Veneza, 1774, col. 900, e t. 20, '
        'Veneza, 1775, col. 524), transcrito das imagens dos volumes (o site da Santa Sé não tem o texto); a '
        'grafia foi modernizada. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 19 (Veneza, 1774), col. 900',
          'url': 'https://archive.org/details/sacrorumconcilio0019joan', 'nota': 'o juramento de 1059, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 20 (Veneza, 1775), col. 524',
          'url': 'https://archive.org/details/sacrorumconcilio0020joan', 'nota': 'o juramento de 1079, em fac-símile'}]),
    'congratulamur-vehementer': (
        'O texto de base é o latim da _Patrologia Latina_ de Migne (t. 143, Paris, 1853, col. 769-773), lido nas '
        'imagens do volume (o site da Santa Sé não tem o texto) e conferido com a coleção de concílios de Mansi '
        '(t. 19, Veneza, 1774, col. 660-664); a grafia foi modernizada. ',
        [{'nome': 'Migne, Patrologia Latina, t. 143 (Paris, 1853), col. 769-773',
          'url': 'https://archive.org/details/patrologiaecur143mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 19 (Veneza, 1774), col. 660-664',
          'url': 'https://archive.org/details/sacrorumconcilio0019joan', 'nota': 'a edição usada na conferência'}]),
    'maiores-ecclesiae': (
        'O texto de base é o latim do _Corpus iuris canonici_ na edição de Emil Friedberg (parte II, Leipzig, '
        '1881, Decretais de Gregório IX, livro III, título 42, cap. 3, col. 644-646), transcrito das imagens do '
        'volume (o site da Santa Sé não tem o texto). É a carta como as Decretais a recolheram, a que o direito '
        'comum cita, com os trechos que o compilador cortou e que Friedberg restitui do registro de Inocêncio III. ',
        [{'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), '
                  'X 3.42.3, col. 644-646',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'}]),
    'cum-marthae': (
        'O texto de base é o latim do _Corpus iuris canonici_ na edição de Emil Friedberg (parte II, Leipzig, '
        '1881, Decretais de Gregório IX, livro III, título 41, cap. 6, col. 637-640), transcrito das imagens do '
        'volume (o site da Santa Sé não tem o texto). É a carta como as Decretais a recolheram, a que o direito '
        'comum cita, com os trechos que o compilador cortou e que Friedberg restitui do registro de Inocêncio III. ',
        [{'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), '
                  'X 3.41.6, col. 637-640',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'}]),
    'unigenitus-1343': (
        'O texto de base é o latim do _Corpus iuris canonici_ na edição de Emil Friedberg (parte II, Leipzig, 1881, '
        '_Extravagantes communes_ V,9,2, col. 1304-1306), transcrito das imagens do volume (o site da Santa Sé não '
        'tem o texto). ',
        [{'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), Extravagantes communes V,9,2, col. 1304-1306',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'}]),
    'execrabilis': (
        'O texto de base é o latim do _Bullarium Romanum_ de Cherubini (t. III, p. 97-98), na transcrição da '
        'Wikisource latina (o site da Santa Sé não tem o texto); conferido na imagem da edição de Turim (t. V, 1860, p. 149-150). ',
        [{'nome': 'Bullarum… Taurinensis editio, t. V (Turim, 1860), p. 149-150, n. III',
          'url': 'https://archive.org/details/bullarumdiplomat05cath', 'nota': 'fac-símile usado na conferência'},
         {'nome': 'Bullarium Romanum, ed. Cherubini, t. III, p. 97-98, transcrição da Wikisource latina',
          'url': 'https://la.wikisource.org/wiki/Execrabilis', 'nota': 'o texto de base'},
         {'nome': 'B. Jungmann, Dissertationes selectae in historiam ecclesiasticam, t. V (Regensburg, 1880), p. 411',
          'url': 'https://archive.org/details/dissertationess05junggoog',
          'nota': 'a citação do início da bula, em fac-símile, usada na conferência'}]),
    'ex-omnibus-afflictionibus': (
        'O texto de base do proêmio e do fecho é o latim impresso em Michael Baius, _Opera cum bullis Pontificum_ '
        '(Colônia, 1696), «Baiana», p. 49-58 (o site da Santa Sé não tem o texto, e a bula não está nos _Bullaria_); '
        'as 79 proposições seguem o _Enchiridion_ de Denzinger (1911), n. 1001-1079, conferido por script com o texto de Baio. ',
        [{'nome': 'Michael Baius, Opera cum bullis Pontificum (Colônia, 1696), «Baiana», p. 49-58',
          'url': 'https://archive.org/details/bub_gb_otOQfLpDWtsC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Denzinger, Enchiridion symbolorum (1911), n. 1001-1080',
          'url': 'https://archive.org/details/enchiridionsymbo00denz', 'nota': 'as proposições, conferidas com Baio'}]),
    'ad-sanctam-beati-petri': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. XVI, 1869, const. CXXXVIII de '
        'Alexandre VII, p. 245-247), lido nas imagens das p. 245 e 247 e, na p. 246, comparado com o OCR do volume (o site da Santa Sé não tem '
        'o texto). A constituição de Inocêncio X, _Cum occasione_, vem nela reimpressa por inteiro e segue o mesmo '
        'texto da nossa edição daquele documento. ',
        [{'nome': 'Bullarium Romanum, t. XVI (Turim, 1869), const. CXXXVIII, p. 245-247',
          'url': 'https://archive.org/details/bullarumdiplomat16cath', 'nota': 'o texto de base, em fac-símile'}]),
    'regiminis-apostolici': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. XVII, 1870, const. DIV de '
        'Alexandre VII, p. 335-337), lido nas imagens do volume e comparado com o seu OCR (o site da Santa Sé não tem '
        'o texto). ',
        [{'nome': 'Bullarium Romanum, t. XVII (Turim, 1870), const. DIV, p. 335-337',
          'url': 'https://archive.org/details/bullarumdiplomat17cath', 'nota': 'o texto de base, em fac-símile'}]),
    'proposicoes-laxistas-1665': (
        'O texto de base é o latim do _Enchiridion symbolorum_ de Denzinger (9ª ed., Würzburgo, 1900, n. XCII, '
        'p. 254-257), lido nas imagens das páginas (o site da Santa Sé não tem o texto); a grafia foi modernizada. '
        'O Denzinger dá só as proposições, sem o texto dos decretos. ',
        [{'nome': 'Denzinger, Enchiridion symbolorum, 9ª ed. (Würzburgo, 1900), n. XCII, p. 254-257',
          'url': 'https://archive.org/details/enchiridionsymbo00denz_0', 'nota': 'o texto de base, em fac-símile'}]),
    'comissao-biblica-1906': ('O texto de base é o latim oficial publicado nas _Acta Sanctae Sedis_ (39, 1906, p. 377-378), lido da '
 'transcrição por máquina do fac-símile do Internet Archive (o site da Santa Sé não tem o texto) e conferido '
 'com a imagem das páginas. ',
 [{'nome': 'Acta Sanctae Sedis 39 (1906), p. 377-378',
   'nota': 'o texto oficial, em fac-símile',
   'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1906_39'}]),
    'comissao-biblica-1907': ('O texto de base é o latim oficial publicado nas _Acta Sanctae Sedis_ (40, 1907, p. 383-384), lido da '
 'transcrição por máquina do fac-símile do Internet Archive (o site da Santa Sé não tem o texto) e conferido '
 'com a imagem das páginas. ',
 [{'nome': 'Acta Sanctae Sedis 40 (1907), p. 383-384',
   'nota': 'o texto oficial, em fac-símile',
   'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1907_40'}]),
    'comissao-biblica-1908': (
        'O texto de base é o latim oficial publicado nas _Acta Sanctae Sedis_ (41, 1908, p. 613-614), lido da '
        'transcrição por máquina do fac-símile do Internet Archive (o site da Santa Sé não tem o texto) e conferido '
        'com o _Enchiridion Biblicum_ (Roma, 1927). ',
        [{'nome': 'Acta Sanctae Sedis 41 (1908), p. 613-614',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1908_41',
          'nota': 'o texto oficial, em fac-símile'}]),
    'comissao-biblica-1912': (
        'O texto de base é o latim oficial publicado nas _Acta Apostolicae Sedis_ (4, 1912, p. 463-465), lido da '
        'transcrição por máquina do fac-símile do Internet Archive (o site da Santa Sé não tem o texto) e conferido '
        'com a imagem da página 465. ',
        [{'nome': 'Acta Apostolicae Sedis 4 (1912), n. 12, p. 463-465',
          'url': 'https://archive.org/details/sim_acta-apostolicae-sedis_acta-apostolicae-sedis_1912-07-01_4_12',
          'nota': 'o texto oficial, em fac-símile'}]),
    'espiritismo-1917': (
        'O texto de base é o latim oficial, publicado nas _Acta Apostolicae Sedis_ (vol. 9, 1917, p. 268), transcrito '
        'da imagem da página no fac-símile do Internet Archive (o site da Santa Sé não tem o decreto). ',
        [{'nome': 'Acta Apostolicae Sedis, vol. 9 (1917), p. 268',
          'url': 'https://archive.org/details/sim_acta-apostolicae-sedis_1917-06-01_9_6',
          'nota': 'o texto de base, em fac-símile'}]),
    'teosofismo-1919': (
        'O texto de base é o latim oficial, publicado nas _Acta Apostolicae Sedis_ (vol. 11, 1919, p. 317), transcrito '
        'da imagem da página no fac-símile do Internet Archive (o site da Santa Sé não tem o decreto). ',
        [{'nome': 'Acta Apostolicae Sedis, vol. 11 (1919), p. 317',
          'url': 'https://archive.org/details/sim_acta-apostolicae-sedis_1919-08-01_11_9',
          'nota': 'o texto de base, em fac-símile'}]),
    'inter-praecipuas': (
        'O texto de base é o latim das _Acta Gregorii Papae XVI_ (vol. 3, Roma, 1901, n. CCLXXVII, p. 332-336), '
        'lido nas imagens do volume (o site da Santa Sé não tem esta encíclica). ',
        [{'nome': 'Acta Gregorii Papae XVI, vol. 3 (Roma, 1901), n. CCLXXVII, p. 332-336',
          'url': 'https://archive.org/details/actagregoriipapa0003vinc', 'nota': 'o texto de base, em fac-símile'}]),
    'nuper-ad-nos': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV (t. I, Veneza, 1754, const. LXXVIII, p. 155-158), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com o OCR independente do '
        'mesmo volume. ',
        [{'nome': 'Bullarium de Bento XIV, t. I (Veneza, 1754), const. LXXVIII, p. 155-158',
          'url': 'https://archive.org/details/bub_gb_tcu6AnCfsqsC', 'nota': 'o texto de base, em fac-símile'}]),
    'comma-joanino-1897': (
        'O texto de base é o latim oficial, publicado nas _Acta Sanctae Sedis_ (vol. 29, 1896-1897, p. 637), '
        'transcrito da imagem da página no fac-símile do Internet Archive e conferido com o reconhecimento '
        'independente do volume (o site da Santa Sé não tem o texto). ',
        [{'nome': 'Acta Sanctae Sedis, vol. 29 (1896-1897), p. 637',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1896-1897_29',
          'nota': 'o texto de base, em fac-símile'}]),
    'flaviano-448': (
        'O texto de base é o grego da coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, '
        't. VI, Florença, 1761: o grego nas col. 733, 736 e 737), transcrito das imagens do volume (o site da Santa '
        'Sé não tem o texto) e conferido palavra a palavra com a edição de E. Schwartz (_Acta conciliorum '
        'oecumenicorum_, t. II, vol. 1, parte 1, 1933, p. 139-140); as palavras são as de Mansi, e a acentuação e a '
        'pontuação seguem o uso moderno. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. VI (Florença, 1761), col. 733-737',
          'url': 'https://archive.org/details/sacrorumconcilio0006joan', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'E. Schwartz, Acta conciliorum oecumenicorum, t. II, vol. 1, parte 1 (Berlim, 1933), p. 139-140',
          'url': 'https://archive.org/details/ActaConciliorumOecumenicorum.ConciliumUniversaleChalcedonensiscomplete',
          'nota': 'a edição usada na conferência'}]),
    'sollicitudo-omnium-ecclesiarum': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. XVI, 1869, const. CCCLXVI, p. 739-742), '
        'lido nas imagens do volume (o site da Santa Sé não tem o texto) e conferido, nos §§ 1, 4, 5 e no começo do § 6, '
        'com a citação que Pio IX faz da constituição na bula _Ineffabilis Deus_. ',
        [{'nome': 'Bullarium Romanum, t. XVI (Turim, 1869), const. CCCLXVI, p. 739-742',
          'url': 'https://archive.org/details/bullarumdiplomat16cath', 'nota': 'o texto de base, em fac-símile'}]),
    'vineam-domini': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. XXI, 1871, const. LXXVI de Clemente XI, '
        'p. 233-236), lido nas imagens do volume (o site da Santa Sé não tem o texto) e comparado, por script, com a '
        'transcrição por máquina do mesmo volume. ',
        [{'nome': 'Bullarium Romanum, t. XXI (Turim, 1871), const. LXXVI, p. 233-236',
          'url': 'https://archive.org/details/bullarumdiplomat21cath', 'nota': 'o texto de base, em fac-símile'}]),
    'ubi-primum-1824': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. VIII, Prato, 1854, const. XXX, p. 53-57), '
        'transcrito das imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Bullarii Romani continuatio, t. VIII (Prato, 1854), const. XXX, p. 53-57',
          'url': 'https://archive.org/details/bub_gb_LyRTtyaBPxoC', 'nota': 'o texto de base, em fac-símile'}]),
    'traditi-humilitati': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. IX, Prato, 1856, const. XVII, p. 25-29), '
        'transcrito das imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Bullarii Romani continuatio, t. IX (Prato, 1856), const. XVII, p. 25-29',
          'url': 'https://archive.org/details/bub_gb_HesOxVqHSV4C', 'nota': 'o texto de base, em fac-símile'}]),
    'super-soliditate': (
        'O texto de base é o do _Bullarii Romani continuatio_ (t. VII, Roma, Tipografia da Reverenda Câmara Apostólica, '
        '1845, const. DCXXVIII, p. 671-677), transcrito das imagens do volume; o site da Santa Sé não tem o texto, e não se '
        'achou outra edição em fac-símile para conferir. ',
        [{'nome': 'Bullarii Romani continuatio, t. VII (Roma, 1845), const. DCXXVIII, p. 671-677',
          'url': 'https://archive.org/details/BRC-Tomo-07', 'nota': 'o texto de base, em fac-símile'}]),
    'trento-sessao-5': (
        'O texto de base é o latim da edição oficial dos _Canones et decreta_ do Concílio (Roma, Paulo Manúcio, '
        '1564, p. 23-25), transcrito das imagens do volume e conferido palavra a palavra com a edição de Leipzig '
        '(Tauchnitz, 1854, que repete a romana de 1834); as palavras, a forma dos nomes e as maiúsculas são as de '
        '1564, a grafia foi modernizada (_u_ e _v_, _ae_) e a pontuação é a de Leipzig. ',
        [{'nome': 'Canones, et decreta sacrosancti oecumenici, et generalis Concilii Tridentini (Roma, 1564), p. 23-25',
          'url': 'https://archive.org/details/bub_gb_r8JnbonCTFwC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (Leipzig, Tauchnitz, 1854), p. 18-20',
          'url': 'https://archive.org/details/canonesetdecreta0000coun', 'nota': 'a edição usada na conferência'}]),
    'trento-sessao-7': (
        'O texto de base é o latim da edição oficial dos _Canones et decreta_ do Concílio (Roma, Paulo Manúcio, '
        '1564, fol. 21r-23r), transcrito das imagens do volume e conferido palavra a palavra com a edição de Leipzig '
        '(Tauchnitz, 1854, que repete a romana de 1834); as palavras, a forma dos nomes e as maiúsculas são as de '
        '1564, a grafia foi modernizada (_u_ e _v_, _ae_) e a pontuação é a de Leipzig. ',
        [{'nome': 'Canones et decreta sacrosancti oecumenici et generalis Concilii Tridentini (Roma, 1564), fol. 21r-23r',
          'url': 'https://archive.org/details/gri_canonesetdec00coun', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Canones et decreta sacrosancti oecumenici Concilii Tridentini (Leipzig, Tauchnitz, 1854), p. 42-45',
          'url': 'https://archive.org/details/canonesetdecreta0000coun', 'nota': 'a edição usada na conferência'}]),
    'cum-dudum': (
        'O texto de base é o latim dos _Annales ecclesiastici_ de Raynaldi, na edição de Theiner (t. 25, Bar-le-Duc, '
        '1872, ano 1341, nn. 48-69, p. 248-266), que o copia do registro vaticano, transcrito e conferido nas imagens do '
        'volume (o site da Santa Sé não tem o texto); nos pontos duvidosos, foi conferido com a primeira edição de '
        'Raynaldi (t. XVI, Roma, 1652) e com as respostas do sínodo armênio de Sis, que repetem os artigos um a um '
        '(Mansi, t. 25, col. 1185-1270); a grafia foi modernizada. ',
        [{'nome': 'Raynaldi, Annales ecclesiastici, ed. Theiner, t. 25 (Bar-le-Duc, 1872), ano 1341, nn. 48-69, p. 248-266',
          'url': 'https://archive.org/details/annalesecclesias25barouoft', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Raynaldi, Annales ecclesiastici, t. XVI (Roma, 1652), ano 1341',
          'url': 'https://archive.org/details/bub_gb_eZk_yq2zYCUC',
          'nota': 'a edição usada na conferência'},
         {'nome': 'J. D. Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 25 (Veneza, 1782), col. 1185-1270',
          'url': 'https://archive.org/details/sacrorumconcilio0025joan',
          'nota': 'as respostas do sínodo armênio, que citam os artigos; usadas nas emendas'}]),
    'agatao-680': (
        'O texto de base é o latim da _Patrologia Latina_ de Migne (vol. 87, Paris, 1851, Agatão, ep. 1, '
        'col. 1161-1214), que reimprime o texto da coleção de concílios de Mansi, transcrito das imagens do '
        'volume (o site da Santa Sé não tem o texto) e conferido com a própria coleção de Mansi (t. 11, '
        'Florença, 1765, col. 233-286, na ação IV de Constantinopla III); as duas edições dão ao lado a versão '
        'grega lida no concílio, que fica de fora, e a grafia foi modernizada. ',
        [{'nome': 'Patrologia Latina, vol. 87 (Paris, 1851), col. 1161-1214',
          'url': 'https://archive.org/details/patrologiaecursu0087mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 11 (Florença, 1765; reimpressão de Paris, 1901), col. 233-286',
          'url': 'https://archive.org/details/sacrorumconcilio0000vari_m7f6', 'nota': 'a edição usada na conferência'}]),
    'fideli-ac-devota': (
        'O texto de base é o latim do _Corpus iuris canonici_ na edição de Emil Friedberg (parte II, Leipzig, 1881, '
        '_Liber Sextus_ I, 1, cap. único, col. 937), transcrito das imagens do volume (o site da Santa Sé não tem o '
        'texto) e conferido com a coleção de concílios de Mansi (t. 24, Veneza, 1780, col. 81). ',
        [{'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Liber Sextus I, 1, col. 937',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'J. D. Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 24 (Veneza, 1780), col. 81',
          'url': 'https://archive.org/details/sacrorumconcilio0024joan',
          'nota': 'a edição usada na conferência'}]),
    'super-quibusdam': (
        'O texto de base é o latim dos _Annales ecclesiastici_ de Raynaldi, na edição de Theiner (t. 25, Bar-le-Duc, '
        '1872, ano 1351, nn. 2-17, p. 502-509), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e '
        'conferido com a primeira edição de Raynaldi (t. XVI, Roma, 1652); a grafia foi modernizada. ',
        [{'nome': 'Raynaldi, Annales ecclesiastici, ed. Theiner, t. 25 (Bar-le-Duc, 1872), ano 1351, nn. 2-17, p. 502-509',
          'url': 'https://archive.org/details/annalesecclesias25barouoft', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Raynaldi, Annales ecclesiastici, t. XVI (Roma, 1652), ano 1351',
          'url': 'https://archive.org/details/bub_gb_eZk_yq2zYCUC',
          'nota': 'a edição usada na conferência'}]),
    'grave-nimis': (
        'O texto de base é o latim do _Corpus iuris canonici_ na edição de Emil Friedberg (parte II, Leipzig, '
        '1881, _Extravagantes communes_ III,12,2, col. 1285-1286), lido nas imagens do volume (o site da Santa '
        'Sé não tem o texto) e conferido com a edição romana do _Corpus_ (Veneza, 1591). O _Corpus_ dá a '
        'constituição sem a intitulação, mas com o «Nulli ergo» final. ',
        [{'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), '
                  'Extravagantes communes III,12,2, col. 1285-1286',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Liber sextus decretalium… Extravagantes tum viginti Ioannis XXII tum communes, t. II (Veneza, 1591), '
                  'p. 227-228',
          'url': 'https://archive.org/details/cualibersextusde02xxxx', 'nota': 'a edição romana usada na conferência'}]),
    'cum-postquam': (
        'O texto de base é o latim da cópia autêntica que o cardeal Caetano mandou fazer em Linz, a 13 de dezembro '
        'de 1518, impressa no primeiro tomo das obras latinas de Lutero (Jena, 1612, fol. 178r-v) e lida nas imagens '
        'do volume; o site da Santa Sé não tem o texto, e ele não está no _Bullarium Romanum_ nem nos _Annales_ de '
        'Raynaldus. Foi conferido com a edição de Erlangen (1865) e com o texto parcial de Kidd (1911). Ficaram de '
        'fora o instrumento do notário e a carta de Caetano aos bispos, que envolvem a decretal na cópia, e as '
        'assinaturas. ',
        [{'nome': 'Tomus primus omnium operum D. Martini Lutheri (Jena, 1612), fol. 178r-v',
          'url': 'https://archive.org/details/bub_gb_f9jqMJXoWd4C', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'D. Martini Lutheri Opera latina varii argumenti, vol. II (Frankfurt e Erlangen, 1865), p. 429-432',
          'url': 'https://archive.org/details/operalatinavari06schmgoog', 'nota': 'a edição usada na conferência'},
         {'nome': 'B. J. Kidd, Documents illustrative of the Continental Reformation (Oxford, 1911), n. 19, p. 39-40',
          'url': 'https://archive.org/details/docreform00kidd', 'nota': 'os dois parágrafos doutrinais, usados na conferência'}]),
    'summo-iugiter': (
        'O texto de base é o latim das _Acta Gregorii Papae XVI_ (vol. 1, Roma, 1901, n. CXXXVIII, p. 140-142), '
        'lido nas imagens do volume e conferido com a edição de A. de Roskovány (_De matrimoniis mixtis_, t. II, '
        'Pécs, 1842, n. 168, p. 212-218); o site da Santa Sé só tem o documento em italiano. ',
        [{'nome': 'Acta Gregorii Papae XVI, vol. 1 (Roma, 1901), n. CXXXVIII, p. 140-142',
          'url': 'https://archive.org/details/actagregoriipapa0001vinc', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'A. de Roskovány, De matrimoniis mixtis inter catholicos et protestantes, t. II (Pécs, 1842), n. 168, p. 212-218',
          'url': 'https://archive.org/details/bub_gb_g76NNdGSBTgC',
          'nota': 'outra edição do século XIX, em fac-símile, usada na conferência'}]),
    'communium-rerum': (
        'O texto de base é o latim oficial, publicado nas _Acta Apostolicae Sedis_ (AAS 1 (1909), p. 333-388), '
        'transcrito das imagens das páginas do volume, onde a metade de baixo de cada página traz uma tradução '
        'italiana, que fica de fora; o site da Santa Sé não tem a encíclica em latim. Foi conferido com a versão '
        'digital do volume no site da Santa Sé, que segue outra composição, com algumas emendas. ',
        [{'nome': 'Acta Apostolicae Sedis, AAS 1 (1909), p. 333-388',
          'url': 'https://archive.org/details/sim_acta-apostolicae-sedis_1909-04-21_1_8',
          'nota': 'o texto oficial, em fac-símile'},
         {'nome': 'Acta Apostolicae Sedis, AAS 1 (1909), p. 333-388',
          'url': 'https://www.vatican.va/archive/aas/documents/AAS-01-1909-ocr.pdf',
          'nota': 'o texto oficial, em versão digital (o texto relido por máquina, sem a imagem das páginas)'}]),
    'teses-tomistas-1914': (
        'O texto de base é o latim oficial, publicado nas _Acta Apostolicae Sedis_ (vol. 6, 1914, p. 383-386), transcrito '
        'da imagem das páginas no fac-símile do Internet Archive (o site da Santa Sé não tem o decreto). ',
        [{'nome': 'Acta Apostolicae Sedis, vol. 6 (1914), p. 383-386',
          'url': 'https://archive.org/details/sim_acta-apostolicae-sedis_1914-08-03_6_11',
          'nota': 'o texto de base, em fac-símile'}]),
    'adiutricem': (
        'O texto de base é o latim oficial, publicado nas _Acta Sanctae Sedis_ (vol. 28, 1895-1896, p. 129-136), '
        'transcrito das imagens das páginas impressas (o site da Santa Sé não tem o texto latino, só traduções). ',
        [{'nome': 'Acta Sanctae Sedis, vol. 28 (1895-1896), p. 129-136',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1895-1896_28',
          'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Acta Sanctae Sedis, vol. 28 (1895-1896), p. 129-136',
          'url': 'https://www.vatican.va/archive/ass/documents/ASS-28-1895-96-ocr.pdf',
          'nota': 'o texto oficial, em versão digital (o texto relido por máquina, sem a imagem das páginas)'}]),
    'fausto-appetente-die': (
        'O texto de base é o latim oficial, publicado nas _Acta Apostolicae Sedis_ (vol. 13, 1921, p. 329-335), '
        'transcrito das imagens das páginas impressas (o site da Santa Sé não tem o texto latino, só traduções). ',
        [{'nome': 'Acta Apostolicae Sedis, vol. 13 (1921), n. 9, p. 329-335',
          'url': 'https://archive.org/details/sim_acta-apostolicae-sedis_1921-07-07_13_9',
          'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Acta Apostolicae Sedis, vol. 13 (1921), p. 329-335',
          'url': 'https://www.vatican.va/archive/aas/documents/AAS-13-1921-ocr.pdf',
          'nota': 'o texto oficial, em versão digital (o texto relido por máquina, sem a imagem das páginas)'}]),
    'dum-acerbissimas': (
        'O texto de base é o latim das _Acta Gregorii Papae XVI_ (vol. 2, Roma, 1901, n. LXIX, p. 85-87), '
        'transcrito das imagens do volume e conferido página por página (o site da Santa Sé não tem o documento). ',
        [{'nome': 'Acta Gregorii Papae XVI, vol. 2 (Roma, 1901), n. LXIX, p. 85-87',
          'url': 'https://archive.org/details/actagregoriipapa0002vinc', 'nota': 'o texto de base, em fac-símile'}]),
    'inter-sodalicia': (
        'O texto de base é o latim oficial das _Acta Apostolicae Sedis_ (vol. 10, 1918, p. 181-185), transcrito das '
        'imagens do fascículo de 1º de maio (o site da Santa Sé não tem o documento). ',
        [{'nome': 'Acta Apostolicae Sedis 10 (1918), p. 181-185',
          'url': 'https://archive.org/details/sim_acta-apostolicae-sedis_1918-05-01_10_5',
          'nota': 'o texto oficial, em fac-símile'}]),
    'cum-quorumdam': (
        'O texto de base é o latim do _Bullarium Romanum_ na edição de Turim (t. VI, 1860, p. 500-502, n. V), lido na imagem '
        'das páginas e conferido por script com o OCR do mesmo volume (o site da Santa Sé não tem o texto). ',
        [{'nome': 'Bullarum… Taurinensis editio, t. VI (Turim, 1860), p. 500-502, n. V',
          'url': 'https://archive.org/details/bullarumdiplomat06cath', 'nota': 'o texto de base e fac-símile usado na conferência'}]),
    'cum-sicut-accepimus': (
        'O texto de base é o latim que Raynaldus transcreve em seus _Annales ecclesiastici_ (ano 1459, n. 31; edição '
        'Baronius-Theiner, t. XXIX, p. 192-193), em dois trechos: a narração dos erros e da sentença, e o dispositivo, com a data; '
        'a carta não está nos _Bullaria_, nem o site da Santa Sé a tem. Lido na imagem das páginas e conferido por script com o OCR '
        'do mesmo volume. ',
        [{'nome': 'Raynaldus, Annales ecclesiastici, ano 1459, n. 31, ed. Baronius-Theiner (Bar-le-Duc), t. XXIX, p. 192-193',
          'url': 'https://archive.org/details/annalesecclesias29barouoft', 'nota': 'o texto de base e fac-símile usado na conferência'}]),
    'licet-ea-quae': (
        'O texto de base é o latim do _Bullarium Romanum_ de Turim (t. V, Turim, 1860, const. XIX de Sisto IV, '
        'p. 263-266), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com o '
        'OCR do mesmo volume. ',
        [{'nome': 'Bullarium Romanum, ed. de Turim, t. V (Turim, 1860), const. XIX de Sisto IV, p. 263-266',
          'url': 'https://archive.org/details/bullarumdiplomat0005ssdn', 'nota': 'o texto de base, em fac-símile'}]),
    'formula-de-auxiliis': (
        'O texto de base é o latim do _Enchiridion symbolorum_ de Denzinger (Herder, 1900, n. 964), lido na imagem '
        'da página e conferido com a edição de 1911 (n. 1090); a fórmula não tem edição oficial, e o Denzinger a dá '
        'com uma lacuna, que mantivemos, marcada por «…». ',
        [{'nome': 'Denzinger, Enchiridion symbolorum et definitionum (Herder, 1900), n. 964',
          'url': 'https://archive.org/details/enchiridionsymbo00denz_0', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Denzinger, Enchiridion symbolorum (Herder, 1911), n. 1090',
          'url': 'https://archive.org/details/enchiridionsymbo00denz', 'nota': 'a edição usada na conferência'}]),
    'pastorale-officium': (
        'O texto de base é o do breve na _Colección de bulas, breves y otros documentos relativos a la Iglesia de '
        'América y Filipinas_ de Francisco Javier Hernáez (Bruxelas, 1879), que o tira do _Bullarium_ da Propaganda '
        'Fide; o site da Santa Sé não o tem, e ele não está nas _Acta_. ',
        [{'nome': 'Francisco Javier Hernáez, Colección de bulas, breves y otros documentos relativos a la Iglesia de '
                  'América y Filipinas, t. I (Bruxelas, 1879), p. 101-102',
          'url': 'https://archive.org/details/afz1341.0001.001.umich.edu',
          'nota': 'o texto latino que seguimos, conferido na imagem das páginas'}]),
    'regimini-universalis': (
        'O texto de base é o latim das _Extravagantes comuns_ (III, 5, 2) na edição de Friedberg (_Corpus Iuris '
        'Canonici_, parte II, Leipzig, 1881, col. 1271-1272), lido nas imagens e conferido com o Denzinger. O site da '
        'Santa Sé não tem o texto. Ficaram de fora o sumário do editor e o aparato crítico. ',
        [{'nome': 'Corpus Iuris Canonici, ed. Friedberg, parte II (Leipzig, 1881), col. 1271-1272',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Denzinger, Enchiridion symbolorum (Herder, 1911), n. 1355-1357 do DH',
          'url': 'https://archive.org/details/enchiridionsymbo00denz', 'nota': 'a edição usada na conferência'}]),
    'cum-ad-aures': (
        'O texto de base é o latim da edição napolitana de Pelella (_Canones et decreta Concilii Tridentini… accedunt '
        'S. Congr. Card. Conc. Trid. interpretum declarationes ac resolutiones_, Nápoles, 1859, sessão XIII, declaração 1, '
        'p. 67-69), lido nas imagens do volume (o site da Santa Sé não tem o texto) e conferido, nos trechos que traz, '
        'com o _Enchiridion symbolorum_ de Denzinger (11ª ed., Friburgo, 1911, n. 1147-1150). ',
        [{'nome': 'Canones et decreta Concilii Tridentini, ed. Pelella (Nápoles, 1859), sessão XIII, p. 67-69',
          'url': 'https://archive.org/details/canonesetdecreta0000scon', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Denzinger, Enchiridion symbolorum, 11ª ed. (Friburgo, 1911), n. 1147-1150',
          'url': 'https://archive.org/details/enchiridionsymbo00denz', 'nota': 'a edição usada na conferência, que traz só trechos'}]),
    'inter-multiplices-1690': (
        'O texto de base é o latim do _Bullarium Romanum_ (t. IX, Roma, 1734, Alexandre VIII, const. XXII, '
        'p. 38-40), transcrito das imagens das páginas (o site da Santa Sé não tem o texto) e conferido com '
        'outro exemplar da mesma edição. ',
        [{'nome': 'Bullarium Romanum, t. IX (Roma, 1734), const. XXII, p. 38-40',
          'url': 'https://archive.org/details/bub_gb_2n3WzmPPEGkC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium Romanum, t. IX (Roma, 1734), outro exemplar',
          'url': 'https://archive.org/details/A210098', 'nota': 'usado na conferência'}]),
    'detestabilem': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV (t. IV, Roma, 1758, const. VI, p. 22-25), '
        'lido nas imagens do volume (o site da Santa Sé não tem o texto) e conferido com a reimpressão do mesmo '
        'tomo (Roma, 1762). ',
        [{'nome': 'Bullarium de Bento XIV, t. IV (Roma, 1758), const. VI, p. 22-25',
          'url': 'https://archive.org/details/bub_gb_msV45BIvmX4C', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium de Bento XIV, t. IV (Roma, 1762), const. VI',
          'url': 'https://archive.org/details/bub_gb_yNDWiDYJBm4C', 'nota': 'a reimpressão usada na conferência'}]),
    'deessemus-nobis': (
        'O texto de base é o latim da coletânea de Agostinho de Roskovány (_Matrimonium in ecclesia catholica potestati '
        'ecclesiasticae subiectum_, t. I, Pest, 1870, Mon. 136, p. 420-432), que o dá «ex Bullario Pii VI»; foi lido nas '
        'imagens do volume (o site da Santa Sé não tem o texto) e conferido, nas imagens, com a coleção de Migne '
        '(_Theologiae cursus completus_, t. XXV, Paris, 1840, col. 693-700), que dá o mesmo texto com as abreviaturas '
        'desdobradas. ',
        [{'nome': 'A. de Roskovány, Matrimonium in ecclesia catholica potestati ecclesiasticae subiectum, t. I (Pest, 1870), Mon. 136, p. 420-432',
          'url': 'https://archive.org/details/bub_gb_UeyvPPp_JOgC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Migne, Theologiae cursus completus, t. XXV (Paris, 1840), col. 693-700',
          'url': 'https://archive.org/details/theologiaecursu25mign', 'nota': 'a edição usada na conferência'}]),
    'etsi-fraternitatis': (
        'O texto de base é o latim da coletânea de Agostinho de Roskovány, _De matrimoniis mixtis inter Catholicos '
        'et Protestantes_ (t. II, Pest, 1842, n. 77, p. 86-90), transcrito das imagens das páginas e conferido com '
        'o de Gasparri, _Codicis Iuris Canonici Fontes_ (vol. II, Roma, 1924, n. 477, p. 717-719), que o reproduz '
        'de Roskovány; o site da Santa Sé não tem o texto. O breve não saiu no _Bullarium_, e o que se imprimiu '
        'é um extrato: as duas passagens em itálico e entre parênteses são do editor, que assim marca o que omitiu. ',
        [{'nome': 'A. de Roskovány, De matrimoniis mixtis inter Catholicos et Protestantes, t. II (Pest, 1842), '
                  'n. 77, p. 86-90',
          'url': 'https://archive.org/details/bub_gb_g76NNdGSBTgC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'P. Gasparri, Codicis Iuris Canonici Fontes, vol. II (Roma, 1924), n. 477, p. 717-719',
          'url': 'https://archive.org/details/CICF-Gasparri', 'nota': 'usado na conferência'}]),
    'singulari-nobis': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV, t. III, na edição das _Opera omnia_ (Prato, 1846, '
        'p. 10-14), transcrito das imagens do volume (o site da Santa Sé não tem o breve). Foi conferido com o '
        '_Bullarium_ de Roma (1753). ',
        [{'nome': 'Benedicti XIV Opera omnia, t. XVII (Bullarium, t. III) (Prato, 1846), p. 10-14',
          'url': 'https://archive.org/details/benedictixivdela0003unse', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium de Bento XIV, t. III (Roma, 1753)',
          'url': 'https://archive.org/details/A210106', 'nota': 'a conferência'}]),
    'acerbissimum-vobiscum': (
        'O texto de base é o latim das _Acta SS. D. N. Pii PP. IX ex quibus excerptus est Syllabus_ (Roma, 1865, '
        'p. 110-119), transcrito das imagens do volume; o site da Santa Sé não tem a alocução em latim. Foi '
        'conferido com outro exemplar da mesma edição. ',
        [{'nome': 'Acta SS. D. N. Pii PP. IX ex quibus excerptus est Syllabus (Roma, 1865), p. 110-119',
          'url': 'https://archive.org/details/actassdnpiippixe00romeuoft', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Acta SS. D. N. Pii PP. IX ex quibus excerptus est Syllabus (Roma, 1865), outro exemplar',
          'url': 'https://archive.org/details/actassdnpiippix00piusgoog', 'nota': 'a conferência'}]),
    'mirabilis-illa-constantia': (
        'O texto de base é o do _Archiv für katholisches Kirchenrecht_ (vol. 33, Mogúncia, 1875, p. 344-348 e '
        '465-466), transcrito das imagens do volume: a declaração, em alemão, e a carta de Pio IX, em latim (o '
        'site da Santa Sé e as _Acta Sanctae Sedis_ não a têm). ',
        [{'nome': 'Archiv für katholisches Kirchenrecht 33 (1875), p. 344-348 e 465-466',
          'url': 'https://archive.org/details/archivfurkathol01verigoog',
          'nota': 'o texto de base, em fac-símile'}]),
    'ab-aegyptiis': (
        'O texto de base é o latim do _Chartularium Universitatis Parisiensis_ de Heinrich Denifle e Émile '
        'Chatelain (t. I, Paris, 1889, n. 59, p. 114-116), que o dá pelo registro original da carta (Registro '
        'Vaticano de Gregório IX, ano 2, ep. 20), transcrito das imagens do volume (o site da Santa Sé não tem o '
        'texto) e conferido com o de Raynaldus nos _Annales ecclesiastici_ (ano 1228, n. 29-30). ',
        [{'nome': 'H. Denifle e É. Chatelain, Chartularium Universitatis Parisiensis, t. I (Paris, 1889), n. 59, '
                  'p. 114-116',
          'url': 'https://archive.org/details/chartulariumuniv01univuoft', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'O. Raynaldus, Annales ecclesiastici, ano 1228, n. 29-30, em Baronius, Annales ecclesiastici, '
                  'ed. Theiner, t. 20 (Bar-le-Duc, 1870), p. 555-556',
          'url': 'https://archive.org/details/annalesecclesias20barouoft',
          'nota': 'o texto usado na conferência (de «Sane tacti» até «consumant»)'}]),
    'transiturus': (
        'O texto de base é o latim do _Bullarium_ de Turim (_Bullarum diplomatum et privilegiorum sanctorum '
        'Romanorum pontificum, Taurinensis editio_, t. III, Turim, 1858, Urbano IV, const. XIX, p. 705-708), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com o texto da mesma bula '
        'nas Clementinas (Clem. III,16 un.), na edição de Friedberg. ',
        [{'nome': 'Bullarum diplomatum et privilegiorum sanctorum Romanorum pontificum, Taurinensis editio, t. III '
                  '(Turim, 1858), Urbano IV, const. XIX, p. 705-708',
          'url': 'https://archive.org/details/bullarumdiplomat03cath_0', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881), Clementinae III,16 un., '
                  'col. 1175-1178',
          'url': 'https://archive.org/details/BD1141952',
          'nota': 'o texto da bula nas Clementinas, usado na conferência'}]),
    'sub-catholicae-professione': (
        'O texto de base é o latim do _Bullarium Romanum_ na edição de Turim (t. III, 1858, Inocêncio IV, '
        'const. XXXV, p. 580-583), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e '
        'conferido, nos parágrafos 4 a 21, com o trecho que Raynaldus publica nos _Annales ecclesiastici_ '
        '(ano 1254, n. 7-8). ',
        [{'nome': 'Bullarium diplomatum et privilegiorum sanctorum Romanorum pontificum, ed. de Turim, t. III '
                  '(Turim, 1858), Inocêncio IV, const. XXXV, p. 580-583',
          'url': 'https://archive.org/details/bullarumdiplomat03cath', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'O. Raynaldus, Annales ecclesiastici, ano 1254, n. 7-8, em Baronius, Annales ecclesiastici, '
                  'ed. Theiner, t. 21 (Bar-le-Duc, 1870), p. 455-457',
          'url': 'https://archive.org/details/annalesecclesias21barouoft',
          'nota': 'o trecho dos parágrafos 4 a 21, com cortes e variantes, usado na conferência'}]),
    'gloriosam-ecclesiam': (
        'O texto de base é o latim do _Bullarium Romanum_ (edição de Turim, t. IV, 1859, const. XIII de João XXII, '
        'p. 261-268), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com o '
        '_Bullarium Franciscanum_ (t. V, ed. C. Eubel, Roma, 1898, n. 302), que dá o texto do registro vaticano, '
        'menos a cláusula final. ',
        [{'nome': 'Bullarium Romanum, t. IV (Turim, 1859), const. XIII de João XXII, p. 261-268',
          'url': 'https://archive.org/details/BR-Tomo-04', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium Franciscanum, t. V, ed. C. Eubel (Roma, 1898), n. 302, p. 138-142',
          'url': 'https://archive.org/details/bwb_W9-CWU-973_5', 'nota': 'o texto do registro, usado na conferência'}]),
    'licet-iuxta-doctrinam': (
        'O texto de base é o latim da bula como a recolhe Odoricus Raynaldus nos _Annales ecclesiastici_ (ano de 1327, '
        'n. 28-35, na edição de Theiner, t. XXIV, Bar-le-Duc, 1872, p. 322-329), transcrito das imagens do volume '
        '(o site da Santa Sé não tem o texto); Raynaldus a cita entre aspas, e termina a bula em «etc.», sem a cláusula '
        'final. Não houve outra edição para conferir. ',
        [{'nome': 'Raynaldus, Annales ecclesiastici, ano 1327, n. 28-35 (ed. Theiner, t. XXIV, Bar-le-Duc, 1872), p. 322-329',
          'url': 'https://archive.org/details/annalesecclesias24barouoft', 'nota': 'o texto de base, em fac-símile'}]),
    'antiquorum-habet': (
        'O texto de base é o latim do _Corpus iuris canonici_ na edição de Emil Friedberg (parte II, Leipzig, '
        '1881, _Extravagantes communes_ V,9,1, col. 1303-1304), transcrito das imagens do volume (o site da '
        'Santa Sé não tem o texto), conferido com o _Bullarium Romanum_ de Turim (t. IV, 1859, p. 156-157). ',
        [{'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), '
                  'Extravagantes communes V,9,1, col. 1303-1304',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium Romanum, ed. de Turim, t. IV (1859), const. XV, p. 156-157',
          'url': 'https://archive.org/details/BR-Tomo-04', 'nota': 'o texto da conferência, com o proêmio'}]),
    'ex-gravi-ad-nos': (
        'O texto de base é o latim do _Corpus iuris canonici_ na edição de Emil Friedberg (parte II, Leipzig, '
        '1881, _Clementinae_ V,5,un., col. 1184), transcrito das imagens do volume (o site da Santa Sé não tem '
        'o texto). É a forma que o decreto tem nas _Clementinas_, publicadas por João XXII em 1317; a coleção '
        'de Mansi só remete a elas. ',
        [{'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), '
                  'Clementinae V,5,un., col. 1184',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'}]),
    'constanca-sessao-13': (
        'O texto de base é o latim da coleção de Mansi (t. 27, Veneza, 1784, col. 727-728), transcrito das imagens '
        'do volume e conferido com Labbe e Cossart (t. 12, Paris, 1671); o site da Santa Sé não tem o texto. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 27 (Veneza, 1784), col. 727-728',
          'url': 'https://archive.org/details/sacrorumconcilio0027joan', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Labbe e Cossart, Sacrosancta concilia, t. 12 (Paris, 1671)',
          'url': 'https://archive.org/details/gri_33125010890453', 'nota': 'usado na conferência'}]),
    'quilibet-tyrannus': (
        'O texto de base é o latim da coleção de Mansi (t. 27, Veneza, 1784, col. 765-766), transcrito da imagem '
        'da página e conferido com Labbe e Cossart (t. 12, Paris, 1671); o site da Santa Sé não tem o texto. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 27 (Veneza, 1784), col. 765-766',
          'url': 'https://archive.org/details/sacrorumconcilio0027joan', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Labbe e Cossart, Sacrosancta concilia, t. 12 (Paris, 1671)',
          'url': 'https://archive.org/details/gri_33125010890453', 'nota': 'usado na conferência'}]),
    'inter-multiplices-1515': (
        'O texto de base é o latim da bula de Leão X lida na sessão 10 do Concílio de Latrão V, tal como a '
        'imprime a _Sacrorum conciliorum nova et amplissima collectio_ (t. 32, Paris, Welter, 1901, continuação da '
        'coleção de Mansi, col. 905-907), transcrito das imagens das páginas (o site da Santa Sé não tem o texto) '
        'e conferido com o _Bullarium_ de Cocquelines (t. III, parte 3, Roma, 1743, Leão X, const. XII). ',
        [{'nome': 'Sacrorum conciliorum collectio, t. 32 (Paris, 1901), col. 905-907',
          'url': 'https://archive.org/details/sacrorumconcilio0032joan', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarum privilegiorum ac diplomatum Romanorum Pontificum amplissima collectio, t. III, parte 3 (Roma, 1743), Leão X, const. XII',
          'url': 'https://archive.org/details/bub_gb_ToYm2SO0V9kC', 'nota': 'usado na conferência'}]),
    'in-eam-pro-nostro': (
        'O texto de base é o latim da constituição de São Pio V tal como a imprime o _Bullarum privilegiorum ac '
        'diplomatum Romanorum Pontificum amplissima collectio_ de Cocquelines (t. IV, parte 3, Roma, 1746, const. '
        'CLXII, p. 145-146), transcrito das imagens das páginas (o site da Santa Sé não tem o texto) e conferido '
        'com o _Bullarium_ da edição de Turim (t. VII, 1862, const. CLXXXI). ',
        [{'nome': 'Bullarum privilegiorum… collectio (Cocquelines), t. IV, parte 3 (Roma, 1746), const. CLXII, p. 145-146',
          'url': 'https://archive.org/details/A210083', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarum diplomatum et privilegiorum… Taurinensis editio, t. VII (Turim, 1862), const. CLXXXI',
          'url': 'https://archive.org/details/bullarumdiplomat0007vari_t2g0', 'nota': 'usado na conferência'}]),
    'gaudemus-in-domino': (
        'O texto de base é o latim da decretal como está nas _Decretais_ de Gregório IX (X 4.19.8), na edição de '
        'Emil Friedberg (_Corpus iuris canonici_, parte II, Leipzig, 1881, col. 723-724), transcrito das imagens '
        'do volume (o site da Santa Sé não tem o texto) e conferido com o texto da _Compilatio tertia_ na '
        '_Patrologia Latina_ de Migne (vol. 216, col. 1269-1272). ',
        [{'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), '
                  'X 4.19.8, col. 723-724',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Patrologia Latina, vol. 216 (Paris, 1855), col. 1269-1272 (Compilatio tertia, 4.14.2)',
          'url': 'https://archive.org/details/patrologiaecursu0216mign', 'nota': 'a edição usada na conferência'}]),
    'debitum-officii': (
        'O texto de base é o latim da carta como a imprime a _Patrologia Latina_ de Migne (vol. 215, col. 985-987), '
        'que junta a decretal de Gregório IX (X 3.42.4 e X 1.21.5) e os acréscimos de Pithou, transcrito das imagens '
        'do volume (o site da Santa Sé não tem o texto) e conferido com as _Decretais_ na edição de Friedberg. ',
        [{'nome': 'Patrologia Latina, vol. 215 (Paris, 1855), col. 985-987 (Registro IX, 159)',
          'url': 'https://archive.org/details/patrologiaecur215mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), X 3.42.4, col. 647-648, e X 1.21.5, col. 147',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'a edição usada na conferência'}]),
    'apostolicam-sedem': (
        'O texto de base é o latim da decretal como está nas _Decretais_ de Gregório IX (X 3.43.2), na edição de '
        'Emil Friedberg (_Corpus iuris canonici_, parte II, Leipzig, 1881, col. 648), com as palavras que ele '
        'restitui pelas coleções anteriores, transcrito das imagens do volume (o site da Santa Sé não tem o texto) '
        'e conferido com o texto da _Patrologia Latina_ de Migne (vol. 179, col. 624-625). ',
        [{'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), '
                  'X 3.43.2, col. 648',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Patrologia Latina, vol. 179 (Paris, 1855), col. 624-625 (ep. DLVIII)',
          'url': 'https://archive.org/details/patrologiaecur179mign', 'nota': 'a edição usada na conferência'}]),
    'sicut-universitatis-conditor': (
        'O texto de base é o latim de duas edições, transcrito das imagens dos volumes (o site da Santa Sé não '
        'tem os textos): a _Sicut universitatis conditor_, da edição de Migne (_Patrologia latina_, t. 214, '
        'Paris, 1855, col. 377-378, Registro, livro I, carta 401), e a _Novit ille_, do _Corpus iuris canonici_ '
        'de Emil Friedberg (parte II, Leipzig, 1881, Decretais de Gregório IX, livro II, título I, cap. 13, '
        'col. 242-244), conferida com Migne (t. 215, col. 325-328, Registro, livro VII, carta 42). ',
        [{'nome': 'Patrologia latina, ed. Migne, t. 214 (Paris, 1855), col. 377-378 (Registro, I, 401)',
          'url': 'https://archive.org/details/patrologiaecurs202unkngoog',
          'nota': 'o texto de base da _Sicut universitatis conditor_, em fac-símile'},
         {'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), '
                  'Decretales Gregorii IX, II, 1, 13, col. 242-244',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base da _Novit ille_, em fac-símile'},
         {'nome': 'Patrologia latina, ed. Migne, t. 215 (Paris, 1855), col. 325-328 (Registro, VII, 42)',
          'url': 'https://archive.org/details/patrologiaecursu0215mign_f2r4',
          'nota': 'o texto do registro, usado na conferência da _Novit ille_'},
         {'nome': 'Patrologia latina, ed. Migne, t. 216 (Paris, 1855), col. 1186',
          'url': 'https://archive.org/details/patrologiaecursu0216mign',
          'nota': 'a _Sicut universitatis conditor_ na coletânea das decretais de Inocêncio III, usada para duas lições'}]),
    'quanto-te-magis': (
        'O texto de base é o latim da decretal como está nas _Decretais_ de Gregório IX (X 4.19.7), na edição de '
        'Emil Friedberg (_Corpus iuris canonici_, parte II, Leipzig, 1881, col. 722-723), restituído por ele ao '
        'Registro de Inocêncio III, transcrito das imagens do volume (o site da Santa Sé não tem o texto) e '
        'conferido com o Registro na _Patrologia Latina_ de Migne (vol. 214, col. 588-590). ',
        [{'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), '
                  'X 4.19.7, col. 722-723',
          'url': 'https://archive.org/details/BD1141952', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Patrologia Latina, vol. 214 (Paris, 1855), col. 588-590 (Registro de Inocêncio III, livro II, '
                  'carta 50)',
          'url': 'https://archive.org/details/patrologiaecursu0214mign_x4q8',
          'nota': 'a edição usada na conferência'}]),
    'cum-venisset': (
        'O texto de base é o latim do Registro de Inocêncio III (livro VII, carta 3), na _Patrologia Latina_ de '
        'Migne (vol. 215, col. 282-288), que o dá pelo apógrafo de Conti, transcrito das imagens do volume (o site '
        'da Santa Sé não tem o texto) e conferido com o texto das _Decretais_ de Gregório IX (X 1.15.1), na edição de '
        'Emil Friedberg (_Corpus iuris canonici_, parte II, Leipzig, 1881, col. 131-134). ',
        [{'nome': 'Patrologia Latina, vol. 215 (Paris, 1855), col. 282-288 (Registro de Inocêncio III, livro VII, '
                  'carta 3)',
          'url': 'https://archive.org/details/patrologiaecursu0215mign_f2r4', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Corpus iuris canonici, ed. Friedberg, parte II (Leipzig, 1881; reimpressão de Graz, 1955), '
                  'X 1.15.1, col. 131-134',
          'url': 'https://archive.org/details/BD1141952',
          'nota': 'o texto das Decretais, usado na conferência'}]),
    'regi-regum': (
        'O texto de base é o latim da coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, '
        't. 11, Florença, 1765; reimpressão de Paris, 1901, col. 725-736), onde a carta vem no fim das atas de '
        'Constantinopla III, transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido '
        'com a _Patrologia Latina_ de Migne (vol. 96, ep. 3, col. 399-412); as duas edições dão ao lado a versão '
        'grega, que fica de fora, e a grafia foi modernizada. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 11 (Florença, 1765; reimpressão de Paris, 1901), col. 725-736',
          'url': 'https://archive.org/details/sacrorumconcilio0000vari_m7f6', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Patrologia Latina, vol. 96 (Paris, 1862), Leão II, ep. 3, col. 399-412',
          'url': 'https://archive.org/details/patrologiaecursu0096mign', 'nota': 'a edição usada na conferência'}]),
    'sicut-aqua': (
        'O texto de base é o latim da edição crítica de Ludovicus M. Hartmann, _Gregorii I papae Registrum '
        'epistolarum_ (t. II, parte 2, livros X a XIV, Berlim, 1895, livro X, ep. 21, p. 256-258), no fac-símile do '
        'volume (o site da Santa Sé não tem o texto), conferido com o texto da _Patrologia Latina_ de Migne '
        '(vol. 77, col. 1097-1100, ep. 39 do livro X), que reproduz a edição dos beneditinos de São Mauro. ',
        [{'nome': 'L. M. Hartmann, Gregorii I papae Registrum epistolarum, t. II, pars II (Berlim, 1895), livro X, ep. 21, '
                  'p. 256-258',
          'url': 'https://archive.org/details/gregoriiipapaer00greggoog', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Patrologia Latina, vol. 77 (Paris, 1849), col. 1097-1100 (ep. 39 do livro X)',
          'url': 'https://archive.org/details/patrologiaecur77mign', 'nota': 'a edição usada na conferência'}]),
    'dilectionis-vestrae': (
        'O texto de base é o latim da edição crítica de Ludovicus M. Hartmann, _Gregorii I papae Registrum '
        'epistolarum_ (t. II, parte 2, Berlim, 1895, apêndice III, ep. 2, p. 445-449), que o toma do único códice '
        '(Paris, lat. 1682, séc. IX), no fac-símile do volume (o site da Santa Sé não tem o texto), conferido com a '
        '_Patrologia Latina_ de Migne (vol. 72, col. 711-716). ',
        [{'nome': 'L. M. Hartmann, Gregorii I papae Registrum epistolarum, t. II, pars II (Berlim, 1895), apêndice III, ep. 2, '
                  'p. 445-449',
          'url': 'https://archive.org/details/gregoriiipapaer00greggoog', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Patrologia Latina, vol. 72 (Paris, 1849), col. 711-716',
          'url': 'https://archive.org/details/patrologiaecur72mign', 'nota': 'a edição usada na conferência'}]),
    'si-tamen-licet': (
        'O texto de base é o latim da edição crítica de Albert Werminghoff, _Concilia aevi Karolini_ (t. I, parte 1, '
        'Monumenta Germaniae Historica, Hannover e Leipzig, 1906, n. 19 C, p. 122-130), feita sobre os manuscritos de '
        'Munique (lat. 14468, de 821), de Reims (385) e de Paris (lat. 1568), transcrito das imagens do volume (o site '
        'da Santa Sé não tem o texto). Mansi (t. XIII) e a _Patrologia Latina_ (vol. 98) trazem a carta, mas sem a '
        'colação dos manuscritos. ',
        [{'nome': 'A. Werminghoff, Concilia aevi Karolini, t. I, pars 1 (MGH, Concilia II/1, 1906), p. 122-130',
          'url': 'https://archive.org/details/conciliaaevikaro2pt1werm', 'nota': 'o texto de base, em fac-símile'}]),
    'institutio-universalis': (
        'O texto de base é o latim de Philipp Jaffé, _Monumenta Carolina_ (_Bibliotheca rerum Germanicarum_, t. IV, '
        'Berlim, 1867, Codex Carolinus, ep. 99, p. 292-306), que edita o _Codex Carolinus_ de Viena, transcrito das '
        'imagens do volume (o site da Santa Sé não tem o texto) e conferido com a _Patrologia Latina_ de Migne '
        '(vol. 98, col. 385 ss.). ',
        [{'nome': 'P. Jaffé, Monumenta Carolina (Bibliotheca rerum Germanicarum IV, 1867), p. 292-306',
          'url': 'https://archive.org/details/monumentacaroli00unkngoog', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Patrologia Latina, vol. 98 (Paris, 1851), col. 385 ss. (Cod. Car. 96)',
          'url': 'https://archive.org/details/patrologiaecursu0098mign', 'nota': 'a edição usada na conferência'}]),
    'per-filium-nostrum': (
        'O texto de base é o latim da coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, t. 8, '
        'Florença, 1762, col. 735-737), que o toma de Sirmond (_Concilia antiqua Galliae_, t. I, Paris, 1629) e o '
        'imprime com as lições de outros manuscritos à margem; foi transcrito das imagens do volume (o site da Santa '
        'Sé não tem o texto) e conferido, palavra por palavra, com a camada de texto do próprio exemplar. A edição '
        'crítica de Maassen (MGH, 1893), que dá o concílio, não imprime a carta. ',
        [{'nome': 'J. D. Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 8 (Florença, 1762), col. 735-737',
          'url': 'https://archive.org/details/sacrorumconcilio0008joan', 'nota': 'o texto de base, em fac-símile'}]),
    'olim-quidem': (
        'O texto de base é o latim da coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, t. 8, '
        'Florença, 1762, col. 803-806), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e '
        'conferido, palavra por palavra, com a camada de texto do próprio exemplar e com a _Patrologia Latina_ de '
        'Migne (vol. 66, col. 20-24), que traz a mesma forma da carta, com os testemunhos. ',
        [{'nome': 'J. D. Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 8 (Florença, 1762), col. 803-806',
          'url': 'https://archive.org/details/sacrorumconcilio0008joan', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Patrologia Latina, vol. 66 (Paris, 1859), col. 20-24',
          'url': 'https://archive.org/details/patrologiaecur66mign', 'nota': 'a edição usada na conferência'}]),
    'inter-ea-quae': (
        'O texto de base é o latim da edição crítica de Andreas Thiel, _Epistolae Romanorum pontificum genuinae_ '
        '(t. I, Braunsberg, 1868, ep. 137 de Hormisdas, p. 959-965), transcrito das imagens do volume (o site da '
        'Santa Sé não tem o texto). Thiel dá a carta com a lição dos manuscritos e as variantes das edições antigas '
        'no aparato, que conferimos. ',
        [{'nome': 'A. Thiel, Epistolae Romanorum pontificum genuinae, t. I (Braunsberg, 1868), ep. 137, p. 959-965',
          'url': 'https://archive.org/details/epistolaeromanor01cath', 'nota': 'o texto de base, em fac-símile'}]),
    'sicut-rationi': (
        'O texto de base é o latim da edição crítica de Andreas Thiel, _Epistolae Romanorum pontificum genuinae_ '
        '(t. I, Braunsberg, 1868, ep. 124 de Hormisdas, p. 926-931), transcrito das imagens do volume (o site da '
        'Santa Sé não tem o texto). Thiel dá a carta com a lição dos manuscritos e as variantes das edições antigas '
        'no aparato, que conferimos. ',
        [{'nome': 'A. Thiel, Epistolae Romanorum pontificum genuinae, t. I (Braunsberg, 1868), ep. 124, p. 926-931',
          'url': 'https://archive.org/details/epistolaeromanor01cath', 'nota': 'o texto de base, em fac-símile'}]),
    'exordium-pontificatus': (
        'O texto de base é o latim da edição crítica de Andreas Thiel, _Epistolae Romanorum pontificum genuinae_ '
        '(t. I, Braunsberg, 1868, ep. 1 de Anastásio II, p. 615-623), transcrito das imagens do volume (o site da Santa '
        'Sé não tem o texto) e conferido com o aparato do próprio Thiel e com a recensão hispânica da carta (_Collectio '
        'decretalium_, na _Patrologia Latina_ 84). ',
        [{'nome': 'A. Thiel, Epistolae Romanorum pontificum genuinae, t. I (Braunsberg, 1868), ep. 1 de Anastásio II, p. 615-623',
          'url': 'https://archive.org/details/epistolaeromanor01cath', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Wikisource latina, «Collectio decretalium/CV»',
          'url': 'https://la.wikisource.org/wiki/Collectio_decretalium/CV',
          'nota': 'a recensão hispânica da carta (Patrologia Latina 84), transcrita; usada na conferência'}]),
    'quantum-presbyterorum': (
        'O texto de base é o latim da edição crítica de Andreas Thiel, _Epistolae Romanorum pontificum genuinae_ '
        '(t. I, Braunsberg, 1868, ep. 2 de Simplício, p. 177-179), transcrito das imagens do volume (o site da Santa '
        'Sé não tem o texto) e conferido com o texto da _Patrologia Latina_ de Migne (vol. 58, col. 41-42). ',
        [{'nome': 'A. Thiel, Epistolae Romanorum pontificum genuinae, t. I (Braunsberg, 1868), ep. 2, p. 177-179',
          'url': 'https://archive.org/details/epistolaeromanor01cath', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Patrologia Latina, vol. 58 (Paris, 1847), col. 41-42 (ep. 5)',
          'url': 'https://archive.org/details/patrologiaecursu0058mign', 'nota': 'a edição usada na conferência'}]),
    'manet-beatum': (
        'O texto de base é o latim da _Patrologia Latina_ de Migne (vol. 20, Paris, 1845, ep. 15 de Bonifácio I, '
        'col. 779-784), que reimprime a edição crítica de Pierre Coustant (1721), transcrito das imagens do volume '
        '(o site da Santa Sé não tem o texto) e conferido palavra a palavra com o de Mansi (_Sacrorum conciliorum nova '
        'et amplissima collectio_, t. VIII, Florença, 1762, col. 756-759). ',
        [{'nome': 'Patrologia Latina, vol. 20 (Paris, 1845), col. 779-784 (ep. 15)',
          'url': 'https://archive.org/details/patrologiaecursu20mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. VIII (Florença, 1762), col. 756-759',
          'url': 'https://archive.org/details/sacrorumconcilio0008joan', 'nota': 'a edição usada na conferência'}]),
    'cuperemus-quidem': (
        'O texto de base é o latim da _Patrologia Latina_ de Migne (t. 50, Paris, 1846, ep. 4 de Celestino I, col. '
        '429-436), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com Mansi, '
        '_Sacrorum conciliorum nova et amplissima collectio_ (t. IV). ',
        [{'nome': 'Patrologia Latina, t. 50 (Paris, 1846), ep. 4, col. 429-436',
          'url': 'https://archive.org/details/patrologiaecursu50hammuoft', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum collectio, t. IV (Florença, 1760), col. 465-467',
          'url': 'https://archive.org/details/sacrorumconcilio0004phil', 'nota': 'a edição usada na conferência'}]),
    'epistula-tractoria': (
        'A carta está perdida; restam três fragmentos, citados por Agostinho, Celestino I e Próspero de Aquitânia. O texto de '
        'base é o latim da _Patrologia Latina_ de Migne (t. 20, Paris, 1845, col. 693-696), que reproduz os fragmentos '
        'reunidos por Dom Coustant, transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com as '
        'cartas de Agostinho (190) e de Celestino (21), nos volumes 33 e 50 da mesma coleção. ',
        [{'nome': 'Patrologia Latina, t. 20 (Paris, 1845), col. 693-696',
          'url': 'https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_20',
          'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Patrologia Latina, t. 50 (Paris, 1846), Celestino I, Carta 21, col. 533-534',
          'url': 'https://archive.org/details/patrologiaecursu50hammuoft', 'nota': 'a edição usada na conferência'}]),
    'confidimus-quidem': (
        'O texto de base é o latim da _Patrologia Latina_ (t. 13, Paris, 1845), que segue a edição de P. Coustant '
        '(_Epistolae Romanorum pontificum_, 1721): a _Confidimus quidem_ é a epístola I (col. 347-349) e a _Ea gratia_, '
        'o primeiro fragmento da epístola II (col. 350-352). Foi transcrito das imagens do volume (o site da Santa Sé '
        'não tem os textos) e conferido com Mansi (_Sacrorum conciliorum nova et amplissima collectio_, t. III, '
        'Florença, 1759). ',
        [{'nome': 'Migne, Patrologia Latina, t. 13 (Paris, 1845), col. 347-352',
          'url': 'https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_13',
          'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. III (Florença, 1759)',
          'url': 'https://archive.org/details/sacrorumconcilio0003phil',
          'nota': 'a edição usada na conferência'}]),
    'ut-nobis-gratulationem': (
        'O texto de base é o latim da edição dos irmãos Pedro e Jerônimo Ballerini (_S. Leonis Magni opera_, '
        'Veneza, 1753-1757, ep. 4), reproduzida por Migne na _Patrologia Latina_ (vol. 54, col. 610-614), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido, palavra a palavra, com '
        'a leitura independente do mesmo volume. ',
        [{'nome': 'Patrologia Latina, vol. 54 (Paris, Garnier, 1881), ep. 4, col. 610-614',
          'url': 'https://archive.org/details/patrologiaecursu0054mign', 'nota': 'o texto de base, em fac-símile'}]),
    'quanta-fraternitati': (
        'O texto de base é o latim da edição dos irmãos Pedro e Jerônimo Ballerini (_S. Leonis Magni opera_, '
        'Veneza, 1753-1757, ep. 14), reproduzida por Migne na _Patrologia Latina_ (vol. 54, col. 668-677), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido, palavra a palavra, com '
        'a leitura independente do mesmo volume. ',
        [{'nome': 'Patrologia Latina, vol. 54 (Paris, Garnier, 1881), ep. 14, col. 668-677',
          'url': 'https://archive.org/details/patrologiaecursu0054mign', 'nota': 'o texto de base, em fac-símile'}]),
    'sollicitudinis-quidem': (
        'O texto de base é o latim da edição dos irmãos Pedro e Jerônimo Ballerini (_S. Leonis Magni opera_, '
        'Veneza, 1753-1757, ep. 108), reproduzida por Migne na _Patrologia Latina_ (vol. 54, col. 1011-1014), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e comparado palavra a palavra com '
        'o texto digital do mesmo volume. ',
        [{'nome': 'Patrologia Latina, vol. 54 (Paris, Garnier, 1881), ep. 108, col. 1011-1014',
          'url': 'https://archive.org/details/patrologiaecursu0054mign', 'nota': 'o texto de base, em fac-símile'}]),
    'regressus-ad-nos': (
        'O texto de base é o latim da edição dos irmãos Pedro e Jerônimo Ballerini (_S. Leonis Magni opera_, '
        'Veneza, 1753-1757, ep. 159), reproduzida por Migne na _Patrologia Latina_ (vol. 54, col. 1135-1140), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido palavra a palavra com '
        'o texto digital do mesmo volume, cada divergência decidida na imagem. ',
        [{'nome': 'Patrologia Latina, vol. 54 (Paris, Garnier, 1881), ep. 159, col. 1135-1140',
          'url': 'https://archive.org/details/patrologiaecursu0054mign', 'nota': 'o texto de base, em fac-símile'}]),
    'magna-indignatione': (
        'O texto de base é o latim da edição dos irmãos Pedro e Jerônimo Ballerini (_S. Leonis Magni opera_, '
        'Veneza, 1753-1757, ep. 168), reproduzida por Migne na _Patrologia Latina_ (vol. 54, col. 1209-1211), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e comparado palavra a palavra com '
        'o texto digital do mesmo volume. ',
        [{'nome': 'Patrologia Latina, vol. 54 (Paris, Garnier, 1881), ep. 168, col. 1209-1211',
          'url': 'https://archive.org/details/patrologiaecursu0054mign', 'nota': 'o texto de base, em fac-símile'}]),
    'si-instituta': (
        'O texto de base é o latim da _Patrologia Latina_ de Migne (vol. 20, Paris, 1845, ep. 25 de Inocêncio I, '
        'col. 551-561), que reimprime a edição crítica de Pierre Coustant (1721), transcrito das imagens do volume '
        '(o site da Santa Sé não tem o texto). ',
        [{'nome': 'Patrologia Latina, vol. 20 (Paris, 1845), col. 551-561 (ep. 25)',
          'url': 'https://archive.org/details/patrologiaecursu20mign', 'nota': 'o texto de base, em fac-símile'}]),
    'inter-ceteras': (
        'O texto de base é o latim da _Patrologia Latina_ de Migne (vol. 20, Paris, 1845, ep. 30 de Inocêncio I, '
        'col. 589-594), que reimprime a edição crítica de Pierre Coustant (1721), transcrito das imagens do volume '
        '(o site da Santa Sé não tem o texto). ',
        [{'nome': 'Patrologia Latina, vol. 20 (Paris, 1845), col. 589-594 (ep. 30)',
          'url': 'https://archive.org/details/patrologiaecursu20mign', 'nota': 'o texto de base, em fac-símile'}]),
    'directa-ad-decessorem': (
        'O texto de base é o latim da _Patrologia Latina_ de Migne (t. 13, Paris, 1845, ep. 1 de Sirício, col. '
        '1132-1147), que reproduz o de Coustant (_Epistolae Romanorum pontificum_, 1721), transcrito das imagens do '
        'volume (o site da Santa Sé não tem o texto) e conferido com Mansi, _Sacrorum conciliorum nova et '
        'amplissima collectio_ (t. III). ',
        [{'nome': 'Patrologia Latina, t. 13 (Paris, 1845), ep. 1, col. 1132-1147',
          'url': 'https://archive.org/details/patrologiaecur13mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum collectio, t. III (Florença, 1759), col. 655 ss.',
          'url': 'https://archive.org/details/sacrorumconcilio0003phil', 'nota': 'a edição usada na conferência'}]),
    'optarem-semper': (
        'O texto de base é o latim da _Patrologia Latina_ de Migne (t. 13, Paris, 1845, ep. 7 de Sirício, col. '
        '1168-1172), que reproduz o de Coustant (_Epistolae Romanorum pontificum_, 1721), transcrito das imagens do '
        'volume (o site da Santa Sé não tem o texto) e conferido com Mansi, _Sacrorum conciliorum nova et '
        'amplissima collectio_ (t. III). ',
        [{'nome': 'Patrologia Latina, t. 13 (Paris, 1845), ep. 7, col. 1168-1172',
          'url': 'https://archive.org/details/patrologiaecur13mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum collectio, t. III (Florença, 1759), col. 663-664',
          'url': 'https://archive.org/details/sacrorumconcilio0003phil', 'nota': 'a edição usada na conferência'}]),
    'licet-per-nostros': (
        'O texto de base é o latim da edição dos irmãos Pedro e Jerônimo Ballerini (_S. Leonis Magni opera_, '
        'Veneza, 1753-1757, ep. 35), reproduzida por Migne na _Patrologia Latina_ (vol. 54, col. 803-809), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e comparado palavra a palavra com '
        'o texto digital do mesmo volume, cada divergência decidida na imagem. ',
        [{'nome': 'Patrologia Latina, vol. 54 (Paris, Garnier, 1881), ep. 35, col. 803-809',
          'url': 'https://archive.org/details/patrologiaecursu0054mign', 'nota': 'o texto de base, em fac-símile'}]),
    'quam-laudabiliter': (
        'O texto de base é o latim da edição dos irmãos Pedro e Jerônimo Ballerini (_S. Leonis Magni opera_, '
        'Veneza, 1753-1757, ep. 15), reproduzida por Migne na _Patrologia Latina_ (vol. 54, col. 678-692), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e comparado palavra a palavra com '
        'o texto digital do mesmo volume, cada divergência decidida na imagem. ',
        [{'nome': 'Patrologia Latina, vol. 54 (Paris, Garnier, 1881), ep. 15, col. 678-692',
          'url': 'https://archive.org/details/patrologiaecursu0054mign', 'nota': 'o texto de base, em fac-símile'}]),
    'promisisse-me': (
        'O texto de base é o latim da edição dos irmãos Pedro e Jerônimo Ballerini (_S. Leonis Magni opera_, '
        'Veneza, 1753-1757, ep. 165), reproduzida por Migne na _Patrologia Latina_ (vol. 54, col. 1155-1174), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e comparado palavra a palavra com '
        'o texto digital do mesmo volume, cada divergência decidida na imagem. ',
        [{'nome': 'Patrologia Latina, vol. 54 (Paris, Garnier, 1881), ep. 165, col. 1155-1174',
          'url': 'https://archive.org/details/patrologiaecursu0054mign', 'nota': 'o texto de base, em fac-símile'}]),
    'constitutum-vigilii': (
        'O texto de base é o latim da coleção de Mansi (_Sacrorum conciliorum nova et amplissima collectio_, t. IX, '
        'Florença, 1763, col. 61-106), que o dá inteiro, restituído a partir dos _Annales_ de Barônio, onde a edição '
        'de Binius o trazia truncado; foi transcrito das imagens do volume (o site da Santa Sé não tem o texto), '
        'página por página, e cotejado por script com o texto digital do mesmo exemplar. Os cinco anátemas finais '
        'foram conferidos, quanto ao sentido, com a tradução do _Magistério temático_. ',
        [{'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. IX (Florença, 1763), col. 61-106',
          'url': 'https://archive.org/details/sancrorumconcili0009joan', 'nota': 'o texto de base, em fac-símile'}]),
    'moyses-vir-dei': (
        'O texto de base é o latim de Labbe e Cossart, _Sacrosancta concilia_ (t. XIII, Paris, 1672, col. 1186-1190), '
        'que imprime a bula «integra e extensa do códice do Vaticano», transcrito das imagens do volume (o site da Santa '
        'Sé só tem a edição moderna, protegida) e conferido com a camada de texto do próprio volume; a bula não se '
        'achou em outra edição antiga. ',
        [{'nome': 'Labbe e Cossart, Sacrosancta concilia ad regiam editionem exacta, t. XIII (Paris, 1672), col. 1186-1190',
          'url': 'https://archive.org/details/gri_33125010890511', 'nota': 'o texto de base, em fac-símile'}]),
    'etsi-pastoralis': ('O texto de base é o latim do _Bullarium_ de Bento XIV (t. I, Veneza, 1754, const. LVII, p. 101-113), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto). ',
        [{'nome': 'Bullarium de Bento XIV, t. I (Veneza, 1754), const. LVII, p. 101-113',
          'url': 'https://archive.org/details/bub_gb_tcu6AnCfsqsC', 'nota': 'o texto de base, em fac-símile'}]),
    'in-terra-pax': (
        'O texto de base é o latim da _Patrologia Latina_ de Migne (vol. 143, Paris, 1853, São Leão IX, col. '
        '744-769), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com a coleção de '
        'concílios de Mansi (t. 19, Veneza, 1774, col. 635-656); a grafia foi modernizada. ',
        [{'nome': 'Patrologia Latina, vol. 143 (Paris, 1853), col. 744-769',
          'url': 'https://archive.org/details/patrologiaecursu0143mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 19 (Veneza, 1774), col. 635-656',
          'url': 'https://archive.org/details/sacrorumconcilio0019joan', 'nota': 'a edição usada na conferência'}]),
    'de-duabus-naturis': ('O texto de base é o latim da edição crítica de Andreas Thiel, _Epistolae Romanorum pontificum '
        'genuinae_ (t. I, Braunsberg, 1868, «Tractatus III», p. 530-557), transcrito das imagens do volume (o site da Santa Sé '
        'não tem o texto). ',
        [{'nome': 'A. Thiel, Epistolae Romanorum pontificum genuinae, t. I (Braunsberg, 1868), Tractatus III, p. 530-557',
          'url': 'https://archive.org/details/epistolaeromanor01cath', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'A. Thiel, Epistolae Romanorum pontificum genuinae, t. I (outro exemplar)',
          'url': 'https://archive.org/details/epistolaeromano00thiegoog', 'nota': 'segundo exemplar, usado na conferência'}]),
    'omnium-bonorum-spes': (
        'O texto de base é o latim da _Patrologia Latina_ de Migne (vol. 87, Paris, 1851, Agatão, ep. 3, col. '
        '1216-1248), que reimprime o texto da coleção de concílios de Mansi, transcrito das imagens do volume (o site '
        'da Santa Sé não tem o texto) e conferido com a própria coleção de Mansi (t. 11, Florença, 1765, col. 286-330, '
        'na ação IV de Constantinopla III); as duas edições dão ao lado o grego lido no concílio, que fica de fora, e a '
        'grafia foi modernizada. ',
        [{'nome': 'Patrologia Latina, vol. 87 (Paris, 1851), col. 1216-1248',
          'url': 'https://archive.org/details/patrologiaecursu0087mign', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Mansi, Sacrorum conciliorum nova et amplissima collectio, t. 11 (Florença, 1765; reimpressão de Paris, 1901), col. 286-330',
          'url': 'https://archive.org/details/sacrorumconcilio0000vari_m7f6', 'nota': 'a edição usada na conferência'}]),
    'nobilissima-gallorum-gens': (
        'O texto de base é o latim oficial, publicado nas _Acta Sanctae Sedis_ (ASS 16 (1883-1884), p. 241-248); o '
        'site da Santa Sé não tem esta carta em latim (só em italiano e em inglês), e o PDF das _Acta_ ali é só o '
        'texto relido por máquina. Por isso o texto foi lido e conferido palavra por palavra na imagem das páginas '
        'do fac-símile do volume, e a numeração dos parágrafos é a do inglês do site. ',
        [{'nome': 'Site da Santa Sé, texto em inglês (só a numeração dos parágrafos)',
          'url': 'https://www.vatican.va/content/leo-xiii/en/encyclicals/documents/hf_l-xiii_enc_08021884_nobilissima-gallorum-gens.html'},
         {'nome': 'Acta Sanctae Sedis, ASS 16 (1883-1884), p. 241-248',
          'url': 'https://www.vatican.va/archive/ass/documents/ASS-16-1883-84-1-576+supplemento-17-96-ocr.pdf',
          'nota': 'o texto oficial, em versão digital (o texto relido por máquina, sem a imagem das páginas)'},
         {'nome': 'Acta Sanctae Sedis, ASS 16 (1883-1884), p. 241-248',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1883-1884_16',
          'nota': 'o texto oficial, em fac-símile'}]),
    'etsi-nos': (
        'O texto de base é o latim oficial, publicado nas _Acta Sanctae Sedis_ (14, p. 337-345), lido na imagem das '
        'páginas do volume em fac-símile (o site da Santa Sé só tem a encíclica em italiano e em inglês, que são '
        'traduções). ',
        [{'nome': 'Acta Sanctae Sedis, 14 (1881-1882), p. 337-345',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1881_14',
          'nota': 'o texto oficial, em fac-símile'}]),
    'quod-anniversarius': (
        'O texto de base é o latim das _Acta Sanctae Sedis_ (vol. 20, p. 417-419), lido na imagem das páginas; o site '
        'da Santa Sé só tem a carta em italiano e em inglês. ',
        [{'nome': 'Acta Sanctae Sedis, vol. 20 (1887-1888), p. 417-419',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1887_20',
          'nota': 'o texto de base, em fac-símile'}]),
    'magni-nobis': (
        'O texto de base é o latim das _Acta Sanctae Sedis_ (vol. 21, p. 517-519), lido na imagem das páginas e '
        'conferido com as _Acta_ de Leão XIII (vol. IX); o site da Santa Sé só tem a carta em italiano e em inglês. ',
        [{'nome': 'Acta Sanctae Sedis, vol. 21 (1888-1889), p. 517-519',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1888_21',
          'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Leonis XIII Pontificis Maximi Acta, vol. IX (Roma, Typographia Vaticana)',
          'url': 'https://archive.org/details/leonisxiiipontif0009vari',
          'nota': 'a edição usada na conferência'}]),
    'non-mediocri': (
        'O texto de base é o latim oficial, publicado nas _Acta Sanctae Sedis_ (26, 1893-1894, p. 199-203), lido na '
        'imagem das páginas do fac-símile do volume; o site da Santa Sé só tem a carta em italiano e em inglês, '
        'traduzidas, e não traz o latim. O texto foi conferido palavra por palavra com o reconhecimento de texto '
        'do mesmo volume, e não há erro do impresso a corrigir. ',
        [{'nome': '_Acta Sanctae Sedis_ 26 (1893-1894), p. 199-203',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1893-1894_26',
          'nota': 'o texto oficial, em fac-símile'}]),
    'pieni-l-animo': (
        'O texto de base é o italiano oficial, publicado nas _Acta Sanctae Sedis_ (39, 1906, p. 321-330), lido na '
        'imagem das páginas do fac-símile do volume. A página do site da Santa Sé é uma adaptação, com as citações '
        'bíblicas em italiano moderno e sem as notas, e só serviu para comparar; vale o impresso, com as citações '
        'em latim e as notas das _Acta_. O texto foi conferido palavra por palavra com o reconhecimento de texto do '
        'mesmo volume, e só uma letra do impresso foi corrigida (_ansa_ por _ansia_). ',
        [{'nome': 'Site da Santa Sé, texto em italiano (adaptado; só para comparar)',
          'url': 'https://www.vatican.va/content/pius-x/it/encyclicals/documents/hf_p-x_enc_28071906_pieni-l-animo.html'},
         {'nome': '_Acta Sanctae Sedis_ 39 (1906), p. 321-330',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1906_39',
          'nota': 'o texto oficial, em fac-símile'}]),
    'cum-multa-sint': (
        'O texto de base é o latim oficial, publicado nas _Acta Sanctae Sedis_ (15, 1882, p. 241-246), lido na '
        'imagem das páginas do fac-símile do volume; o site da Santa Sé só tem a carta em italiano e em inglês, '
        'traduzidas, e não traz o latim. O texto foi conferido palavra por palavra com o reconhecimento de texto '
        'do mesmo volume. Dois erros do impresso foram corrigidos (_fandamentum_ por _fundamentum_ e _aqud_ por '
        '_apud_), e a nota da citação de São Paulo, que o impresso chama e não traz, foi completada. ',
        [{'nome': '_Acta Sanctae Sedis_ 15 (1882), p. 241-246',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1882_15',
          'nota': 'o texto oficial, em fac-símile'}]),
    'custodi-di-quella-fede': (
        'O texto de base é o italiano oficial, publicado nas _Acta Leonis XIII_ (a coleção «Allocutiones, epistolae, '
        'constitutiones, aliaque acta praecipua», vol. V, p. 124-132, Bruges, Desclée, De Brouwer, 1898), na transcrição '
        'do site da Santa Sé; a carta não está nas _Acta Sanctae Sedis_. Tudo foi conferido com o fac-símile do volume. '
        'O texto do site vem de outra edição: além de modernizar a grafia, que ficou a dele, divide os parágrafos '
        'onde o volume tem travessão e muda umas trinta palavras; seguimos o volume nos parágrafos, nos travessões e '
        'nas palavras. ',
        [{'nome': 'Site da Santa Sé, texto em italiano',
          'url': 'https://www.vatican.va/content/leo-xiii/it/encyclicals/documents/hf_l-xiii_enc_08121892_custodi-di-quella-fede.html'},
         {'nome': 'Sanctissimi Domini Nostri Leonis Papae XIII Allocutiones, epistolae, constitutiones, aliaque acta '
                  'praecipua, vol. V (1891-1894), p. 124-132',
          'url': 'https://archive.org/details/sanctissimidomi01xiiigoog', 'nota': 'o texto de base, em fac-símile'}]),
    'quod-votis': (
        'O texto de base é o latim oficial, publicado em _Leonis XIII P. M. Acta_ (vol. XXII, Typis Vaticanis, p. 104-105), lido na imagem das páginas do fac-símile do volume; o site da Santa Sé só tem a carta em inglês, traduzida, e não traz o latim. '
        'O texto foi lido na imagem das páginas do fac-símile e conferido palavra por palavra com o reconhecimento de texto do volume; o impresso não tem erro a corrigir. ',
        [{'nome': '_Leonis XIII P. M. Acta_, vol. XXII (1902), p. 104-105',
          'url': 'https://archive.org/details/leonis13pontific0013vari',
          'nota': 'o texto oficial, em fac-símile'}]),
    'quae-ad-nos': (
        'O texto de base é o latim oficial, publicado em _Leonis XIII P. M. Acta_ (vol. XXII, Typis Vaticanis, p. 239-240), lido na imagem das páginas do fac-símile do volume; o site da Santa Sé só tem a carta em inglês, traduzida, e não traz o latim. '
        'O texto foi lido na imagem das páginas do fac-símile e conferido palavra por palavra com o reconhecimento de texto do volume; o impresso não tem erro a corrigir. ',
        [{'nome': '_Leonis XIII P. M. Acta_, vol. XXII (1902), p. 239-240',
          'url': 'https://archive.org/details/leonis13pontific0013vari',
          'nota': 'o texto oficial, em fac-símile'}]),
    'quum-diuturnum': (
        'O texto de base é o latim oficial das _Acta Sanctae Sedis_ (vol. 31, 1898-1899, p. 321-322), lido na imagem das '
        'páginas do fac-símile, porque o site da Santa Sé só tem o documento em inglês; o título é o da edição dos '
        'documentos, «Quum diuturnum» (as _Acta_ imprimem «Cum diuturnum» na primeira linha). Conferido, por script e na '
        'imagem, com as _Acta Leonis XIII_ (vol. 18), de onde vem a saudação, que as _Acta Sanctae Sedis_ não imprimem. ',
        [{'nome': '_Acta Sanctae Sedis_, vol. 31 (1898-1899), p. 321-322',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1898-1899_31',
          'nota': 'o texto de base, em fac-símile'},
         {'nome': '_Leonis XIII Pontificis Maximi Acta_, vol. 18 (1898), p. 201-204',
          'url': 'https://archive.org/details/leonisxiiipontif0018unse',
          'nota': 'usado na conferência'}]),
    'dum-multa': (
        'O texto de base é o latim oficial, publicado em _Leonis XIII P. M. Acta_ (vol. XXII, Typis Vaticanis, p. 260-263), lido na imagem das páginas do fac-símile do volume; o site da Santa Sé só tem a carta em inglês, traduzida, e não traz o latim. '
        'O texto foi lido na imagem das páginas do fac-símile e conferido palavra por palavra com o reconhecimento de texto; o impresso não tem erro a corrigir. A palavra _ripristinandam_ (§ 2), italianismo do impresso, ficou como está (vale o impresso), e a nota do tradutor explica. ',
        [{'nome': '_Leonis XIII P. M. Acta_, vol. XXII (1902), p. 260-263',
          'url': 'https://archive.org/details/leonis13pontific0013vari',
          'nota': 'o texto oficial, em fac-símile'}]),
    'in-amplissimo': (
        'O texto de base é o latim oficial das _Acta Sanctae Sedis_ (vol. 34, 1901-1902, p. 623-625), lido na imagem das '
        'páginas do fac-símile, porque o site da Santa Sé só tem o documento em inglês. Conferido, por script e na '
        'imagem, com as _Acta Leonis XIII_ (vol. 22). ',
        [{'nome': '_Acta Sanctae Sedis_, vol. 34 (1901-1902), p. 623-625',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1901-1902_34',
          'nota': 'o texto de base, em fac-símile'},
         {'nome': '_Leonis XIII Pontificis Maximi Acta_, vol. 22 (1902), p. 92-95',
          'url': 'https://archive.org/details/leonis13pontific0013vari',
          'nota': 'usado na conferência'}]),
    'quam-religiosa': (
        'O texto de base é o latim das _Acta Leonis XIII_ (vol. XVIII, 1898, p. 140-144), transcrito das imagens do '
        'volume (o site da Santa Sé só tem a carta em inglês). ',
        [{'nome': 'Acta Leonis XIII, vol. XVIII (1898), p. 140-144',
          'url': 'https://archive.org/details/leonisxiiipontif0018unse', 'nota': 'o texto de base, em fac-símile'}]),
    'omnibus-compertum': (
        'O texto de base é o latim oficial das _Acta Sanctae Sedis_ (vol. 33, 1900-1901, p. 65-67), transcrito das '
        'imagens do volume (o site da Santa Sé só tem a carta em inglês). ',
        [{'nome': 'Acta Sanctae Sedis, vol. 33 (1900-1901), p. 65-67',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1900-1901_33',
          'nota': 'o texto oficial, em fac-símile'}]),
    'reputantibus': (
        'O texto de base é o latim das _Acta Sanctae Sedis_ (vol. 34, 1901-1902, p. 321-323), transcrito das imagens do '
        'volume (o site da Santa Sé só tem a carta em inglês). ',
        [{'nome': 'Acta Sanctae Sedis 34 (1901-1902), p. 321-323',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1901-1902_34',
          'nota': 'o texto de base, em fac-símile'}]),
    'urbanitatis-veteris': (
        'O texto de base é o latim das _Acta Sanctae Sedis_ (vol. 34, 1901-1902, p. 257-260), transcrito das imagens do '
        'volume (o site da Santa Sé só tem a carta em inglês). ',
        [{'nome': 'Acta Sanctae Sedis 34 (1901-1902), p. 257-260',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1901-1902_34',
          'nota': 'o texto de base, em fac-símile'}]),
    'permoti-nos': (
        'O texto de base é o latim oficial publicado nas _Acta Sanctae Sedis_ (vol. 28, 1895-1896, p. 4-7), transcrito '
        'das imagens das páginas impressas, no fac-símile do Internet Archive (o site da Santa Sé só tem a carta em '
        'inglês, e o PDF das _Acta_ que ele oferece é só a camada de texto de um reconhecimento automático, sem as '
        'páginas). ',
        [{'nome': 'Acta Sanctae Sedis, vol. 28 (1895-1896), p. 4-7',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1895-1896_28',
          'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Site da Santa Sé, texto em inglês (só para a numeração dos parágrafos)',
          'url': 'https://www.vatican.va/content/leo-xiii/en/encyclicals/documents/hf_l-xiii_enc_10071895_permoti-nos.html'}]),
    'maximae-quidem': (
        'O texto de base é o latim das _Pii IX Pontificis Maximi Acta_ (parte I, vol. 4, Roma, 1864, p. 674-680), '
        'transcrito das imagens do volume (o site da Santa Sé só tem a carta em italiano). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 4 (Roma, 1864), p. 674-680',
          'url': 'https://archive.org/details/piiixpontificis00ixgoog', 'nota': 'o texto de base, em fac-símile'}]),
    'ubi-urbaniano': (
        'O texto de base é o latim das _Pii IX Pontificis Maximi Acta_ (parte I, vol. 4, Roma, 1864, p. 657-664), '
        'transcrito das imagens do volume (o site da Santa Sé só tem a carta em italiano). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 4 (Roma, 1864), p. 657-664',
          'url': 'https://archive.org/details/piiixpontificis00ixgoog', 'nota': 'o texto de base, em fac-símile'}]),
    'incredibili': (
        'O texto de base é o latim das _Pii IX Pontificis Maximi Acta_ (parte I, vol. 4, p. 622-628), transcrito das '
        'imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 4, p. 622-628',
          'url': 'https://archive.org/details/piiixpontificis00ixgoog',
          'nota': 'o texto de base, em fac-símile'}]),
    'amantissimus': (
        'O texto de base é o latim das _Pii IX Pontificis Maximi Acta_ (parte I, vol. 4, p. 424-436), transcrito das '
        'imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 4, p. 424-436',
          'url': 'https://archive.org/details/piiixpontificis00ixgoog',
          'nota': 'o texto de base, em fac-símile'}]),
    'nullis-certe-verbis': (
    'O texto de base é o latim das _Pii IX Pontificis Maximi Acta_ (parte I, vol. 3, p. 129-136), transcrito das '
    'imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
    [{'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 3, p. 129-136',
      'url': 'https://archive.org/details/piiixpontificis00ixgoog', 'nota': 'o texto de base, em fac-símile'}]),
    'omnem-sollicitudinem': (
        'O texto de base é o latim das _Acta Sanctae Sedis_ (vol. 7, p. 629-634), lido na imagem das páginas '
        '(o site da Santa Sé só tem a carta em italiano). ',
        [{'nome': 'Acta Sanctae Sedis, vol. 7 (1872-1873), p. 629-634',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1872-1873_7',
          'nota': 'o texto de base, em fac-símile'}]),
    'vix-dum-a-nobis': (
        'O texto de base é o latim das _Acta Sanctae Sedis_ (vol. 7, p. 565-573), lido na imagem das páginas '
        '(o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Acta Sanctae Sedis, vol. 7 (1872-1873), p. 565-573',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1872-1873_7',
          'nota': 'o texto de base, em fac-símile'}]),
    'in-magnis-illis': ('O texto de base é o latim de _Pii IX Pontificis Maximi Acta_ (parte I, vol. 6, Roma, p. 287-291), transcrito '
                        'das imagens do volume (o site da Santa Sé não tem o texto, e as _Acta Sanctae Sedis_ não o trazem). ',
                        [{'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 6, p. 287-291',
                          'url': 'https://archive.org/details/piiixpontificis01_5',
                          'nota': 'o texto de base, em fac-símile'}]),
    'etsi-multa': ('O texto de base é o latim das _Acta Sanctae Sedis_ (vol. 7, 1872-1873, p. 496-512), transcrito das imagens do '
                   'volume (o site da Santa Sé só tem a encíclica em italiano). ',
                   [{'nome': 'Acta Sanctae Sedis 7 (1872-1873), p. 496-512',
                     'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1872-1873_7',
                     'nota': 'o texto de base, em fac-símile'},
                    {'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 6 (Roma)',
                     'url': 'https://archive.org/details/piiixpontificis01_5',
                     'nota': 'a edição usada na conferência'}]),
    'quae-in-patriarchatu': (
        'O texto de base é o latim oficial das _Acta Sanctae Sedis_ (vol. 10, 1877, p. 3-37, na edição estereotipada de 1908), '
        'transcrito das imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Acta Sanctae Sedis, vol. 10 (1877), p. 3-37',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1877_10',
          'nota': 'o texto de base, em fac-símile'}]),
    'exortae-in-ista': (
        'O texto de base é o latim oficial das _Acta Sanctae Sedis_ (vol. 9, 1876, p. 338-342), transcrito das imagens do '
        'volume (o site da Santa Sé não tem o documento). ',
        [{'nome': 'Acta Sanctae Sedis, vol. 9 (1876), p. 338-342',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1876_9',
          'nota': 'o texto de base, em fac-símile'}]),
    'quod-nunquam': (
        'O texto de base é o latim oficial, publicado nas _Acta Sanctae Sedis_ (ASS 8 (1874-1875), p. 251-255), '
        'transcrito das imagens das páginas do volume (o site da Santa Sé só tem a encíclica em italiano) e conferido '
        'palavra por palavra com o texto digital do mesmo volume. ',
        [{'nome': 'Acta Sanctae Sedis, ASS 8 (1874-1875), p. 251-255',
          'url': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1874-1875_8',
          'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Acta Sanctae Sedis, ASS 8 (1874-1875)',
          'url': 'https://www.vatican.va/archive/ass/documents/ASS-08-1874-75-ocr.pdf',
          'nota': 'o mesmo volume, em versão digital (o texto relido por máquina, sem a imagem das páginas)'}]),
    'qui-nuper': (
        'O texto de base é o latim dos _Pii IX Pontificis Maximi Acta_ (parte I, vol. 3, p. 82-83), transcrito das '
        'imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 3, p. 82-83',
          'url': 'https://archive.org/details/piiixpontificis00ixgoog', 'nota': 'o texto de base, em fac-símile'}]),
    'cum-sancta-mater-ecclesia': (
        'O texto de base é o latim dos _Pii IX Pontificis Maximi Acta_ (parte I, vol. 3, p. 64-66), transcrito das '
        'imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 3, p. 64-66',
          'url': 'https://archive.org/details/piiixpontificis00ixgoog', 'nota': 'o texto de base, em fac-símile'}]),
    'amantissimi-redemptoris': (
        'O texto de base é o latim dos _Pii IX Pontificis Maximi Acta_ (parte I, vol. 4, p. 17-27), transcrito das '
        'imagens do volume (o site da Santa Sé só tem a carta em italiano). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 4, p. 17-27',
          'url': 'https://archive.org/details/piiixpontificis00ixgoog', 'nota': 'o texto de base, em fac-símile'}]),
    'cum-nuper': (
        'O texto de base é o latim dos _Pii IX Pontificis Maximi Acta_ (parte I, vol. 4, p. 8-16), transcrito das '
        'imagens do volume (o site da Santa Sé só tem a carta em italiano). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 4, p. 8-16',
          'url': 'https://archive.org/details/piiixpontificis00ixgoog', 'nota': 'o texto de base, em fac-símile'}]),
    'singulari-quidem': (
        'O texto de base é o latim das _Pii IX Pontificis Maximi Acta_ (parte I, vol. II, p. 510-530), transcrito '
        'das imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, pars I, vol. II, p. 510-530',
          'url': 'https://archive.org/details/ActaPiiIXII', 'nota': 'o texto de base, em fac-símile'}]),
    'optime-noscitis-1855': (
        'O texto de base é o latim das _Pii IX Pontificis Maximi Acta_ (parte I, vol. 2, p. 485-491), transcrito das '
        'imagens do volume (o site da Santa Sé não tem esta carta). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 2, p. 485-491',
          'url': 'https://archive.org/details/ActaPiiIXII',
          'nota': 'o texto de base, em fac-símile'}]),
    'apostolicae-nostrae-caritatis': (
        'O texto de base é o latim dos _Pii IX Pontificis Maximi Acta_ (_Atti del Sommo Pontefice Pio IX_), parte I, '
        'vol. 1, p. 587-593, transcrito das imagens do volume (o site da Santa Sé não tem esta encíclica). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 1, p. 587-593',
          'url': 'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme',
          'nota': 'o texto de base, em fac-símile'}]),
    'optime-noscitis-1854': (
        'O texto de base é o latim dos _Atti del Sommo Pontefice Pio IX_ (vol. I, p. 580-586), transcrito das '
        'imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Atti del Sommo Pontefice Pio IX, vol. I, p. 580-586',
          'url': 'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme',
          'nota': 'o texto de base, em fac-símile'}]),
    'neminem-vestrum': (
        'O texto de base é o latim dos _Pii IX Pontificis Maximi Acta_ (_Atti del Sommo Pontefice Pio IX_), parte I, '
        'vol. 1, p. 561-579, transcrito das imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 1, p. 561-579',
          'url': 'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme',
          'nota': 'o texto de base, em fac-símile'}]),
    'probe-noscitis-venerabiles': (
        'O texto de base é o latim dos _Pii IX Pontificis Maximi Acta_ (parte I, vol. 1, p. 361-365), transcrito das '
        'imagens do volume (o site da Santa Sé não tem a carta). ',
        [{'nome': 'Pii IX Pontificis Maximi Acta, parte I, vol. 1, p. 361-365',
          'url': 'https://archive.org/details/1846-1878-ss-pius-ix-pontificis-maximi-acta-pars-i-vol-01-lt',
          'nota': 'o texto de base, em fac-símile'}]),
    'ex-aliis-nostris': (
        'O texto de base é o latim dos _Atti del Sommo Pontefice Pio IX_ (vol. I, p. 348-352), transcrito das '
        'imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Atti del Sommo Pontefice Pio IX, vol. I, p. 348-352',
          'url': 'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme',
          'nota': 'o texto de base, em fac-símile'}]),
    'quibus-quantisque': (
        'O texto de base é o latim das _Acta SS. D. N. Pii PP. IX ex quibus excerptus est Syllabus_ (Roma, 1865, '
        'p. 29-49), transcrito das imagens do volume; o site da Santa Sé não tem a alocução. Foi conferido, por '
        'script, com o OCR de outro exemplar da mesma edição. ',
        [{'nome': 'Acta SS. D. N. Pii PP. IX ex quibus excerptus est Syllabus (Roma, 1865), p. 29-49',
          'url': 'https://archive.org/details/actassdnpiippixe00romeuoft', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Acta SS. D. N. Pii PP. IX ex quibus excerptus est Syllabus (Roma, 1865), p. 29-49 (outro exemplar)',
          'url': 'https://archive.org/details/actassdnpiippix00piusgoog', 'nota': 'a edição usada na conferência'}]),
    'ubi-primum-1849': (
        'O texto de base é o latim dos _Atti del Sommo Pontefice Pio IX_ (vol. I, p. 162-166), transcrito das '
        'imagens do volume (o site da Santa Sé só tem a encíclica em italiano). ',
        [{'nome': 'Atti del Sommo Pontefice Pio IX, vol. I, p. 162-166',
          'url': 'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme',
          'nota': 'o texto de base, em fac-símile'}]),
    'inter-ea': (
        'O texto de base é o latim das _Acta Gregorii Papae XVI_ (vol. 3, Roma, 1901, n. CXLVIII, p. 208-209), '
        'transcrito das imagens do volume (o site da Santa Sé só tem o documento em italiano). ',
        [{'nome': 'Acta Gregorii Papae XVI, vol. 3 (Roma, 1901), n. CXLVIII, p. 208-209',
          'url': 'https://archive.org/details/actagregoriipapa0003vinc', 'nota': 'o texto de base, em fac-símile'}]),
    'quas-vestro': (
        'O texto de base é o latim das _Acta Gregorii Papae XVI_ (vol. 3, Roma, 1901, n. LXXXIV, p. 122-124), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o documento). ',
        [{'nome': 'Acta Gregorii Papae XVI, vol. 3 (Roma, 1901), n. LXXXIV, p. 122-124',
          'url': 'https://archive.org/details/actagregoriipapa0003vinc', 'nota': 'o texto de base, em fac-símile'}]),
    'augustissimam-beatissimi': (
        'O texto de base é o latim das _Acta Gregorii Papae XVI_ (vol. 3, Roma, 1902, n. LVIII, p. 95-97), '
        'transcrito das imagens do volume (o site da Santa Sé só tem a carta em italiano). ',
        [{'nome': 'Acta Gregorii Papae XVI, vol. 3 (Roma, 1902), n. LVIII, p. 95-97',
          'url': 'https://archive.org/details/actagregoriipapa0003vinc', 'nota': 'o texto de base, em fac-símile'}]),
    'probe-nostis': (
        'O texto de base é o latim das _Acta Gregorii Papae XVI_ (vol. 3, Roma, 1902, n. XLIV, p. 83-86), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o documento). ',
        [{'nome': 'Acta Gregorii Papae XVI, vol. 3 (Roma, 1902), n. XLIV, p. 83-86',
          'url': 'https://archive.org/details/actagregoriipapa0003vinc', 'nota': 'o texto de base, em fac-símile'}]),
    'quo-graviora-1833': (
        'O texto de base é o latim das _Acta Gregorii Papae XVI_ (vol. 1, Roma, 1901, n. CCLXXIII, p. 307-310), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o documento). ',
        [{'nome': 'Acta Gregorii Papae XVI, vol. 1 (Roma, 1901), n. CCLXXIII, p. 307-310',
          'url': 'https://archive.org/details/actagregoriipapa0001vinc', 'nota': 'o texto de base, em fac-símile'}]),
    'cum-primum-1832': (
        'O texto de base é o latim das _Acta Gregorii Papae XVI_ (vol. 1, Roma, 1901, n. CXL, p. 143-144), '
        'transcrito das imagens do volume (o site da Santa Sé só tem o documento em italiano). ',
        [{'nome': 'Acta Gregorii Papae XVI, vol. 1 (Roma, 1901), n. CXL, p. 143-144',
          'url': 'https://archive.org/details/actagregoriipapa0001vinc', 'nota': 'o texto de base, em fac-símile'}]),
    'le-armi-valorose': (
        'O texto de base é o italiano das _Acta Gregorii Papae XVI_ (vol. 1, Roma, 1901, n. XLII, p. 31-32), '
        'transcrito das imagens do volume; o site da Santa Sé tem o documento, mas em italiano atualizado, que serviu só '
        'de conferência. ',
        [{'nome': 'Acta Gregorii Papae XVI, vol. 1 (Roma, 1901), n. XLII, p. 31-32',
          'url': 'https://archive.org/details/actagregoriipapa0001vinc', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Site da Santa Sé, texto em italiano',
          'url': 'https://www.vatican.va/content/gregorius-xvi/it/documents/enciclica-le-armi-valorose-12-luglio-1831.html',
          'nota': 'usado na conferência (italiano modernizado)'}]),
    'quel-dio': (
        'O texto de base é o italiano oficial, publicado nas _Acta Gregorii Papae XVI_ (vol. I, Roma, Typographia '
        'Polyglotta, 1901, p. 11-13, que o dá como tirado do _Bullarium Romanum_), lido na imagem das páginas do '
        'fac-símile do volume. O site da Santa Sé só tem outra redação da carta, com a grafia modernizada e umas '
        'duzentas e cinquenta palavras trocadas; seguimos o volume. ',
        [{'nome': '_Acta Gregorii Papae XVI_, vol. I (1901), p. 11-13',
          'url': 'https://archive.org/details/actagregoriipapa0001vinc', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Site da Santa Sé, texto em italiano (outra redação)',
          'url': 'https://www.vatican.va/content/gregorius-xvi/it/documents/enciclica-quel-dio-5-aprile-1831.html'}]),
    'quo-graviora-1825': (
        'O texto de base é o latim da _Bullarii Romani Continuatio_ (t. VIII, Leão XII, Prato, Tipografia Aldina, 1854, '
        'const. CIII, p. 327-338), transcrito das imagens do volume (o site da Santa Sé não tem o texto) e comparado, por '
        'script, com o OCR do próprio volume e, nas partes de Clemente XII e de Bento XIV, com as nossas transcrições do '
        '_Bullarium_ de Luxemburgo e do _Bullarium_ de Veneza. ',
        [{'nome': '_Bullarii Romani Continuatio_, t. VIII (Prato, 1854), const. CIII, p. 327-338',
          'url': 'https://archive.org/details/bub_gb_LyRTtyaBPxoC', 'nota': 'o texto de base, em fac-símile'}]),
    'charitate-christi': (
        'O texto de base é o latim da _Bullarii Romani continuatio_ (t. VIII, Prato, Tipografia Aldina, 1854, '
        'const. CXIV, p. 351-357), lido na imagem das páginas do fac-símile do volume (o site da Santa Sé só tem '
        'tradução italiana). ',
        [{'nome': 'Bullarii Romani continuatio, t. VIII (Prato, 1854), const. CXIV, p. 351-357',
          'url': 'https://archive.org/details/bub_gb_LyRTtyaBPxoC', 'nota': 'o texto de base, em fac-símile'}]),
    'ad-plurimas': (
        'O texto de base é o latim da _Bullarii Romani continuatio_ (t. VIII, Prato, Tipografia Aldina, 1854, '
        'const. LXXIX, p. 278-280), lido na imagem das páginas do fac-símile do volume (o site da Santa Sé só tem '
        'tradução italiana). ',
        [{'nome': 'Bullarii Romani continuatio, t. VIII (Prato, 1854), const. LXXIX, p. 278-280',
          'url': 'https://archive.org/details/bub_gb_LyRTtyaBPxoC', 'nota': 'o texto de base, em fac-símile'}]),
    'quod-hoc-ineunte': (
        'O texto de base é o latim da _Bullarii Romani continuatio_ (t. VIII, Prato, 1854, const. XXXVI, p. 64-68), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto). ',
        [{'nome': 'Bullarii Romani continuatio, t. VIII (Prato, Typographia Aldina, 1854), const. XXXVI, p. 64-68',
          'url': 'https://archive.org/details/bub_gb_LyRTtyaBPxoC', 'nota': 'o texto de base, em fac-símile'}]),
    'il-trionfo': (
        'O texto de base é o italiano do impresso de época (M. Placucci, _Memorie storiche sul passaggio per la città di '
        'Forlì di Pio VII_, Forlì, 1822, p. 50-52), lido na imagem das páginas do fac-símile, com a grafia modernizada. '
        'O texto do site da Santa Sé, que não diz de que edição vem, modernizou a redação em umas doze passagens e '
        'numerou os parágrafos; seguimos o impresso nas palavras e nos parágrafos. ',
        [{'nome': 'Il trionfo (Cesena, 4 de maio de 1814), no site da Santa Sé',
          'url': 'https://www.vatican.va/content/pius-vii/it/documents/enciclica-il-trionfo-4-maggio-1814.html'},
         {'nome': 'M. Placucci, Memorie storiche sul passaggio per la città di Forlì di Pio VII (Forlì, 1822), p. 50-52',
          'url': 'https://archive.org/details/bub_gb_GT2zfL2aP9UC', 'nota': 'o texto de base, em fac-símile'}]),
    'diu-satis': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. XI, Roma, 1846, const. V de Pio VII, p. '
        '21-25), transcrito das imagens do volume (o site da Santa Sé só tem o documento em italiano) e conferido '
        'com a cópia do mesmo volume no Google Books. ',
        [{'nome': 'Bullarii Romani continuatio, t. XI (Roma, 1846), const. V de Pio VII, p. 21-25',
          'url': 'https://archive.org/details/BRC-Tomo-11', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. XI, cópia do Google Books',
          'url': 'https://archive.org/details/bub_gb_9Jd6UdDs2aoC', 'nota': 'a cópia usada na conferência'}]),
    'ad-nostras-manus': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. IX, Roma, 1845, const. CMXLIX, p. 334-335), '
        'transcrito das imagens do volume e conferido com outro exemplar da mesma edição; o site da Santa Sé só tem '
        'o documento em italiano. ',
        [{'nome': 'Bullarii Romani continuatio, t. IX (Roma, 1845), const. CMXLIX, p. 334-335',
          'url': 'https://archive.org/details/BRC-Tomo-09', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. IX (outro exemplar, digitalização do Google)',
          'url': 'https://archive.org/details/bub_gb_OUU--dWw46EC', 'nota': 'a conferência'}]),
    'ignotae-nemini': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. IX, Roma, 1845, const. CMXVIII, p. 252-253), '
        'transcrito das imagens do volume (o site da Santa Sé só tem uma tradução italiana) e conferido com o OCR de '
        'outro exemplar da mesma edição. ',
        [{'nome': 'Bullarii Romani continuatio, t. IX (Roma, 1845), const. CMXVIII, p. 252-253',
          'url': 'https://archive.org/details/bub_gb_OUU--dWw46EC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. IX (outro exemplar da mesma edição)',
          'url': 'https://archive.org/details/BRC-Tomo-09', 'nota': 'a conferência'}]),
    'ubi-lutetiam': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. IX, Roma, 1845, const. CMI, p. 222-226), '
        'transcrito das imagens do volume (o site da Santa Sé só tem uma tradução) e conferido com o OCR de outro '
        'exemplar da mesma edição. ',
        [{'nome': 'Bullarii Romani continuatio, t. IX (Roma, 1845), const. CMI, p. 222-226',
          'url': 'https://archive.org/details/bub_gb_OUU--dWw46EC', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. IX (outro exemplar da mesma edição)',
          'url': 'https://archive.org/details/BRC-Tomo-09', 'nota': 'a conferência'}]),
    'dum-nos': (
        'O texto de base é o do _Bullarii Romani continuatio_ (t. IX, Roma, Tipografia da Reverenda Câmara Apostólica, '
        '1845, const. DCCCXCIII, p. 197-200), transcrito das imagens do volume e conferido com o OCR de outra cópia do '
        'mesmo tomo; o site da Santa Sé só tem o breve em italiano. ',
        [{'nome': 'Bullarii Romani continuatio, t. IX (Roma, 1845), const. DCCCXCIII, p. 197-200',
          'url': 'https://archive.org/details/BRC-Tomo-09', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. IX (outra cópia digitalizada)',
          'url': 'https://archive.org/details/bub_gb_OUU--dWw46EC', 'nota': 'usada na conferência'}]),
    'in-gravissimis': (
        'O texto de base é o do _Bullarii Romani continuatio_ (t. IX, Roma, Tipografia da Reverenda Câmara Apostólica, '
        '1845, const. DCCCLXXXIII, p. 168-171), transcrito das imagens do volume e conferido com o OCR de outra cópia '
        'do mesmo tomo; o site da Santa Sé só tem o breve em italiano. ',
        [{'nome': 'Bullarii Romani continuatio, t. IX (Roma, 1845), const. DCCCLXXXIII, p. 168-171',
          'url': 'https://archive.org/details/BRC-Tomo-09', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. IX (outra cópia digitalizada)',
          'url': 'https://archive.org/details/bub_gb_OUU--dWw46EC', 'nota': 'usada na conferência'}]),
    'novae-hae-litterae': (
        'O texto de base é o do _Bullarii Romani continuatio_ (t. IX, Roma, Tipografia da Reverenda Câmara Apostólica, '
        '1845, const. DCCCLXXXIV, p. 171-179), que imprime a carta em italiano, sem texto latino; foi transcrito das '
        'imagens do volume e conferido com o OCR de outra cópia do mesmo tomo. O site da Santa Sé só tem uma tradução '
        'italiana moderna, de outro texto. ',
        [{'nome': 'Bullarii Romani continuatio, t. IX (Roma, 1845), const. DCCCLXXXIV, p. 171-179',
          'url': 'https://archive.org/details/BRC-Tomo-09', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. IX (outra cópia digitalizada)',
          'url': 'https://archive.org/details/bub_gb_OUU--dWw46EC', 'nota': 'usada na conferência'}]),
    'adeo-nota': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. IX, Roma, 1845, const. DCCCXXXIX, '
        'p. 19-27), transcrito das imagens do volume e conferido com a leitura de outro exemplar digitalizado da '
        'mesma edição (o site da Santa Sé só tem o documento em italiano). ',
        [{'nome': 'Bullarii Romani continuatio, t. IX (Roma, 1845), const. DCCCXXXIX, p. 19-27',
          'url': 'https://archive.org/details/BRC-Tomo-09', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. IX (Roma, 1845), outro exemplar digitalizado',
          'url': 'https://archive.org/details/bub_gb_OUU--dWw46EC', 'nota': 'a cópia usada na conferência'}]),
    'charitas': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. IX, Roma, 1845, const. DCCCXXXVIII, '
        'p. 11-19), transcrito das imagens do volume e conferido com a leitura de outro exemplar digitalizado da '
        'mesma edição (o site da Santa Sé não tem o texto). ',
        [{'nome': 'Bullarii Romani continuatio, t. IX (Roma, 1845), const. DCCCXXXVIII, p. 11-19',
          'url': 'https://archive.org/details/BRC-Tomo-09', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. IX (Roma, 1845), outro exemplar digitalizado',
          'url': 'https://archive.org/details/bub_gb_OUU--dWw46EC', 'nota': 'a cópia usada na conferência'}]),
    'inscrutabile-divinae-sapientiae': (
        'O texto de base é o do _Bullarii Romani continuatio_ (t. V, Roma, Tipografia da Reverenda Câmara Apostólica, '
        '1842, const. LXXII, p. 176-180), transcrito das imagens do volume; o site da Santa Sé não tem o texto latino, e '
        'não se achou outra edição em fac-símile para conferir. ',
        [{'nome': 'Bullarii Romani continuatio, t. V (Roma, 1842), const. LXXII, p. 176-180',
          'url': 'https://archive.org/details/BRC-Tomo-05', 'nota': 'o texto de base, em fac-símile'}]),
    'salutis-nostrae': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. IV, Roma, 1841, const. CCCVII, p. 704-707), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto). ',
        [{'nome': 'Bullarii Romani continuatio, t. IV (Roma, 1841), const. CCCVII, p. 704-707',
          'url': 'https://archive.org/details/BRC-Tomo-04', 'nota': 'o texto de base, em fac-símile'}]),
    'cum-summi-apostolatus': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. IV, Roma, 1841, const. XXI, p. 63-66), '
        'transcrito das imagens do volume (o site da Santa Sé só tem o documento em italiano). ',
        [{'nome': 'Bullarii Romani continuatio, t. IV (Roma, 1841), const. XXI, p. 63-66',
          'url': 'https://archive.org/details/BRC-Tomo-04', 'nota': 'o texto de base, em fac-símile'}]),
    'quam-graviter': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. III, Roma, 1838, const. DXLVII, p. 196-197), '
        'transcrito das imagens do volume (o site da Santa Sé só tem a tradução italiana) e conferido com outros dois '
        'exemplares da mesma edição. ',
        [{'nome': 'Bullarii Romani continuatio, t. III (Roma, 1838), const. DXLVII, p. 196-197',
          'url': 'https://archive.org/details/BRC-Tomo-03', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. III (Roma, 1838), outro exemplar (Google Livros)',
          'url': 'https://archive.org/details/bub_gb_dPI-c0zCVFYC', 'nota': 'usado na conferência'},
         {'nome': 'Bullarii Romani continuatio, t. III (Roma, 1838), terceiro exemplar (Google Livros)',
          'url': 'https://archive.org/details/bub_gb_RKqoAMrVKCsC', 'nota': 'usado na conferência'}]),
    'quanta-auxilii': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. III, Roma, 1838, const. CDLXVI, p. 69-71), '
        'transcrito das imagens do volume (o site da Santa Sé só tem a tradução italiana) e conferido com outros dois '
        'exemplares da mesma edição. ',
        [{'nome': 'Bullarii Romani continuatio, t. III (Roma, 1838), const. CDLXVI, p. 69-71',
          'url': 'https://archive.org/details/BRC-Tomo-03', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. III (Roma, 1838), outro exemplar (Google Livros)',
          'url': 'https://archive.org/details/bub_gb_dPI-c0zCVFYC', 'nota': 'usado na conferência'},
         {'nome': 'Bullarii Romani continuatio, t. III (Roma, 1838), terceiro exemplar (Google Livros)',
          'url': 'https://archive.org/details/bub_gb_RKqoAMrVKCsC', 'nota': 'usado na conferência'}]),
    'ubi-primum-accepimus': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. II, Roma, 1837, const. CCCXCV, p. 435-436), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com outro exemplar da '
        'mesma edição. ',
        [{'nome': 'Bullarii Romani continuatio, t. II (Roma, 1837), const. CCCXCV, p. 435-436',
          'url': 'https://archive.org/details/BRC-Tomo-02', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. II (Roma, 1837), outro exemplar (Google Livros)',
          'url': 'https://archive.org/details/bub_gb_U5LwdK7iBHgC', 'nota': 'o exemplar usado na conferência'}]),
    'quanto-in-dolore': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. II, Roma, 1837, const. CCLXXXIII, p. 247-248), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com outro exemplar da '
        'mesma edição. ',
        [{'nome': 'Bullarii Romani continuatio, t. II (Roma, 1837), const. CCLXXXIII, p. 247-248',
          'url': 'https://archive.org/details/BRC-Tomo-02', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. II (Roma, 1837), outro exemplar (Google Livros)',
          'url': 'https://archive.org/details/bub_gb_U5LwdK7iBHgC', 'nota': 'o exemplar usado na conferência'}]),
    'in-dominico-agro': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. II, Roma, 1837, const. CCXXIX, p. 134-136), '
        'transcrito das imagens do volume (o site da Santa Sé só tem a tradução italiana) e conferido com outras duas '
        'cópias digitalizadas do mesmo tomo. ',
        [{'nome': '_Bullarii Romani continuatio_, t. II (Roma, 1837), const. CCXXIX, p. 134-136',
          'url': 'https://archive.org/details/BRC-Tomo-02', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'a mesma edição, outra digitalização (Google Livros)',
          'url': 'https://archive.org/details/bub_gb_KanHga_YddgC', 'nota': 'usada na conferência'}]),
    'inscrutabili-divinae-sapientiae': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. IV, Roma, Tipografia da Reverenda Câmara '
        'Apostólica, 1840, const. XX, p. 61-63), transcrito das imagens do volume e conferido, palavra por palavra, '
        'com outra digitalização do mesmo tomo (o site da Santa Sé não tem o texto). ',
        [{'nome': 'Bullarii Romani continuatio, t. IV (Roma, 1840), const. XX, p. 61-63',
          'url': 'https://archive.org/details/BRC-Tomo-04', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. IV (Roma, 1840), outra digitalização do mesmo tomo',
          'url': 'https://archive.org/details/bub_gb_aYX8PF3YcNEC', 'nota': 'usada na conferência'}]),
    'decet-quam-maxime': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. IV, Roma, 1841, const. XIV, p. 40-53), '
        'transcrito das imagens do volume e conferido com a segunda cópia do t. IV (Google Books), sobretudo nas letras borradas (o site da Santa Sé só tem a tradução italiana). ',
        [{'nome': 'Bullarii Romani continuatio, t. IV (Roma, 1841), const. XIV, p. 40-53',
          'url': 'https://archive.org/details/BRC-Tomo-04', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. IV (Roma, 1841), segunda cópia digitalizada',
          'url': 'https://archive.org/details/bub_gb_aYX8PF3YcNEC', 'nota': 'conferência das leituras duvidosas'}]),
    'accedamus-cum-fiducia': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (ed. A. Barberi, t. III, Roma, 1838, const. '
        'DCLXXI, p. 519-520), transcrito das imagens do volume e conferido com outra digitalização do mesmo tomo '
        '(o site da Santa Sé não tem o texto). ',
        [{'nome': 'Bullarii Romani continuatio, t. III (Roma, 1838), const. DCLXXI, p. 519-520',
          'url': 'https://archive.org/details/BRC-Tomo-03', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. III (Roma, 1838), outra digitalização do mesmo tomo',
          'url': 'https://archive.org/details/bub_gb_dPI-c0zCVFYC', 'nota': 'usada na conferência'}]),
    'summa-quae': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. III, Roma, Tipografia da Reverenda Câmara '
        'Apostólica, 1838, const. DCLII, p. 480-481), transcrito das imagens do volume e conferido com outra '
        'digitalização do mesmo tomo (o site da Santa Sé não tem o texto). ',
        [{'nome': 'Bullarii Romani continuatio, t. III (Roma, 1838), const. DCLII, p. 480-481',
          'url': 'https://archive.org/details/BRC-Tomo-03', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. III (Roma, 1838), outra digitalização do mesmo tomo',
          'url': 'https://archive.org/details/bub_gb_RKqoAMrVKCsC', 'nota': 'usada na conferência'}]),
    'christianae-reipublicae': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (ed. A. Barberi, t. III, Roma, 1838, const. '
        'DLXVI, p. 225-227), transcrito das imagens do volume e conferido com outra digitalização do mesmo tomo '
        '(o site da Santa Sé só tem a tradução italiana). ',
        [{'nome': 'Bullarii Romani continuatio, t. III (Roma, 1838), const. DLXVI, p. 225-227',
          'url': 'https://archive.org/details/BRC-Tomo-03', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. III (Roma, 1838), outra digitalização do mesmo tomo',
          'url': 'https://archive.org/details/bub_gb_dPI-c0zCVFYC', 'nota': 'usada na conferência'}]),
    'appetente-sacro': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. I, Roma, 1835, const. CIV, p. 270-271), '
        'transcrito das imagens do volume (o site da Santa Sé só tem o documento em italiano) e conferido com outro '
        'exemplar da mesma edição e com a reimpressão de Prato (1842). ',
        [{'nome': 'Bullarii Romani continuatio, t. I (Roma, 1835), const. CIV, p. 270-271',
          'url': 'https://archive.org/details/BRC-Tomo-01', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. I (Roma, 1835), outro exemplar',
          'url': 'https://archive.org/details/bub_gb_M0VlEOn-Tm0C', 'nota': 'a mesma edição, usada na conferência'},
         {'nome': 'Bullarii Romani continuatio (Prato, 1842), const. CIV',
          'url': 'https://archive.org/details/bub_gb_0xVeZ4f7evUC', 'nota': 'a reimpressão usada na conferência'}]),
    'cum-primum-1759': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. I, Roma, 1835, const. LXXXVII, p. 227-231), '
        'transcrito das imagens do volume (o site da Santa Sé só tem o documento em italiano) e conferido com outro '
        'exemplar da mesma edição e com a reimpressão de Prato (1842). ',
        [{'nome': 'Bullarii Romani continuatio, t. I (Roma, 1835), const. LXXXVII, p. 227-231',
          'url': 'https://archive.org/details/BRC-Tomo-01', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. I (Roma, 1835), outro exemplar',
          'url': 'https://archive.org/details/bub_gb_M0VlEOn-Tm0C', 'nota': 'a mesma edição, usada na conferência'},
         {'nome': 'Bullarii Romani continuatio (Prato, 1842), const. LXXXVII',
          'url': 'https://archive.org/details/bub_gb_0xVeZ4f7evUC', 'nota': 'a reimpressão usada na conferência'}]),
    'pastoralis-officii-1759': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. I, Roma, 1835, const. XLVI, p. 105-107), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com outro exemplar da '
        'mesma edição. ',
        [{'nome': 'Bullarii Romani continuatio, t. I (Roma, 1835), const. XLVI, p. 105-107',
          'url': 'https://archive.org/details/BRC-Tomo-01', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. I (Roma, 1835), outro exemplar',
          'url': 'https://archive.org/details/bub_gb_M0VlEOn-Tm0C', 'nota': 'conferência'}]),
    'a-quo-die': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. I, Roma, Typographia Reverendae Camerae '
        'Apostolicae, 1835, const. IX, p. 27-34), transcrito das imagens do volume (o site da Santa Sé só tem a '
        'tradução italiana). ',
        [{'nome': 'Bullarii Romani continuatio, t. I (Roma, 1835), const. IX, p. 27-34',
          'url': 'https://archive.org/details/BRC-Tomo-01', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Outro exemplar da mesma edição (Google Books)',
          'url': 'https://archive.org/details/bub_gb_M0VlEOn-Tm0C', 'nota': 'usado na conferência'}]),
    'venimus-in-altitudinem': (
        'O texto de base é o latim do _Bullarii Romani continuatio_ (t. I, Roma, 1835, const. VIII, p. 25-27), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com outro exemplar da '
        'mesma edição. ',
        [{'nome': 'Bullarii Romani continuatio, t. I (Roma, 1835), const. VIII, p. 25-27',
          'url': 'https://archive.org/details/BRC-Tomo-01', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarii Romani continuatio, t. I (Roma, 1835), outro exemplar',
          'url': 'https://archive.org/details/bub_gb_M0VlEOn-Tm0C', 'nota': 'conferência'}]),
    'quod-provinciale': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV (t. III, Prato, 1846, const. XXXVII, p. 199-201), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto), e conferido no OCR de duas outras '
        'edições (_Bullarium_, t. IV, 1762; _Magnum Bullarium Romanum_, parte XIII, 1758). ',
        [{'nome': 'Bullarium de Bento XIV, t. III (Prato, 1846), const. XXXVII, p. 199-201',
          'url': 'https://archive.org/details/benedictixivdela0003unse', 'nota': 'o texto de base, em fac-símile'}]),
    'cum-religiosi-aeque': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV (t. III, Prato, 1846, const. XXXV, p. 196-198), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto). ',
        [{'nome': 'Bullarium de Bento XIV, t. III (Prato, 1846), const. XXXV, p. 196-198',
          'url': 'https://archive.org/details/benedictixivdela0003unse', 'nota': 'o texto de base, em fac-símile'}]),
    'a-quo-primum': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV (t. III, 1753, const. XLIX, p. 390-393), transcrito '
        'das imagens do volume (o site da Santa Sé não tem o texto). ',
        [{'nome': 'Bullarium de Bento XIV, t. III (1753), const. XLIX, p. 390-393',
          'url': 'https://archive.org/details/A210106', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium de Bento XIV, t. III (Prato, 1846), p. 297-300',
          'url': 'https://archive.org/details/benedictixivdela0003unse', 'nota': 'a edição usada na conferência'}]),
    'magno-cum-animi': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV (t. III, Roma, 1753, const. XLVIII, p. 377-390), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com a reimpressão '
        'de Prato (1846). ',
        [{'nome': 'Bullarium de Bento XIV, t. III (Roma, 1753), const. XLVIII, p. 377-390',
          'url': 'https://archive.org/details/A210106', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Benedicti XIV Bullarium, t. III (Prato, 1846), const. XLVIII',
          'url': 'https://archive.org/details/benedictixivdela0003unse', 'nota': 'a reimpressão, com que se conferiu'}]),
    'elapso-proxime-anno': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV (t. III, Roma, 1753, const. XL, p. 331-335), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com a reimpressão '
        'de Prato (1846). ',
        [{'nome': 'Bullarium de Bento XIV, t. III (Roma, 1753), const. XL, p. 331-335',
          'url': 'https://archive.org/details/A210106', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Benedicti XIV Bullarium, t. III (Prato, 1846), const. XL',
          'url': 'https://archive.org/details/benedictixivdela0003unse', 'nota': 'a reimpressão, com que se conferiu'}]),
    'quam-grave': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV, ed. de Prato (Typographia Aldina, 1846; t. III, '
        'impresso como t. XVII, p. II, das _Opera omnia_), const. LXX, p. 425-429, transcrito das imagens do volume '
        '(o site da Santa Sé não tem o texto). ',
        [{'nome': 'Bullarium de Bento XIV, ed. de Prato (1846), t. III, const. LXX, p. 425-429',
          'url': 'https://archive.org/details/benedictixivdela0003unse', 'nota': 'o texto de base, em fac-símile'}]),
    'ex-omnibus-christiani': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV (t. III, Prato, 1846, const. LXII, p. 384-386), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido com o _Bullarium_ de '
        'Veneza (1758). ',
        [{'nome': 'Bullarium de Bento XIV, t. III (Prato, 1846), const. LXII, p. 384-386',
          'url': 'https://archive.org/details/benedictixivdela0003unse', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium de Bento XIV (Veneza, 1758), const. LXII, p. 294-296',
          'url': 'https://archive.org/details/bub_gb__mCAR1BMS5AC', 'nota': 'a conferência, em fac-símile'}]),
    'ex-quo-primum': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV (t. 3, Prato, 1846, const. LIV, p. 299-329), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto), e conferido, nos pontos duvidosos, com o '
        '_Bullarium_ de Bento XIV, t. IV (Veneza, 1762) e com o _Magnum Bullarium Romanum_, t. 19 (1758). ',
        [{'nome': 'Bullarium de Bento XIV, t. 3 (Prato, 1846), const. LIV, p. 299-329',
          'url': 'https://archive.org/details/benedictixivdela0003unse', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium de Bento XIV, t. IV (Veneza, 1762), const. LIV',
          'url': 'https://archive.org/details/bub_gb_yNDWiDYJBm4C', 'nota': 'segunda edição, para conferência'},
         {'nome': 'Magnum Bullarium Romanum, t. 19 (1758)',
          'url': 'https://archive.org/details/bub_gb_FaG5seJkJNsC', 'nota': 'terceira edição, para conferência'}]),
    'allatae-sunt': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV na edição de Prato (1847; t. III do _Bullarium_, t. XVII das _Opera omnia_, '
        'parte II, const. LVII, p. 249-272), transcrito das imagens do volume (o site da Santa Sé não tem o texto); '
        'conferido com o _Bullarium_ de Bento XIV, t. IV (1762). ',
        [{'nome': 'Bullarium de Bento XIV, t. III, parte II (= Opera omnia, t. XVII, parte II; Prato, 1847), const. LVII, p. 249-272',
          'url': 'https://archive.org/details/benedictixivdela0003unse', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium de Bento XIV, t. IV (1762)',
          'url': 'https://archive.org/details/bub_gb_yNDWiDYJBm4C', 'nota': 'segunda edição, para conferir o latim'}]),
    'peregrinantes': (
        'O texto de base é o latim do _Bullarium_ de Bento XIV (t. III, Prato, 1846, const. XVII, p. 108-112), '
        'transcrito das imagens do volume (o site da Santa Sé não tem o texto) e conferido, nos pontos duvidosos, com '
        'o _Bullarium_ de Veneza (t. III, 1753). ',
        [{'nome': 'Bullarium de Bento XIV, t. III (Prato, 1846), const. XVII, p. 108-112',
          'url': 'https://archive.org/details/benedictixivdela0003unse', 'nota': 'o texto de base, em fac-símile'},
         {'nome': 'Bullarium de Bento XIV, t. III (Veneza, 1753)',
          'url': 'https://archive.org/details/A210106', 'nota': 'a conferência, em fac-símile'}]),
}
NUMERACAO = {   # de onde vem a numeração dos parágrafos (a marca à margem)
    'quam-singulari': ('O decreto não numera a exposição, e o site do Vaticano não o tem em outra língua; por isso não há '
                       'marca à margem. As normas I a VIII são numeradas no próprio texto.'),
    'tra-le-sollecitudini': 'Os números dos parágrafos são os do próprio documento.',
    'sacra-tridentina-synodus': ('O decreto não numera a exposição, e o site do Vaticano não o tem em outra língua; por '
                                 'isso não há marca à margem. As normas 1 a 9 são numeradas no próprio texto. As notas '
                                 'que as _Acta_ acrescentam, marcadas «N. R.» (nota da redação), não fazem parte do '
                                 'decreto e ficaram de fora.'),
    'lamentabili': ('Os números das 65 proposições são os do próprio decreto. As notas que as _Acta_ acrescentam, '
                    'marcadas «N. R.» (nota da redação), não fazem parte do decreto e ficaram de fora.'),
    'sacrorum-antistitum': ('O documento não numera os parágrafos, e o site do Vaticano não o tem em outra língua; '
                            'por isso não há marca à margem.'),
    'studiorum-ducem': ('O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                        'numeração seguimos nos outros documentos; por isso não há marca à margem.'),
    'apostolicae-curae': ('O documento não numera os parágrafos, e o site do Vaticano não o tem em outra língua; '
                          'por isso não há marca à margem.'),
    'mit-brennender-sorge': ('Os números dos parágrafos são os do texto alemão do site da Santa Sé (as _Acta_ não '
                             'numeram; a versão inglesa junta parágrafos e vai só até 43).'),
    'in-plurimis': ('O documento não numera os parágrafos, e o site do Vaticano não o tem em outra língua; '
                    'por isso não há marca à margem.'),
    'pastor-aeternus': ('A constituição não numera os parágrafos, e o site do Vaticano não a tem em inglês; ela se '
                        'divide num proêmio e em quatro capítulos, cada um com o seu cânon, e é por eles que se cita. '
                        'Por isso não há marca à margem.'),
    'dei-filius': ('Os capítulos (I a IV) e os cânones, numerados dentro de cada um dos quatro grupos, são os do '
                   'próprio documento; por isso não há marca à margem.'),
    'quanta-cura': ('A encíclica não numera os parágrafos, e o site do Vaticano não a tem em outra língua; por isso não '
                    'há marca à margem. As 80 proposições do _Syllabus_ têm os números do próprio documento (I a '
                    'LXXX), e depois de cada uma vêm os atos de Pio IX em que o erro foi condenado.'),
    'ineffabilis-deus': ('A bula não numera os parágrafos, e o site do Vaticano não a tem em latim nem em inglês; '
                         'por isso não há marca à margem.'),
    'qui-pluribus': ('A pequena marca à margem dá a numeração dos parágrafos mais usada nas citações, a da versão '
                     'inglesa corrente (o site do Vaticano não tem a encíclica em inglês).'),
    'in-supremo-apostolatus': ('O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                               'numeração seguimos nos outros documentos; por isso não há marca à margem.'),
    'mirari-vos': ('A pequena marca à margem dá a numeração dos parágrafos mais usada nas citações, a da tradução '
                   'inglesa corrente (o site do Vaticano não tem versão inglesa deste documento).'),
    'auctorem-fidei': ('Os números das 85 proposições (I a LXXXV) são os da própria constituição; o resto do texto '
                       'não é numerado. Antes de cada proposição, em itálico, vem o lugar das atas do sínodo de onde '
                       'ela foi tirada, como a impressão o dá, e a censura vem depois de um travessão.'),
    'vix-pervenit': ('Os números à margem (1 a 11) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                     'parágrafo não tem número. Os das cinco proposições (I a V) são do próprio texto.'),
    'immensa-pastorum': ('Os números à margem (1 a 8) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                         'parágrafo não tem número.'),
    'unigenitus': ('Os números das 101 proposições são os do próprio documento (no _Bullarium_, em algarismos '
                   'romanos). O resto da constituição não tem numeração usada nas citações; por isso não há marca '
                   'à margem.'),
    'profissao-de-fe-tridentina': ('Os números à margem (1 a 4) são os dos parágrafos no _Bullarium Romanum_; o começo '
                                   'não tem número. A fórmula da profissão (o § 2), que as edições imprimem num bloco '
                                   'só, vai dividida em parágrafos, um por artigo.'),
    'trento-sessao-22': ('Os capítulos (I a IX) e os cânones (I a IX) são os do próprio documento, e é por eles que '
                         'se cita; por isso não há marca à margem.'),
    'trento-sessao-13': ('Os capítulos (I a VIII) e os cânones (I a XI) são os do Concílio, e por isso não há '
                         'marca à margem. Na edição de 1564 o número do capítulo vem depois do título; aqui vem '
                         'antes.'),
    'trento-sessao-6': ('Os capítulos (I a XVI) e os cânones (I a XXXIII) têm a numeração do próprio decreto, e é por ela '
                        'que se cita; por isso não há marca à margem.'),
    'trento-sessao-4': ('A sessão não numera os parágrafos, e por isso não há marca à margem. O decreto sobre as '
                        'Escrituras, que nas edições é um parágrafo só, vai dividido em blocos, com o índice dos '
                        'livros à parte; no fim, o anúncio da sessão seguinte, que encerra o texto.'),
    'sublimis-deus': ('A bula não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca à '
                      'margem. No pergaminho o texto corre sem divisão: os parágrafos são nossos.'),
    'exsurge-domine': ('Os números à margem (1 a 20) são os dos parágrafos no _Bullarium_ de Turim; o proêmio não '
                       'tem número. Os das 41 proposições condenadas são do próprio texto.'),
    'cantate-domino': ('Os números à margem (1 a 28) são os dos parágrafos no _Bullarium_ de Turim; o proêmio não tem '
                       'número. A declaração do abade André, que no _Bullarium_ faz parte do § 28, vai em parágrafo '
                       'próprio.'),
    'laetentur-caeli': ('Os números à margem (1 a 9) são os dos parágrafos no _Bullarium_ de Turim; o exórdio não '
                        'tem número.'),
    'benedictus-deus': ('Os números à margem (1 a 6) são os dos parágrafos no _Bullarium_ de Turim; o proêmio não '
                        'tem número.'),
    'unam-sanctam': ('A bula não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca à '
                     'margem. Nas edições o texto corre num parágrafo só: os parágrafos são nossos.'),
    'latrao-iv': ('Os números das constituições (I, II, III e XXI) e os seus títulos são os de Mansi, e é por esses '
                  'números que se citam; dentro delas não há numeração, e por isso não há marca à margem.'),
    'niceia-ii': ('As edições não numeram os parágrafos, e a definição se cita pelas colunas de Mansi; por isso não '
                  'há marca à margem. Os parágrafos longos de Mansi foram divididos em mais blocos.'),
    'orange-ii': ('Os números dos 25 capítulos (I a XXV) são os do próprio concílio, e é por eles que se cita; por '
                  'isso não há marca à margem. Os títulos dos capítulos IX a XXV (menos o XIV, o XV e o XVI) vêm dos '
                  'manuscritos, como Maassen os imprime, e o título de abertura é o de dois deles.'),
    'simbolo-quicumque': ('Os números à margem (1 a 40) são os dos versículos na edição de Ommanney, os mesmos de '
                          'Waterland e de Burn; outras edições dividem o texto de outro modo.'),
    'gelasio-famuli-vestrae-pietatis': ('Os números à margem (1 a 12) são os dos parágrafos na edição de Thiel. '
                                        'O título é o que Thiel dá à carta, que não tem data no fim.'),
    'calcedonia': ('Os cânones (I a XXVII) têm a numeração da edição, e é por ela que se citam; a definição não '
                   'é numerada, e por isso não há marca à margem. Os parágrafos da definição são nossos (Mansi '
                   'a imprime quase sem divisão). O chamado cânon 28, que Mansi dá à parte, vai numa nota '
                   'nossa, no fim do cânon 27.'),
    'tomus-ad-flavianum': 'Os números à margem (1 a 6) são os dos capítulos na edição dos Ballerini, pelos quais a '
                           'carta se cita; os títulos que os editores dão aos capítulos ficaram de fora. Os '
                           'parágrafos longos foram divididos em mais blocos.',
    'niceia-i': 'Os cânones (I a XX) têm a numeração da edição, e é por ela que se citam; o símbolo não é '
                 'numerado, e por isso não há marca à margem.',
    'simbolo-niceno-constantinopolitano': 'O Missal imprime o Credo num parágrafo só, sem numeração; por isso não há '
                                           'marca à margem, e a divisão em quatro parágrafos é nossa.',
    'simbolo-dos-apostolos': 'O Breviário imprime o Símbolo num parágrafo só e não numera os doze artigos; por isso '
                              'não há marca à margem, e a divisão em três parágrafos (o Pai, o Filho, o Espírito Santo) '
                              'é nossa.',
    'divini-cultus': 'Os números I a XI das disposições são os do próprio documento; a introdução e o fecho não são '
                      'numerados, e o site do Vaticano não tem o documento em outra língua; por isso não há marca à '
                      'margem.',
    'providentissima-mater-ecclesia': 'A constituição não numera os parágrafos, e o site do Vaticano não a tem em '
                                       'nenhuma língua; por isso não há marca à margem.',
    'divino-afflatu': 'A constituição não numera os parágrafos, e o site do Vaticano não a tem em outra língua; '
                       'por isso não há marca à margem.',
    'comissao-biblica-genesis': 'As oito dúvidas (I a VIII) são numeradas no próprio documento.',
    'constantinopla-i': 'Os cânones (I a VII) têm a numeração da edição, e é por ela que se citam; o Símbolo e a '
                         'mensagem ao imperador não são numerados, e por isso não há marca à margem.',
    'efeso': 'As seções da terceira carta (I a XI) e os doze anatematismos (1 a 12) têm os números de Mansi, e é pelos '
              'seus números que os anatematismos se citam; o resto não é numerado, e por isso não há marca à margem. Os parágrafos '
              'longos de Mansi foram divididos em mais blocos. O decreto sobre a fé é o que as coleções de cânones '
              'contam como cânon 7 de Éfeso.',
    'officiorum-ac-munerum': 'Os títulos, os capítulos e os 49 artigos dos Decretos gerais são os do próprio documento; '
                              'a introdução e o fecho não são numerados, e o site do Vaticano não tem o documento em '
                              'outra língua; por isso não há marca à margem.',
    'praestantia-scripturae': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês; por isso '
                               'não há marca à margem.',
    'testem-benevolentiae': 'A carta não numera os parágrafos, e o site do Vaticano não a tem em outra língua; '
                             'por isso não há marca à margem.',
    'praeclara-gratulationis': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês; por '
                                'isso não há marca à margem.',
    'tuas-libenter': 'A carta é um só parágrafo, e o site do Vaticano não a tem em inglês; por isso não há marca à '
                      'margem.',
    'quanto-conficiamur': 'A carta não numera os parágrafos, e o site do Vaticano só a tem em italiano; por isso '
                           'não há marca à margem. As notas, que o impresso recomeça a cada página, vão numeradas '
                           'em sequência.',
    'singulari-nos': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                      'numeração seguimos nos outros documentos; por isso não há marca à margem.',
    'providas-romanorum': 'Os números à margem (1 a 11) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                           'parágrafo não tem número. A bula _In eminenti_ de Clemente XII, que o Papa transcreve, é '
                           'toda o § 2.',
    'quod-aliquantum': 'O breve não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja numeração '
                        'seguimos nos outros documentos; por isso não há marca à margem. As 117 notas de referência '
                        'vão numeradas em sequência.',
    'trento-sessao-14': 'Os capítulos (I a IX da penitência e I a III da extrema-unção) e os cânones (I a XV da penitência e I a IV da extrema-unção) são os do próprio documento, e é por eles que '
                         'se cita; por isso não há marca à margem.',
    'trento-sessao-21': 'Os capítulos (I a IV) e os cânones (I a IV) são os do próprio documento, e é por eles que '
                         'se cita; por isso não há marca à margem.',
    'trento-sessao-23': 'Os capítulos (I a IV) e os cânones (I a VIII) são os do próprio documento, e é por eles que '
                         'se cita; por isso não há marca à margem.',
    'trento-sessao-24': 'Os cânones (I a XII) e o capítulo do decreto de reforma são os do próprio documento, e é por '
                         'eles que se cita; por isso não há marca à margem.',
    'trento-sessao-25': 'Os decretos não têm capítulos nem cânones numerados, e por isso não há marca à margem.',
    'in-eminenti': 'Os números à margem (1 a 6) são os dos parágrafos no _Bullarium_ de Clemente XII; o proêmio não tem número.',
    'cum-occasione': 'Os números das cinco proposições (I a V) são os do próprio documento; o resto do texto não é '
                      'numerado, e por isso não há marca à margem.',
    'quo-primum': 'O documento não numera os parágrafos, e o site da Santa Sé não o tem em inglês, cuja numeração '
                   'seguimos nos outros documentos; por isso não há marca à margem.',
    'regnans-in-excelsis': 'Os números à margem (1 a 6) são os dos parágrafos no próprio _Bullarium_; o exórdio não tem número.',
    'ex-quo-singulari': 'Os números à margem (1 a 30) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                         'parágrafo não tem número. A constituição _Ex illa die_ de Clemente XI, que o Papa transcreve, '
                         'está toda no § 10 e não tem numeração própria; as cartas e os breves transcritos '
                         'dentro dela e nos §§ 15 e 19 também não.',
    'profissao-de-miguel-paleologo': 'Mansi não numera os parágrafos, e os números de Denzinger variam de edição '
                                      'para edição; por isso não há marca à margem. Os parágrafos são nossos.',
    'eius-exemplo': 'A carta não tem numeração, e os números de Denzinger são os da forma de 1210; por isso não há '
                     'marca à margem. Os parágrafos são nossos.',
    'apostolici-regiminis': 'Os números à margem (1 a 5) são os dos parágrafos no _Bullarium_ de Turim; o proêmio não '
                             'tem número.',
    'fidei-catholicae': 'Os números à margem (1 a 3) são os dos parágrafos nas _Clementinae_, na edição de Friedberg; '
                         'o texto que os precede não tem número. O primeiro parágrafo, longo, foi dividido em dois '
                         'blocos.',
    'formula-de-hormisdas': 'O documento não tem numeração própria, e Thiel não o divide; os dois blocos seguem a '
                             'mudança de página de Thiel.',
    'constantinopla-ii': 'Os anátemas (I a XIV) têm a numeração de Mansi, e é por ela que se citam; os dois textos que '
                          'os cercam não são numerados, e por isso não há marca à margem.',
    'constantinopla-iii': 'As edições não numeram os parágrafos, e a definição se cita pelas colunas de Mansi; por isso '
                           'não há marca à margem. Os parágrafos longos de Mansi foram divididos em mais blocos.',
    'exultate-deo': 'Os números à margem (1 a 20) são os dos parágrafos no _Bullarium_ de Turim; o proêmio não tem '
                     'número. As definições de Calcedônia e de Constantinopla III, que no _Bullarium_ correm em um '
                     'parágrafo cada, foram divididas nos pontos em que as próprias definições se dividem.',
    'cum-praeexcelsa': 'A constituição não numera os parágrafos, e o site do Vaticano não a tem; por isso não há '
                        'marca à margem. Nas edições o texto corre num parágrafo só: os dois parágrafos e a data em '
                        'bloco próprio são nossos.',
    'clemente-romano-aos-corintios': 'Os números à margem (1 a 65) são os dos capítulos tradicionais da carta, pelos '
                                      'quais ela se cita; a saudação não é numerada. Os números de seção dentro de '
                                      'cada capítulo ficaram de fora.',
    'erros-de-abelardo': 'Os documentos não têm numeração de parágrafos, e por isso não há marca à margem; os '
                          '19 capítulos de erros trazem o número no próprio texto (os nn. 721 a 739 do '
                          'Denzinger-Hünermann). Os blocos são nossos.',
    'ad-abolendam': 'A decretal não tem numeração de parágrafos, e por isso não há marca à margem. Os parágrafos são '
                     'os de Mansi.',
    'ad-nostrum-qui': 'O texto não tem numeração de parágrafos nem de proposições além dos ordinais do próprio '
                      'documento («primeiro», «segundo»…), e por isso não há números à margem. O período longo foi '
                      'dividido em blocos: o proêmio, as oito proposições, a sentença e o mandato aos ordinários e '
                      'inquisidores.',
    'in-agro-dominico': 'O texto não tem numeração de parágrafos; as proposições levam os ordinais do próprio '
                        'documento («artigo primeiro», «artigo segundo»…), em duas listas: os vinte e seis artigos '
                        'tirados da confissão de Eckhart e os dois que lhe foram objetados depois. Por isso não há '
                        'números à margem. O mesmo vale para a numeração do Denzinger-Hünermann (950-980), que não '
                        'está no documento.',
    'cartago-418': 'Os números (CVIII a CXVI) e os títulos dos cânones são os de Mansi, tirados do _Codex_ africano; '
                    'os cânones doutrinais, CIX a CXVI, são os que se citam como cânones 1 a 8 (DH 222-230), e por '
                    'isso não há marca à margem.',
    'indiculus': 'As dez sentenças (I a X) têm os números do próprio texto, e é por eles que se citam; por isso não '
                  'há marca à margem.',
    'latrao-649': 'Os cânones (I a XX) têm a numeração do próprio sínodo, e é por ela que se citam; a declaração '
                   'que os precede, a exortação final e a subscrição não são numeradas, e por isso não há marca à '
                   'margem.',
    'pelagio-humani-generis': 'A carta não tem numeração, e por isso não há marca à margem. A edição imprime a '
                               'profissão de fé num só trecho; a divisão em parágrafos é nossa.',
    'tomus-damasi': 'Os números dos anatematismos (I a XXIV) são os da edição, e é por eles que se cita; por isso '
                     'não há marca à margem. O último anatematismo e o fecho foram divididos em mais blocos.',
    'toledo-xi': 'A profissão de fé não tem numeração própria, e por isso não há marca à margem. Os parágrafos '
                  'longos da edição foram divididos em mais blocos, nos pontos em que o assunto muda.',
    'toledo-i': 'Os dezoito anátemas (I a XVIII) têm a numeração de Mansi, e é por ela que se citam; a rubrica e a '
                'profissão de fé não são numeradas, e por isso não há marca à margem.',
    'constantinopla-543': 'Os nove anatematismos (I a IX) têm a numeração que Mansi põe na coluna latina, e é por ela '
                          'que se citam; a frase de abertura e o anátema final contra Orígenes não são numerados, e '
                          'por isso não há marca à margem.',
    'quiercy-853': 'Os quatro capítulos são numerados no próprio texto, e é por esses números que se citam; '
                             'por isso não há marca à margem. Os títulos de cada capítulo são os da edição de Sirmond.',
    'valence-855': 'Os seis cânones são numerados no próprio texto, e é por esses números que se citam; por '
                             'isso não há marca à margem. Os títulos de cada cânone são os da edição de Sirmond.',
    'constantinopla-iv': 'Os cânones (I a XXVII) têm a numeração de Mansi, que é a da versão de Anastácio e a que se cita; cada um traz, antes do texto, o sumário em itálico que Mansi imprime, dado como parágrafo à parte. Depois do cânon XXVII vem o «Terminus», a definição de fé, em parágrafos sem número. Por isso não há marca à margem.',
    'eximiam-tuam': 'A carta não numera os parágrafos, e o site do Vaticano não a tem em inglês; por isso não há '
                     'marca à margem. As duas notas são as do próprio documento.',
    'gravissimas-inter': 'A carta não numera os parágrafos, e o site do Vaticano não a tem em inglês; por isso não há '
                          'marca à margem. As seis notas são as do próprio documento.',
    'post-obitum': 'As proposições levam o número romano (I a XL) do próprio decreto; a versão inglesa do site do '
                    'Vaticano, cuja numeração seguimos nos outros documentos, não existe para este, e por isso não há '
                    'marca à margem.',
    'lux-veritatis': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja numeração '
                      'seguimos nos outros documentos; por isso não há marca à margem. As três partes, em romano, são do '
                      'próprio texto.',
    'arles-473': 'A carta não tem numeração própria, e por isso não há marca à margem; cada erro condenado '
                  'abre um parágrafo, como nas linhas da edição.',
    'friuli-796': 'O texto não tem numeração própria, e por isso não há marca à margem; os parágrafos são os da '
                   'edição.',
    'toledo-xvi': 'As edições não numeram os parágrafos, e a profissão se cita pelas colunas de Mansi; por isso não há '
                  'marca à margem. Os dois parágrafos longos de Mansi foram divididos em 21 blocos, nos pontos em que o '
                  'assunto muda.',
    'singulari-quadam': 'A alocução não numera os parágrafos, e o site da Santa Sé não a tem; por isso não há marca à '
                        'margem. Os parágrafos são os da edição de 1865. As duas chamadas de nota e a nota de rodapé '
                        'dessa edição, que remete ao _Syllabus_, não são da alocução e ficaram de fora.',
    'nostis-et-nobiscum': 'A pequena marca à margem dá a numeração dos parágrafos mais usada nas citações, a da '
                          'tradução inglesa corrente (a de papalencyclicals.net; o site do Vaticano não a tem em '
                          'inglês); a bênção final e a data não levam marca. As notas, que as _Acta_ numeram de novo '
                          'em cada página, vão numeradas em sequência.',
    'commissum-divinitus': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                           'numeração seguimos nos outros documentos; por isso não há marca à margem.',
    'notre-charge-apostolique': 'A carta não numera os parágrafos, e o site do Vaticano não a tem em nenhuma língua; '
                                 'por isso não há marca à margem.',
    'ad-salutem': 'A carta não numera os parágrafos, e o site do Vaticano não tem o texto em inglês; por isso não '
                  'há marca à margem. As notas estão logo depois do parágrafo que as chama (no impresso ficam ao pé '
                  'de cada página).',
    'consulenti-tibi': 'Os números à margem (1 a 13) são os dos parágrafos na edição de Coustant e de Migne; os '
                       '«capítulos» (I a VII) e os sumários dessas edições, que vêm de Dionísio, o Exíguo, ficaram de fora.',
    'braga-i': 'Os anatematismos levam o número romano (I a XVII) da edição de Migne, e por isso não há marca à margem. '
               'O Denzinger só dá os anatematismos 1 a 14 e 17, deixando fora o 15 e o 16, que tratam de disciplina; '
               'aqui entram os dezessete.',
    'zacarias-745': 'As atas não têm numeração de parágrafos, e por isso não há marca à margem; os blocos '
                             'seguem as falas e os parágrafos de Mansi.',
    'reims-1148': 'O símbolo não tem numeração de parágrafos, e por isso não há marca à margem; os parágrafos '
                           'são os de Mansi (os nn. 745 a 747 do Denzinger-Hünermann).',
    'ne-super-his': 'O texto não tem numeração de parágrafos, e por isso não há marca à margem; os nn. 35 a 37 '
                             'de Raynaldi são do editor, e os parágrafos são os da edição (a declaração do papa é o n. '
                             '990-991 do Denzinger-Hünermann).',
    'autrecourt': 'O documento não é numerado, e por isso não há marca à margem.',
    'proposicoes-laxistas-1679': 'Os números das proposições (I a LXV) são os do próprio decreto; o resto do texto '
                                 'não é numerado, e por isso não há marca à margem.',
    'caelestis-pastor': 'Os números das 68 proposições (I a LXVIII) são os do próprio documento; o resto do texto não é '
                        'numerado, e por isso não há marca à margem.',
    'proposicoes-jansenistas-1690': 'Os números das trinta e uma proposições (I a XXXI) são os do próprio '
                                             'documento; o resto do texto não é numerado, e por isso não há marca à margem.',
    'cum-alias': 'Os números das 23 proposições (I a XXIII) são os do próprio breve; o resto do texto não é numerado, '
                 'e por isso não há marca à margem.',
    'toledo-iv-633': 'A profissão de fé não tem numeração própria, e por isso não há marca à margem. A frase longa da '
                     'profissão foi dividida em mais blocos, nos pontos em que o assunto muda.',
    'toledo-vi-638': 'A profissão de fé não tem numeração própria, e por isso não há marca à margem. Os parágrafos '
                     'longos da edição foram divididos em mais blocos, nos pontos em que o assunto muda.',
    'dionisio-262': 'O fragmento não tem numeração própria, e por isso não há marca à margem. Os parágrafos são nossos.',
    'comissao-biblica-1905': 'As duas respostas não têm numeração própria, e por isso não há marca à margem.',
    'constanca-wyclif-hus': 'Os números dos artigos (1 a 45 de Wyclif, 1 a 30 de Hus) são os do próprio texto; os '
                             'parágrafos não são numerados. Os títulos de seção são as rubricas de Mansi.',
    'inter-cunctas': 'Os números à margem (1 a 18) são os dos parágrafos no _Bullarium_ de Turim; o proêmio não tem '
                      'número. Os 37 interrogatórios têm a numeração do próprio texto. A marca do § 13 fica no lugar '
                      'do rol dos artigos de Hus, que não entra.',
    'bautain-1840': 'As seis teses são numeradas no próprio documento; o resto do texto não é numerado, e por isso '
    'não há marca à margem.',
    'bonnetty-1855': 'As quatro teses são numeradas no próprio documento; o resto do texto não é numerado, e por '
    'isso não há marca à margem.',
    'ontologismo-1861': 'As sete proposições (I a VII) são numeradas no próprio decreto.',
    'ciencia-alma-cristo-1918': 'As três proposições (I a III) são numeradas no próprio decreto.',
    'berengario': 'Os juramentos não têm numeração de parágrafos, e por isso não há marca à margem.',
    'congratulamur-vehementer': 'A carta não numera os parágrafos, e por isso não há marca à margem. Os parágrafos são os de Migne.',
    'maiores-ecclesiae': 'A carta não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca à '
                          'margem. Nas edições o texto corre num bloco só: os parágrafos são nossos.',
    'cum-marthae': 'Os números à margem (1 e 2) são os dos parágrafos (§) que Friedberg dá à carta, sobre a água no '
                    'cálice e sobre a oração de São Leão; o começo, sobre o «mistério da fé», não tem número. Os '
                    'outros parágrafos são nossos (as edições imprimem a carta num bloco só).',
    'unigenitus-1343': 'A bula não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca à '
                        'margem. Nas edições o texto corre num parágrafo só: os parágrafos são nossos.',
    'execrabilis': 'A bula numera os seus três parágrafos na edição de Cherubini, e a pequena marca à margem '
                    'dá essa numeração.',
    'ex-omnibus-afflictionibus': 'Os números (1 a 79) são os das proposições na numeração usual (a do Denzinger e do DH); '
        'a edição de 1696 numera de outro modo (I a LXXVI), e por isso não há marca à margem.',
    'ad-sanctam-beati-petri': 'O documento não numera os parágrafos, e o site da Santa Sé não o tem; por isso não há '
                              'marca à margem.',
    'regiminis-apostolici': 'O documento não numera os parágrafos, e o site da Santa Sé não o tem; por isso não há '
                            'marca à margem.',
    'proposicoes-laxistas-1665': 'As proposições trazem o seu número no próprio texto (1 a 45; nos nn. 2021 a 2065 do '
                                          'Denzinger-Hünermann); por isso não há marca à margem. Os blocos são nossos.',
    'comissao-biblica-1906': 'As quatro dúvidas (I a IV) são numeradas no próprio documento.',
    'comissao-biblica-1907': 'As três dúvidas (I a III) são numeradas no próprio documento.',
    'comissao-biblica-1908': 'As cinco dúvidas (I a V) são numeradas no próprio documento; não há marca à margem.',
    'comissao-biblica-1911': 'As sete dúvidas (I a VII) são numeradas no próprio documento; não há marca à margem.',
    'comissao-biblica-1912': 'As dúvidas têm numeração própria (I a IX e I a II), e por isso não há marca à margem.',
    'espiritismo-1917': 'O decreto é curto e não tem numeração.',
    'teosofismo-1919': 'O decreto é curto e não tem numeração.',
    'inter-praecipuas': 'O documento não numera os parágrafos, e o site do Vaticano não o tem, de modo que não há '
                        'numeração de referência; por isso não há marca à margem.',
    'iam-vos-omnes': 'A carta não numera os parágrafos, e o site do Vaticano não a tem em latim nem em inglês; por '
                      'isso não há marca à margem.',
    'arcano-divinae-providentiae': 'A carta não numera os parágrafos, e o site do Vaticano não a tem em latim nem em '
                                    'inglês; por isso não há marca à margem. As cinco notas, que nas _Acta_ '
                                    'recomeçam em cada página, seguem aqui em sequência.',
    'nuper-ad-nos': 'Os números à margem (1 a 7) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                     'parágrafo não tem número. A profissão de fé (§ 5) e o juramento (§ 6) não têm numeração própria.',
    'comma-joanino-1897': 'A resposta é curta e não tem numeração, e por isso não há marca à margem.',
    'flaviano-448': 'O trecho é curto e não tem numeração em Mansi (a numeração de Schwartz, § 474-490, não é a '
                     'dele), e por isso não há marca à margem.',
    'sollicitudo-omnium-ecclesiarum': 'Os números à margem (1 a 10) são os dos parágrafos no _Bullarium_ de Turim; o proêmio não tem número.',
    'vineam-domini': 'Os números à margem (1 a 10) são os dos parágrafos no _Bullarium_ de Turim; o proêmio não tem número. '
                     'As constituições de Alexandre VII que o § 1 cita aparecem, como no _Bullarium_, só pela intitulação, '
                     'pelo começo e pela data.',
    'ubi-primum-1824': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                        'numeração seguimos nos outros documentos; por isso não há marca à margem.',
    'traditi-humilitati': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                           'numeração seguimos nos outros documentos; por isso não há marca à margem.',
    'super-soliditate': 'Os números dos 26 parágrafos (§. 1 a §. 26) são os do próprio breve; o resto do texto não é '
                        'numerado. As notas à margem do editor do _Bullarium_ ficaram de fora.',
    'trento-sessao-5': ('Os números à margem (1 a 5) são os dos cânones na edição de Leipzig, pelos quais se citam; '
                        'na de 1564 os cânones não têm número. O proêmio e a declaração final sobre a Virgem Maria '
                        'não têm número. O cânon 5, que nas edições é um parágrafo só, vai dividido em três.'),
    'trento-sessao-7': ('Os cânones (I a XIII sobre os sacramentos em geral, I a XIV sobre o batismo e I a III sobre a '
                        'confirmação) têm a numeração do próprio decreto, e é por ela que se cita; por isso não há '
                        'marca à margem.'),
    'cum-dudum': 'Os números dos 117 artigos (I a CXVII) são os do próprio libelo; o proêmio não é numerado, e por '
                 'isso não há marca à margem (os nn. 48 a 69 de Raynaldi são do historiador).',
    'agatao-680': 'A carta não tem numeração, e as edições a citam pelas colunas; por isso não há marca à margem. '
                  'Os parágrafos longos das edições foram divididos em mais blocos, nos pontos em que o assunto muda; '
                  'os títulos dos testemunhos dos Padres são os do original.',
    'fideli-ac-devota': 'A constituição não tem numeração, e é um só parágrafo, dividido aqui em três blocos; por '
                        'isso não há marca à margem.',
    'super-quibusdam': 'A carta não numera os parágrafos, e o site da Santa Sé não a tem. A pequena marca à margem '
                       '(2 a 17) dá os números dos _Annales_ de Raynaldi, ano 1351, que é como a carta se cita (o n. 1 '
                       'é a introdução do historiador); dentro de cada número, os parágrafos são os da edição.',
    'grave-nimis': 'A constituição não numera os parágrafos, e o site do Vaticano não a tem; por isso não há '
                   'marca à margem. No _Corpus_ o texto corre num parágrafo só: a divisão em parágrafos e a data em '
                   'bloco próprio são nossas.',
    'cum-postquam': 'A decretal não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca à '
                    'margem. Os parágrafos são os da edição de Jena, com a data em bloco próprio.',
    'summo-iugiter': 'A carta não numera os parágrafos, e o site do Vaticano não a tem em latim nem em inglês; por '
                     'isso não há marca à margem.',
    'doctoris-angelici': ('O documento não numera os parágrafos, e o site do Vaticano não o tem em nenhuma língua; por '
                          'isso não há marca à margem.'),
    'teses-tomistas-1914': 'Os números das vinte e quatro teses (I a XXIV) são os do próprio decreto; o resto do texto não é '
                           'numerado, e por isso não há marca à margem.',
    'rerum-orientalium': 'O documento não numera os parágrafos nem tem títulos de seção, e o site do Vaticano não o tem '
                          'em inglês, cuja numeração seguimos nos outros documentos; por isso não há marca à margem.',
    'gravissimo-officii': ('A pequena marca à margem dá a numeração dos parágrafos mais usada nas citações, a da versão '
                           'inglesa do site do Vaticano. As três notas que as _Acta_ acrescentam (o telegrama dos bispos '
                           'franceses, os artigos da lei e uma explicação da redação) não fazem parte da encíclica e '
                           'ficaram de fora.'),
    'haerent-animo': ('O documento não numera os parágrafos, e o site do Vaticano só o tem em latim e em italiano; '
                      'por isso não há marca à margem.'),
    'sacra-propediem': ('A pequena marca à margem dá a numeração dos parágrafos da versão inglesa do site do Vaticano, a '
                        'mais usada nas citações. Lá o primeiro parágrafo não leva número, o segundo leva o 1 e o 2 '
                        'falta; aqui eles são o 1 e o 2, e dali em diante vale a numeração inglesa.'),
    'ecclesiam-dei': ('O documento não numera os parágrafos nem tem títulos de seção, e o site do Vaticano não o tem '
                      'em inglês, cuja numeração seguimos nos outros documentos; por isso não há marca à margem.'),
    'rite-expiatis': ('O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                      'numeração seguimos nos outros documentos; por isso não há marca à margem.'),
    'nova-impendet': ('O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja numeração '
                      'seguimos nos outros documentos; por isso não há marca à margem.'),
    'dum-acerbissimas': 'O documento não numera os parágrafos, e o site do Vaticano não o tem; por isso não há marca '
                         'à margem.',
    'inter-sodalicia': 'O documento não numera os parágrafos, e o site do Vaticano não o tem; por isso não há marca '
                        'à margem. Os versos das duas orações finais vão como nas _Acta_, uma linha por verso.',
    'cum-quorumdam': 'A constituição numera os seus cinco parágrafos (§ 1 a 5) na edição de Turim, e a pequena marca à '
                     'margem dá essa numeração; o proêmio e o fecho não têm número.',
    'cum-sicut-accepimus': 'A carta não numera as nove teses; a numeração do Denzinger-Hünermann (1361-1369) não foi posta no '
                           'texto, e por isso não há marca à margem.',
    'licet-ea-quae': 'A bula não numera os parágrafos, e o site do Vaticano não a tem; os «§ 1» a «§ 9» do '
                      '_Bullarium_ são dos editores, e por isso não há marca à margem. Os parágrafos são os do '
                      '_Bullarium_.',
    'formula-de-auxiliis': 'A fórmula não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca à margem.',
    'pastorale-officium': 'O breve não numera os parágrafos, e o site do Vaticano não o tem; por isso não há marca à '
                           'margem.',
    'regimini-universalis': 'A constituição não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca à margem. Os parágrafos são os da edição de Friedberg.',
    'cum-ad-aures': 'O decreto não é numerado, e o site do Vaticano não o tem em outra língua; por isso não há marca à margem.',
    'inter-multiplices-1690': 'Os números à margem (1 a 5) são os dos parágrafos no _Bullarium_; o proêmio, que '
                               'abre a constituição, não tem número.',
    'detestabilem': 'Os números à margem (1 a 12) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                     'parágrafo não tem número. Os das cinco proposições (I a V) são do próprio texto.',
    'deessemus-nobis': 'O documento não é numerado, e o site do Vaticano não o tem em outra língua; por isso não há marca à margem.',
    'etsi-fraternitatis': 'Roskovány não numera os parágrafos; os números à margem (1 a 7) são os da edição de '
                           'Gasparri.',
    'singulari-nobis': 'Os números à margem (1 a 20) são os dos parágrafos no próprio breve («§. 1.» a «§. 20.»); o '
                       'primeiro parágrafo não tem número. O «§ 4» que aparece dentro do § 19 é uma remissão a outro '
                       'texto, e não um parágrafo do breve.',
    'acerbissimum-vobiscum': 'A alocução não numera os parágrafos, e o site da Santa Sé não a tem; por isso não há '
                             'marca à margem. Os parágrafos são os da edição de 1865. A nota de rodapé dessa edição, '
                             'que remete às proposições do _Syllabus_, não é da alocução e ficou de fora.',
    'mirabilis-illa-constantia': 'O documento não numera os parágrafos, e o site do Vaticano não o tem; por isso não '
                                  'há marca à margem.',
    'ab-aegyptiis': 'A carta não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca à '
                     'margem. Na edição o texto corre num parágrafo só: os parágrafos são nossos.',
    'transiturus': 'A bula não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca à '
                    'margem. O _Bullarium_ numera quatro «§» que são dos editores, e o texto corre sem a divisão em '
                    'que o apresentamos: os parágrafos são nossos.',
    'sub-catholicae-professione': 'Os números à margem (1 a 21) são os dos parágrafos que o _Bullarium_ de Turim '
                                   'numera; o preâmbulo e os três parágrafos do fecho não têm número. Outras '
                                   'edições, e o Denzinger, dividem o texto de outro modo.',
    'gloriosam-ecclesiam': 'Os números à margem (1 a 32) são os dos parágrafos no _Bullarium_ de Turim; o proêmio '
                            'não tem número.',
    'licet-iuxta-doctrinam': 'Os números à margem (28 a 35) são os de Raynaldus, nos _Annales_: o 28 é o exórdio e a '
                              'narração; do 29 ao 33, os cinco artigos condenados, cada um com a refutação; o 34, as '
                              'citações dos dois autores; o 35, a sentença. A bula não tem numeração própria.',
    'antiquorum-habet': 'A bula não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca à '
                         'margem. Nas edições o texto corre de um fôlego só: os parágrafos são nossos.',
    'ex-gravi-ad-nos': 'O decreto não é numerado, mas o impresso marca dois parágrafos finais («§ 1» e «§ 2»), '
                        'pelos quais se cita; ficaram no texto, e por isso não há marca à margem.',
    'constanca-sessao-13': 'O decreto não tem parágrafos numerados, e por isso não há marca à margem. O título da segunda '
                           'parte é a rubrica de Mansi.',
    'quilibet-tyrannus': 'O decreto não tem parágrafos numerados, e por isso não há marca à margem.',
    'inter-multiplices-1515': 'O documento não é numerado, e o site do Vaticano não o tem em outra língua; por isso não há marca à margem.',
    'in-eam-pro-nostro': 'A constituição não é numerada à margem, mas o impresso marca os seus cinco parágrafos («§ 1» a «§ 5»), '
                         'pelos quais se cita; ficaram no texto, e por isso não há marca à margem.',
    'gaudemus-in-domino': 'A decretal não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca '
                           'à margem. Nas edições o texto corre num parágrafo só: os parágrafos são nossos.',
    'debitum-officii': 'A carta não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca à margem. Os três parágrafos são os de Migne.',
    'apostolicam-sedem': 'A carta não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca à margem.',
    'sicut-universitatis-conditor': 'As edições não numeram os parágrafos, e o site do Vaticano não tem os textos; '
                                     'por isso não há marca à margem. Nas edições cada carta corre num parágrafo só: '
                                     'os parágrafos são nossos.',
    'quanto-te-magis': 'A decretal não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca '
                        'à margem. Nas edições o texto corre num parágrafo só: os parágrafos são nossos.',
    'cum-venisset': 'A carta não numera os parágrafos, e o site do Vaticano não a tem; por isso não há marca à '
                     'margem. Nas edições o texto corre contínuo: os parágrafos são nossos.',
    'regi-regum': 'A carta não tem numeração, e as edições a imprimem em um só parágrafo; por isso não há marca à '
                  'margem. O parágrafo foi dividido em blocos nos pontos em que o assunto muda.',
    'sicut-aqua': 'A carta não tem numeração própria, e o site do Vaticano não a tem em outra língua; por isso '
                   'não há marca à margem. Os parágrafos são os da edição de Hartmann, salvo o mais longo, que '
                   'aqui vai dividido em quatro.',
    'dilectionis-vestrae': 'A carta não tem numeração própria, e o site do Vaticano não a tem em outra língua; por isso '
                            'não há marca à margem. Os parágrafos são os da edição de Hartmann, salvo dois dos mais '
                            'longos, que aqui vão divididos.',
    'si-tamen-licet': 'A carta não é numerada nem tem versão inglesa no site da Santa Sé; por isso não há marca à '
                       'margem.',
    'institutio-universalis': 'A carta não é numerada nem tem versão inglesa no site da Santa Sé; por isso não há '
                               'marca à margem.',
    'per-filium-nostrum': 'A carta não tem numeração, e o site do Vaticano não a tem em outra língua; por isso não há '
                           'marca à margem. A divisão em parágrafos é nossa (Mansi a imprime de um só fôlego).',
    'olim-quidem': 'A carta não tem numeração, e o site do Vaticano não a tem em outra língua; por isso não há '
                    'marca à margem. A divisão em parágrafos, um para cada testemunho citado, é nossa (Mansi a imprime '
                    'quase sem divisão).',
    'inter-ea-quae': 'Os números à margem (1 a 7) são os dos parágrafos na edição de Thiel. '
                      'O título é o que Thiel dá à carta.',
    'sicut-rationi': 'Os números à margem (1 a 5) são os dos parágrafos na edição de Thiel. '
                      'O título é o que Thiel dá à carta.',
    'exordium-pontificatus': 'Os números à margem (1 a 9) são os dos parágrafos na edição de Thiel. Os títulos «I» a '
                              '«VIII» são os capítulos («Cap. I.» a «Cap. VIII.») que Thiel imprime no texto, tirados '
                              'das coleções antigas, que também dão, antes da saudação, o sumário de cada um. A carta '
                              'não tem data no fim.',
    'quantum-presbyterorum': 'Os números à margem (1 a 3) são os dos parágrafos na edição de Thiel. '
                              'O título é o que Thiel dá à carta.',
    'manet-beatum': 'Os números à margem (1 a 9) são os dos parágrafos na edição de Coustant (Migne), pelos quais '
                     'a carta se cita. O sumário e as notas do editor ficaram de fora.',
    'cuperemus-quidem': 'Os números à margem (1 a 10) são os dos parágrafos na edição de Migne. Os capítulos e as notas '
                         'do editor ficaram de fora. A carta não tem fecho além da data.',
    'epistula-tractoria': 'Os três fragmentos têm a ordem e os títulos (I a III) de Coustant e Migne. Não há marca à '
                           'margem: o comentário do editor, que numera os parágrafos, ficou de fora.',
    'confidimus-quidem': 'As edições não numeram os parágrafos, e o site do Vaticano não tem os textos; por isso não '
                         'há marca à margem. Nas edições a _Confidimus quidem_ corre num parágrafo só, e a _Ea gratia_ '
                         'em dois (o segundo começa em «Illud praeterea»): os parágrafos da primeira são nossos.',
    'ut-nobis-gratulationem': 'Os números à margem (1 a 5) são os dos capítulos na edição dos Ballerini; os títulos '
                              'que os editores dão aos capítulos ficaram de fora, e o proêmio não tem número.',
    'quanta-fraternitati': 'Os números à margem (1 a 11) são os dos capítulos na edição dos Ballerini, pelos quais a '
                           'carta se cita; os títulos que os editores dão aos capítulos ficaram de fora, e o '
                           'proêmio não tem número. Os parágrafos longos foram divididos em mais blocos.',
    'sollicitudinis-quidem': 'Os números à margem (1 a 6) são os dos capítulos na edição dos Ballerini, pelos quais a '
                              'carta se cita; o sumário e as notas dos editores ficaram de fora. O capítulo 5 foi '
                              'dividido em dois blocos.',
    'regressus-ad-nos': 'Os números à margem (1 a 7) são os dos capítulos na edição dos Ballerini, pelos quais a '
                        'carta se cita; os títulos que os editores dão aos capítulos ficaram de fora. O último '
                        'capítulo foi dividido em mais blocos.',
    'magna-indignatione': 'Os números à margem (1 e 2) são os dos capítulos na edição dos Ballerini, pelos quais a '
                           'carta se cita; o sumário e as notas dos editores ficaram de fora.',
    'si-instituta': 'Os números à margem (1 a 12) são os dos parágrafos na edição de Coustant (Migne), pelos quais '
                     'a carta se cita. Os sumários e as notas do editor ficaram de fora.',
    'inter-ceteras': 'Os números à margem (1 a 6) são os dos parágrafos na edição de Coustant (Migne), pelos quais '
                      'a carta se cita. O sumário e as notas do editor ficaram de fora.',
    'directa-ad-decessorem': 'Os números à margem (1 a 20) são os dos parágrafos na edição de Coustant (Migne), pelos quais '
                              'a carta se cita. Os capítulos, os sumários e as notas do editor ficaram de fora.',
    'optarem-semper': 'Os números à margem (1 a 4) são os dos parágrafos na edição de Coustant (Migne), pelos quais '
                       'a carta se cita. O título, o sumário e as notas do editor ficaram de fora. A carta não tem '
                       'endereço nem data no texto de Migne.',
    'licet-per-nostros': 'Os números à margem (1 a 3) são os dos capítulos na edição dos Ballerini, pelos quais a '
                         'carta se cita; a sinopse e as notas dos editores ficaram de fora, e os colchetes com que '
                         'eles assinalam o que falta na antiga versão grega foram tirados. Os capítulos foram '
                         'divididos em mais blocos.',
    'quam-laudabiliter': 'Os números à margem (1 a 17) são os dos capítulos na edição dos Ballerini, pelos quais a '
                         'carta se cita; o proêmio não tem número. A sinopse, os títulos dos capítulos e as notas dos '
                         'editores ficaram de fora. Os capítulos foram divididos em mais blocos.',
    'promisisse-me': 'Os números à margem (1 a 10) são os dos capítulos na edição dos Ballerini, pelos quais a '
                     'carta se cita. A sinopse, os títulos dos capítulos, a versão grega impressa ao lado e as notas dos '
                     'editores ficaram de fora, bem como os _Testimonia_ (textos dos Padres que Leão juntou à carta e a '
                     'edição imprime depois da data). Os capítulos foram divididos em mais blocos.',
    'constitutum-vigilii': 'O documento não tem numeração própria, e por isso não há marca à margem. Os sessenta '
                           'capítulos de Teodoro de Mopsuéstia que Vigílio examina têm os números de Mansi (I a LX), '
                           'postos nos títulos; os cinco anátemas finais levam os numerais do próprio texto.',
    'moyses-vir-dei': 'A bula não numera os parágrafos, e as edições a citam pelas colunas; por isso não há marca à '
                       'margem. Três parágrafos longos de Labbe foram divididos nos pontos em que o assunto muda.',
    'etsi-pastoralis': 'O documento tem dez seções, «§. I» a «§. X», como no _Bullarium_, e dentro de cada uma os pontos '
        'vêm numerados em algarismos romanos pelo próprio texto; por isso não há numeração à margem. O proêmio, antes do § I, '
        'não tem número.',
    'in-terra-pax': 'Os capítulos (I a XLI) têm a numeração das edições, e é por ela que se citam; por isso não há '
                     'marca à margem. Os capítulos longos foram divididos em mais blocos, nos pontos em que o assunto muda.',
    'de-duabus-naturis': 'Os números à margem (1 a 42) são os dos parágrafos na edição de Thiel; do 17 em diante, os dos '
        'testemunhos dos Padres. O título é o que Thiel dá ao tratado.',
    'omnium-bonorum-spes': 'A carta não tem numeração, e as edições a citam pelas colunas; por isso não há marca à margem. '
                            'Os parágrafos longos das edições foram divididos em mais blocos, nos pontos em que o assunto muda. '
                            'Nas subscrições, a fórmula que o impresso abrevia foi posta por inteiro.',
    'magni-nobis': 'A carta é um só parágrafo, e o site da Santa Sé não a tem em latim nem numerada em inglês; por isso '
                    'não há marca à margem.',
    'non-mediocri': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em latim; a versão inglesa '
                     'não os numera; por isso não há marca à margem.',
    'pieni-l-animo': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês; por isso não '
                      'há marca à margem.',
    'custodi-di-quella-fede': 'A pequena marca à margem dá a numeração dos parágrafos mais usada nas citações, a da '
                               'versão inglesa do site do Vaticano (lá o primeiro parágrafo não leva número).',
    'quod-votis': 'O documento tem só dois parágrafos, e a versão inglesa do site do Vaticano numera apenas o segundo («2.»); por isso a marca {§ 1} está no começo e a {§ 2} em «Mentem interea».',
    'quae-ad-nos': 'O documento é um só parágrafo, e a versão inglesa do site do Vaticano não numera os parágrafos; por isso não há marca à margem.',
    'dum-multa': 'A pequena marca à margem dá a numeração dos parágrafos da versão inglesa do site do Vaticano, onde o primeiro '
                  'parágrafo não leva número.',
    'reputantibus': 'Os números à margem (2 a 12) são os dos parágrafos da versão inglesa do vatican.va, o único texto '
                     'da carta no site da Santa Sé; o primeiro parágrafo não leva número lá.',
    'urbanitatis-veteris': 'Os números à margem (2 a 7) são os dos parágrafos da versão inglesa do vatican.va, o único '
                            'texto da carta no site da Santa Sé; o primeiro parágrafo não leva número lá.',
    'saepe-venerabiles-fratres': 'A encíclica não numera os parágrafos (é um só), e o site do Vaticano não a tem em '
                                  'outra língua; por isso não há marca à margem.',
    'beneficia-dei': 'A encíclica não numera os parágrafos, e o site do Vaticano não a tem em outra língua; por isso não '
                      'há marca à margem.',
    'ubi-nos': 'A encíclica não numera os parágrafos, e o site do Vaticano só a tem em latim; por isso não há marca à '
                'margem.',
    'respicientes': 'A encíclica não numera os parágrafos, e o site do Vaticano só a tem em latim; por isso não há '
                     'marca à margem.',
    'levate': 'A encíclica não numera os parágrafos, e o site do Vaticano só a tem em latim; por isso não há marca à '
               'margem.',
    'maximae-quidem': 'A carta não numera os parágrafos (no impresso é um só), e o site do Vaticano não a tem em '
                       'inglês; por isso não há marca à margem.',
    'ubi-urbaniano': 'A carta não numera os parágrafos, e o site do Vaticano não a tem em inglês; por isso não há '
                      'marca à margem.',
    'incredibili': 'A encíclica não numera os parágrafos, e o site do Vaticano não a tem em inglês; por isso não há '
                    'marca à margem.',
    'amantissimus': 'A encíclica não numera os parágrafos, e o site do Vaticano não a tem em inglês; por isso não há '
                     'marca à margem.',
    'nullis-certe-verbis': 'A encíclica não numera os parágrafos, e o site do Vaticano não a tem em latim '
    'nem em inglês; por isso não há marca à margem.',
    'omnem-sollicitudinem': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                             'numeração seguimos nos outros documentos; por isso não há marca à margem.',
    'vix-dum-a-nobis': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                        'numeração seguimos nos outros documentos; por isso não há marca à margem.',
    'in-magnis-illis': 'A carta não numera os parágrafos, e o site do Vaticano não a tem em outra língua; por isso não há marca à margem.',
    'etsi-multa': 'A encíclica não numera os parágrafos, e o site do Vaticano não a tem em inglês; por isso não há marca à margem.',
    'quartus-supra': 'Os parágrafos (1 a 51) são numerados pelo próprio documento, e esses números estão no começo de '
                      'cada um; por isso não há marca à margem.',
    'quae-in-patriarchatu': 'O documento numera os seus próprios parágrafos (de 1 a 31, e o impresso pula o 12); vale a '
                             'numeração dele, e o site do Vaticano só o tem em italiano; por isso não há marca à margem.',
    'exortae-in-ista': 'O documento não numera os parágrafos, e o site do Vaticano não o tem; por isso não há marca à margem.',
    'graves-ac-diuturnae': 'O documento não numera os parágrafos, e o site da Santa Sé não tem a versão inglesa; por isso '
                           'a página não traz numeração à margem. ',
    'quod-nunquam': 'O documento não numera os parágrafos, e o site da Santa Sé só tem a encíclica em italiano; por isso '
                    'a página não traz numeração à margem. ',
    'gravibus-ecclesiae': 'O documento não numera os parágrafos, e o site da Santa Sé não tem a versão inglesa; por isso '
                          'a página não traz numeração à margem. ',
    'qui-nuper': 'A encíclica não numera os parágrafos, e o site do Vaticano não a tem em inglês; por isso não há '
                  'marca à margem.',
    'cum-sancta-mater-ecclesia': 'A encíclica não numera os parágrafos, e o site do Vaticano não a tem em inglês; '
                                  'por isso não há marca à margem.',
    'amantissimi-redemptoris': 'A carta não numera os parágrafos, e o site do Vaticano não a tem em latim nem '
                                        'em inglês; por isso não há marca à margem.',
    'cum-nuper': 'A carta não numera os parágrafos, e o site do Vaticano não a tem em latim nem em inglês; '
                          'por isso não há marca à margem.',
    'singulari-quidem': 'A encíclica não numera os parágrafos, e o site do Vaticano não a tem em inglês; por isso não '
                         'há marca à margem.',
    'optime-noscitis-1855': 'A carta não numera os parágrafos (o impresso a dá num bloco só), e o site do Vaticano '
                             'não a tem; por isso não há marca à margem.',
    'apostolicae-nostrae-caritatis': 'A encíclica não numera os parágrafos, e o site do Vaticano não a tem em inglês; '
                                      'por isso não há marca à margem.',
    'optime-noscitis-1854': 'A encíclica não numera os parágrafos, e o site do Vaticano só a tem em italiano; por isso '
                             'não há marca à margem.',
    'neminem-vestrum': 'A encíclica não numera os parágrafos, e o site do Vaticano não a tem em inglês (a página inglesa '
                        'traz o texto italiano); por isso não há marca à margem.',
    'probe-noscitis-venerabiles': 'A pequena marca à margem dá a numeração dos parágrafos da versão inglesa corrente '
                                   '(papalencyclicals.net); o original é um parágrafo só, e o site do Vaticano não tem '
                                   'a carta.',
    'ex-aliis-nostris': 'A carta não numera os parágrafos, e o site do Vaticano não a tem em latim nem em inglês; '
                         'por isso não há marca à margem.',
    'quibus-quantisque': 'A alocução não numera os parágrafos, e o site da Santa Sé não a tem; por isso não há marca à '
                         'margem. Os parágrafos são os da edição de 1865. As notas de rodapé dessa edição que remetem '
                         'ao _Syllabus_ não são da alocução e ficaram de fora.',
    'ubi-primum-1849': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                       'numeração seguimos nos outros documentos; por isso não há marca à margem.',
    'inter-ea': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                 'numeração seguimos nos outros documentos; por isso não há marca à margem.',
    'quas-vestro': 'O documento não numera os parágrafos, e o site do Vaticano não o tem; por isso não há marca à '
                    'margem.',
    'augustissimam-beatissimi': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                                 'numeração seguimos nos outros documentos; por isso não há marca à margem.',
    'probe-nostis': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                     'numeração seguimos nos outros documentos; por isso não há marca à margem.',
    'quo-graviora-1833': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                          'numeração seguimos nos outros documentos; por isso não há marca à margem.',
    'cum-primum-1832': 'O documento não numera os parágrafos (é um só), e o site do Vaticano não o tem em inglês, cuja '
                        'numeração seguimos nos outros documentos; por isso não há marca à margem.',
    'le-armi-valorose': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja '
                         'numeração seguimos nos outros documentos; por isso não há marca à margem.',
    'quel-dio': 'O documento não numera os parágrafos, e a versão inglesa do site do Vaticano não existe; por isso não há marca à margem.',
    'quo-graviora-1825': 'Os números à margem (1 a 21) são os dos parágrafos no _Bullarium_ de Leão XII; o § 2 é a constituição _In eminenti_, o § 4 a _Providas Romanorum_ e o § 6 a constituição _Ecclesiam a Jesu Christo_, que o Papa transcreve (a numeração própria delas não se marca).',
    'charitate-christi': 'Os números à margem (1 a 20) são os dos parágrafos na _Bullarii Romani continuatio_.',
    'ad-plurimas': 'O documento não numera os parágrafos, e o site do Vaticano só tem tradução italiana; por isso não há marca à margem.',
    'quod-hoc-ineunte': 'Os números à margem (1 a 15) são os dos parágrafos na _Bullarii Romani continuatio_; o texto '
                         'não tem outros.',
    'il-trionfo': 'O documento não numera os parágrafos, e o impresso de época não os numera (os «1.» a «4.» do site da Santa Sé são do editor); por isso não há marca à margem.',
    'diu-satis': 'O documento não numera os parágrafos, e o site do Vaticano não o tem em inglês, cuja numeração '
                  'seguimos nos outros documentos; por isso não há marca à margem.',
    'ad-nostras-manus': 'Os números à margem (1 a 5) são os dos parágrafos no _Bullarium_ (a única numeração do '
                         'documento).',
    'ignotae-nemini': 'Os números à margem (1 a 7) são os dos parágrafos no _Bullarium_ (impressos no texto como «§. 1.»). '
                       'As notas, que no _Bullarium_ recomeçam a cada coluna, vão numeradas em sequência.',
    'ubi-lutetiam': 'Os números à margem (1 a 17) são os dos parágrafos no _Bullarium_ (impressos no texto como «§. 1.»). '
                     'As notas, que no _Bullarium_ recomeçam a cada coluna, vão numeradas em sequência.',
    'dum-nos': 'Os números dos 14 parágrafos (§. 1 a §. 14) são os do próprio breve; por isso não há marca à margem. '
               'As notas à margem do editor do _Bullarium_ ficaram de fora.',
    'in-gravissimis': 'Os números dos 20 parágrafos (§. 1 a §. 20) são os do próprio breve, e a numeração segue sem '
                      'interrupção no indulto das faculdades, impresso logo depois da data; por isso não há marca à '
                      'margem. As notas à margem do editor do _Bullarium_ ficaram de fora.',
    'novae-hae-litterae': 'Os números dos 32 parágrafos (§. 1 a §. 32) são os da própria carta; por isso não há marca à '
                          'margem. As rubricas à margem do editor do _Bullarium_ ficaram de fora.',
    'adeo-nota': 'Os números à margem (1 a 34) são os dos parágrafos no _Bullarium_; o documento não tem títulos '
                  'de seção. As notas da impressão, que recomeçam a cada página, vão numeradas em sequência.',
    'charitas': 'Os números à margem (1 a 32) são os dos parágrafos no _Bullarium_; o documento não tem notas nem '
                 'títulos de seção.',
    'inscrutabile-divinae-sapientiae': 'Os números dos 9 parágrafos (§. 1 a §. 9) são os da própria encíclica; o resto do '
                                       'texto não é numerado. O título «Encyclica ad patriarchas…» é o do editor do '
                                       '_Bullarium_, e as notas à margem dele ficaram de fora.',
    'salutis-nostrae': 'Os números à margem (1 a 9) são os dos parágrafos no _Bullarium_; o documento não tem '
                        'notas nem títulos de seção.',
    'cum-summi-apostolatus': 'Os números à margem (1 a 8) são os dos parágrafos no _Bullarium_; o documento não tem '
                              'notas nem títulos de seção.',
    'quam-graviter': 'Os números à margem (1 e 2) são os dos parágrafos no _Bullarium_ de Clemente XIII.',
    'quanta-auxilii': 'Os números à margem (1 a 5) são os dos parágrafos no _Bullarium_ de Clemente XIII.',
    'ubi-primum-accepimus': 'Os números à margem (1 e 2) são os dos parágrafos no _Bullarii Romani continuatio_, que os '
                             'numera no próprio texto.',
    'quanto-in-dolore': 'Os números à margem (1 a 5) são os dos parágrafos no _Bullarii Romani continuatio_, que os '
                         'numera no próprio texto.',
    'in-dominico-agro': 'Os números à margem (1 a 8) são os dos parágrafos no _Bullarium_ (a encíclica os numera). '
                         'Não há títulos de seção. As notas da impressão, que recomeçam a cada coluna, vão numeradas '
                         'em sequência.',
    'inscrutabili-divinae-sapientiae': 'Os números dos 6 parágrafos (§. 1 a §. 6) são os da própria carta; o '
                                        'documento não tem notas nem títulos de seção.',
    'decet-quam-maxime': 'Os números «§. 1» a «§. 41» são os dos parágrafos no _Bullarium_ (os mesmos da tradução italiana do '
                          'site da Santa Sé) e ficam no começo de cada um; por isso não há marca à margem. As listas '
                          'depois do § 38 não têm número.',
    'accedamus-cum-fiducia': 'Os números à margem (1 a 6) são os dos parágrafos no _Bullarii Romani continuatio_; '
                              'o documento não tem notas nem títulos de seção.',
    'summa-quae': 'Os números dos 4 parágrafos (§. 1 a §. 4) são os da própria carta; o documento não tem notas nem '
                   'títulos de seção.',
    'christianae-reipublicae': 'Os números à margem (1 e 2) são os dos parágrafos no _Bullarii Romani continuatio_; '
                                'o documento não tem notas nem títulos de seção.',
    'appetente-sacro': 'Os números à margem (1 a 4) são os dos parágrafos no _Bullarium_; o documento não tem notas '
                       'nem títulos de seção.',
    'cum-primum-1759': 'Os números à margem (1 a 18) são os dos parágrafos no _Bullarium_; o documento não tem notas '
                       'nem títulos de seção.',
    'pastoralis-officii-1759': 'Os números à margem (1 a 5) são os dos parágrafos no _Bullarium_; o documento não '
                               'tem notas nem títulos de seção. Os trechos em itálico (§ 2 e § 3) estão em italiano '
                               'no original: o Papa transcreve o édito do rei.',
    'a-quo-die': 'Os números à margem (1 a 19) são os dos parágrafos no _Bullarium_. As notas, que são só '
                  'referências da Escritura, vêm do rodapé do _Bullarium_ e estão numeradas em sequência.',
    'venimus-in-altitudinem': 'Os números à margem (1 a 10) são os dos parágrafos no _Bullarium_; o documento não '
                              'tem notas nem títulos de seção.',
    'quod-provinciale': 'Os números à margem (1 a 5) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                         'parágrafo não tem número.',
    'cum-religiosi-aeque': 'Os números à margem (1 a 4) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                            'parágrafo não tem número.',
    'a-quo-primum': 'Os números à margem (1 a 9) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                     'parágrafo não tem número.',
    'magno-cum-animi': 'Os números à margem (1 a 34) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                        'parágrafo não tem número. O Decreto de Clemente XI, que o Papa manda anexar ao fim, não é '
                        'numerado.',
    'elapso-proxime-anno': 'Os números à margem (1 a 5) são os dos parágrafos no _Bullarium_ de Bento XIV; o '
                            'primeiro parágrafo não tem número.',
    'quam-grave': 'Os números à margem (2 a 20) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                   'parágrafo não tem número (é o § 1).',
    'ex-omnibus-christiani': 'Os números à margem (2 a 11) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                              'parágrafo, sem número no impresso, é o § 1.',
    'ex-quo-primum': 'Os números à margem (2 a 75) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                      'parágrafo não tem número.',
    'allatae-sunt': 'Os números à margem (2 a 48) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                     'parágrafo não tem número.',
    'peregrinantes': 'Os números à margem (1 a 16) são os dos parágrafos no _Bullarium_ de Bento XIV; o primeiro '
                      'parágrafo não tem número.',
}
ABERTURA = {  # id: o começo da apresentação, quando «<tipo> de <papa>, de <data>.» não serve
    'ad-diem-illum': ('Carta encíclica de São Pio X, de 2 de fevereiro de 1904, no cinquentenário da definição da '
                      'Imaculada Conceição: Maria como o caminho mais seguro para chegar a Cristo, mãe dos membros de '
                      'Cristo e dispensadora das graças, e o dogma como escola de fé, de esperança e de caridade; no '
                      'fim, o Papa concede um jubileu extraordinário.'),
    'e-supremi': ('Carta encíclica de São Pio X, de 4 de outubro de 1903, a primeira do pontificado: o Papa '
                  'apresenta o seu programa, «restaurar todas as coisas em Cristo», contra o afastamento de Deus '
                  'que marca o tempo, e aponta os meios: a Igreja, sacerdotes santos e bem formados, o ensino da '
                  'religião, a caridade e a ação dos católicos unidos aos Bispos.'),
    'acerbo-nimis': ('Carta encíclica de São Pio X, de 15 de abril de 1905, sobre o ensino da doutrina cristã: a '
                     'ignorância religiosa como raiz dos males do tempo e o dever dos párocos de ensinar o catecismo '
                     'às crianças e aos adultos.'),
    'sacra-tridentina-synodus': ('Decreto da Sagrada Congregação do Concílio, de 20 de dezembro de 1905, aprovado por '
                                 'São Pio X, sobre a comunhão frequente e cotidiana: basta, para comungar todos os '
                                 'dias, estar em estado de graça e aproximar-se com intenção reta.'),
    'quam-singulari': ('Decreto da Sagrada Congregação da Disciplina dos Sacramentos, de 8 de agosto de 1910, aprovado '
                       'por São Pio X, sobre a idade da primeira confissão e da primeira comunhão.'),
    'lacrimabili-statu': ('Carta encíclica de São Pio X aos arcebispos e bispos da América Latina, de 7 de junho de 1912, '
                          'sobre a condição dos índios.'),
    'mirae-caritatis': ('Carta encíclica de Leão XIII, de 28 de maio de 1902, véspera de Corpus Christi, sobre a '
                        'santíssima Eucaristia: fonte da vida divina, mistério da fé, alimento da esperança e vínculo '
                        'da caridade entre os homens, como Sacramento e como Sacrifício; no fim, o Papa pede que '
                        'se restabeleça a comunhão frequente.'),
    'annum-sacrum': ('Carta encíclica de Leão XIII, de 25 de maio de 1899, às vésperas do Ano Santo de 1900: o Papa '
                     'anuncia a consagração de todo o gênero humano ao Sacratíssimo Coração de Jesus, explica por que '
                     'Cristo é rei de todos os homens, também dos que não creem, e o que significa consagrar-se a ele. '
                     'No fim vem a fórmula da consagração, que o Papa mandou recitar na igreja principal de cada '
                     'cidade e de cada vila.'),
    'divinum-illud-munus': ('Carta encíclica de Leão XIII, de 9 de maio de 1897, às vésperas de Pentecostes, sobre o '
                            'Espírito Santo: o mistério da Trindade e o que se atribui a cada Pessoa, a ação do Espírito '
                            'em Cristo, na Igreja e na alma dos justos, onde ele habita como num templo, e o dever de o '
                            'conhecer, amar e invocar. No fim, o Papa manda fazer todos os anos uma novena antes de '
                            'Pentecostes.'),
    'apostolicae-curae': ('Carta apostólica de Leão XIII, em forma de bula, de 13 de setembro de 1896, sobre as '
                          'ordenações feitas no rito anglicano: depois de reexaminar a questão, o Papa lembra as decisões '
                          'dos seus predecessores, mostra que o rito composto sob Eduardo VI suprimiu tudo o que '
                          'significava o sacerdócio e o sacrifício (defeito de forma) e que mudar o rito para isso '
                          'revela uma intenção contrária à da Igreja (defeito de intenção), e declara essas ordenações '
                          'nulas. No fim, convida os ministros anglicanos a voltarem à unidade da Igreja.'),
    'satis-cognitum': ('Carta encíclica de Leão XIII, de 29 de junho de 1896, sobre a unidade da Igreja: a Igreja que '
                       'Cristo fundou é visível e espiritual ao mesmo tempo, única e una; a sua unidade é unidade de fé, '
                       'guardada por um magistério vivo, e unidade de governo, que tem o seu princípio em Pedro e nos '
                       'seus sucessores, os Romanos Pontífices, a quem estão sujeitos os bispos, cada um e todos juntos. '
                       'No fim, o Papa chama à unidade os cristãos separados e todos os que creem em Deus.'),
    'providentissimus-deus': ('Carta encíclica de Leão XIII, de 18 de novembro de 1893, sobre os estudos da Sagrada '
                              'Escritura: o valor da Bíblia para a doutrina, a pregação e a vida, o cuidado que a Igreja '
                              'sempre teve com ela, e como se deve ensiná-la nos seminários, interpretá-la com a Igreja e '
                              'os Padres e defendê-la dos racionalistas e da crítica de então. O Papa ensina que a '
                              'inspiração se estende a todas as partes da Escritura e exclui todo erro, e que entre a '
                              'Escritura bem entendida e as ciências da natureza não pode haver verdadeiro desacordo.'),
    'lamentabili': ('Decreto do Santo Ofício (a Sagrada Congregação da Romana e Universal Inquisição), de 3 de '
                    'julho de 1907, aprovado e confirmado por São Pio X no dia seguinte, com as 65 proposições '
                    'condenadas dos modernistas.'),
    'libertas': ('Carta encíclica de Leão XIII, de 20 de junho de 1888, sobre a liberdade humana: o que é a '
                 'liberdade natural e a moral, por que a lei, longe de a tirar, é a sua guarda, e como a lei '
                 'humana depende da lei eterna. Depois, o Papa examina o liberalismo e as liberdades modernas '
                 '(de culto, de palavra e de imprensa, de ensino, de consciência), o que nelas é verdadeiro e '
                 'o que é falso, e até onde a Igreja pode tolerá-las.'),
    'in-plurimis': ('Carta encíclica de Leão XIII aos bispos do Brasil, de 5 de maio de 1888, oito dias antes da Lei '
                    'Áurea: o Papa se alegra com a libertação dos escravos no Brasil, mostra que a escravidão contraria '
                    'o que Deus estabeleceu no princípio e como a Igreja, desde os Apóstolos, a abrandou e combateu, '
                    'denuncia o tráfico de escravos que ainda se fazia por terra na África e pede aos bispos que a '
                    'abolição se faça em paz, com conselhos aos libertos.'),
    'arcanum': ('Carta encíclica de Leão XIII, de 10 de fevereiro de 1880, sobre o matrimônio cristão: instituído '
                'por Deus, uno e perpétuo, corrompido entre os pagãos, restaurado por Cristo, que o elevou a '
                'Sacramento e confiou a sua disciplina à Igreja. Entre cristãos o contrato não se separa do '
                'sacramento, e por isso o poder sobre o matrimônio não passou ao Estado. O Papa mostra os males do '
                'divórcio e pede aos bispos que instruam os fiéis e os noivos.'),
    'aeterni-patris': ('Carta encíclica de Leão XIII, de 4 de agosto de 1879, sobre a restauração da filosofia cristã '
                       'nas escolas católicas: o que a filosofia bem usada faz pela fé (prepara o caminho para ela, '
                       'dá à teologia a forma de ciência e a defende) e o que a fé faz pela razão, a história da '
                       'filosofia cristã, dos Apologistas aos Escolásticos, e o lugar de Santo Tomás de Aquino, que o '
                       'Papa manda restabelecer nas escolas, tirando a sua doutrina das próprias fontes.'),
    'pastor-aeternus': ('Primeira constituição dogmática sobre a Igreja de Cristo, aprovada pelo Concílio Vaticano I '
                        'na sessão de 18 de julho de 1870 e promulgada por Pio IX: o primado de jurisdição que Cristo '
                        'deu a Pedro, a sua perpetuidade nos Romanos Pontífices e a natureza desse poder, pleno, '
                        'ordinário e imediato sobre toda a Igreja; no último capítulo, a definição da infalibilidade '
                        'do Papa quando fala _ex cathedra_.'),
    'dei-filius': ('Constituição dogmática do Concílio Vaticano I, promulgada por Pio IX na sessão III, em 24 de '
                   'abril de 1870, sobre a fé católica: Deus criador, distinto do mundo; a revelação e a '
                   'Escritura; a fé, dom de Deus e ato livre, razoável pelos sinais que a acompanham; e a relação '
                   'entre a fé e a razão, que nunca se contradizem. Cada capítulo tem os seus cânones, com anátema.'),
    'quanta-cura': ('Carta encíclica de Pio IX, de 8 de dezembro de 1864, que condena os erros do tempo sobre a '
                    'religião e a sociedade (a sociedade governada sem levar em conta a religião, a liberdade de '
                    'consciência e de culto como direito de todo homem, a Igreja sujeita ao poder civil) e concede um '
                    'jubileu para 1865. Com ela foi enviado aos bispos o _Syllabus_, a lista dos 80 erros já '
                    'condenados em atos anteriores do Papa, em dez seções, cada um com a referência ao ato de onde vem.'),
    'ineffabilis-deus': ('Carta apostólica de Pio IX, em forma de bula, de 8 de dezembro de 1854, que define o dogma '
                         'da Imaculada Conceição. O Papa mostra a doutrina na liturgia e nos atos dos seus '
                         'predecessores, no Concílio de Trento, na Escritura lida pelos Padres e no modo de falar '
                         'da Igreja antiga; conta a consulta aos bispos do mundo inteiro e declara revelado por Deus '
                         'que a Virgem Maria, no primeiro instante da sua conceição, foi preservada de toda mancha do '
                         'pecado original.'),
    'qui-pluribus': ('Carta encíclica de Pio IX, de 9 de novembro de 1846, a primeira do pontificado: contra os que '
                     'opõem a razão à fé e querem fazer a religião progredir como uma filosofia, contra a indiferença '
                     'em matéria de religião, as sociedades secretas, as sociedades bíblicas e o comunismo; e, aos '
                     'Bispos, a defesa da fé, a união com a Sé de Pedro, a santidade e a formação do clero.'),
    'in-supremo-apostolatus': ('Carta apostólica de Gregório XVI, em forma de breve, de 3 de dezembro de 1839, contra o '
                               'comércio de escravos: o Papa lembra como a fé cristã aliviou e, em muitos povos, extinguiu '
                               'a escravidão, e as condenações dos seus predecessores, e proíbe a todos os cristãos reduzir '
                               'à escravidão índios, negros ou outros homens e exercer ou defender como lícito o comércio '
                               'dos negros.'),
    'mirari-vos': ('Carta encíclica de Gregório XVI a todos os bispos, de 15 de agosto de 1832, sobre os males do '
                   'tempo: o indiferentismo religioso e a «liberdade de consciência» que dele nasce, a liberdade de '
                   'imprensa, a revolta contra os príncipes e a separação entre a Igreja e o Estado; o Papa defende '
                   'também o celibato do clero e a indissolubilidade do matrimônio. Escrita no tempo das ideias de '
                   'Lamennais, que não nomeia, foi reimpressa em 1868 nas _Acta Sanctae Sedis_, porque a _Quanta '
                   'cura_ de Pio IX a cita.'),
    'auctorem-fidei': ('Constituição apostólica de Pio VI, de 28 de agosto de 1794, contra o sínodo diocesano de '
                       'Pistoia, reunido em 1786 pelo bispo Scipione de\' Ricci. O Papa condena 85 proposições do '
                       'sínodo, cada uma com a sua censura e, muitas vezes, com o sentido exato em que a condena: '
                       'sobre a autoridade da Igreja e do Papa, a graça, os sacramentos, o culto e as devoções, as '
                       'festas e as ordens religiosas. No fim, reprova a adoção, pelo sínodo, da Declaração galicana '
                       'de 1682 e proíbe o livro das atas.'),
    'vix-pervenit': ('Carta encíclica de Bento XIV aos bispos da Itália, de 1º de novembro de 1745, sobre a usura. '
                     'Depois de ouvir cardeais, teólogos e canonistas, o Papa aprova cinco proposições: é usura '
                     'exigir, só em razão do empréstimo (o mútuo), qualquer coisa além do capital, por pequena que '
                     'seja e por rico que seja quem recebe o empréstimo; isso não exclui títulos de outra natureza '
                     'nem outros contratos justos, com os quais o dinheiro pode dar lucro honesto. No fim, dá aos '
                     'bispos regras para a pregação e o conselho nessa matéria.'),
    'immensa-pastorum': ('Carta apostólica de Bento XIV, em forma de breve, de 20 de dezembro de 1741, aos bispos do '
                         'Brasil e dos outros domínios do rei de Portugal na América, sobre a liberdade dos índios. O '
                         'Papa lamenta que, apesar das leis dos seus predecessores, ainda haja cristãos que escravizam, '
                         'vendem e despojam os índios, mesmo os batizados, e os afastam da fé; conta que o rei D. João V '
                         'prometeu punir esses abusos, pede aos bispos que ajudem os índios ao lado dos ministros do rei, '
                         'renova as cartas de Paulo III (1537) e de Urbano VIII (1639) e manda que proíbam, sob pena de '
                         'excomunhão reservada ao Papa, reduzir os índios à escravidão, vendê-los, separá-los das famílias '
                         'ou despojá-los dos seus bens, e ensinar que isso é lícito.'),
    'unigenitus': ('Constituição apostólica de Clemente XI, de 8 de setembro de 1713, que condena 101 proposições '
                   'tiradas das _Reflexões morais sobre o Novo Testamento_, do teólogo francês Pasquier Quesnel, '
                   'livro de espírito jansenista muito lido na França. As proposições tratam da graça, que agiria de '
                   'modo irresistível, da caridade e do temor, da Igreja, da leitura da Escritura e da excomunhão. O '
                   'Papa as condena em bloco, com uma lista de qualificações que lhes cabem «respectivamente», sem '
                   'dizer qual toca a cada uma, e proíbe de novo o livro.'),
    'profissao-de-fe-tridentina': ('Bula de Pio IV, de 13 de novembro de 1564, que dá a fórmula única da profissão de '
                                   'fé que o Concílio de Trento mandou fazer aos bispos, aos que recebem benefícios '
                                   'com cura de almas e, por esta bula, também aos providos de mosteiros e casas de religiosos. Ao '
                                   'Credo da missa, a fórmula acrescenta, artigo por artigo, a doutrina do Concílio: '
                                   'a Escritura e as tradições, os sete sacramentos, a justificação, a missa e a '
                                   'eucaristia, o purgatório, os santos e as imagens, as indulgências, a obediência '
                                   'ao Romano Pontífice; e termina com um juramento. Foi a profissão de fé católica '
                                   'até 1967.'),
    'trento-sessao-22': ('Doutrina, cânones e um decreto da Sessão XXII do Concílio de Trento, celebrada em 17 de '
                         'setembro de 1562, no pontificado de Pio IV, sobre o sacrifício da Missa. Cristo, sacerdote '
                         'segundo a ordem de Melquisedec, deixou à Igreja na última ceia um sacrifício visível, que '
                         'torna presente o da cruz: a vítima é a mesma, e só o modo de oferecer é diverso, e por '
                         'isso a Missa é verdadeiro sacrifício, propiciatório pelos vivos e pelos defuntos. Seguem '
                         'as Missas em honra dos santos, o cânon, as cerimônias, a Missa em que só o sacerdote '
                         'comunga, a água misturada ao vinho e a língua da Missa, e nove cânones com anátema. O '
                         'decreto que fecha esta parte manda aos bispos tirar da celebração da Missa o que a '
                         'avareza, a irreverência e a superstição introduziram. Ficam de fora o decreto de reforma '
                         'e o decreto sobre o pedido da concessão do cálice, da mesma sessão.'),
    'trento-sessao-13': ('Decreto da Sessão XIII do Concílio de Trento, celebrada em 11 de outubro de 1551, no '
                         'pontificado de Júlio III, sobre o santíssimo sacramento da Eucaristia. Em oito capítulos, '
                         'ensina a presença verdadeira, real e substancial de Cristo no sacramento, a razão por que '
                         'foi instituído, a sua excelência sobre os outros sacramentos, a transubstanciação, o culto '
                         'que lhe é devido, a reserva do sacramento e a comunhão dos enfermos, a preparação para '
                         'recebê-lo e os modos de recebê-lo; seguem onze cânones com anátema. Ficam de fora o decreto de reforma e os '
                         'outros atos da mesma sessão.'),
    'trento-sessao-6': ('Decreto sobre a justificação, aprovado na Sessão VI do Concílio de Trento, celebrada em 13 de '
                        'janeiro de 1547, no pontificado de Paulo III. Contra a doutrina protestante da justificação só '
                        'pela fé, o Concílio expõe em dezesseis capítulos como o homem passa do pecado à graça: a '
                        'impotência da natureza e da Lei, a vinda de Cristo, a preparação do adulto, que a graça previne '
                        'e com a qual ele coopera livremente, a justificação como remissão dos pecados e renovação '
                        'interior, o crescimento na graça, a perseverança, a recuperação da graça perdida pela '
                        'penitência e o mérito das boas obras; seguem-se trinta e três cânones com anátema. O decreto '
                        'de reforma da mesma sessão, sobre a residência dos bispos, ficou de fora.'),
    'trento-sessao-4': ('Decretos da Sessão IV do Concílio de Trento, celebrada em 8 de abril de 1546, no pontificado '
                        'de Paulo III. O primeiro recebe com igual reverência os livros da Escritura e as tradições '
                        'não escritas que vêm dos Apóstolos, e dá o índice dos livros sagrados, com anátema a quem '
                        'não os receber inteiros; o segundo declara autêntica, no uso público da Igreja, a antiga '
                        'edição latina Vulgata, proíbe interpretar a Escritura contra o sentido da Igreja e o '
                        'consenso unânime dos Padres, e dá regras para a impressão dos livros sagrados e contra o '
                        'uso profano das palavras da Escritura.'),
    'sublimis-deus': ('Bula de Paulo III, de 2 de junho de 1537, a todos os fiéis, sobre os índios da América: '
                      'Deus criou o homem para vê-lo face a face, e por isso todo homem é capaz da fé; contra os '
                      'que diziam que os índios deviam ser postos a serviço como animais e os reduziam à '
                      'escravidão, o Papa declara que eles são verdadeiros homens, que não podem ser privados da '
                      'liberdade nem dos seus bens, nem escravizados, e que devem ser chamados à fé pela pregação '
                      'e pelo exemplo. Poucos dias antes, o Papa escrevera no mesmo sentido ao arcebispo de Toledo '
                      '(o breve _Pastorale officium_, de 29 de maio).'),
    'exsurge-domine': ('Bula de Leão X, de 15 de junho de 1520, contra os erros de Martinho Lutero. Depois de pedir a '
                       'Deus, a São Pedro, a São Paulo e a toda a Igreja que se levantem em defesa da vinha do Senhor, o '
                       'Papa transcreve 41 proposições tiradas dos escritos de Lutero, sobre a graça, os sacramentos, a '
                       'penitência, as indulgências, o poder do Papa e dos concílios e o purgatório, e as condena em '
                       'bloco, cada uma com a nota que lhe cabe (herética, escandalosa, falsa, ofensiva aos ouvidos '
                       'piedosos ou sedutora das mentes simples), sem dizer qual. Manda queimar os livros de Lutero, '
                       'proíbe-lhe a pregação e lhe dá sessenta dias para se retratar; passado o prazo, ele e os seus '
                       'seguidores ficam declarados hereges.'),
    'cantate-domino': ('Bula de Eugênio IV, de 4 de fevereiro de 1442 (1441 no estilo florentino, em que o ano começava '
                       'em março), promulgada em sessão do Concílio de Florença, que selou a união da Igreja copta do '
                       'Egito, a dos jacobitas, com a Igreja Romana, depois da dos gregos (1439) e da dos armênios '
                       '(1439). Diante do abade André, enviado do patriarca João, a Igreja Romana expõe a fé que crê, '
                       'professa e prega: a Trindade, a criação e os livros da Escritura, a encarnação de Cristo, '
                       'verdadeiro Deus e verdadeiro homem, com a lista das heresias condenadas, o fim da lei de '
                       'Moisés, o batismo das crianças, a distinção dos alimentos, a necessidade da Igreja para a '
                       'salvação e os concílios que ela recebe. Seguem a forma das palavras da consagração, o pão da '
                       'Missa, as segundas e outras núpcias, e a aceitação do decreto pelo abade em nome dos '
                       'jacobitas. No Egito, a união não teve efeito duradouro.'),
    'laetentur-caeli': ('Bula de Eugênio IV, de 6 de julho de 1439, lida em latim e em grego na sessão solene do '
                        'Concílio de Florença, que selou a união da Igreja grega com a latina. Depois de celebrar o '
                        'fim da divisão, conta como latinos e gregos discutiram a processão do Espírito Santo e '
                        'viram que diziam o mesmo com palavras diversas, e define: o Espírito Santo procede '
                        'eternamente do Pai e do Filho como de um só princípio, e o _Filioque_ foi acrescentado ao '
                        'Credo de modo legítimo; o pão da Missa pode ser ázimo ou fermentado; as almas que ainda '
                        'devem satisfazer pelos pecados são purificadas depois da morte e ajudadas pelos sufrágios; '
                        'as almas purificadas veem logo a Deus, e as que morrem em pecado mortal descem logo ao '
                        'inferno; o Romano Pontífice tem o primado sobre toda a Igreja; e renova a ordem dos '
                        'patriarcas. No Oriente, a união foi mal recebida e não durou.'),
    'benedictus-deus': ('Constituição apostólica de Bento XII, de 29 de janeiro de 1336, que encerra a controvérsia '
                        'sobre a visão de Deus depois da morte, que dividira os teólogos no pontificado de João XXII, '
                        'seu predecessor, morto antes de decidi-la. O Papa define que as almas dos justos, sem nada a '
                        'purificar ou já purificadas, veem a essência divina face a face logo depois da morte, antes da '
                        'ressurreição dos corpos e do juízo geral; que essa visão faz cessar nelas a fé e a esperança e '
                        'não se interrompe mais; que as almas dos que morrem em pecado mortal descem logo ao inferno; e '
                        'que, ainda assim, todos os homens comparecerão com os seus corpos no dia do juízo.'),
    'unam-sanctam': ('Bula de Bonifácio VIII, de 18 de novembro de 1302, no conflito com o rei Filipe IV da '
                     'França. A Igreja é uma só, fora da qual não há salvação: um só corpo místico, com uma só '
                     'cabeça, Cristo e o seu vigário, Pedro e o sucessor de Pedro, como mostram a pomba do Cântico, '
                     'a arca de Noé e a túnica sem costura. No poder da Igreja há duas espadas, a espiritual e a '
                     'temporal; a temporal está sujeita à espiritual, que a institui e a julga, e o poder supremo '
                     'só por Deus é julgado. No fim, o Papa define que estar sujeito ao Romano Pontífice é '
                     'necessário à salvação para toda criatura humana. Em 1306, Clemente V declarou que a bula não '
                     'sujeitava o rei e o reino da França à Igreja Romana mais do que antes.'),
    'latrao-iv': ('Constituições do Concílio de Latrão IV, o décimo segundo concílio ecumênico, reunido por '
                  'Inocêncio III e encerrado em 30 de novembro de 1215. Aqui estão as três primeiras, as doutrinais, '
                  'e a 21. A primeira é a profissão de fé com que o concílio abre os seus decretos, contra os cátaros '
                  'e os albigenses: um só Deus, que criou do nada todas as coisas, a encarnação, a Igreja fora da qual '
                  'ninguém se salva, a eucaristia (com a palavra «transubstanciados»), o batismo e a penitência. A '
                  'segunda condena o tratado do abade Joaquim de Fiore contra Pedro Lombardo sobre a unidade da '
                  'Trindade, e a doutrina de Amalrico de Bena. A terceira condena os hereges e dá as penas contra eles '
                  'e contra os que os protegem. A 21 manda a todo fiel confessar os pecados ao menos uma vez por ano '
                  'e comungar ao menos na Páscoa, e protege o segredo da confissão. As outras constituições, '
                  'disciplinares, ficaram de fora.'),
    'niceia-ii': ('Definição de fé (_horos_) do Concílio de Niceia II, o sétimo concílio ecumênico, lida e assinada '
                  'na sessão VII, em 13 de outubro de 787, no pontificado de Adriano I, cujos legados assinaram em '
                  'primeiro lugar. Depois de recordar a fé dos seis concílios anteriores, com o Credo de Niceia e '
                  'Constantinopla (sem o _Filioque_, que não está no grego), o Concílio define, contra os '
                  'iconoclastas, que as santas imagens de Cristo, da Mãe de Deus, dos anjos e dos santos se exponham '
                  'e recebam veneração de honra, e não a adoração, que só a Deus se deve, porque a honra da imagem '
                  'passa ao protótipo; e manda depor ou excomungar quem as rejeitar. Seguem-se as aclamações da '
                  'mesma sessão, com os anátemas contra os iconoclastas e o conciliábulo de 754. Ficaram de fora as '
                  'assinaturas dos bispos e os 22 cânones disciplinares.'),
    'orange-ii': ('Cânones do segundo Concílio de Orange, sínodo dos bispos do sul da Gália reunido em 3 de julho de '
                  '529, sob a presidência de São Cesário de Arles, na dedicação de uma basílica. Contra os que diziam '
                  'que o início da fé vem do próprio homem, os bispos assinam 25 capítulos que a Sé Apostólica lhes '
                  'enviara, tirados em grande parte de Santo Agostinho: o pecado de Adão feriu o homem inteiro, e o '
                  'início da fé, o querer ser purificado, a oração e todo bem que conduz à salvação já são dom da '
                  'graça. Segue-se a definição de fé, que rejeita também a predestinação ao mal. O papa Bonifácio II '
                  'confirmou o concílio em 531, e a Igreja o recebeu como regra de fé.'),
    'simbolo-quicumque': ('Símbolo de fé latino, de autor desconhecido, composto provavelmente no sul da Gália entre '
                          '430 e 500 e atribuído desde a Idade Média a Santo Atanásio, por isso chamado «Símbolo '
                          'atanasiano». Em quarenta versículos, expõe a fé na Trindade, um só Deus em três pessoas '
                          'iguais e coeternas, que não se confundem nem se separam, e na encarnação: Cristo, Deus e '
                          'homem, é um só, não por mistura das naturezas, mas pela unidade da pessoa. Abre e fecha '
                          'dizendo que essa fé é necessária para a salvação. Rezado por séculos no Ofício divino, foi '
                          'recebido pela Igreja como regra de fé: os concílios da Idade Média o citam, e o de Florença '
                          'o manda receber.'),
    'gelasio-famuli-vestrae-pietatis': ('Carta de São Gelásio I ao imperador Anastásio I, de 494, conhecida pelas palavras '
                                        '«Duo sunt», «são duas». No tempo do cisma de Acácio, o Papa explica por que não '
                                        'escrevera antes e lembra ao imperador que o mundo é governado por duas coisas, a '
                                        'autoridade sagrada dos pontífices e o poder real, e que nas coisas divinas o '
                                        'imperador depende do juízo dos sacerdotes, e acima de todos da Sé Apostólica. '
                                        'Depois pede que o nome de Acácio, morto fora da comunhão católica, seja tirado da '
                                        'recitação da Igreja, e responde às objeções dos bispos do Oriente, que chamavam '
                                        'soberba a Sé Apostólica. É o texto sobre os dois poderes que a tradição mais citou.'),
    'calcedonia': ('Definição de fé e cânones do Concílio de Calcedônia, o quarto ecumênico, reunido em 451, no '
                   'pontificado de Leão I. A definição, aprovada na sessão de 22 de outubro (a ação V das '
                   'edições), recebe os símbolos de Niceia e de Constantinopla, que transcreve, as cartas '
                   'sinodais de Cirilo de Alexandria e a carta de Leão a Flaviano, e confessa, contra Nestório '
                   'e contra Eutiques, um só e o mesmo Cristo, perfeito na divindade e perfeito na humanidade, '
                   'reconhecido em duas naturezas sem confusão, sem mudança, sem divisão, sem separação, numa '
                   'só pessoa e numa só hipóstase. Os 27 cânones são de disciplina: a simonia, os monges e os '
                   'mosteiros, os clérigos que mudam de igreja, os juízos entre clérigos e bispos, as '
                   'diaconisas, os bens das igrejas. O chamado cânon 28, sobre as prerrogativas da sé de '
                   'Constantinopla, votado numa sessão posterior, na ausência dos legados do Papa, e que Leão '
                   'não aprovou, vai em nota.'),
    'tomus-ad-flavianum': 'Carta dogmática de São Leão Magno a Flaviano, bispo de Constantinopla, de 13 de junho de '
                           '449, chamada Tomo a Flaviano. Depois de ler as atas do sínodo que condenara o monge '
                           'Eutiques, o Papa expõe a fé na encarnação: um só e o mesmo Filho de Deus, verdadeiro Deus '
                           'e verdadeiro homem, em quem cada natureza conserva a sua propriedade e faz, em comunhão '
                           'com a outra, o que lhe é próprio; e julga a fórmula de Eutiques, «duas naturezas antes '
                           'da união, uma só depois», tão ímpia na primeira metade quanto na segunda. No fim, pede '
                           'misericórdia para Eutiques, se ele se retratar, e anuncia os legados que envia ao '
                           'Oriente. Lida no Concílio de Calcedônia em 451, foi aclamada pelos bispos («Pedro falou '
                           'por Leão») e recebida na definição de fé do concílio.',
    'niceia-i': 'Símbolo e cânones do Concílio de Niceia, o primeiro ecumênico, convocado pelo imperador Constantino e '
                 'reunido em 325, no pontificado de Silvestre I, que se fez representar por dois presbíteros, Vito e '
                 'Vicente. Contra Ário, que fazia do Filho a primeira das criaturas, o símbolo confessa o Filho gerado, '
                 'não feito, «consubstancial ao Pai», e o anatematismo final condena as fórmulas arianas uma a uma. '
                 'Os 20 cânones são de disciplina: a ordenação dos eunucos e dos neófitos, a eleição dos bispos e o '
                 'poder do metropolita, as prerrogativas de Alexandria, de Roma e de Antioquia e a honra de Jerusalém '
                 '(Élia), a volta dos novacianos e dos paulianistas, a penitência dos que caíram na perseguição, o '
                 'viático dos moribundos, a usura dos clérigos, o lugar dos diáconos e a oração de pé no domingo e no '
                 'tempo pascal. Não há ata das sessões: a data, 19 de junho de 325, é a que as atas de Calcedônia dão '
                 'ao símbolo e a que Mansi põe à frente dos cânones («no mês de Désio, no dia dezenove, o décimo '
                 'terceiro antes das calendas de julho»); o Concílio durou, segundo a tradição latina, até o fim de '
                 'agosto.',
    'simbolo-niceno-constantinopolitano': 'Símbolo de fé atribuído ao primeiro Concílio de Constantinopla, o segundo ecumênico, reunido em 381: retoma '
        'o de Niceia (325) e, contra os que negavam a divindade do Espírito Santo, confessa-o Senhor e vivificante, '
        'que procede do Pai e é adorado e glorificado com o Pai e o Filho. O Concílio de Calcedônia (451) o leu e o '
        'recebeu junto com o de Niceia. É o Credo rezado na Missa. Esta é a forma '
        'latina do Missal Romano, que difere do grego do concílio em alguns pontos: diz «Creio», no singular, onde o '
        'grego diz «Cremos»; tem «Deus de Deus», tirado do símbolo de Niceia; e diz que o Espírito Santo procede «do '
        'Pai e do Filho» (_Filioque_), palavras que o Ocidente latino acrescentou e que não estão no grego.',
    'simbolo-dos-apostolos': 'Símbolo de fé latino que a tradição atribui aos Apóstolos. Vem do símbolo do batismo da Igreja de Roma, o '
        'chamado antigo símbolo romano, cujos artigos já se reconhecem nos escritores dos séculos II e III e que se '
        'conhece por inteiro no século IV: em grego, numa carta de Marcelo de Ancira ao papa Júlio I, e em latim, no '
        'comentário de Rufino de Aquileia. A forma atual, mais longa (com «Criador do céu e da terra», «desceu aos '
        'infernos», «a comunhão dos santos» e «a vida eterna»), aparece inteira pela primeira vez no século VIII, num '
        'escrito de São Pirmínio, e, difundida pela liturgia do reino franco, tornou-se a forma recebida também em '
        'Roma. Confessa a fé no Pai criador; no Filho, concebido, morto, ressuscitado, que há de vir julgar os vivos '
        'e os mortos; e no Espírito Santo, na Igreja, no perdão dos pecados e na vida eterna. O Catecismo Romano '
        '(1566) o explica artigo por artigo.',
    'divini-cultus': 'Constituição apostólica de Pio XI, de 20 de dezembro de 1928, dia do seu jubileu de ouro '
                      'sacerdotal, vinte e cinco anos depois do _Motu proprio_ _Tra le sollecitudini_ de São Pio X: '
                      'o Papa lembra o laço entre a liturgia e a fé e manda promover o canto gregoriano e a música '
                      'sacra na formação do clero, no ofício coral, nas capelas musicais e nas _scholae_ de meninos; '
                      'trata do uso dos instrumentos e do órgão e pede que o canto gregoriano volte ao povo, para que '
                      'os fiéis participem mais ativamente do culto.',
    'providentissima-mater-ecclesia': 'Constituição apostólica de Bento XV, de 27 de maio de 1917, festa de Pentecostes, '
                                       'que promulga o Código de Direito Canônico: o Papa lembra como a Igreja sempre '
                                       'fez as suas leis, conta o trabalho de reuni-las num só código, começado por São '
                                       'Pio X em 1904, e determina que o Código obrigue a partir do Pentecostes de 1918. '
                                       'O Código, que as _Acta_ publicam em seguida, ficou de fora.',
    'divino-afflatu': 'Constituição apostólica de São Pio X, de 1º de novembro de 1911, festa de Todos os Santos, '
                       'sobre a nova disposição do Saltério no Breviário Romano: para que o clero volte a rezar o '
                       'Saltério inteiro a cada semana, sem que se perca o culto dos Santos nem cresça o peso do '
                       'Ofício, o Papa aprova uma nova distribuição dos Salmos e manda adotá-la a partir de 1º de '
                       'janeiro de 1913. As rubricas que as _Acta_ publicam em seguida (p. 639-651), com as normas '
                       'práticas da nova recitação, não fazem parte da constituição e ficaram de fora.',
    'comissao-biblica-genesis': 'Respostas da Pontifícia Comissão Bíblica, de 30 de junho de 1909, ratificadas no '
                                 'mesmo dia por São Pio X, que mandou publicá-las, sobre o caráter histórico dos três '
                                 'primeiros capítulos do Gênesis: oito dúvidas, cada uma com a sua resposta.',
    'constantinopla-i': 'Símbolo e cânones do Concílio de Constantinopla I, o segundo concílio ecumênico, reunido '
                         'pelo imperador Teodósio em 381 e encerrado em 9 de julho. Só bispos do Oriente tomaram '
                         'parte nele, mas a Igreja inteira o recebeu como ecumênico, sobretudo pelo seu Símbolo: '
                         'o de Niceia, ampliado contra os que negavam a divindade do Espírito Santo, que é Senhor '
                         'e vivificante, procede do Pai e com o Pai e o Filho é adorado e glorificado. O Símbolo '
                         'vem aqui na forma grega em que o Concílio de Calcedônia o leu, em 451, como a fé dos '
                         'cento e cinquenta Padres, sem o _Filioque_, que o Ocidente acrescentou depois. Seguem-se '
                         'a mensagem com que o Concílio enviou os cânones a Teodósio, pedindo-lhe que os '
                         'confirmasse, e os cânones: o 1 confirma a fé de Niceia e anatematiza as heresias do '
                         'tempo; o 2 manda que cada bispo se limite à sua circunscrição; o 3 dá ao bispo de '
                         'Constantinopla as prerrogativas de honra depois do bispo de Roma, «por ser ela a nova '
                         'Roma», cânon que a Sé Apostólica por muito tempo não aceitou; o 4 anula a ordenação de '
                         'Máximo, o Cínico. Os cânones 5 a 7, que as coleções gregas acrescentam e as latinas '
                         'antigas não têm, são posteriores: o 5 e o 6, provavelmente do sínodo reunido em '
                         'Constantinopla em 382; o 7, sobre o modo de receber os que vêm das heresias, de um texto '
                         'do século V. Ficam aqui, como nas edições.',
    'efeso': 'Os textos dogmáticos do Concílio de Éfeso, o terceiro ecumênico, reunido em 431 no pontificado de '
              'Celestino I, contra Nestório, bispo de Constantinopla, que recusava chamar Maria Mãe de Deus. Na sessão '
              'de 22 de junho (a ação I das edições), os bispos ouviram a segunda carta de Cirilo de Alexandria a '
              'Nestório, que explica o símbolo de Niceia: o Verbo uniu a si segundo a hipóstase uma carne animada de '
              'alma racional, e por isso a Virgem é Mãe de Deus; e a declararam, um a um, conforme à fé de Niceia. '
              'Ouviram também a terceira carta de Cirilo e do sínodo de Alexandria, com os doze anatematismos, que '
              'entrou nas atas sem voto próprio e que o Concílio de Constantinopla II, em 553, defendeu. No fim da '
              'mesma sessão, o Concílio depôs Nestório. Na sessão de 22 de julho (ação VI), proibiu apresentar outra '
              'fé além da de Niceia: é o decreto que as coleções de cânones contam como cânon 7. Ficaram de fora a '
              'carta de Nestório lida na mesma sessão, os votos e as assinaturas dos bispos, os textos que o '
              'decreto manda anexar (a exposição apresentada por Carísio e os dogmas de Nestório) e os outros cânones, de disciplina.',
    'officiorum-ac-munerum': 'Constituição apostólica de Leão XIII, de 25 de janeiro de 1897, sobre a proibição e a '
                              'censura dos livros: o Papa resume a vigilância da Igreja sobre os maus livros, dos '
                              'primeiros séculos às Regras do Concílio de Trento, e, a pedido de muitos Bispos, '
                              'ab-roga essas Regras e publica no lugar delas os _Decretos gerais_, mais brandos: os '
                              'livros proibidos, a licença de lê-los, a denúncia, a censura prévia, os deveres dos '
                              'editores e livreiros e as penas. Os _Decretos_ vieram à frente do novo Índice dos '
                              'livros proibidos, publicado em 1900, e valeram até o Código de Direito Canônico de 1917.',
    'quarto-abeunte-saeculo': 'Carta encíclica de Leão XIII, de 16 de julho de 1892, aos Bispos da Espanha, da Itália '
                               'e das duas Américas, no quarto centenário da descoberta da América: o Papa louva '
                               'Cristóvão Colombo e mostra, pelas palavras dele e da rainha Isabel, que o que o moveu '
                               'acima de tudo foi levar o Evangelho a novas terras; e manda celebrar no dia 12 de '
                               'outubro, ou no domingo seguinte, uma Missa solene da Santíssima Trindade.',
    'longinqua': 'Carta encíclica de Leão XIII aos arcebispos e bispos dos Estados Unidos, de 6 de janeiro de 1895, '
                  'festa da Epifania: o Papa recorda as origens católicas da América e o crescimento da Igreja no '
                  'país, que atribui também à liberdade que as leis lhe dão, mas adverte que não se deve tomar por '
                  'modelo a separação, à maneira americana, entre a ordem civil e a religiosa; fala da Universidade '
                  'Católica de Washington e da legação apostólica que acabava de criar, e dá normas sobre o '
                  'matrimônio, os deveres cívicos, as associações de operários, a imprensa católica e o apostolado '
                  'junto dos não católicos, dos índios e dos negros.',
    'litteras-a-vobis': 'Carta encíclica de Leão XIII aos arcebispos e bispos do Brasil, de 2 de julho de 1894, dois '
                         'anos depois de criadas a segunda província eclesiástica do país e quatro novas dioceses: o '
                         'Papa pede a boa formação do clero nos seminários e no Colégio Pio Latino-Americano, em Roma, '
                         'a reforma das ordens religiosas, o catecismo e as escolas católicas, as associações de '
                         'leigos e a imprensa católica, e que os católicos escolham bem os seus legisladores, '
                         'obedecendo à autoridade que governa a República.',
    'praestantia-scripturae': 'Motu proprio de São Pio X, de 18 de novembro de 1907: o Papa declara que todos estão '
                               'obrigados em consciência a submeter-se às sentenças da Pontifícia Comissão Bíblica, já '
                               'dadas ou futuras, como aos decretos doutrinais das Congregações aprovados pelo Papa; '
                               'confirma o decreto _Lamentabili_ e a encíclica _Pascendi_, com pena de excomunhão contra '
                               'quem defender os erros que eles condenam; e manda vigiar os mestres dos Seminários e os livros.',
    'vehementer-nos': 'Carta encíclica de São Pio X, de 11 de fevereiro de 1906, aos Bispos, ao clero e ao povo da '
                       'França, sobre a lei de separação entre a Igreja e o Estado, de 9 de dezembro de 1905: o Papa '
                       'mostra que a separação é falsa como princípio, que a lei rompe sem aviso a Concordata de 1801 e '
                       'contraria a constituição divina da Igreja, a sua liberdade e o seu direito de propriedade, e a '
                       'condena; aos católicos pede união, firmeza e confiança.',
    'graves-de-communi-re': 'Carta encíclica de Leão XIII, de 18 de janeiro de 1901, dez anos depois da _Rerum '
                             'Novarum_, sobre a democracia cristã: o Papa diz o que o nome pode e o que não pode '
                             'significar entre os católicos (não um partido nem uma forma de governo, mas a ação '
                             'cristã em favor do povo, sem desprezo das outras classes e em obediência às autoridades '
                             'legítimas), lembra que a questão social é antes de tudo moral e religiosa, louva as '
                             'obras de caridade, a esmola e as instituições de previdência, e pede a união dos '
                             'católicos sob a direção dos Bispos.',
    'testem-benevolentiae': 'Carta de Leão XIII ao cardeal James Gibbons, arcebispo de Baltimore, de 22 de janeiro de '
                             '1899, sobre as opiniões a que se deu o nome de «americanismo», nascidas da controvérsia em '
                             'torno da vida do padre Isaac Hecker: o Papa recusa que, para atrair os que estão '
                             'separados, a Igreja cale ou abrande pontos da doutrina; lembra que a disciplina se adapta '
                             'aos tempos, mas pelo juízo da Igreja, não dos particulares; e rejeita que se dispense o '
                             'magistério externo, que se ponham as virtudes naturais acima das sobrenaturais, que se '
                             'chamem «passivas» as virtudes evangélicas e que se desprezem os votos religiosos. No fim, '
                             'louva o que há de bom na nação americana e lembra que a Igreja é uma só, em toda parte.',
    'praeclara-gratulationis': 'Carta apostólica de Leão XIII, de 20 de junho de 1894, aos príncipes e povos de todo o '
                                'mundo, no fim do seu jubileu episcopal: o Papa chama à unidade da fé as Igrejas '
                                'orientais, os povos eslavos e os cristãos separados desde o século XVI; lembra aos '
                                'católicos que a Igreja é uma sociedade perfeita, livre diante do Estado, e os adverte '
                                'contra a maçonaria; e descreve os bens que a unidade traria à Igreja, à paz entre as '
                                'nações, à ordem dos Estados e à evangelização do mundo.',
    'au-milieu-des-sollicitudes': 'Carta encíclica de Leão XIII, de 16 de fevereiro de 1892, aos católicos da França, '
                                   'escrita em francês: diante das leis hostis à religião, o Papa pede que deixem de lado '
                                   'as divergências políticas e aceitem a República como o poder constituído (o chamado '
                                   '_ralliement_), distinguindo entre os poderes constituídos, que se devem respeitar, '
                                   'e a legislação, que se deve combater por todos os meios legais quando é contrária à '
                                   'religião; fala ainda da Concordata e rejeita a separação entre a Igreja e o Estado.',
    'sapientiae-christianae': 'Carta encíclica de Leão XIII, de 10 de janeiro de 1890, sobre os principais deveres dos '
                               'cidadãos cristãos: o Papa mostra que a vida e as instituições dos povos precisam voltar '
                               'aos preceitos da sabedoria cristã e que o amor da Igreja deve ter a primazia sobre o amor '
                               'da pátria; trata da profissão pública da fé, da união dos ânimos e da obediência ao '
                               'Romano Pontífice e aos Bispos, das relações entre a Igreja e o Estado, da prudência que '
                               'convém aos católicos na vida pública (nem a covardia, nem a imprudência) e da caridade, e '
                               'termina exortando os pais à educação cristã dos filhos.',
    'quamquam-pluries': 'Carta encíclica de Leão XIII, de 15 de agosto de 1889, sobre a devoção a São José: diante '
                         'dos males do tempo, o Papa manda rezar o Rosário durante todo o mês de outubro e pede que '
                         'se implore também o castíssimo Esposo da Virgem, e mostra por que São José é o padroeiro '
                         'da Igreja (esposo de Maria e pai, como se julgava, de Jesus; guarda da família de Nazaré; '
                         'figura do antigo José no Egito), modelo dos pais de família, dos esposos, das virgens e '
                         'sobretudo dos operários e dos pobres. Manda juntar ao Rosário, em outubro, a oração a São '
                         'José, com indulgência, e recomenda o mês de março e a festa de 19 de março.',
    'supremi-apostolatus-officio': 'Carta encíclica de Leão XIII aos patriarcas, primazes, arcebispos e bispos do orbe '
                                    'católico, de 1º de setembro de 1883, a primeira das encíclicas do Papa sobre o '
                                    'Rosário: pede a Maria, nas tribulações da Igreja, o auxílio que os Pontífices e os '
                                    'fiéis sempre buscaram nela, recorda as vitórias atribuídas ao Rosário (contra os '
                                    'albigenses, em Lepanto, em Temesvar e em Corfu) e manda que todo o mês de outubro '
                                    'seja dedicado a ele, com o Rosário rezado em público nas igrejas e as indulgências '
                                    'que concede.',
    'diuturnum': 'Carta encíclica de Leão XIII, de 29 de junho de 1881, sobre a origem do poder civil, escrita '
                  'quando as sedições crescem e os governantes da Europa sofrem atentados: o Papa mostra que o '
                  'poder vem de Deus, seja qual for o modo de escolher quem o exerce, e não do consenso ou do pacto '
                  'do povo; que por isso se obedece por consciência, e não só por medo, até o ponto em que se manda '
                  'o que repugna à lei de Deus; e que a Igreja, que sempre ensinou essa doutrina, é a melhor '
                  'defesa dos governantes e dos povos. Condena, de passagem, as doutrinas surgidas da Reforma e do '
                  'século XVIII, de que nasceram o comunismo, o socialismo e o niilismo.',
    'quod-apostolici-muneris': 'Carta encíclica de Leão XIII aos patriarcas, primazes, arcebispos e bispos do orbe '
                                'católico, de 28 de dezembro de 1878, a primeira do Papa sobre o socialismo: denuncia a '
                                'seita dos socialistas, comunistas e niilistas, que quer derrubar a sociedade civil, a '
                                'família e a propriedade, e mostra a origem desses erros; expõe a doutrina da Igreja '
                                'sobre a autoridade, a família, a propriedade e o cuidado dos pobres, como remédio; e '
                                'pede aos bispos que a ensinem e que favoreçam as associações de operários.',
    'tuas-libenter': 'Carta de Pio IX a Gregório, arcebispo de Munique e Frisinga, de 21 de dezembro de 1863, sobre o '
                      'Congresso de teólogos e doutos católicos da Alemanha reunido em Munique em setembro: o Papa '
                      'estranha que se convoque, sem a autoridade da Igreja, uma assembleia sobre a doutrina, '
                      'recorda a condenação de escritores alemães e a falsa opinião contra a escola e os grandes '
                      'Doutores, louva o Congresso por rejeitar a distinção entre o filósofo e a filosofia e ensina '
                      'que a submissão devida à Igreja não se limita aos dogmas definidos, mas alcança o magistério '
                      'ordinário, as decisões das Congregações pontifícias e o que os teólogos católicos têm por '
                      'certo.',
    'quanto-conficiamur': 'Carta encíclica de Pio IX aos cardeais, arcebispos e bispos da Itália, de 10 de agosto de '
                           '1863: o Papa lamenta a guerra movida à Igreja pelo Governo Subalpino e louva os bispos '
                           'perseguidos, o clero fiel, as virgens consagradas e os povos; repreende o erro dos que '
                           'julgam que também se salva quem vive fora da fé (ensina que a ignorância invencível não '
                           'é punida, mas que fora da Igreja ninguém se salva); condena o amor desenfreado das '
                           'riquezas e as sociedades de clérigos rebeldes; e pede aos bispos que ensinem o povo e '
                           'que se reze pela Igreja.',
    'singulari-nos': 'Carta encíclica de Gregório XVI a todos os bispos, de 25 de junho de 1834, contra os erros de '
                      'Lamennais. O Papa recorda que, depois da _Mirari vos_ (1832), o sacerdote francês prometera '
                      'seguir a doutrina ali ensinada, e que logo publicou o livro _Paroles d\'un croyant_. Por '
                      'ele, diz a carta, a palavra de Deus é torcida para soltar os povos da obediência aos '
                      'príncipes e provocar sedições; o Papa condena o livro como falso, escandaloso e errôneo, '
                      'pede aos bispos que combatam a sua difusão, e termina rogando a Deus que o autor volte à Igreja.',
    'providas-romanorum': 'Constituição apostólica de Bento XIV a todos os fiéis, de 18 de março de 1751, sobre a '
                           'maçonaria. O Papa transcreve a bula _In eminenti_, de Clemente XII (1738), que condenou '
                           'as sociedades chamadas _de’ Liberi Muratori_ ou _des Francs Macons_ e proibiu aos fiéis, sob '
                           'pena de excomunhão, entrar nelas; responde aos que diziam que a pena não valia, por falta '
                           'da confirmação do sucessor; confirma a bula; dá cinco razões da condenação (a mistura de '
                           'religiões, o segredo, o juramento, a oposição às leis civis e canônicas, a má fama) e '
                           'invoca o auxílio dos príncipes.',
    'quod-aliquantum': 'Breve de Pio VI, de 10 de março de 1791, ao cardeal de La Rochefoucauld, ao arcebispo de Aix e '
                        'aos demais bispos deputados da Assembleia Nacional francesa, em resposta à carta que lhe '
                        'enviaram em 10 de outubro de 1790. O Papa examina a Constituição Civil do Clero e os decretos '
                        'em que se apoia: a liberdade e a igualdade postas como direito natural, a abolição do primado '
                        'pontifício, a supressão e a nova divisão das dioceses, a eleição dos bispos pelo povo, os '
                        'vigários que tiram a jurisdição ao bispo, a tomada dos bens da Igreja, a supressão das ordens '
                        'religiosas e dos votos solenes e o juramento exigido ao clero. Cada ponto vem apoiado em '
                        'Padres, concílios e papas; no fim, exorta os bispos à concórdia e à firmeza e lhes pede que '
                        'digam o que se poderia fazer para a conciliação dos ânimos.',
    'trento-sessao-14': 'Doutrina e cânones da Sessão XIV do Concílio de Trento, celebrada em 25 de novembro de 1551, no pontificado de Júlio III, sobre os sacramentos da penitência e da extrema-unção. A penitência é o sacramento instituído por Cristo para os que caem depois do batismo; ensina-se a sua diferença do batismo, as suas partes (contrição, confissão e satisfação), a confissão íntegra dos pecados mortais com as circunstâncias, o ministro e a absolvição, a reserva dos casos e a necessidade e o valor da satisfação; segue-se a extrema-unção, com a sua instituição em Tg 5,14-15, o seu efeito, o seu ministro e o tempo de dá-la. Terminam quinze cânones sobre a penitência e quatro sobre a extrema-unção, com anátema. Fica de fora o decreto de reforma da mesma sessão.',
    'trento-sessao-21': 'Doutrina e cânones da Sessão XXI do Concílio de Trento, celebrada em 16 de julho de 1562, no pontificado de Pio IV, sobre a comunhão sob as duas espécies e a das crianças. Nenhum preceito divino obriga os leigos e os clérigos que não celebram a receber as duas espécies; a Igreja tem poder, salva a substância dos sacramentos, de mudar o seu uso, e aprovou a comunhão sob uma só espécie; sob qualquer delas se recebe Cristo todo e íntegro; e as crianças sem uso da razão não estão obrigadas à comunhão. Seguem quatro cânones com anátema e o parágrafo em que o Concílio reserva para outro tempo dois artigos sobre o uso do cálice. Fica de fora o decreto de reforma da mesma sessão.',
    'trento-sessao-23': 'Doutrina e cânones da Sessão XXIII do Concílio de Trento, celebrada em 15 de julho de 1563, '
                         'no pontificado de Pio IV, sobre o sacramento da Ordem. Contra os que só reconheciam o '
                         'ministério da pregação, o Concílio ensina que há na Nova Lei um sacerdócio visível, com o '
                         'poder de consagrar e de perdoar os pecados; que há sete ordens; que a Ordem é verdadeiro '
                         'sacramento, que dá a graça e imprime caráter; e que a hierarquia, com os bispos postos pelo '
                         'Espírito Santo no lugar dos Apóstolos, é de instituição divina e não depende do consentimento '
                         'do povo nem do poder civil. Seguem oito cânones com anátema. Fica de fora o decreto de '
                         'reforma da mesma sessão.',
    'trento-sessao-24': 'Doutrina, cânones e o decreto _Tametsi_ da Sessão XXIV do Concílio de Trento, celebrada em 11 '
                         'de novembro de 1563, no pontificado de Pio IV, sobre o sacramento do Matrimônio. A doutrina '
                         'ensina a unidade e a indissolubilidade do vínculo, desde Adão e por palavra de Cristo, e que '
                         'a graça que o aperfeiçoa foi merecida por Cristo, de modo que o matrimônio se conta entre os '
                         'sacramentos da Nova Lei. Seguem doze cânones com anátema, sobre o sacramento, a poligamia, os '
                         'impedimentos, a dissolução do vínculo, a separação, o celibato e a virgindade, e a competência '
                         'da Igreja. O _Tametsi_, primeiro capítulo do decreto de reforma do matrimônio, manda que o '
                         'matrimônio se contraia diante do pároco e de duas ou três testemunhas, depois de anunciado '
                         'na igreja, sob pena de nulidade. Ficam de fora os outros capítulos desse decreto e o decreto '
                         'geral de reforma da sessão.',
    'trento-sessao-25': 'Três decretos da Sessão XXV, a última do Concílio de Trento, celebrada em 3 e 4 de dezembro '
                         'de 1563, no pontificado de Pio IV. O decreto sobre o purgatório manda ensinar que há '
                         'purgatório e que as almas ali detidas são ajudadas pelos sufrágios dos fiéis, sobretudo '
                         'pelo sacrifício do altar, e tirar da pregação as questões sutis, as incertas e o lucro '
                         'torpe. O decreto sobre os santos ensina a invocação dos santos, a veneração das relíquias '
                         'e as imagens, cuja honra se refere aos protótipos, e manda corrigir os abusos. O decreto '
                         'sobre as indulgências, da continuação da sessão, afirma o poder que Cristo deu à Igreja '
                         'de conferi-las e manda abolir os lucros ilícitos. Ficam de fora o decreto de reforma dos '
                         'regulares e das monjas e, da continuação, os decretos sobre os alimentos e os jejuns, '
                         'sobre o índice dos livros, o catecismo, o breviário e o missal, e os que encerram o '
                         'Concílio.',
    'in-eminenti': 'Constituição apostólica de Clemente XII a todos os fiéis, de 28 de abril de 1738, a primeira '
    'condenação da maçonaria: o Papa condena e proíbe as sociedades chamadas _de liberi Muratori_ ou _Francs Massons_, '
    'pelos danos que trazem ao Estado e às almas e pelo segredo e juramento que exigem; manda, sob pena de excomunhão '
    'reservada à Sé Apostólica, que nenhum fiel entre nelas, as favoreça ou nelas tome parte, e manda aos bispos e aos '
    'inquisidores que procedam contra os transgressores.',
    'cum-occasione': 'Constituição apostólica de Inocêncio X, de 31 de maio de 1653, que declara e define cinco '
                      'proposições tiradas do _Augustinus_, de Cornélio Jansênio, bispo de Ypres, livro que dera '
                      'origem a uma grande controvérsia, sobretudo na França; numerosos bispos franceses haviam '
                      'pedido ao Papa uma sentença. Ele as examina com cardeais e teólogos e as condena: a primeira (preceitos '
                      'impossíveis aos justos) como temerária, ímpia, blasfema, condenada com anátema e herética; a '
                      'segunda (à graça interior nunca se resiste) e a terceira (basta a liberdade da coação) como '
                      'heréticas; a quarta (o erro dos semipelagianos) como falsa e herética; e a quinta (Cristo '
                      'não teria morrido por todos) como falsa, temerária e escandalosa, e como herética se '
                      'entendida no sentido de que Cristo morreu só pelos predestinados. Proíbe pensar, ensinar '
                      'ou pregar de outro modo e declara que não aprova as outras opiniões do livro.',
    'quo-primum': 'Bula de São Pio V, de 14 de julho de 1570, que promulga o Missal Romano reformado por decreto do '
                   'concílio de Trento. O Papa conta como mandou editar o catecismo e o breviário e, por fim, o '
                   'missal, restituído por homens doutos à norma dos santos Padres; manda que se use em toda a '
                   'Igreja, em lugar de todos os outros, salvo os que tenham mais de duzentos anos de uso ou a '
                   'aprovação da Sé Apostólica; proíbe acrescentar, tirar ou mudar coisa alguma no missal e '
                   'declara que ninguém será obrigado a deixá-lo; e regula a sua impressão, que só se faz com '
                   'licença e conferida com o exemplar de Roma.',
    'regnans-in-excelsis': 'Bula de São Pio V, de 25 de fevereiro de 1570, contra Isabel I, rainha da Inglaterra: o Papa '
    'lembra que ela usurpou o governo da Igreja no reino, repôs a heresia e perseguiu os católicos; declara-a herética e '
    'excomungada, priva-a do pretenso direito ao reino e absolve os súditos do juramento de fidelidade, proibindo-os de '
    'lhe obedecer sob pena do mesmo anátema.',
    'ex-quo-singulari': 'Constituição apostólica de Bento XIV, de 11 de julho de 1742, sobre os ritos chineses. O Papa '
                         'conta a longa controvérsia entre os missionários da China sobre as cerimônias em honra de '
                         'Confúcio e dos antepassados e sobre o nome de Deus em chinês, e transcreve a constituição '
                         '_Ex illa die_ de Clemente XI (1715), que as proibiu e mandou os missionários jurar '
                         'obediência a ela; reprova e anula as oito Permissões que o legado Mezzabarba publicou em '
                         '1721 para suavizar a proibição, confirma a constituição de Clemente XI, manda que ninguém use '
                         'as Permissões nem as interprete de outro modo, e prescreve nova fórmula do juramento, que todos '
                         'os missionários, religiosos ou seculares, devem prestar.',
    'profissao-de-miguel-paleologo': 'Profissão de fé do imperador bizantino Miguel VIII Paleólogo, enviada ao Papa Gregório X e lida na sessão '
        'IV do Concílio de Lyon II, a 6 de julho de 1274, como condição da união das Igrejas grega e latina. Segue a '
        'fórmula que Clemente IV propusera ao imperador em 1267: a Trindade, com o Espírito Santo que procede «do Pai '
        'e do Filho»; a encarnação, a paixão e a ressurreição de Cristo; a Igreja, o batismo e a ressurreição da '
        'carne; o purgatório, a sorte das almas logo depois da morte e o juízo; os sete sacramentos; e o sumo e pleno '
        'primado da Igreja Romana, a que todas as igrejas estão sujeitas. No fim, o imperador aceita a profissão e o '
        'primado e pede que a Igreja grega possa dizer o Símbolo como o dizia antes do cisma e guardar os seus ritos.',
    'eius-exemplo': 'Carta de Inocêncio III ao arcebispo e aos sufragâneos de Tarragona, de 18 de dezembro de 1208, sobre Durando '
        'de Huesca e os seus companheiros, valdenses que voltavam à Igreja. O Papa os recebeu, ouviu a sua fé e lhes '
        'fez jurar uma profissão: a Trindade e a encarnação; a Igreja una, fora da qual ninguém se salva; os '
        'sacramentos, válidos ainda que o ministro seja pecador, e a eucaristia, que só o sacerdote ordenado por um '
        'bispo pode consagrar; a licitude do matrimônio e do juramento; os sufrágios pelos defuntos; e a pregação '
        'com licença dos prelados. Segue o propósito de vida dos irmãos (pobreza, oração, estudo e disputa contra os '
        'erros) e a ordem aos prelados de os reconciliar com a Igreja. Repetida, com variantes, em 1210, tornou-se a '
        'fórmula prescrita aos valdenses que voltavam.',
    'apostolici-regiminis': 'Bula de Leão X, aprovada pelo Concílio de Latrão V na sessão VIII, de 19 de dezembro de '
                             '1513, contra os que ensinavam, ao menos segundo a filosofia, que a alma racional é '
                             'mortal ou uma só em todos os homens. O concílio os condena, define que a alma é, por si e '
                             'essencialmente, a forma do corpo humano, como em Vienne, e também imortal e multiplicada '
                             'segundo os corpos, e declara falsa toda afirmação contrária à verdade da fé, porque a '
                             'verdade não contradiz a verdade. Manda os filósofos que ensinam nas universidades '
                             'refutarem os argumentos contrários à fé, e limita a cinco anos, para os clérigos em ordens '
                             'sacras, os estudos de filosofia e de poesia sem teologia ou direito canônico.',
    'fidei-catholicae': 'Constituição de Clemente V, publicada na sessão III do Concílio de Vienne, o décimo quinto '
                         'ecumênico, em 6 de maio de 1312, e depois incluída nas _Clementinae_. Confessa que o Filho de '
                         'Deus assumiu um corpo passível e uma alma racional que o informa, e que, já morto, quis ter o '
                         'lado traspassado pela lança, de onde nasce a Igreja, como Eva do lado de Adão; reprova a '
                         'doutrina que nega que a alma racional é, por si e essencialmente, a forma do corpo humano, '
                         'e manda tratar como herege quem a sustentar com pertinácia; ensina um só batismo, remédio '
                         'perfeito para adultos e crianças, e escolhe, entre duas opiniões dos teólogos, a que diz que '
                         'o batismo confere também às crianças a graça e as virtudes. A definição sobre a alma foi '
                         'retomada pelo Concílio de Latrão V.',
    'formula-de-hormisdas': 'Profissão de fé que o papa São Hormisdas mandou assinar, a partir de 515, aos bispos do '
                             'Oriente que voltavam da separação de Roma aberta pelo cisma de Acácio (484-519), e que '
                             'muitos deles subscreveram em 519, com o patriarca João de Constantinopla. '
                             'O texto aqui é o da forma que Roma mandou à Espanha em 517. '
                             'Quem assina recebe a regra da reta fé e os concílios, condena Nestório, Êutiques, '
                             'Acácio e os seus seguidores, aprova as cartas de São Leão e promete a comunhão com a Sé '
                             'Apostólica, na qual diz estar a solidez íntegra da religião cristã, porque nela a '
                             'religião católica sempre se conservou sem mancha. O Concílio de Constantinopla IV a '
                             'recebeu em 869, e o Vaticano I a cita na _Pastor aeternus_.',
    'constantinopla-ii': 'Anátemas do Concílio de Constantinopla II, o quinto ecumênico, reunido pelo imperador '
                          'Justiniano em 553 e confirmado pelo papa Vigílio, votados na sessão (_collatio_) VIII, em 2 de '
                          'junho. O Concílio condena os Três Capítulos (Teodoro de Mopsuéstia, os escritos de Teodoreto '
                          'contra Cirilo e a carta de Ibas a Máris) e, nos catorze anátemas, resume a fé de Calcedônia '
                          'lida à luz de Cirilo: um só Deus em três hipóstases; os dois nascimentos do Verbo; a união '
                          'segundo a hipóstase, e não por graça, por afeto ou por homonímia; a Virgem Maria, verdadeira '
                          'Mãe de Deus; um só Cristo, em duas naturezas; uma só adoração; o crucificado, um da '
                          'Trindade; e a condenação dos hereges e dos Três Capítulos. Entram a conclusão da sentença, '
                          'que os anuncia, os catorze anátemas e o fecho; ficam de fora o resto da sentença, as '
                          'assinaturas e o grego, que só sobrevive nos anátemas e no fecho.',
    'constantinopla-iii': 'Definição de fé (_horos_) do Concílio de Constantinopla III, o sexto ecumênico, reunido de '
                           '680 a 681 pelo imperador Constantino IV e aprovada na ação XVIII, em 16 de setembro de 681. '
                           'Depois de recordar os cinco concílios anteriores e de transcrever os Símbolos de Niceia e de '
                           'Constantinopla, o Concílio condena Teodoro de Faran, Sérgio, Pirro, Paulo, Pedro, Ciro, '
                           'Macário, Estêvão e o papa Honório, que ensinaram uma só vontade e uma só operação em Cristo, '
                           'acolhe as cartas do papa Agatão e do seu sínodo romano, e define que há em Cristo duas '
                           'vontades naturais e duas operações naturais, sem divisão, sem mudança, sem partição e sem '
                           'confusão, a vontade humana seguindo sempre, sem resistir, a vontade divina e onipotente. '
                           'Fecha proibindo qualquer outra fé, com as penas dos que a propuserem. Ficam de fora a '
                           'versão latina, a aclamação do imperador que a precede e as assinaturas.',
    'exultate-deo': 'Bula de Eugênio IV, de 22 de novembro de 1439, promulgada em sessão pública do Concílio de '
                     'Florença, que selou a união da Igreja armênia com a Igreja Romana, pouco depois da dos gregos '
                     '(_Laetentur Caeli_, 6 de julho de 1439). Aos oradores do patriarca dos armênios a Igreja '
                     'Romana entrega, num breve compêndio, a fé que professa: o Símbolo com o _Filioque_, a '
                     'definição de Calcedônia sobre as duas naturezas de Cristo e a de Constantinopla III sobre as '
                     'suas duas vontades e operações, a veneração de São Leão e dos concílios universais, a '
                     'doutrina dos sete sacramentos (o chamado «decreto para os armênios»), o Símbolo de Atanásio, a '
                     'união dos gregos e o dia das festas da Anunciação, de São João Batista, do Natal, da '
                     'Circuncisão, da Epifania e da Apresentação. Os oradores a aceitam em nome do patriarca e de '
                     'todos os armênios. A união não teve efeito duradouro.',
    'cum-praeexcelsa': 'Constituição de Sisto IV, de 27 de fevereiro de 1477 (1476 no ano da Encarnação, que '
                        'começava em 25 de março), que aprova a missa e o ofício da Conceição da Virgem Maria, '
                        'compostos por Leonardo de Nogarolis, notário do Papa, e concede aos fiéis que os celebrarem '
                        'ou lhes assistirem, no dia da festa e durante a sua oitava, a mesma indulgência da festa do '
                        'Corpo de Cristo. O Papa louva a Deus pela admirável conceição da Virgem imaculada, que a '
                        'providência preparou desde a eternidade para morada do seu Unigênito. A constituição '
                        'aprova um culto e o enriquece de indulgências; não define a doutrina.',
    'clemente-romano-aos-corintios': 'Carta da Igreja de Roma à Igreja de Corinto, escrita em grego por volta do ano 96, '
                                      'atribuída desde a Antiguidade a São Clemente, bispo de Roma; a carta não nomeia '
                                      'o autor e fala em nome da Igreja de Roma. Os '
                                      'coríntios tinham deposto alguns presbíteros que serviam bem; Roma intervém sem ter '
                                      'sido chamada, exorta à concórdia e à humildade com exemplos da Escritura, da '
                                      'natureza e dos mártires, lembra que os apóstolos constituíram bispos e diáconos e '
                                      'estabeleceram a continuidade do ministério (caps. 42-44), manda que os autores '
                                      'da sedição se submetam aos presbíteros e termina com uma longa oração, que pede '
                                      'também pelos governantes (caps. 59-61).',
    'erros-de-abelardo': 'Duas cartas de Inocêncio II, de julho de 1140, e a lista dos 19 capítulos de erros de Pedro '
                          'Abelardo, depois do Concílio de Sens. Na _Testante Apostolo_, escrita aos arcebispos de Sens '
                          'e de Reims, aos seus sufragâneos e a Bernardo de Claraval, o Papa lembra como a Igreja '
                          'sempre condenou as heresias e, ouvido o colégio dos cardeais, condena os capítulos que lhe '
                          'foram enviados, com todos os ensinamentos de Abelardo, a quem impõe perpétuo silêncio. Na '
                          'segunda carta, manda encerrar Abelardo e Arnaldo de Bréscia em lugares religiosos e queimar '
                          'os seus livros. Os capítulos são os que Bernardo delatou a Roma: a Trindade (o Pai como '
                          'plena potência, o Espírito Santo como alma do mundo), a redenção, o pecado original, o livre-'
                          'arbítrio, o poder das chaves, entre outros.',
    'ad-abolendam': 'Decretal de Lúcio III, do Concílio de Verona, em novembro de 1184, com a presença do imperador '
                     'Frederico I. O Papa condena toda heresia, em especial os cátaros, os patarinos, os humilhados, os '
                     'Pobres de Lyon, os passaginos, os josefinos e os arnaldistas; proíbe pregar sem missão da Sé '
                     'Apostólica ou do bispo; entrega os clérigos hereges e os leigos relapsos ao braço secular; manda '
                     'os bispos visitar as dioceses suspeitas, ouvir os acusados e fazê-los jurar; e obriga os '
                     'governantes das cidades a ajudar a Igreja, sob pena de perder as honras e de excomunhão.',
    'ad-nostrum-qui': 'Constituição de Clemente V, publicada na sessão III do Concílio de Vienne, o décimo quinto '
                      'ecumênico, em 6 de maio de 1312, e depois incluída nas _Clementinae_. Condena a seita dos '
                      'begardos e das beguinas da Alemanha e oito dos seus erros, que dizem respeito ao estado de '
                      'perfeição nesta vida (a impecabilidade, a dispensa do jejum, da oração, da obediência e das '
                      'virtudes, a bem-aventurança já nesta vida, a reverência à Eucaristia), proíbe sustentá-los e '
                      'manda os bispos e os inquisidores agirem contra eles.',
    'in-agro-dominico': 'Bula de João XXII, de 27 de março de 1329, que condena vinte e oito proposições tiradas das '
                        'obras e da pregação de Mestre Eckhart, frade pregador. A bula conta como se apurou o caso (a '
                        'inquirição do arcebispo de Colônia, renovada na Cúria), transcreve os vinte e seis artigos e '
                        'os dois que lhes foram objetados depois, e distingue: os quinze primeiros e os dois últimos '
                        'são condenados como heréticos; os outros onze, como mal-soantes, temerários e suspeitos de '
                        'heresia; e anuncia que Eckhart, ao fim da vida, revogou o que pudesse ter sentido herético '
                        'e se submeteu à Sé Apostólica.',
    'cartago-418': 'Cânones do concílio plenário da África, reunido em Cartago a 1º de maio de 418, com o bispo '
                    'Aurélio, contra a heresia de Pelágio e de Celéstio. São oito: Adão não foi feito mortal, e '
                    'morreu por causa do pecado; as crianças são batizadas para a remissão dos pecados, porque '
                    'trazem de Adão o pecado original; e a graça de Deus não é só perdão dos pecados passados, nem '
                    'só a luz que mostra o que fazer, nem só facilidade para o que se poderia cumprir sem ela, mas '
                    'ajuda para não pecar, amor e força para cumprir o que se conhece. Os três últimos dizem que os '
                    'santos, quando rezam «perdoa-nos as nossas dívidas», dizem com verdade, e não só por '
                    'humildade, que têm pecado. A Sé Apostólica abraçou os cânones sobre a graça, como mostra o '
                    '_Indiculus_. Entram aqui o cabeçalho e os oito cânones; ficam de fora o cânon sobre os '
                    'donatistas e os de disciplina.',
    'indiculus': 'Coletânea de testemunhos da Sé Apostólica e dos concílios africanos sobre a graça, composta em '
                  'Roma por volta de 435-442, no tempo da controvérsia com os adversários de Santo Agostinho, e '
                  'atribuída desde a Idade Média ao papa Celestino I, de quem não é: é obra de um particular, '
                  'provavelmente Próspero de Aquitânia. Não é ato de papa nem de concílio, mas a Igreja a tem '
                  'por testemunho antigo da doutrina romana. Depois de um prefácio, dez sentenças, cada uma com o '
                  'seu título: que Adão feriu todos os homens e só a graça salva; que ninguém é bom por si '
                  'mesmo; que sem a ajuda contínua da graça não vencemos as ciladas do diabo; que é por Cristo que '
                  'se usa bem do livre-arbítrio; que todos os méritos dos santos são dons de Deus; que a graça '
                  'não só perdoa, mas ajuda a não pecar e a cumprir a lei (aqui estão os cânones 3 a 5 do concílio '
                  'de Cartago, de 418); que as orações da Igreja ressoam a graça, de onde vem o princípio «a lei '
                  'da oração estabeleça a lei da fé»; que os exorcismos do batismo a atestam; e que as questões '
                  'mais profundas nem se desprezam nem se afirmam por inteiro.',
    'latrao-649': 'Declaração de fé e vinte cânones do sínodo reunido na basílica de Latrão, em Roma, de 5 a 31 de '
                   'outubro de 649, sob o papa Martinho I, a que assistiram cerca de cento e cinco bispos, sobretudo '
                   'do Ocidente, sob a influência de Máximo, o Confessor. Contra a Ékthesis do imperador '
                   'Heráclio (638) e o Týpos de Constante II (648), que mandavam calar-se sobre as vontades e as '
                   'operações de Cristo, o sínodo declara que o mesmo Cristo, um só em duas naturezas, tem duas vontades '
                   'naturais e duas operações naturais, a divina e a humana. Os cânones 1 a 9 recolhem a fé trinitária '
                   'e cristológica de Éfeso e de Calcedônia; os 10 a 16 condenam as fórmulas monotelitas, entre elas '
                   '«divino-viril» tomada como uma só operação; o 17 acolhe tudo o que os cinco concílios ecumênicos e '
                   'os Padres ensinaram; o 18 lista os hereges condenados, entre os quais Sérgio, Ciro, Pirro e Paulo, '
                   'o Týpos e a Ékthesis; o 19 e o 20 condenam quem calunia os Padres ou muda os seus marcos. Seguem a '
                   'exortação final e a subscrição de Martinho I. Os cânones '
                   'foram depois recebidos pelo papa Agatão. As atas foram redigidas em latim e traduzidas ao '
                   'grego; as outras sessões e as subscrições dos bispos ficam de fora.',
    'pelagio-humani-generis': 'Carta do papa Pelágio I ao rei franco Childeberto I, de 557, conhecida pelas palavras '
                               'iniciais, «Humani generis». Pelágio fora acusado, na Gália, de ter abandonado o '
                               'Concílio de Calcedônia ao aceitar a condenação dos Três Capítulos, em 553. O legado '
                               'do rei, Rufino, pediu-lhe que declarasse guardar o Tomo de Leão Magno ou enviasse a '
                               'sua própria profissão de fé; o Papa faz as duas coisas. Segue a profissão: a '
                               'Trindade, três pessoas ou subsistências de uma só essência; a encarnação, em que a '
                               'carne nunca existiu antes de ser a do Verbo, nascida da Virgem, que por isso é '
                               'Mãe de Deus, de duas e em duas naturezas, sem divisão nem confusão; a paixão, a '
                               'ressurreição e a ascensão; e a ressurreição de todos os homens, o prêmio dos '
                               'justos e o fogo eterno dos iníquos. A carta termina com o pedido de que o rei vigie '
                               'a Gália contra os que semeiam escândalos. Não traz data no fim.',
    'tomus-damasi': 'Confissão de fé do sínodo romano reunido sob o papa Dâmaso, que a tradição data de 382 e '
                     'chama «Tomo de Dâmaso», enviada a Paulino, bispo de Antioquia. Depois de lembrar que os '
                     'bispos de Roma acrescentaram ao símbolo de Niceia o que toca ao Espírito Santo, anatematiza, em '
                     'vinte e quatro artigos, os erros sobre a Trindade e a encarnação: Sabélio, Ário e Eunômio, os '
                     'macedonianos, Fotino, os que negam a alma humana de Cristo. Confessa o Filho e o Espírito Santo eternos e consubstanciais '
                     'ao Pai, com uma só divindade, poder e glória, e conclui que somos batizados só no nome do Pai, do '
                     'Filho e do Espírito Santo. Tem também, no artigo IX, uma regra de disciplina sobre os que mudam '
                     'de Igreja.',
    'toledo-xi': 'Proêmio e profissão de fé do XI Concílio de Toledo, reunido em 7 de novembro de 675, sob o rei '
                  'Vamba, com dezessete bispos da província de Cartagena. Os bispos contam que, depois de tantos anos '
                  'sem concílios, quiseram começar pela pureza da fé, cada um expondo-a à sua vez durante três dias. '
                  'A profissão confessa a Trindade, um só Deus de uma só substância, com o Pai sem origem, o Filho '
                  'gerado antes dos séculos e o Espírito que procede do Pai e do Filho; a unidade da natureza e a '
                  'distinção das pessoas pelas relações; e a encarnação do Filho, uma só pessoa em duas naturezas, '
                  'a ressurreição da carne, o juízo e o reino. Ficam de fora os dezesseis capítulos de disciplina '
                  'que vêm depois.',
    'toledo-i': 'A regra de fé atribuída ao primeiro Concílio de Toledo (400), dos bispos da Espanha reunidos contra os '
                 'priscilianistas, na redação que a tradição ligou a uma carta do papa Leão Magno (447): a profissão '
                 'da Trindade, da encarnação, da ressurreição e da criação da alma, seguida de dezoito anátemas '
                 'contra os erros de Prisciliano (o modalismo, o dualismo, o fatalismo dos astros, o desprezo do '
                 'matrimônio e das carnes). É concílio regional, mas a Igreja o guardou como testemunho da fé hispânica.',
    'constantinopla-543': 'Anatematismos contra Orígenes, que concluem o tratado do imperador Justiniano ao patriarca '
                           'Menas, promulgados pelo sínodo permanente de Constantinopla em 543 e subscritos, ao que '
                           'parece, também pelo papa Vigílio. Contra as teses origenistas que os monges da '
                           'Palestina denunciaram, o texto condena a preexistência das almas e a da alma de Cristo, '
                           'a formação do corpo de Cristo antes da união, o Verbo feito semelhante aos anjos, os '
                           'corpos esféricos na ressurreição, os astros como potências racionais, a nova crucifixão '
                           'de Cristo pelos demônios, o poder de Deus limitado e o fim do castigo dos demônios e dos '
                           'ímpios. Não são cânones do V Concílio ecumênico (553), embora seja costume associá-los '
                           'a ele, e a sua autoridade é discutida.',
    'quiercy-853': 'Os quatro capítulos que o sínodo de Quiercy (Quierzy-sur-Oise), reunido por Hincmar de '
                            'Reims e pelo rei Carlos, o Calvo, em 853, estabeleceu contra as teses do monge Godescalco '
                            'de Orbais: uma só predestinação de Deus, que é ou dom da graça ou retribuição da justiça; o '
                            'livre-arbítrio perdido em Adão e recuperado por Cristo; a vontade de Deus de que todos os '
                            'homens se salvem; e a paixão de Cristo por todos, ainda que nem todos sejam remidos. Foi um '
                            'sínodo regional dos francos, sem confirmação romana conhecida, mas o Catecismo da Igreja '
                            'Católica (n. 605) cita o capítulo IV. O de Valence (855) o combateu.',
    'valence-855': 'Cânones doutrinais do sínodo de Valence, reunido em 8 de janeiro de 855 pelos bispos das '
                            'províncias de Lyon, Vienne e Arles, por ordem do imperador Lotário, em resposta aos capítulos '
                            'de Quiercy (853) e às teses de João Escoto Erígena sobre a predestinação. Os bispos evitam '
                            'as «novidades de palavras» e mantêm: Deus conhece de antemão os bens e os males, mas não '
                            'impõe necessidade a ninguém; há predestinação dos eleitos para a vida e dos ímpios para a '
                            'morte, mas só da pena, e não da culpa; o sangue de Cristo foi dado pelos que creem; os '
                            'batizados são verdadeiramente remidos, ainda que nem todos perseverem; e, sobre a graça e o '
                            'livre-arbítrio, vale o que ensinaram os sínodos da África e de Orange. Foi um sínodo '
                            'regional, sem confirmação romana certa. O concílio tem 23 cânones; aqui entram o '
                            'proêmio e os seis primeiros, que são os doutrinais, e ficam de fora os de disciplina '
                            '(VII a XXIII).',
    'constantinopla-iv': 'Cânones e definição de fé do Concílio de Constantinopla IV, o oitavo ecumênico para o Ocidente, reunido de 869 a 870 pelo imperador Basílio I e aprovado na ação X, em 28 de fevereiro de 870, na versão latina de Anastácio Bibliotecário. O Concílio depõe e anatematiza Fócio, confirma Inácio e as sentenças de Nicolau I e de Adriano II, manda venerar a imagem de Cristo como o livro dos evangelhos, condena a doutrina das duas almas e regula a eleição dos bispos (sem a ingerência dos governantes), o poder dos patriarcas sobre os metropolitas, a honra devida ao papa e aos patriarcas e o uso do pálio. A definição de fé (o «Terminus») confessa a Trindade e as duas naturezas de Cristo, recorda os concílios anteriores, anatematiza os hereges antigos, entre eles os monotelitas e, nomeado com eles, o papa Honório, e os iconoclastas, e narra e condena o caso de Fócio. Entram os vinte e sete cânones e o Terminus; ficam de fora a narrativa da ação, as aclamações, os discursos do imperador e as assinaturas.',
    'eximiam-tuam': 'Carta de Pio IX a Johannes von Geissel, cardeal-arcebispo de Colônia, de 15 de junho de 1857, '
                     'sobre o decreto do Índice que proscreveu as obras de Anton Günther: o Papa mostra que a falta '
                     'de censuras nominais não tira ao decreto a força de obrigar, aponta os erros güntherianos '
                     '(o racionalismo, a unidade de Deus em três Pessoas, o Verbo encarnado, a alma como forma do '
                     'corpo, a liberdade de Deus ao criar, a razão posta acima da fé) e louva a submissão do autor '
                     'e dos seus discípulos.',
    'gravissimas-inter': 'Carta de Pio IX a Gregório, arcebispo de Munique e Frisinga, de 11 de dezembro de 1862, que '
                          'condena os livros do presbítero Jacó Froschhammer: o Papa mostra que a filosofia não pode '
                          'alcançar pela razão os mistérios da fé nem reivindicar uma liberdade que a isente da '
                          'autoridade da Igreja, e que à Igreja cabe, por instituição divina, proscrever os erros '
                          'filosóficos que tocam a fé.',
    'inscrutabili-dei': 'Carta encíclica de Leão XIII aos patriarcas, primazes, arcebispos e bispos do orbe católico, de '
                         '21 de abril de 1878, Páscoa do primeiro ano do Pontificado, sobre os males da sociedade: o '
                         'Papa os atribui à rejeição da autoridade da Igreja, mostra o que a civilização lhe deve '
                         'e reclama a liberdade da Sé Apostólica, com o Principado civil; pede aos bispos que '
                         'unam os fiéis à Cátedra de Pedro, guardem a fé no ensino da juventude, sobretudo na filosofia, '
                         'e defendam a santidade do matrimônio e da família.',
    'post-obitum': 'Decreto do Santo Ofício (a Sagrada Congregação da Santa Romana e Universal Inquisição), de 14 de '
                    'dezembro de 1887, aprovado e confirmado por Leão XIII, que condena quarenta proposições tiradas '
                    'das obras póstumas de Antônio Rosmini: sobre o ser ideal e o ser divino, a criação, a alma e o '
                    'corpo, a Trindade e a Encarnação, a Eucaristia, o pecado original, a justificação e a visão de Deus.',
    'arles-473': 'Carta do presbítero Lúcido aos bispos reunidos em Arles por volta de 473, no concílio local '
                  'da Gália que o condenou. Lúcido ensinava uma predestinação segundo a qual uns estariam destinados '
                  'à morte e Cristo não teria morrido por todos; Fausto, bispo de Riez, escreveu-lhe propondo a doutrina católica e exigindo que a '
                  'aceitasse ou a rejeitasse, e, como Lúcido não cedeu de imediato, cerca de trinta bispos se reuniram. Na carta '
                  'ele condena esses erros, confessa que Cristo morreu por todos, que o livre-arbítrio ficou '
                  'atenuado e não extinto, e que o fogo eterno é real, e a subscreve de próprio punho. '
                  'O texto é anterior em meio século ao Concílio de Orange II.',
    'friuli-796': 'Abertura das atas e discurso de Paulino, patriarca de Aquileia, ao sínodo da sua província '
                   'reunido em Foro Júlio (Cividale del Friuli), na Itália, em 796 ou 797, sob os reis Carlos e '
                   'Pepino. Paulino defende contra o adocionismo e contra o arianismo a fé do símbolo, justifica o '
                   '«e do Filho» que acrescenta ao que procede do Pai, dá o símbolo e uma longa profissão sobre a '
                   'Trindade e a Encarnação, e manda que todos os sacerdotes as aprendam de cor. Ficam de fora os '
                   'catorze capítulos disciplinares que o sínodo promulgou a seguir.',
    'toledo-xvi': 'Profissão de fé do Concílio de Toledo XVI, sínodo nacional dos 59 bispos do reino visigodo, reunido '
                   'em Toledo em 2 de maio de 693, sob o rei Égica. Aberto o _tomus_ do rei, que os exortava a velar pela '
                   'Igreja, os Padres respondem professando a fé: a Trindade una e inseparável, as propriedades das '
                   'pessoas, o Espírito Santo como dom do Pai e do Filho; a encarnação do Filho só, a virgindade '
                   'perpétua de Maria, as duas vontades de Cristo, a paixão, a descida aos infernos, a ressurreição e o '
                   'juízo, a ressurreição da carne verdadeira e a Igreja, fora da qual se condena quem não crê o que '
                   'os concílios definiram. É o mais desenvolvido dos símbolos toledanos, e retoma a doutrina de que a '
                   'vontade se diz da vontade, como a sabedoria da sabedoria, que Toledo XV (688) defendera. Seguem-se, '
                   'nas atas, os capítulos disciplinares, que ficam de fora. Concílio local, sem confirmação romana.',
    'singulari-quadam': 'Alocução de Pio IX aos cardeais e bispos reunidos em Roma, proferida em consistório secreto em '
                         '9 de dezembro de 1854, um dia depois da definição do dogma da Imaculada Conceição. O Papa '
                         'aponta os erros do tempo: o racionalismo, que iguala a razão à religião e ignora que o '
                         'pecado original a feriu, e o indiferentismo, segundo o qual em qualquer religião se acha o '
                         'caminho da salvação. Contra ele afirma que fora da Igreja Apostólica Romana ninguém se '
                         'salva, que ela é a única arca da salvação, e ao mesmo tempo que os que ignoram a verdadeira '
                         'religião, se essa ignorância é invencível, não têm culpa diante do Senhor, sem que ninguém '
                         'possa assinalar os limites de tal ignorância. Fala também da pretensão dos governantes de '
                         'dominar a Igreja, da lei do reino subalpino, da conduta do clero na epidemia, dos seminários '
                         'e da concórdia entre os bispos. Dela vêm as proposições 8, 17 e 19 do _Syllabus_.',
    'nostis-et-nobiscum': 'Carta encíclica de Pio IX aos arcebispos e bispos da Itália, de 8 de dezembro de 1849, '
                          'escrita em Pórtici, perto de Nápoles, onde o Papa estava exilado depois da revolução de '
                          'Roma. Contra os que querem tirar a fé católica do povo italiano, pelos Protestantes, pelas '
                          'sociedades bíblicas e pelos maus livros, e contra os sistemas do _socialismo_ e do '
                          '_comunismo_, o Papa pede aos bispos que instruam o povo na doutrina cristã, ensinem a '
                          'obediência à autoridade e o respeito à propriedade alheia e lembrem aos pobres o valor da '
                          'pobreza cristã; trata ainda dos sacramentos, do clero secular e regular, dos seminários e '
                          'das escolas, e termina pedindo orações.',
    'commissum-divinitus': 'Carta encíclica de Gregório XVI aos bispos e ao clero da Suíça, de 17 de maio de 1835, '
                           'sobre os artigos do congresso de Baden (janeiro de 1834), em que leigos e magistrados de '
                           'vários cantões decidiram regular a Igreja: o poder civil sobre os decretos, os sínodos, os '
                           'seminários, as nomeações, os sacramentos, os matrimônios mistos, as ordens religiosas e a '
                           'jurisdição dos bispos. O Papa mostra que o governo da Igreja é livre do poder civil e '
                           'tem no Romano Pontífice o seu centro, condena os artigos como falsos, temerários, errôneos '
                           'e cismáticos, exorta bispos e sacerdotes a defender a fé e as leis da Igreja e lembra que '
                           'se deve obediência ao poder do século nas coisas civis.',
    'militantis-ecclesiae': 'Carta encíclica de Leão XIII, de 1º de agosto de 1897, no terceiro centenário da morte de '
                             'São Pedro Canísio, então beato: o Papa o propõe como modelo de quem defende a fé com as '
                             'armas da doutrina; mostra que a fé e a cultura não se opõem, que a Igreja sempre cultivou '
                             'as letras e as ciências, e pede aos católicos que mantenham escolas próprias, onde a '
                             'religião informe todo o ensino, e que se unam, sem disputas de partido, no zelo pelo bem '
                             'da Igreja.',
    'notre-charge-apostolique': 'Carta de São Pio X aos arcebispos e bispos franceses, de 25 de agosto de 1910, escrita '
                                 'em francês: o Papa condena as doutrinas e a ação do _Sillon_, movimento de jovens '
                                 'católicos de Marc Sangnier, por porem a autoridade no povo, nivelarem as classes, '
                                 'fundarem a fraternidade fora da caridade cristã, enfeudarem a religião à democracia '
                                 'e abrirem a ação social a protestantes e incrédulos; manda que os seus membros se '
                                 'agrupem por dioceses, sob os bispos, e pede aos prelados que formem sacerdotes '
                                 'versados na ciência social.',
    'caritate-christi-compulsi': 'Carta encíclica de Pio XI, de 3 de maio de 1932, festa da Invenção da Santa Cruz, a '
                                  'todo o episcopado, sobre a oração e a reparação diante da crise: o Papa descreve '
                                  'os males do tempo, o desejo de lucro, o nacionalismo desordenado e a propaganda '
                                  'ateia, mostra que só a oração e a penitência atingem a raiz deles e manda que a '
                                  'oitava do Sagrado Coração de Jesus seja, em todo o mundo, tempo de oração, de '
                                  'expiação e de austeridade.',
    'consulenti-tibi': 'Carta de Santo Inocêncio I a Exupério, bispo de Tolosa, de 20 de fevereiro de 405, resposta a '
                       'uma consulta sobre vários pontos de disciplina: a continência dos clérigos que tiveram filhos, '
                       'a penitência e a comunhão no fim da vida, os que exerceram cargos de justiça, o segundo '
                       'matrimônio depois do repúdio, e, no fim, a lista dos livros que se recebem no cânon da '
                       'Escritura, que a carta dá em anexo.',
    'braga-i': 'Anatematismos do primeiro concílio de Braga, reunido em 1º de maio de 561 por oito bispos da Galécia, '
               'sob o rei suevo Ariamiro e a presidência do bispo Lucrécio, para condenar o priscilianismo (que ainda '
               'corria na província). Antes dos anatematismos, vão as palavras de abertura e a menção da regra de '
               'fé que os bispos da Península tinham enviado a Balcônio de Braga, segundo os preceitos de Leão Magno; os vinte e dois cânones de disciplina que o concílio promulgou em '
               'seguida ficaram de fora.',
    'zacarias-745': 'Atas do sínodo reunido no Latrão pelo papa Zacarias, em 25 de outubro de 745, contra os '
                            'hereges Aldeberto (gaulês) e Clemente (escocês), que Bonifácio, arcebispo da Germânia, '
                            'tinha feito condenar no sínodo dos francos. O legado Denearde apresenta a carta de '
                            'Bonifácio; leem-se a «vida» de Aldeberto, uma carta que ele dizia caída do céu e a sua '
                            'oração aos anjos; o sínodo depõe os dois, com anátema se perseverarem, e manda queimar os '
                            'escritos de Aldeberto. Seguem as subscrições. Ficam de fora as cartas de Zacarias a '
                            'Bonifácio e a do diácono Gêmulo, que Mansi põe depois.',
    'reims-1148': 'Profissão de fé firmada no Concílio de Reims, em março de 1148, sob o papa Eugênio III, contra '
                          'a doutrina de Gilberto Porretano, bispo de Poitiers: a natureza simples da Divindade é Deus; '
                          'Deus é sábio, grande e uno só pela sabedoria, a grandeza e a unidade que são o próprio Deus; '
                          'as três pessoas são um só Deus e uma só substância; nada em Deus, relação ou propriedade, é '
                          'eterno sem ser Deus; e a Divindade se encarnou, mas no Filho. O símbolo é obra dos Padres do '
                          'concílio; o papa só sentenciou sobre o primeiro ponto. Ficam de fora as quatro teses '
                          'atribuídas a Gilberto e os cânones disciplinares do concílio.',
    'ne-super-his': 'Retratação de João XXII sobre a visão beatífica, no leito de morte, em 3 de dezembro de '
                            '1334, publicada na bula de Bento XII de 17 de março de 1335. Ela vem precedida da dúvida '
                            'que João XXII levantara sobre se as almas purificadas veem a essência divina antes da '
                            'ressurreição dos corpos, e da protestação que fez em janeiro de 1334; o papa declara '
                            'crer que elas estão no céu e veem a Deus face a face, e submete à Igreja tudo o que tenha '
                            'dito em contrário. Como a carta não chegou a ser selada por causa da sua morte, o seu '
                            'sucessor a publica. Ficam de fora os comentários de Raynaldi.',
    'autrecourt': 'Sentença do cardeal Guilherme Court, legado de Clemente VI, de 1346, que reprova os erros do mestre '
                   'Nicolau de Autrecourt, licenciado em teologia da Universidade de Paris. Traz as duas cédulas de '
                   'Nicolau, com a retratação de artigos sobre a evidência, a causalidade, a eternidade das coisas e '
                   'outros pontos, cada artigo com a sua censura (falso, errôneo, herético, blasfemo, presunçoso); '
                   'em seguida a sentença: os livros do autor serão queimados em Paris, ele os revogará publicamente '
                   'e jurará nunca os sustentar, será privado do magistério e declarado inábil para o magistério '
                   'em teologia, sob pena de excomunhão.',
    'proposicoes-laxistas-1679': 'Decreto da Congregação do Santo Ofício, aprovado por Inocêncio XI e afixado em Roma a 4 de março de 1679 '
        '(o dia 2 de março é o que a citação corrente dá ao decreto), que condena sessenta e cinco proposições de '
        'moral laxista, tiradas de livros, teses e escritos de vários autores. Elas tratam do probabilismo, do amor de '
        'Deus e do próximo, da fé, do juramento e da restrição mental, do homicídio e da legítima defesa, do aborto, '
        'do furto e da restituição, da usura, da simonia, da luxúria, dos preceitos da Igreja e do sacramento da '
        'penitência (a atrição, a ocasião próxima, a absolvição). O Papa as declara, cada uma como soa, pelo menos '
        'escandalosas e perniciosas na prática, proíbe defendê-las, publicá-las ou ensiná-las, sob excomunhão '
        '_latae sententiae_ reservada ao Romano Pontífice, e proíbe levá-las à prática; manda ainda que, nas '
        'proposições que os católicos ainda discutem, ninguém se lance em censuras e afrontas até que a Sé '
        'Apostólica decida.',
    'caelestis-pastor': 'Constituição apostólica de Inocêncio XI, de 20 de novembro de 1687, que condena sessenta e oito '
                        'proposições tiradas dos escritos de Miguel de Molinos, sacerdote espanhol que vivia em Roma e '
                        'ensinava a «oração de quietude» (o quietismo): a alma deve aniquilar as suas potências, não '
                        'pedir, não refletir, não confessar certas violências atribuídas ao demônio, e dispensar a '
                        'confissão, a direção e a obediência exterior. O Papa conta como Molinos foi preso, julgado e '
                        'condenado a cárcere perpétuo pelo Santo Ofício, com abjuração pública na igreja de Santa Maria '
                        'sobre Minerva, em 3 de setembro; condena as proposições como heréticas, suspeitas, errôneas, '
                        'escandalosas, blasfemas, temerárias e sediciosas, respectivamente, proíbe os livros e '
                        'manuscritos de Molinos e confirma o decreto do Santo Ofício de 28 de agosto.',
    'proposicoes-jansenistas-1690': 'Decreto da congregação geral do Santo Ofício, de 7 de dezembro de 1690, diante de '
                                     'Alexandre VIII, que condena trinta e uma proposições sobre a graça, a liberdade, '
                                     'a moral, a penitência, os sacramentos, Maria e a autoridade do Papa, tiradas '
                                     'sobretudo de teses jansenistas. O Papa as condena e proíbe, respectivamente, como '
                                     'temerárias, escandalosas, mal-soantes, injuriosas, próximas da heresia, com sabor '
                                     'de heresia, errôneas, cismáticas e heréticas, sob pena de excomunhão; quem as '
                                     'ensinar ou defender incorre nela, e só o Romano Pontífice pode absolvê-lo, '
                                     'salvo em artigo de morte.',
    'cum-alias': 'Breve de Inocêncio XII, de 12 de março de 1699, que condena o livro _Explication des maximes des '
                 'Saints sur la vie intérieure_, de François de Salignac Fénélon, arcebispo de Cambrai e preceptor dos '
                 'netos de Luís XIV, depois de longo exame por cardeais e teólogos e de grande rumor na França. O Papa '
                 'proíbe o livro, sob pena de excomunhão, e reprova vinte e três proposições dele, em latim, sobre o '
                 'amor puro, a santa indiferença, o abandono, as provas extremas, a oração e a contemplação, como '
                 'temerárias, escandalosas, malsoantes, ofensivas dos ouvidos piedosos, perniciosas na prática e '
                 'errôneas, respectivamente, sem dizer qual nota cabe a cada uma. Declara que não aprova o resto do livro.',
    'toledo-iv-633': 'Título, proêmio e primeiro capítulo, a profissão de fé, do IV Concílio de Toledo, reunido em 5 de '
                     'dezembro de 633 sob o rei Sisenando, com sessenta e seis bispos da Hispânia e da Gália e a presidência '
                     'de Santo Isidoro de Sevilha. O rei, prostrado diante dos bispos, pede que rezem por ele e os exorta a '
                     'corrigir os abusos; os bispos decidem começar pela fé. A profissão confessa a Trindade, com o Espírito '
                     'procedendo do Pai e do Filho, e a encarnação do Filho, um da Trindade, uma só pessoa em duas naturezas, '
                     'sua paixão, descida aos infernos e ressurreição, a ressurreição da carne e o juízo. Ficam de fora os '
                     'outros setenta e quatro capítulos, de disciplina.',
    'toledo-vi-638': 'Título, proêmio e primeiro capítulo, a profissão de fé, do VI Concílio de Toledo, reunido em 5 de '
                     'janeiro de 638 sob o rei Chintila, com quarenta e oito bispos da Hispânia e da Gália. Os bispos '
                     'começam o concílio pela confissão da fé: a Trindade, um só Deus de uma só essência, com o Pai sem '
                     'origem, o Filho gerado fora do tempo e o Espírito que procede do Pai e do Filho; a encarnação só do '
                     'Filho, uma só pessoa em duas naturezas, sua paixão e ressurreição; a vinda no fim dos séculos, o '
                     'juízo e a Igreja, corpo de Cristo. Ficam de fora os outros dezoito capítulos, de disciplina.',
    'dionisio-262': 'Fragmento da carta do papa São Dionísio (259-268) a Dionísio, bispo de Alexandria, de cerca de 262, '
    'conservado por Santo Atanásio. O Papa recusa ao mesmo tempo os que dividem a mônada divina em três deuses '
    'e os que dizem que o Filho é coisa feita, '
    'e confessa a Trindade no Deus único: é a primeira palavra da Sé romana sobre a Trindade que chegou até nós, e '
    'Atanásio a invocou depois de Niceia.',
    'comissao-biblica-1905': 'Duas respostas da Pontifícia Comissão Bíblica, aprovadas por São Pio X: a de 13 de fevereiro de 1905, sobre as '
    'citações implícitas na Escritura (o hagiógrafo pode citar um documento alheio sem fazê-lo seu?), e a de 23 de junho '
    'de 1905, sobre as narrações só na aparência históricas (os livros tidos por históricos podem apresentar apenas a '
    'aparência de história?). Às duas a Comissão respondeu que não, salvo o caso em que se provem com argumentos '
    'sólidos as duas exceções que ela mesma enuncia.',
    'constanca-wyclif-hus': 'Sentenças do Concílio de Constança contra João Wyclif (sessão VIII, 4 de maio de 1415) e '
                             'contra João Hus (sessão XV, 6 de julho de 1415), com os 45 artigos de Wyclif e os 30 de '
                             'Hus que o Concílio condenou. Contra Wyclif, o Concílio condena os artigos e os livros, '
                             'declara-o herege notório e manda exumar-lhe os ossos; contra Hus, declara-o herege, '
                             'manda queimar os seus livros e entregá-lo ao braço secular.',
    'inter-cunctas': 'Bula de Martinho V, de 22 de fevereiro de 1418, dada em Constança no fim do Concílio, contra os '
                      'seguidores de Wyclif e de Hus. O Papa manda aos bispos e inquisidores que persigam os hereges '
                      'da Boêmia e da Morávia e os que os acolhem, e que interroguem os suspeitos segundo uma lista de '
                      '37 perguntas: sobre o Concílio de Constança e as condenações de Wyclif, de Hus e de Jerônimo '
                      'de Praga, a Eucaristia, a comunhão sob uma só espécie, a confissão, o juramento, o primado do '
                      'Papa, as indulgências, as excomunhões, os bens da Igreja e a pregação dos leigos. Dos rols '
                      'dos 45 artigos de Wyclif e dos 30 de Hus, que a bula transcreve antes das perguntas, esta edição '
                      'não traz o texto.',
    'bautain-1840': 'Seis teses sobre a razão e a fé que Louis-Eugène Bautain, sacerdote e professor em Estrasburgo, '
    'subscreveu em 8 de setembro de 1840, ao submeter ao juízo da Igreja a sua doutrina '
    '(a razão pode provar com certeza a existência de Deus e a autenticidade da revelação, e precede a fé), contra o '
    'fideísmo que se lhe imputava. Não são uma definição do Papa: são uma retratação imposta e aceita, e a Igreja as '
    'retomou depois (Bonnetty, 1855). Texto latino, traduzido do francês, como o Denzinger o imprime.',
    'bonnetty-1855': 'Quatro teses que o decreto da Congregação do Índice, de 11 de junho de 1855, aprovado por '
    'Pio IX em 15 de junho, propôs a Augustin Bonnetty, diretor dos _Annales de philosophie chrétienne_, para que as '
    'subscrevesse: a fé e a razão nunca se contradizem; a razão pode provar com certeza a existência de Deus, a '
    'espiritualidade da alma e a liberdade; o uso da razão precede a fé; e o método dos escolásticos não leva ao '
    'racionalismo. São as teses contra o tradicionalismo, e as duas do meio vêm de Bautain (1840). Texto latino, como o '
    'Denzinger o imprime.',
    'ontologismo-1861': 'Decreto do Santo Ofício (a Congregação da Sagrada e Universal Inquisição Romana), de 18 de '
                         'setembro de 1861, sobre sete proposições dos ontologistas (o conhecimento imediato de Deus, o '
                         'ser divino, as coisas criadas em Deus, a criação): se podem ensinar-se com segurança, a '
                         'resposta é negativa.',
    'ciencia-alma-cristo-1918': 'Decreto do Santo Ofício (a Suprema Sagrada Congregação), de 5 de junho de 1918, '
                    'aprovado e confirmado por Bento XV no dia seguinte, sobre três proposições a respeito da ciência da '
                    'alma de Cristo: se podem ensinar-se com segurança, a resposta é negativa.',
    'berengario': 'Os dois juramentos de Berengário de Tours sobre a eucaristia. O primeiro, de 1059, foi feito no '
                   'Sínodo romano de Nicolau II, numa fórmula redigida pelo cardeal Humberto: o pão e o vinho, depois '
                   'da consagração, não são somente sacramento, mas o verdadeiro corpo e sangue de Cristo, tocados '
                   'sensivelmente pelas mãos dos sacerdotes. O segundo, de 1079, foi feito no Sínodo romano de '
                   'Gregório VII: o pão e o vinho se convertem substancialmente no corpo e no sangue de Cristo, não '
                   'só em sinal, mas na verdade da substância. ',
    'congratulamur-vehementer': 'Carta de Leão IX a Pedro, patriarca de Antioquia, de 13 de abril de 1053, em resposta à '
                                 'carta em que ele anunciava a sua eleição e expunha a sua fé. O Papa o felicita, mas só '
                                 'aprova a eleição se foi feita segundo os cânones; afirma que a Sé Romana é a cabeça de todas as '
                                 'Igrejas, firmada na oração de Cristo por Pedro, e exorta o patriarca a defender a '
                                 'dignidade de Antioquia, a terceira depois de Roma. Segue-se a profissão de fé que o '
                                 'Papa diz ser a sua e a da Sé Romana: a Trindade, as duas naturezas de Cristo, a '
                                 'procissão do Espírito Santo do Pai e do Filho, a Igreja, o livre-arbítrio, os sete '
                                 'concílios ecumênicos. ',
    'maiores-ecclesiae': 'Carta de Inocêncio III a Imberto, arcebispo de Arles, de fins de 1201, que as Decretais de '
                          'Gregório IX recolheram. O arcebispo consultara o Papa sobre as objeções de hereges ao batismo '
                          'das crianças. Inocêncio lembra que as causas maiores, sobretudo de fé, se referem à Sé de '
                          'Pedro; responde que o batismo sucedeu à circuncisão e se confere às crianças, às quais se '
                          'perdoa sem o seu consentimento o pecado original, e não o atual; e distingue o que acontece '
                          'com os dementes e os que dormem, com os fingidos e com os coagidos, quanto ao caráter do '
                          'sacramento.',
    'cum-marthae': 'Carta de Inocêncio III a João, antigo arcebispo de Lyon, de 29 de novembro de 1202, que as '
                    'Decretais de Gregório IX recolheram. Responde a três perguntas: quem acrescentou ao cânon da missa '
                    'as palavras «mistério da fé» (o Papa mostra que os Apóstolos receberam de Cristo o que os '
                    'Evangelistas não escreveram, e que o «mistério da fé» não faz do sacramento uma figura, pois se '
                    'vê uma coisa e se crê outra, e distingue a forma visível, a verdade do corpo e a virtude da '
                    'unidade); se a água se converte em sangue com o vinho; e por que se mudou a oração por São Leão, '
                    'porque os santos não precisam das orações de quem os venera.',
    'unigenitus-1343': 'Bula de Clemente VI ao arcebispo de Tarragona e seus sufragâneos, de 27 de janeiro de 1343 '
                        '(Avinhão), que reduz de cem para cinquenta anos o intervalo do Jubileu, para o de 1350. '
                        'Ensina que Cristo, que derramou o seu sangue, adquiriu para a Igreja um tesouro infinito, '
                        'a que se juntam os méritos da Mãe de Deus e de todos os eleitos, confiado a Pedro e aos '
                        'seus sucessores para ser dispensado, como remissão total ou parcial da pena temporal devida '
                        'pelos pecados, aos arrependidos e confessados; e fixa as condições do Jubileu: visitar as '
                        'basílicas de São Pedro e de São Paulo e agora também a de Latrão, trinta dias os romanos '
                        'e quinze os peregrinos. Termina mandando publicar a bula.',
    'execrabilis': 'Bula de Pio II, dada em Mântua em 18 de janeiro de 1460 (1459 pelo estilo da Encarnação), '
                    'durante o congresso para a cruzada contra os turcos. Proíbe apelar do Romano Pontífice a um '
                    'futuro concílio: condena e anula essas apelações, proíbe-as para o futuro e comina a quem as '
                    'interpuser ou a elas aderir a execração, de que só o Papa absolve, e o interdito às '
                    'universidades e colégios.',
    'ex-omnibus-afflictionibus': 'Bula de São Pio V, de 1.º de outubro de 1567, que condena setenta e nove proposições tiradas '
        'dos escritos de Miguel Baio, professor em Lovaina, sem lhe citar o nome. Tratam do estado original do homem, do mérito, '
        'da graça e das obras dos infiéis, do livre-arbítrio, da caridade, da justificação, do pecado original, da penitência, '
        'das indulgências e da concupiscência. O Papa as condena em bloco, como heréticas, errôneas, suspeitas, temerárias, '
        'escandalosas e ofensivas aos ouvidos piedosos, segundo o caso, sem dizer qual nota cabe a cada uma, proíbe falar delas '
        'e confia ao cardeal de Granvela a execução.',
    'ad-sanctam-beati-petri': 'Constituição apostólica de Alexandre VII, de 16 de outubro de 1656, que confirma e renova a '
                              'constituição _Cum occasione_, de Inocêncio X (reproduzida por inteiro no texto), com a '
                              'condenação das cinco proposições tiradas do _Augustinus_ de Jansênio. Alguns diziam que '
                              'as proposições não estavam no livro ou não tinham sido condenadas no sentido do autor; o '
                              'Papa, que como cardeal assistira às discussões, declara que foram condenadas no sentido '
                              'que o próprio Jansênio pretendeu, e as condena de novo. Proíbe o livro e todos os que '
                              'defendam essa doutrina, e manda aos Ordinários e inquisidores que façam observar o que '
                              'foi definido.',
    'regiminis-apostolici': 'Constituição apostólica de Alexandre VII, de 15 de fevereiro de 1665, que impõe a todos os '
                            'eclesiásticos do reino da França (bispos, clérigos, religiosos, doutores, reitores e mestres) '
                            'a subscrição de uma fórmula de submissão às constituições de Inocêncio X e de Alexandre VII, '
                            'com a rejeição e a condenação, sob juramento, das cinco proposições do _Augustinus_ de '
                            'Jansênio no sentido pretendido pelo autor. O Papa atende ao pedido do rei cristianíssimo, '
                            'dá três meses de prazo, manda proceder contra os que não obedecerem e encarrega os '
                            'Ordinários da execução.',
    'proposicoes-laxistas-1665': 'Duas listas de proposições condenadas pelo Santo Ofício sob Alexandre VII: '
                                         'as 28 do decreto de 24 de setembro de 1665 e as 17 do decreto de 18 de março de 1666. '
                                         'Tratam de fé, duelo, confissão, solicitação, estipêndios de Missas, homicídio, jejum, '
                                         'simonia, probabilismo e outros pontos de moral, em sentido frouxo (laxista). '
                                         'Todas foram condenadas ao menos como escandalosas.',
    'comissao-biblica-1906': 'Respostas da Pontifícia Comissão Bíblica, de 27 de junho de 1906, aprovadas por São Pio X, sobre a '
 'autenticidade mosaica do Pentateuco: quatro dúvidas, cada uma com a sua resposta. A Comissão nega que os '
 'argumentos dos críticos permitam afirmar que Moisés não é o autor, admite que ele tenha confiado a escrita '
 'a outros e se serviu de fontes, e admite modificações posteriores do texto, salvo o juízo da Igreja.',
    'comissao-biblica-1907': 'Respostas da Pontifícia Comissão Bíblica, de 29 de maio de 1907, aprovadas por São Pio X, sobre o autor e '
 'a verdade histórica do quarto Evangelho: três dúvidas, cada uma com a sua resposta. A Comissão afirma que '
 'a tradição e as razões internas atribuem o Evangelho ao Apóstolo João, e nega que os fatos e os discursos '
 'nele narrados sejam, no todo ou em parte, invenção doutrinal.',
    'comissao-biblica-1908': 'Resposta da Pontifícia Comissão Bíblica, ratificada em 28 de junho de 1908 por São Pio X, '
    'que mandou publicá-la, sobre o caráter e o autor do livro de Isaías: cinco dúvidas, cada uma com a sua resposta '
    '(as profecias são verdadeiras profecias? o livro tem um só autor?). A todas a Comissão respondeu que não.',
    'comissao-biblica-1911': 'Resposta da Pontifícia Comissão Bíblica, de 19 de junho de 1911, ratificada no mesmo dia por '
    'São Pio X, que mandou publicá-la, sobre o autor, a data e a verdade histórica do Evangelho segundo Mateus: sete '
    'dúvidas, cada uma com a sua resposta.',
    'comissao-biblica-1912': 'Duas respostas da Pontifícia Comissão Bíblica, de 26 de junho de 1912, ratificadas por São '
    'Pio X: sobre o autor, o tempo da composição e a verdade histórica dos Evangelhos de Marcos e de Lucas (nove '
    'dúvidas) e sobre a questão sinótica, isto é, as relações entre os três primeiros Evangelhos (duas dúvidas).',
    'espiritismo-1917': 'Resposta do Santo Ofício (a Suprema Sagrada Congregação), de 24 de abril de 1917, aprovada por '
                        'Bento XV em 26 de abril, sobre a participação em sessões espíritas: se é lícito assistir a '
                        'elas, com ou sem médium, mesmo só olhando e mesmo com protesto de não ter parte com os '
                        'espíritos malignos. A resposta é negativa em tudo.',
    'teosofismo-1919': 'Decreto do Santo Ofício (a Suprema Sagrada Congregação), de 16 de julho de 1919, aprovado por '
                       'Bento XV em 17 de julho, sobre o teosofismo: se as doutrinas ditas teosóficas se conciliam com a '
                       'doutrina católica e se é lícito filiar-se às sociedades teosóficas, assistir às suas reuniões e '
                       'ler os seus escritos. A resposta é negativa em tudo.',
    'inter-praecipuas': 'Carta encíclica de Gregório XVI a todos os bispos, de 8 de maio de 1844, contra as sociedades '
                        'bíblicas. O Papa lembra as cautelas da Igreja quanto às Bíblias em língua vulgar e as condenações '
                        'de Pio VII, Leão XII e Pio VIII; denuncia a nova sociedade da _Aliança Cristã_, fundada em Nova York '
                        'em 1843 para levar a «liberdade religiosa» aos italianos e aos romanos; condena-a e renova as regras '
                        'sobre a edição e a leitura das Escrituras em língua vulgar, e pede aos bispos, sobretudo aos da '
                        'Itália e dos portos, que instruam os fiéis, vigiem os pregadores e tragam de volta os seduzidos.',
    'iam-vos-omnes': 'Carta apostólica de Pio IX, de 13 de setembro de 1868, dirigida a todos os protestantes e '
                      'demais acatólicos ao convocar o Concílio do Vaticano: as sociedades religiosas separadas '
                      'não são a Igreja una e católica que Cristo edificou, nem parte dela, e o Papa convida os '
                      'cristãos separados a aproveitar o Concílio para voltar à unidade.',
    'arcano-divinae-providentiae': 'Carta apostólica de Pio IX, de 8 de setembro de 1868, aos bispos das Igrejas de '
                                    'rito oriental que não estão em comunhão com a Sé Apostólica: o Papa os convida '
                                    'ao Concílio do Vaticano, como os seus antepassados vieram aos de Lião e de '
                                    'Florença, na esperança de restabelecer a união.',
    'nuper-ad-nos': 'Constituição apostólica de Bento XIV, de 16 de março de 1743. O Papa transfere Simão Evódio, '
                     'arcebispo de Damasco, para a Igreja patriarcal de Antioquia dos maronitas, vaga e disputada, e o '
                     'põe à frente dela. Antes de assumir o governo, o novo Patriarca deve emitir a profissão de fé '
                     'prescrita aos orientais e prestar o juramento de fidelidade à Sé Apostólica; o Papa traz as '
                     'duas fórmulas: a profissão recebe os Concílios ecumênicos e as definições de Florença e de '
                     'Trento, do primado romano ao matrimônio indissolúvel.',
    'comma-joanino-1897': 'Resposta da Sagrada Congregação da Santa Romana e Universal Inquisição (o Santo Ofício), de 12 '
                          'de janeiro de 1897, aprovada por Leão XIII em 15 de janeiro, sobre a autenticidade do versículo '
                          'de 1Jo 5,7 que fala das três testemunhas no céu (o _comma_ joanino): se se pode com segurança '
                          'negá-la ou pô-la em dúvida. A resposta é negativa.',
    'flaviano-448': 'Trecho da ata da sessão do sínodo de Constantinopla de 22 de novembro de 448, em que Flaviano, '
                     'patriarca de Constantinopla, examina Eutiques, acusado por Eusébio de Dorileia. Lê-se a fórmula '
                     'de união de Cirilo de Alexandria (a de 433), que Flaviano adota: Cristo, Deus perfeito e homem '
                     'perfeito, consubstancial ao Pai e a nós, e a santa Virgem, Mãe de Deus. Segue-se o diálogo em '
                     'que Flaviano, depois de recusar que Eutiques seja aceito sem exame, lhe pergunta se confessa a '
                     'união «de duas naturezas», e Eutiques responde que sim. O trecho é um recorte, que vai da '
                     'leitura da fórmula à resposta de Eutiques.',
    'sollicitudo-omnium-ecclesiarum': 'Constituição apostólica de Alexandre VII, de 8 de dezembro de 1661, dada a pedido dos bispos da Espanha e do rei '
        'Filipe IV: o Papa renova as constituições de Sisto IV, de Paulo V e de Gregório XV em favor da sentença que '
        'afirma que a alma da Virgem Maria foi preservada do pecado original no primeiro instante da sua criação e da '
        'sua infusão no corpo, e em favor da festa e do culto da Conceição segundo essa sentença. Proíbe discutir, '
        'escrever ou pregar contra ela, com graves penas, mas proíbe também chamar herética ou pecaminosa a opinião '
        'contrária, sobre a qual a Sé Apostólica ainda não decidiu.',
    'vineam-domini': 'Constituição apostólica de Clemente XI, de 16 de julho de 1705, que confirma e renova as constituições de '
        'Inocêncio X (_Cum occasione_) e de Alexandre VII (_Ad sanctam Beati Petri Sedem_ e _Regiminis apostolici_) contra '
        'o jansenismo. Os jansenistas diziam que bastava um «silêncio obsequioso» sobre o livro de Jansênio, sem condenar '
        'por dentro o sentido das cinco proposições, e que a fórmula se podia subscrever sem essa convicção; o Papa declara '
        'que o silêncio não satisfaz à obediência devida, que aquele sentido deve ser rejeitado como herético «não só com a '
        'boca, mas também com o coração», e que não é lícito subscrever a fórmula com outro ânimo, sob as penas das '
        'constituições anteriores.',
    'super-soliditate': 'Breve de Pio VI, de 28 de novembro de 1786, que condena e proíbe o livro _Quid est papa_ (_Was '
                        'ist der Papst?_, Viena, 1782), do canonista Joseph Valentin Eybel, escrito para os vienenses '
                        'quando o Papa ia visitar José II. Eybel fazia do papa um simples presidente da república dos '
                        'bispos, com o primado reduzido a exortar e a suprir a negligência dos outros. O Papa responde '
                        'com os Padres e os concílios: o primado é de direito divino, o bispo recebe a sua porção do '
                        'rebanho por ordenação da Igreja, e o sucessor de Pedro tem todo o rebanho de Cristo. Condena o '
                        'livro em todas as línguas e proíbe lê-lo, retê-lo ou imprimi-lo.',
    'trento-sessao-5': ('Decreto sobre o pecado original, aprovado na Sessão V do Concílio de Trento, celebrada em 17 '
                        'de junho de 1546, no pontificado de Paulo III. Em cinco cânones com anátema, o Concílio '
                        'ensina que Adão, ao pecar, perdeu a santidade e a justiça em que fora constituído, para si '
                        'e para nós; que o seu pecado passa a todos por propagação, e não por imitação, e só se tira '
                        'pelo mérito de Cristo, aplicado no batismo; que as crianças devem ser batizadas para a '
                        'remissão dos pecados; e que o batismo tira tudo o que é propriamente pecado, ficando nos '
                        'batizados a concupiscência, que vem do pecado e inclina a ele, mas não é pecado. No fim, '
                        'declara que não quer incluir no decreto a Virgem Maria e renova as constituições de Sisto '
                        'IV. O decreto de reforma da mesma sessão, sobre a leitura da Escritura e a pregação, ficou '
                        'de fora.'),
    'trento-sessao-7': ('Decreto sobre os sacramentos, aprovado na Sessão VII do Concílio de Trento, celebrada em 3 de '
                        'março de 1547, no pontificado de Paulo III. Depois da justificação, o Concílio passa aos '
                        'sacramentos, pelos quais a justiça começa, cresce ou se recupera. Não há capítulos de '
                        'doutrina, só cânones com anátema: treze sobre os sacramentos em geral (são sete, todos '
                        'instituídos por Cristo, necessários à salvação, e dão a graça que significam; três imprimem '
                        'caráter; o ministro precisa da intenção de fazer o que faz a Igreja, e o seu pecado não '
                        'impede o sacramento), catorze sobre o batismo e três sobre a confirmação. O decreto de '
                        'reforma da mesma sessão, sobre os bispos e os benefícios, ficou de fora.'),
    'cum-dudum': 'Libelo de Bento XII, enviado em agosto de 1341 com as cartas de 1º de agosto ao rei Leão da '
                 'Armênia Menor e ao católicos (o patriarca) dos armênios. O rei pedira ajuda contra os sarracenos, e '
                 'o Papa respondeu que antes era preciso tirar os erros que corriam entre os armênios. Para saber se '
                 'eram verdade, ouvira sob juramento armênios e latinos que tinham vivido na Armênia e mandara '
                 'traduzir livros armênios; o libelo reúne o que se apurou, em 117 artigos: a processão do Espírito '
                 'Santo, uma só natureza em Cristo, a negação do pecado original, a sorte das almas antes do juízo e a '
                 'visão de Deus, o purgatório, os sacramentos (sobretudo o batismo, o crisma e a eucaristia), o '
                 'primado do Papa e a simonia. O Papa pedia que um concílio armênio examinasse e condenasse esses '
                 'erros. Os armênios responderam no sínodo de Sis (1344 ou 1345), artigo por artigo, negando a '
                 'maior parte deles. O texto expõe o que se atribuía aos armênios, e não o que a Igreja ensina; nem '
                 'tudo era doutrina comum entre eles.',
    'agatao-680': ('Carta dogmática de Santo Agatão aos imperadores Constantino IV, Heráclio e Tibério, de 27 de '
                   'março de 680, enviada com os legados ao concílio que o imperador convocara e lida na ação IV de '
                   'Constantinopla III, o sexto concílio ecumênico, em 15 de novembro de 680. O Papa expõe a fé da '
                   'Igreja de Roma: na Trindade, uma só natureza e por isso uma só vontade e operação; em Cristo, '
                   'duas naturezas e por isso duas vontades e duas operações naturais, a divina e a humana, pois a '
                   'vontade é da natureza, e não da pessoa. Afirma que a Igreja apostólica, pela promessa de Cristo a '
                   'Pedro, nunca se desviou da verdade; prova a doutrina pela Escritura e por testemunhos dos Padres '
                   'gregos e latinos; mostra, com trechos de Apolinário, Severo, Nestório e Teodósio, de onde vem a '
                   'doutrina de uma só vontade, e as contradições de Ciro, Teodoro de Faran, Sérgio, Pirro, Paulo e '
                   'Pedro; e pede ao imperador liberdade de palavra no concílio. Os Padres a aclamaram dizendo que '
                   'Pedro falava por Agatão, e a definição de 681 a segue de perto.'),
    'fideli-ac-devota': 'Constituição do Concílio de Lyon II, o décimo quarto concílio ecumênico, reunido por Gregório X '
        'em 1274 para a união com os gregos, publicada pelo Papa com as outras constituições do concílio em 1º de '
        'novembro de 1274 e posta depois na abertura do _Liber Sextus_ das Decretais (1298). Confessa que o Espírito '
        'Santo procede eternamente do Pai e do Filho, não como de dois princípios, mas como de um só, e por uma única '
        'espiração; diz que esta é a fé da Igreja Romana e a sentença dos Padres latinos e gregos; e condena quem negar '
        'que o Espírito procede do Pai e do Filho, ou disser que procede deles como de dois princípios.',
    'super-quibusdam': 'Carta de Clemente VI a Mekhitar, chamado em latim Consolador, católicos (patriarca) dos '
                       'armênios, de 29 de setembro de 1351 (Villeneuve, junto de Avinhão). O papa recebera, pelos seus '
                       'legados, as respostas do católicos e da Igreja da Armênia Menor sobre a fé, e não conseguia '
                       'saber por elas o que de fato criam. Por isso volta a cada capítulo com perguntas diretas: a '
                       'Igreja Romana, única católica, e a salvação dentro dela; o poder pleno de Pedro e dos seus '
                       'sucessores, que ninguém julga e que põe fim às dúvidas de fé; o Espírito Santo, que procede '
                       'também do Filho; as duas naturezas de Cristo; o pecado original; a visão de Deus logo depois da '
                       'morte e o purgatório; o batismo, a confirmação, a eucaristia, a extrema-unção e o matrimônio; o '
                       'jejum, o calendário e os santos. Pede ainda que explique por que tirou dezesseis capítulos de '
                       'uma lista de cinquenta e três, e que confirme as respostas sob juramento.',
    'grave-nimis': 'Constituição de Sisto IV, de 4 de setembro de 1483, contra os pregadores que, nos sermões e em '
                   'livros, chamavam hereges ou pecadores os que defendiam que a Virgem Maria foi concebida sem a '
                   'mancha do pecado original, e pecadores os que celebravam o ofício da sua Conceição. O Papa '
                   'reprova essas afirmações e pune com excomunhão quem as repetir; e pune do mesmo modo quem '
                   'acusar de heresia ou de pecado mortal a opinião contrária, porque a questão ainda não fora '
                   'decidida pela Sé Apostólica. O Concílio de Trento renovou a constituição em 1546. Não define a '
                   'doutrina: proíbe que um lado condene o outro.',
    'cum-postquam': 'Decretal de Leão X, de 9 de novembro de 1518, ao cardeal Tomás de Vio, dito Caetano, seu legado '
                    'na Alemanha, sobre as indulgências. Um ano depois das teses de Lutero, e semanas depois de Caetano '
                    'o ter ouvido em Augsburgo, o Papa declara o que a Igreja Romana ensina: o Romano Pontífice, pelo '
                    'poder das chaves, pode conceder indulgências tiradas da superabundância dos méritos de Cristo e '
                    'dos santos, aos vivos por modo de absolvição e aos defuntos por modo de sufrágio, e elas livram '
                    'da pena temporal devida pelos pecados tanto quanto valem. Manda que todos o tenham e o preguem, '
                    'sob pena de excomunhão, e que os bispos da Alemanha publiquem a decretal nas suas igrejas. '
                    'Caetano a fez publicar em Linz, em dezembro de 1518.',
    'summo-iugiter': ('Carta encíclica de Gregório XVI aos arcebispos e bispos da Baviera, de 27 de maio de 1832, '
                      'sobre os matrimônios mistos. Contra os que, na Baviera, defendiam a plena liberdade desses '
                      'casamentos e chegavam a negar que fora da Igreja não há salvação, o Papa lembra essa doutrina '
                      'com Santo Inácio, Santo Agostinho, São Gregório Magno e o IV Concílio de Latrão; manda instruir '
                      'os fiéis sobre os perigos dessas uniões e exigir, quando houver causa grave, a dispensa da Igreja '
                      'e as cauções para a fé do cônjuge católico e a educação católica dos filhos; proíbe aos párocos '
                      'assistir a esses casamentos, fazer os proclamas ou dar as cartas dimissórias sem essas condições; e declara '
                      'nulo o casamento com quem tem ainda vivo o cônjuge de quem se divorciou, salvo se o primeiro '
                      'casamento for declarado nulo em juízo eclesiástico.'),
    'tametsi-futura': ('Carta encíclica de Leão XIII, de 1º de novembro de 1900, no fim do Ano Santo e às portas do '
                       'novo século, sobre Jesus Cristo Redentor. O Papa lembra o que a redenção fez pelo gênero '
                       'humano e mostra que Cristo continua a ser, para cada homem e para os Estados, o caminho, a '
                       'verdade e a vida: o caminho, pela sua lei, que se recebe da Igreja; a verdade, pelo seu '
                       'magistério, a que a razão deve submeter-se; a vida, pela graça e pela fé, sem as quais a '
                       'moral e a sociedade se desfazem. No fim, pede aos bispos que façam conhecer Cristo, porque '
                       'a multidão já ouviu falar bastante dos direitos do homem e precisa ouvir falar dos '
                       'direitos de Deus.'),
    'octobri-mense': 'Carta encíclica de Leão XIII a todos os Ordinários, de 22 de setembro de 1891, a terceira do '
                      'Papa sobre o Rosário: diante dos males do tempo, ele pede de novo a oração pública e '
                      'perseverante, mostra pelo exemplo da Igreja nascente e de Cristo no Getsêmani a força da '
                      'oração, ensina que Deus quis dar todas as graças por Maria, como quis que o Filho se '
                      'encarnasse com o consentimento dela, e recomenda o Rosário, que medita os mistérios de Jesus '
                      'e da Mãe. Responde aos que deixam de rezar porque não veem o fruto, junta à oração a '
                      'penitência e pede que o mês de outubro seja dedicado ao Rosário, com as indulgências já '
                      'concedidas.',
    'auspicato-concessum': 'Carta encíclica de Leão XIII, de 17 de setembro de 1882, no sétimo centenário do nascimento de '
                           'São Francisco de Assis. O Papa, ele mesmo terciário franciscano, recorda a vida do santo, a '
                           'pobreza, a caridade e os estigmas, e o bem que a sua Ordem Terceira, aberta a leigos de toda '
                           'condição, fez à Europa e à Itália; vê no seu tempo males semelhantes aos do século XII, e '
                           'exorta os bispos a dar a conhecer a Ordem Terceira e os cristãos a entrar nela.',
    'grande-munus': 'Carta encíclica de Leão XIII, de 30 de setembro de 1880, sobre os santos Cirilo e Metódio, os '
                    'irmãos de Tessalônica que levaram o Evangelho aos povos eslavos no século IX: o Papa conta a vida '
                    'e a missão deles, lembra que essa missão foi aprovada pelos Papas, que em Roma os ouviram, os '
                    'fizeram Bispos e permitiram a língua eslava na liturgia, recorda o cuidado dos seus Predecessores '
                    'com os eslavos e estende a festa dos dois santos, no dia 5 de julho, à Igreja inteira.',
    'communium-rerum': ('Carta encíclica de São Pio X, de 21 de abril de 1909, festa de Santo Anselmo, no oitavo '
                        'centenário da sua morte. O Papa agradece as provas de união com a Sé Apostólica, apresenta '
                        'Anselmo como modelo de santidade e de doutrina e como defensor da liberdade da Igreja contra '
                        'os príncipes, denuncia a guerra movida à Igreja de fora e a de dentro, o modernismo, e '
                        'propõe o método de Anselmo, a fé que procura entender, como caminho entre o racionalismo '
                        'e o medo da razão.'),
    'dall-alto': ('Carta encíclica de Leão XIII aos bispos, ao clero e ao povo da Itália, de 15 de outubro de 1890, '
                  'escrita em italiano, sobre a guerra que a maçonaria movia à religião no novo Reino da Itália. O '
                  'Papa recapitula os fatos: a queda do poder temporal dos Papas, a supressão das Ordens religiosas, '
                  'o serviço militar dos clérigos, as leis sobre os bens da Igreja e as obras pias, o código penal de '
                  '1889 e a escola sem religião, tudo segundo o programa das seitas. Protesta contra isso, pede aos '
                  'bispos que instruam o povo sobre o perigo que corre a fé e aos católicos que a defendam unidos; e '
                  'mostra que essa guerra também faz mal à Itália, na moral pública, diante do socialismo e na '
                  'política, enquanto a liberdade da Igreja lhe daria paz e grandeza.'),
    'editae-saepe': ('Carta encíclica de São Pio X, de 26 de maio de 1910, no terceiro centenário da canonização de '
                     'São Carlos Borromeu, arcebispo de Milão: o santo como modelo do verdadeiro restaurador da Igreja, '
                     'contra os falsos reformadores do século XVI e os modernistas de agora, e os meios que ele usou: '
                     'a defesa da fé, o ensino da doutrina cristã, a pregação, os sacramentos e a obediência à Sé '
                     'Apostólica.'),
    'doctoris-angelici': ('Motu proprio de São Pio X, de 29 de junho de 1914, dado para a Itália e as ilhas adjacentes, '
                          'sobre o estudo de Santo Tomás de Aquino nas escolas católicas. Em 1910, na _Sacrorum '
                          'antistitum_, o Papa mandara seguir «sobretudo» a filosofia de Santo Tomás; como alguns '
                          'entenderam que podiam seguir qualquer escolástico, mesmo contra os princípios dele, o '
                          'documento declara que esses princípios são o fundamento da ciência das coisas naturais e '
                          'divinas, e manda que nas faculdades de teologia a _Suma Teológica_ seja o texto das aulas, '
                          'explicada em latim. Menos de um mês depois, a Congregação dos Estudos aprovou as 24 teses '
                          'tomistas, que aplicam este documento; Pio X morreu em 20 de agosto.'),
    'teses-tomistas-1914': 'Decreto da Sagrada Congregação dos Estudos, de 27 de julho de 1914, dado por mandato de São Pio X '
                           'um mês depois do motu proprio _Doctoris Angelici_: mestres de filosofia de vários institutos '
                           'propuseram vinte e quatro teses, e a Congregação responde que elas contêm os princípios e as '
                           'sentenças maiores de Santo Tomás. As teses vão do ato e da potência à essência e ao ser, à '
                           'matéria e à forma, à alma e ao conhecimento, e terminam nas provas da existência de Deus e na '
                           'criação.',
    'in-praeclara-summorum': 'Carta encíclica de Bento XV, de 30 de abril de 1921, aos professores e alunos das letras '
                             'do mundo católico, no sexto centenário da morte de Dante Alighieri. O Papa mostra o '
                             'poeta como filho fiel da Igreja, discípulo de Santo Tomás, que pôs na _Divina Comédia_ a '
                             'doutrina católica inteira; recorda a sua reverência pela Escritura, pela Igreja e pelo '
                             'Papa, explica as palavras duras contra os Papas do seu tempo, e pede que as escolas o '
                             'leiam como poeta cristão, sem tirar a religião do ensino.',
    'rerum-orientalium': ('Carta encíclica de Pio XI, de 8 de setembro de 1928, sobre a promoção dos estudos orientais. '
                          'O Papa lembra o que os seus predecessores fizeram, desde a Idade Média, para conhecer melhor '
                          'os cristãos do Oriente, conta como deu ao Pontifício Instituto Oriental, fundado por Bento XV, '
                          'uma sede própria e a direção da Companhia de Jesus, e pede aos bispos que ao menos um '
                          'professor de cada seminário ensine as coisas orientais, para preparar a volta dos orientais '
                          'separados à unidade da Igreja.'),
    'exeunte-iam-anno': 'Carta encíclica de Leão XIII a todos os bispos e fiéis, do Natal de 1888, no fim do ano do seu '
                        'jubileu sacerdotal. O Papa agradece as felicitações do ano e vê nelas um despertar da fé; '
                        'depois, como pai que fala aos filhos, mostra como os costumes do tempo se afastam do '
                        'Evangelho e ensina o remédio: a luta constante contra as paixões, a oração e a fé. No fim, '
                        'exorta os sacerdotes a serem luz pelo exemplo e lembra que a Igreja, atacada, não é vencida.',
    'pastoralis-officii': ('Carta encíclica de Leão XIII aos arcebispos e bispos da Alemanha e da Áustria-Hungria, de '
                           'setembro de 1891 (o Denzinger e o site da Santa Sé dão o dia 12; as _Acta_ imprimem no fecho '
                           'o dia 22, o mesmo da _Octobri mense_, que vem logo antes no volume), em resposta à carta em '
                           'que os bispos lhe contavam que o duelo era frequente nos seus povos, também entre católicos. '
                           'O Papa mostra que a lei natural e a revelada proíbem matar ou ferir fora da causa pública, '
                           'a não ser em defesa da própria vida, e expor a vida sem razão; lembra as penas da Igreja, '
                           'de Alexandre III a Pio IX; responde aos que defendem o duelo pela honra, pelo medo de passar '
                           'por covarde ou pela virtude militar; e pede aos bispos que formem os jovens, que poderiam até '
                           'comprometer-se entre si a nunca se bater em duelo.'),
    'magnae-dei-matris': 'Carta encíclica de Leão XIII, de 8 de setembro de 1892, a quarta do Papa sobre o Rosário, '
                         'escrita às vésperas dos cinquenta anos da sua sagração episcopal. Ele conta a devoção que '
                         'tem a Maria desde a infância, lembra a vitória sobre os albigenses e mostra no Rosário três '
                         'bens: a oração à Mãe de Misericórdia, a fé guardada pela meditação dos mistérios e o exemplo '
                         'de Cristo e da Virgem para a vida. Recomenda o Rosário à Associação da Sagrada Família, '
                         'confirma as indulgências de outubro e pede orações pela Igreja e pelo próprio Papa.',
    'laetitiae-sanctae': 'Carta encíclica de Leão XIII aos bispos do mundo, de 8 de setembro de 1893, escrita no ano do '
                         'seu jubileu episcopal, uma das que dedicou ao Rosário. O Papa aponta três males que corroem a '
                         'sociedade, o fastio da vida simples e de trabalho, o horror ao sofrimento e o esquecimento '
                         'da vida futura, e propõe para cada um o remédio de um grupo de mistérios: os gozosos, com o '
                         'exemplo da casa de Nazaré; os dolorosos, com a paciência de Cristo e da Mãe; os gloriosos, '
                         'que mostram o céu sem desprezar a terra. No fim, recomenda as confrarias do Rosário.',
    'iucunda-semper': 'Carta encíclica de Leão XIII aos bispos e Ordinários, de 8 de setembro de 1894, mais uma do '
                      'Papa sobre o Rosário: em vez de repetir o que já disse, ele mostra por que o Rosário dá confiança '
                      'a quem reza e move a misericórdia de Maria. Percorre os mistérios gozosos, dolorosos e gloriosos, '
                      'em que aparece o papel da Virgem na salvação, e a oração vocal, em que a graça desce de Deus a '
                      'Cristo, de Cristo à Virgem e da Virgem a nós; elogia o Rosário como modo de rezar ao alcance '
                      'de todos. No fim, lamenta as ofensas feitas a Cristo nos teatros da Itália e pede outubro '
                      'dedicado ao Rosário, com as indulgências já concedidas.',
    'adiutricem': 'Carta encíclica de Leão XIII, de 5 de setembro de 1895, mais uma do Papa sobre o Rosário, '
                  'dedicada à volta dos cristãos separados, sobretudo os do Oriente. Mostra Maria como mãe que Cristo '
                  'deu aos homens na cruz, mãe da Igreja desde o Cenáculo e dispensadora das graças depois da Assunção, '
                  'que sempre guardou a fé e a unidade (lembra o Concílio de Éfeso e a devoção dos orientais a ela). '
                  'Pede o Rosário de outubro pela unidade, recorda os Papas que o levaram ao Oriente e anuncia a '
                  'pedra fundamental do templo do Rosário em Patras, na Grécia.',
    'depuis-le-jour': 'Carta encíclica de Leão XIII, de 8 de setembro de 1899, aos arcebispos, bispos e clero da França, '
                      'escrita em francês, sobre a formação do clero: os Seminários Menores e Maiores, o latim e as '
                      'belas-letras, a filosofia (contra um subjetivismo «de origem protestante»), a teologia escolástica, '
                      'a Escritura, a história da Igreja e o direito canônico; depois, aos sacerdotes, o zelo com '
                      'discrição, a obediência aos Bispos, a santidade de vida e a prudência diante das novidades; no '
                      'fim, trechos da carta pastoral que o Papa, então bispo de Perúgia, escrevera ao seu clero em 1866.',
    'iucunda-sane': ('Carta encíclica de São Pio X, de 12 de março de 1904, festa de São Gregório Magno, no décimo '
                     'terceiro centenário da sua morte: o Papa recorda a obra de Gregório num tempo de ruína e a sua '
                     'confiança na força divina da Igreja; denuncia a negação do sobrenatural, que corrompe a ciência, '
                     'a crítica histórica e os costumes; e pede aos bispos pregação firme, caridade e grande cuidado na '
                     'escolha e na formação do clero.'),
    'il-fermo-proposito': ('Carta encíclica de São Pio X aos bispos da Itália, de 11 de junho de 1905, festa de '
                           'Pentecostes, escrita em italiano, sobre a ação católica, isto é, o conjunto das obras dos '
                           'leigos católicos. O Papa mostra que a Igreja, ao restaurar todas as coisas em Cristo, '
                           'restaura também a civilização cristã; pede que os que se dedicam à ação católica sejam '
                           'católicos a toda prova e que ela se aplique sobretudo à questão social, com a _União '
                           'popular_ e as obras econômicas; admite, em casos particulares e a pedido dos Bispos, '
                           'dispensa da proibição de os católicos italianos participarem do poder legislativo; '
                           'subordina as obras à autoridade '
                           'da Igreja e dos Bispos; e adverte o clero contra o perigo de se perder nos interesses materiais.'),
    'gravissimo-officii': 'Carta encíclica de São Pio X, de 10 de agosto de 1906, aos Arcebispos e Bispos da França, seis '
                          'meses depois da _Vehementer Nos_: ouvida a assembleia dos bispos, o Papa declara que as '
                          'associações cultuais, que a lei de separação de 1905 mandava formar para o culto, não podem '
                          'constituir-se sem violar os direitos da Igreja, e proíbe também tentar outro tipo de '
                          'associação enquanto a lei não garantir a autoridade do Papa e dos bispos sobre os bens e os '
                          'templos; aos bispos manda organizar o culto com os meios que o direito comum permite, e aos '
                          'católicos pede união, constância e nenhuma violência.',
    'haerent-animo': ('Exortação de São Pio X ao clero católico, de 4 de agosto de 1908, no quinquagésimo aniversário '
                      'da sua ordenação sacerdotal. O Papa lembra que o sacerdote não é santo só para si, mas para o '
                      'povo, e que sem santidade de vida nada valem a doutrina e a atividade; aponta os meios de '
                      'guardá-la: a oração, a meditação de cada dia, a leitura dos livros piedosos, o exame de '
                      'consciência e a confissão; e recomenda os retiros, anual e mensal, e as associações de '
                      'sacerdotes.'),
    'principi-apostolorum-petro': ('Carta encíclica de Bento XV, de 5 de outubro de 1920, que declara Santo Efrém, o '
                                   'Sírio, Doutor da Igreja universal. O Papa parte do primado de Pedro, centro da fé '
                                   'e da caridade, ao qual os Padres do Oriente recorriam; conta a vida do diácono de '
                                   'Edessa, mestre da Escritura, poeta e músico que pôs a doutrina em hinos, e cita os '
                                   'seus versos sobre a Missa, sobre Maria e sobre Pedro; propõe-no como exemplo aos '
                                   'povos do Oriente e aos que ensinam, e pede a volta dos orientais separados à '
                                   'unidade com Roma.'),
    'sacra-propediem': 'Carta encíclica de Bento XV, de 6 de janeiro de 1921, festa da Epifania, no sétimo centenário da '
                       'Ordem Terceira de São Francisco. O Papa, terciário franciscano desde 1882, defende o verdadeiro '
                       'rosto do santo contra a imagem dos modernistas, lembra como Francisco abriu aos leigos a vida '
                       'religiosa e mostra no espírito da Ordem Terceira, de caridade, paz, pobreza e penitência, o '
                       'remédio para a ânsia de riqueza e de prazer do seu tempo, com palavras sobre as modas e as danças; '
                       'pede aos bispos que a façam crescer e concede indulgências para o centenário.',
    'fausto-appetente-die': ('Carta encíclica de Bento XV, de 29 de junho de 1921, festa de São Pedro e São Paulo, no '
                             'sétimo centenário da morte de São Domingos. O Papa, que tinha sido arcebispo de Bolonha, '
                             'onde está o túmulo do santo, mostra as três marcas da pregação dominicana: a doutrina '
                             'sólida (as disputas com os albigenses, as casas junto das universidades, Santo Tomás), a '
                             'obediência à Sé Apostólica (o sonho de Inocêncio III, Santa Catarina de Sena, São Pio V e '
                             'Lepanto) e a piedade para com Maria, pelo Rosário. Pede aos dominicanos que preguem, aos '
                             'Terceiros que ensinem a doutrina cristã ao povo, e a todos que espalhem o Rosário.'),
    'rerum-omnium-perturbationem': ('Carta encíclica de Pio XI, de 26 de janeiro de 1923, no terceiro centenário da morte de '
                                    'São Francisco de Sales: a santidade é dever de todos, e não de poucos, e o Santo a '
                                    'mostrou possível no meio do mundo, pela vida, pela mansidão e pelos livros (a _Filoteia_, '
                                    'o _Tratado do amor de Deus_, as _Controvérsias_). O Papa pede que o centenário se celebre '
                                    'até 28 de dezembro e dá São Francisco de Sales por Padroeiro dos escritores católicos.'),
    'ecclesiam-dei': ('Carta encíclica de Pio XI, de 12 de novembro de 1923, no terceiro centenário do martírio de São '
                      'Josafá, arcebispo de Polotsk, de rito oriental, morto em 1623 pela união dos rutenos com Roma. '
                      'O Papa lembra a unidade da Igreja sob Pedro, a separação dos bizantinos e as tentativas de união '
                      'com os eslavos orientais, até a de Brest (1596); conta a vida e a morte de Josafá, fala das '
                      'desgraças dos povos eslavos depois da guerra e pede, para a volta dos separados, caridade, '
                      'conhecimento mútuo entre latinos e orientais, oração, a Eucaristia e a devoção a Maria.'),
    'rite-expiatis': 'Carta encíclica de Pio XI, de 30 de abril de 1926, no sétimo centenário da morte de São Francisco '
                     'de Assis. Descreve a época difícil em que ele viveu, as suas virtudes (a pobreza, a humildade, a '
                     'obediência à Igreja, a castidade e a penitência, a caridade) e a reforma que trouxe à sociedade, '
                     'sobretudo pela Ordem Terceira. Recusa a imagem de um Francisco só poeta e amigo da natureza, ou '
                     'rebelde à Igreja, e pede às três Ordens franciscanas e aos bispos que o façam imitar.',
    'mens-nostra': ('Carta encíclica de Pio XI, de 20 de dezembro de 1929, no dia em que completava cinquenta anos de '
                    'sacerdócio, para deixar como lembrança do Jubileu daquele ano o uso dos Exercícios Espirituais. '
                    'O Papa mostra o que os retiros fazem pelo homem e pelo apóstolo, conta a sua história, de Cristo '
                    'e do Cenáculo a Santo Inácio de Loyola e a São Carlos Borromeu, recomenda-os à Cúria, aos bispos, '
                    'aos sacerdotes, aos religiosos, à Ação Católica e aos operários, pede que se façam em retiro, com '
                    'tempo bastante e pelo método de Santo Inácio, e aconselha o recolhimento mensal.'),
    'nova-impendet': ('Carta encíclica de Pio XI, de 2 de outubro de 1931, festa dos Santos Anjos da Guarda, a todo o '
                      'episcopado, diante da crise econômica de 1929: o Papa pede a todos um esforço de caridade para '
                      'socorrer os pobres, os desempregados e sobretudo as crianças no inverno que chega, repete a '
                      'advertência contra a corrida aos armamentos, que agrava a crise, e manda que se façam nas igrejas '
                      'três dias de preces na festa de Cristo Rei.'),
    'ingravescentibus-malis': 'Carta encíclica de Pio XI, de 29 de setembro de 1937, festa de São Miguel Arcanjo, a '
                              'todo o episcopado, sobre o Rosário. Diante do comunismo, do culto pagão do Estado e '
                              'da propaganda ateia, o Papa lembra o socorro de Maria na história da Igreja, explica '
                              'as orações e os mistérios do Rosário, responde aos que o desprezam como repetição, '
                              'pede que em outubro se reze por toda parte e recomenda o Rosário em família. No fim, '
                              'agradece a sua cura e repara uma injúria feita à Virgem na Polônia.',
    'dum-acerbissimas': 'Breve de Gregório XVI, de 26 de setembro de 1835, que condena as obras do teólogo '
                         'Georg Hermes, professor em Münster e em Bonn (1775-1831). O Papa lamenta os que, a pretexto '
                         'de defender a religião, a minam com a filosofia; expõe o exame das obras, feito por teólogos '
                         'de língua alemã, por outros mestres e pelos cardeais inquisidores, que apontam os erros '
                         'sobre a fé, a Escritura, a tradição, a razão, a graça e o pecado original; e proíbe os '
                         'livros, mandando pô-los no Índice.',
    'inter-sodalicia': 'Carta apostólica de Bento XV, em forma de breve, de 22 de março de 1918 (festa das Sete Dores '
                        'da Virgem), que concede indulgências ao Sodalício de Nossa Senhora da Boa Morte, fundado pelos '
                        'Presbíteros de Santa Maria de Tinchebray, e aos fiéis que rezem certas orações por uma santa '
                        'morte. Na introdução, o Papa diz por que a Virgem das Dores é Padroeira da boa morte: ela '
                        'padeceu com o Filho, imolou-o pela salvação dos homens e, por isso, «redimiu com Cristo o gênero '
                        'humano». Seguem-se as indulgências e, anexas, a breve oração _Recordare, Virgo_ e o Ritmo '
                        '_Ave, Mater dolorosa_.',
    'cum-quorumdam': 'Constituição de Paulo IV, dada em Roma, junto de São Marcos, em 7 de agosto de 1555, contra os que '
                     'negam a Trindade, a divindade de Cristo, a sua concepção virginal, a redenção ou a maternidade '
                     'divina e a virgindade perpétua de Maria. Dá três meses (e mais três, para provar a abjuração) '
                     'para voltar à fé, absolve e reabilita os que abjurarem, e manda tratar como relapsos, a entregar '
                     'à cúria secular, os que não voltarem e os que no futuro caírem nesses erros.',
    'cum-sicut-accepimus': 'Carta de Pio II, dada em Mântua em 14 de novembro de 1459, que dá notícia da sentença do auditor '
                           'Bernardo de Bosco e do inquisidor Tiago de Bréscia contra Zanino de Solcia, cônego de Bérgamo, por nove '
                           'erros (o fim natural do mundo, a salvação de todos os cristãos, outro mundo antes de Adão, a Paixão '
                           'por necessidade dos astros, o furto sem pecado mortal e outros) e manda recluí-lo num mosteiro de clausura estreita.',
    'licet-ea-quae': 'Bula de Sisto IV, de 9 de agosto de 1479, que confirma o juízo dado em Alcalá de Henares '
                      'pelo arcebispo de Toledo e por mestres e doutores sobre as proposições de Pedro de Osma, '
                      'mestre em Salamanca, acerca da confissão e dos sacramentos: a confissão dos pecados em '
                      'espécie vem de estatuto da Igreja e não de direito divino, os pecados mortais se apagam só '
                      'pela contrição, a confissão não precisa ser secreta, não se deve absolver antes de cumprida '
                      'a penitência, o Papa não pode remitir a pena do purgatório nem dispensar no que a Igreja '
                      'universal estabeleceu, e a penitência dá a graça por natureza e não por instituição. O Papa '
                      'declara todas elas falsas, errôneas, escandalosas e contendo heresia manifesta, e manda '
                      'proceder como contra hereges contra os seguidores que não abjurarem.',
    'formula-de-auxiliis': 'Fórmula comunicada por Paulo V, em 5 de setembro de 1607, aos Gerais dos Dominicanos e dos '
                            'Jesuítas, ao fim das congregações _de auxiliis_, que desde 1598 discutiam a doutrina de '
                            'Molina sobre a graça. O Papa despede os teólogos sem sentença, promete a declaração a seu '
                            'tempo e proíbe que uma parte censure a outra.',
    'pastorale-officium': 'Breve de Paulo III, de 29 de maio de 1537, ao cardeal Tavera, arcebispo de Toledo, sobre a '
                           'liberdade dos índios da América: o Imperador Carlos V proibira que os índios fossem '
                           'escravizados ou despojados dos seus bens, e o Papa, considerando que eles, embora fora da '
                           'Igreja, são homens capazes da fé e da salvação, manda ao cardeal proibir isso a todos, '
                           'sob pena de excomunhão _latae sententiae_ reservada à Santa Sé. Poucos dias depois, o '
                           'Papa declarou o mesmo na bula _Sublimis Deus_ (2 de junho).',
    'regimini-universalis': 'Constituição de Calisto III, de 6 de maio de 1455, sobre o contrato de censo. A pedido do '
                             'bispo e do clero de Merseburgo, o Papa, seguindo Martinho V, declara lícito o costume '
                             'alemão de vender rendas anuais sobre imóveis, com resgate pelo vendedor, e obriga os '
                             'vendedores a pagá-las; manda os decanos de Magdeburgo, Naumburgo e Halberstádio '
                             'defender os compradores.',
    'cum-ad-aures': 'Decreto da Sagrada Congregação dos Cardeais Intérpretes do Concílio de Trento, aprovado por '
                     'Inocêncio XI e datado de 12 de fevereiro de 1679, sobre a comunhão frequente e cotidiana. A '
                     'Congregação soube que, em certas dioceses, se dizia que a comunhão cotidiana é de direito divino '
                     'e se cometiam abusos na sua administração (levá-la em bolsa a quem está em casa ou na cama, dar '
                     'várias hóstias ou hóstias maiores, confessar os pecados veniais a sacerdote sem aprovação). '
                     'Responde que nem os Padres nem Trento fixaram dias de comungar, que a frequência dos leigos e dos '
                     'casados se deixa ao juízo dos confessores, segundo a pureza de consciência e o fruto de cada um, '
                     'sem afastar ninguém da comunhão frequente; e manda os bispos, párocos e confessores repreender '
                     'quem diz que a comunhão cotidiana é de direito divino e corrigir os abusos.',
    'inter-multiplices-1690': 'Constituição de Alexandre VIII, de 4 de agosto de 1690, que '
                               'declara nulos, desde o princípio, os atos da assembleia do clero da '
                               'França de 1682: a extensão do direito de regalia a todas as Igrejas do Reino e a '
                               'declaração dos quatro artigos sobre o poder eclesiástico, a chamada Declaração '
                               'galicana. O Papa não discute os artigos nem lhes dá censura teológica: anula tudo o '
                               'que a assembleia fez e decretou, com o que dela se seguiu.',
    'detestabilem': 'Constituição apostólica de Bento XIV, de 10 de novembro de 1752, sobre o duelo. O Papa lembra as '
                     'penas dos seus predecessores e do Concílio de Trento contra os duelistas e os que os ajudam; '
                     'condena, como falsas, escandalosas e perniciosas, cinco proposições que desculpam o duelo (do '
                     'militar que perderia o posto, de quem sabe que a luta será impedida, do chefe que teme perder a '
                     'fama, do estado de natureza e da cidade mal governada); proíbe-as sob pena de excomunhão '
                     'reservada ao Romano Pontífice; renova as constituições anteriores, tira do homicida em duelo a '
                     'imunidade do asilo sagrado, priva da sepultura eclesiástica quem morre de ferida de duelo e '
                     'exorta os príncipes a fazer cumprir as leis.',
    'deessemus-nobis': 'Carta de Pio VI ao bispo de Mottola, no Reino de Nápoles, de 16 de setembro de 1788. O bispo, '
                        'delegado pelo rei de Nápoles, julgara em apelação a causa de nulidade do matrimônio do Duque de '
                        'Maddaloni e declarara o matrimônio nulo. O Papa lhe diz que a sentença é írrita e vã: o '
                        'matrimônio é sacramento, e por isso todas as causas matrimoniais, sem exceção nem limitação, '
                        'pertencem só aos juízes eclesiásticos (Trento, sessão 24, cânon 12); nem o juízo «de puro fato» '
                        'cabe aos leigos; um bispo, ademais, não pode julgar em apelação a sentença de um arcebispo, '
                        'nem ser delegado do poder civil. Lembra as penas dos cânones, pede-lhe a absolvição da Sé '
                        'Apostólica e a declaração pública da nulidade da sentença, e censura-lhe ainda o título «Bispo '
                        'pela graça do Rei».',
    'etsi-fraternitatis': 'Breve de Pio VII a Karl Theodor von Dalberg, arcebispo de Mogúncia, de 8 de outubro de '
                           '1803, em resposta a perguntas dos párocos do Palatinado e de Baden: as leis civis '
                           'declaravam válidos os divórcios decretados pelos consistórios protestantes e permitiam '
                           'novas núpcias dos divorciados com católicos. O Papa responde que a sentença de um '
                           'tribunal leigo ou de um consistório acatólico não vale nada diante da Igreja, que os '
                           'párocos não podem assistir a essas núpcias, que seriam adultério, e dá a regra para '
                           'os que, arrependidos, voltam aos sacramentos.',
    'singulari-nobis': 'Breve de Bento XIV ao Cardeal Henrique, Duque de York, de 9 de fevereiro de 1749. O Cardeal '
                       'estava para batizar um judeu casado com uma protestante, e discutia-se se o matrimônio, '
                       'contraído antes do batismo, devia ser repetido. O Papa responde que sim: examina a lei de '
                       'Moisés e as leis imperiais quanto ao homem, e o costume da Igreja quanto à mulher, e conclui que o '
                       'impedimento de disparidade de culto tornava írrito o matrimônio. No caminho afirma, entre '
                       'outras coisas, que o batizado por um herege se torna membro da Igreja e continua sujeito às '
                       'suas leis. Pede que o matrimônio se renove diante do Pároco, na forma de Trento.',
    'acerbissimum-vobiscum': 'Alocução de Pio IX aos cardeais, proferida em consistório secreto em 27 de setembro de '
                             '1852. O Papa denuncia as leis da República da Nova Granada (a atual Colômbia) contra a '
                             'Igreja: a expulsão dos jesuítas, a supressão do foro eclesiástico, a nomeação dos párocos '
                             'por assembleias paroquiais, o confisco de rendas e a perseguição ao Arcebispo de Bogotá '
                             'e a outros Prelados que resistiram. Reprova e declara nulos esses decretos, adverte os '
                             'seus autores das censuras da Igreja e recorda a doutrina sobre o matrimônio, que entre '
                             'os fiéis não pode existir sem ser Sacramento. O _Syllabus_ (1864) tirou desta alocução '
                             'oito de suas proposições.',
    'mirabilis-illa-constantia': 'Dois textos de 1875, reunidos como o Denzinger os dá (DH 3112-3117): a declaração coletiva dos bispos da '
        'Alemanha (janeiro e fevereiro, em alemão) contra a circular do chanceler Bismarck, segundo a qual o '
        'Concílio Vaticano I teria feito do Papa um soberano absoluto e dos bispos seus funcionários, e a carta '
        'apostólica de Pio IX, de 2 de março (em latim), que aprova a declaração como a genuína doutrina do Concílio.',
    'ab-aegyptiis': 'Carta de Gregório IX aos mestres de teologia da Universidade de Paris, de 7 de julho de 1228, '
                     'dada em Perúgia, conhecida pelas palavras iniciais «Ab Aegyptiis argentea», «Os vasos de prata '
                     'dos egípcios». A filosofia pode ser tomada como os hebreus tomaram dos egípcios os vasos de prata '
                     'e de ouro, por empréstimo e para ornato, e não para a servidão. O Papa censura os que, «inchados '
                     'como odres», inclinam a inteligência da página sagrada à doutrina filosófica das coisas '
                     'naturais e obrigam a rainha, a teologia, a servir à serva; lembra que a natureza nada pode para '
                     'a salvação sem a graça e que não tem mérito a fé a que a razão oferece a prova; e manda que '
                     'ensinem a pureza teológica sem o fermento da ciência mundana, contentes com os termos postos '
                     'pelos Padres.',
    'transiturus': 'Bula de Urbano IV, de 11 de agosto de 1264, dirigida a todos os bispos, que institui a festa do '
                    'Corpo de Cristo (_Corpus Christi_) para a quinta-feira depois da oitava de Pentecostes. '
                    'Estando para passar deste mundo ao Pai, Cristo instituiu o sacramento do seu Corpo e Sangue '
                    'como memorial do seu amor, em que está presente na sua própria substância, e se deu em alimento, '
                    'para que o homem, caído pelo alimento da árvore, fosse levantado pelo da vida. O Papa explica '
                    'por que a Igreja, ocupada na Quinta-feira Santa, precisa de uma festa só deste sacramento, '
                    'como tem a de Todos os Santos; manda celebrá-la e concede indulgências aos que assistirem aos '
                    'ofícios. Clemente V a confirmou no Concílio de Vienne (1311) e a inseriu na constituição «Si Dominum», '
                    'que entrou nas Clementinas (1317), e é por elas que a festa entrou no direito comum da Igreja.',
    'sub-catholicae-professione': 'Carta de Inocêncio IV ao bispo de Túsculo, legado da Sé Apostólica junto aos '
                                   'gregos, de 6 de março de 1254, conhecida pelas palavras iniciais. Responde '
                                   'a uma consulta sobre as divergências entre o arcebispo latino de Nicósia e '
                                   'os bispos gregos de Chipre e fixa os pontos em que se tolera o rito grego e '
                                   'aqueles em que se exige o uso da Igreja Romana: unções do Batismo e '
                                   'crisma, Eucaristia, horas da missa, confissão por sacerdotes casados, '
                                   'ordens menores, segundas núpcias e graus de parentesco. Contém também a '
                                   'doutrina do Purgatório (com o nome, que se pede aos gregos que adotem), do '
                                   'castigo imediato dos que morrem em pecado mortal e da entrada imediata no '
                                   'céu das almas sem culpa nem pena.',
    'gloriosam-ecclesiam': 'Constituição de João XXII, de 23 de janeiro de 1318, dada em Avinhão a todos os patriarcas, '
                            'arcebispos e bispos, contra os fraticelos, franciscanos que se separaram da Ordem e da '
                            'obediência aos seus superiores e se refugiaram na Sicília, sob Henrique de Ceva. O Papa conta '
                            'como Nicolau IV e Clemente V os tinham tratado, e enumera cinco erros: que há duas Igrejas, '
                            'uma carnal e rica, governada pelo Papa, e outra espiritual e pobre, que seria só a deles; que '
                            'os sacerdotes e ministros da Igreja não têm jurisdição nem podem conferir os sacramentos; que '
                            'jurar é sempre pecado, como diziam os valdenses; que sacerdotes em pecado não confeccionam os '
                            'sacramentos; e que o Evangelho só neles está cumprido. Refuta cada um, declara nulos os atos '
                            'deles e manda aos prelados que os prendam, examinem e punam, com o auxílio do braço secular.',
    'licet-iuxta-doctrinam': 'Constituição de João XXII, de 23 de outubro de 1327, dada em Avinhão, contra Marsílio de '
                              'Pádua e João de Jandun, autores do _Defensor pacis_, protegidos de Luís da Baviera. O Papa '
                              'recolhe cinco artigos do livro e refuta cada um: que Cristo pagou o tributo por obrigação e '
                              'que os bens da Igreja estão sujeitos ao imperador; que Pedro não foi mais cabeça da Igreja '
                              'que os outros Apóstolos, e Cristo não deixou vigário; que ao imperador cabe instituir, '
                              'corrigir e depor o papa; que todos os sacerdotes têm, por instituição de Cristo, igual '
                              'autoridade, e a diferença vem do imperador; que a Igreja não pode punir ninguém com pena '
                              'coativa sem a concessão do imperador. No fim, narra a citação dos dois, declara-os hereges '
                              'e heresiarcas, condena os artigos e o livro e proíbe aos fiéis acolher ou ajudar os autores.',
    'antiquorum-habet': 'Bula de Bonifácio VIII, de 22 de fevereiro de 1300, que institui o primeiro jubileu. '
                         'O Papa confirma as antigas indulgências de quem visita a basílica dos Apóstolos em '
                         'Roma e concede perdão plenísimo de todos os pecados, no ano de 1300 e em cada ano '
                         'centésimo seguinte, aos penitentes e confessados que visitarem as basílicas de São '
                         'Pedro e de São Paulo: ao menos trinta dias, contínuos ou intercalados, os romanos; '
                         'quinze, os peregrinos e forasteiros.',
    'ex-gravi-ad-nos': 'Decreto do Concílio de Vienne (XV ecumênico), de 6 de maio de 1312, hoje nas '
                        '_Clementinas_ (V,5,un.). Condena os estatutos de certas comunidades que permitiam '
                        'exigir usuras e impediam a sua devolução, e excomunga os oficiais que os fizerem, '
                        'escreverem ou aplicarem; manda exibir os livros de contas dos usurários; e decreta '
                        'que seja punido como herege quem afirmar pertinazmente que exercer usuras não é pecado.',
    'constanca-sessao-13': 'Decreto da sessão XIII do Concílio de Constança, de 15 de junho de 1415, contra os que '
                           'afirmavam que o povo leigo devia comungar sob as duas espécies, de pão e de vinho. O Concílio '
                           'declara que, embora Cristo tenha instituído e ministrado o sacramento sob as duas espécies, o '
                           'costume aprovado da Igreja, de dar aos leigos só a espécie do pão, tem valor de lei e não pode '
                           'ser mudado sem a autoridade da Igreja, pois o Corpo e o Sangue de Cristo estão inteiros sob '
                           'cada espécie; manda punir como hereges os que ensinarem o contrário.',
    'quilibet-tyrannus': 'Decreto da sessão XV do Concílio de Constança, de 6 de julho de 1415, que condena a proposição '
                         '«Qualquer tirano pode e deve ser morto», sustentada pelo teólogo Jean Petit para justificar o '
                         'assassinato do duque de Orléans. O Concílio declara a doutrina errônea na fé e nos costumes, '
                         'reprova-a como herética e escandalosa e manda punir como hereges os que a afirmarem com pertinácia.',
    'inter-multiplices-1515': 'Bula de Leão X, lida e aprovada na décima sessão do Concílio de Latrão V, em 4 de maio de 1515. '
                              'Diante da controvérsia entre mestres e doutores sobre se os montes de piedade, que emprestam aos '
                              'pobres e recebem só o necessário para as despesas dos seus ministros, são usurários, o concílio declara e '
                              'define que não o são e que é meritório louvá-los e pregá-los, embora fosse mais perfeito que fossem '
                              'inteiramente gratuitos; proíbe pregar ou discutir contra essa declaração, sob excomunhão _latae sententiae_.',
    'in-eam-pro-nostro': 'Constituição de São Pio V, de 28 de janeiro de 1571, sobre os câmbios. O Papa lembra que o uso '
                         'legítimo do câmbio, nascido da necessidade e da utilidade pública, é pervertido para encobrir a '
                         'usura; condena os câmbios chamados secos, em que a letra nunca chega ao seu destino, e as '
                         'práticas que lhes são semelhantes, declara usurário o adiamento do pagamento por lucro e proíbe '
                         'estipular interesse certo e determinado; fixa as feiras e os prazos dos câmbios reais e sujeita os '
                         'infratores às penas dos cânones contra os usurários e contra os monopólios.',
    'gaudemus-in-domino': 'Carta decretal de Inocêncio III ao bispo de Tiberíades, de 1201, conhecida pelas palavras '
                           '«Gaudemus in Domino»: «alegramo-nos no Senhor». Respondendo a um bispo dos Estados '
                           'latinos do Oriente, diante de muitos pagãos que se convertiam, o Papa ensina que o '
                           'matrimônio existe também entre infiéis e que o batismo não o dissolve; que os convertidos '
                           'unidos em graus de parentesco só proibidos pela lei canônica podem permanecer unidos; que '
                           'os pagãos não podem conservar várias mulheres, porque a pluralidade de mulheres '
                           'nunca foi lícita senão por revelação divina, como a dos patriarcas; e que o repúdio feito segundo o rito pagão '
                           'não permite tomar outra enquanto a repudiada vive, salvo se ela recusar coabitar com ele '
                           'ou o fizer em ofensa ao Criador. Entrou nas _Decretais_ de Gregório IX (X 4.19.8).',
    'debitum-officii': 'Carta decretal de Inocêncio III a um bispo de Metz, de 28 de agosto de 1206, conhecida pelas palavras '
                        '«Debitum officii pontificalis»: «cumpres o dever do ofício pontifical». Respondendo a duas dúvidas, '
                        'o Papa ensina que um judeu que se batizou a si mesmo, estando só, deve ser batizado por outro, '
                        'porque entre quem batiza e quem é batizado tem de haver distinção, como entre quem gera e quem '
                        'nasce; mas que, se tivesse morrido logo, teria ido para a pátria pela fé do sacramento. Depois, '
                        'sobre a bigamia que impede o sacerdócio, decide que não é impedido quem desposou uma mulher '
                        'conduzida a outro homem e não conhecida por ele, porque nenhum dos dois dividiu a sua carne.',
    'apostolicam-sedem': 'Carta decretal de Inocêncio II ao bispo de Cremona, entre 1130 e 1143, conhecida pelas palavras '
                          '«Apostolicam Sedem»: «a Sé Apostólica». O bispo consultara o Papa sobre um presbítero que '
                          'morrera sem ter recebido o batismo de água; o Papa responde que, por ter perseverado na fé da '
                          'Igreja e na confissão do nome de Cristo, foi absolvido do pecado original e alcançou a '
                          'pátria celeste, apoiado nos Padres, e manda que se ofereçam orações e sacrifícios por ele. É o '
                          'primeiro texto papal sobre o batismo de desejo. Entrou nas _Decretais_ de Gregório IX '
                          '(X 3.43.2), onde se atribui por engano a Inocêncio III.',
    'sicut-universitatis-conditor': 'Duas cartas de Inocêncio III reunidas num só documento. A _Sicut universitatis '
                                     'conditor_, de 30 de outubro de 1198, ao prior Acerbo e aos governantes da '
                                     'Toscana e do Ducado, compara a autoridade pontifícia e o poder real ao sol e '
                                     'à lua, os dois grandes luzeiros que Deus pôs no firmamento. A _Novit ille_, '
                                     'de 1204, aos prelados da França, no conflito entre Filipe Augusto e o rei da '
                                     'Inglaterra, diz que o Papa não pretende julgar do feudo, que cabe ao rei, mas '
                                     'decidir sobre o pecado, e funda esse juízo na Escritura; entrou no direito '
                                     'canônico pelas Decretais de Gregório IX (X 2.1.13).',
    'quanto-te-magis': 'Carta decretal de Inocêncio III a Hugo, bispo de Ferrara, de 1º de maio de 1199, conhecida '
                        'pelas palavras «Quanto te magis»: «quanto mais te sabemos». O bispo perguntara se, passando '
                        'um dos cônjuges à heresia, o outro podia casar de novo. O Papa distingue: entre dois infiéis, '
                        'se um se converte e o outro não quer coabitar, ou não sem blasfêmia, o convertido pode '
                        'passar a segundas núpcias (1Cor 7,15); entre dois fiéis, porém, se um cai na heresia ou no '
                        'erro dos pagãos, o outro não pode casar de novo enquanto o primeiro viver, porque o matrimônio '
                        'entre infiéis é verdadeiro, mas não rato, e entre fiéis é verdadeiro e rato: o sacramento da '
                        'fé, uma vez recebido, nunca se perde, e torna rato o sacramento do matrimônio, para que este '
                        'dure enquanto dura aquele. A resposta evita ainda que, por ódio ao cônjuge, alguém simule '
                        'heresia para se ver livre dele.',
    'cum-venisset': 'Carta de Inocêncio III a Basílio, arcebispo de Tarnovo e primaz dos búlgaros e dos valacos, '
                     'dada em Anagni em 25 de fevereiro de 1204, quando a Igreja búlgara entrava em comunhão com '
                     'Roma, conhecida pelas palavras «Cum venisset»: «tendo vindo». O Papa conta que o bispo de '
                     'Brandizuber, vindo a Roma, confessou não ter recebido a unção na sua consagração, porque entre '
                     'os búlgaros os bispos não eram ungidos, e que mandou supri-la. Expõe então a doutrina da unção: '
                     'as duas espécies, exterior e interior; o crisma, de óleo e de bálsamo, e o seu sentido; a '
                     'unção da cabeça e das mãos do bispo; a unção dos reis, que passou da cabeça ao braço; as '
                     'unções do batizado; e, no passo que o Denzinger cita, a crismação da fronte, que designa a '
                     'imposição da mão, chamada confirmação, que dá o Espírito Santo para o aumento e a força e que '
                     'só o bispo deve conferir, porque só dos apóstolos se lê que davam o Espírito pela imposição '
                     'das mãos. Manda por fim que o arcebispo também seja ungido e unja os seus bispos, e envia-lhe '
                     'as insígnias pontificais.',
    'regi-regum': 'Carta de São Leão II ao imperador Constantino IV, datada das nonas de maio (7 de maio) de 682, '
                   'em que o Papa confirma o sexto concílio ecumênico, Constantinopla III. Recebidos os legados e as atas, '
                   'o Papa louva o zelo do imperador e declara que o concílio, de acordo com o que o seu predecessor '
                   'Agatão tinha escrito, ensina uma só pessoa de Cristo em duas naturezas, com duas vontades e duas '
                   'operações naturais; aprova-o e confirma-o com a autoridade de São Pedro, põe-no ao lado dos cinco '
                   'concílios anteriores e anatematiza os hereges que ele condenou, entre eles Honório, que «tentou '
                   'subverter a fé imaculada». Termina chamando o imperador de novo Davi, vencedor de Golias, e convidando a '
                   'Igreja a exultar.',
    'sicut-aqua': 'Carta de São Gregório Magno a Eulógio, patriarca de Alexandria, de agosto de 600, conhecida pelas '
                   'primeiras palavras, tiradas de Pr 25,25: «Como água fria para a alma sedenta». Eulógio lhe enviara '
                   'um escrito contra os agnoetas, os que diziam que Cristo, enquanto homem, ignorava o dia do juízo. '
                   'O Papa aprova o escrito, explica as palavras de Mc 13,32 («nem o Filho») e mostra, com os casos de '
                   'Caná e de Lázaro, que quem não é nestoriano não pode ser agnoeta. Fala ainda de uma dúvida do diácono Anatólio, da '
                   'falta de bons tradutores do grego em Roma e de madeiras que não pôde enviar. É o texto sobre a '
                   'ciência da alma de Cristo que o Catecismo cita (n. 474).',
    'dilectionis-vestrae': 'Carta do papa Pelágio II a Elias, bispo de Aquileia, e aos demais bispos da Ístria, de 585 ou 586, '
                            'a segunda das três que lhes escreveu depois de condenados os Três Capítulos, quando eles se '
                            'tinham separado de Roma. O Papa responde a um escrito deles, mostra que os testemunhos de '
                            'Leão Magno que citavam nada têm a ver com os Três Capítulos, e lhes lembra, com Agostinho e '
                            'Cipriano, que a Igreja está onde estão as sés apostólicas e que o cisma é pior crime que '
                            'a apostasia na perseguição. Pede que voltem à unidade, e propõe enviados a Roma ou um sínodo '
                            'em Ravena. É o texto do DH sobre a Igreja constituída pelas sés apostólicas.',
    'si-tamen-licet': 'Carta do papa Adriano I aos bispos da Espanha, de 793 ou 794, em resposta a Carlos Magno, '
                       'que lhe mandara o escrito de Elipando, arcebispo de Toledo, e dos bispos espanhóis; '
                       'levada à França e, depois do sínodo de Frankfurt de 794, enviada à Espanha. O Papa condena como blasfêmia '
                       'nestoriana a doutrina de que Cristo, enquanto homem, é filho adotivo de Deus, e prova que '
                       'ele é Filho próprio com a palavra do Senhor («meu Pai e vosso Pai»), com Paulo («não '
                       'poupou o seu próprio Filho»), com a confissão de Pedro e com Atanásio, Gregório '
                       'Nazianzeno, Agostinho, Ambrósio e Gregório Magno; no fim, oferece aos que erram a '
                       'volta à Igreja e, se resistirem, os declara separados da comunhão.',
    'institutio-universalis': 'Carta do papa Adriano I a todos os bispos ortodoxos da Espanha, de data incerta entre 785 e '
                               '791, conhecida pelas palavras iniciais («A instituição universal…»). O Papa condena como '
                               'blasfêmia nestoriana a doutrina de Elipando, arcebispo de Toledo, e de Ascárico, de que '
                               'o Filho de Deus é adotivo, e a prova com Pedro e Paulo, com Atanásio, Gregório Nazianzeno, '
                               'Anfilóquio, Gregório de Nissa, Crisóstomo, Agostinho, Hilário e Leão Magno; adverte contra '
                               'o presbítero Egila e Mingêncio, seu mestre, e trata ainda da data da Páscoa, do uso do '
                               'sangue dos animais, da predestinação, da convivência com judeus e pagãos e do casamento.',
    'per-filium-nostrum': 'Carta de Bonifácio II a São Cesário, bispo de Arles, de 25 de janeiro de 531, conhecida pelas '
                           'palavras «Per filium nostrum». Cesário pedira ao papa Félix IV que firmasse com a autoridade '
                           'da Sé Apostólica a doutrina da graça que o segundo Concílio de Orange definira em 529; '
                           'Félix morrera, e responde o sucessor. Bonifácio II confirma a confissão dos bispos: a fé '
                           'mesma, com que se crê em Cristo, e o início de toda boa vontade vêm da graça que previne, e '
                           'não do poder da natureza; contra os que punham a fé na natureza e o resto na graça, mostra '
                           'que, tirada a fé, nenhum bem restaria à graça. É a carta pela qual os cânones de Orange, '
                           'sínodo de província, receberam a autoridade de Roma.',
    'olim-quidem': 'Carta de João II aos senadores de Constantinopla, de março de 534, conhecida pelas palavras '
                    '«Olim quidem». O imperador Justiniano consultara Roma sobre três questões: se se pode dizer que '
                    'Cristo é um da Trindade, se Deus padeceu na carne, e se Maria deve ser chamada própria e '
                    'verdadeiramente Mãe de Deus. O papa, que escreve aos senadores para que a resposta não lhes '
                    'fique ambígua, aprova as três fórmulas com testemunhos da Escritura e dos Padres, explica que as '
                    'duas naturezas não fazem duas pessoas nem a pessoa única as confunde, e termina condenando os '
                    'monges acemetas, tidos por nestorianos.',
    'inter-ea-quae': 'Carta de São Hormisdas ao imperador Justino I, de 521 (Thiel dá o dia 25 de março, pelo «oitavo dia '
                      'antes das calendas de abril»; outras edições dão o dia 26), conhecida '
                      'pelas palavras «Inter ea quae». Justino lhe enviara as súplicas de alguns, no caso dos monges '
                      'citas, que queriam acrescentar à definição de Calcedônia a fórmula «um da Trindade foi '
                      'crucificado». O Papa responde que, depois dos decretos dos concílios e das constituições de '
                      'Leão, nada mais se deve desejar, e repete em resumo o que é próprio de cada pessoa da '
                      'Trindade, o nascimento do Filho de Maria, sem confusão das duas naturezas, e a prova de uma '
                      'e de outra nos apóstolos Pedro e Tomé. Não adota a fórmula dos citas.',
    'sicut-rationi': 'Carta de São Hormisdas ao bispo africano Possessor, de 13 de agosto de 520, conhecida pelas '
                      'palavras «Sicut rationi». Possessor, bispo africano exilado em Constantinopla, consultara o '
                      'Papa sobre os livros de Fausto de Riez. Hormisdas descreve a teimosia e o tumulto dos monges '
                      'citas em Roma, responde que Fausto ou qualquer outro que o exame da Igreja não recebe na autoridade '
                      'dos Padres não pode criar dúvida na fé nem na disciplina, e indica, para o livre-arbítrio e a '
                      'graça, os livros de Santo Agostinho, sobretudo os dirigidos a Hilário e a Próspero, e os '
                      '«capítulos» guardados nos arquivos da Igreja.',
    'exordium-pontificatus': 'Carta do papa Anastásio II ao imperador Anastásio I, de 496, conhecida pelas palavras '
                              '«Exordium pontificatus mei», «o começo do meu pontificado». Logo depois de eleito, o '
                              'Papa anuncia a paz e pede ao imperador que o nome de Acácio, patriarca de Constantinopla '
                              'condenado em 484, seja calado em particular na Igreja, sem que se julgue o que Deus só '
                              'julga, e que os alexandrinos voltem à fé católica. Afirma que nenhum dos que Acácio '
                              'batizou ou ordenou é prejudicado, porque a força do sacramento não fica presa à indignidade '
                              'do ministro, como os raios do sol não se mancham ao passar por lugares imundos: a doutrina '
                              'por que a carta ficou citada na discussão posterior sobre o ministro indigno.',
    'quantum-presbyterorum': 'Carta de São Simplício ao patriarca Acácio de Constantinopla, de 9 de janeiro de 476. '
                              'Timóteo Eluro, condenado por Calcedônia, voltara à sé de Alexandria, e os seus partidários '
                              'pediam ao imperador um novo sínodo. O Papa manda Acácio pedir ao imperador que o rejeite: a '
                              'doutrina dos predecessores, contra a qual não é lícito disputar, basta; só a novidade ou a '
                              'ambiguidade no dogma justificou, até então, a reunião de um sínodo, e restituir os condenados '
                              'contra a sentença do mundo todo é abominável. É um dos textos que o Denzinger recolhe sobre a '
                              'autoridade da Sé Apostólica e dos concílios (DH 343).',
    'manet-beatum': 'Carta de São Bonifácio I a Rufo, bispo de Tessalônica, e aos bispos do Ilírico oriental, de 11 de '
                     'março de 422. Alguns bispos queriam rever em sínodo a ordenação de Perigenes como bispo de '
                     'Corinto, feita pela Sé Apostólica; o Papa lembra que a solicitude da Igreja universal cabe a '
                     'Pedro, que o juízo da Sé Apostólica não se revê, e que as grandes Igrejas do Oriente sempre a '
                     'consultaram. Confirma Perigenes e encarrega Rufo, seu vigário, de ouvir qualquer acusação. É um '
                     'dos textos antigos que o Denzinger recolhe sobre o primado (DH 234-235).',
    'cuperemus-quidem': 'Carta de São Celestino I aos bispos das províncias de Viena e de Narbona, de 428. O Papa censura '
                         'abusos nas Igrejas da Gália: o manto e o cinto de certos bispos, a negação da penitência aos '
                         'moribundos, as ordenações de leigos e de indignos (o caso de Daniel), a invasão de uma província '
                         'pela outra e as eleições feitas contra a vontade do clero e do povo («Nullus invitis detur episcopus»).',
    'epistula-tractoria': 'Fragmentos da carta _Tractoria_, de São Zósimo, de 418, com que o Papa, depois do concílio de '
                           'Cartago, condenou Pelágio e Celéstio e a sua doutrina sobre o pecado original e a graça, e '
                           'que circulou por toda a Igreja. A carta se perdeu: três trechos foram guardados por Agostinho '
                           '(a plenitude do batismo para todas as idades e a transmissão do pecado), por Celestino I (a '
                           'necessidade da graça em cada ato) e por Próspero.',
    'confidimus-quidem': 'Duas cartas do papa Dâmaso aos bispos do Oriente, reunidas num só documento. A _Confidimus '
                         'quidem_, de um concílio romano de c. 371, trazida a Oriente pelo diácono Sabino, diz que o número '
                         'dos bispos reunidos em Rímini não cria prejuízo contra Niceia, sem o consentimento do bispo '
                         'romano, e pede que só se mantenha a fé de Niceia. A _Ea gratia_ é o primeiro fragmento de uma '
                         'exposição de fé de um sínodo romano de c. 374: confessa a Trindade de uma só divindade e '
                         'o Espírito Santo incriado, de uma só majestade e de uma só _ousía_ com o Pai e o Filho, '
                         'porque foi enviado para criar e está unido na remissão dos pecados.',
    'ut-nobis-gratulationem': 'Carta decretal de São Leão Magno aos bispos da Campânia, do Piceno, da Toscana e de '
                              'todas as províncias vizinhas, de 10 de outubro de 443. O Papa condena as ordenações '
                              'de homens que a Igreja não admite ao sacerdócio (os que dependem de um senhor, os '
                              'casados com viúva ou mais de uma vez) e proíbe a usura, aos leigos como aos clérigos, '
                              'e ainda o juro feito em nome alheio. Quem a infringir será afastado do ofício.',
    'quanta-fraternitati': 'Carta de São Leão Magno a Anastásio, bispo de Tessalônica, vigário da Sé Apostólica na '
                           'Ilíria, de 446. O Papa censura Anastásio por ter feito conduzir à força, em pleno inverno, o '
                           'metropolita Ático do Épiro; lembra que ao vigário foi dada parte da solicitude, e não a '
                           'plenitude do poder; e regula a eleição e a ordenação dos bispos, os concílios, as '
                           'transferências e o clero fugitivo. No cap. 11, ao pedir concórdia, ensina que a dignidade '
                           'episcopal é comum, mas a ordem não é a mesma para todos: já entre os apóstolos houve '
                           'distinção de poder, e o cuidado de toda a Igreja converge para a única sé de Pedro.',
    'sollicitudinis-quidem': 'Carta de São Leão Magno a Teodoro, bispo de Fréjus, de 11 de junho de 452. Teodoro '
                              'consultara o Papa sobre a penitência; Leão repreende-o por não ter consultado antes o '
                              'seu metropolita e responde: o perdão de Deus só se alcança pelas súplicas dos '
                              'sacerdotes, que receberam de Cristo o poder de dar a penitência e de reconciliar; a quem '
                              'a pede em perigo de morte, mesmo sem poder falar, não se negue nem a penitência nem a '
                              'reconciliação, porque não se podem pôr tempos à misericórdia de Deus; quem morre antes '
                              'de ser reconciliado fica entregue ao juízo de Deus. Manda, por fim, que Teodoro dê a '
                              'conhecer a resposta ao seu metropolita.',
    'regressus-ad-nos': 'Carta de São Leão Magno a Nicetas, bispo de Aquileia, de 21 de março de 458, em resposta '
                        'a uma consulta levada a Roma pelo diácono Adeodato. Aquileia fora devastada pelos hunos '
                        'em 452, e muitos habitantes tinham sido levados cativos. O Papa decide três casos: as '
                        'mulheres que, julgando mortos os maridos cativos, casaram de novo, e cujo primeiro '
                        'vínculo permanece quando eles voltam; os cristãos que, por medo ou fome, comeram '
                        'alimentos imolados aos ídolos, e que se purificam pela penitência; e os que repetiram o '
                        'batismo por medo ou erro, recebidos pela penitência e pela imposição da mão do bispo. '
                        'Acrescenta a regra de que o batismo, dado uma vez, nunca se repete: quem o recebeu dos '
                        'hereges só recebe, pela imposição das mãos, a invocação do Espírito Santo.',
    'magna-indignatione': 'Carta de São Leão Magno aos bispos da Campânia, do Sâmnio e do Piceno, de 6 de março de 459. '
                           'O Papa condena dois abusos: batizar fora da Páscoa e de Pentecostes, e nos natalícios dos '
                           'mártires, sem necessidade nem preparação (o batismo só se concede em outros tempos em caso '
                           'de doença grave ou de perigo); e ler em público a lista escrita dos pecados de quem pede a '
                           'penitência, quando basta a confissão secreta ao sacerdote.',
    'si-instituta': 'Carta de Santo Inocêncio I a Decêncio, bispo de Gubbio, de 19 de março de 416. Respondendo a uma '
                     'consulta, o Papa manda seguir em tudo o costume da Igreja Romana, de onde as Igrejas do Ocidente '
                     'receberam o princípio, e trata do beijo da paz, da leitura dos nomes, de quem assinala os batizados '
                     'com o crisma, do jejum do sábado, do fermento, dos possessos, da reconciliação dos penitentes e '
                     'da unção dos enfermos.',
    'inter-ceteras': 'Carta de Santo Inocêncio I a Silvano, a Valentino e aos demais bispos reunidos no concílio de Milevi, '
                      'de 27 de janeiro de 417, em resposta à relação em que os africanos lhe submetiam a causa de Pelágio e '
                      'de Celéstio. O Papa louva o recurso a Pedro quando se discute a fé, ensina a necessidade da graça e do '
                      'batismo das crianças e priva da comunhão os dois chefes da doutrina, até que se arrependam.',
    'directa-ad-decessorem': 'Carta decretal de São Sirício a Himério, bispo de Tarragona, de 11 de fevereiro de 385, a '
                              'primeira decretal que se conserva. O Papa responde às consultas que Himério enviara a seu '
                              'predecessor Dâmaso: os batizados pelos arianos, os dias do batismo, a apostasia, a '
                              'velação conjugal, a penitência, os monges e monjas que caem, e a castidade e as idades '
                              'exigidas ao clero (a continência de bispos, presbíteros e diáconos, os graus de acesso à ordem, '
                              'os casados duas vezes e os que se casaram com viúva).',
    'optarem-semper': 'Carta de São Sirício aos bispos, de cerca de 390 (as edições a endereçam também à Igreja de '
                       'Milão). O Papa avisa que Joviniano e os seus companheiros espalhavam '
                       'uma doutrina nova, dissimulada sob o nome cristão: um escrito deles foi levado a Sirício, que '
                       'reuniu o presbitério e os condenou. A carta dá os nomes dos nove condenados, que ficam fora '
                       'da Igreja, e manda a sentença por três presbíteros.',
    'licet-per-nostros': 'Carta de São Leão Magno a Juliano, bispo de Cós, de 13 de junho de 449, escrita no mesmo dia do '
                         '_Tomo a Flaviano_ e em resposta a uma carta de Juliano levada a Roma pelo diácono Basílio. O Papa '
                         'junta uma página ao Tomo para que o bispo e os seus resistam aos que corrompem o Evangelho: '
                         'mostra que quem nega a verdade da carne de Cristo cai em Apolinário, Valentino e Mani; que, '
                         'na união das duas naturezas, o Verbo não se converteu em carne nem a carne no Verbo, mas '
                         'um só está em ambos, sem divisão e sem mistura; e que a fórmula de Eutiques, duas naturezas antes '
                         'da encarnação e uma só depois, supõe uma alma de Cristo preexistente ao corpo, erro '
                         'condenado já em Orígenes: a nossa natureza foi criada pela própria assunção.',
    'caritatis-studium': 'Carta encíclica de Leão XIII aos bispos da Escócia, de 25 de julho de 1898: o Papa, que '
                          'havia restabelecido a hierarquia escocesa vinte anos antes, recorda a fé antiga do país '
                          '(Ninian, Columba, a rainha Margarida) e os sinais de abertura de hoje; mostra, a partir do '
                          'respeito dos escoceses pela Escritura, que ela só se lê com segurança no magistério vivo '
                          'da Igreja; fala do sacrifício eucarístico, que a separação fez perder; e pede aos '
                          'católicos a oração, o bom exemplo, a boa formação dos jovens e o apoio ao Colégio de Blairs.',
    'quam-laudabiliter': 'Carta de São Leão Magno a Toríbio, bispo de Astorga, de 21 de julho de 447, em resposta a um '
                         'memorial em que Toríbio lhe expôs os erros dos priscilianistas na Galécia, em dezesseis '
                         'capítulos. O Papa os rebate um a um: a Trindade reduzida a uma só pessoa, o Filho '
                         'posterior ao Pai, o Natal e o domingo tratados com jejum, a alma tida por substância divina, '
                         'o diabo sem criador, a condenação das núpcias, os corpos formados pelo demônio, os signos '
                         'que regeriam a alma e o corpo, os livros apócrifos e os tratados de Dictínio. Condena os '
                         'bispos que não resistem, afirma o repouso real da carne de Cristo no sepulcro e manda reunir '
                         'um concílio. É um dos textos antigos que o Denzinger recolhe contra o priscilianismo '
                         '(DH 283-286).',
    'promisisse-me': 'Carta de São Leão Magno ao imperador Leão I, de 17 de agosto de 458, conhecida como o _Tomo II_ '
                     '(o primeiro é a carta a Flaviano). O Papa responde, em plena crise depois de Calcedônia, ao '
                     'pedido do imperador de que lhe exponha a fé: condena Nestório, que separa as duas naturezas, e '
                     'Êutiques, que as confunde; cita o Símbolo de Niceia; mostra que a redenção exige a carne '
                     'verdadeira de Cristo, e que as obras de Cristo se distinguem por forma, a de Deus e a de servo; '
                     'apela às Escrituras e aos Padres e pede ao imperador que defenda a paz das Igrejas. É um dos textos '
                     'que o Denzinger recolhe sobre a unidade da pessoa e a dualidade das naturezas (DH 317-318).',
    'constitutum-vigilii': 'Constituição do papa Vigílio ao imperador Justiniano, dada em Constantinopla a 14 de maio '
                           'de 553, enquanto se reunia o concílio de Constantinopla II, sobre os Três Capítulos '
                           '(Teodoro de Mopsuéstia, os escritos de Teodoreto contra Cirilo e a carta de Ibas a Máris). '
                           'Vigílio recorda as profissões de fé dos bispos de Constantinopla, que acolhem os quatro '
                           'primeiros concílios e as cartas de Leão; examina sessenta proposições atribuídas a '
                           'Teodoro, e a cada uma responde com a sua condenação; recusa, porém, condenar a pessoa de '
                           'Teodoro, já morto, e defende Teodoreto e Ibas, cuja ortodoxia o concílio de Calcedônia '
                           'reconhecera. Proíbe qualquer nova discussão dos três capítulos e fecha com cinco anátemas '
                           'sobre a unidade de pessoa em Cristo (DH 416-420). Em 554, no _Constitutum_ II, o próprio '
                           'Vigílio revogou o que este documento poupava dos Três Capítulos; os anátemas '
                           'doutrinais ficaram.',
    'moyses-vir-dei': 'Bula de Eugênio IV, de 4 de setembro de 1439, promulgada em Florença, em sessão pública, com a '
                       'aprovação do sagrado concílio. Responde ao concílio de Basileia, que o Papa transferira para '
                       'Ferrara e depois para Florença e que continuara a reunir-se à parte: os de Basileia haviam '
                       'declarado «verdades da fé» que o concílio geral está acima do papa, que o papa não o pode '
                       'dissolver, adiar nem transferir sem o seu consentimento, e que quem o negar é herege, e tinham '
                       'pretendido depor Eugênio IV. Contando as manobras de Basileia contra a união com os gregos, a '
                       'bula condena e reprova as três proposições, no sentido perverso que lhes dão, a sentença de '
                       'privação e tudo o que dela se seguiu, e declara cismáticos e hereges os de Basileia e os seus '
                       'fautores. É o texto que a tradição cita contra o conciliarismo. ',
    'etsi-pastoralis': 'Constituição apostólica de Bento XIV, de 26 de maio de 1742, sobre a doutrina e os ritos dos '
        'gregos e albaneses de rito grego que vivem na Itália e nas ilhas adjacentes (os ítalo-gregos). O Papa confirma '
        'os privilégios que eles tinham de seus predecessores e dá, em dez seções, a regra para os bispos latinos e para '
        'os gregos: a fé que devem professar, os sacramentos (batismo, confirmação, óleos santos, penitência e '
        'extrema-unção, Eucaristia e Missa, ordem, matrimônio), a manutenção do rito grego, a sujeição à jurisdição dos '
        'Ordinários latinos e a proibição de passar de um rito a outro. Do texto, o DH traz só três trechos, sobre a '
        'confirmação e a extrema-unção.',
    'in-terra-pax': 'Carta de São Leão IX a Miguel Cerulário, patriarca de Constantinopla, e a Leão, arcebispo de '
                     'Ócrida, de 1053, escrita no começo da ruptura entre Roma e Constantinopla, em resposta à carta '
                     'dos dois contra os latinos, sobretudo pelo pão ázimo na Missa. O Papa defende a unidade da '
                     'Igreja e o primado de Pedro e dos seus sucessores, a quem Cristo rogou que a fé não desfalecesse '
                     'e confiou a confirmação dos irmãos; lembra as heresias nascidas em Constantinopla e a soberba do '
                     'título de patriarca ecumênico; cita, como privilégio de Constantino, a chamada Doação de Constantino, '
                     'que é falsa; responde às acusações sobre os ázimos e o clero; e conclui, em tom paterno, com um '
                     'convite à paz.',
    'de-duabus-naturis': 'Tratado de São Gelásio I contra Êutiques e Nestório, de cerca de 495, sobre as duas naturezas de '
        'Cristo. O Papa mostra que quem diz «uma só natureza» depois da união acaba reduzindo a humanidade ou a divindade, '
        'e que quem as separa desfaz o mistério: o Senhor é um só e o mesmo, todo Deus e todo homem, sem confusão nem '
        'divisão. Compara a união com a de alma e corpo e com a do pão e do vinho no sacramento, e responde às objeções '
        '(o Senhor da majestade crucificado, o «Verbo se fez carne»). Termina com uma coletânea de testemunhos de '
        'Padres (Inácio, Atanásio, Basílio, os dois Gregórios, Ambrósio, João de Constantinopla e outros). Do tratado, o DH traz só o '
        'capítulo 4.',
    'omnium-bonorum-spes': 'Carta sinodal do papa Agatão e do concílio romano de cento e vinte e cinco bispos aos '
                            'imperadores Constantino IV, Heráclio e Tibério, de 27 de março de 680, enviada com a carta '
                            'de Agatão _Consideranti mihi_ e lida com ela na sessão IV de Constantinopla III. Os bispos do '
                            'Ocidente, que o texto chama «servos» do império, explicam a demora dos seus legados, '
                            'dizem que a sua única ciência é a fé, e professam o que a Sé apostólica sempre ensinou: '
                            'a Trindade, em uma só essência e uma só vontade e operação; Cristo, em duas naturezas, e por isso '
                            'com duas vontades e duas operações naturais, sem confusão nem separação. Rogam ao imperador que a '
                            'faça pregar por todos, como outrora Constantino, Teodósio, Marciano e Justiniano, e acolhem como '
                            'irmãos quem a confessar, e como réus de condenação perpétua quem a recusar. Seguem as subscrições '
                            'do Papa e dos bispos, por províncias. ',
    'nobilissima-gallorum-gens': 'Carta encíclica de Leão XIII aos bispos da França, de 8 de fevereiro de 1884: o Papa '
                                  'recorda os méritos da «filha primogênita da Igreja» e mostra que, sem religião, o '
                                  'Estado não prospera; pede a formação cristã dos jovens e escolas católicas, a '
                                  'concórdia entre a Igreja e o poder civil, mantida a concordata, a união dos '
                                  'católicos sob os bispos e a oração do povo.',
    'paternae-providaeque': 'Carta encíclica de Leão XIII aos arcebispos e bispos do Brasil, de 18 de setembro de 1899, '
                  'cinco anos depois da _Litteras a Vobis_: o Papa alegra-se com os frutos colhidos (as ordens '
                  'religiosas restauradas, as novas Congregações, os Seminários) e recomenda a separação entre '
                  'Seminários e internatos e as férias dos seminaristas sob vigilância, a imprensa católica, a '
                  'prudência dos católicos e dos clérigos na vida pública, e o sustento da Igreja, agora sem o '
                  'erário do Estado, pela caixa diocesana e a generosidade dos fiéis.',
    'pergrata-nobis': 'Carta encíclica de Leão XIII aos bispos de Portugal, de 14 de setembro de 1886, depois dos novos '
                       'acordos da Santa Sé com o reino sobre o Padroado do Oriente: o Papa recorda os serviços dos reis '
                       'portugueses à fé nas terras de missão, atribui os males da Igreja no país menos à impiedade do '
                       'que à luta dos partidos, pede a concórdia dos católicos e a colaboração do Estado, e recomenda '
                       'aos bispos os seminários, o exemplo dos sacerdotes e a boa imprensa.',
    'pastoralis-vigilantiae': 'Carta encíclica de Leão XIII aos arcebispos e bispos de Portugal, de 25 de junho de '
                               '1891, depois do congresso católico de Braga: o Papa louva a assembleia, adverte que a fé '
                               'está em perigo entre muitos e pede que, além dos congressos com leigos, os bispos se '
                               'reúnam todos os anos, o que prepara o concílio nacional; recomenda também as congregações '
                               'religiosas, fonte de missionários para as terras de além-mar, e mostra que a Igreja '
                               'fortalece o poder civil e o bem do Estado.',
    'iamdudum': 'Carta encíclica de São Pio X, de 24 de maio de 1911, aos Patriarcas, Primazes, Arcebispos, Bispos e '
                'demais Ordinários em paz e comunhão com a Sé Apostólica, sobre a lei de separação entre a Igreja e o '
                'Estado decretada pela República portuguesa: o Papa recorda as medidas anticatólicas que a precederam, '
                'mostra o que a lei faz com os bens, a hierarquia, o culto e os seminários da Igreja, reprova-a e '
                'declara-a nula, e anima o episcopado português à firmeza e à união com a Sé Apostólica.',
    'paterno-iam-diu': 'Carta encíclica de Bento XV aos patriarcas, primazes, arcebispos, bispos e demais ordinários, de '
                        '24 de novembro de 1919: passada a guerra, as crianças da Europa central seguem famintas; o Papa '
                        'louva as sociedades criadas para «salvar as crianças», manda recolher esmolas, alimentos, '
                        'remédios e roupas em todas as dioceses no dia dos Santos Inocentes e dá, de seu, cem mil liras.',
    'spectata-fides': 'Carta de Leão XIII aos bispos da Inglaterra, de 27 de novembro de 1885: o Papa os felicita pelo '
                       'zelo em abrir escolas cristãs e louva os presbíteros que nelas ensinam e os católicos que as '
                       'sustentam; defende a união da instrução com a doutrina da fé, porque a primeira educação '
                       'forma os Estados futuros, e exorta os bispos a perseverar.',
    'saepe-nos': 'Carta encíclica de Leão XIII aos bispos da Irlanda, de 24 de junho de 1888: o Papa lamenta a agitação '
                  'surgida depois que a Santa Sé proibiu o _plan of campaign_ e o _boycotting_, defende que decidiu com '
                  'conhecimento da causa e por amor ao povo irlandês, e pede aos bispos que não deixem dúvida sobre a '
                  'força do decreto e que os fiéis busquem os seus interesses legítimos honestamente.',
    'christi-nomen': 'Carta encíclica de Leão XIII aos bispos, de 24 de dezembro de 1894: depois de convidar os povos '
                      'à unidade da fé na _Praeclara gratulationis_, o Papa anuncia o que é preciso para o regresso dos '
                      'orientais separados (clero próprio, escolas, ritos respeitados, bons escritos) e pede aos '
                      'bispos que façam crescer entre os fiéis a Obra da Propagação da Fé, que há de custear também '
                      'essa empresa, sem prejuízo das Missões, e a Obra das Escolas do Oriente.',
    'licet-multa': 'Carta de Leão XIII ao cardeal Deschamps, arcebispo de Malinas, e aos bispos da Bélgica, de 3 de '
                    'agosto de 1881: o Papa louva o zelo deles pela educação cristã da juventude, inclusive na '
                    'Universidade de Lovaina, mas teme pela concórdia dos católicos belgas, dividida por controvérsias '
                    'de direito público e por acusações temerárias. Pede que se evitem as suspeitas contra pessoas '
                    'que aderem à doutrina da Igreja, que haja unidade nas matérias já decididas pela Sé Apostólica e '
                    'serenidade nas disputas livres, como ensinou Bento XIV, e recomenda de novo a sabedoria de São '
                    'Tomás de Aquino.',
    'quam-aerumnosa': 'Carta encíclica de Leão XIII aos arcebispos e bispos da América, de 10 de dezembro de 1888, '
                       'sobre os italianos pobres que emigram em massa para lá: o Papa descreve os males do corpo e da '
                       'alma que os esperam, em particular a falta de sacerdotes que falem a sua língua, e anuncia o '
                       'Colégio Apostólico de Sacerdotes que fundou em Placência para formar missionários e para '
                       'receber também jovens de origem italiana nascidos na América; pede aos bispos que acolham esses '
                       'padres e diz como podem ser aproveitados.',
    'annus-iam-plenus': 'Carta encíclica de Bento XV, de 1º de dezembro de 1920, aos patriarcas, primazes, arcebispos, '
                         'bispos e outros ordinários: um ano depois do primeiro apelo, o Papa pede de novo socorro para '
                         'as crianças que a guerra deixou na miséria, sobretudo as da Europa central, convida os '
                         'meninos dos países mais ricos a repartir com elas o que têm no Natal, manda fazer uma coleta '
                         'em todas as dioceses no dia dos Santos Inocentes e dá cem mil liras de seu bolso.',
    'inimica-vis': 'Carta de Leão XIII aos bispos da Itália, de 8 de dezembro de 1892, que o site da Santa Sé chama '
                    'encíclica: o Papa recorda as condenações da maçonaria, mostra o perigo que ela representa para a '
                    'fé, a liberdade da Igreja e o clero, e pede aos bispos que reconduzam os que se deixaram enredar, '
                    'amparem os tímidos e os imprudentes, desmascarem os planos da seita e animem o clero e o povo ao '
                    'combate; anuncia, junto com esta, uma carta ao povo italiano.',
    'vi-e-ben-noto': 'Carta encíclica de Leão XIII aos bispos da Itália, de 20 de setembro de 1887, escrita em '
                         'italiano (as _Acta_ a imprimem com a versão latina ao lado, _Vos probe nostis_): o Papa, que '
                         'eleva a festa do Rosário a rito duplo de segunda classe para toda a Igreja, pede que o mês de '
                         'outubro seja santificado em todas as dioceses italianas, explica a sua predileção pela Itália, '
                         'lamenta os ataques à fé e à moral, obra das seitas, sobretudo em Roma, e exorta os bispos a '
                         'despertar nos povos uma fé viva e a franca profissão da fé.',
    'catholicae-ecclesiae': 'Cartas circulares de Leão XIII aos bispos, de 20 de novembro de 1890: o Papa recorda o '
                             'empenho da Igreja pela abolição da escravidão, descreve a captura de cerca de quatrocentos '
                             'mil africanos por ano e a missão do Cardeal Lavigerie, e determina que, todos os anos, no '
                             'dia da Epifania, se recolha em todas as igrejas uma coleta para as missões católicas da '
                             'África, a ser repartida pelo Sagrado Conselho para a Propagação do Nome Cristão.',
    'ad-extremas-orientis': 'Carta de Leão XIII aos bispos, de 24 de junho de 1893, sobre a fundação de colégios para '
                             'clérigos nas Índias Orientais: o Papa recorda a organização da hierarquia e o acordo sobre '
                             'o padroado português e mostra, por quatro razões, que a fé só se firmará ali com um clero '
                             'nativo bem formado; lamenta a falta de seminários completos e pede aos bispos ajuda para '
                             'fundá-los.',
    'tribus-circiter': 'Carta encíclica de São Pio X ao arcebispo de Varsóvia e aos bispos de Plock e de Lublin, de 5 '
                        'de abril de 1906: o Papa reprova e suprime a associação dos Mariavitas, sacerdotes poloneses '
                        'que seguiam uma mulher dada por santa e se tinham insubordinado contra os seus bispos; conta '
                        'a submissão prometida em Roma e logo desmentida, lembra que só aos bispos, e não aos '
                        'particulares, cabe julgar os atos dos bispos, e confirma o decreto de supressão.',
    'in-ipso': 'Carta de Leão XIII aos Ordinários do Império austríaco, de 3 de março de 1891: o Papa louva o zelo dos '
                'bispos austríacos e os exorta a reunir-se todos os anos em congresso, para firmar a concórdia no pensar '
                'e no agir; indica-lhes o que tratar nessas reuniões (a união dos fiéis com a hierarquia e com o Romano '
                'Pontífice, os seminários, a pregação, a catequese, as associações, a imprensa católica e a questão '
                'operária).',
    'singulari-quadam-1912': 'Carta encíclica de São Pio X, de 24 de setembro de 1912, ao cardeal Kopp, bispo de Breslávia, e aos '
                              'demais Bispos da Alemanha, sobre a controvérsia entre os católicos alemães acerca das associações '
                              'de operários: o Papa louva as associações puramente católicas e as quer promovidas por toda parte, '
                              'tolera os Sindicatos cristãos, mistos de católicos e não católicos, com cautelas (inscrição '
                              'também nas associações católicas, nada contrário à doutrina da Igreja, vigilância dos Bispos) '
                              'e manda cessar a disputa. Não confundir com a alocução de Pio IX, de mesmo título.',
    'inter-graves': 'Carta de Leão XIII aos prelados do Peru, de 1º de maio de 1894, em resposta à carta que lhe '
                     'enviaram depois das reuniões que fizeram em Lima: o Papa aprova essas assembleias, pede que se '
                     'repitam e indica o que tratar nelas: a formação do clero nos seminários, a escolha dos párocos, '
                     'as missões entre os índios e a imprensa católica.',
    'paterna-caritas': 'Carta encíclica de Leão XIII, de 25 de julho de 1888, ao Patriarca da Cilícia dos armênios, '
                        'aos bispos, ao clero, aos monges e ao povo armênio de rito católico: o Papa congratula-se com '
                        'o fim de uma dissensão entre eles, exorta-os à concórdia e à obediência, e pede-lhes que '
                        'chamem de volta os armênios ainda separados da Sé Apostólica, lembrando a história da '
                        'comunhão da Armênia com Roma e os benefícios que os Papas lhe fizeram.',
    'affari-vos': 'Carta encíclica de Leão XIII aos Ordinários do Canadá, de 8 de dezembro de 1897, sobre as escolas '
                   'das crianças católicas de Manitoba: depois de recordar os laços da Santa Sé com o Canadá, o Papa '
                   'condena a lei que tirou aos católicos o ensino segundo a sua fé, expõe por que a escola deve '
                   'ensinar também a religião, aceita a reparação parcial já concedida e exorta os católicos à concórdia '
                   'e a não recusar o que for possível obter.',
    'maximam-gravissimamque': 'Carta encíclica de Pio XI aos cardeais, arcebispos e bispos da França, de 18 de janeiro de '
                               '1924, sobre as Associações Diocesanas: depois de lembrar a lei de separação de 1905 e a '
                               'condenação que Pio X lhe fez, o Papa explica por que, emendados os estatutos e dadas '
                               'garantias, permite essas associações a título de experimento, e o que isso não significa.',
    'sancta-dei-civitas': 'Carta encíclica de Leão XIII aos bispos de todo o mundo, de 3 de dezembro de 1880, em favor '
                           'das missões: o Papa mostra que a Igreja cresce pela pregação, pela esmola e pela oração, '
                           'recorda as três obras que as sustentam (a Propagação da Fé, a Santa Infância e as Escolas do '
                           'Oriente), expõe por que elas passam por dificuldades e pede aos bispos que as promovam.',
    'insignes-deo': 'Carta encíclica de Leão XIII aos bispos da Hungria, de 1º de maio de 1896, quando a nação '
                     'celebrava o milésimo ano da sua fixação naquelas terras: o Papa recorda o que a Hungria deve à '
                     'fé católica, desde Santo Estêvão e a coroa enviada por Silvestre II, e o apoio dos Papas à sua '
                     'liberdade; exorta os húngaros a não abandonarem a herança religiosa dos pais e a '
                     'conservarem a união com a Sé Apostólica, e abençoa o país.',
    'constanti-hungarorum': 'Carta encíclica de Leão XIII aos bispos da Hungria, de 2 de setembro de 1893: o Papa '
                            'louva a fé constante dos húngaros e deplora as leis civis e os atos públicos contrários '
                            'aos direitos da Igreja; pede firmeza e união aos católicos, cuidado com os casamentos '
                            'mistos, boas escolas e seminários, imprensa católica, assembleias anuais e confrarias '
                            'leigas, e exorta o clero à concórdia e ao zelo.',
    'iampridem-nobis': 'Carta encíclica de Leão XIII aos arcebispos e bispos da Prússia, de 6 de janeiro de 1886, no '
                        'fim do Kulturkampf: o Papa louva a constância dos católicos alemães sob as leis de maio, diz '
                        'estar pronto a ceder em tudo o que a lei divina e a consciência permitirem e pede que se '
                        'devolva aos bispos a liberdade de governar as suas Igrejas e, sobretudo, de formar os seus '
                        'seminaristas. Mostra por que a formação do clero cabe aos bispos, que ao Estado também '
                        'convém um clero bem formado e que a Igreja não tira nada à autoridade civil.',
    'quod-anniversarius': 'Carta encíclica de Leão XIII aos patriarcas, arcebispos e bispos de todo o mundo, de 1º de '
                           'abril de 1888, domingo de Páscoa: o Papa agradece a Deus o seu jubileu sacerdotal e as '
                           'canonizações do jubileu, e, para completá-los, ordena que o último domingo de setembro seja dia '
                           'de expiação pelas almas do Purgatório, com missa solene pelos defuntos em todas as igrejas, '
                           'indulgência plenária aos fiéis que comungarem e o privilégio do Altar aos sacerdotes.',
    'magni-nobis': 'Carta de Leão XIII ao Cardeal Gibbons e aos arcebispos e bispos dos Estados Unidos, de 7 de março '
                    'de 1889: o Papa aprova os estatutos da Universidade Católica de Washington, dá-lhe os direitos de '
                    'universidade e o poder de conferir graus, nomeia o Arcebispo de Baltimore seu chanceler e pede '
                    'que os programas de filosofia e de teologia sejam submetidos à Santa Sé.',
    'non-mediocri': 'Carta de Leão XIII aos bispos da Espanha, de 25 de outubro de 1893: o Papa recorda a glória do '
                     'clero espanhol e a ruína das antigas escolas superiores, e põe sob a sua tutela, no Palácio '
                     'Altemps, em Roma, o colégio dos clérigos espanhóis, confiado ao episcopado do país.',
    'pieni-l-animo': 'Carta encíclica de São Pio X aos arcebispos e bispos da Itália, de 28 de julho de 1906: contra o '
                      'espírito de insubordinação e de independência do clero jovem, o Papa manda ser severo na '
                      'escolha dos candidatos ao sacerdócio, regula os seminários e a pregação, renova as normas '
                      'sobre a ação popular cristã e a imprensa do clero, e proíbe os clérigos de se inscreverem na '
                      'Liga Democrática Nacional.',
    'une-fois-encore': 'Carta encíclica de São Pio X, de 6 de janeiro de 1907, aos cardeais, arcebispos e bispos, ao '
                        'clero e ao povo da França, escrita em francês: o Papa os anima na luta, mostra que a '
                        'perseguição vem dos inimigos da Igreja e não dela, defende a recusa das associações cultuais '
                        'e da declaração anual, e reprova a lei recém-votada pelas duas Câmaras, que agrava a da separação.',
    'custodi-di-quella-fede': 'Carta encíclica de Leão XIII ao povo italiano, de 8 de dezembro de 1892, escrita em italiano e '
                               'publicada junto com a carta latina _Inimica vis_, aos bispos da Itália. O Papa mostra o que '
                               'a maçonaria fez na Itália em pouco mais de seis lustros: perseguição à religião, leis '
                               'contrárias à Igreja, desordem na família e na sociedade. Previne os fiéis contra as suas '
                               'sociedades e as suas aparências, manda os que a ela aderiram separar-se dela e os '
                               'católicos opor-lhe obra a obra (imprensa, escola, caridade, associações), unidos aos '
                               'pastores e ao Papa.',
    'quod-votis': 'Carta de Leão XIII aos cardeais e aos bispos da Áustria, de 30 de abril de 1902: o Papa aprova com alegria o projeto de fundar uma universidade católica (o «grande Liceu») no Império, anima os fiéis a levá-lo a termo e manda que tudo lhe seja exposto pela Sagrada Congregação dos Estudos.',
    'quae-ad-nos': 'Carta de Leão XIII ao cardeal Skrbensky, arcebispo de Praga, e aos bispos da Boêmia e da Morávia, de 22 de novembro de 1902: o Papa lamenta o abandono da fé por tantos, manda que os bispos se reúnam em assembleia para deliberar sobre a defesa da fé e os exorta a extinguir as divisões do clero.',
    'quum-diuturnum': 'Carta de Leão XIII aos Ordinários da América Latina, de 25 de dezembro de 1898, o dia de Natal: '
                       'o Papa lembra o que fez por aquelas nações, anuncia que quer reunir em Roma, no ano seguinte, '
                       'os bispos de todas as Repúblicas latino-americanas, como eles mesmos preferiram, e encarrega '
                       'a Congregação do Concílio de convocá-los e de lhes dar as normas do encontro: foi o Concílio '
                       'Plenário da América Latina, de 1899.',
    'dum-multa': 'Carta de Leão XIII ao arcebispo de Quito e aos bispos do Equador, de 24 de dezembro de 1902: o Papa louva o protesto deles contra as leis do matrimônio civil e do divórcio, lembra a doutrina do matrimônio cristão, uno e indissolúvel, reprova as leis e os exorta a defender os direitos da Igreja.',
    'in-amplissimo': 'Carta de Leão XIII ao cardeal Gibbons, Arcebispo de Baltimore, e aos demais Ordinários dos Estados '
                      'Unidos, de 15 de abril de 1902, em resposta às felicitações que lhe enviaram pelo início do '
                      'vigésimo quinto ano de pontificado: o Papa louva o crescimento da Igreja no país, a união dos '
                      'bispos com Roma, as escolas, os seminários, a pregação aos que dissentem, as missões entre '
                      'negros e índios e a generosidade para com a Sé Apostólica.',
    'quam-religiosa': 'Carta de Leão XIII aos bispos do Peru, de 16 de agosto de 1898: o Papa lamenta a lei peruana que '
                       'introduziu o casamento civil, recorda que o matrimônio dos cristãos é sacramento e só a Igreja o '
                       'rege, e pede aos bispos que instruam os fiéis e obtenham dos legisladores a revogação da lei.',
    'omnibus-compertum': 'Carta de Leão XIII ao Patriarca, aos arcebispos e aos bispos greco-melquitas, de 21 de julho de '
                          '1900: sanadas entre eles leves desavenças, o Papa define os direitos do Patriarca, pede aos '
                          'bispos respeito e obediência a ele, manda convocar um Sínodo Nacional e exorta à unidade.',
    'reputantibus': 'Carta de Leão XIII aos Ordinários da Boêmia e da Morávia, de 20 de agosto de 1901: diante das '
                     'discórdias entre católicos de línguas diferentes, o Papa não decide a questão das línguas, mas '
                     'pede que ela não prejudique a religião, que o clero dê o exemplo de caridade e que os '
                     'seminaristas aprendam desde cedo a se amar como irmãos.',
    'urbanitatis-veteris': 'Carta de Leão XIII aos arcebispos e bispos latinos da Grécia, de 20 de novembro de 1901: o '
                            'Papa louva a herança grega e os Pontífices de origem grega, aprova a ideia de um seminário '
                            'de clérigos de rito latino e origem grega no Liceu de Atenas e recorda o que os Papas '
                            'fizeram pela Grécia, para a reconciliação do Oriente com Roma.',
    'permoti-nos': 'Carta encíclica de Leão XIII aos bispos da Bélgica, de 10 de julho de 1895: diante da divisão dos '
                    'católicos belgas sobre a causa social, o Papa recomenda aos bispos uma assembleia para estudar o '
                    'remédio, expõe o que ele deve buscar (a religião, a ordem civil, o acordo entre patrões e '
                    'operários), pede a todos que cessem as polêmicas e que obedeçam aos bispos, e os exorta a unir '
                    'forças contra o socialismo.',
    'quod-multum': 'Carta encíclica de Leão XIII aos bispos da Hungria, de 22 de agosto de 1886, no segundo '
                    'centenário da libertação de Buda: o Papa louva a fidelidade húngara desde Santo Estêvão, pede '
                    'para a Igreja a liberdade plena no reino e, contra o socialismo, aponta a religião; trata do '
                    'matrimônio, da escola e da formação do clero, e recomenda as expedições sagradas, a boa imprensa '
                    'e o combate às sociedades condenadas.',
    'caritatis-providentiaeque': 'Carta encíclica de Leão XIII aos bispos da Polônia, de 19 de março de 1894, que '
                                  'louva a constância do povo polonês na fé, sob três impérios, e o exorta a perseverar: '
                                  'o benefício da religião e o lugar da Igreja na sociedade, a obediência devida aos '
                                  'governantes, a família, a educação da juventude, a formação do clero e a caridade '
                                  'social. Depois o Papa fala a cada região (o império russo, a Galícia, a Posnânia) e '
                                  'recorda as gestões que fez em favor da Igreja junto ao Imperador.',
    'officio-sanctissimo': 'Carta de Leão XIII aos arcebispos e bispos da Baviera, de 22 de dezembro de 1887: a fé dos bávaros desde são Ruperto e são '
                            'Bonifácio; a formação do clero (seminários, filosofia e teologia de santo Tomás, o exemplo '
                            'sacerdotal e a obediência ao poder civil); a educação da juventude e o direito dos pais; o '
                            'perigo da maçonaria; a liberdade da Igreja; e as convenções entre a Sé Apostólica e a Baviera.',
    'fin-dal-principio': 'Carta encíclica de Leão XIII aos bispos da Itália, de 8 de dezembro de 1902, festa da '
                          'Imaculada Conceição, escrita em italiano, sobre a formação do clero. O Papa recorda a '
                          'natureza divina e sobrenatural do sacerdócio e a separação em que a Igreja sempre manteve a '
                          'educação sacerdotal; admite as mudanças que tornem o clero mais eficaz, mas condena as '
                          'inovações que ferem o essencial; dá normas sobre os Seminários, os estudos, a escolha dos '
                          'alunos, a piedade e a formação dos jovens sacerdotes; e pede ao clero que vá ao povo, para '
                          'o formar na fé e na justiça cristã, sempre sob a autoridade dos Bispos.',
    'spesse-volte': 'Carta encíclica de Leão XIII aos bispos, ao clero e ao povo da Itália, de 5 de agosto de 1898, '
                    'escrita em italiano (as _Acta_ a imprimem com a versão latina em seguida): o Papa protesta contra '
                    'a dissolução, decretada pelo governo depois dos tumultos daquele ano, de centenas de associações, '
                    'comitês e jornais católicos, que acusa de calúnia e de arbítrio; afirma que os católicos italianos '
                    'não conspiram contra os poderes públicos, mas não podem apoiar uma ordem de coisas que se funda na '
                    'depressão do Papado; mostra a sua condição de falta de liberdade e exorta bispos e fiéis à '
                    'constância na obra social e religiosa.',
    'saepe-venerabiles-fratres': 'Carta encíclica de Pio IX, de 5 de agosto de 1871, em que o Papa agradece aos bispos e aos '
                                  'fiéis as orações, as cartas, as peregrinações e os dons com que celebraram os vinte e '
                                  'cinco anos do seu pontificado, e os exorta à oração e à união.',
    'beneficia-dei': 'Carta encíclica de Pio IX, de 4 de junho de 1871, no vigésimo quinto ano do pontificado: o Papa '
                      'recorda os benefícios recebidos (a definição da Imaculada Conceição, as missões, o Concílio do '
                      'Vaticano), lamenta a tomada de Roma e os males da França, convida os bispos a render graças a Deus '
                      'e lhes dá o poder de conceder a Bênção Papal com indulgência plenária.',
    'ubi-nos': 'Carta encíclica de Pio IX, de 15 de maio de 1871, sobre a Lei das Garantias com que o Governo '
                'italiano, depois da tomada de Roma, quis compensar o Papa da perda do Principado civil. Pio IX '
                'agradece as orações dos fiéis e declara que nunca aceitará essas garantias nem qualquer outra '
                'oferta em lugar do Principado, necessário para que o Romano Pontífice governe a Igreja livre de '
                'todo poder civil.',
    'respicientes': 'Carta encíclica de Pio IX, de 1.º de novembro de 1870, escrita depois da tomada de Roma pelas '
                     'tropas italianas (20 de setembro). O Papa conta a história da invasão dos Estados da Igreja, '
                     'declara que se acha prisioneiro e sem liberdade para governar a Igreja, protesta contra a '
                     'usurpação, rejeita qualquer conciliação e confirma a excomunhão dos autores e cúmplices do '
                     'atentado.',
    'levate': 'Carta encíclica de Pio IX, de 17 de outubro de 1867, escrita quando os voluntários de Garibaldi '
               'ameaçavam Roma. O Papa denuncia o Governo Subalpino, que favorece os que querem pôr em Roma «o '
               'estandarte da mentira», e a perseguição do Governo russo à Igreja na Polônia (dioceses extintas, '
               'bispos exilados, um Colégio de Petersburgo por onde devem passar as petições a Roma); pede três dias '
               'de orações públicas e concede indulgência plenária.',
    'maximae-quidem': 'Carta de Pio IX aos Arcebispos de Munique e Frisinga e de Bamberg e aos seus sufragâneos na '
                       'Baviera, de 18 de agosto de 1864, em resposta à carta da reunião de Bamberg: o Papa louva o zelo '
                       'dos Bispos, pede que defendam a liberdade e os direitos da Igreja, as escolas populares e as '
                       'superiores e a formação do clero, e aprova as reuniões anuais e os Sínodos provinciais.',
    'ubi-urbaniano': 'Carta de Pio IX aos Arcebispos, Bispos e Ordinários do Reino da Polônia e do Império russo, de 30 de '
                      'julho de 1864, sobre a perseguição do Governo russo à Igreja depois da insurreição: o Papa '
                      'denuncia os atos contra os católicos e a deposição do Arcebispo de Varsóvia, reprova os movimentos '
                      'imprudentes, lembra aos Príncipes que a obediência dos povos depende da fé e exorta os Bispos à '
                      'constância.',
    'incredibili': 'Carta encíclica de Pio IX, de 17 de setembro de 1863, ao Arcebispo de Bogotá e aos seus '
                    'sufragâneos: o Papa se queixa das leis e decretos do Governo da Nova Granada (bens da Igreja '
                    'tomados, ordens religiosas suprimidas, juramento exigido ao clero, bispos presos e exilados), '
                    'condena e ab-roga esses atos, exorta os eclesiásticos que cederam, louva os bispos, o clero fiel, '
                    'as religiosas e o povo, e pede orações.',
    'amantissimus': 'Carta encíclica de Pio IX, de 8 de abril de 1862, aos Patriarcas, Arcebispos e Bispos das '
                     'Igrejas de rito oriental: sobre a primazia de Pedro e dos seus sucessores, que não suprime a '
                     'variedade legítima dos ritos; a nova Congregação para os negócios do rito oriental; e o pedido '
                     'de relatórios sobre as dioceses, o clero, as escolas, os livros litúrgicos, a união com Roma e '
                     'as ordens religiosas.',
    'nullis-certe-verbis': 'Carta encíclica de Pio IX, de 19 de janeiro de 1860: agradece aos bispos e aos fiéis o apoio dado à Santa Sé '
    'depois da rebelião nas províncias da Emília e conta o que respondeu ao Imperador dos Franceses, que, em carta '
    'publicada no _Moniteur_, lhe aconselhara renunciar a essas províncias. O Papa declara que não pode ceder o que '
    'não é seu, pois o principado civil lhe foi dado pela Providência para exercer livre de todo poder civil o '
    'ministério apostólico, e pede orações e firmeza na defesa da causa.',
    'omnem-sollicitudinem': 'Carta de Pio IX, de 13 de maio de 1874, ao arcebispo de Leópolis e aos Bispos rutenos: contra o '
                             'pseudoadministrador que, na Diocese de Chelm, quis impor a liturgia dos cismáticos; a '
                             'liturgia dos Rutenos é a aprovada pela Sé Apostólica, e nada nela se inova sem a sua '
                             'autoridade.',
    'vix-dum-a-nobis': 'Carta encíclica de Pio IX, de 7 de março de 1874, aos Cardeais, Arcebispos e Bispos do Império '
                        'Austríaco: contra os projetos de lei que submetiam a Igreja ao Governo civil, revogavam a '
                        'Concordata de 1855 e ameaçavam as ordens religiosas e os bens da Igreja; e a exortação aos '
                        'Bispos a defender a liberdade da Igreja, reunidos em conselho.',
    'in-magnis-illis': 'Carta encíclica de Pio IX, de 27 de dezembro de 1873, ao Arcebispo de Utrecht, aos seus sufragâneos e aos '
                        'católicos da Holanda: o Papa declara nulas a eleição e a consagração, em Roterdã, de Gaspar João Rinkel como '
                        'pseudobispo de Haarlem pelo jansenista Hermann Heycamp, de Deventer, que no mesmo dia consagrou José Humberto '
                        'Reinkens, escolhido pelos «velhos católicos» da Alemanha; excomunga-os e exorta à conversão.',
    'etsi-multa': 'Carta encíclica de Pio IX, de 21 de novembro de 1873, a todos os Bispos: o Papa lamenta a ocupação de Roma e a '
                   'supressão de ordens e escolas religiosas, e condena as leis dos cantões suíços de Genebra e da diocese de Basileia '
                   'sobre a eleição dos párocos, o exílio do Bispo Eugênio, as leis prussianas contra a Igreja, a eleição do «bispo» '
                   'velho-católico Reinkens e as seitas maçônicas, e convida o clero e o povo à oração e à confiança.',
    'quartus-supra': 'Carta encíclica de Pio IX, de 6 de janeiro de 1873, ao Patriarca da Cilícia e ao clero e ao povo '
                      'do rito armênio, contra o cisma aberto em Constantinopla em 1870, que não aceitava a bula '
                      '_Reversurus_ (a eleição dos bispos e dos patriarcas, a administração dos bens da Igreja). O Papa '
                      'responde às acusações dos «neocismáticos» (disciplina e não dogma, direitos nacionais, direitos do Imperador Otomano), mostra com a tradição que a autoridade da Sé Apostólica alcança também a disciplina e '
                      'exorta os fiéis à firmeza.',
    'quae-in-patriarchatu': 'Carta encíclica de Pio IX ao patriarcado de Babilônia dos Caldeus, de 1.º de setembro de 1876: '
                             'o histórico do caso do Patriarca José Audo (o Malabar, as sagrações ilegítimas, a constituição '
                             '_Cum ecclesiastica disciplina_), a suspensão do Patriarca e o prazo de quarenta dias para se submeter.',
    'exortae-in-ista': 'Carta apostólica de Pio IX aos bispos do Brasil, de 29 de abril de 1876, sobre a maçonaria nas irmandades '
                        'leigas, a reserva das censuras e a sujeição dos leigos aos pastores, no tempo da prisão de Dom Vital e '
                        'de Dom Macedo Costa.',
    'graves-ac-diuturnae': 'Carta apostólica de Pio IX, de 23 de março de 1875, aos bispos, ao clero e aos fiéis da '
                           'Suíça, contra os «velhos católicos», que, com o apoio das leis civis, ocupavam paróquias '
                           'e ensinavam teologia na universidade de Berna. O Papa exorta os bispos a defender a unidade '
                           'da fé, adverte sobre as leis civis do matrimônio, anima os párocos e pede aos fiéis que se '
                           'mantenham unidos aos seus legítimos pastores.',
    'quod-nunquam': 'Carta encíclica de Pio IX, de 5 de fevereiro de 1875, aos arcebispos e bispos da Prússia, sobre as '
                    'leis de perseguição à Igreja (o _Kulturkampf_). O Papa lamenta a deposição dos bispos de Gnesna e '
                    'Posnânia e de Paderborn, declara nulas as leis por contrárias à constituição divina da Igreja, '
                    'condena os que ocupam paróquias com o apoio do Estado, distingue a lealdade devida a César da devida '
                    'a Deus e anima bispos, clero e fiéis à firmeza.',
    'gravibus-ecclesiae': 'Carta encíclica de Pio IX, de 24 de dezembro de 1874, que proclama o Jubileu universal de '
                          '1875: as condições para ganhar a indulgência (visitas às igrejas, confissão, Comunhão e '
                          'oração), as faculdades dos confessores e as dispensas, e a exortação aos bispos, ao clero '
                          'e aos fiéis para que aproveitem este tempo de graça.',
    'qui-nuper': 'Carta encíclica de Pio IX, de 18 de junho de 1859, aos Bispos: diante da sedição que tirou ao Papa '
                  'algumas das suas Províncias, depois da retirada das tropas austríacas, o Papa reprova a rebelião, '
                  'afirma a necessidade do principado civil para o exercício livre do poder sagrado, pede preces '
                  'como as de Moisés e Aarão e declara-se pronto a sofrer tudo antes que abandonar o ofício apostólico.',
    'cum-sancta-mater-ecclesia': 'Carta encíclica de Pio IX, de 27 de abril de 1859, aos Bispos: diante da guerra '
                                  'entre povos católicos, o Papa lhes pede que ordenem preces públicas pela paz, sob '
                                  'o patrocínio da Virgem Imaculada, e concede indulgências aos fiéis que delas participarem.',
    'amantissimi-redemptoris': 'Carta encíclica de Pio IX, de 3 de maio de 1858, a todos os patriarcas, '
                                       'primazes, arcebispos e bispos. Depois de mostrar a grandeza do sacrifício da '
                                       'Missa, o Papa declara que os párocos e os demais que têm cura de almas devem '
                                       'aplicar a Missa pelo povo não só nos domingos e dias de preceito, mas também '
                                       'nos dias festivos que a Santa Sé reduziu ou transferiu (nesse caso, uma só '
                                       'Missa); absolve os que o tinham omitido e reserva à Congregação do Concílio '
                                       'as dispensas.',
    'cum-nuper': 'Carta encíclica de Pio IX, de 20 de janeiro de 1858, aos arcebispos e bispos do Reino das '
                         'Duas Sicílias. O Papa agradece as felicitações do Natal, lamenta os terremotos de dezembro de '
                         '1857 e exorta os bispos à reforma dos costumes do clero, à escolha cuidadosa dos que '
                         'recebem as ordens e têm cura de almas, à educação cristã da juventude, à vigilância sobre '
                         'os livros, à boa administração das Cúrias e dos bens da Igreja, ao cuidado dos religiosos '
                         'e das monjas e à celebração dos Concílios provinciais.',
    'singulari-quidem': 'Carta encíclica de Pio IX aos Cardeais, Arcebispos e Bispos do Império da Áustria, de 17 de março '
                         'de 1856, reunidos em Viena depois da Concordata de 1855: a execução da Convenção, a defesa da fé '
                         'contra o indiferentismo e o racionalismo, a vida e a formação do clero, os Seminários, a educação '
                         'da juventude, as Missões, as visitas e os Sínodos, e os cuidados com os fiéis de rito oriental.',
    'optime-noscitis-1855': 'Carta encíclica de Pio IX aos cardeais, arcebispos e bispos do Império da Áustria, de 5 de '
                             'novembro de 1855: depois da Convenção firmada com o Imperador Francisco José, o Papa '
                             'indica aos bispos como pô-la em prática, com os sínodos, o ensino do catecismo, os '
                             'seminários, as nomeações eclesiásticas e a liturgia.',
    'apostolicae-nostrae-caritatis': 'Carta encíclica de Pio IX, de 1º de agosto de 1854, aos Bispos de toda a Igreja: pede '
                                      'orações pela paz entre os príncipes cristãos, pela concórdia dos povos e pela conversão '
                                      'dos que erram, em meio às guerras e calamidades do tempo, e concede para isso um Jubileu de '
                                      'três meses; pede também orações para que a definição da Imaculada Conceição seja bem '
                                      'inspirada.',
    'optime-noscitis-1854': 'Carta encíclica de Pio IX aos arcebispos e bispos da Irlanda, de 20 de março de 1854: '
                             'manda que se reúnam em três meses junto ao Arcebispo de Dublin, delegado apostólico, '
                             'para erguer sem demora a Universidade Católica decidida no Sínodo de Thurles, aprova '
                             'John Henry Newman como reitor e recomenda ainda a vida do clero, as missões e a '
                             'observância dos decretos de Thurles.',
    'neminem-vestrum': 'Carta encíclica de Pio IX, de 2 de fevereiro de 1854, ao Arcebispo Primaz, aos Bispos, ao clero e aos '
                        'fiéis da nação católica armênia da província de Constantinopla: depois de lembrar o que a Santa Sé '
                        'fez por eles e de lamentar as dissensões e os escritos hostis dos últimos anos, o Papa impõe silêncio '
                        'sobre as questões passadas e pede concórdia, obediência aos Bispos e zelo do clero; e declara que '
                        'o desejo da união dos cismáticos não obriga a abolir os ritos católicos nem a imitar o que eles fazem.',
    'probe-noscitis-venerabiles': 'Carta encíclica de Pio IX aos arcebispos e bispos da Espanha, de 17 de maio de 1852, '
                                   'depois da Concordata de 1851: o Papa os exorta à concórdia entre si, à defesa da '
                                   'liberdade e dos direitos da Igreja, aos Concílios Provinciais e Sínodos Diocesanos, '
                                   'à santidade e à formação do clero e à instrução católica da juventude.',
    'ex-aliis-nostris': 'Carta encíclica de Pio IX aos bispos do mundo, de 21 de novembro de 1851, que acompanha '
                         'outra do mesmo dia, em que pedia preces públicas nas calamidades do tempo: o Papa abre os '
                         'tesouros da Igreja e concede, em forma de Jubileu, a indulgência plenária, com as '
                         'condições para lucrá-la e os poderes que os confessores terão nesse tempo (absolver '
                         'casos reservados, comutar votos, dispensar de certas irregularidades), com os limites '
                         'que o Papa fixa.',
    'quibus-quantisque': 'Alocução de Pio IX aos cardeais, proferida em consistório secreto, em Gaeta, em 20 de '
                          'abril de 1849, dois anos depois do começo das reformas e cinco meses depois de deixar Roma: '
                          'o Papa narra os fatos que levaram à República Romana e ao decreto que o depõe do governo '
                          'temporal, defende o principado civil da Sé Apostólica, pede o auxílio das potências católicas '
                          'e condena de novo as sociedades secretas, o socialismo e o comunismo. Dela vêm as '
                          'proposições 40, 64 e 76 do _Syllabus_.',
    'ubi-primum-1849': 'Carta encíclica de Pio IX, de 2 de fevereiro de 1849, dada em Gaeta: o Papa recorda os pedidos '
                        'de que se defina a Imaculada Conceição e consulta todos os Bispos sobre a devoção do clero e '
                        'do povo e sobre o seu próprio parecer, antes de decidir; pede preces públicas e permite o '
                        'ofício próprio da Conceição.',
    'inter-ea': 'Carta encíclica de Gregório XVI aos bispos da Suíça, de 1º de abril de 1842, contra os decretos de '
                 'alguns cantões que aboliram mosteiros e confiscaram ou venderam os seus bens: o Papa lembra as '
                 'penas canônicas de quem toma parte nisso, declara írritas e nulas as alienações feitas sem a '
                 'autoridade da Igreja e pede aos bispos que advirtam os adquirentes de que não podem reter os '
                 'bens com a consciência tranquila.',
    'quas-vestro': 'Carta de Gregório XVI aos prelados da Hungria, de 30 de abril de 1841, sobre os matrimônios entre '
                    'católicos e acatólicos: o Papa recorda que a Igreja sempre os reprovou, louva os bispos por '
                    'terem acabado com o costume de abençoá-los sem dispensa nem cautelas e, ante a dificuldade '
                    'dos tempos, permite que o pároco assista a eles apenas como testemunha, sem nenhum rito.',
    'augustissimam-beatissimi': 'Carta encíclica de Gregório XVI aos bispos de toda a Igreja, de 21 de dezembro de 1840: o '
                                 'Papa conta como Leão XII e Pio VIII começaram a reconstruir a basílica de São Paulo fora '
                                 'dos Muros, destruída por um incêndio, anuncia a consagração do transepto e do altar-mor '
                                 'e pede aos bispos que recolham ofertas dos fiéis para terminar a obra.',
    'probe-nostis': 'Carta encíclica de Gregório XVI a todos os bispos, de 18 de setembro de 1840, sobre a propagação '
                     'da fé: o Papa lembra os assaltos dos hereges e dos incrédulos, alegra-se com as missões, com os '
                     'mártires do Tonquim e da Cochinchina e com as associações piedosas, e recomenda sobretudo a '
                     'Sociedade da Propagação da Fé, nascida em Lyon em 1822.',
    'quo-graviora-1833': 'Carta encíclica de Gregório XVI aos bispos da província eclesiástica do Alto Reno, de 4 de outubro '
                          'de 1833, contra os clérigos «reformadores» que, a partir de Offenburg, pediam a reforma da Igreja: '
                          'o aperfeiçoamento da religião pela mudança da disciplina, a autonomia das Igrejas particulares, '
                          'o fim do celibato eclesiástico, uma doutrina nova das indulgências e da penitência, a abolição '
                          'das espórtulas e o ritual em língua vulgar. O Papa os condena com as proposições da '
                          '_Auctorem fidei_ (Pio VI) e exorta os bispos a defender a Igreja. Não é a constituição '
                          '_Quo graviora_ de Leão XII (1825), sobre as sociedades secretas.',
    'cum-primum-1832': 'Carta encíclica de Gregório XVI aos arcebispos e bispos do reino da Polônia, de 9 de junho de 1832, '
                        'sobre as calamidades da insurreição de 1830-1831: o Papa os exorta a desmascarar os que, sob '
                        'pretexto de religião, levantam os povos contra o poder legítimo, e lembra, com são Paulo, são '
                        'Pedro, santo Agostinho e Tertuliano, a obediência devida aos poderes constituídos por Deus.',
    'le-armi-valorose': 'Carta encíclica de Gregório XVI aos seus súditos das quatro Legações (Bolonha, Ferrara, '
                         'Ravena e Forlì), de 12 de julho de 1831, no dia em que as tropas austríacas, chamadas pelo '
                         'Papa contra a insurreição daquele ano, deixavam as províncias: ele os exorta à obediência e à '
                         'concórdia e anuncia o perdão a quem der provas de arrependimento.',
    'quel-dio': 'Carta encíclica de Gregório XVI aos súditos dos Estados Pontifícios, de 5 de abril de 1831, escrita em italiano '
                'no fim da insurreição: o Papa dá graças a Deus pela tranquilidade restabelecida, louva a '
                'fidelidade do povo romano e das províncias e agradece ao imperador da Áustria o auxílio das suas tropas. '
                'Declara nulo o ato extorquido em Ancona ao cardeal Benvenuti, preso pelos rebeldes, e promete reger '
                'com clemência, mas também com a justiça que a segurança dos súditos exige.',
    'quo-graviora-1825': 'Constituição apostólica de Leão XII a todos os fiéis, de 13 de março de 1825, que condena as sociedades secretas: '
                         'o Papa transcreve e confirma a _In eminenti_ de Clemente XII, a _Providas Romanorum_ de Bento XIV e a '
                         'constituição de Pio VII contra os Carbonários, denuncia as sociedades secretas e a sua seita «Universitária», '
                         'proíbe-as todas sob pena de excomunhão, exorta os bispos e os príncipes a reprimi-las e chama de volta os que '
                         'nelas caíram, com um ano de facilidade para a absolvição.',
    'charitate-christi': 'Carta encíclica de Leão XII a todos os bispos, de 25 de dezembro de 1825, que acompanha a '
                         'constituição pela qual o Papa estende a todo o orbe católico a indulgência do jubileu celebrado '
                         'em Roma naquele ano. Explica a doutrina da penitência e das indulgências, pede aos bispos que '
                         'preparem os fiéis e escolham confessores prudentes e benignos, e exorta-os à reforma dos '
                         'costumes: contra a blasfêmia, a profanação das festas, o desprezo do jejum, os maus livros, os '
                         'casamentos mistos e a usura; recomenda também o clero, os seminários e os pobres.',
    'ad-plurimas': 'Carta encíclica de Leão XII a todos os bispos, de 25 de janeiro de 1825: depois do incêndio que destruiu a '
                   'basílica de São Paulo fora dos Muros, o Papa decide reconstruí-la desde os alicerces e pede aos bispos '
                   'que recolham esmolas entre os fiéis. Lembra o que São Paulo fez e sofreu pelo Evangelho, os '
                   'precedentes das basílicas de São Pedro e de São Paulo, e o sepulcro do Apóstolo, que o fogo poupou.',
    'quod-hoc-ineunte': 'Bula de Leão XII, de 24 de maio de 1824, que anuncia o Jubileu universal de 1825, a começar na '
                         'vigília do Natal de 1824. Concede a indulgência plena aos que, confessados e comungados, visitarem '
                         'as quatro basílicas de Roma, quinze ou trinta dias, e a quem for impedido de a cumprir; exorta o povo '
                         'de Roma, os bispos e os príncipes católicos, convida os separados a voltarem à Igreja e pede orações '
                         'pela fé e pela paz depois das perturbações do tempo.',
    'il-trionfo': 'Proclamação de Pio VII aos seus súditos, escrita em Cesena em 4 de maio de 1814, quando ele, libertado '
                   'do cativeiro de quase cinco anos sob Napoleão, volta aos Estados da Igreja: agradece a Deus a '
                   'libertação, anuncia o seu regresso a Roma, manda um delegado retomar a soberania e, com uma comissão '
                   'de Estado, formar um governo provisório, afirma os seus direitos sobre as terras ainda não '
                   'devolvidas e exorta à tranquilidade e à obediência.',
    'diu-satis': 'Carta encíclica de Pio VII aos patriarcas, primazes, arcebispos e bispos, escrita em Veneza em 15 de '
                  'maio de 1800, dois meses depois da eleição: a primeira do pontificado. O Papa lembra a morte de '
                  'Pio VI no exílio e a eleição em Veneza sob a proteção do imperador, e exorta os bispos a '
                  'defender a fé contra a falsa filosofia: examinar os candidatos ao clero, vigiar a formação dos '
                  'jovens, combater os maus livros, guardar as leis da Igreja e reclamar os bens que lhe foram '
                  'tomados. Termina com a dor pelos povos da França e o pedido de oração por um só rebanho.',
    'ad-nostras-manus': 'Breve de Pio VI aos cardeais, bispos, clero e povo da França, de 31 de julho de 1793, sobre '
                         'um manifesto dos chefes do exército católico da Vendeia, que mandava os párocos recorrerem a '
                         'um «bispo de Agra, vigário apostólico». O Papa declara que esse bispo não existe e que '
                         'nunca nomeou tal vigário, manda que ninguém o tenha por tal e exorta os bispos a avisar '
                         'os fiéis e a intimá-lo a deixar o título usurpado e a satisfazer à Igreja. Aos bispos '
                         'exilados, lembra que, onde faltar superior legítimo, recorram à Sé Apostólica.',
    'ignotae-nemini': 'Carta de Pio VI, de 21 de novembro de 1792, aos arcebispos, bispos, abades, abadessas, '
                       'capítulos e clero da Alemanha, para que acolham os eclesiásticos franceses exilados, em fuga '
                       'da Revolução. O Papa conta o que já fez em Roma e nos Estados da Igreja, louva a hospitalidade '
                       'de que os alemães já deram prova e os exorta, com textos de São Paulo, de São Jerônimo, do '
                       'concílio de Paris e do de Trento, a continuar.',
    'ubi-lutetiam': 'Breve de Pio VI, de 13 de junho de 1792, aos cardeais e bispos franceses, que amplia as faculdades '
                     'concedidas em 19 de março: os bispos podem absolver das censuras os eclesiásticos «intrusos» da '
                     'Igreja constitucional, com certas condições, e os presbíteros e demais clérigos de ordem inferior; '
                     'a absolvição dos arcebispos e bispos intrusos fica reservada à Santa Sé. No fim, o Papa declara '
                     'falsa e condena uma carta em forma de breve, publicada em seu nome pelos cismáticos.',
    'dum-nos': 'Breve de Pio VI, de 19 de abril de 1792, ao arcebispo, aos bispos, ao cabido, ao clero e ao povo de '
                'Avinhão e do Condado Venaissino, domínio do Papa, que a Assembleia francesa tinha anexado à França. O '
                'Papa louva a constância dos fiéis, denuncia o decreto de 3 de março e a divisão do território em '
                'departamentos, estende ao Condado as cartas monitórias dirigidas à França e as faculdades concedidas '
                'aos bispos franceses, lembra o dever de fidelidade ao príncipe legítimo, ratifica o seu quirógrafo de '
                '5 de novembro de 1791 e declara nulos os decretos da Assembleia.',
    'in-gravissimis': 'Breve de Pio VI, de 19 de março de 1792, aos cardeais, arcebispos, bispos e administradores de '
                       'diocese do reino da França. A pedido dos prelados franceses, o Papa lhes concede, por um ano, '
                       'um indulto geral de faculdades mais amplas, para governarem os fiéis no tempo da perseguição: '
                       'absolver das censuras os que prestaram o juramento cívico e o retratam, dispensar de '
                       'irregularidades e impedimentos matrimoniais, conferir benefícios e ordens, e cuidar dos '
                       'religiosos expulsos dos conventos. O indulto, com as suas 14 faculdades e condições, vem '
                       'impresso a seguir.',
    'novae-hae-litterae': 'Carta encíclica de Pio VI, de 19 de março de 1792, aos cardeais, arcebispos, bispos, cabidos, '
                           'clero e povo do reino da França, sobre a Constituição Civil do Clero. O Papa louva a constância '
                           'dos que se mantiveram fiéis e dos que se retrataram, lamenta a obstinação dos bispos '
                           'constitucionais, responde a duas objeções (a carta de 13 de abril de 1791 seria falsa, e '
                           'faltaria a sanção civil) e, em vez de excomungar, dá aos intrusos e aos seus seguidores a '
                           'segunda e a terceira admoestações canônicas, de sessenta dias cada uma.',
    'adeo-nota': 'Carta de Pio VI aos bispos, ao clero e ao povo de Avinhão e do Condado Venaissino, domínio da '
                  'Santa Sé, de 23 de abril de 1791. O Papa recorda a rebelião dos dois povos, a deliberação de '
                  'passar ao domínio da França e a eleição de um vigário capitular imposta pela força aos cônegos '
                  'de Avinhão; declara nulos esses atos, suspende o vigário e o presbítero que o assistiu, manda os '
                  'fiéis obedecerem ao arcebispo e aos párocos legítimos, rescinde as deliberações contra o seu '
                  'principado e exorta todos a voltar à obediência.',
    'charitas': 'Carta de Pio VI ao clero e ao povo da França, de 13 de abril de 1791, sobre a Constituição Civil '
                 'do Clero. O Papa conta o que fez para evitá-la, condena o juramento cívico e as eleições e '
                 'sagrações dos novos bispos (Expilly, Marolles e outros), declara suspensos os que não o '
                 'retratarem em quarenta dias e exorta bispos, cônegos, párocos, sacerdotes e fiéis a manter-se '
                 'unidos aos pastores legítimos e à Sé Apostólica.',
    'inscrutabile-divinae-sapientiae': 'Carta encíclica de Pio VI, de 25 de dezembro de 1775, a primeira do seu '
                        'pontificado, a todos os patriarcas, primazes, arcebispos e bispos. Eleito em fevereiro, o Papa '
                        'fala da sua própria eleição, pede as orações dos bispos e lhes recomenda, por ordem, a escolha '
                        'e a formação dos clérigos (com os colégios ou seminários de cada diocese), o decoro da casa de '
                        'Deus e dos objetos do culto, e a vigilância contra a filosofia incrédula, que ataca a fé, '
                        'dissolve os laços da sociedade e difunde livros envenenados. Anuncia o jubileu, concedido '
                        'no mesmo dia.',
    'salutis-nostrae': 'Bula de Clemente XIV, de 30 de abril de 1774, que proclama o jubileu universal do ano santo '
                        'de 1775, a começar na vigília do Natal de 1774. O Papa lembra por que a Igreja instituiu o '
                        'jubileu e a comunhão dos santos de que ele vive; fixa as visitas às quatro basílicas (trinta '
                        'dias para os romanos, quinze para os peregrinos) e as condições da indulgência plenária; '
                        'estende-a aos que morrerem ou adoecerem a caminho; exorta os fiéis a fazer a peregrinação a '
                        'Roma, e os bispos e os príncipes católicos a ajudá-la.',
    'cum-summi-apostolatus': 'Carta encíclica de Clemente XIV aos bispos, de 12 de dezembro de 1769, a primeira do '
                              'pontificado: o Papa confessa o temor com que assume o encargo e a confiança que '
                              'põe em Deus, pede as orações dos bispos e lhes lembra a unidade da Igreja. Exorta-os '
                              'a guardar a fé tirando a doutrina só da Escritura e da tradição, a ensinar ao povo a '
                              'obediência e a oração pelos reis e a imitar em tudo Cristo, o pastor, e anuncia o '
                              'jubileu enviado nesse mesmo dia a todos os fiéis.',
    'quam-graviter': 'Carta encíclica de Clemente XIII aos arcebispos e bispos reunidos em Paris para a Assembleia Geral '
                      'do Clero, de 25 de junho de 1766. O Papa lamenta os três _arrêts_ do Conselho Real de 24 de maio, '
                      'que, a seu ver, põem o poder da Igreja, em matéria de fé, disciplina e costumes, na dependência do '
                      'poder laico e submetem ao exame civil as constituições das ordens religiosas; pede aos bispos que '
                      'ponham diante do Rei, que prometeu ouvi-los, os abusos que daí nascem, e diz que escreve também a ele.',
    'quanta-auxilii': 'Carta apostólica de Clemente XIII, em forma de breve, de 8 de maio de 1765, aos arcebispos e bispos '
                       'reunidos em Paris para a Assembleia Geral do Clero. O Papa os exorta a tomar, reunidos, as resoluções que '
                       'curem os males da Igreja na França e detenham a conspiração dos ímpios contra a religião, pede que '
                       'confiem no Rei Cristianíssimo e lhe exponham sem reservas o que a Igreja sofre, e diz esperar que '
                       'os bispos de Alès e de Angers voltem, pela ação deles, à concórdia com os demais.',
    'ubi-primum-accepimus': 'Carta apostólica de Clemente XIII, em forma de breve, de 14 de janeiro de 1764, aos '
                             'príncipes eleitores do Sacro Império reunidos em Frankfurt para eleger o Rei dos Romanos. '
                             'O Papa se alegra com a eleição e deseja que ela recaia sobre o arquiduque José da Áustria, '
                             'de quem louva a índole, a piedade e a educação; pede aos príncipes que cuidem da defesa da '
                             'religião cristã e dos direitos da Igreja e que honrem o seu núncio, o arcebispo Nicolau de '
                             'Trajanópolis.',
    'quanto-in-dolore': 'Carta apostólica de Clemente XIII, em forma de breve, de 9 de junho de 1762, aos arcebispos '
                         'e bispos do Reino da França reunidos na assembleia extraordinária do Clero, sobre as '
                         'injúrias feitas à Igreja. O Papa se queixa de que se cala a boca aos defensores da fé '
                         'enquanto os inovadores falam à vontade, de que os ministros sagrados são perseguidos e de que '
                         'a Sociedade de Jesus foi oprimida e o seu Instituto queimado em público; exorta os bispos à '
                         'constância, a tratar do remédio na assembleia e a recorrer ao Rei, e promete defendê-los com '
                         'a sua autoridade e com a sua oração.',
    'in-dominico-agro': 'Carta encíclica de Clemente XIII aos patriarcas, primazes, arcebispos e bispos, de 14 de '
                         'junho de 1761, sobre o _Catecismo Romano_. Lembra que os Papas, seguindo o espírito do Concílio de Trento, mandaram '
                         'compor esse livro, que traz a doutrina comum da Igreja, longe de todo erro; lamenta que o amor '
                         'da novidade o tenha tirado das mãos dos pastores, com catecismos de toda sorte, divisões e '
                         'escândalo para os pequeninos; manda reimprimi-lo e recomenda que os bispos o façam usar por '
                         'quantos têm cura de almas. Pede que se escolham, para ensinar, homens que unam à ciência a '
                         'humildade, o zelo das almas e a caridade, porque a sabedoria sem paz é motivo de condenação.',
    'inscrutabili-divinae-sapientiae': 'Carta apostólica de Clemente XIV, em forma de breve, de 12 de dezembro de '
                                        '1769, a todos os fiéis: o Jubileu universal com que o Papa, no começo do '
                                        'seu pontificado, pede as orações de toda a Igreja para governá-la bem. '
                                        'Concede a indulgência plenária a quem visitar as igrejas designadas por duas '
                                        'semanas, jejuar, confessar-se, comungar e dar esmola; prevê a comutação das '
                                        'obras para os impedidos, a escolha de confessor com faculdade de absolver e '
                                        'de comutar votos, e as exceções (irregularidades, excomunhões não '
                                        'satisfeitas). Não se confunde com o Jubileu de 11 de setembro de 1769, só '
                                        'para os fiéis de Roma, que tem o mesmo início.',
    'decet-quam-maxime': 'Carta de Clemente XIV aos bispos do reino da Sardenha, de 21 de setembro de 1769, escrita a '
                          'pedido do rei Carlos Emanuel III, sobre as taxas e os ganhos que as cúrias eclesiásticas '
                          'cobravam pelos atos do ministério. O Papa lembra a tarifa de Inocêncio XI (1688) e, com '
                          'os cânones, o Concílio de Trento e as decisões das congregações romanas, proíbe receber '
                          'qualquer oferta, ainda que espontânea, pelas ordens, pelos benefícios, pelos matrimônios, '
                          'pelos sacramentos, pelas sepulturas, pelas visitas e por muitos outros atos, e fixa as '
                          'poucas remunerações permitidas ao chanceler e aos notários. O site da Santa Sé a chama '
                          '«encíclica».',
    'accedamus-cum-fiducia': 'Carta apostólica de Clemente XIII, em forma de breve, de 25 de junho de 1768, que '
                              'concede um jubileu extraordinário aos fiéis de Roma e dos lugares sujeitos à Sé '
                              'Apostólica: a indulgência plenária, nos moldes do ano santo, a quem visitar as '
                              'igrejas designadas durante quinze dias, jejuar, confessar-se, comungar e dar esmola. O '
                              'Papa dá aos confessores a faculdade de absolver dos casos reservados e de comutar '
                              'votos, prevê a comutação das obras para os impedidos e permite aplicar a indulgência '
                              'às almas dos fiéis defuntos.',
    'summa-quae': 'Carta apostólica de Clemente XIII, de 6 de janeiro de 1768, aos arcebispos e bispos do reino da '
                   'Polônia, no mesmo dia da carta ao rei Estanislau Augusto sobre o mesmo assunto: os pactos '
                   'nefandos que se firmavam nesse reino, onde a verdade se juntava ao erro. O Papa exorta os bispos '
                   'a não calar nem recuar, a defender a Igreja como um muro pela casa de Israel e a preferir o exílio '
                   'e a perda dos bens e da vida a consentir no crime alheio.',
    'christianae-reipublicae': 'Carta encíclica de Clemente XIII a todos os patriarcas, primazes, metropolitas, '
                                'arcebispos e bispos, de 25 de novembro de 1766, contra a torrente de livros que '
                                'atacam a fé, a alma imortal, os mistérios, os bons costumes e a própria Sé de Pedro. '
                                'O Papa exorta os bispos a combater o mal com todas as forças, a pôr os fiéis de '
                                'sobreaviso, a execrar os livros perversos e a pedir o auxílio dos príncipes católicos.',
    'appetente-sacro': 'Carta encíclica de Clemente XIII aos patriarcas, primazes, arcebispos e bispos, de 20 de '
                        'dezembro de 1759, às portas da Quaresma, sobre a observância do jejum. O Papa lembra o '
                        'empenho de Bento XIV em restaurar a disciplina quaresmal, teme que velhos abusos permaneçam '
                        'e novos surjam, condena o costume de quem, dispensado da abstinência de carne, toma bebidas '
                        'com leite, e pede aos bispos que ensinem aos fiéis que a penitência cristã inclui satisfazer '
                        'a justiça divina pelo jejum, pela esmola e pela oração.',
    'cum-primum-1759': 'Carta encíclica de Clemente XIII aos patriarcas, primazes, arcebispos e bispos, de 17 de '
                        'setembro de 1759, sobre os clérigos que se ocupam de comércio e de negócios seculares. O '
                        'Papa conta que pregadores de toda parte se queixam da avareza de alguns eclesiásticos e de '
                        'alguns religiosos que, pelos interesses temporais das suas comunidades, passam da medida; confirma as '
                        'leis dos seus predecessores (de Pio IV, Urbano VIII, Clemente IX e Bento XIV) contra os '
                        'clérigos negociantes, declara que o câmbio ativo é verdadeiro comércio e proibido aos '
                        'clérigos, e regula as dispensas por necessidade dos parentes. Pede aos bispos que investiguem '
                        'e punam, sem se deixar enganar por pessoas interpostas nem por interpretações frouxas, e que '
                        'cuidem também dos clérigos que servem em casas de leigos e dos que se ordenam com patrimônio '
                        'de fachada.',
    'pastoralis-officii-1759': 'Breve de Clemente XIII, de 21 de março de 1759, sobre o asilo eclesiástico no Reino da '
                                'Sardenha, a pedido do rei Carlos Emanuel III. Contra os homicídios e outros delitos '
                                'que as igrejas e lugares imunes favoreciam, o Papa declara que não têm asilo os '
                                'culpados de homicídio (salvo o casual ou em defesa própria), os incendiários, os '
                                'mandantes e cúmplices de assassinato e os salteadores de estrada, e que certos '
                                'lugares (igrejas rurais sem o Santíssimo, capelas de particulares e de fortalezas, '
                                'campanários separados, igrejas arruinadas, lojas e casas encostadas às igrejas e '
                                'conventos) deixam de gozar de imunidade. '
                                'Manda aos arcebispos e bispos do Reino que fixem um prazo para os réus se transferirem '
                                'aos lugares que continuam imunes.',
    'a-quo-die': 'Carta encíclica de Clemente XIII aos bispos, de 14 de setembro de 1758, três dias depois da '
                  'primeira, a _Venimus in altitudinem_. O Papa pede aos bispos unidade e caridade fraterna, humildade e '
                  'desprendimento (contra o desejo de dominar, a vã glória e a adulação), misericórdia com os pobres, '
                  'oração e Missa frequentes, escolha cuidadosa dos ministros, pregação, ensino do catecismo e '
                  'residência na diocese, e termina com um chamado à fortaleza e ao recurso à Sé de Pedro.',
    'venimus-in-altitudinem': 'Breve de Clemente XIII a todos os fiéis, de 11 de setembro de 1758, que proclama o '
                               'jubileu universal para o início do pontificado, dois meses depois da eleição. O Papa '
                               'confessa o temor com que assume o encargo e os males da fé e da disciplina, pede a '
                               'Deus socorro e dá a indulgência do jubileu a quem, em duas semanas, visitar as igrejas '
                               'designadas (em Roma, as três basílicas e a procissão de 17 de setembro), jejuar na '
                               'quarta, na sexta e no sábado, confessar-se, comungar e der esmola; regula os casos dos '
                               'viajantes e dos impedidos, dá aos confessores faculdades especiais e manda aos '
                               'bispos que publiquem o jubileu.',
    'quod-provinciale': 'Carta encíclica de Bento XIV aos arcebispos, bispos, párocos e missionários da Província da '
                         'Albânia, de 1º de agosto de 1754, sobre os cristãos que, sob o domínio turco, tomam nomes '
                         'turcos ou maometanos para fugir aos tributos e aos castigos. O Papa renova o cânon do '
                         'Concílio da Albânia (1703) e a carta _Inter omnigenas_ (1744): é uma simulação contrária à '
                         'sinceridade cristã e uma negação virtual da fé; proíbe tais nomes, manda que os pastores '
                         'repreendam e castiguem os culpados, e aconselha os convertidos do islã, se não forem '
                         'constantes, a fugir para terras cristãs.',
    'cum-religiosi-aeque': 'Carta encíclica de Bento XIV aos patriarcas, arcebispos e bispos da Itália, de 26 de junho '
                            'de 1754, sobre o ensino da doutrina cristã. A ocasião é a ignorância dos mistérios da fé '
                            'que se acha nos homens enviados às três basílicas patriarcais de Roma, em penitência, para '
                            'obter dispensa de impedimento matrimonial. O Papa exorta os bispos, a exemplo de São '
                            'Carlos Borromeu, a não desanimar: que os párocos, os mestres de escola, os confessores, '
                            'os pais de família e os pregadores cumpram cada um o seu dever de ensinar, e que se use o '
                            'método de Santo Agostinho, das perguntas depois da explicação.',
    'a-quo-primum': 'Carta encíclica de Bento XIV aos bispos da Polônia, de 14 de junho de 1751, sobre os judeus que '
                     'vivem nas mesmas cidades que os cristãos. O Papa se queixa de que, no Reino, os judeus se '
                     'multiplicaram, administram as rendas públicas, arrendam tabernas e terras, mandam em camponeses '
                     'cristãos, têm cristãos em casa como criados e esgotam os cristãos com as usuras; lembra que São '
                     'Bernardo reprovou o massacre dos judeus, mas que os papas proibiram aos cristãos servi-los e '
                     'dar-lhes poder sobre si; e manda aos bispos que renovem os sínodos da Polônia, que já dizem tudo '
                     'isso, começando pelos eclesiásticos, e que punam com censuras os que desobedecerem.',
    'magno-cum-animi': 'Carta encíclica de Bento XIV aos bispos da Polônia, de 2 de junho de 1751, sobre os oratórios '
                        'privados em casas de leigos. Os bispos se queixavam de controvérsias e de abusos e pediam '
                        'regras claras; o Papa lembra a história do uso, o direito dos próprios bispos às capelas dos '
                        'seus palácios, o que o Concílio de Trento reservou à Santa Sé, as condições que se impõem '
                        'nos Breves de concessão (a Missa única, os dias excetuados, as pessoas indultárias, os '
                        'privilégios dos religiosos), e manda que os bispos façam cumprir essas normas, com o '
                        'Decreto de Clemente XI (1703) anexo.',
    'elapso-proxime-anno': 'Carta encíclica de Bento XIV aos inquisidores, de 20 de fevereiro de 1751. Depois da '
                            'Constituição _Officii nostri_ (1750), sobre a imunidade local das igrejas, o Papa '
                            'declara como se retira de uma igreja o réu de heresia: o Inquisidor o retira, mas deve '
                            'avisar o Bispo, antes ou depois, e guardar a reverência devida ao lugar sagrado. Para os '
                            'outros delitos excetuados e para os foragidos das galeras e dos cárceres, valem as regras '
                            'da Constituição, com a autoridade do Bispo.',
    'quam-grave': 'Carta encíclica de Bento XIV aos patriarcas, arcebispos e bispos, de 2 de agosto de 1757, sobre os '
                   'que, sem ordenação sacerdotal, celebram Missa ou ouvem confissões. O Papa recorda as penas das '
                   'Constituições dos seus predecessores (entrega ao foro secular), as cautelas da Igreja para evitar '
                   'o crime e a sua brandura na degradação, e decide que os réus que confessam logo à primeira '
                   'pergunta do juiz sejam condenados às galés perpétuas, não à pena capital. No fim, anuncia uma '
                   'nova Constituição apostólica, anexa, com a lei para o futuro.',
    'ex-omnibus-christiani': 'Carta encíclica de Bento XIV aos cardeais, arcebispos e bispos da França reunidos na '
                              'Assembleia do Clero, de 16 de outubro de 1756. Depois de louvar a concórdia de doutrina do '
                              'episcopado e a piedade do rei, o Papa decide quando se pode negar o Viático aos que resistem '
                              'à bula _Unigenitus_: aos refratários públicos e notórios (condenados, confessos ou que o '
                              'professam), sim; aos só suspeitos por conjeturas e boatos, não, mas o pároco os deve '
                              'advertir com brandura. Pede aos bispos que ensinem essa regra ao clero.',
    'ex-quo-primum': 'Carta encíclica de Bento XIV (a «primeira carta» do _Bullarium_), de 1º de março de 1756, aos '
                      'eclesiásticos de rito grego em comunhão com a Sé Apostólica, sobre a nova edição corrigida do '
                      'Eucológio (Propaganda Fide, 1754). O Papa conta a história da correção e comenta, um por um, os '
                      'quatro Avisos postos à frente do livro: a comemoração do Papa, do Bispo e do Rei na Missa; a '
                      'Entrada Maior e a adoração dos dons ainda não consagrados; a Extrema-Unção e o Crisma, com a '
                      'forma da Confirmação entre os gregos; e as bênçãos sobre as imundícies legais, que não obrigam '
                      'à Lei antiga.',
    'allatae-sunt': 'Carta encíclica de Bento XIV aos missionários do Oriente, de 26 de julho de 1755, em resposta a '
                     'um missionário de Bassorá: os católicos armênios e sírios, que celebram nas igrejas dos latinos, '
                     'devem guardar o seu rito, o calendário e o jejum? A Santa Inquisição respondeu que nada se deve '
                     'inovar. O Papa expõe as razões com a história: a Sé Apostólica sempre quis conservar os ritos '
                     'orientais aprovados, sem exigir que os que voltam à unidade se tornem latinos, e proíbe a '
                     'passagem de um rito a outro sem licença sua. Trata ainda da procissão do Espírito Santo, do '
                     'pão ázimo, da comunhão das crianças, da concelebração, do calendário e do jejum.',
    'peregrinantes': 'Bula de Bento XIV, de 5 de maio de 1749, que proclama o Jubileu universal do ano santo de 1750, '
                      'a começar na vigília do Natal de 1749. O Papa lembra por que a Igreja instituiu o Jubileu '
                      'e a cada quantos anos o celebra; fixa as visitas às quatro basílicas de Roma (trinta dias para '
                      'os romanos, quinze para os peregrinos) e as condições da indulgência plenária; estende-a aos '
                      'que adoecerem ou morrerem a caminho; chama os hereges e cismáticos à unidade; exorta os bispos '
                      'a anunciar o Ano Santo e a dar o exemplo, e os príncipes católicos a proteger e hospedar os '
                      'peregrinos. No fim vêm os atestados de publicação em Roma.',
}
SEM_NOTAS = {'lamentabili', 'lacrimabili-statu', 'sacra-tridentina-synodus', 'vix-pervenit',
             'immensa-pastorum', 'unigenitus', 'profissao-de-fe-tridentina', 'trento-sessao-22', 'trento-sessao-13',
             'trento-sessao-6', 'trento-sessao-4', 'sublimis-deus', 'exsurge-domine',
             'cantate-domino', 'laetentur-caeli', 'benedictus-deus', 'unam-sanctam',
             'latrao-iv', 'niceia-ii', 'orange-ii',
             'simbolo-quicumque', 'gelasio-famuli-vestrae-pietatis', 'calcedonia',
             'tomus-ad-flavianum', 'niceia-i', 'simbolo-niceno-constantinopolitano', 'simbolo-dos-apostolos', 'comissao-biblica-genesis', 'constantinopla-i', 'efeso', 'officiorum-ac-munerum', 'quarto-abeunte-saeculo', 'quamquam-pluries', 'supremi-apostolatus-officio', 'tuas-libenter', 'singulari-nos', 'providas-romanorum', 'trento-sessao-14', 'trento-sessao-21', 'trento-sessao-23', 'trento-sessao-24', 'trento-sessao-25', 'in-eminenti', 'cum-occasione', 'quo-primum', 'regnans-in-excelsis', 'ex-quo-singulari', 'profissao-de-miguel-paleologo', 'eius-exemplo', 'apostolici-regiminis', 'fidei-catholicae', 'formula-de-hormisdas', 'constantinopla-ii', 'constantinopla-iii', 'exultate-deo', 'cum-praeexcelsa', 'clemente-romano-aos-corintios', 'erros-de-abelardo', 'ad-abolendam', 'ad-nostrum-qui', 'in-agro-dominico', 'cartago-418', 'indiculus', 'latrao-649', 'pelagio-humani-generis', 'tomus-damasi', 'toledo-xi', 'toledo-i', 'constantinopla-543', 'quiercy-853', 'valence-855', 'constantinopla-iv', 'post-obitum', 'arles-473', 'friuli-796', 'commissum-divinitus', 'consulenti-tibi', 'braga-i', 'zacarias-745', 'reims-1148', 'ne-super-his', 'autrecourt', 'proposicoes-laxistas-1679', 'caelestis-pastor', 'proposicoes-jansenistas-1690', 'cum-alias', 'toledo-iv-633', 'toledo-vi-638', 'dionisio-262', 'comissao-biblica-1905', 'constanca-wyclif-hus', 'bautain-1840', 'bonnetty-1855', 'ontologismo-1861', 'ciencia-alma-cristo-1918', 'berengario', 'maiores-ecclesiae', 'cum-marthae', 'unigenitus-1343', 'execrabilis', 'ex-omnibus-afflictionibus', 'ad-sanctam-beati-petri', 'regiminis-apostolici', 'comissao-biblica-1906', 'comissao-biblica-1907', 'comissao-biblica-1908', 'comissao-biblica-1911', 'espiritismo-1917', 'teosofismo-1919', 'inter-praecipuas', 'nuper-ad-nos', 'comma-joanino-1897', 'flaviano-448', 'super-soliditate', 'trento-sessao-5', 'trento-sessao-7', 'cum-dudum', 'agatao-680', 'fideli-ac-devota', 'super-quibusdam', 'grave-nimis', 'cum-postquam', 'summo-iugiter', 'grande-munus', 'teses-tomistas-1914', 'pastoralis-officii', 'gravissimo-officii', 'dum-acerbissimas', 'inter-sodalicia', 'cum-quorumdam', 'cum-sicut-accepimus', 'licet-ea-quae', 'formula-de-auxiliis', 'pastorale-officium', 'regimini-universalis', 'cum-ad-aures', 'inter-multiplices-1690', 'detestabilem', 'deessemus-nobis', 'etsi-fraternitatis', 'singulari-nobis', 'acerbissimum-vobiscum', 'mirabilis-illa-constantia', 'ab-aegyptiis', 'transiturus', 'gloriosam-ecclesiam', 'licet-iuxta-doctrinam', 'antiquorum-habet', 'ex-gravi-ad-nos', 'constanca-sessao-13', 'quilibet-tyrannus', 'inter-multiplices-1515', 'in-eam-pro-nostro', 'gaudemus-in-domino', 'debitum-officii', 'apostolicam-sedem', 'sicut-universitatis-conditor', 'quanto-te-magis', 'cum-venisset', 'regi-regum', 'sicut-aqua', 'dilectionis-vestrae', 'si-tamen-licet', 'institutio-universalis', 'per-filium-nostrum', 'olim-quidem', 'inter-ea-quae', 'sicut-rationi', 'quantum-presbyterorum', 'manet-beatum', 'confidimus-quidem', 'ut-nobis-gratulationem', 'quanta-fraternitati', 'sollicitudinis-quidem', 'regressus-ad-nos', 'magna-indignatione', 'si-instituta', 'inter-ceteras', 'directa-ad-decessorem', 'optarem-semper', 'licet-per-nostros', 'quam-laudabiliter', 'promisisse-me', 'constitutum-vigilii', 'moyses-vir-dei', 'etsi-pastoralis', 'in-terra-pax', 'de-duabus-naturis', 'omnium-bonorum-spes', 'quod-iam-diu', 'nobilissima-gallorum-gens', 'pergrata-nobis', 'pastoralis-vigilantiae', 'iamdudum', 'paterno-iam-diu', 'spectata-fides', 'saepe-nos', 'christi-nomen', 'licet-multa', 'quam-aerumnosa', 'annus-iam-plenus', 'inimica-vis', 'vi-e-ben-noto', 'catholicae-ecclesiae', 'ad-extremas-orientis', 'in-ipso', 'affari-vos', 'quod-anniversarius', 'magni-nobis', 'une-fois-encore', 'custodi-di-quella-fede', 'quod-votis', 'quae-ad-nos', 'quum-diuturnum', 'dum-multa', 'in-amplissimo', 'quam-religiosa', 'omnibus-compertum', 'urbanitatis-veteris', 'permoti-nos', 'quod-multum', 'spesse-volte', 'saepe-venerabiles-fratres', 'beneficia-dei', 'levate', 'maximae-quidem', 'nullis-certe-verbis', 'exortae-in-ista', 'qui-nuper', 'cum-sancta-mater-ecclesia', 'optime-noscitis-1855', 'probe-noscitis-venerabiles', 'ex-aliis-nostris', 'inter-ea', 'quas-vestro', 'quo-graviora-1833', 'cum-primum-1832', 'le-armi-valorose', 'quel-dio', 'charitate-christi', 'ad-plurimas', 'quod-hoc-ineunte', 'il-trionfo', 'in-gravissimis', 'charitas', 'salutis-nostrae', 'cum-summi-apostolatus', 'quam-graviter', 'quanta-auxilii', 'ubi-primum-accepimus', 'quanto-in-dolore', 'inscrutabili-divinae-sapientiae', 'decet-quam-maxime', 'accedamus-cum-fiducia', 'summa-quae', 'christianae-reipublicae', 'appetente-sacro', 'cum-primum-1759', 'pastoralis-officii-1759', 'venimus-in-altitudinem', 'quod-provinciale', 'cum-religiosi-aeque', 'a-quo-primum', 'magno-cum-animi', 'elapso-proxime-anno', 'quam-grave', 'ex-omnibus-christiani', 'ex-quo-primum', 'allatae-sunt', 'peregrinantes'}  # documentos sem notas próprias
CORRECOES = {  # id: frase sobre as correções feitas no texto de base
    'ad-catholici-sacerdotii': ('Os erros de digitalização do site (uns cento e cinquenta no texto e trinta nas notas) foram '
                                'corrigidos pelas _Acta_, e também seis referências bíblicas erradas das notas. A página 35 das '
                                '_Acta_ falta no fac-símile do site: nesse trecho (do § 57 ao § 60) o texto do site é o único '
                                'testemunho, e só se corrigiu o erro evidente.'),
    'non-abbiamo-bisogno': ('O site moderniza a grafia das _Acta_ (por exemplo, _perché_ por _perchè_), e ela ficou; onde ele '
                            'muda uma palavra, seguimos as _Acta_. Uma referência bíblica errada, também nas _Acta_, foi '
                            'corrigida (nota 4).'),
    'mit-brennender-sorge': ('O texto do site é de outra composição que não a das _Acta_: onde ele perdia uma frase '
                             '(§ 35) e onde tinha erros evidentes de digitação, seguimos as _Acta_.'),
    'casti-connubii': ('Os erros de digitalização do site (mais de sessenta) foram corrigidos pelas _Acta_, cuja '
                       'divisão em parágrafos seguimos; também por elas se acertaram as chamadas de nota que o site '
                       'trocava.'),
    'lamentabili': ('Os erros evidentes da leitura do PDF (OCR) foram corrigidos pela gramática e pelo texto '
                    'corrente do decreto.'),
    'miserentissimus-redemptor': ('Os erros de digitalização do site (uns oitenta) foram corrigidos pelas _Acta_, e também '
                                  'cinco referências bíblicas erradas das notas.'),
    'studiorum-ducem': ('Os erros de digitalização do site (uns setenta) foram corrigidos pelas _Acta_, e por elas '
                        'se juntaram três parágrafos que o site partia ao meio.'),
    'rerum-ecclesiae': ('Os erros evidentes da leitura do PDF (OCR) foram corrigidos pela gramática, pelo sentido e pela '
                        'versão inglesa do site; as notas, que nas _Acta_ recomeçam a cada página, vão numeradas em sequência.'),
    'quas-primas': ('Os erros de digitalização do site foram corrigidos pelas _Acta_.'),
    'ubi-arcano': ('Os erros de digitalização do site (uns quarenta) foram corrigidos pelas _Acta_, cuja divisão em '
                   'parágrafos seguimos. Num deles a palavra muda o sentido: no § 4, os negócios «que encontramos já '
                   'iniciados» (_inita_), onde o site tem _finita_ («terminados»).'),
    'ad-beatissimi': ('Os erros evidentes de digitalização do site (uns quarenta) foram corrigidos. Num caso, no § 19, a '
                      'palavra estragada foi lida como _firmitatis_ («firmeza»), como nas _Acta_.'),
    'sacrorum-antistitum': ('Os erros evidentes de digitalização (uns trinta) foram corrigidos, e as chamadas de '
                            'nota que o site perdia ou trocava voltaram ao lugar das _Acta_.'),
    'pacem-dei-munus': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros '
                        'dele; os evidentes (uns quarenta) foram corrigidos pela gramática e pelos textos citados. '
                        'Em dois a palavra muda o sentido: no § 9, os inimigos que devemos «amar» (_diligamus_) '
                        'como irmãos, onde o site tem _dirigamus_; e no § 19, «dirigir-Nos» (_alloqui_) a todos '
                        '«com toda a verdade» (_verissime_), onde o site tem _alioqui_ e _ferissime_.'),
    'spiritus-paraclitus': ('Os erros de digitalização do site (uns setenta no texto e trinta nas notas) foram '
                            'corrigidos pelas _Acta_.'),
    'quam-singulari': ('Os erros evidentes da leitura do PDF (OCR), uns quinze, foram corrigidos pela gramática e pelos '
                       'textos citados; as notas, que nas _Acta_ recomeçam a cada página, vão numeradas em sequência. '
                       'Num caso a correção muda o sentido: a data do decreto _Sacra Tridentina Synodus_, que o PDF dá '
                       'como 26 de dezembro de 1905, é 20 de dezembro.'),
    'humani-generis-redemptionem': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os '
                                    'erros dele; os evidentes (uns trinta) foram corrigidos pela gramática e pelos textos '
                                    'citados. Três mudam o sentido: no § 1, Cristo «morrendo» (_moriendo_) no altar da '
                                    'Cruz, onde o site tem _monendo_; no § 3, as causas destes «males» (_malorum_), onde '
                                    'tem _maiorum_; e no § 10, «entre as verdades reveladas» (_revelatis_), onde tem _revelatio_.'),
    'sacra-tridentina-synodus': ('Os erros evidentes da leitura do PDF (OCR) foram corrigidos pelo '
                                 'fac-símile e pela reimpressão oficial nas _Acta Apostolicae Sedis_ (AAS 2 (1910), '
                                 'p. 894-898); nenhum muda o sentido.'),
    'e-supremi': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros '
                  'dele; os evidentes (uns trinta) foram corrigidos pela gramática e pelos textos citados. O site '
                  'junta vários parágrafos num só e perdeu muitos itálicos; aqui os parágrafos e os itálicos são '
                  'os das _Acta_, e as notas, numeradas em sequência. Uma correção muda o sentido: no § 5, os '
                  '«males» (_malorum_) que se esperam no fim dos tempos, onde o site tem _maiorum_.'),
    'acerbo-nimis': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; os '
                     'evidentes (uns vinte e cinco) foram corrigidos pela gramática e pelos textos citados. As '
                     'referências, que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como nas '
                     '_Acta_, numeradas em sequência. Três correções mudam levemente o sentido: no § 14, «sairá» '
                     '(_egredietur_), onde o site tem _egreditur_; no § 15, os «prazeres» obscenos (_voluptatibus_), onde '
                     'tem _voluntatibus_; e no § 21, as «exortações» (_hortationibus_), onde tem _notationibus_.'),
    'ad-diem-illum': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros '
                      'dele; os evidentes (uns quinze) foram corrigidos pela gramática e pelos textos citados. As '
                      'referências, que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como nas '
                      '_Acta_, numeradas em sequência. Duas correções mudam o sentido: no § 4 e no § 33, «o extremo dos '
                      'males» e o «dilúvio de males» (_malorum_), onde o site tem _maiorum_; e no § 15, não se encontra '
                      'o Menino senão «com» Maria (_cum_), onde o site tem _eum_.'),
    'mirae-caritatis': ('A transcrição do site e o reconhecimento de texto das _Acta_ têm erros diferentes; os do site (uns '
                        'quarenta) foram corrigidos pelas _Acta_, pela gramática e pelos textos citados. O site junta quase '
                        'todo o documento num só parágrafo e põe as referências entre parênteses no corpo do texto, perdendo '
                        'algumas; aqui os parágrafos são os das _Acta_, e as referências voltaram a ser notas, numeradas em '
                        'sequência. Duas correções mudam o sentido: no § 7, o Senhor «deu alimento aos que o temem» '
                        '(_timentibus_, como no Salmo e nas _Acta_), onde o site tem _amentibus_ («aos loucos»); no § 7, a '
                        'leitura das _Acta_ é _instaurari_, e a tradução diz que «fossem restauradas em Cristo todas as '
                        'coisas»; e uma referência errada, também nas _Acta_, foi corrigida (nota 31).'),
    'annum-sacrum': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; '
                     'os evidentes (uma dezena) foram corrigidos pela gramática e pelos textos citados. As referências, '
                     'que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como nas _Acta_, '
                     'numeradas em sequência. A fórmula da consagração, que o site não traz, vem das _Acta_. Uma '
                     'correção muda o sentido: no § 11, a «massa de males» (_malorum_), onde o site tem _maiorum_; e '
                     'uma referência errada, também nas _Acta_, foi corrigida (nota 10).'),
    'divinum-illud-munus': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete muitos erros dele; os '
                            'evidentes (uns trinta) foram corrigidos pelas _Acta_, pela gramática e pelos textos citados. As '
                            'referências, que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como nas '
                            '_Acta_, numeradas em sequência, e os parágrafos são os das _Acta_. Duas correções mudam o sentido: '
                            'no § 11, «esforcemo-nos» (_enitamur_), onde o site tem _enitantur_; e no § 2, São Basílio fala do '
                            '«grande Deus e Salvador nosso Jesus Cristo» (_Servatore_), onde o site e as _Acta_ têm _Senatore_; e '
                            'duas referências erradas, também nas _Acta_, foram corrigidas (notas 2 e 41).'),
    'apostolicae-curae': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros '
                          'dele; os evidentes (uns vinte) foram corrigidos pelas _Acta_ e pela gramática. As '
                          'referências, que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como '
                          'nas _Acta_, e os parágrafos são os das _Acta_; as assinaturas dos cardeais, que o site não '
                          'traz, vêm delas. Nenhuma correção muda o sentido.'),
    'satis-cognitum': ('Os erros evidentes da leitura do PDF (OCR), mais de cem, foram corrigidos pela gramática e pelos '
                       'textos citados; os parágrafos e os itálicos são os das _Acta_, e as notas, que nelas recomeçam a '
                       'cada página, vão numeradas em sequência. Duas referências erradas das notas foram corrigidas (notas '
                       '30 e 42).'),
    'providentissimus-deus': ('Os erros de digitalização do site (uns cinquenta) foram corrigidos pelas _Acta_, cuja '
                              'divisão em parágrafos seguimos; no § 14, o site repetia uma frase inteira e perdia a '
                              'palavra _aeque_ («igualmente»). As referências, que o site põe entre parênteses no corpo do texto, voltaram a ser '
                              'notas, como nas _Acta_, numeradas em sequência; e uma referência errada, também nas '
                              '_Acta_, foi corrigida (nota 63: o Salmo CXVIII, não o XVIII).'),
    'lacrimabili-statu': ('Os erros evidentes da leitura do PDF (OCR), uma dúzia, foram corrigidos pela gramática; '
                          'nenhum muda o sentido.'),
    'libertas': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; os '
                 'evidentes (uns quarenta de palavra e uns quinze de pontuação) foram corrigidos pela gramática e por '
                 'outra edição das cartas de Leão XIII. As referências, que o site põe entre parênteses no corpo do '
                 'texto, voltaram a ser notas, como nas _Acta_, numeradas em sequência. Três correções mudam o '
                 'sentido: no § 18 e no § 30, «entrar em conflito» (_confligere_, _confligitur_), onde o site tem '
                 '_confugere_ e _confugitur_ («refugiar-se»); e no § 44, a Igreja não rejeita «nenhuma» (_nullum_) '
                 'forma de governo, onde o site e as _Acta_ têm _ullum_, erro evidente do impresso. Na nota 2, a '
                 'referência a Santo Agostinho, que as _Acta_ dão como n. 11, foi corrigida para n. 15.'),
    'in-plurimis': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os seus erros '
                    '(uns cinquenta), que foram corrigidos por outra edição da época, a da Desclée (_Allocutiones, '
                    'epistolae, constitutiones_, vol. III), pela gramática e pelos textos citados. Duas correções '
                    'mudam o sentido: «não só não recusou» (_non modo non_), onde falta um «não», e o modo «pagão» '
                    '(_ethnicam_) de tratar os escravos, onde o site tem _ethicam_. As referências, que o site põe '
                    'entre parênteses no corpo do texto, voltaram a ser notas, como nas _Acta_, numeradas em sequência, '
                    'com a nota 1, que o site não tem; e duas datas erradas das notas, também nas _Acta_, foram '
                    'corrigidas (notas 25 e 26).'),
    'arcanum': ('A transcrição do site vem do mesmo reconhecimento de texto (OCR) das _Acta_ e repete os erros '
                'dele; os evidentes (uns cinquenta) foram corrigidos pela gramática, pelos textos citados e por outra '
                'edição da época, a da Desclée (_Allocutiones, epistolae, constitutiones_, vol. I). As referências, '
                'que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como nas _Acta_, numeradas '
                'em sequência, e os parágrafos são os das _Acta_. Uma correção muda o sentido: no § 6, entre os '
                'hebreus era lícito a cada homem ter «mais de uma» esposa (_plus una_), como na edição da Desclée, '
                'onde o site e as _Acta_ têm _plus non_.'),
    'aeterni-patris': ('O site e o PDF das _Acta_ vêm da mesma leitura por OCR, com uns oitenta erros; foram corrigidos '
                       'pela gramática, pelos textos citados e pela edição das _Acta Leonis XIII_ (vol. I, Roma, 1881), '
                       'e as referências, que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como '
                       'nas _Acta_, numeradas em sequência. Três correções mudam o sentido: no § 8, a razão como serva '
                       'que pode «servir» (_famulari_) às doutrinas celestes, onde o OCR lia _familiari_; no § 5, a '
                       '«invicta» (_invictamque_) estabilidade da Igreja, onde lia _incidamque_; e no § 4, «proveito e '
                       'utilidade» (_utilitatemque_) da doutrina revelada, onde lia _unitatemque_.'),
    'pastor-aeternus': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; os '
                        'evidentes (uns quinze, quase todos nas notas) foram corrigidos pela gramática e pela edição das atas '
                        'do Concílio (_Acta et decreta sacrosancti et oecumenici Concilii Vaticani_, Friburgo, 1871, p. '
                        '181-187), de onde vêm também o título completo e a data no fim, que o site e as _Acta_ não trazem. '
                        'No capítulo III, o site repetia o fim do cânon anterior. As referências, que o site põe entre '
                        'parênteses no corpo do texto, voltaram a ser notas, como nas _Acta_, numeradas em sequência. Uma '
                        'correção muda o sentido: no proêmio, os fiéis «unidos» (_continerentur_) pelo vínculo da fé e da '
                        'caridade, onde o site tem _contuerentur_ («contemplassem»).'),
    'dei-filius': ('A transcrição do site vem do reconhecimento de texto das _Acta_ e repete os erros dele; os '
                   'evidentes (uns vinte) foram corrigidos pela gramática e pelo texto corrente da constituição. '
                   'As referências, que o site põe entre parênteses no texto, voltaram a ser notas, como nas '
                   '_Acta_, numeradas em sequência, e os parágrafos são os das _Acta_. Três correções mudam o '
                   'sentido: no cap. III, «pôr em dúvida essa mesma fé» (_fidem eandem_), onde o site tem _idem '
                   'eandem_; no cap. IV, «a pretexto de uma inteligência mais alta» (_altioris intelligentiae_), '
                   'onde tem _altior_; e no cânon 3 do grupo II, «elevado» (_evehi_), onde tem _evelli_ '
                   '(«arrancado»).'),
    'quanta-cura': ('As _Acta_ trazem a encíclica só até o pedido de orações, e o _Syllabus_ inteiro; o resto da '
                    'encíclica foi conferido com duas edições latinas de 1865 e 1869. Os erros de digitação do site '
                    '(uns cinquenta) foram corrigidos, e o _Syllabus_, que o site dá pelo texto do Denzinger, voltou ao '
                    'das _Acta_. Algumas correções mudam o sentido: na encíclica, tirar «aos cidadãos e à Igreja» '
                    '(_civibus et Ecclesiae_) a faculdade de dar esmolas, onde o site tem «aos cidadãos da Igreja»; no '
                    '_Syllabus_, a nota inteira depois da proposição LXXVI, que o site resume, e a fonte da proposição '
                    'LXXX, a alocução _Iamdudum cernimus_, de 18 de março de 1861 (o site dá outra).'),
    'ineffabilis-deus': ('Os erros da leitura do texto (OCR), uns trinta, foram corrigidos pela comparação das duas; um deles '
                         'muda o sentido: entre as penas da constituição de Alexandre VII citada na bula, a '
                         '«inabilidade perpétua para pregar» (_ad concionandum_), onde a leitura dava _ad '
                         'condonandum_ («para perdoar»). As duas edições têm os mesmos parágrafos e a mesma nota.'),
    'qui-pluribus': ('Os erros evidentes da leitura digital (uns oitenta) foram corrigidos pela gramática e pela '
                     'edição romana de 1865 (_Acta SS. D. N. Pii PP. IX_); as notas, que recomeçam a cada página, '
                     'vão numeradas em sequência. Duas referências do próprio original estavam trocadas e foram '
                     'acertadas: o «obséquio racional» é de Rm 12,1, e «não há poder que não venha de Deus», de '
                     'Rm 13,1-2.'),
    'in-supremo-apostolatus': ('As _Acta_, que tiraram o texto de uma coleção da Propaganda Fide, perdem um pedaço da frase '
                               'central e três notas; restituímos tudo pela impressão romana de 1840 (_Typis Collegii '
                               'Urbani_) e pelo Denzinger-Hünermann (DH 2745-2746), e pelas mesmas fontes corrigimos três '
                               'erros evidentes. A restituição muda o sentido: ninguém ouse «maltratar injustamente índios, '
                               'negros ou outros homens semelhantes» (_Indos, Nigritas, seu alios huiusmodi homines iniuste '
                               'vexare_), onde as _Acta_ têm só _vexare_, sem objeto.'),
    'mirari-vos': ('A transcrição do site foi conferida com as _Acta_ e com outra edição do século XIX, a de '
                   'Bolduque (Holanda); os erros evidentes (uns quarenta) foram '
                   'corrigidos. Três mudam o sentido: no § 16, os que chegam a «proclamar» (_ut eam praedicent_) '
                   'que a censura repugna ao direito, onde o site tem _et eam praecident_; no § 18, São Maurício '
                   'e os seus soldados preferem «morrer a matar» (_occidere_), onde o site tem _occidi_; e, no '
                   'mesmo parágrafo, Tertuliano diz «Somos de ontem» (_Hesterni_), como no _Apologético_ e na '
                   'edição de Bolduque, onde o site e as _Acta_ têm _Externi_ («estrangeiros»).'),
    'auctorem-fidei': ('Quatro erros de impressão foram corrigidos (por exemplo, _accommodatoria_ por '
                       '_accommodatiora_, como na outra impressão de 1794 e no _Bullarium_); nenhum muda o sentido. '
                       'As notas, que na impressão recomeçam a cada página, vão numeradas em sequência.'),
    'vix-pervenit': ('O texto foi conferido com a reimpressão de Prato (1845) e com o da '
                     'Wikisource latina. Quatro erros de impressão foram corrigidos (por exemplo, _concedito_ por '
                     '_concredito_, «confiado», no § 11); nenhum muda o sentido.'),
    'immensa-pastorum': ('Dois erros de impressão foram '
                         'corrigidos (_incredidilem_ por _incredibilem_, «incrível», e _observantias_ por '
                         '_observantia_, «reverência», no § 3); nenhum muda o sentido.'),
    'unigenitus': ('Pela impressão de Bolonha se corrigiram três falhas que os dois _Bullaria_, o de Turim e o de '
                   'Roma, têm em comum: nas proposições 21 e 97, palavras saltadas (a 97 dizia só que os membros mais '
                   'unidos à Igreja são tratados «como separados dela», sem «como indignos de estar na Igreja, ou»); '
                   'e, na 5, «graças interiores», onde o sentido e o francês de Quesnel pedem «exteriores». Pelo '
                   '_Bullarium_ de Roma se emendaram dois erros de impressão, que não mudam o sentido. Na proposição '
                   '15, as três edições dizem «a sua palavra eterna» (_aeternam_), onde o francês de Quesnel tem '
                   '«exterior»; seguimos as edições.'),
    'profissao-de-fe-tridentina': ('Na leitura digital, os erros evidentes (uns vinte) foram corrigidos pelas outras duas '
                                   'edições; nenhum muda o sentido. Onde as edições divergem em miudezas (_idem item '
                                   'servari_, _descendit de coelo_), ficou a de Leipzig, que concorda com a de 1845.'),
    'trento-sessao-22': ('A edição de 1834 omite uma palavra no cap. IX, restituída pela de 1564: o Concílio decide '
                         'os cânones «com o consenso unânime de todos os Padres» (_unanimi Patrum omnium '
                         'consensu_). Fora isso, as duas edições só divergem em _et_ e _ac_, e ficou a de 1834. '
                         'As referências que a edição de 1834 põe no pé da página são do editor e ficaram de fora.'),
    'trento-sessao-13': ('Três erros de impressão de 1564 foram corrigidos: _delarat_ por _declarat_ (cap. VII), '
                         '_suspicere_ por _suscipere_ (cap. VIII) e _contrarinm_ por _contrarium_ (cân. XI). Onde as '
                         'duas edições divergem, ficou a de 1564, sem mudança de sentido: por exemplo, _spiritalem_ '
                         'e _spiritaliter_ (Leipzig: _spiritualem_, _spiritualiter_), _Demum vero_ (_Demum autem_), '
                         '_quae illis haereses_ (_quae ab illis haereses_) e, no título dos cânones, _De sacrosancto_ '
                         '(_De sanctissimo_). As notas da edição de Leipzig, que são do editor, ficaram de fora.'),
    'trento-sessao-6': ('Três erros de impressão de 1564 foram corrigidos pela edição de Leipzig (por exemplo, _ammissam_ '
                        'por _amissam_). Onde as duas edições divergem, ficou a de 1564; uma diferença toca de leve o '
                        'sentido: no cap. XIV, a penitência é a «reparação de quem caiu» (_lapsi reparatio_), onde a de '
                        'Leipzig tem _lapsis_, «para os que caíram». As notas da edição de Leipzig, que são do editor, '
                        'ficaram de fora.'),
    'trento-sessao-4': ('Um erro de impressão de 1564 foi corrigido (_potissimun_ por _potissimum_). Onde as duas '
                        'edições divergem, ficou a de 1564: _ab ipsius Christi ore_ («da boca do próprio Cristo»), onde a '
                        'de Leipzig tem _ipsius Christi ore_, sem mudança de sentido, '
                        'e os nomes de alguns livros (_Hester_, _Hieremias_, _Abacuch_, onde a de Leipzig tem '
                        '_Esther_, _Ieremias_, _Habacuc_). As notas da edição de Leipzig, que são do editor, ficaram '
                        'de fora.'),
    'sublimis-deus': ('A transcrição foi conferida também com o texto de Gutiérrez (1878); cinco erros de '
                      'impressão foram corrigidos (por exemplo, _qui temporibus_ por _que temporibus_), nenhum muda o '
                      'sentido. O texto de Gutiérrez, o mais reproduzido, e o de Hernáez (1879), que começa em _Veritas '
                      'ipsa_, perdem algumas palavras; uma pesa: falta nos dois a frase sobre os que «os reduzem à '
                      'escravidão, oprimindo-os com tantas aflições quantas mal impõem aos animais brutos que os '
                      'servem», que está na bula.'),
    'exsurge-domine': ('Três lições '
                       'foram corrigidas; uma muda o sentido: na proposição 8, «nem mesmo todos os [pecados] mortais, '
                       'porque é impossível que conheças todos os mortais» (_sed nec omnia mortalia, quia impossibile est '
                       'ut omnia mortalia cognoscas_), como em Raynaldus, na Wikisource e no texto de Lutero, onde o '
                       '_Bullarium_ tem «mas todos os mortais, porque é impossível que conheças todos os veniais». '
                       'Nas proposições 18, 29 e 38 as três edições trazem lições diferentes das do texto de Lutero '
                       '(_onerum_, _enarrandi_ e _agendae_, por _operum_, _enervandi_ e _augendae_); seguimos as edições.'),
    'cantate-domino': ('Um erro dos dois _Bullaria_ foi corrigido, como o próprio editor de Turim propõe: no § 14, '
                       '«nada é de rejeitar» (_nihil reiiciendum_, como em 1Tm 4,4), onde as edições têm _recipiendum_, '
                       '«de receber». Onde o _Bullarium_ se afasta da bula original, seguimos o _Bullarium_: no § 11, '
                       'ninguém foi libertado do domínio do diabo «senão pelo mérito do mediador», onde a bula diz «pela '
                       'fé no mediador»; e, no § 10, falta uma oração na condenação de Apolinário. As outras diferenças '
                       'entre as duas edições não mudam o sentido.'),
    'laetentur-caeli': ('Pela edição de Mansi e pelo grego se corrigiram duas falhas do _Bullarium_: no § 1, a '
                        'palavra _Latini_, sem a qual a frase parece continuar a falar dos gregos; e, no § 3, as '
                        'palavras _habet, a quo etiam aeternaliter_, sem as quais a frase não se constrói. No § 5 '
                        'ficou _poenis purgatoriis_, «com penas purgatórias», de Mansi e do grego, onde o '
                        '_Bullarium_ diz _poenis purgatorii_, «com as penas do purgatório». As outras diferenças '
                        'entre as duas edições não mudam o sentido.'),
    'benedictus-deus': ('Três lições foram corrigidas; uma toca o ponto da definição: no § 3, as almas das crianças '
                        'batizadas estão no céu «logo depois da sua morte» (_mox post mortem suam_), como em Raynaldus '
                        'e no registro, onde os dois _Bullaria_ saltam o _mox_. No § 1, uma frase sem sentido nos '
                        '_Bullaria_, sobre as outras disputas dos teólogos, foi emendada pelo registro; no § 3, '
                        '_intercessione_ virou _intercisione_ («interrupção»), como em Raynaldus. A sanção final vem '
                        'abreviada na edição («etc.»).'),
    'unam-sanctam': ('Friedberg imprime o texto da edição romana do _Corpus_ (1582); onde o aparato dele dá a lição '
                     'do registro e Raynaldus concorda, ficou a do registro, em onze lugares. Uma toca a frase que '
                     'define: o registro e os manuscritos do _Corpus_ dizem «declaramos, dizemos e definimos», sem o '
                     '«e pronunciamos» que a edição romana acrescenta; as outras não mudam o sentido (por exemplo, '
                     '«poder divino», _divina potestas_, onde a edição romana tem só _divina_). Na citação de Rm '
                     '13,1, onde as duas testemunhas do registro discordam, ficou a edição romana.'),
    'latrao-iv': ('Dois erros de impressão de Mansi foram corrigidos pelas _Decretales_, na const. 2: _Fillus_ por '
                  '_Filius_ e _Pater ergo_ por _Patet ergo_ («é claro, portanto»). Onde as _Decretales_ têm outra '
                  'redação, ficou Mansi: por exemplo, na const. 1, «segundo os seus méritos» (_Decretales_: «segundo '
                  'as suas obras») e o batismo «com a invocação da Trindade indivisa» (_Decretales_: «de Deus e da '
                  'Trindade indivisa»); na const. 3, «quer espiritual, quer temporal» (_Decretales_: «quer perpétuo, '
                  'quer temporário»).'),
    'niceia-ii': ('Pela edição de Hardouin se restituiu uma aclamação que falta no grego de Mansi, «Aos que chamam '
                  'ídolos às imagens sagradas, anátema», que está também na versão latina impressa ao lado em Mansi; '
                  'e se corrigiram duas palavras mal impressas, sem mudança de sentido.'),
    'orange-ii': ('Maassen reproduz a grafia merovíngia de um dos manuscritos (_fuissit_, _volumtas_, _habit_), que '
                  'se normalizou pelo uso clássico; onde esse manuscrito erra o caso, ficou a forma dos outros. Onde '
                  'Maassen e Mansi divergem ficou Maassen, sem mudança relevante de sentido: por exemplo, no cân. VI, '
                  '«oramos» (_orantibus_), que falta em Mansi. A carta de Bonifácio II que confirma o concílio, uma '
                  'segunda série de assinaturas que Maassen dá à parte e as notas do editor ficaram de fora.'),
    'simbolo-quicumque': ('Não houve erro de impressão a corrigir. Onde Burn diverge, ficou o texto de Ommanney, sem '
                          'mudança de doutrina: por exemplo, «ao terceiro dia» (_tertia die_, v. 36), que falta em Burn '
                          'e em vários manuscritos antigos, e, no v. 25, a ordem «a unidade na Trindade e a Trindade na '
                          'unidade», que Burn inverte.'),
    'gelasio-famuli-vestrae-pietatis': ('No texto de Thiel não houve correção. Onde Thiel e Migne divergem, ficou Thiel, que '
                                        'segue os manuscritos; uma diferença pesa: no § 2, os sacerdotes prestam contas '
                                        '«pelos próprios reis dos homens» (_hominum_), onde Migne, com Barônio e sem '
                                        'manuscrito, tem «ao Senhor» (_Domino_).'),
    'calcedonia': ('Uma emenda muda o sentido: na confissão, onde o grego de Mansi tem «de duas naturezas» '
                   '(_ἐκ δύο φύσεων_), lemos «em duas naturezas» (_ἐν δύο φύσεσιν_), com a versão latina do '
                   'próprio Mansi (_in duabus naturis_), com Bright e com a citação corrente. Três erros '
                   'evidentes dos cânones foram corrigidos pela margem de Mansi ou por Bright; um deles pesa: no '
                   'cânon 17, «exarca» (_ἐξάρχῳ_), onde Mansi tem «prefeito» (_ἐπάρχῳ_), o magistrado civil. O '
                   'símbolo de Niceia ficou na forma que Mansi dá neste lugar, com acréscimos tirados do de '
                   'Constantinopla; Bright imprime a forma de 325. As notas e as variantes de Mansi ficaram de '
                   'fora.'),
    'tomus-ad-flavianum': 'Quatro erros de impressão da _Patrologia Latina_ foram corrigidos pela edição de '
                           'Schwartz, sem mudança de sentido. Uma lição dos Ballerini foi trocada: no § 4, o Filho de '
                           'Deus entra «nestas regiões ínfimas do mundo» (_infima_), com Schwartz, a versão grega antiga e '
                           'o Denzinger, onde os Ballerini imprimem «nestas coisas fracas do mundo» '
                           '(_infirma_). Nas outras diferenças entre as duas edições, nenhuma de doutrina, ficaram '
                           'os Ballerini; por exemplo, no § 2, «sempre virgem» e as palavras «Admirável, Conselheiro» '
                           'na citação de Isaías, que Schwartz não tem.',
    'niceia-i': 'Uma emenda muda o sentido: no cânon XII, onde o grego de Mansi diz que alguns penitentes julgaram '
                 'bastar «a aparência de _não_ entrar na igreja» (_τοῦ μὴ εἰσιέναι_), lemos «a aparência de entrar na '
                 'igreja», com a nota do próprio Mansi («_rectius_», tirada de Hardouin e de Zonaras), com a versão '
                 'latina impressa ao lado e com Bright. Quatro erros evidentes de impressão foram corrigidos (por '
                 'exemplo, no cânon XII, «honras», _τιμάς_, onde o sentido e a versão latina pedem «alguns», _τινάς_), '
                 'e, no título dos cânones, «cônsules» (_ὑπάτων_) por «prefeitos» (_ὑπάρχων_), como manda a margem de '
                 'Mansi. O símbolo é o que Mansi dá neste lugar, com «ou criado» no anatematismo; Bright, que o tira '
                 'das atas de Calcedônia, não tem essas palavras. As notas e as variantes de Mansi ficaram de fora.',
    'simbolo-niceno-constantinopolitano': 'Não houve erro de impressão a corrigir: o Missal de 1894 e o de 1570 têm as mesmas palavras e diferem só na '
        'grafia e na pontuação. Onde a pontuação muda o sentido, a tradução segue a de 1570, que é também a do grego: '
        '«foi também crucificado por nós sob Pôncio Pilatos, padeceu e foi sepultado» (pela de 1894, «foi também '
        'crucificado por nós; padeceu sob Pôncio Pilatos e foi sepultado»).',
    'simbolo-dos-apostolos': 'Não houve erro de impressão a corrigir: o Breviário de 1888 e o de 1568 têm as mesmas '
                              'palavras e diferem só na grafia, nas maiúsculas e na pontuação.',
    'divini-cultus': 'Os erros de digitalização do site (uns dez) foram corrigidos pelas _Acta_, cuja divisão em '
                      'parágrafos seguimos; também por elas a referência a Celestino I, que o site põe entre '
                      'parênteses no texto, voltou a ser nota. Nenhuma correção muda o sentido.',
    'providentissima-mater-ecclesia': 'Os erros evidentes da leitura do PDF (OCR), uns quinze, além das palavras coladas '
                                       'ou de letras espaçadas, foram corrigidos pelas imagens da edição vaticana do Código '
                                       '(Roma, 1918), da mesma composição; nenhum muda o sentido. As notas, que nas _Acta_ '
                                       'recomeçam a cada página, vão numeradas em sequência.',
    'divino-afflatu': 'Os erros de digitalização do site (uns vinte) foram corrigidos pelas _Acta_, cuja divisão em '
                       'parágrafos seguimos; também por elas voltou ao texto a palavra _imprimis_ («em primeiro '
                       'lugar»), que o site perdia. As notas vão numeradas em sequência, como no site.',
    'comissao-biblica-genesis': 'O texto foi conferido com a edição oficial da Comissão, o _Enchiridion Biblicum_ '
                                 '(Roma, 1927); os dois erros evidentes da leitura do PDF (OCR) foram corrigidos, e '
                                 'nenhum muda o sentido.',
    'constantinopla-i': 'No texto de Mansi não houve erro a corrigir. Onde Bright diverge, ficou Mansi, sem '
                         'mudança relevante de sentido: por exemplo, no cânon 6, «no andamento da causa» '
                         '(_τάξει_), onde Bright tem «no exame da causa» (_ἐξετάσει_). O Símbolo da ação II e o da '
                         'definição de Calcedônia diferem só em duas expressões, que dão o mesmo português. As '
                         'notas, as variantes à margem e as versões latinas de Mansi ficaram de fora.',
    'efeso': 'Duas palavras de Mansi foram emendadas, sem mudar a doutrina: na terceira carta, § V, a união «como '
              'numa unidade de dignidade», onde Mansi tem um «Deus» que não cabe na frase (_ὡς Θεὸν ἑνότητι_), e, no § VII, o '
              '«filho do homem», onde Mansi tem «filho e homem», contra a sua própria margem. Onde Mansi diverge da '
              'lição corrente nas traduções e à margem das edições antigas, ficou '
              'Mansi; pesam duas lições: na sentença, «o impiíssimo Nestório» (à margem de Labbe: «o muito honrado»), e, na '
              'terceira carta, § VII, «o sacrifício incruento» (Bindley e a margem de Mansi: «o culto incruento»). As notas e as '
              'variantes à margem de Mansi ficaram de fora.',
    'officiorum-ac-munerum': ('O site reproduz o texto como as _Acta_ o reimprimiram no volume seguinte (ASS 30, p. 39-53, com o '
                              'comentário de J. Pennacchi, cujas notas ficaram de fora), que corrige alguns descuidos da primeira '
                              'impressão; foi conferido com esta, cuja divisão em parágrafos e cujas assinaturas seguimos. Os erros '
                              'de digitalização do site (uma dúzia) foram corrigidos pelas _Acta_, e voltou também uma leitura só '
                              'da primeira impressão: _impune_ («impunemente», que falta na reimpressão). Nenhuma correção muda o '
                              'sentido.'),
    'quarto-abeunte-saeculo': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros '
                               'dele; os evidentes (uns vinte) foram corrigidos pela gramática e pela segunda edição, '
                               'a das _Acta Leonis XIII_ (Desclée, vol. V), que devolveu também uma palavra que faltava '
                               '(_affirmarat_, «tinha afirmado»). Uma correção é conjectura nossa: Deus «providentíssimo» '
                               '(_providentissimo_), onde as _Acta_ têm _providentissime_. Nenhuma muda o sentido.',
    'longinqua': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros '
                  'dele; os evidentes (uma dúzia) foram corrigidos pela gramática e por outra edição da época, a da '
                  'Desclée (_Allocutiones, epistolae, constitutiones_, vol. VI). As referências, que o site põe entre '
                  'parênteses no corpo do texto, voltaram a ser notas, como nas _Acta_, numeradas em sequência. Uma '
                  'correção muda o sentido: no § 6, as leis «sob as quais vive a América» (_vivit_), onde o site e as '
                  '_Acta_ têm _vovit_ («a que a América fez voto»).',
    'litteras-a-vobis': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros '
                         'dele; os evidentes (uma dezena) foram corrigidos pelas _Acta_, pela gramática e por outra '
                         'edição da época, a da Desclée (_Allocutiones, epistolae, constitutiones_, vol. V). As '
                         'referências, que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como '
                         'nas _Acta_, numeradas em sequência, e duas referências erradas, também nas _Acta_, foram '
                         'corrigidas pela Desclée (notas 1 e 2). Uma correção muda o sentido: no § 6, o site intercala '
                         'quase toda a carta de Leão XIII a Thomas Coconnier sobre a _Revue Thomiste_, que nas _Acta_ '
                         'vem logo depois desta; aqui o trecho saiu, e a frase segue como nas _Acta_.',
    'praestantia-scripturae': 'A transcrição do site não vem das _Acta_: moderniza a grafia, perdeu os itálicos e as '
                               'notas e tem alguns erros. Aqui as palavras, a grafia, os itálicos e as notas são os das '
                               '_Acta_, conferidos no fac-símile; nenhuma correção muda o sentido.',
    'vehementer-nos': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; '
                       'os evidentes (uns vinte) foram corrigidos pelo fac-símile. As referências, que o site põe entre '
                       'parênteses no corpo do texto, voltaram a ser notas, como nas _Acta_, numeradas em sequência. '
                       'Duas correções mudam o sentido: no § 14, a religião restituída «com o aplauso» (_plaudentibus_) '
                       'de todos os homens de bem, onde o site tem _prudentibus_; e no § 15, «enquanto dominar» '
                       '(_dominabitur_) a paixão de oprimir, onde o site tem _dominantur_.',
    'graves-de-communi-re': 'Os erros evidentes da leitura do PDF (OCR), umas sessenta palavras, foram corrigidos '
                             'por outra edição da época, a da Bonne Presse (_Lettres apostoliques de S. S. Léon XIII_, '
                             'tomo VI, com o latim e o francês), e pela gramática; os parágrafos e os itálicos são os '
                             'das _Acta_, e as notas, que nelas recomeçam a cada página, vão numeradas em sequência. '
                             'Algumas correções mudam o sentido: no § 6 e no § 19, «os mais humildes» (_infimorum_), '
                             'onde o PDF tem _intimorum_; no § 19, «a peste dos males» (_malorum_), onde tem _maiorum_; '
                             'no § 4, os nomes que «caíram em desuso» (_obsoleverunt_), onde tem _absolverunt_; no § 8, '
                             '«ajudar» o povo (_adiutandae_), onde tem _adnotandae_; e no § 11, doutrinas que «induzem» '
                             'a perder o respeito a Deus (_alliciant_), onde tem _adiciant_.',
    'testem-benevolentiae': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os seus '
                             'erros; os evidentes (uns trinta) foram corrigidos pelas _Acta_, por outra edição da época, '
                             'a da Desclée (_Allocutiones, epistolae, constitutiones_, vol. VII), pela gramática e pelos '
                             'textos citados. As referências, que o site põe entre parênteses no corpo do texto, voltaram '
                             'a ser notas, como nas _Acta_, numeradas em sequência, e os parágrafos são os das _Acta_; '
                             'duas referências erradas, também nas _Acta_, foram corrigidas (notas 7 e 20). Nenhuma '
                             'correção muda o sentido.',
    'praeclara-gratulationis': 'O texto do site foi conferido com as _Acta_ no fac-símile do Internet Archive (o PDF do '
                                'site da Santa Sé é só o texto da leitura automática, recomposto). Os erros de '
                                'digitalização do site, uns quarenta, foram corrigidos pelas _Acta_; alguns mudam o '
                                'sentido: os «bens» (_bonorum_) que a unidade traria, onde o site tem três vezes '
                                '«honras» (_honorum_); Cristo «Salvador» (_Servatore_) do gênero humano, onde o site '
                                'tem _Senatore_; e a juventude «empurrada» (_truditur_) para os perigos da vida '
                                'militar, onde o site tem «entregue» (_traditur_). As notas, que o site omite ou põe '
                                'entre parênteses no texto, voltaram a ser as das _Acta_, com o grego das duas '
                                'citações da liturgia de São Basílio. Num lugar ficou o site: a dignidade e os '
                                '«ofícios» da Igreja (_munera_), onde as _Acta_ têm, por erro de impressão, _munere_.',
    'au-milieu-des-sollicitudes': 'O texto do site, de uma edição posterior, foi conferido com as _Acta_ no '
                                   'fac-símile do Internet Archive (o PDF do site da Santa Sé é só o texto da leitura '
                                   'automática, recomposto). A grafia moderna do site ficou (_Église_, _État_); as '
                                   'palavras voltaram a ser as das _Acta_, que o site muda ou omite em uns trinta '
                                   'lugares; algumas mudam o sentido: no § 24, o que os católicos devem combater, '
                                   '«estes abusos progressivos da legislação», que o site omite; no § 14, uma forma de '
                                   'governo que «pode ser preferível» (_peut être_), onde o site tem «talvez '
                                   'preferível» (_peut-être_). Os parágrafos são os das _Acta_, que o site divide; as '
                                   'notas, dez, em latim, voltaram a ser as das _Acta_ (o site tem três). A versão '
                                   'latina que as _Acta_ imprimem depois do texto francês ficou de fora.',
    'sapientiae-christianae': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros '
                               'dele; os evidentes (uns quarenta, quase todos de letra) foram corrigidos pela imagem da '
                               'página impressa das _Acta_ (Internet Archive). As referências, que o site põe entre '
                               'parênteses no corpo do texto, voltaram a ser notas, como nas _Acta_, numeradas em '
                               'sequência. Algumas correções mudam o sentido: no § 40, _variam_ e _consectarentur_ (o site '
                               'tem _vanam_ e _consecrentur_); no § 39, _convellant_ (o site tem _convenant_); no § 28, '
                               '_flexibus_ (o site tem _nexibus_); no § 17, _coagmentare_ (o site tem _coagmentat_); no § 33, '
                               '_improbitati_ (o site tem _improbitas_); no § 14, _evellere_ (o site tem _evehere_); e, nas '
                               'referências, Lc XVII, 5 (o site tem XVIII), Mt VI, 33 (VII), 2Pd II (n) e Lc IX, 26 (2-6).',
    'quamquam-pluries': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete poucos erros '
                         'dele; os evidentes (dois de palavra e uma vírgula) foram corrigidos pelo fac-símile: _prosperus_ e '
                         '_nobilitari_ onde o site tem _prosperas_ e _nobilitar_, e uma vírgula a mais depois de _adiunctam_ (§ 3). Um erro '
                         'do próprio impresso foi emendado: _cor dubitetur_ por _cur dubitetur_ (§ 2). O texto não tem '
                         'notas. A oração a São José, que a carta manda juntar ao Rosário e que as _Acta_ imprimem à '
                         'parte, não faz parte do texto.',
    'diuturnum': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; os '
                  'evidentes (uns vinte de palavra) foram corrigidos pelo fac-símile e pela gramática. As referências, '
                  'que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como nas _Acta_, numeradas '
                  'em sequência. Algumas correções mudam o sentido: «da sociedade civil dos _homens_» (_hominum_, não _nominum_), «o melhor modo de _afastá-los_» (_eorum propulsandorum_, não _coram_), «a força de _tantos_ males» (_tantorum_, não _fautorum_), São Gregório Magno «_confessamos_ ter sido dado» (_fatemur_, não _fatentur_), os cristãos que «_obedecem_» às leis e as «_superam_» (_obsequuntur_, _superant_; o site tem _obsequantur_, _supersunt_) e a audácia das seitas que «_crescesse_» (_invalesceret_). Nas referências, o Tratado de Santo Agostinho sobre '
                  'João é o n. 5 (o site dá 6) e a Carta aos Efésios é III, 15 (o site dá II).',
    'quod-apostolici-muneris': 'A transcrição do site vem do reconhecimento de texto das _Acta_ e traz alguns erros, que '
                                'foram corrigidos pela imagem da página impressa: «arrancar pela raiz» (_evellitur_), '
                                'onde o site tem _evehitur_, e uns dez erros de letra. Quatro são gralhas do próprio '
                                'impresso (_occultornm_, _Eccclesia_, _ses_ por _sed_, _contilit_ por _contulit_), '
                                'corrigidas. No § 10 ficou _obstantes_, como no impresso, embora o sentido pedisse '
                                '_obtestantes_. As referências, que o site põe entre parênteses no corpo do texto, voltaram '
                                'a ser notas, como nas _Acta_, numeradas em sequência.',
    'tuas-libenter': 'A leitura digital das imagens (uns cento e vinte erros) foi corrigida palavra a palavra. Três '
                      'pontos do impresso de 1863 foram emendados pela edição romana de 1865 e pelo site da Santa Sé: '
                      '_adversentur_ (o impresso tem _adversetur_), _rationis et fidei lumine_ (sem o _et_) e '
                      '_noverit_ (onde tem _notaverit_). Duas variantes das mesmas edições não entram: _ac '
                      'defenderent_ (o impresso tem _et defenderent_) e _ad proferendas ac docendas doctrinas_ (o '
                      'impresso tem _ad docendas doctrinas_).',
    'quanto-conficiamur': 'A leitura digital das imagens (uns cem erros, quase todos numa página escura) foi '
                           'corrigida pela comparação com a edição romana de 1865 e pelas imagens. O único ponto '
                           'duvidoso no volume de 1863, a palavra borrada _artes, conatus_ («empresas»), lê-se com '
                           'clareza na edição de 1865. As notas vão em sequência.',
    'singulari-nos': 'O texto foi lido na imagem das páginas e comparado com o OCR do volume; não houve erro do '
                      'impresso a corrigir.',
    'providas-romanorum': 'Uma letra caída no impresso foi restituída (_Sodalitia_ por _Sodalita_, no § 7, como nas '
                           'Pandectas e na edição de Prato); nenhum erro muda o sentido.',
    'quod-aliquantum': 'Onze erros evidentes de impressão foram corrigidos (por exemplo, _episopis_ por _episcopis_, '
                        '_praeces_ por _preces_, _statuta_ por _stulta_ no Eclesiastes, como na Vulgata, e _qui eum_ por '
                        '_qui cum_), e as aspas de fecho que faltavam em cinco lugares foram postas; nenhum muda o '
                        'sentido. As notas, que na impressão recomeçam a cada página, vão numeradas em sequência.',
    'trento-sessao-14': 'O texto de 1834 segue sem alteração de sentido: só se corrigiram erros evidentes de impressão ou de leitura (por exemplo, _lesus_ por _Iesus_). A edição romana de 1564 usa _cum_ onde a de 1834 tem _quum_ (grafia), e ficou a de 1834; no cân. X da penitência, 1564 traz _alligaveritis_ onde 1834 tem _ligaveritis_ (mesmo sentido). As referências que a edição de 1834 põe no pé da página são do editor e ficaram de fora.',
    'trento-sessao-21': 'O texto de 1834 segue sem alteração de sentido: só se corrigiram erros evidentes de impressão ou de leitura. A edição romana de 1564 usa _cum_ onde a de 1834 tem _quum_ (grafia), e ficou a de 1834; no último parágrafo, 1564 acrescenta _hos_ («hos nondum tamen excussos»), que 1834 não tem, sem efeito no sentido. As referências que a edição de 1834 põe no pé da página são do editor e ficaram de fora.',
    'trento-sessao-23': 'Nada no texto de base precisou de correção além de erros de digitalização; as duas edições '
                         'não divergem em nenhuma palavra. As referências que a edição de 1834 põe no pé da página são '
                         'do editor e ficaram de fora.',
    'trento-sessao-24': 'Nada no texto de base precisou de correção além de erros de digitalização; as duas edições '
                         'só divergem em grafia (_quum_ e _cum_, _tanquam_ e _tamquam_, _idcirco_ e _iccirco_) e, no _Tametsi_, '
                         'em duas palavras que não mudam o sentido (_damnandi sint_ em 1564, _sunt_ em 1834; _illorum Parochiae '
                         'licentia_ em 1564, _parochi_ em 1834, erro evidente). As '
                         'referências que a edição de 1834 põe no pé da página são do editor e ficaram de fora.',
    'trento-sessao-25': 'Um erro de impressão de 1834 foi corrigido (_ve!_ por _vel_, no decreto do purgatório). '
                         'Onde as duas edições divergem, ficou a de 1834, sem mudança de sentido, salvo duas '
                         'variantes que a de 1564 lê de outro modo: _qui solus noster redemptor_ (1564: _et qui '
                         'solus_) e _deferantur_ (1564: _deferatur_). As referências que a edição de 1834 põe no '
                         'pé da página são do editor e ficaram de fora.',
    'in-eminenti': 'Nenhum erro evidente do impresso foi corrigido. As diferenças entre o _Bullarium_ de Clemente XII '
    'e a transcrição de Bento XIV na _Providas Romanorum_ são de grafia e de abreviação (por exemplo, _die noctuque_ e _diu, '
    'noctuque_), e nenhuma muda a doutrina.',
    'cum-occasione': 'Na proposição IV, a edição de Roma de Cocquelines traz _quod valent_, erro de impressão que '
                      'a de Turim assinala; seguimos Turim, _quod vellent_. As duas edições coincidem em tudo mais, '
                      'salvo a grafia; no exame, Turim tem _ferventius_ e Cocquelines _ferventibus_, e seguimos '
                      'Turim. Nenhuma correção muda o sentido.',
    'quo-primum': 'Não há erro de impressão que mude o sentido. O _Bullarium_ de Turim abrevia, no trecho sobre os impressores, «S. R. E.», '
                   '«apostol.», «partib.», «nob.» e «commiss.»; essas palavras foram postas por extenso, como no '
                   'Missal de 1570. A cláusula final vem do Missal.',
    'regnans-in-excelsis': 'Nenhum erro evidente do impresso foi corrigido. A única diferença entre as duas edições '
    'conferidas é a intitulação, que a de Turim abrevia («Pius Papa V») e a de Cocquelines dá por inteiro («Pius Episcopus servus '
    'servorum Dei»); seguimos esta.',
    'ex-quo-singulari': 'Um erro evidente de impressão foi corrigido (_seluso_ por _secluso_, «excluído», na 1ª '
                         'Permissão); nenhum muda o sentido. A grafia é a do impresso (por exemplo, _pronuntiatum_).',
    'profissao-de-miguel-paleologo': 'Um erro de impressão de Mansi foi corrigido pelo grego, que está ao lado, e por Denzinger: na col. 70, '
        '«commutabilem» (mutável) por _incommutabilem_ («imutável»), erro evidente do impresso. Onde Denzinger diverge '
        'ficou Mansi, sem mudança de sentido: por exemplo, «relevandas» (Denzinger: «relevandos») e «dexteram» '
        '(Denzinger: «dextram»).',
    'eius-exemplo': 'Sete erros de impressão de Migne foram corrigidos pelo sentido e pela forma de 1210 (_orthodooam_, '
        '_contemur_, _una Filius_, _qui se_, _commitant_, _a Lugdunensis_ e _alii eos_); nenhum muda a doutrina. Por '
        'exemplo, onde o impresso tem «a Lugdunensis», ficou _a Lugdunensibus_ («dos Lioneses», os valdenses de Lyon, '
        'de quem os irmãos se separam). O trecho entre colchetes sobre o poder secular, que Migne marca como tirado do '
        'Registro XIII, ficou, entre colchetes.',
    'apostolici-regiminis': 'Não houve erro de impressão a corrigir. O _Bullarium_ separa em dois parágrafos, com ponto, '
                             'uma única frase (a que Mansi dá inteira); ficou vírgula. A sanção final, que o _Bullarium_ '
                             'abrevia («Nulli ergo etc.»), vem inteira de Mansi. Onde os dois divergem, ficou o '
                             '_Bullarium_: por exemplo, «o que sofremos com dor» (_ferimus_), onde Mansi tem «o que com '
                             'dor relatamos» (_referimus_).',
    'fidei-catholicae': 'Não houve correção no texto de Friedberg. Depois de «aperuit», cinco manuscritos acrescentam '
                         'uma frase sobre a ordem do texto de Mateus, que Friedberg não imprime e que ficou de fora. '
                         'Mansi traz só trechos, com poucas diferenças de palavras.',
    'formula-de-hormisdas': 'Não houve correção no texto de Thiel. A fórmula existe em seis formas, que diferem em '
                             'palavras; a de 517 é a completa, com a cláusula final contra quem se desviar. A forma '
                             'de 515 e a que a _Pastor aeternus_ cita (a de 869) dizem que a religião católica se '
                             'conservou «imaculada» (_immaculata_) na Sé Apostólica, onde esta diz «sem mancha» '
                             '(_citra maculam_).',
    'constantinopla-ii': 'Não houve erro de impressão a corrigir em Mansi. A grafia foi modernizada (i no lugar de j, ae '
                          'no lugar de æ, «et» no lugar de «&»). Onde o latim diz _subsistentia_, que traduz o grego '
                          '_hypóstasis_, a tradução diz «hipóstase». As notas e as variantes de Mansi ficaram de fora.',
    'constantinopla-iii': 'Dois erros evidentes de Mansi foram corrigidos: no Símbolo de Constantinopla, _τὸν σὺν '
                           'πατρί_ por _τὸ σὺν πατρί_ («que com o Pai e o Filho é adorado»), e _φίσιν_ por _φύσιν_ '
                           '(«cada natureza»). Duas palavras do grego impresso foram conferidas na imagem e ficam como estão: '
                           '_πιότητος_, «abundância» (a versão latina não a traduz; traduzida «por meio da abundância, reunida por Deus, desta nossa sagrada assembleia»), '
                           'e _προσηκαμένη_, aoristo médio de _προσίημι_ («tendo acolhido»). O Símbolo de Niceia está na '
                           'forma que Mansi dá aqui, sem _κτιστόν_ entre os adjetivos finais, como no latim.',
    'exultate-deo': 'Quatro lições do _Bullarium_ foram corrigidas: no § 6, _Entychis_ por _Eutychis_; no § 7, '
                     '_salutata_ por _salvata_ («salva») e _Deo, modo glorificamus_ por _Deo nostro glorificamus_; no '
                     '§ 12, _universe orbe_ por _universo orbe_, tudo como em Mansi (e, no § 7, como no grego). E, '
                     'no § 12, a frase «pois o sacerdote, falando na pessoa de Cristo, realiza este sacramento» '
                     '(_Sacerdos enim in persona Christi loquens, hoc conficit sacramentum_), que o _Bullarium_ de '
                     'Turim não traz, foi tomada de Mansi.',
    'cum-praeexcelsa': 'Duas lições de Friedberg se afastam das edições romanas: no começo, _praerutilat_ («resplandece»), '
                        'onde as edições romanas têm _praerutilans_, que deixaria a oração sem verbo (Friedberg anota '
                        'erro de impressão); e, na indulgência, as constituições de Urbano IV «_approbatas_», onde '
                        'Friedberg imprime _approbatae_ (e anota que se deve ler _approbatam_): ficou a lição das '
                        'edições romanas, que concorda com _constitutiones_. A data das edições romanas, _MCCCCLXVI_ '
                        '(1466), é erro de impressão, e se leu _MCCCCLXXVI_ como Friedberg.',
    'clemente-romano-aos-corintios': 'No texto de Lightfoot só houve duas palavras coladas por erro de digitação (29,2 e 32,2), separadas. Onde Lake diverge (uns 150 '
                                      'trechos em quase dez mil palavras, quase todos leituras de outros manuscritos '
                                      'ou erros da leitura digital de Lake), ficou Lightfoot, com as suas emendas '
                                      'assinaladas por ele (as de Turner, Young, Laurent e dele mesmo) e os seus '
                                      'colchetes e cruzes.',
    'erros-de-abelardo': 'Um erro de impressão de Mansi foi corrigido pelo sentido (_ab animo_ por _ab alio_, no '
                          'capítulo 14: o Pai, «que não vem de outro»). A _Patrologia Latina_ confirma o resto, e '
                          'nenhuma outra diferença muda o sentido. No Concílio de Constantinopla, Mansi e Migne '
                          'imprimem «Maniqueu» onde se esperaria «Macedônio»; ficou como no impresso. ',
    'ad-abolendam': 'Um erro de impressão de Mansi foi corrigido (_ad ministratione_ por _administratione_). Nas '
                     'diferenças em relação às _Decretales_, ficou o texto de Mansi, que é inteiro; por exemplo, as '
                     'palavras «de diversas partes do mundo» (Friedberg: «do império»).',
    'ad-nostrum-qui': 'Não houve correção de sentido no texto de Friedberg. O texto diz «qui Beguardi» sem verbo '
                      '(«os que são chamados begardos»), e a tradução o deixa assim, numa aposição.',
    'in-agro-dominico': 'Não houve correção de sentido no texto de Denifle. A lição «extollant» (e não «extollantur», '
                        'que o _Zeitschrift für deutsches Alterthum_ traz) é a do impresso. O título e as notas de '
                        'Denifle ficaram de fora. Raynaldi (_Annales ecclesiastici_, 1329) lê de outro modo o artigo '
                        '10 (a pontuação) e o artigo 23 («nec ponitur unum cum aliquo»), e traz «Dum dicitur» no '
                        'artigo 25; ficou o texto de Denifle, do original do Arquivo Vaticano.',
    'cartago-418': 'Na frase do cânon CXII, o t. 3 de Mansi tem «etiam facere diligamus» fora do lugar, o que '
                    'inverteria o sentido; ficou a frase da recensão de Isidoro (Mansi, t. 4), «ut quod faciendum '
                    'cognoverimus, etiam facere diligamus atque valeamus», que é também a do grego do próprio '
                    '_Codex_. No cânon CXVI, o erro de impressão «quinque» ficou «quicumque», como o próprio Mansi '
                    'corrige à margem. O cânon sobre as crianças mortas sem batismo, que Mansi só traz em nota '
                    'porque falta nas coleções de Dionísio e de Isidoro, ficou de fora. Onde a recensão de Isidoro '
                    'diverge sem mudar o sentido, ficou o _Codex_.',
    'indiculus': 'Na sentença IX, onde Mansi imprime «operatores» e dá «cooperatores» à margem, ficou '
                  '«cooperatores», que é também a lição de Migne e a que pede o contexto. Onde Migne diverge '
                  'sem mudar o sentido, ficou Mansi. As notas de Sirmond, de Binio e de Labbe, e as remissões à '
                  'margem, ficaram de fora.',
    'latrao-649': 'Três correções mudam o sentido e se apoiam no grego: na declaração, _intransgressibiliter_ '
                   '(«de modo inviolável») onde Mansi e Hardouin imprimem _transgressibiliter_; no cân. III, '
                   '_eum genuisse_ («o gerou», o Verbo) onde os dois imprimem _eam_; e, no cân. XVIII, _depositi_ '
                   '(«depostos») onde Mansi tem _deponti_. Menores: _immutabilem_ (cân. I) por _immutabitem_ e '
                   '_pium_ (cân. XVIII) por _piuro_. Na imagem, a palavra do cân. XX partida entre as páginas («incogni-» / «tas») ficou inteira: _incognitas_. As notas à margem de Mansi ficaram de fora.',
    'pelagio-humani-generis': 'Migne imprime _mutavi_ no exórdio (a outra parte do pedido de Rufino, que o Papa '
                               'diz ter feito), e Hardouin, na imagem, _maturavi_, «apressei-me»: ficou Hardouin, '
                               'pois _mutavi_ não tem sentido. As outras diferenças entre as duas edições são só de '
                               'pontuação e de uma palavra (_ante omne omnino_, em Migne, sem _omne_ em Hardouin).',
    'tomus-damasi': 'Dois erros de impressão da _Patrologia Latina_ foram corrigidos, sem mudança de sentido: '
                     '_Eunonium_, no artigo III, ficou _Eunomium_, como em Mansi; e a vírgula no fim do artigo V '
                     'ficou ponto final. Onde Mansi diverge, ficou a _Patrologia_; as diferenças, entre elas o '
                     '«partiatur» do artigo XXIV, estão nas notas do tradutor. Ficaram de fora o símbolo de Niceia e '
                     'as outras fórmulas que Mansi tira do códice de Lucca.',
    'toledo-xi': 'Um erro de impressão do título foi corrigido: a _Patrologia_ tem «era DCCXXIII» onde o concílio é da '
                  'era DCCXIII (675), como Mansi anota à margem. Onde Mansi diverge, ficou a _Patrologia_; as '
                  'diferenças, entre elas uma frase sobre o Pai que Mansi não tem, estão nas notas do tradutor.',
    'toledo-i': 'Não houve erro de impressão a corrigir em Mansi. A grafia foi modernizada (i no lugar de j, ae no lugar '
                'de æ, «et» no lugar de «&»). As notas e as variantes de Mansi ficaram de fora.',
    'constantinopla-543': 'Um erro de Mansi foi corrigido no anatematismo VI: _ὑλικάς_ («materiais») por _λογικάς_ '
                          '(«racionais»), como o próprio Mansi anota na margem (Paninus Prudentius) e como a versão latina '
                          'indica em nota («ratione praeditas»). As ligaduras e as contrações tipográficas foram '
                          'desfeitas, e _οἰωδήποτε_ ficou como impresso. As notas de Mansi ficaram de fora.',
    'quiercy-853': 'No capítulo IV ficou _Quod vero omnes_ (Sirmond, 1629), e não o _Quia vero_ da edição de '
                             'Hincmar de 1645, que não faz sentido na frase. Não houve outro erro a corrigir.',
    'valence-855': 'Não houve erro evidente de impressão a corrigir. No cânone IV ficaram, sem colchetes, as '
                             'palavras sobre os «quatro capítulos» que o sínodo de Langres (859) riscou, como em Sirmond.',
    'constantinopla-iv': 'Nos cânones não houve erro de impressão a corrigir em Mansi. A grafia foi modernizada (i no lugar de j, ae no lugar de æ, «et» no lugar de «&»; _Deiloquis_ por _Dei loquis_). Três lições de Mansi, que ele mesmo anota à margem com «alias», ficaram como estão, e a tradução as diz: _scriptura_ (III; margem: _pictura_), _potentia_ (XII; margem: _potentatu_) e _Dei domum_ (XII; margem: _dominum_). As notas marginais de Mansi ficaram de fora. No Terminus há três emendas: _ad injustitiae confirmationem_ foi lido _ad iustitiae_ (col. 179), _pravissimos et piissimos_ foi lido _impiissimos_ (col. 179; margem de Mansi: _forte impiissimos_), e _acquiescentem_ foi lido _non acquiescentem_ (col. 183; margem: _forte, et non acquiescentem_). As notas marginais e as _Notae ex editione Romana_ de Mansi ficaram de fora.',
    'eximiam-tuam': 'Uma só emenda ao volume romano: _maxime adversarentur_, onde ele tem _maxima_ (a edição de '
                     'Ratisbona traz _maxime_). As chamadas e notas do editor que remetem às proposições do _Syllabus_ '
                     'ficam fora; só as duas notas do próprio documento entram.',
    'gravissimas-inter': 'Uma só correção ao volume romano: a nota 2 traz «Heb. v. 12», e a passagem citada é Hb 1,1-2 '
                          '(«Heb. 1. v. 1. 2.»). As outras edições conferidas não destoam em nenhuma palavra. A '
                          'remissão do editor às proposições do _Syllabus_ fica fora; só as seis notas do próprio '
                          'documento entram.',
    'inscrutabili-dei': 'Não houve erro de impressão a corrigir. As três notas de referência, que no impresso '
                         'recomeçam a cada página, vão numeradas em sequência. O impresso não dá título à carta: '
                         'cita-se pelas primeiras palavras.',
    'post-obitum': 'Duas correções mudam o sentido: «o real _infinito_» (proposição XIV) virou «finito», como o '
                    'italiano e a proposição XV pedem, e a palavra _obiectivitas_, que falta na lista das três formas '
                    'do ser (XXVI), foi posta. Duas letras trocadas (_infinitate_, na XII; _commume_, na XV) também foram corrigidas. As duas emendas de sentido concordam com o _Enchiridion_ de Denzinger (edições de 1900 e 1911, n. 1904 e 1916).',
    'lux-veritatis': 'Os erros de digitalização do site (uns cento e quarenta) foram corrigidos pelo fac-símile das _Acta_; '
                      'também pela imagem se acertaram a data das duas encíclicas citadas nas notas (31 de dezembro) e '
                      'a referência de At 4,12.',
    'arles-473': 'Só uma emenda, de grafia: _immensas divitias_ no lugar de _inmensae divitias_ (concordância). '
                  'Onde Engelbrecht e Sirmond divergem, ficou Engelbrecht: por exemplo, a condenação de quem diz '
                  'que não há fogo nem inferno e a palavra _nullos_ na frase sobre o vínculo original, que Sirmond '
                  'omite (e que deixa a frase sem sentido). O título dos manuscritos ficou de fora.',
    'friuli-796': 'Não houve erro de impressão a corrigir: o texto é o de Werminghoff, com a grafia medieval do '
                   'manuscrito (_conpendium_, _inmaculatum_, _sinodalibus_), que ficou como no impresso. Uma frase '
                   'do começo (_exponendum decrevimus tradere hac memoria mandavimus…_) está corrompida no '
                   'manuscrito e foi traduzida como o editor a imprime.',
    'toledo-xvi': 'Três lições de Mansi foram corrigidas pelo sentido e por Migne: _mutabilem_ no lugar de '
                   '_immutabilem_ («um Filho mutável e imperfeito», na negação), _qui ait_ no lugar de _cui ait_, e '
                   '_affectum_ no lugar de _effectum_ em Santo Ambrósio, como a própria margem de Mansi; e uma oração '
                   'repetida por engano («neque Filius sine Spiritu sancto subsisteret») foi tirada. O _tomus_ do rei, '
                   'os treze capítulos disciplinares e as assinaturas ficaram de fora.',
    'singulari-quadam': 'Não houve erro de impressão a corrigir. A edição de Roma e a outra conferida diferem só em '
                         'grafia (_j_ e _i_, _quum_ e _cum_). Em dois lugares ambas trazem _miserationi_ e _miseratio_ '
                         '(§ 8), e não _misericordia_, que é a forma do Denzinger: ficou o que as duas dizem, '
                         'traduzido «misericórdia».',
    'nostis-et-nobiscum': 'O texto foi lido na imagem das páginas, sem apoio de uma leitura digital limpa (as duas '
                          'disponíveis têm muitos erros de máquina); só foram corrigidos um ponto final que faltava '
                          'e três números de citação evidentemente errados no impresso: Ex 20 (15, onde traz 45), Mt 18 (5, onde traz 15) '
                          'e Lc 6 (24, onde traz 4).',
    'commissum-divinitus': 'O texto foi lido na imagem das páginas e comparado com o OCR do volume; duas letras caídas '
                           'do impresso foram restituídas (_schismatis_ e _administrandis_), sem mudar o sentido.',
    'militantis-ecclesiae': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros '
                             'dele; os evidentes (uma dezena) foram corrigidos na imagem das páginas do volume. As '
                             'duas referências bíblicas, que o site põe entre parênteses no corpo do texto, voltaram a '
                             'ser notas, como nas _Acta_ (e a de Sabedoria é XIII, 1, não «XI»). Duas correções mudam '
                             'o sentido: no § 2, uma doutrina «mais livre» (_liberioris_), onde o site tem _uberioris_; '
                             'e no § 11, «aos ignorantes» (_insipientibus_, Rm 1,14), onde o site tem _insipientem_.',
    'notre-charge-apostolique': 'Os erros de impressão e de reconhecimento de texto foram corrigidos pela imagem das '
                                 'páginas; a grafia moderna das maiúsculas acentuadas (_Église_, _État_), que o '
                                 'impresso não acentua, foi adotada. As notas, quase todas em latim (citações de Leão '
                                 'XIII), são as das _Acta_ e ficaram em latim, em itálico.',
    'ad-salutem': 'Os erros de digitalização do site (uns cem) foram corrigidos pela imagem das páginas das _Acta_; '
                   'o site traz também, na saudação, «e Diletos Filhos», que o impresso não tem, e a divisão em '
                   'parágrafos do impresso é mais fina que a do site (duas separações restauradas). Na nota 53, o '
                   'impresso cita «lib. XV» por engano; a passagem é de _A Cidade de Deus_ V, 26. Na nota 57, o '
                   'impresso cita «Sl 116, 161» por engano; o versículo é do Salmo 118.',
    'caritate-christi-compulsi': 'O reconhecimento de texto das imagens tem dezenas de erros de letra, resolvidos na '
                                  'página impressa. Do próprio impresso só uma forma foi corrigida, sem mudar o '
                                  'sentido: no § 29, _compellamus_, onde o impresso tem _compellemus_. As notas, que no '
                                  'impresso recomeçam a cada página, vão numeradas em sequência.',
    'consulenti-tibi': 'Não houve erro a corrigir no impresso. As chamadas e remissões dos editores (ao Decreto de '
                       'Graciano e a Ivo) ficaram de fora, e o trecho entre colchetes na lista dos apócrifos, que '
                       'Migne imprime assim, foi mantido como ele o dá.',
    'braga-i': 'Não houve erro evidente a corrigir. No anatematismo X, a edição de base (a Hispana) lê _de sideribus … '
               'animi … disposita_, e o texto que o Denzinger imprime lê _vel sidera … animae … dissipata_; ficou o de '
               'Migne. No IX, o Denzinger lê _fatali signo_ onde Migne lê _fatalibus stellis_; ficou Migne.',
    'zacarias-745': 'Não houve erro de impressão de sentido a corrigir; só um erro de letra (_Zachiarias_) foi '
                             'corrigido. Na oração de Aldeberto, os nomes dos anjos são os de Mansi; a edição de '
                             'Hardouin traz outros para dois deles. ',
    'reims-1148': 'Um erro de impressão de Mansi foi corrigido pelo sentido (_Domini_ por _Deum_ em «Deus é '
                           'sábio pela sabedoria»). O Denzinger de 1900 traz o mesmo texto, e nenhuma outra diferença '
                           'muda o sentido. ',
    'ne-super-his': 'Dois erros evidentes de impressão foram corrigidos (_sunt caelo_ por _sunt in caelo_ e '
                             '_cit._ por _tit._ na lista dos cardeais). Mansi traz uma recensão mais curta, sem a '
                             'cláusula «ao recitar e ao conferir, e não ao determinar»; ficou o texto de Raynaldi. ',
    'autrecourt': 'A carta do Arquivo Vaticano tem as folhas rasgadas no alto, e o editor completou as palavras '
                   'faltantes entre colchetes; entram aqui sem os colchetes (nos dois ou três lugares em que ele deixou '
                   'pontos, ficam reticências). Não há como conferir com o manuscrito. As referências do editor aos '
                   'artigos, as notas e as chamadas de nota ficam de fora. Nenhuma correção muda o sentido.',
    'proposicoes-laxistas-1679': 'Uma lição foi corrigida, na proposição LX (_poponere_ por _proponere_), e nenhuma muda o sentido. Duas '
        'proposições (XIV e LX) trazem no _Bullarium_ menos palavras do que no Denzinger: seguimos o _Bullarium_, e '
        'as palavras a mais ficam registradas nas notas.',
    'caelestis-pastor': 'Quatro correções, nenhuma de peso na doutrina: _episcoporum_ na intitulação foi omitido (as '
                        'outras edições não o têm); a proposição que o impresso numera LXIII, repetindo o número, foi '
                        'posta como LIII; _redempionis_ virou _redemptionis_; e _mortificatio num_ (quebra de linha) '
                        'virou _mortificationum_. As variantes que os editores de Turim registram não foram seguidas, '
                        'salvo onde ficou dito.',
    'proposicoes-jansenistas-1690': 'Duas lições do _Bullarium_ diferem das do Denzinger: na proposição I, _libertate Adami_ (Denzinger, _voluntate_); '
        'na II, _a peccato mortali_ (Denzinger, _a peccato formali_); seguimos o _Bullarium_, e as duas são decisões '
        'abertas para revisão. Foram corrigidos dois erros evidentes de impressão: «In congregationi» (por '
        '_congregatione_) e o número «I.I.» da proposição III. Nenhuma outra correção muda o sentido.',
    'cum-alias': 'Uma emenda de concordância: «tamquam continente propositiones» (§ 2, impresso) virou _continentem_, '
                 'como pede _librum_. Não muda o sentido. As variantes da edição de Mainardi, três, não foram seguidas.',
    'toledo-iv-633': 'Um erro de impressão foi corrigido: a _Patrologia_ tem «suspiciens» onde Mansi e o sentido pedem '
                     '«suscipiens». Onde Mansi diverge, ficou a _Patrologia_; as diferenças estão nas notas do tradutor.',
    'toledo-vi-638': 'Um erro de impressão provável foi corrigido: a _Patrologia_ tem «solus Verbum caro factum est» onde '
                     'Mansi e o sentido pedem «solum Verbum». Onde Mansi diverge em outros pontos, ficou a _Patrologia_; as '
                     'diferenças estão nas notas do tradutor.',
    'dionisio-262': 'O grego do impresso estava corrompido pela leitura por máquina (por exemplo γ lido como τ), e foi refeito pelo '
    'sentido e pela versão latina; nenhuma correção muda a doutrina. A lição «tolher» (κωλύειν) da conclusão foi mantida.',
    'comissao-biblica-1905': 'Os erros da leitura por máquina («lunii», «Dubtum», «iuré», o sinal do selo) foram corrigidos, e '
    'nenhum muda o sentido.',
    'constanca-wyclif-hus': 'Duas lições foram corrigidas; uma muda o sentido: no artigo 16 de Hus, «então age '
                             'viciosamente» (_tunc agit vitiose_), onde Mansi imprime _virtuose_.',
    'inter-cunctas': 'Três lições do impresso de Turim foram completadas ou corrigidas, as três pelo texto de Mansi: '
                      'nos interrogatórios 6 e 7, faltavam palavras (_et quod condemnavit et condemnat esse fidei vel '
                      'bonis moribus contrarium, hoc ab eisdem esse tenendum pro condemnato_; _rite et iuste factae, et a '
                      'quolibet catholico_), e o próprio editor de Turim nota a lacuna; no 37, _mortaliter_ foi '
                      'trocado por _mortalia_.',
    'bonnetty-1855': 'Na tese 2, o parêntese da remissão a Bautain, que o impresso deixa aberto, foi fechado; não '
    'muda o sentido. ',
    'ontologismo-1861': 'O texto foi conferido com a imagem das páginas impressas das _Acta_; não houve erro a corrigir.',
    'ciencia-alma-cristo-1918': 'O texto foi conferido com a imagem da página impressa das _Acta_; não houve erro a corrigir.',
    'congratulamur-vehementer': 'Um erro de impressão da _Patrologia_ foi corrigido (_refloruisse_ por _relloruisse_, '
                                 'no primeiro parágrafo; Mansi traz _refloruisse_). Em cinco pontos Mansi tem outra '
                                 'palavra (_bigamus_, _authore_, _Hadriano_, _quicumque_, _uniusque_), sem mudar o sentido. ',
    'maiores-ecclesiae': 'Não houve correção no texto de Friedberg, só nos erros da leitura digital. O itálico e a '
                          'cruz que ele usa para marcar os trechos restituídos do registro não foram '
                          'reproduzidos; esses trechos ficam no texto.',
    'cum-marthae': 'Não houve correção no texto de Friedberg, só nos erros da leitura digital. O itálico e a cruz que '
                    'ele usa para marcar os trechos restituídos do registro não foram reproduzidos; esses trechos '
                    'ficam no texto.',
    'unigenitus-1343': 'A transcrição do OCR do volume foi conferida com a imagem da página; o único erro do próprio '
                        'impresso («nnncios») foi corrigido, e uma citação, aberta e não fechada, foi fechada.',
    'execrabilis': 'Dois erros evidentes («precipientes» e «nostrorum voluntatis») ficaram corrigidos; o texto '
                    'foi conferido na imagem da edição de Turim, t. V; a de Cherubini não foi achada em fac-símile.',
    'ex-omnibus-afflictionibus': 'O texto das proposições é o do Denzinger (1911), conferido por script com o de Baio (1696); '
        'ficaram de fora os colchetes e as indicações bíblicas do Denzinger. As diferenças entre as duas edições (a 29 e a 30, '
        'juntas em Baio; as teses 15 a 19, em forma de relato em Baio; algumas variantes) estão nas notas do tradutor.',
    'ad-sanctam-beati-petri': 'O impresso de Turim não traz erro evidente que mude o sentido. As notas do editor de '
                              'Turim apontam leituras ruins da edição de Mainardi (_iniusta_ por _inusta_, _Hhero_), '
                              'que não seguimos; na p. 246 o impresso traz _ferventibus_ e _infrascriptam_, e lemos _ferventius_ (emenda proposta pelo próprio editor); a grafia do Bullarium (as ablativas com acento grave) '
                              'foi mantida.',
    'regiminis-apostolici': 'O impresso de Turim não traz erro evidente que mude o sentido; a grafia (ablativas com '
                            'acento grave, _exequutioni_) foi mantida.',
    'proposicoes-laxistas-1665': 'Nenhum erro de impressão exigiu correção. O texto segue o Denzinger, sem as notas '
                                          'dele e sem os decretos em que as proposições foram condenadas. ',
    'comissao-biblica-1906': 'Os erros da leitura por máquina («Negatzve», «Ecclestae tudzcio», «lunii», «I,») foram corrigidos, e '
 'nenhum muda o sentido.',
    'comissao-biblica-1907': 'Os erros da leitura por máquina («Dubtum Jf.», «Liblica», as letras a) a d), o número da segunda dúvida) '
 'foram corrigidos, e nenhum muda o sentido.',
    'comissao-biblica-1908': 'Os erros da leitura por máquina («Dubtum», «kesp.», «lunii», «Futcranus», «Actzs») '
    'foram corrigidos, e nenhum muda o sentido.',
    'comissao-biblica-1911': 'O texto foi conferido com a edição oficial da Comissão, o _Enchiridion Biblicum_ (Roma, 1927) e com a '
    'transcrição independente do fac-símile do Internet Archive; não foi preciso corrigir nada no texto de base.',
    'comissao-biblica-1912': 'Os erros da leitura por máquina («ila», «widerunt», «Ganticum», «Futcranus», os numerais e '
    'o sinal do selo) foram corrigidos, e nenhum muda o sentido.',
    'espiritismo-1917': 'O texto foi conferido com a imagem da página impressa das _Acta_; não houve erro a corrigir.',
    'teosofismo-1919': 'O texto foi conferido com a imagem da página impressa das _Acta_; não houve erro a corrigir.',
    'inter-praecipuas': 'O texto foi lido na imagem das páginas e comparado com o OCR do volume; não houve erro do '
                        'impresso a corrigir.',
    'iam-vos-omnes': 'O texto foi lido na imagem do fac-símile, e os erros do impresso foram corrigidos: _aqud_ '
                      'por _apud_ na data e _inhexaustis_ por _inexhaustis_, sem mudança de sentido. As _Acta_ '
                      'põem o texto entre aspas francesas, que não foram mantidas.',
    'arcano-divinae-providentiae': 'O texto foi lido na imagem do fac-símile, e os erros do impresso foram '
                                    'corrigidos: _in ac asperitate_ por _in hac asperitate_ (letra caída), sem '
                                    'mudança de sentido. As _Acta_ põem o texto entre aspas francesas, que não '
                                    'foram mantidas.',
    'nuper-ad-nos': 'Nenhum erro de impressão foi corrigido; a grafia é a do impresso (por exemplo, _universales_, '
                     '_solicitis_). O Breve de que o Papa fala no começo, que o _Bullarium_ aqui só cita, não é '
                     'repetido.',
    'comma-joanino-1897': 'O texto foi conferido com a imagem da página impressa das _Acta_; não houve erro a corrigir '
                          '(fica a forma «capo V» do impresso).',
    'flaviano-448': 'Uma palavra de Mansi foi emendada, sem mudar o sentido: «πρόκριμα» (prejuízo), que ele imprime '
                     '«προκειμα», nos três lugares em que ocorre, com a versão latina de Mansi (_praeiudicium_) e '
                     'com Schwartz.',
    'sollicitudo-omnium-ecclesiarum': 'Nenhum erro evidente do impresso foi corrigido. Onde o _Bullarium_ de Turim e a citação de Pio IX na _Ineffabilis '
        'Deus_ diferem, seguimos Turim: _loquutiones_ (Pio IX: _locutiones_), _editos … edendos_ no § 6 (Pio IX: _edita … '
        'edenda_, como a edição de Mainardi, que o editor de Turim dá por errada), _Conceptioni_ no § 4 (Pio IX: '
        '_Conceptionis_). Nenhuma diferença muda o sentido.',
    'vineam-domini': 'Um erro evidente do impresso foi corrigido: a data da constituição _Regiminis apostolici_, citada no § 1, vem '
        'como 1664 (_MDCLXIV_), e o próprio editor de Turim, em nota, pede 1665; seguimos 1665, que é a data do documento. '
        'A correção não muda o sentido. A nota do editor no § 5 (_forsan deest sunt_) não foi seguida.',
    'ubi-primum-1824': 'O texto foi lido nas imagens do volume (o OCR é fraco demais para a conferência por script). '
                        'Uma concordância foi corrigida (_quem_ por _quam_, em _quam pestem avertendam_) e a referência a Ap 17,5, que o impresso dá como «cap. 1»; nenhuma muda o sentido.',
    'traditi-humilitati': 'O texto foi lido nas imagens do volume (o OCR é fraco demais para a conferência por script). '
                           'Quatro erros evidentes de impressão foram corrigidos: _charismitatum_ por _charismatum_ («carismas»); '
                           'nas notas, «Jerem. 2. 25» por 2. 15 (a passagem dos leões), «13. jun. 1737» por 1757 (o decreto do Índice, de Bento XIV) '
                           'e «3 Tymoth.» por 2 Tymoth. (2Tm 2,17). Nenhum muda o sentido do texto.',
    'super-soliditate': 'Dois erros evidentes de impressão foram corrigidos (_Pontifex_ por _Pontifices_, na citação de '
                        'Trento, e _Quae sumus_ por _Quaesumus_, na carta de Avito); nenhum muda o sentido. O breve não '
                        'tem notas de rodapé.',
    'trento-sessao-5': ('A edição de 1564 não tem erro de impressão neste decreto. Onde as duas edições divergem, '
                        'ficou a de 1564, sem mudança de sentido: no cânon 3, _propagatione, non imitatione_, onde a '
                        'de Leipzig tem _et propagatione_; no 4, _etiam si_ e _in semet ipsis_ (_etiamsi_, '
                        '_in semetipsis_); e no fim, _Xysti Papae Quarti_, onde a de Leipzig tem _Sixti Papae IV_. '
                        'As notas da edição de Leipzig, que são do editor, ficaram de fora.'),
    'trento-sessao-7': ('Um erro de impressão de 1564 foi corrigido pela edição de Leipzig: _Batizandum_ por '
                        '_baptizandum_ (batismo, cân. XII). Onde as duas edições divergem, ficou a de 1564, sem '
                        'mudança de sentido: por exemplo, _caerimoniae_ (Leipzig: _ceremoniae_), _spiritale_ '
                        '(_spirituale_, cân. IX) e _sollenni_ (_solemni_, cân. XIII). As notas da edição de Leipzig, '
                        'que são do editor, ficaram de fora.'),
    'cum-dudum': 'Corrigiram-se os erros evidentes do impresso (por exemplo _pannis_ por _panis_, _sit_ por _si_, _Item_ '
                 'por _Idem_ e, no art. LXXVIII, o segundo _Quarto_, que é _Quinto_), e as palavras que o editor supriu '
                 'entre parênteses entram sem eles. Oito lições foram emendadas pelo texto dos artigos citado nas '
                 'respostas armênias (Mansi). Duas mudam o sentido: no art. LVIII, os _adultos_ (_adulti_), e não «por '
                 'fim» (_ad ultimum_), é que se batizam para a remissão dos pecados; e, no art. CXVII, «são pouquíssimos '
                 'os homens» (_paucissimi sunt homines_) que sustentam a fé romana, onde Raynaldi tem uma lição sem '
                 'sentido (_purissimi singuli_). As outras: _multum perfectorum_ (art. VIII), _ut_ (art. XLIV), _pueri_ '
                 '(art. LVIII), _foco_ (art. LXXXVIII), _conferuntur_ (art. XCII) e _pro die_ (art. XXIII). Ficaram de '
                 'fora as cartas que acompanhavam o libelo, os comentários de Raynaldi e uma glosa dele no art. LXXVI.',
    'agatao-680': 'Três erros evidentes das duas edições foram corrigidos: _voluntariam_ por _voluntarium_ (a '
                  'obediência «voluntária»), _unitarum_ por _unitatum_ («cada uma das naturezas unidas») e '
                  '_divinitus_ por _divinite_ («embora de modo divino»), esta como as próprias edições propõem à '
                  'margem. As variantes de Hardouin entre colchetes, as suas notas e as remissões bíblicas que o '
                  'impresso põe entre parênteses ficaram de fora.',
    'fideli-ac-devota': 'Não houve correção no texto de Friedberg. Onde Mansi diverge ficou Friedberg, sem mudança de '
                        'sentido: por exemplo, Mansi não tem o «hoc» de «hoc sacro approbante concilio» («com a '
                        'aprovação deste sagrado concílio»).',
    'super-quibusdam': 'A transcrição foi conferida com as imagens de todas as páginas. Ficaram corrigidos alguns '
                       'erros de impressão de Theiner (_si_ por _sit_, duas vezes; _recepiant_; _consilii_ por '
                       '_concilii_; _comprehensos_ por _comprehensas_ e um _et_ que falta, como na edição de Roma). '
                       'No n. 7, ficou a emenda que Theiner põe entre parênteses (_correspondens_, _mox_), que dá o '
                       'sentido pedido pelo resto da carta. Ficaram de fora o comentário que Raynaldi intercala no n. 15 '
                       'e as notas dele e de Mansi. O texto diz que o católicos tirou dezesseis capítulos, mas a lista '
                       'tem catorze, nas duas edições.',
    'grave-nimis': 'Não houve correção no texto de Friedberg; as diferenças da edição de Veneza são só de grafia '
                   'e de pontuação.',
    'cum-postquam': 'Três lições foram corrigidas; uma completa o sentido: o poder das chaves, «às quais cabe abrir o '
                    'reino dos céus» (_aperire regnum coelorum_), como no Denzinger, onde as três edições têm só '
                    '_aperire_, sem objeto. As outras duas (_assererent_ por _asserent_ e _rationabilibus_ por '
                    '_rationalibus_) seguem a edição de Erlangen ou a de Kidd e não mudam o sentido.',
    'summo-iugiter': ('O texto foi lido na imagem das páginas e conferido com a edição de Roskovány; corrigimos um '
                      'erro do impresso, _averrucentur_ por _averruncentur_ («sejam afastados»), que está certo em '
                      'Roskovány, sem mudança de sentido. As _Acta_ dão o documento como _Epistola encyclica_; '
                      'Roskovány e o site da Santa Sé o chamam breve.'),
    'tametsi-futura': ('A transcrição do site vem de um reconhecimento de texto das _Acta_ e tem uns trinta erros; '
                       'todos foram corrigidos pela imagem das páginas. As referências, que o site põe entre '
                       'parênteses no corpo do texto, voltaram a ser notas, como nas _Acta_, numeradas em sequência, '
                       'e os parágrafos são os das _Acta_. Duas correções mudam o sentido: nos §§ 1 e 4, «males» '
                       '(_malorum_), onde o site tem «antepassados» (_maiorum_).'),
    'octobri-mense': 'A transcrição do site foi corrigida pelo fac-símile em uns vinte erros de leitura, alguns de '
                      'sentido: _conflata_ (o site tem _connata_), _liberrima consensio_ (_Uberrima_), _a moriente Filio_ '
                      '(_a monente_), _afflictosque_, _exhiberentur_, _reficit_ (_reiicit_), _polliceamur_ (_polliceantur_). '
                      'Três erros do próprio impresso foram emendados: _videantur_ por _videatur_ (§ 2), _animos_ por '
                      '_animus_ (§ 10) e _sanctificationem_ por _santificationem_; e, nas notas, Lc XXII, 43 por XIII, 5 e '
                      '2Cor VII, 1 por «Corinth, VII, I». As referências, que o site põe entre parênteses no texto, '
                      'voltaram a ser notas, como nas _Acta_, numeradas em sequência.',
    'dall-alto': ('O texto do site vem de outra edição: além de modernizar a grafia, que ficou a dele, divide os '
                  'parágrafos das _Acta_ onde elas têm travessão, tira os itálicos das citações e muda umas quinze '
                  'palavras; seguimos as _Acta_ nos parágrafos, nos travessões, nos itálicos e nas palavras. A frase de '
                  'São Gregório Magno (§ 1) está em latim nas _Acta_, e o site a dá em italiano; ficou o latim. As _Acta_ '
                  'trazem «della Frammassoneria» (§ 5), e o site, «dalla»: ficou «dalla», que dá o sentido da frase.'),
    'auspicato-concessum': 'O texto foi lido na imagem do fac-símile e comparado com o '
                           'reconhecimento de texto do volume. As notas, que nas _Acta_ recomeçam em cada página, seguem '
                           'aqui em sequência. Os erros do impresso foram corrigidos: _suaviter_ (com letras quebradas), '
                           '_pauperculi_ por _paurpeculi_ e _seditiones_ por _sedictiones_, sem mudança de sentido; e, no '
                           '§ 22, o erro dos albigenses que «tinha perturbado» o Estado (_perturbarat_, em par com '
                           '_munierat_; o impresso tem _perturbaret_).',
    'grande-munus': 'A transcrição do site vem do reconhecimento de texto das _Acta_ e traz uns vinte erros, '
                    'corrigidos pelo fac-símile; dois erros do próprio impresso (_effussa_, _asservarant_) foram '
                    'corrigidos pela gramática. Algumas correções mudam o sentido: os irmãos «progrediram» '
                    '(_profecerunt_, não _proiecerunt_); Metódio repreende o príncipe «que faltava ao dever» (_officium '
                    'deserentem_); os povos «levados» aos ritos cristãos (_traductis_); os Papas nunca permitiram que '
                    '«se sentisse falta» da sua bondade (_desideraretur_); os bósnios «enganados pelo contágio» '
                    '(_deceptos contagiis_); os Papas que procuraram «arrancar» o erro (_evellere_, não _evehere_).',
    'communium-rerum': 'O reconhecimento de texto das imagens tem dezenas de erros de letra, resolvidos na página '
                       'impressa. Do próprio impresso foram corrigidos catorze erros evidentes, todos já emendados '
                       'na versão digital do site da Santa Sé; dois mudam o sentido: no § 16, a doutrina «sólida» '
                       '(_solida_), onde o impresso tem _solita_; e no § 31, a época inclinada a este mau «costume» '
                       '(_morem_), onde o impresso tem _amorem_. As outras emendas dessa versão, que acrescentam '
                       'palavras, não foram adotadas. As notas, que no impresso recomeçam a cada página, vão '
                       'numeradas em sequência.',
    'editae-saepe': ('A transcrição do site vem de um reconhecimento de texto das _Acta_ e tem uns trinta erros, '
                     'corrigidos pelo fac-símile; perdeu também uma linha inteira da citação de Paulo V (§ 4), aqui '
                     'reposta. Algumas correções mudam o sentido: no § 9, a sociedade «precipitando-se» (_ruens_) para '
                     'o pior, onde o site tem _mens_; no § 15, o restaurador «não fingido» (_fictus_), onde tem '
                     '_rictus_; no § 19, a peste antiga «açulava» (_concitabat_) os partidos, onde tem _constabat_; no '
                     '§ 29, os verdadeiros restauradores «alimentam» (_alunt_) a fé e a santidade, onde tem _aiunt_; e no '
                     '§ 37, quem usa bem das coisas «há de ordená-las» (_conferet_) ao bem das almas, onde tem _conteret_. '
                     'Nas _Acta_ só se corrigiu _Consilio_ por _Concilio_ (§ 12). As notas, que nas _Acta_ recomeçam a '
                     'cada página e no site estão deslocadas a partir da 46, seguem o impresso, numeradas em sequência; '
                     'os parágrafos e os itálicos também são os das _Acta_.'),
    'doctoris-angelici': ('O texto das _Acta_ não tem erro que mude o sentido; a versão digital do site, sim (uns vinte '
                          'erros de leitura, como _affirmant_ por _affirmarit_ e _induceret_ por _indiceret_), e foi '
                          'corrigida pelo fac-símile. Nas notas, que nas _Acta_ recomeçam a cada página e aqui vão '
                          'numeradas em sequência, só se acrescentou um ponto que faltava («a. I»).'),
    'teses-tomistas-1914': 'Duas correções de pontuação: na tese XI, o ponto depois de «non potest» virou vírgula (a frase '
                           'seguinte, em minúscula e sem verbo, completa «distinção numérica»), e na tese XIX faltava o '
                           'ponto final. Nenhuma muda o sentido.',
    'in-praeclara-summorum': ('O texto do site foi conferido com as _Acta_ no fac-símile do Internet Archive (o PDF do '
                              'site da Santa Sé é só o texto da leitura automática, recomposto). Os erros de '
                              'digitalização do site, uns sessenta, foram corrigidos pelas _Acta_, e também a saudação, '
                              'que o site dirige aos «Veneráveis Irmãos» e as _Acta_ aos «Diletos filhos». Alguns mudam '
                              'o sentido: no § 3, «dirigir-Nos» (_alloqui_) a todos vós, onde o site tem _alioqui_; no '
                              '§ 4, Dante «no exílio» (_exul_), onde tem _exui_; e no § 11, «amai e estimai» (_carum '
                              'habete_) este Poeta, onde tem _earum habete_. O documento não cita versos da _Comédia_: '
                              'as palavras de Dante vêm das suas obras em latim ou, a do _Convívio_, já em latim.'),
    'rerum-orientalium': ('Os erros de digitalização do site (uns cinquenta) foram corrigidos pelo fac-símile das '
                          '_Acta_; dois mudam o sentido: «desde o começo do Nosso Pontificado» (_ab inito_, onde o site '
                          'tinha _ab finito_) e a carta de 1922 (_MCMXXII_, que o site tinha ilegível). Um erro do '
                          'próprio impresso foi corrigido: na citação de Lc 14,17, _ut venirent_ («que viessem») no '
                          'lugar de _ut venireni_.'),
    'exeunte-iam-anno': 'A transcrição do site foi corrigida pelo fac-símile em uns quarenta erros de leitura, vários de '
                        'sentido: _luenda_ (o site tem _tuenda_: as injustiças «hão de ser expiadas», não «defendidas», '
                        '§ 14), _profecerunt_ (_proiecerunt_), _facere_ (_iacere_), _iudicantis_ (_iudicandis_), '
                        '_fluentibus_ (_fruentibus_), _conspiciantur_, _familiarique_, _apparatos_, _distinctus_, '
                        '_domitis_, _illustrantis_. Cinco erros do próprio impresso foram emendados: _munere_ por '
                        '_munera_ (§ 1), _mirabilis_ por _mirabiliis_ (§ 1), _turpitudini_ por _turpidini_ (§ 6), '
                        '_cupiditatibus_ por _cupititatibus_ (§ 11) e _Christus_, _Christi_ por _Cristus_, _Cristi_ '
                        '(§ 11); e, no § 14, um ponto que faltava antes da citação de Crisóstomo. As referências, que o '
                        'site põe entre parênteses no texto, voltaram a ser notas, como nas _Acta_, numeradas em '
                        'sequência.',
    'pastoralis-officii': ('A transcrição do site foi corrigida pelo fac-símile em uns dez erros de leitura, alguns de '
                           'sentido: _rudioris aevi_ (o site tem _maioris_), _humaniore cultu_ (_humaniora_), _perscriptis_ '
                           '(_perscriptio_), _interimat_ (_intefimat_), _proiiciat_ (_proficiat_), _Tridentinas sanctiones_ '
                           '(_Tridentinis_). Um erro do próprio impresso foi emendado: _defendendae_ por _deferendae_ '
                           '(§ 2: «defender a própria vida»).'),
    'magnae-dei-matris': 'A transcrição do site foi corrigida pelo fac-símile em oito erros de leitura: _improbitati_ (o '
                         'site tem _improbitas_), _acris_ (_aeris_), _praestantis meriti_ (_praestantia_), _distinetur_ '
                         '(_destinetur_), _liberiore_ (_uberiore_), _Servator_ (_Servatur_), _reducendos_ (_reducendus_) '
                         'e, no § 11, _communicarit, Deum vocandi patrem_, onde o site tem _communicant_ e acrescenta '
                         '_et habendi_. A pontuação seguiu as _Acta_ em poucos lugares. As referências, que o site põe '
                         'entre parênteses no texto, voltaram a ser notas, como nas _Acta_, numeradas em sequência.',
    'laetitiae-sanctae': 'A transcrição do site foi corrigida pelo fac-símile em uns trinta erros de leitura, vários de '
                         'sentido: _si tam rite colatur_ (o site tem _tamen_), _bonorum_ (_honorum_, três vezes), '
                         '_succumbant_ (_succurabant_), _Hinc illud_ (_Hic_), _non ut altera alteri_ (falta _altera_), '
                         '_semper cum Domino_ (_cura_), _multis_ (_inultis_); a pontuação das _Acta_ voltou onde muda a '
                         'leitura (_patriae terrestris reique publicae_, § 12). Os parágrafos que o site parte voltaram '
                         'a ser um só, e as referências, que ele põe entre parênteses no texto, voltaram a ser notas, '
                         'como nas _Acta_, numeradas em sequência; na nota de Hb 13,14, «XIII» por «XII».',
    'iucunda-semper': 'A transcrição do site foi corrigida pelo fac-símile em uns vinte erros de leitura, alguns de '
                      'sentido: _partimque ingravescere_ (o site tem _parumque_), _Accedit_ (_Recedit_), _commoriens_ '
                      '(_commonens_), _contemplamur_ (_contemplantur_), _indoctorum_ (_inductorum_), _infimos_ '
                      '(_intimos_), _polliceamur_ (_polliceantur_), _totum nos habere_ (_totam_); a palavra _formulam_, '
                      'que o site deslocou de um parágrafo para outro, voltou ao lugar. As referências, que o site põe '
                      'entre parênteses no texto, voltaram a ser notas, como nas _Acta_, numeradas em sequência.',
    'adiutricem': 'Foram emendados '
                  'quatro erros do próprio impresso: _debita omni virtutis constantia_ (o impresso tem _omnia_, § 5), '
                  '_divinae Matris_ (_divinis_, § 13), _maternitatis_ (_moternitatis_, § 27) e _beneficentissimi_ '
                  '(_benificentissimi_, § 32); no § 28, um ponto que deixava solta a frase _Sodalium eiusdem Ordinis '
                  'contendente sollertia_ virou vírgula; nas notas, _Ἀκάθιστος_ por _Ἀκάτιστος_ e 1Cor I, 13 por '
                  '«Cor. I, 13». As notas, que as _Acta_ numeram por página, vão numeradas em sequência.',
    'depuis-le-jour': 'O PDF das _Acta_ no site da Santa Sé é só o texto da leitura automática, recomposto; o fac-símile '
                      'é o do Internet Archive. A grafia moderna do site ficou; as '
                      'palavras, a ordem dos parágrafos e as notas voltaram a ser as das _Acta_: o site inverte dois '
                      'parágrafos (§ 25 e 26), omite ou muda palavras em uns vinte lugares (no § 23 o _Catechismus ad '
                      'parochos_, no § 25 «pelos mestres e estudado», no § 38 «com cuidado» e «os hábitos») e põe só '
                      'as referências bíblicas, entre parênteses, no lugar das 37 notas. Uns vinte erros de impressão '
                      'evidentes das _Acta_ foram corrigidos, quase sempre como no site (por exemplo «Concile du Trente» '
                      'e «N\'écoutiez pas»); em duas notas, a correção é nossa: _dediscitur_ por _didiscitur_ (nota 6) '
                      'e Jó 13, 7 por 13, 77 (nota 17).',
    'iucunda-sane': ('A transcrição do site vem do reconhecimento de texto das _Acta_ e repete os erros dele; os '
                     'evidentes (uns trinta) foram corrigidos pelo fac-símile. As referências, que o site põe entre '
                     'parênteses no corpo do texto, voltaram a ser notas, como nas _Acta_, numeradas em sequência. '
                     'Algumas correções mudam o sentido: no § 4, a Idade Média «respirava» o espírito de Gregório '
                     '(_ducebat_, onde o site tem _elucebat_); no § 10, o reino terrestre «sirva» ao celeste '
                     '(_famuletur_, como em Gregório, onde o site tem _formuletur_); no § 11, «até com a morte» '
                     '(_moriendo_, onde o site tem _monendo_); no § 17, «conclusões» falsas (_concludenda_, onde o site '
                     'tem _concedenda_); no § 21, o operário de condição «mais humilde» (_infimae_, onde o site tem '
                     '_intimae_); e no § 29, «cobiçar» o alheio (_cupienda_, onde o site tem _capienda_). Dois erros do '
                     'próprio impresso foram emendados: _Pontificis_ (o impresso tem _Prontificis_, § 10) e, no § 32, '
                     'Gregório despertou este ardor «enquanto viveu» (_dum vixit_; o impresso e o site têm _dum dixit_).'),
    'il-fermo-proposito': ('O texto do site é de outra composição, descuidada: além de modernizar a grafia, que ficou a '
                           'dele, perde e troca palavras, põe entre aspas o que as _Acta_ dão em itálico e traduz para o '
                           'italiano duas citações latinas; seguimos as _Acta_ nas palavras, na pontuação, nos itálicos '
                           'e nas notas, que voltaram ao pé do texto, numeradas em sequência. Correções que mudam o '
                           'sentido: no § 4, a Igreja «difundiu» a civilização (_la diffuse_; o site, _la diffusione_); '
                           'no § 6, a Igreja terá «tribulação» no mundo (_pressura_; o site, _premura_); no § 22, as '
                           'obras se subordinam «à autoridade da Igreja e, portanto, também à autoridade dos Bispos» (o '
                           'site salta a primeira parte). A versão latina que as _Acta_ imprimem junto, feita pela '
                           'redação, não faz parte da carta e ficou de fora.'),
    'gravissimo-officii': ('A transcrição do site foi conferida com o fac-símile, e os seus poucos erros de leitura foram '
                           'corrigidos; quatro mudam o sentido: no § 4 e no § 10, _malorum_ («males»), onde o site tem '
                           '_maiorum_ («antepassados»); no § 11, _contendent_ («hão de lutar»), onde tem _contendens_; e no '
                           '§ 12, _civitati_ («ao Estado»), onde tem _ei vitati_.'),
    'haerent-animo': ('A transcrição do site vem de uma leitura por máquina que erra muito, sobretudo nas citações em '
                      'itálico; parte e junta os parágrafos e põe as referências no meio do texto. Aqui as palavras, a '
                      'pontuação, os parágrafos, os itálicos e as notas são os das _Acta_, e as notas, que lá recomeçam '
                      'a cada página, vão numeradas em sequência. Duas leituras do site mudariam o sentido: «arrancar» '
                      '(_evellere_) as ervas enganadoras, onde o site tem _evehere_; e as legiões de santos insignes '
                      '«pelo número e pelos méritos» (_meritisque_), onde o site tem _mentisque_. Do impresso só se '
                      'corrigiu um erro de grafia (_comtemptibilia_).'),
    'principi-apostolorum-petro': ('Os erros de '
                                   'digitalização do site, uns quarenta no texto e quinze nas notas, foram corrigidos '
                                   'pelas _Acta_; alguns mudam o sentido, como _inducit_ por _induca_, _vocavi_ por '
                                   '_votavi_ e _ratione_ por _catione_, e o site deixava cair o «I» de _Innocentius I_. '
                                   'O site junta num só os §§ 13 e 14, que as _Acta_ separam. Foram emendados dois '
                                   'erros do próprio impresso: _Patriarcha Syrorum_ (_Patriarca_) e, no § 17, as aspas '
                                   'de fecho sem abertura depois de _definiit_. As notas, que as _Acta_ numeram por '
                                   'página, vão numeradas em sequência.'),
    'sacra-propediem': 'A leitura foi conferida palavra a palavra na imagem das páginas; o impresso não tem '
                       'erros a corrigir. As notas, que nas _Acta_ recomeçam em cada '
                       'página, seguem aqui em sequência.',
    'fausto-appetente-die': ('A leitura automática da imagem foi conferida palavra por palavra. O impresso não tem '
                             'erro que precise de emenda; só se tirou o espaço antes da pontuação, que era uso '
                             'tipográfico da época.'),
    'rerum-omnium-perturbationem': ('Os erros de digitalização do site (uns vinte) foram corrigidos pelas _Acta_. Em alguns a '
                                    'palavra muda o sentido: no § 3, «ninguém pense» (_putet_), onde o site tem _patet_; no '
                                    '§ 9, «manso e humilde de coração», onde o site omite _humilis_; no § 15, «assentado» '
                                    '(_posito_), onde tem _polito_; no § 22, «o primeiro» (_primus_), onde tem _primis_; no '
                                    '§ 33, «caridade» (_caritate_), onde tem _cantate_.'),
    'ecclesiam-dei': ('Os erros de digitalização do site foram corrigidos pelo fac-símile das _Acta_; dois mudam o '
                      'sentido: o ano da carta (o site tinha 1918, _MDCCCCXVIII_, por 1923) e o título de uma das obras '
                      'de Josafá, «sobre o primado de São Pedro» (_de primatu s. Petri_, onde o site tinha _de primatus '
                      'Petri_). O site perdeu também uma chamada de nota (a de At 10,34), e as notas seguintes vão na '
                      'numeração das _Acta_. Um erro do próprio impresso foi corrigido: a nota de _nihil discrevit inter '
                      'nos et illos_ remete a At 15,9 (o impresso tem _XIV, 9_).'),
    'rite-expiatis': ('Os erros de digitalização do site (uns setenta) foram corrigidos pelas _Acta_, que também deram '
                      'dois pontos de interrogação que faltavam, umas aspas que o site não fechava e alguns números das '
                      'notas (3, 6, 12, 18 e 31). Um _consuitum_ do próprio impresso foi emendado para _consultum_; os '
                      'acentos que o impresso põe em alguns ablativos (_naturâ_, _gratiâ_) saíram. As notas, que as '
                      '_Acta_ numeram por página, vão numeradas em sequência.'),
    'mens-nostra': ('Os erros de digitalização do site (uns quarenta) foram corrigidos pelo fac-símile das _Acta_; '
                    'três mudam o sentido: _praecellentis pietatis inceptis_ («empreendimentos de uma piedade tão '
                    'excelente», § 8; o site perdeu _pietatis_), _ardenti studio ac favore_ («com ardente zelo e '
                    'favor», § 12; o site tinha _lavore_) e a saudação, que nas _Acta_ é só «Veneráveis Irmãos» (o '
                    'site acrescenta «e amados filhos»). Os títulos à margem seguem as _Acta_, com os números I a IV '
                    'e as letras das subdivisões; o site perdeu quase todos, deu «II» à primeira parte e omitiu o '
                    'título «Na Idade Média». Erros do próprio impresso foram corrigidos: _flagrantissimis studiis_ '
                    '(o impresso tem _flagrantissimus_, § 16), a página da _Summorum Pontificum_ nas _Acta_ (421, '
                    'onde a nota 35 repete o ano, 1922), o capítulo da _Imitação de Cristo_ (I, 20, 6, onde o impresso '
                    'tem «c. 206») e Jo XIV, 27 (o impresso tem XVI). As notas, que as _Acta_ numeram por página, vão '
                    'numeradas em sequência.'),
    'nova-impendet': ('Os erros de digitalização do site (uns sessenta) foram corrigidos pelo fac-símile das _Acta_, que '
                      'também deu o cabeçalho, na ordem do impresso, e duas pequenas emendas: «in festo» no fecho, onde o '
                      'site tem _in festa_, e uma vírgula no lugar de ponto e vírgula na bênção. Nenhum erro do próprio '
                      'impresso.'),
    'ingravescentibus-malis': 'Os poucos erros de digitalização do site (_unite_, _cantate_, _tordi_, _truce '
                              'signatorum_ e outros) foram corrigidos pelas _Acta_, e a nota 1, que o site dava '
                              'como a referência da própria encíclica, voltou a remeter à _Divini Redemptoris_. '
                              'Do próprio impresso só uma forma foi emendada, no § 7: _proterunt_ («calcam aos '
                              'pés»), onde as _Acta_ têm _poterunt_, que não dá sentido. As notas, que nas _Acta_ '
                              'recomeçam a cada página, vão numeradas em sequência.',
    'dum-acerbissimas': 'O texto das _Acta_ foi conferido palavra a palavra com o OCR do volume e página por página '
                         'com a imagem; os erros de impressão evidentes (uns poucos, nos títulos alemães) foram '
                         'corrigidos, e nenhum muda o sentido.',
    'inter-sodalicia': 'O texto foi conferido, página por página, com a imagem do fascículo; não há erro de impressão '
                        'que mude o sentido.',
    'cum-quorumdam': 'Dois erros evidentes ficaram corrigidos: «laicos» → «sacros» (ordens sacras e presbiterado), como '
                     'registra o próprio editor de Turim ao citar Cherubini e Mattheus, e «specialis» → «speciali». '
                     'Ficaram de fora o sumário e as notas marginais do editor.',
    'cum-sicut-accepimus': 'O impresso não traz erro evidente. A carta só se conhece pelos dois trechos que Raynaldus transcreve; '
                           'ficou de fora a frase dele que os liga, e a oração principal que o impresso corta não se pôde completar.',
    'licet-ea-quae': 'Uma correção, no fecho: o _Bullarium_ imprime «anno ... septuagesimo octavo» (1478) junto de '
                      '«anno VIII» do pontificado, o que não combina, e o juízo de Alcalá que a bula confirma é de '
                      '24 de maio de 1479; lemos «septuagesimo nono» (1479). A palavra «marchiones», que depois de '
                      '«archidiaconos» não tem sentido claro, ficou como impressa.',
    'formula-de-auxiliis': 'Nenhuma correção; o corte do Denzinger fica marcado por «…».',
    'pastorale-officium': 'O impresso não traz erro evidente. Hernáez abrevia o texto («etc.», «ac praeterea»); a '
                           'tradução liga as duas partes sem acrescentar nada.',
    'regimini-universalis': 'Uma lição foi corrigida na inscrição: _Numburgensis_ por _Nuremburgensis_, como o próprio aparato de Friedberg indica.',
    'cum-ad-aures': 'Só erros de digitalização foram corrigidos, pelas imagens (por exemplo, _in crumena_ por _inerumena_), '
                     'e a aspa que fecha a citação de Trento foi posta depois de «communicarent», onde o impresso a '
                     'abre por engano; nenhuma correção muda o sentido. Onde Pelella e Denzinger divergem, ficou '
                     'Pelella; uma diferença: Denzinger tem «dias certos» (_certos dies_), e Pelella, «dias de cada mês '
                     'ou semana».',
    'inter-multiplices-1690': 'Dois erros de impressão foram corrigidos: _Juri_ por _Juris_ (§ 1) e o número «§.2» '
                               'do último parágrafo, que é o quinto.',
    'detestabilem': 'O texto foi lido nas imagens do volume de 1758 e comparado com a reimpressão de 1762; não há '
                     'divergência de sentido entre elas, e nenhum erro de impressão pediu correção.',
    'deessemus-nobis': 'Só erros de digitalização foram corrigidos, pelas imagens (por exemplo, _confirmandi_ por '
                        '_continuandi_), e foram postas as aspas de citação que Roskovány omite e Migne traz, em três '
                        'lugares; nenhuma correção muda o sentido. Os dois impressos dão «Alexandre II» onde o papa de '
                        'Tomás Becket (as Constituições de Clarendon, 1164) foi Alexandre III, pois Alexandre II reinou de 1061 a 1073; '
                        'o engano pode ser do próprio texto pontifício, e ficou como impresso. A sé do «Episcopus Heinensis» '
                        '(«Heina»), lição dos dois impressos, não foi identificada e fica como está.',
    'etsi-fraternitatis': 'Um erro de impressão foi corrigido: _AEpiscopos_ por _Archiepiscopos_ (§ 5, como em '
                           'Gasparri).',
    'singulari-nobis': 'O texto foi lido na imagem das páginas e comparado com o OCR do volume e do _Bullarium_ de '
                       '1753. Um erro evidente do impresso foi corrigido: _predicare_ por _praedicare_ no começo, na '
                       'citação do Pontifical; ele não muda o sentido.',
    'acerbissimum-vobiscum': 'O texto foi lido na imagem das dez páginas e comparado com o OCR do volume e com o de '
                             'outro exemplar. Um erro evidente do impresso foi corrigido: o nome do Arcebispo de Bogotá, '
                             '_Monsquera_ por _Mosquera_; ele não muda o sentido.',
    'mirabilis-illa-constantia': 'Conferido palavra por palavra na imagem das páginas. Dois erros evidentes do impresso foram corrigidos '
        '(«habe» por «haben» e um «und» repetido, na declaração; «Archiepiscopos» por «Archiepiscopo», no '
        'endereço da carta); os títulos das duas partes são do editor do _Archiv_, que também pôs, na carta, uma '
        'remissão a si mesmo, deixada de fora. A data da carta é a do impresso, 2 de março (_die II. Martii_); o '
        'Denzinger e os livros que o seguem dão 4 de março.',
    'ab-aegyptiis': 'Uma letra foi emendada, e muda o sentido: no fim, onde o impresso tem _contempti terminis a '
                     'patribus institutis_ («desprezados os termos instituídos pelos Padres»), lemos _contenti_ '
                     '(«contentes com os termos»), como o resto da carta pede e como imprime Bulaeus (_Historia '
                     'Universitatis Parisiensis_, III, p. 130: «Sed contenti terminis a Patribus institutis»). Onde o Chartularium e Raynaldus '
                     'divergem, ficou o Chartularium, que dá o registro; a diferença que pesa está em _non '
                     'theodocti, sed theologi_ («não teodidatas, mas teólogos»), onde Raynaldus e Bulaeus têm _seu_ '
                     '(«isto é, teólogos»).',
    'transiturus': 'Onde o _Bullarium_ e Friedberg divergem, o texto segue o _Bullarium_, com cinco lições de '
                    'Friedberg no lugar das dele: _memoriale sacratissimum_ (que o _Bullarium_ não tem), _animam_ '
                    '(o _Bullarium_ imprime _escam_, «comida», e a emenda muda o sentido), _legitur_ (no lugar de '
                    '_loquitur_), _homini_ (no lugar de _homo_) e _de_ omnipotentis Dei misericordia (no lugar de '
                    '_in_); uma letra do impresso está emendada (_ipsius_ por _ipius_).',
    'sub-catholicae-professione': 'Dois erros do impresso foram corrigidos. No § 7, _trasgrediantur_ passou a '
                                   '_transgrediantur_ (letra caída). No § 18, onde o _Bullarium_ imprime «se em '
                                   'vida foram perdoados» (_si in vita fuerunt relaxata_), que contradiz a frase, '
                                   'leu-se _non fuerint_, como em Raynaldus: «se em vida não foram perdoados».',
    'gloriosam-ecclesiam': 'Nove lições do impresso foram corrigidas pelo registro (Eubel) e pelas notas do próprio '
                            'editor de Turim; as de sentido: no § 9, _Cena_ por _Ceva_ (Henrique de Ceva); no § 12, '
                            '_percolendum_ («que as nações devem venerar»), no lugar de _percellendum_; no § 14, _deliciis_ '
                            'no lugar de _divitiis_, repetido; e no § 23, _invictae_ no lugar de _munere_ («com a firmeza '
                            'de uma virtude invicta»). Onde Turim tem uma frase que o registro não tem (§ 15, sobre o navio '
                            'da Igreja), ficou a de Turim. A cláusula final vem inteira em Turim, e o registro a abrevia.',
    'licet-iuxta-doctrinam': 'Três lições do impresso foram corrigidas, sem mudar o sentido do documento: no n. 31, '
                              'acrescentou-se _Si autem dicatur quod_ a uma frase que ficou sem a oração principal da '
                              'objeção, _Audiant_ no lugar de _Audeant_ («ouçam») e _meruerunt_ no lugar de _merurerunt_.',
    'antiquorum-habet': 'O _Bullarium_ de Turim dá a bula com o proêmio («Bonifácio, bispo, servo dos servos de '
                         'Deus, para perpétua memória»), que o _Corpus_ não tem; e difere dele em dois pontos que '
                         'tocam o sentido: lê _fide relatio_ (o _Corpus_, _fida relatio_) e omite _continuis_ em '
                         '_diebus continuis seu interpolatis_. Nenhuma das duas lições foi adotada: ficou o texto '
                         'de Friedberg.',
    'ex-gravi-ad-nos': 'Friedberg imprime o texto da edição romana do _Corpus_ e, em um lugar, uma lição sua '
                        '(_ad solvendas eas_, onde os manuscritos dão _ad solvendum … easdem_); ficou como no '
                        'impresso, sem mudança de sentido.',
    'inter-multiplices-1515': 'Nenhum erro de impressão pediu correção; a grafia é a da edição (com _j_, _ae_ e _et_ no lugar de «&»), '
                              'e a lição _ne praefati montes_ do segundo parágrafo, igual em Mansi e em Cocquelines, ficou como está.',
    'in-eam-pro-nostro': 'Dois erros de impressão foram corrigidos: o segundo parágrafo, que Cocquelines numera «§ 3» por '
                         'engano, é o «§ 2»; e _sine alio nomine_ por _sive alio nomine_ (§ 2), como no _Bullarium_ de Turim.',
    'gaudemus-in-domino': 'Duas correções no texto de Friedberg: a rubrica «Idem Tiberiadensi Episcopis» está no plural '
                           'por erro de impressão (lemos «Episcopo»), e o «Nec ulli» que abre a oração com «quod» '
                           'está com maiúscula (lemos «nec ulli»); nenhuma muda o sentido. O trecho «Ceterum etc.» '
                           'é abreviação das próprias _Decretais_ e ficou como está.',
    'debitum-officii': 'No texto de Migne não houve correção. Onde ele e as _Decretais_ divergem, ficou Migne; uma diferença pesa: '
                       'o judeu deve ser batizado «sem dúvida» (_indubitanter_), onde as _Decretais_ têm «de novo» (_denuo_).',
    'apostolicam-sedem': 'No texto de Friedberg não houve correção. Migne, que segue o texto cortado das _Decretais_, não '
                          'tem quatro expressões que Friedberg restitui pelas coleções antigas; uma pesa: «pela autoridade '
                          'dos santos Padres Agostinho e Ambrósio». O endereço leva «Inocêncio II», como os manuscritos, '
                          'e não «III», como as _Decretais_ impressas.',
    'sicut-universitatis-conditor': 'Na _Sicut universitatis conditor_, duas lições de Migne (t. 214) foram trocadas pelas da mesma passagem '
        'na coletânea de decretais de Inocêncio III (t. 216, col. 1186): «deficit», onde o t. 214 imprime «proficit» '
        '(a lua, que se afasta do sol, perde esplendor), e «sui primatus», onde imprime «sive primatus»; e, por erro evidente de impressão, «a majoribus» onde Migne imprime «et majoribus». Na _Novit '
        'ille_, a edição de Friedberg dá o texto do _Liber Extra_ com as partes que ele cortou restituídas do '
        'Registro; vai o texto inteiro. Em dois lugares as duas testemunhas divergem e ficou Friedberg: «iuri '
        'communi» (o Registro tem «iuri eorum») e «clarissimum» (o Registro, «charissimum»).',
    'quanto-te-magis': 'Uma correção no texto de Friedberg: «coniungibus», por engano de impressão, lido «coniugibus». '
                        'Onde Friedberg e Migne divergem, ficou Friedberg (o texto das _Decretais_), e as diferenças '
                        'estão nas notas; a mais importante é «um predecessor Nosso» (Friedberg) ou «alguns dos Nossos '
                        'predecessores» (o Registro).',
    'cum-venisset': 'Duas correções ao impresso de Migne, ambas pelas _Decretais_, onde o impresso não faz sentido: '
                     '«quam columba» por «quia columba» e «efficit et figuram» por «efficit et figurat»; mais uma, no fim, '
                     '«poterit edoceri», lido «edocere» (o cardeal é quem ensina). Onde o Registro e as _Decretais_ divergem e ambos fazem '
                     'sentido, ficou o Registro (por exemplo, «mistério da unção», não «ministério»), e as diferenças '
                     'estão nas notas.',
    'regi-regum': 'Dois erros evidentes das duas edições foram corrigidos: _nobis_ por _vobis_ («deu a vós um reino '
                   'terreno», como pede o grego) e _persana_ por _profana_ («por profana traição»); e um só de Mansi, '
                   '_narraverrant_ por _narraverant_. A data do impresso (indicção décima) não combina com o resto da carta, que fala dos '
                   'legados recebidos em julho da mesma indicção, e Baronio duvidava da autenticidade; ficou o impresso. '
                   'As notas dos editores, as variantes das margens e as remissões bíblicas ficaram de fora.',
    'sicut-aqua': 'No texto de Hartmann não houve correção. Onde Hartmann e Migne divergem, ficou Hartmann, que segue os '
                   'manuscritos; nenhuma diferença muda o sentido. Uma variante dos manuscritos é de peso: em «conheceu '
                   'na natureza da humanidade» (_in natura quidem humanitatis_), alguns códices têm _divinitatis_, '
                   'que o contexto exclui.',
    'dilectionis-vestrae': 'No texto de Hartmann não houve correção. Onde Hartmann e Migne divergem, ficou Hartmann, que '
                            'segue o manuscrito. Uma passagem é corrompida no próprio manuscrito: a leitura «nem se exige glorioso» '
                            '(_nec exigitur gloriosus_), sem sentido, que em Cipriano, de quem é citada, e nas edições antigas se lê '
                            '«nem [é] uma saída gloriosa» (_nec exitus gloriosus_); a tradução segue Cipriano.',
    'si-tamen-licet': 'No texto de Werminghoff não houve correção; ficam as grafias dos manuscritos («fidaei», '
                       '«saedis», «scribtura»). As citações dos Padres (Atanásio, Gregório Nazianzeno, Agostinho, '
                       'Gregório Magno), que Werminghoff imprime em corpo menor, vão como texto corrido.',
    'institutio-universalis': 'Uma correção: «uiusmodi» (p. 305) lido «huiusmodi»; fica a lacuna que Jaffé assinala em «a '
                               'sancta nostra catholica et apostolica…» (a tradução diz «Sé»). Mantidas as grafias '
                               'carolíngias do códice e as passagens que Jaffé completa da ep. 78. Os trechos citados dos '
                               'Padres, que Jaffé imprime em itálico, vão em itálico.',
    'per-filium-nostrum': 'Há uma correção: «aut velimus» (assim em Mansi) ficou «ut velimus» («para que queiramos»), '
                           'como o sentido exige. Onde Mansi registra lições de outros manuscritos à margem, ficou a do '
                           'texto, sem mudança de doutrina; a frase que o códice Palatino acrescenta antes da citação de Tiago '
                           'ficou de fora.',
    'olim-quidem': 'Há três correções: «poterat» (Mansi) ficou «poterant», concordando com «ea»; «et fit, quod absit» '
                    'ficou «et sit», como em Migne; e, na citação de Gregório de Nissa, «quam in sancta trinitate '
                    'creduntur» ficou «qui», conjectura de Hardouin que Mansi registra à margem. O restante é o texto de '
                    'Mansi, que Migne repete.',
    'inter-ea-quae': 'Um erro evidente do impresso foi corrigido: «poprium» por _proprium_ (duas vezes, p. 962). '
                      'Onde o aparato de Thiel dá variantes, ficou a lição que ele imprime; duas pesam: «de Patre et '
                      'Filio» («do Pai e do Filho»), no parágrafo 3, e «matris vulvam natus aperiens» («abrindo, ao '
                      'nascer, o seio da mãe»), no parágrafo 4, onde muitos manuscritos têm «non aperiens».',
    'sicut-rationi': 'Não houve correção no texto de Thiel. Onde o aparato dele dá variantes, ficou a lição que ele '
                      'imprime; uma pesa: «de regionibus eorum» («das regiões deles»), onde outros manuscritos têm '
                      '«de religione eorum» («da religião deles»), no fim do parágrafo 3.',
    'exordium-pontificatus': 'No texto de Thiel não houve correção. Onde Thiel segue uns manuscritos e não outros, a '
                              'tradução o acompanha; duas diferenças pesam: no § 7, «por vossa instância» (_per '
                              'instantiam vestram_), onde outros manuscritos têm «a vossa excelência» (_praestantia '
                              'vestra_), e no § 4, «arrancada» (_extortam_), onde outros manuscritos têm _exortam_. No § 8 ficou «longe esteja isto da Igreja» '
                              '(_procul sit_; as edições antigas traziam _procul fit_, erro das vulgatas segundo Thiel).',
    'quantum-presbyterorum': 'No texto de Thiel não houve correção. Onde Thiel e Migne divergem, ficou Thiel, que '
                              'segue os manuscritos; uma diferença pesa: no § 3, os relegados são absolvidos «por '
                              'causas de conduta nefanda» (_in causis nefariae conversationis_), onde Migne tem «numa '
                              'causa de nefanda conjuração» (_in causa nefariae conjurationis_).',
    'manet-beatum': 'No texto de Coustant não houve correção. Onde Coustant e Mansi divergem, ficou Coustant, que emenda '
                     'pelos manuscritos; duas diferenças pesam: no § 5, «a ordem das coisas parece distinguida» '
                     '(_distinctus_), onde Mansi tem «destruída» (_destructus_), e a frase sobre o sínodo '
                     '(_cujus dilecto consultum…_), que o próprio Coustant julga corrompida.',
    'cuperemus-quidem': 'No texto de Migne não houve correção. Onde Migne e Mansi divergem, ficou Migne; a diferença que mais '
                         'pesa está no § 3: Migne lê «a penitência pelo passado» (_praeteriti_), onde Mansi e a coleção '
                         'Hispana têm «a penitência esperada» (_speratam_).',
    'epistula-tractoria': 'No texto de Coustant e Migne não houve correção. A leitura de Celestino I difere em duas '
                           'palavras (no fragmento II, «a graça dele» no lugar de «a graça de Deus»; no III, «conhecimento» '
                           'no singular); ficou o texto de base.',
    'confidimus-quidem': 'Na _Confidimus quidem_, a _Patrologia_ imprime «formatam esse contrarium»; ficou «contrariam», '
                         'como em Mansi, no códice Vallicelliano e na emenda de Valésio que a própria _Patrologia_ regista '
                         'em nota. Em «praescribunt» (a _Patrologia_) Mansi tem «perscribunt»; ficou a _Patrologia_. '
                         'Mansi acrescenta «unius virtutis» em «unius Deitatis, unius figurae»; ficou a _Patrologia_. '
                         'Da _Ea gratia_ ficam só o texto e a divisão em dois parágrafos; ficaram de fora as notas '
                         'do editor e as suas conjeturas entre parênteses («f. nisus»).',
    'ut-nobis-gratulationem': 'Uma palavra foi corrigida no texto latino: no cap. 2, o impresso tem «meritos» onde o '
                              'sentido, e a sinopse da própria edição, pedem «maritos» («maridos de viúvas»). Sem '
                              'mudança de doutrina.',
    'quanta-fraternitati': 'Uma palavra foi corrigida no texto latino: no cap. 11, última frase, o impresso tem '
                           '«sum» onde a gramática pede «sumus» («somos discípulos»). Sem mudança de sentido.',
    'sollicitudinis-quidem': 'Dois erros de impressão da _Patrologia Latina_ foram corrigidos, sem mudança de '
                              'sentido: «ab necessarium» por «ac necessarium» (§ 3) e «respondit» por «respondi» '
                              '(§ 6). Entre as lições dos códices que os Ballerini registram, ficaram as do '
                              'texto deles; a que mais pesa está no § 5 («se a pedirem por sinais de pleno '
                              'juízo»), onde as edições anteriores a Quesnel dizem «se se mostrar que a buscam».',
    'regressus-ad-nos': 'Não houve correção no texto de base. Onde os códices divergem, ficou a lição dos '
                        'Ballerini; por exemplo, no cap. 4, «de uma situação desculpável» (_de re excusabili_), '
                        'e não «inescusavelmente» (_inexcusabiliter_), que é a lição da vulgata antiga.',
    'magna-indignatione': 'Dois erros de impressão da _Patrologia Latina_ foram corrigidos, sem mudança de sentido: '
                           '«mauente» por «manente» (§ 1) e «erubeseere» por «erubescere» (§ 2). Entre as lições dos '
                           'códices que os Ballerini registram, ficaram as do texto deles; a cláusula «De pœnitentia '
                           'scilicet quæ a fidelibus postulatur» (§ 2), que Quesnel cortara, foi mantida.',
    'si-instituta': 'No texto de Coustant não houve correção. As variantes que ele anota, de manuscritos e de edições '
                     'antigas, não foram adotadas; a que mais pesa está no § 6: _secundi_ («sacerdotes de segundo grau»), '
                     'que falta nas edições correntes, está no manuscrito de Corbie e fica.',
    'inter-ceteras': 'No texto de Coustant não houve correção. As variantes que ele anota, de manuscritos e de edições '
                      'antigas, não foram adotadas; as que mais pesam estão no § 2 (_honoris arcana_, que alguns manuscritos '
                      'leem _oneris_) e no § 3 (_Advertens tandem_, que outras edições leem _Adverte tandem_).',
    'directa-ad-decessorem': 'No texto de Migne não houve correção. Onde Migne e Mansi divergem, ficou Migne; as diferenças '
                              'que mais pesam estão no § 5 («velação» no impresso, «violação» nas edições dos concílios) e '
                              'no § 19 («bígamo» em Migne, «digamo» em Mansi). O «Appendix» do códice de Corbie, que Migne '
                              'imprime depois da data, não é da carta e ficou de fora.',
    'optarem-semper': 'No texto de Migne não houve correção. Onde Migne e Mansi divergem, ficou Migne; a diferença que mais '
                       'pesa está no § 3: Migne lê «os eleitos» (_electi_), onde Mansi e manuscritos antigos têm «os '
                       'seduzidos» (_illecti_) e o próprio editor propõe «os descobertos» (_detecti_).',
    'licet-per-nostros': 'Dois erros de impressão da _Patrologia Latina_ foram corrigidos, sem mudança de sentido: '
                         '«judico» por «judicio» (§ 3) e «iu» por «in» (§ 2). Entre as lições dos códices que os '
                         'Ballerini registram, ficaram as do texto deles; por exemplo, no § 3 não há «pelo Espírito '
                         'Santo» depois de «só ele» (_solus_), que os manuscritos da coleção de Calcedônia e a '
                         'versão grega trazem.',
    'caritatis-studium': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e traz uns vinte e cinco '
                          'erros; foram corrigidos pela imagem das páginas das _Acta_ (fac-símile do volume 31). Três '
                          'mudam o sentido: «dirigir-Nos também a vós» (_alloqui_, onde o site tem _alioqui_), «inclinando '
                          'os espíritos ao bem» (_inclinatis_, não _inclinans_) e o futuro «interpretará» (_interpretabitur_, '
                          'não _interpretantur_). As referências, que o site põe entre parênteses no corpo do texto, '
                          'voltaram a ser notas, como nas _Acta_, numeradas em sequência; as reticências das citações, que '
                          'o site perdeu, foram devolvidas.',
    'quam-laudabiliter': 'Sete erros de impressão da _Patrologia Latina_ foram corrigidos, sem mudança de sentido: '
                         '«pertubationem» (proêmio), «uuiversitatis» e «manifesta» por «manifestat» (§ 9), «cansis» '
                         '(§ 10), «ipsos» por «ipso» e «sustinebant» por «sustinebunt» (§ 12) e «clementis» (§ 14); '
                         'e a referência «Ps. xxxv, 4» foi posta como «cxxxv» (§ 5). Entre as lições dos códices que os '
                         'Ballerini registram, ficaram as do texto deles; por exemplo, no fim do § 12, «porque era '
                         'indigno assumir o homem inteiro, se era indigno libertá-lo», em vez de «porque, assim como foi '
                         'digno assumir… assim era digno libertar…», que dois códices do Vaticano trazem.',
    'promisisse-me': 'Seis erros de impressão da _Patrologia Latina_ foram corrigidos: «non» por «nos» em «nos concordare '
                     'cognoscat» (cap. 10; a versão grega confirma), «renonciliati», «neeessarius», «Iu forma», «similtudinem» e «homa». '
                     'Entre as lições dos códices que os Ballerini registram, ficaram as do texto deles; por exemplo, no '
                     'cap. 6 não há a frase «Nec divina enim humanis præjudicant…» que as edições antigas acrescentam, e no cap. 9 o '
                     'parêntese «ut hæretici volunt» fica depois de «magno», como nos códices.',
    'constitutum-vigilii': 'Sete erros evidentes do impresso foram corrigidos: _infesta_ por _inserta_ (a página '
                           'inserida), _coastituta_ por _constituta_, _neque minus_ por _neque minui_ (as decisões de '
                           'Calcedônia «não se podem diminuir»), _ad initio_ por _ab initio_ (capítulo 58), '
                           '_XIIII_ por _XIII_ no título do capítulo 13, _forti tunicam_ por _sorti tunicam_ (capítulo '
                           '23; o s longo) e _circa Deum_ por _citra Deum_ no capítulo 38 (Hb 2,9, «à parte de '
                           'Deus»), como Mansi anota à margem e a resposta de Vigílio, que cita «sem Deus», exige. '
                           'No capítulo 9, ficou _meriti unitate_, como Mansi imprime, embora ele anote _merito_ na '
                           'Colação IV de Constantinopla II. As notas e as variantes de Mansi ficaram de fora.',
    'moyses-vir-dei': 'Uma emenda: em «et una poenas in praefato Ferrariensi concilio declaratas» lê-se «ultra» (_et '
                       'ultra poenas_, «e além das penas»), porque _una_ não se constrói; é a leitura do texto moderno. '
                       'As citações bíblicas e patrísticas que a edição moderna põe entre parênteses não estão em '
                       'Labbe e ficaram de fora, como o resumo do editor, as notas à margem e as _Notae_ de Horácio '
                       'Justiniano.',
    'etsi-pastoralis': 'Três erros de impressão foram corrigidos: _Communicati_ por _Communitates_ («comunidades», § II, 14), '
        'o número VII repetido no § IX (o segundo é VIII) e _horendum_ por _horrendum_ (§ VI, 1). Só o primeiro afeta o sentido.',
    'in-terra-pax': 'Foram corrigidas vinte e uma faltas evidentes do impresso de Migne, a maior parte conferidas com '
                     'Mansi: _ad beatum Iob_, _Constantinopolitana_, _Chalcedonensis_, _confirmavere_, _successoribus_, _nostro_, _Christi_, _Ecclesiae_, '
                     '_feliciter_, _Galatis_, _omnis mundus_, _tantis_, _decertante_, _utinam_, _turbidam_, '
                     '_paternarum_, _quia_, _nequitis_, _crudelissimae_ (cap. XXXVIII); no cap. X ficou o verbo _uti_, que Migne omite e Mansi tem, e '
                     'o cap. XXV, impresso «XXX», é o XXV. As variantes entre colchetes, as notas do editor e as '
                     'remissões bíblicas entre parênteses ficaram de fora.',
    'de-duabus-naturis': 'No texto de Thiel não houve correção; as divergências da transcrição foram decididas na imagem da '
        'página. Onde Thiel imprime uma emenda sua (por exemplo _quam_ no § 7, _ad ipsam hominem_ no § 24) ou um erro '
        'evidente (_Si diligeritis_ no § 25, lido _diligeretis_), seguimos o texto dele ou o corrigimos, como dito nas notas.',
    'omnium-bonorum-spes': 'Duas leituras foram corrigidas: _confoedatum_ («manchada», de névoas de falsidade) onde a camada de texto '
                            'de Migne tem _conoedatum_, como em Mansi e nas imagens; e _vita atque scientia_ («de vida e de ciência») onde Migne e Mansi imprimem _via_, '
                            'emenda apoiada no grego (βίῳ) e na frase seguinte. Nas subscrições, a fórmula que o impresso '
                            'abrevia («simil. subs.», «etc.») foi posta por inteiro, e duas faltas evidentes foram supridas: _in_, '
                            'em Barbato de Benevento, e _hanc_, em Agnelo de Miseno. As variantes entre colchetes, as notas e as '
                            'remissões bíblicas que o impresso põe entre parênteses ficaram de fora.',
    'quod-iam-diu': 'O texto do site confere com as _Acta_ palavra por palavra; não houve correção. Só se retirou o '
                     'asterisco do título, que remete à citação das _Acta_.',
    'quod-auctoritate': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; '
                         'os poucos evidentes foram corrigidos pela imagem das páginas. Em dois a palavra muda o sentido: '
                         'no § 1, os homens «imprimem» (_affingere_) nas coisas públicas a imagem das suas opiniões, onde '
                         'o site tem _attingere_; e no § 5, «toda a esperança» (_spes_) de salvação, onde o site tem '
                         '_opes_. O próprio impresso tem _opertere_, corrigido para _oportere_ (§ 4).',
    'acerba-animi': 'A transcrição do site vem de um reconhecimento de texto ruim e traz uns quarenta erros de letra, '
                     'corrigidos pela imagem das _Acta_. Em dois a palavra muda o sentido: _inito_ («desde o início do '
                     'Pontificado», onde o site tem _irrito_) e _inita_ (§ 23, «examinado e pesado», onde o site tem '
                     '_finita_). A chamada da nota 1, que o site perdeu, voltou ao lugar das _Acta_.',
    'nobilissima-gallorum-gens': 'O impresso é limpo; só três pontos pedem emenda, e nenhum muda o sentido: '
                                  '_instituenda_ (o impresso tem _istituenda_), _utpote_ e _dubitaverunt_, nas letras '
                                  'gastas. Foi mantido _nullo numquam tempore_ na citação de Gregório IX, com o «numquam» '
                                  'repetido do impresso.',
    'in-hac-tanta': 'A transcrição do site vem de um reconhecimento de texto ruim e traz uns sessenta erros, quase todos '
                     'palavras partidas no fim da linha, corrigidos pela imagem das _Acta_. A saudação do site omite o '
                     '«dileto Filho Nosso» (o Cardeal). Em quatro a palavra muda o sentido: _solebam_ («eu costumava», '
                     'onde o site tem _solebant_), _foverit_, _malorum_ («fonte dos males», onde o site tem _maiorum_) e '
                     '_benevolentius_ (onde o site tem _benevolentia_). Duas chamadas de nota do fim, numeradas 23 e 24, '
                     'passaram a 22 e 23.',
    'iniquis-afflictisque': 'A transcrição do site vem de um reconhecimento de texto ruim e traz uns sessenta erros de '
                              'letra, corrigidos pela imagem das _Acta_. Em dois a palavra muda: o site perdeu o «ii» de '
                              '_quam inlustres ii viri_ e traz _facilitate_ onde o impresso tem _facultate_ («a faculdade '
                              'de resistir»). A chamada da nota 4 voltou ao lugar das _Acta_ (depois de «porque são '
                              'dignos»), e a referência da nota 2, que o impresso dá como Ez 13,3, é Ez 13,5.',
    'firmissimam-constantiam': 'O impresso é limpo, e a transcrição do site só traz uns vinte erros de letra, corrigidos '
                                 'pela imagem das _Acta_. Dois mudam o sentido. No § 28 (n. 5) o impresso tem _plurium_, '
                                 'palavra que não faz sentido ali; lemos _plurimum_ («devem contribuir muitíssimo para a '
                                 'prosperidade da nação»). No § 30, na citação de Santo Agostinho (_Carta_ 138), o impresso '
                                 'traz _immo vero dubitent confiteri_; falta o _non_ do texto de Agostinho («antes não hesitem em confessar»), '
                                 'e acrescentamo-lo. As duas emendas ficam ditas aqui.',
    'etsi-nos': 'O reconhecimento de texto do volume foi conferido com a imagem de cada página. Duas faltas do próprio '
                 'impresso foram corrigidas: _incolumitati_ (no § 1 as ASS têm _incoluminati_) e _coniunctionis_ '
                 '(_coniunctioni_). O sumário que a revista põe antes da carta, que é da redação, ficou de fora.',
    'quinquagesimo-ante-anno': 'A transcrição do site é limpa; só uns dez pontos pedem emenda, todos pela imagem das _Acta_, e '
                                'nenhum muda o sentido da frase (_communione_, _Illuxit_, _alienam_, _unde_, _condicio_, '
                                '_sanctissima_, _efflagitantibus_, _fulsit_, _exhibeant_). O site omite os fiéis entre os '
                                'destinatários, que o cabeçalho das _Acta_ traz, e junta ou parte parágrafos em cinco lugares; '
                                'seguiu-se o impresso.',
    'paternae-providaeque': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns '
                  'erros dele; os evidentes (oito) foram corrigidos pela imagem das páginas das _Acta_. As '
                  'referências, que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como nas '
                  '_Acta_. Uma correção muda o sentido: no § 8, «suspeita de ambição» (_ambitionis_), onde o site '
                  'tem _amotionis_.',
    'pergrata-nobis': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros '
                       'dele; os evidentes (uns dez) foram corrigidos pela imagem da página impressa das _Acta_. O site '
                       'também omite a saudação do cabeçalho, que as _Acta_ trazem. Nenhuma correção muda a doutrina; '
                       'duas mudam a leitura: no § 10, _disiuncte_ («não separados»), onde o site tem _disiuncta_, e no '
                       '§ 12, _restituentur_ (os seminários «serão restabelecidos»), onde o site tem _instituentur_.',
    'pastoralis-vigilantiae': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns '
                               'erros dele; os evidentes (meia dúzia) foram corrigidos pela imagem da página impressa. '
                               'Uma correção muda a leitura: no § 5, _praestabilius_ («nada é mais excelente»), onde o '
                               'site tem _praestabiles_, que não tem sentido na frase.',
    'iamdudum': 'A transcrição do site traz uns quinze erros de digitalização evidentes, corrigidos pelo fac-símile '
                'das _Acta_. Mudam o sentido: «opprimendam» (a Igreja a «oprimir», onde o site tem _exprimendam_), '
                '«exterminari» (e não _exterminan_), «tenebamur» (Nós «alimentávamos» a esperança, e não _tenebantur_), '
                '«conservator» (e não _conservatur_), «insumi» (empregar a terça parte em obras civis, onde o site tem '
                '_nisum i_), «conflictatur» e «malorum» (_connectatur_ e _maiorum_ no site).',
    'paterno-iam-diu': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros '
                        'dele; os evidentes (uma dezena, quase todos de uma letra) foram corrigidos pela imagem das páginas, sem '
                        'nenhuma que mude o sentido.',
    'spectata-fides': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros '
                       'dele; os evidentes (uma dezena) foram corrigidos pela imagem das páginas. Duas correções '
                       'mudam o sentido: no § 2, _fingenda_ («formar»), onde o site tem _ungenda_, e no § 4, '
                       '_conformarit_ (subjuntivo), onde o site tem _conformant_. Uma palavra repetida no próprio '
                       'impresso (_per per eas_, § 4) ficou numa só.',
    'saepe-nos': 'Quatro erros do site, corrigidos pela imagem das _Acta_: no § 2, _inconsideratae iactantur_ (as opiniões '
                  '«irrefletidas são lançadas») onde o site tem _inconsiderata eiactantur_, e três palavras erradas ou '
                  'partidas nos §§ 4 e 5.',
    'christi-nomen': 'Cinco erros do site, corrigidos pela imagem das _Acta_; um muda o sentido: no § 4, _exposcimus_ '
                      '(«o ponto em que reclamamos os vossos serviços») onde o site tem _exposuimus_ («expusemos»).',
    'licet-multa': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros dele; '
                    'os evidentes (meia dúzia, de palavra e de pontuação) foram corrigidos pela imagem da página das '
                    '_Acta_. Nenhuma muda o sentido. O documento não tem notas.',
    'quam-aerumnosa': 'O site tem três erros de digitalização, corrigidos pela imagem das páginas das _Acta_: uma '
                       'palavra partida («potentior um»), um «XIII» sem lugar, que entrou no meio de uma frase '
                       '(«italis parentibus XIII natos») e, repetido também nas _Acta_, o erro de impressão '
                       '_detrimenmentis_, lido _detrimentis_ («prejuízos»). Nenhuma muda o sentido.',
    'annus-iam-plenus': 'O título «Annum iam plenus» do site é erro: as _Acta_ têm só a primeira frase, «Annus iam plenus '
                         'est», e o índice do volume dá «Annus iam plenus». O site tem ainda um «finito» onde as _Acta_ '
                         'imprimem «inito» («certamine»), um «consegui» por _consequi_, um «pexferendam» por _perferendam_ '
                         'e um sinal solto no lugar de um ponto de interrogação (_communis est?_); o texto segue as _Acta_ '
                         'em cada caso. O «inito» muda o sentido (a competição de generosidade «iniciada», não «terminada»).',
    'inimica-vis': 'O site traz o texto das _Acta_, com dois erros, corrigidos na imagem do fac-símile: _avila_ por '
                    '_avita_ (§ 9) e, no impresso e no site, _nominibus_ por _hominibus_ em «parta nominibus per Iesum '
                    'Christum salus» (§ 3), erro evidente de tipografia. Os circunflexos dos ablativos (_operâ_, '
                    '_providentiâ_) foram normalizados.',
    'vi-e-ben-noto': 'O site traz o italiano com «Vi è ben noto» e outras pequenas diferenças do impresso; vale a '
                         'leitura das _Acta_, conferida na imagem: «Vi è noto» (sem «ben»), «abbiamo» (o site tem '
                         '«abbiano»), «nelle grandi distrette, Pastori e Fedeli» (sem «che»), «la bella prova», '
                         '«esclusa», «esposti», «maggiore bisogno», «al Clero, e popolo», e o fecho «Dal Vaticano li '
                         '20 Sett. 1887». O sinal « — » entre períodos e as maiúsculas também são os do impresso.',
    'catholicae-ecclesiae': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; '
                             'conferida na imagem das páginas (257 a 260), foram corrigidos cerca de vinte erros evidentes de '
                             'letra e de pontuação. Uma correção muda o sentido: «a caridade que Cristo nos ensinou» (_nos '
                             'docuit_), onde o site tem _hos docuit_. A saudação «Venerabilis Frater», que o site põe no '
                             'começo, não está no impresso e ficou de fora.',
    'ad-extremas-orientis': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros '
                             'dele; os evidentes (uma dúzia) foram corrigidos na imagem das páginas das _Acta_. As '
                             'correções que mudam o sentido: no § 7, «para a propagação» do nome católico (_propagationi_), '
                             'onde o site tem _propagatione_, e os que se iniciam nas coisas sagradas (_initiare_), onde '
                             'tem _mitiare_; no § 8, os «Prefeitos das Missões da Índia» (_Indicarum_), onde o site tem '
                             '_iudicarunt_; e no § 10, os «europeus» (_Europaeos_), sujeito de «prestar ajuda», onde o '
                             'site tem _Europaeus_.',
    'tribus-circiter': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros '
                        'dele; os evidentes (uma meia dúzia) foram corrigidos na imagem das páginas das _Acta_. As '
                        'duas primeiras referências, que o site põe entre parênteses no corpo do texto, voltaram a ser '
                        'notas, e a terceira, que ele omite, foi restituída. Duas correções mudam o sentido: no § 4, '
                        'os sacerdotes incitaram o povo a expulsar os pastores (_concitarint_, _propellerent_), onde o '
                        'site tem _concitarmi_ e _propellerei_; e no § 6, o Papa «exortou» (_adhortati sumus_) os '
                        'sacerdotes, onde o site tem _adhortari_.',
    'in-ipso': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; os '
                'evidentes (uns trinta, quase todos letras soltas ou trocadas) foram corrigidos pela imagem das '
                'páginas do volume. Uma correção muda o sentido: no § 9, a condição «humilde» dos operários '
                '(_infimae_), onde o site tem _intimae_ («íntima»).',
    'singulari-quadam-1912': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros dele; os '
                              'evidentes (meia dúzia: palavras partidas, uma letra trocada, um acento e uma vírgula fora do '
                              'lugar) foram corrigidos pelo fac-símile. A referência que o site dá no fim (_AAS_ III, 1911) está '
                              'errada: o texto é de _AAS_ 4 (1912), n. 20. A única referência do texto, que nas _Acta_ é nota de '
                              'rodapé, ficou como nota. Nenhuma correção muda o sentido.',
    'inter-graves': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; os '
                     'evidentes (cerca de quarenta, quase todos letras soltas ou trocadas) foram corrigidos pela imagem '
                     'das páginas do volume. As referências, que o site põe entre parênteses no corpo do texto, voltaram '
                     'a ser notas, como nas _Acta_, numeradas em sequência. Uma correção muda o sentido: no § 4, o site '
                     'tem _sperabunt_ e _destinant_, onde as _Acta_ têm _spectabunt_ («os vossos esforços visarão») e '
                     '_destinarit_ («destinasse»).',
    'paterna-caritas': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; os '
                        'evidentes (uma dezena) foram corrigidos pela gramática e pela imagem das páginas. As '
                        'referências, que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como nas '
                        '_Acta_, numeradas em sequência. Uma correção muda o sentido: no § 5, _Deprecator_ («seja '
                        'invocado como intercessor o ilustre mártir Gregório»), onde o site tem _Deprecatur_.',
    'affari-vos': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; os '
                   'evidentes (uma dúzia) foram corrigidos pela gramática e pela imagem das páginas. Duas correções '
                   'mudam o sentido: no § 11, _parcant_ («poupem as pessoas»), onde o site tem _pareant_ («obedeçam às '
                   'pessoas»), e no § 1, _allaturi_ («para levar»), onde o site tem _allatum_.',
    'maximam-gravissimamque': 'A transcrição do site vem do reconhecimento de texto das _Acta_ e traz uma dezena de erros '
                               'evidentes de letra (_Eomani_, _hpnestamque_, _diseidio_, _yetabat_, _pehderent_…), corrigidos '
                               'pela imagem das páginas. Três correções tocam o sentido: _coniunctius_ (o site tem '
                               '_coniunctos_: o ministério sagrado é o que há de mais unido ao bem público), _Pio X_ '
                               '(o site tem _Pius X_, mas a frase diz o que se prestou ao Predecessor) e a chamada da '
                               'primeira nota, que no impresso está em «gregem Dei» e não em «sacerdotes Dei». O site junta '
                               'em um só dois pares de parágrafos que as _Acta_ separam, e o cabeçalho tem o '
                               'tratamento («Diletos Filhos Nossos e Veneráveis Irmãos») na ordem das _Acta_. As referências, '
                               'que o site põe depois do texto, voltaram a ser notas junto dos parágrafos, numeradas em '
                               'sequência. ',
    'sancta-dei-civitas': 'A transcrição do site vem do reconhecimento de texto das _Acta_ e traz alguns erros '
                           'evidentes, corrigidos pela imagem das páginas: uma dezena de palavras (_banc_, _eum_ por '
                           '_cum_, _Gallus_, _buie_, _deferriti_, _proficerenti_, etc.), das quais três mudam o sentido '
                           'se lidas ao pé da letra (_cum omni fiducia_, _illustratis_, _deterriti_). As referências, que '
                           'o site põe entre parênteses no corpo do texto, voltaram a ser notas, como nas _Acta_, '
                           'numeradas em sequência. O _Monitum_ que as _Acta_ imprimem depois da encíclica (aviso do '
                           'editor sobre os seminários de missões) não faz parte dela e ficou de fora. ',
    'insignes-deo': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros dele; '
                     'os evidentes (uma vintena, de letra e de pontuação) foram corrigidos pela imagem das páginas das '
                     '_Acta_. As referências, que o site põe entre parênteses no corpo do texto, voltaram a ser notas, '
                     'como nas _Acta_, numeradas em sequência. Quatro correções tocam o sentido da frase: no § 4, '
                     '_domi forisque_ («em casa e fora dela»), onde o site tem _domi iurisque_; no § 10, _insigni et '
                     'amplo_ («membro insigne e amplo»), onde o site tem _insigni fit amplo_; no § 15, _contuentibus_ '
                     '(«para quem considera»), onde o site tem _conventibus_; e, na citação do § 13, _Pontifices_ '
                     '(«os Pontífices romanos hajam ornado»), onde as _Acta_ têm _Pontificis_ com o verbo no plural.',
    'constanti-hungarorum': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros '
                            'dele; os evidentes (uns vinte) foram corrigidos pela imagem das _Acta_ e pela edição da '
                            'Desclée (_Allocutiones, epistolae, constitutiones_, vol. V). As referências, que o site '
                            'põe entre parênteses no corpo do texto, voltaram a ser notas, como nas _Acta_ (e duas '
                            'delas, trocadas ou truncadas no site, foram refeitas). Nenhuma correção muda o sentido; '
                            'onde as _Acta_ e a Desclée divergem (§ 4, _religioni_ ou _religionis_), vale o impresso das '
                            '_Acta_ (_religionis_); a data do fecho (as _Acta_ têm «11» por «2») ficou 2 de setembro.',
    'iampridem-nobis': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_; as páginas impressas '
                        '(_Acta_, vol. 18, p. 387-394) foram conferidas na imagem. Os erros evidentes (meia dúzia) foram '
                        'corrigidos; as duas referências, que o site põe entre parênteses no corpo do texto, voltaram a '
                        'ser notas, como nas _Acta_. Duas correções mudam o sentido: no § 3, os discípulos «iludidos '
                        'pela fraude» (_deceptos_), onde o site tem _deceptus_; e no § 10, os Bispos formam «os '
                        'soldados» (_fingendae_, «para formar»), onde o site tem _ungendae_ («para ungir»). No § 8, '
                        'o impresso tem _haereditetem_, erro evidente, corrigido para _haereditatem_.',
    'quod-anniversarius': 'Dois erros evidentes do impresso foram corrigidos pela imagem das _Acta_: uma letra borrada '
                           '(_laetitiae_) e uma trocada (_Pontificatus_). Nenhum muda o sentido. O cabeçalho e os '
                           'itálicos são os das _Acta_; o destinatário («aos patriarcas, primazes, arcebispos e bispos») '
                           'só consta do inglês do site e não entra.',
    'magni-nobis': 'Um erro evidente do impresso foi corrigido pela imagem e pelas _Acta_ de Leão XIII: _et variis_ '
                    'por _ex variis_ (os frutos «dos vários ramos»); duas pequenas correções de letras e de espaços. '
                    'Nenhuma muda o sentido. O cabeçalho é o das _Acta Sanctae Sedis_, sem destinatários nem saudação.',
    'une-fois-encore': 'O texto do site, de uma edição posterior, foi conferido com as _Acta_ no fac-símile do '
                        'Internet Archive (o PDF do site da Santa Sé é só o texto da leitura automática, recomposto). '
                        'A grafia moderna do site ficou (_Église_, _État_); as palavras voltaram a ser as das _Acta_, '
                        'que o site muda ou omite em poucos lugares, e o travessão dos incisos, que o site tira, foi '
                        'restituído. Três erros evidentes do impresso foram corrigidos: _colomnier_ por _calomnier_, '
                        '_le Evêques_ por _les Évêques_ e _entre le mains_ por _entre les mains_. Os parágrafos são os '
                        'das _Acta_, que o site divide em três lugares.',
    'custodi-di-quella-fede': 'Dois erros do impresso foram emendados: _ministeri_ por _ministri_ (§ 4, «o número dos '
                               'sacri ministri») e _die Pietro_ por _di Pietro_ (§ 19). Uma frase do § 9 que o site traz '
                               'estragada («il sommo dell’orgoglio, della cupidigia spoglia, la sensualità corrompe») '
                               'ficou como no volume: «il sommo dell’orgoglio, della cupidigia, della sensualità. Ora '
                               'l’orgoglio opprime, la cupidigia spoglia, la sensualità corrompe».',
    'quum-diuturnum': 'O impresso das _Acta Sanctae Sedis_ não traz erro a corrigir; as duas edições coincidem em todo o texto.',
    'in-amplissimo': 'Uma correção, que não muda o sentido: _prohibet_ (as _Acta Sanctae Sedis_) → _prohibent_ '
                      '(as _Acta Leonis XIII_), porque o sujeito, os governantes do Estado, está no plural.',
    'reputantibus': 'A transcrição, feita da imagem, foi conferida por script com o reconhecimento de texto do volume, '
                     'que erra em algumas palavras; não há erro evidente do impresso que mude o sentido.',
    'urbanitatis-veteris': 'A transcrição, feita da imagem, foi conferida por script com o reconhecimento de texto do '
                            'volume, que erra em algumas palavras; não há erro evidente do impresso que mude o sentido.',
    'quod-multum': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros dele; '
                    'os evidentes (nove) foram corrigidos pela imagem das páginas, entre eles _civicos_ (§ 5, o site '
                    'tem «ei vicos»), _prohibendos_ (§ 4), _influere_ (§ 4, o site tem _innuere_) e _incensos_ (§ 12). '
                    'Nenhuma correção muda o sentido da frase.',
    'caritatis-providentiaeque': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os '
                                  'erros dele; os evidentes (uns cinquenta, de palavra e de pontuação) foram corrigidos '
                                  'pela imagem das páginas. O site divide em dois o parágrafo que as _Acta_ dão inteiro '
                                  '(«At Ecclesia vero…»); seguimos as _Acta_. As referências, que o site põe entre '
                                  'parênteses no corpo do texto, voltaram a ser notas, como nas _Acta_, numeradas em '
                                  'sequência; duas estavam erradas no site ou no impresso e foram corrigidas (nota 4: '
                                  '1Tm II, 1-2, e não «Tim. III, 1-2»; nota 5: Ef IV, 12). Nenhuma correção muda o '
                                  'sentido.',
    'dilectissima-nobis': 'A transcrição do site traz uns quinze erros de letra, corrigidos pela imagem das _Acta_. Em dois '
                           'a palavra muda: o site traz _retineret_ onde o impresso tem _retinere_ («só pode reter os bens '
                           'necessários»), e _ediotorum_ onde o impresso tem _edictorum_. O impresso repete uma sílaba '
                           '(_circumscri-scriptum_), corrigida. Em quatro pontos o site junta parágrafos que o '
                           'impresso separa; vale o impresso. A data, no impresso, é «anno MDCCCCXXXIII».',
    'officio-sanctissimo': 'A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; '
                            'os evidentes (palavras partidas, letras trocadas, pontuação) foram corrigidos pela imagem '
                            'das _Acta_. As referências, que o site põe entre parênteses no corpo do texto, voltaram a ser '
                            'notas, como nas _Acta_, numeradas em sequência. Três correções mudam o sentido: «responderitis» '
                            '(o site tem _respondentis_), «sana et eos» (o site, _sanaret eos_) e «miscetur» (o site, '
                            '_nascetur_); e cinco erros do próprio impresso foram emendados: «praelia» (impresso '
                            '_praetia_), «doctus» (_ductus_), «vobis» (_nobis_), «fide» (_fid_) e «liberis» (_libris_).',
    'fin-dal-principio': 'O texto do site é de outra composição: moderniza a grafia, que ficou a dele, tira as notas do '
                          'pé da página e as mete entre parênteses no texto (algumas sem o título da obra), troca '
                          'palavras e põe entre aspas o que as _Acta_ dão em itálico; seguimos as _Acta_ nas palavras, '
                          'na pontuação, nos itálicos e nas notas, que voltaram ao pé do texto, numeradas em sequência. '
                          'Correções que mudam o sentido: no § 16, o sacerdote está «posto à frente dos irmãos» '
                          '(_essendo egli posto a capo_; o site tem _esposto_); no § 17, «aos vossos propósitos e '
                          'deliberações» (_deliberazioni vostre_; o site tem _nostre_) não faltará o amparo da '
                          'autoridade do Papa.',
    'spesse-volte': 'O site traz o italiano das _Acta_ com poucos erros de digitalização, corrigidos pela imagem das '
                    'páginas: «confìsca», «eh’ esse» (ch’esse) e uma vírgula a mais depois de «libertà». Onde o site '
                    'difere do impresso, vale o impresso: «non ostante» (o site junta «nonostante»), as divisões de '
                    'parágrafo (o site funde «Pensammo però» ao parágrafo anterior e separa «Pensammo, almeno») e a '
                    'grafia com acento grave («nè», «perchè»). Nenhuma correção muda o sentido.',
    'saepe-venerabiles-fratres': 'Nove leituras do site foram corrigidas pelo fac-símile; uma muda o sentido: «condenavam» '
                                  '(_configebant_) no lugar de «confiavam» (_confidebant_). As outras são de tempo ou '
                                  'concordância verbal e de digitação.',
    'beneficia-dei': 'Seis erros de digitação do site foram corrigidos pelo fac-símile («elabitur» no lugar de '
                      '«dabitur», «ac», «initia», «provectionis», «prolongatus», «unanimis»); o endereço «Ad omnes Patriarchas…», que só o site traz, e a rubrica do editor das _Acta_ («De faustissimo eventu…») ficaram de fora.',
    'ubi-nos': 'Conferido palavra por palavra com as _Acta_ e, nas dúvidas, na imagem da página. Os erros evidentes do '
                'site (uns dez) foram corrigidos; um muda a construção: o impresso tem «fé empenhada por juramento» '
                '(_violatae fidei, iuramento obstrictae_), onde o site tem _obstrictam_. Voltaram a ser notas as '
                'referências que o site pôs entre parênteses, e o site perdeu a abertura de duas citações de São '
                'Bernardo.',
    'respicientes': 'Conferido palavra por palavra com as _Acta_ e, nas dúvidas, na imagem da página. Os erros '
                     'evidentes do site (uns vinte e cinco) foram corrigidos. Três mudam o sentido: _assequamur_ '
                     '(«alcancemos»; o site tem _assequantur_), _praesidiariis_ («de guarnição»; o site, '
                     '_praesidialis_) e _proditoriis_ («traiçoeiras»; o site, _proditurus_). Voltaram a ser notas as '
                     'referências que o site pôs entre parênteses, e o site perdeu a abertura de duas citações.',
    'levate': 'Conferido na imagem das páginas das _Acta_. Os erros evidentes do site (sete) foram corrigidos; os que '
               'mudam a letra: _perditorum_, _circumdati_ e _animati_ (o site tem _perditarum_, _circumdari_, '
               '_animari_), _praetergrediantur_ no plural, _Indulgentiam_ e _relaxationes_, e os nomes _Chelmensi_ e '
               '_Wajcicki_ (o site, «Ghelmensi» e «Woicicki»). A data é 17 de outubro, como no impresso.',
    'maximae-quidem': 'Os erros da leitura digital do volume (uns trinta) foram corrigidos pela imagem das páginas e '
                       'por um segundo OCR, e o impresso lê _praetera_ onde o sentido pede _praeterea_.',
    'ubi-urbaniano': 'Os erros da leitura digital do volume (uns quarenta) foram corrigidos pela imagem das páginas e '
                      'por um segundo OCR. Duas correções do impresso: _decernere_ onde está _deceruere_ (o _n_ saiu '
                      'invertido) e os dois pontos que faltam na citação de Sb 6,7.',
    'incredibili': 'Os erros da leitura digital (OCR) foram corrigidos pelas imagens do volume; um erro do próprio '
                    'impresso foi emendado: a citação «aos que governam se fará um juízo duríssimo» é de Sb 6, e o '
                    'impresso, na nota, traz «Sap. 8».',
    'amantissimus': 'Os erros da leitura digital (OCR) foram corrigidos pelas imagens do volume; três erros do '
                     'próprio impresso foram emendados (_Fratrer_, _numquuam_ e um _quanta_ repetido na citação de '
                     'Cirilo), sem mudança de sentido. As notas, que recomeçam a cada página, vão numeradas em '
                     'sequência.',
    'nullis-certe-verbis': 'Os erros da leitura digital do volume (uns trinta) foram corrigidos pelas imagens; são só da máquina, e o '
    'impresso não tem erro evidente. ',
    'omnem-sollicitudinem': 'O impresso tem poucos erros: «incolsultis» foi lido «inconsultis». A nota 2 traz, como o impresso, '
                             'o ano 1735 para _Allatae sunt_, que o próprio texto data de 1755 (Bento XIV só foi eleito em 1740): '
                             'lapso do impresso, mantido. As duas últimas notas da página 632 '
                             'estão trocadas no impresso, e as pusemos nos lugares das chamadas.',
    'vix-dum-a-nobis': 'O único erro evidente do impresso é «commnnicatis», lido «communicatis». As notas, que recomeçam a '
                        'cada página, vão numeradas em sequência. O proêmio data de 24 de novembro a encíclica anterior (_Etsi multa_), '
                        'que as próprias _Acta_ datam de 21 de novembro de 1873; mantivemos o 24 do impresso.',
    'in-magnis-illis': 'O texto foi lido na imagem de cada página; os erros da leitura digital foram corrigidos, e no impresso só '
                        'se acertou _suat_ por _sunt_. Não há outra edição para conferir.',
    'etsi-multa': 'O texto das _Acta_ foi lido na imagem de cada página e comparado com a edição romana de Pio IX. Corrigiram-se '
                   'erros evidentes do impresso (_socialam_, _mandationibus_, _prosecutio_, _ob oculis_, _vexationibns_, _potuisset_, '
                   '_cui eo_ numa citação de Leão Magno), e três emendas ao sentido: _munitis_ no lugar de _muniti_ e, em dois '
                   'lugares, _ut_ (e _improbari_) onde o impresso tem _et_ (e _improbare_).',
    'quartus-supra': 'O site da Santa Sé põe as notas de rodapé entre parênteses, no meio do texto; no impresso são '
                      'notas de rodapé, e voltaram a ser notas. Os erros de digitalização do site (uns quarenta, '
                      'um deles numa nota que repetia a anterior) foram corrigidos pelo impresso. Duas correções '
                      'do próprio impresso: _catholicae_, partido em «catho-cae» no fim de uma linha, e '
                      '_iniustitiae_, impresso _iniustitae_.',
    'quae-in-patriarchatu': 'Os erros evidentes da leitura digital (centenas, de letra) foram corrigidos pela gramática e '
                             'pela imagem; o ano de uma carta do Patriarca (12 de maio) foi emendado de 1872 para 1873. '
                             'Ficaram como impressos alguns lapsos de letra (ver as notas do tradutor), o salto da numeração (do 11 ao 13) e o dia da carta de 1872 (XVI e XIV de novembro).',
    'exortae-in-ista': 'Um só erro do impresso foi corrigido («scse» por «sese»). Ficou como está «Paranensis»: em 1876 só '
                        'pode ser o bispo do Pará (a diocese do Paraná é de 1892).',
    'graves-ac-diuturnae': 'O texto do site foi conferido com a imagem das _Acta_ e traz erros de leitura (uns dez), '
                           'corrigidos. Em três a palavra muda: _reiicere_ («rejeitar»), onde o site tem _reficere_; '
                           '_confringat_ («quebre»), onde o site tem _contingat_; e _Venerabiles Fratres_ na saudação, '
                           'onde o site tem _Admirabiles_. A citação de São Leão, que o site põe entre parênteses, é no '
                           'impresso uma nota ao pé da página. Do próprio impresso só uma forma foi emendada: '
                           '_nostris_ («às Nossas»), onde falta o _s_ no fim de _nostri_.',
    'quod-nunquam': 'Não houve correção: o impresso não tem erro evidente. As notas, que nas _Acta_ recomeçam a cada '
                    'página, vão numeradas em sequência.',
    'gravibus-ecclesiae': 'O texto do site foi conferido com a imagem das _Acta_ e traz seis erros de leitura, corrigidos: '
                          '_adniteretur_ (o site tem _adniferetur_), _solemnitati_, _advenientibus_, _Nec non_, '
                          '_absolutionum_ («de absolvições») e _Hom._ XCI. Em dois lugares a palavra muda: _impendite_ '
                          '(«aplicai»), onde o site tem _intendite_, e _repellentur_ («serão repelidos»), onde o site '
                          'tem _repetuntur_. As duas referências que o site dá entre parênteses (Mc 9,41 e São Máximo de '
                          'Turim) são no impresso notas ao pé da página.',
    'qui-nuper': 'O texto foi transcrito das imagens e comparado com a leitura digital do volume; nenhuma correção '
                  'muda o sentido. As citações de Números (cap. XVI) vão como o impresso as dá.',
    'cum-sancta-mater-ecclesia': 'O texto foi transcrito das imagens e comparado com a leitura digital do volume; '
                                  'nenhuma correção muda o sentido.',
    'amantissimi-redemptoris': 'Três faltas do impresso foram corrigidas: _Enyclicam_ por _Encyclicam_, '
                                        '_Santae_ por _Sanctae_ («Santa Sé») e o ponto que falta depois de _deberent_ '
                                        '(«tivessem de satisfazer à obrigação de ouvir Missa»); nenhuma muda o sentido. '
                                        'O resto foi conferido com dois reconhecimentos de texto independentes.',
    'cum-nuper': 'Não houve erro de impressão a corrigir; o texto foi transcrito das imagens e conferido '
                          'com dois reconhecimentos de texto independentes.',
    'singulari-quidem': 'Duas palavras do impresso estavam evidentemente erradas e foram corrigidas: _verneque_ '
                         '(_veraeque confessionis adversarii_) e _Cletum_ (_Clerum_). As notas, que recomeçam a cada '
                         'página, vão numeradas em sequência.',
    'optime-noscitis-1855': 'Uma emenda muda o sentido: onde o impresso traz _nulla sane et gravissima ecclesiastica '
                             'negotia ... componere potuimus_ («nenhum, e gravíssimos, negócios»), lê-se _multa_ («muitos '
                             'e gravíssimos»). Corrigido também, sem mudança de sentido, _Maiestati Gubernio_ para '
                             '_Maiestatis Gubernio_.',
    'apostolicae-nostrae-caritatis': 'Só erros de leitura do OCR foram corrigidos, todos resolvidos na imagem da página; o ano '
                                      'da encíclica _Ex aliis Nostris_, que o OCR lê 1821, é 1851.',
    'optime-noscitis-1854': 'O texto foi transcrito das imagens do volume, e as falhas da leitura digital (OCR) '
                             'foram acertadas na página; nenhuma correção mudou o sentido. As notas, que recomeçam '
                             'a cada página, vão numeradas em sequência.',
    'neminem-vestrum': 'Os erros evidentes do impresso (_Ecelesia_, _veriatis_, _istitutionum_ e _adverrsus_, numa nota) '
                        'foram corrigidos; o OCR do volume, que perdera linhas inteiras, foi refeito pelas imagens. As notas, '
                        'que recomeçam a cada página, vão numeradas em sequência.',
    'probe-noscitis-venerabiles': 'O texto foi transcrito da imagem das páginas e comparado com o OCR do volume; só '
                                   'os erros do OCR foram corrigidos (uns vinte), nenhum que mude o sentido.',
    'ex-aliis-nostris': 'Os erros de leitura da versão digital foram corrigidos pela gramática e pelas imagens das '
                         'páginas. Uma letra do próprio impresso estava trocada («tu infra» por «ut infra») e foi '
                         'acertada.',
    'quibus-quantisque': 'Um só erro evidente de impressão foi corrigido: _at angustias_ por _ac angustias_ (p. 43). As '
                          'variantes de grafia (_iccirco_ e _idcirco_, _unquam_ e _numquam_) são as das _Acta_.',
    'quas-vestro': 'Um erro evidente do impresso foi corrigido: _constantissimae curae_ onde as _Acta_ têm '
                    '_constantissime curae_ (o genitivo que o sentido pede); não muda o sentido.',
    'augustissimam-beatissimi': 'O texto saiu do OCR do fac-símile e foi conferido página por página na imagem; os erros '
                                 'do OCR foram desfeitos, e o impresso não tem erro evidente. O sumário da redação das '
                                 '_Acta_ não é do documento e ficou de fora.',
    'probe-nostis': 'O texto saiu do OCR do fac-símile e foi conferido página por página na imagem; os erros do OCR '
                     'foram desfeitos. Um erro do próprio impresso foi corrigido, sem mudar o sentido: _sermonem hic '
                     'esset_, onde o latim pede _esse_. O sumário da redação das _Acta_ não é do documento e ficou de fora.',
    'quo-graviora-1833': 'Corrigimos na imagem os erros evidentes do impresso (letras trocadas, pontuação, a grafia '
                          '_Offemburg_/_Offenburg_). Um deles muda um pouco o sentido: «perfici in die» (_Acta_) lido _in dies_, '
                          '«dia após dia»; e «condemnantes» e «Nos non licet» (§ 1), lidos _conclamantes_ e _Nos non latet_ pelo extrato do _Enchiridion_ de Pécs (1847). O trecho «ut praesens ab Ecclesia, ut antiquae poenae canonicae…» parece '
                          'mutilado no impresso e ficou como está.',
    'cum-primum-1832': 'A imagem das _Acta_ dá «propter constantiam» na citação de Romanos 13,5; pela Vulgata, '
                        'lemos «propter conscientiam» («por causa da consciência»), e a correção fica registrada. '
                        'As variantes das citações de Tertuliano ficam como no impresso.',
    'le-armi-valorose': 'O site do Vaticano atualiza o italiano de 1831 em quase todas as frases; seguimos o impresso, '
                         'com a sua grafia, e nenhuma diferença muda o sentido. O impresso não tem erro evidente.',
    'quo-graviora-1825': 'Corrigidos, e registrados nas notas: _Clementis XII._ por _XIII._ (§ 15, a encíclica de 1758), a referência «Rom. cap. 5. v. 14» por «cap. 13, v. 1» (nota 5) e a falta de ponto antes de _Hujus_ (§ 5); as aspas das citações foram regularizadas.',
    'charitate-christi': 'Um erro de impressão foi corrigido (_discuntiantur_ por _discutiantur_, «discutam», no § 16); '
                         'não muda o sentido.',
    'ad-plurimas': 'Não houve erro de impressão a corrigir.',
    'quod-hoc-ineunte': 'Dois erros do impresso foram corrigidos: _severi_ por _severa_ (§ 8) e, na citação de '
                         'Isaías (§ 9), _se_ por _te_, como na Vulgata; o segundo muda o sentido da frase.',
    'il-trionfo': 'O texto segue o impresso de época; o do site da Santa Sé o modernizou em umas doze passagens, listadas nas notas.',
    'diu-satis': 'Corrigimos um erro de impressão (_penderibus_ por _ponderibus_, «pesos»), a citação de 2Pd 3,1 '
                  '(_commotione_ por _commonitione_, «exortação») e o nome do livro que faltava em duas notas '
                  '(_Ezech._, _Isai._); nenhuma muda doutrina.',
    'ad-nostras-manus': 'Um erro de impressão foi corrigido, no título francês da rubrica (_pramier_ por _premier_, '
                         'como no § 1); isso não muda o sentido.',
    'ignotae-nemini': 'Um ponto do impresso foi corrigido: _Oreutzlingensi_ por _Creutzlingensi_ (§ 5), '
                       'a abadia de Kreuzlingen; não muda o sentido.',
    'ubi-lutetiam': 'Três pontos do impresso foram corrigidos: _progroditur_ por _progreditur_, _itaut_ por _ita ut_ '
                     '(duas vezes) e «9 de março» por 19 de março, a data das cartas a que o próprio texto se refere (§ 15); '
                     'só o último muda o sentido.',
    'dum-nos': 'Uma referência bíblica errada no impresso foi corrigida (nota 3: Mt 10,22, onde se lê «vers. 32»); '
                'nenhuma outra correção. O impresso recomeça a numeração das notas em cada página, e aqui elas vão '
                'numeradas em sequência.',
    'in-gravissimis': 'Nenhum erro evidente de impressão foi corrigido. O breve não tem notas de rodapé; o indulto das '
                       'faculdades, que o breve cita como anexo, vem inteiro depois da data.',
    'novae-hae-litterae': 'Foram corrigidos cinco erros do impresso (_sempreppiù_, o título francês do opúsculo do §. 14, '
                           '_arrampare_ por _avvampare_ no §. 29 e o «del» que falta no §. 32) e postas as aspas de fecho '
                           'que faltam em cinco citações; a nota 13 vem truncada no impresso, e ficou assim. A grafia do '
                           'impresso está modernizada, como no _Dall\'alto_. O impresso '
                           'recomeça a numeração das notas em cada coluna, e aqui elas vão numeradas em sequência.',
    'adeo-nota': 'Três erros de impressão foram corrigidos (_velutis_ por _veluti_, _quisque_ por _quique_, '
                  '_aguitum_ por _agnitum_); nenhum muda o sentido.',
    'charitas': 'Seis erros de impressão foram corrigidos (por exemplo, _qudaragesimale_ por _quadragesimale_, '
                 '_costantes_ por _constantes_), e uma palavra sem sentido (_ins_, no § 8) foi emendada para _iis_; '
                 'nenhuma muda a doutrina.',
    'inscrutabile-divinae-sapientiae': 'Um erro evidente de impressão foi corrigido (_admessem_ por _ad messem_); não '
                        'muda o sentido.',
    'salutis-nostrae': 'O texto foi conferido, palavra por palavra, com o reconhecimento de texto do próprio volume. '
                        'Um erro evidente de impressão foi corrigido no § 6 (_veniant_ por _veniam_, «venham»); não '
                        'muda o sentido.',
    'cum-summi-apostolatus': 'O texto foi conferido, palavra por palavra, com o reconhecimento de texto do '
                              'próprio volume; não houve erro de impressão que pedisse correção.',
    'quam-graviter': 'Dois erros de impressão foram corrigidos (_fuget_ por _fugiat_, «escapa», no § 1, e _virisque_ '
                      'por _vivisque_, «em cores vivas», no § 2); e, no § 1, acrescentou-se _quomodo_ («como») a '
                      '«Videtis … in hoc veluti servitio opprimatur Ecclesia», onde o impresso omite a palavra; nenhum '
                      'muda o sentido da tradução.',
    'quanta-auxilii': 'Dois erros de impressão foram corrigidos no § 2 (_positis_ por _possitis_, e _Episcopale '
                       'vestro munere_ por _Episcopali vestro muneri_); nenhum muda o sentido. No § 1 o impresso termina '
                       '«quod ait Salomon» sem a citação, nos três exemplares; ficou assim.',
    'ubi-primum-accepimus': 'Um erro de impressão foi '
                             'corrigido (_Hunc_ por _Huc_, «a isto», no § 2); não muda o sentido.',
    'quanto-in-dolore': 'Dois erros de impressão foram '
                         'corrigidos (_istihc_ por _istinc_, «daí», no § 3, e _Mynisteria_ por _Ministeria_, «ministérios», '
                         'nos § 2 e § 4); nenhum muda o sentido.',
    'in-dominico-agro': 'Três palavras trocadas pela impressão foram corrigidas (_hestem_ por _hostem_, «inimigo»; '
                         '_cusam_ por _curam_, «cuidado»; _inter nos_ por _inter vos_, «entre vós», na citação de '
                         'Marcos), e uma referência bíblica foi completada; nenhuma muda o sentido da encíclica.',
    'inscrutabili-divinae-sapientiae': 'Nenhuma correção foi necessária no texto de base; a grafia da impressão '
                                        '(com «j», «coelestium») foi mantida.',
    'decet-quam-maxime': 'Sete erros do impresso foram corrigidos (por exemplo, «Matth. 18. 8» por 10. 8, no § 1; '
                          '_paritatem_ por _puritatem_, no § 3; e _iis_ por _ii_, no 3º parágrafo); nenhum muda o sentido. '
                          'Uma palavra borrada no § 14 («soutum») ficou _scutum_ (o escudo de ouro), como lê a segunda cópia do volume.',
    'accedamus-cum-fiducia': 'Um erro de impressão foi corrigido (_bedictionem_ por _benedictionem_, na saudação); '
                              'nenhum muda o sentido.',
    'summa-quae': 'Quatro erros de impressão foram corrigidos: _constari_ por _conflari_ e _opinionem ac tenore '
                   'nostro_ por _opinione ac timore nostro_, no § 1; _judicis_ por '
                   '_judicii_, no § 4; _adimpleudam_ por _adimplendam_, no § 4.',
    'appetente-sacro': 'Nenhum erro de impressão que mude o sentido; uma grafia («Jejunij») foi normalizada.',
    'cum-primum-1759': 'Duas palavras truncadas do impresso foram emendadas (_oscurioribus_ por _obscurioribus_, '
                        '«mais ocultas», no § 7, e _adventas_ por _adinventas_, «tiradas de», no § 8); a segunda '
                        'é conjectura.',
    'pastoralis-officii-1759': 'O texto foi conferido, palavra por palavra, com o reconhecimento de texto do próprio '
                                'volume e de outro exemplar da mesma edição; não houve erro de impressão que pedisse '
                                'correção. Os trechos em italiano (o édito régio) foram transcritos como impressos.',
    'a-quo-die': 'Corrigidos seis erros de impressão (_Nos_ por _Vos_ no § 13; _tristia_ por _tristitia_ no § 1, '
                  'como no outro exemplar; _popterea_ por _propterea_ no § 10; _mortui_ por _morti_ no § 11; '
                  '_fratruum_ por _fratrum_ no § 3; _discendendum_ por _discedendum_ no § 15) e três referências '
                  'da Escritura nas notas; nenhum muda a doutrina.',
    'venimus-in-altitudinem': 'O texto foi conferido, palavra por palavra, com o reconhecimento de texto do próprio '
                               'volume e de outro exemplar da mesma edição; não houve erro de impressão que pedisse '
                               'correção. O § 2 termina sem verbo, que só aparece no § 3, e vale para os dois.',
    'quod-provinciale': 'Uma correção de impressão: no § 3, _memoratae Ecclesiae nostrae decreta_ («os decretos da '
                         'dita Nossa Igreja») por _memoratae Epistolae nostrae decreta_, «os decretos da dita Nossa '
                         'Carta», a _Inter omnigenas_; a leitura impressa não tem sentido (nenhuma Igreja foi '
                         'mencionada antes), o § 4 diz _dictae Epistolae nostrae_ e o _Magnum Bullarium Romanum_ (1758) '
                         'traz _Epistolae_.',
    'cum-religiosi-aeque': 'Duas correções de impressão, que não mudam o sentido: _istructionibus_ por '
                            '_instructionibus_ («instruções», § 1) e _Cathechizandis_ por _Catechizandis_ (o título da '
                            'obra de Santo Agostinho, § 4).',
    'a-quo-primum': 'O texto foi conferido com a reimpressão de Prato (1846). Dois erros de impressão foram '
                     'corrigidos (_immitti_ por _immiti_, «cruel», no § 2, e _conturbernio_ por _contubernio_, '
                     '«convívio», no § 3); nenhum muda o sentido.',
    'magno-cum-animi': 'Um erro de impressão, igual nas duas edições, foi corrigido: _anno 1515_ por _anno 1615_ '
                        '(a Carta Encíclica de Paulo V, no § 11); não muda o sentido.',
    'elapso-proxime-anno': 'Nenhuma correção foi necessária: não se achou diferença de sentido entre o texto de Roma '
                            'e o de Prato.',
    'quam-grave': 'O texto foi lido nas imagens da edição de Prato e comparado com o OCR do mesmo fac-símile. '
                   'Seis erros de impressão (um deles, _formiter_ por _formaliter_ no § 19) foram corrigidos (por exemplo, _anni 1753_ por _anni 1573_ no § 13, '
                   'data do terceiro Concílio provincial de Milão); nenhum muda a doutrina.',
    'ex-omnibus-christiani': 'O texto foi conferido, nas imagens, com o _Bullarium_ de Veneza (1758). Uma falha de '
                              'impressão de Prato foi corrigida: _peccatorum_ por _peccatorem_ (§ 9, em «licet peccatorem in '
                              'conspectu Domini reputet»; Veneza: _peccatorem_). Duas diferenças ficaram como no volume de '
                              'base: _aegrotorum_ (Veneza: _aegrotum_), no § 9, e a grafia _Misteriorum_ (Veneza: '
                              '_Mysteriorum_), no § 11; nenhuma é erro evidente.',
    'ex-quo-primum': 'Foram corrigidos dezesseis erros de impressão (por exemplo, MCCCCXXXIX por MCCCCCXXXIX, 1439, '
                      'no § 15, e _vetitum_ por _velitum_ no § 42); nenhum muda o sentido.',
    'allatae-sunt': 'Catorze erros de impressão foram corrigidos (por exemplo, _1239_ por _1139_, no § 23, e a _Suma_, III, q. 80, a. 9, por «q. 70», no § 24; _admitterent_ por _amitterent_, '
                     '«admitissem», no § 6, e _usi fuerant_ por _nisi fuerant_, «de que se serviam», no § 14); '
                     'nenhum muda o sentido do documento.',
    'peregrinantes': 'O texto foi conferido com as imagens do _Bullarium_ de Veneza (1753). Quatro '
                      'falhas de impressão do volume de Prato foram corrigidas: _thesaurus_ por _thesauros_ (§ 1), '
                      '_serie_ por _serio_ (§ 10), _suspiciendum_ por _suscipiendum_ (§ 11) e a falta de _Populi_ em '
                      '«universi Fidelis Populi» (§ 10); só a última acrescenta uma palavra.',
}


# id: o fac-símile verdadeiro das _Acta_ (imagem das páginas), achado na reconferência de 05/12/2026; os PDFs
# «-ocr» do site da Santa Sé são texto recomposto, sem imagem
FACSIMILE = {
    'acerbo-nimis': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1904-1905_37',
    'ad-beatissimi': 'https://archive.org/details/sim_acta-apostolicae-sedis_1914-11-18_6_18',
    'ad-catholici-sacerdotii': 'https://archive.org/details/sim_acta-apostolicae-sedis_1936-01-02_28_1',
    'ad-diem-illum': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1903-1904_36',
    'aeterni-patris': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1879_12',
    'annum-sacrum': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1898-1899_31',
    'apostolicae-curae': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1896-1897_29',
    'arcanum': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1879_12',
    'casti-connubii': 'https://archive.org/details/sim_acta-apostolicae-sedis_1930-12-31_22_13',
    'comissao-biblica-genesis': 'https://archive.org/details/sim_acta-apostolicae-sedis_1909-07-15_1_13',
    'dei-filius': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1869-1870_5',
    'divini-cultus': 'https://archive.org/details/sim_acta-apostolicae-sedis_1929-02-06_21_2',
    'divini-illius-magistri': 'https://archive.org/details/sim_acta-apostolicae-sedis_1930-02-22_22_2',
    'divini-redemptoris': 'https://archive.org/details/sim_acta-apostolicae-sedis_1937-03-31_29_4',
    'divino-afflatu': 'https://archive.org/details/sim_acta-apostolicae-sedis_1911-12-20_3_17',
    'divinum-illud-munus': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1896-1897_29',
    'e-supremi': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1903-1904_36',
    'humani-generis-redemptionem': 'https://archive.org/details/sim_acta-apostolicae-sedis_1917-07-02_9_7',
    'humanum-genus': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1883-1884_16',
    'immortale-dei': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1885-1886_18',
    'in-plurimis': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1887_20',
    'lacrimabili-statu': 'https://archive.org/details/sim_acta-apostolicae-sedis_1912-08-16_4_15',
    'lamentabili': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1907_40',
    'libertas': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1887_20',
    'maximum-illud': 'https://archive.org/details/sim_acta-apostolicae-sedis_1919-12-01_11_13',
    'mirae-caritatis': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1901-1902_34',
    'mirari-vos': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1868_4',
    'miserentissimus-redemptor': 'https://archive.org/details/sim_acta-apostolicae-sedis_1928-06-01_20_6',
    'mit-brennender-sorge': 'https://archive.org/details/sim_acta-apostolicae-sedis_1937-04-10_29_5',
    'mortalium-animos': 'https://archive.org/details/sim_acta-apostolicae-sedis_1928-01-10_20_1',
    'non-abbiamo-bisogno': 'https://archive.org/details/sim_acta-apostolicae-sedis_1931-07-06_23_8',
    'officiorum-ac-munerum': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1896-1897_29',
    'pacem-dei-munus': 'https://archive.org/details/sim_acta-apostolicae-sedis_1920-06-01_12_6',
    'pascendi': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1907_40',
    'pastor-aeternus': 'https://archive.org/details/actasanctaesedis0006vari',
    'providentissima-mater-ecclesia': 'https://archive.org/details/codex_iuris_canonici_1918-benedicti_papae_xv',
    'providentissimus-deus': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1893-1894_26',
    'quadragesimo-anno': 'https://archive.org/details/sim_acta-apostolicae-sedis_1931-06-01_23_6',
    'quam-singulari': 'https://archive.org/details/sim_acta-apostolicae-sedis_1910-08-15_2_15',
    'quanta-cura': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1867_3',
    'quas-primas': 'https://archive.org/details/sim_acta-apostolicae-sedis_1925-12-28_17_15',
    'rerum-ecclesiae': 'https://archive.org/details/sim_acta-apostolicae-sedis_1926-03-01_18_3',
    'rerum-novarum': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1890-1891_23',
    'sacra-tridentina-synodus': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1905-1906_38',
    'sacrorum-antistitum': 'https://archive.org/details/sim_acta-apostolicae-sedis_1910-09-09_2_17',
    'satis-cognitum': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1895-1896_28',
    'spiritus-paraclitus': 'https://archive.org/details/sim_acta-apostolicae-sedis_1920-09-15_12_10',
    'studiorum-ducem': 'https://archive.org/details/sim_acta-apostolicae-sedis_1923-07-05_15_7',
    'tra-le-sollecitudini': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1903-1904_36',
    'ubi-arcano': 'https://archive.org/details/sim_acta-apostolicae-sedis_1922-12-27_14_18',
    'sapientiae-christianae': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1889-1890_22',
    'quamquam-pluries': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1889-1890_22',
    'supremi-apostolatus-officio': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1883-1884_16',
    'diuturnum': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1881_14',
    'quod-apostolici-muneris': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1878_11',
    'tuas-libenter': 'https://archive.org/details/piiixpontificis00ixgoog',
    'quanto-conficiamur': 'https://archive.org/details/piiixpontificis00ixgoog',
    'singulari-nos': 'https://archive.org/details/actagregoriipapa0001vinc',
    'providas-romanorum': 'https://archive.org/details/bub_gb_utWTk6mywSIC',
    'quod-aliquantum': 'https://archive.org/details/10543872bsb',
    'trento-sessao-4': 'https://archive.org/details/bub_gb_r8JnbonCTFwC',
    'trento-sessao-6': 'https://archive.org/details/gri_canonesetdec00coun',
    'trento-sessao-13': 'https://archive.org/details/bub_gb_r8JnbonCTFwC',
    'trento-sessao-14': 'https://archive.org/details/canonesetdecreta0000coun',
    'trento-sessao-21': 'https://archive.org/details/canonesetdecreta0000coun',
    'trento-sessao-23': 'https://archive.org/details/bub_gb_r8JnbonCTFwC',
    'trento-sessao-24': 'https://archive.org/details/bub_gb_r8JnbonCTFwC',
    'trento-sessao-25': 'https://archive.org/details/canonesetdecreta0000coun',
    'in-eminenti': 'https://archive.org/details/A210103',
    'cum-occasione': 'https://archive.org/details/bullarumdiplomat15cath',
    'quo-primum': 'https://archive.org/details/bullarumdiplomat07cath',
    'regnans-in-excelsis': 'https://archive.org/details/bullarumdiplomat0007vari_t2g0',
    'ex-quo-singulari': 'https://archive.org/details/bub_gb_tcu6AnCfsqsC',
    'profissao-de-miguel-paleologo': 'https://archive.org/details/sacrorumconcilio0024joan',
    'eius-exemplo': 'https://archive.org/details/patrologiaecursu0215mign_f2r4',
    'apostolici-regiminis': 'https://archive.org/details/BR-Tomo-05',
    'fidei-catholicae': 'https://archive.org/details/BD1141952',
    'formula-de-hormisdas': 'https://archive.org/details/epistolaeromanor01cath',
    'constantinopla-ii': 'https://archive.org/details/sancrorumconcili0009joan',
    'constantinopla-iii': 'https://archive.org/details/sacrorumconcilio0000vari_m7f6',
    'exultate-deo': 'https://archive.org/details/BR-Tomo-05',
    'cum-praeexcelsa': 'https://archive.org/details/BD1141952',
    'clemente-romano-aos-corintios': 'https://archive.org/details/apostolicfathers00lighuoft',
    'erros-de-abelardo': 'https://archive.org/details/sacrorumconcilio0021joan',
    'ad-abolendam': 'https://archive.org/details/sacrorumconcilio0000joan_u1u8',
    'ad-nostrum-qui': 'https://archive.org/details/BD1141952',
    'in-agro-dominico': 'https://archive.org/details/archivfurlitera01ggoog',
    'cartago-418': 'https://archive.org/details/sacrorumconcilio0003phil',
    'indiculus': 'https://archive.org/details/sacrorumconcilio0004phil',
    'latrao-649': 'https://archive.org/details/sacrorumconcilio0010vari',
    'pelagio-humani-generis': 'https://archive.org/details/patrologiaecursu69mign',
    'tomus-damasi': 'https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_13',
    'toledo-xi': 'https://archive.org/details/patrologiaecursu0084mign',
    'toledo-i': 'https://archive.org/details/sacrorumconcilio0003phil',
    'constantinopla-543': 'https://archive.org/details/sancrorumconcili0009joan',
    'quiercy-853': 'https://archive.org/details/bub_gb_gc0HcJ5UyE8C',
    'valence-855': 'https://archive.org/details/bub_gb_gc0HcJ5UyE8C',
    'constantinopla-iv': 'https://archive.org/details/sacrorumconcilio0016vari',
    'eximiam-tuam': 'https://archive.org/details/actassdnpiippixe00romeuoft',
    'gravissimas-inter': 'https://archive.org/details/actassdnpiippixe00romeuoft',
    'inscrutabili-dei': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1877_10',
    'post-obitum': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1887_20',
    'lux-veritatis': 'https://archive.org/details/sim_acta-apostolicae-sedis_1931-12-26_23_14',
    'arles-473': 'https://archive.org/details/corpusscriptorum21fausuoft',
    'friuli-796': 'https://archive.org/details/conciliaaevikaro2pt1werm',
    'toledo-xvi': 'https://archive.org/details/sacrorumconcilio0012vari',
    'singulari-quadam': 'https://archive.org/details/actassdnpiippix00piusgoog',
    'nostis-et-nobiscum': 'https://archive.org/details/actassdnpiippixe00romeuoft',
    'commissum-divinitus': 'https://archive.org/details/actagregoriipapa0002vinc',
    'militantis-ecclesiae': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1897-1898_30',
    'notre-charge-apostolique': 'https://archive.org/details/sim_acta-apostolicae-sedis_1910-08-31_2_16',
    'ad-salutem': 'https://archive.org/details/sim_acta-apostolicae-sedis_1930-05-01_22_5',
    'caritate-christi-compulsi': 'https://archive.org/details/sim_acta-apostolicae-sedis_1932-06-01_24_6',
    'consulenti-tibi': 'https://archive.org/details/patrologiaecursu20mign',
    'braga-i': 'https://archive.org/details/patrologiaecursu0084mign',
    'zacarias-745': 'https://archive.org/details/sacrorumconcilio0012vari',
    'reims-1148': 'https://archive.org/details/sacrorumconcilio0021joan',
    'ne-super-his': 'https://archive.org/details/annalesecclesias25barouoft',
    'autrecourt': 'https://archive.org/details/chartulariumuniv02univuoft',
    'proposicoes-laxistas-1679': 'https://archive.org/details/bullariumromanum0019aloy',
    'caelestis-pastor': 'https://archive.org/details/bullarumdiplomat19cath',
    'proposicoes-jansenistas-1690': 'https://archive.org/details/bullarumdiplomat20cath',
    'cum-alias': 'https://archive.org/details/bullarumdiplomat20cath',
    'toledo-iv-633': 'https://archive.org/details/patrologiaecursu0084mign',
    'toledo-vi-638': 'https://archive.org/details/patrologiaecursu0084mign',
    'dionisio-262': 'https://archive.org/details/gri_33125011205750',
    'comissao-biblica-1905': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1904-1905_37',
    'constanca-wyclif-hus': 'https://archive.org/details/sacrorumconcilio0027joan',
    'inter-cunctas': 'https://archive.org/details/BR-Tomo-04',
    'bautain-1840': 'https://archive.org/details/enchiridionsymbo00denz_0',
    'bonnetty-1855': 'https://archive.org/details/enchiridionsymbo00denz_0',
    'ontologismo-1861': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1867_3',
    'ciencia-alma-cristo-1918': 'https://archive.org/details/sim_acta-apostolicae-sedis_1918-07-01_10_7',
    'berengario': 'https://archive.org/details/sacrorumconcilio0019joan',
    'congratulamur-vehementer': 'https://archive.org/details/patrologiaecur143mign',
    'maiores-ecclesiae': 'https://archive.org/details/BD1141952',
    'cum-marthae': 'https://archive.org/details/BD1141952',
    'unigenitus-1343': 'https://archive.org/details/BD1141952',
    'execrabilis': 'https://archive.org/details/bullarumdiplomat05cath',
    'ex-omnibus-afflictionibus': 'https://archive.org/details/bub_gb_otOQfLpDWtsC',
    'ad-sanctam-beati-petri': 'https://archive.org/details/bullarumdiplomat16cath',
    'regiminis-apostolici': 'https://archive.org/details/bullarumdiplomat17cath',
    'proposicoes-laxistas-1665': 'https://archive.org/details/enchiridionsymbo00denz_0',
    'comissao-biblica-1906': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1906_39',
    'comissao-biblica-1907': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1907_40',
    'comissao-biblica-1908': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1908_41',
    'comissao-biblica-1911': 'https://archive.org/details/sim_acta-apostolicae-sedis_1911-06-26_3_8',
    'comissao-biblica-1912': 'https://archive.org/details/sim_acta-apostolicae-sedis_acta-apostolicae-sedis_1912-07-01_4_12',
    'espiritismo-1917': 'https://archive.org/details/sim_acta-apostolicae-sedis_1917-06-01_9_6',
    'teosofismo-1919': 'https://archive.org/details/sim_acta-apostolicae-sedis_1919-08-01_11_9',
    'inter-praecipuas': 'https://archive.org/details/actagregoriipapa0003vinc',
    'iam-vos-omnes': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1868_4',
    'arcano-divinae-providentiae': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1868_4',
    'nuper-ad-nos': 'https://archive.org/details/bub_gb_tcu6AnCfsqsC',
    'comma-joanino-1897': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1896-1897_29',
    'flaviano-448': 'https://archive.org/details/sacrorumconcilio0006joan',
    'sollicitudo-omnium-ecclesiarum': 'https://archive.org/details/bullarumdiplomat16cath',
    'vineam-domini': 'https://archive.org/details/bullarumdiplomat21cath',
    'ubi-primum-1824': 'https://archive.org/details/bub_gb_LyRTtyaBPxoC',
    'traditi-humilitati': 'https://archive.org/details/bub_gb_HesOxVqHSV4C',
    'super-soliditate': 'https://archive.org/details/BRC-Tomo-07',
    'trento-sessao-5': 'https://archive.org/details/bub_gb_r8JnbonCTFwC',
    'trento-sessao-7': 'https://archive.org/details/gri_canonesetdec00coun',
    'cum-dudum': 'https://archive.org/details/annalesecclesias25barouoft',
    'agatao-680': 'https://archive.org/details/patrologiaecursu0087mign',
    'fideli-ac-devota': 'https://archive.org/details/BD1141952',
    'super-quibusdam': 'https://archive.org/details/annalesecclesias25barouoft',
    'grave-nimis': 'https://archive.org/details/BD1141952',
    'cum-postquam': 'https://archive.org/details/bub_gb_f9jqMJXoWd4C',
    'summo-iugiter': 'https://archive.org/details/actagregoriipapa0001vinc',
    'tametsi-futura': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1900-1901_33',
    'octobri-mense': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1891-1892_24',
    'dall-alto': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1890-1891_23',
    'auspicato-concessum': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1882_15',
    'grande-munus': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1880_13',
    'communium-rerum': 'https://archive.org/details/sim_acta-apostolicae-sedis_1909-04-21_1_8',
    'editae-saepe': 'https://archive.org/details/sim_acta-apostolicae-sedis_1910-05-26_2_9',
    'doctoris-angelici': 'https://archive.org/details/sim_acta-apostolicae-sedis_1914-07-06_6_10',
    'teses-tomistas-1914': 'https://archive.org/details/sim_acta-apostolicae-sedis_1914-08-03_6_11',
    'in-praeclara-summorum': 'https://archive.org/details/sim_acta-apostolicae-sedis_1921-05-06_13_6',
    'rerum-orientalium': 'https://archive.org/details/sim_acta-apostolicae-sedis_1928-09-10_20_9',
    'exeunte-iam-anno': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1888_21',
    'pastoralis-officii': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1891-1892_24',
    'magnae-dei-matris': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1892-1893_25',
    'laetitiae-sanctae': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1893-1894_26',
    'iucunda-semper': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1894-1895_27',
    'adiutricem': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1895-1896_28',
    'depuis-le-jour': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1899-1900_32',
    'iucunda-sane': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1903-1904_36',
    'il-fermo-proposito': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1904-1905_37',
    'gravissimo-officii': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1906_39',
    'haerent-animo': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1908_41',
    'principi-apostolorum-petro': 'https://archive.org/details/sim_acta-apostolicae-sedis_1920-11-02_12_12',
    'sacra-propediem': 'https://archive.org/details/sim_acta-apostolicae-sedis_1921-01-24_13_2',
    'fausto-appetente-die': 'https://archive.org/details/sim_acta-apostolicae-sedis_1921-07-07_13_9',
    'rerum-omnium-perturbationem': 'https://archive.org/details/sim_acta-apostolicae-sedis_1923-02-01_15_2',
    'ecclesiam-dei': 'https://archive.org/details/sim_acta-apostolicae-sedis_1923-12-01_15_12',
    'rite-expiatis': 'https://archive.org/details/sim_acta-apostolicae-sedis_1926-05-03_18_5',
    'mens-nostra': 'https://archive.org/details/sim_acta-apostolicae-sedis_1929-12-31_21_16',
    'nova-impendet': 'https://archive.org/details/sim_acta-apostolicae-sedis_1931-10-03_23_11',
    'ingravescentibus-malis': 'https://archive.org/details/sim_acta-apostolicae-sedis_1937-10-07_29_12',
    'dum-acerbissimas': 'https://archive.org/details/actagregoriipapa0002vinc',
    'inter-sodalicia': 'https://archive.org/details/sim_acta-apostolicae-sedis_1918-05-01_10_5',
    'cum-quorumdam': 'https://archive.org/details/bullarumdiplomat06cath',
    'cum-sicut-accepimus': 'https://archive.org/details/annalesecclesias29barouoft',
    'licet-ea-quae': 'https://archive.org/details/bullarumdiplomat0005ssdn',
    'formula-de-auxiliis': 'https://archive.org/details/enchiridionsymbo00denz_0',
    'pastorale-officium': 'https://archive.org/details/afz1341.0001.001.umich.edu',
    'regimini-universalis': 'https://archive.org/details/BD1141952',
    'cum-ad-aures': 'https://archive.org/details/canonesetdecreta0000scon',
    'inter-multiplices-1690': 'https://archive.org/details/bub_gb_2n3WzmPPEGkC',
    'detestabilem': 'https://archive.org/details/bub_gb_msV45BIvmX4C',
    'deessemus-nobis': 'https://archive.org/details/bub_gb_UeyvPPp_JOgC',
    'etsi-fraternitatis': 'https://archive.org/details/bub_gb_g76NNdGSBTgC',
    'singulari-nobis': 'https://archive.org/details/benedictixivdela0003unse',
    'acerbissimum-vobiscum': 'https://archive.org/details/actassdnpiippixe00romeuoft',
    'mirabilis-illa-constantia': 'https://archive.org/details/archivfurkathol01verigoog',
    'ab-aegyptiis': 'https://archive.org/details/chartulariumuniv01univuoft',
    'transiturus': 'https://archive.org/details/bullarumdiplomat03cath_0',
    'sub-catholicae-professione': 'https://archive.org/details/bullarumdiplomat03cath',
    'gloriosam-ecclesiam': 'https://archive.org/details/BR-Tomo-04',
    'licet-iuxta-doctrinam': 'https://archive.org/details/annalesecclesias24barouoft',
    'antiquorum-habet': 'https://archive.org/details/BD1141952',
    'ex-gravi-ad-nos': 'https://archive.org/details/BD1141952',
    'constanca-sessao-13': 'https://archive.org/details/sacrorumconcilio0027joan',
    'quilibet-tyrannus': 'https://archive.org/details/sacrorumconcilio0027joan',
    'inter-multiplices-1515': 'https://archive.org/details/sacrorumconcilio0032joan',
    'in-eam-pro-nostro': 'https://archive.org/details/A210083',
    'gaudemus-in-domino': 'https://archive.org/details/BD1141952',
    'debitum-officii': 'https://archive.org/details/patrologiaecur215mign',
    'apostolicam-sedem': 'https://archive.org/details/BD1141952',
    'sicut-universitatis-conditor': 'https://archive.org/details/patrologiaecurs202unkngoog',
    'quanto-te-magis': 'https://archive.org/details/BD1141952',
    'cum-venisset': 'https://archive.org/details/patrologiaecursu0215mign_f2r4',
    'regi-regum': 'https://archive.org/details/sacrorumconcilio0000vari_m7f6',
    'sicut-aqua': 'https://archive.org/details/gregoriiipapaer00greggoog',
    'dilectionis-vestrae': 'https://archive.org/details/gregoriiipapaer00greggoog',
    'si-tamen-licet': 'https://archive.org/details/conciliaaevikaro2pt1werm',
    'institutio-universalis': 'https://archive.org/details/monumentacaroli00unkngoog',
    'per-filium-nostrum': 'https://archive.org/details/sacrorumconcilio0008joan',
    'olim-quidem': 'https://archive.org/details/sacrorumconcilio0008joan',
    'inter-ea-quae': 'https://archive.org/details/epistolaeromanor01cath',
    'sicut-rationi': 'https://archive.org/details/epistolaeromanor01cath',
    'exordium-pontificatus': 'https://archive.org/details/epistolaeromanor01cath',
    'quantum-presbyterorum': 'https://archive.org/details/epistolaeromanor01cath',
    'manet-beatum': 'https://archive.org/details/patrologiaecursu20mign',
    'cuperemus-quidem': 'https://archive.org/details/patrologiaecursu50hammuoft',
    'epistula-tractoria': 'https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_20',
    'confidimus-quidem': 'https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_13',
    'ut-nobis-gratulationem': 'https://archive.org/details/patrologiaecursu0054mign',
    'quanta-fraternitati': 'https://archive.org/details/patrologiaecursu0054mign',
    'sollicitudinis-quidem': 'https://archive.org/details/patrologiaecursu0054mign',
    'regressus-ad-nos': 'https://archive.org/details/patrologiaecursu0054mign',
    'magna-indignatione': 'https://archive.org/details/patrologiaecursu0054mign',
    'si-instituta': 'https://archive.org/details/patrologiaecursu20mign',
    'inter-ceteras': 'https://archive.org/details/patrologiaecursu20mign',
    'directa-ad-decessorem': 'https://archive.org/details/patrologiaecur13mign',
    'optarem-semper': 'https://archive.org/details/patrologiaecur13mign',
    'licet-per-nostros': 'https://archive.org/details/patrologiaecursu0054mign',
    'caritatis-studium': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1898-1899_31',
    'quam-laudabiliter': 'https://archive.org/details/patrologiaecursu0054mign',
    'promisisse-me': 'https://archive.org/details/patrologiaecursu0054mign',
    'constitutum-vigilii': 'https://archive.org/details/sancrorumconcili0009joan',
    'moyses-vir-dei': 'https://archive.org/details/gri_33125010890511',
    'etsi-pastoralis': 'https://archive.org/details/bub_gb_tcu6AnCfsqsC',
    'in-terra-pax': 'https://archive.org/details/patrologiaecursu0143mign',
    'de-duabus-naturis': 'https://archive.org/details/epistolaeromanor01cath',
    'omnium-bonorum-spes': 'https://archive.org/details/patrologiaecursu0087mign',
    'quod-iam-diu': 'https://archive.org/details/sim_acta-apostolicae-sedis_1918-12-05_10_12',
    'quod-auctoritate': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1885-1886_18',
    'acerba-animi': 'https://archive.org/details/sim_acta-apostolicae-sedis_1932-10-01_24_10',
    'nobilissima-gallorum-gens': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1883-1884_16',
    'in-hac-tanta': 'https://archive.org/details/sim_acta-apostolicae-sedis_1919-06-02_11_7',
    'iniquis-afflictisque': 'https://archive.org/details/sim_acta-apostolicae-sedis_1926-12-01_18_12',
    'firmissimam-constantiam': 'https://archive.org/details/sim_acta-apostolicae-sedis_1937-04-10_29_5',
    'etsi-nos': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1881_14',
    'quinquagesimo-ante-anno': 'https://archive.org/details/sim_acta-apostolicae-sedis_1929-12-31_21_16',
    'paternae-providaeque': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1899-1900_32',
    'pergrata-nobis': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1886-1887_19',
    'pastoralis-vigilantiae': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1891-1892_24',
    'iamdudum': 'https://archive.org/details/sim_acta-apostolicae-sedis_1911-05-31_3_7',
    'paterno-iam-diu': 'https://archive.org/details/sim_acta-apostolicae-sedis_1919-12-01_11_13',
    'spectata-fides': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1885-1886_18',
    'saepe-nos': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1888_21',
    'christi-nomen': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1894-1895_27',
    'licet-multa': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1881_14',
    'quam-aerumnosa': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1888_21',
    'annus-iam-plenus': 'https://archive.org/details/sim_acta-apostolicae-sedis_1920-12-01_12_13',
    'inimica-vis': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1892-1893_25',
    'vi-e-ben-noto': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1887_20',
    'catholicae-ecclesiae': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1890-1891_23',
    'ad-extremas-orientis': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1892-1893_25',
    'tribus-circiter': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1906_39',
    'in-ipso': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1890-1891_23',
    'singulari-quadam-1912': 'https://archive.org/details/sim_acta-apostolicae-sedis_1912-11-15_4_20',
    'inter-graves': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1893-1894_26',
    'paterna-caritas': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1888_21',
    'affari-vos': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1897-1898_30',
    'maximam-gravissimamque': 'https://archive.org/details/sim_acta-apostolicae-sedis_1924-01-18_16_1',
    'sancta-dei-civitas': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1880_13',
    'insignes-deo': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1895-1896_28',
    'constanti-hungarorum': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1893-1894_26',
    'iampridem-nobis': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1885-1886_18',
    'quod-anniversarius': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1887_20',
    'magni-nobis': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1888_21',
    'non-mediocri': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1893-1894_26',
    'pieni-l-animo': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1906_39',
    'cum-multa-sint': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1882_15',
    'une-fois-encore': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1907_40',
    'custodi-di-quella-fede': 'https://archive.org/details/sanctissimidomi01xiiigoog',
    'quod-votis': 'https://archive.org/details/leonis13pontific0013vari',
    'quae-ad-nos': 'https://archive.org/details/leonis13pontific0013vari',
    'quum-diuturnum': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1898-1899_31',
    'dum-multa': 'https://archive.org/details/leonis13pontific0013vari',
    'in-amplissimo': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1901-1902_34',
    'quam-religiosa': 'https://archive.org/details/leonisxiiipontif0018unse',
    'omnibus-compertum': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1900-1901_33',
    'reputantibus': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1901-1902_34',
    'urbanitatis-veteris': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1901-1902_34',
    'permoti-nos': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1895-1896_28',
    'quod-multum': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1886-1887_19',
    'caritatis-providentiaeque': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1893-1894_26',
    'dilectissima-nobis': 'https://archive.org/details/sim_acta-apostolicae-sedis_1933-06-05_25_10',
    'officio-sanctissimo': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1887_20',
    'fin-dal-principio': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1902-1903_35',
    'spesse-volte': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1898-1899_31',
    'saepe-venerabiles-fratres': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1870-1871_6',
    'beneficia-dei': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1870-1871_6',
    'ubi-nos': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1870-1871_6',
    'respicientes': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1870-1871_6',
    'levate': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1867_3',
    'maximae-quidem': 'https://archive.org/details/piiixpontificis00ixgoog',
    'ubi-urbaniano': 'https://archive.org/details/piiixpontificis00ixgoog',
    'incredibili': 'https://archive.org/details/piiixpontificis00ixgoog',
    'amantissimus': 'https://archive.org/details/piiixpontificis00ixgoog',
    'nullis-certe-verbis': 'https://archive.org/details/piiixpontificis00ixgoog',
    'omnem-sollicitudinem': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1872-1873_7',
    'vix-dum-a-nobis': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1872-1873_7',
    'in-magnis-illis': 'https://archive.org/details/piiixpontificis01_5',
    'etsi-multa': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1872-1873_7',
    'quartus-supra': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1872-1873_7',
    'quae-in-patriarchatu': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1877_10',
    'exortae-in-ista': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1876_9',
    'graves-ac-diuturnae': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1874-1875_8',
    'quod-nunquam': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1874-1875_8',
    'gravibus-ecclesiae': 'https://archive.org/details/sim_acta-sanctae-sedis-ephemerides-romanae_1874-1875_8',
    'qui-nuper': 'https://archive.org/details/piiixpontificis00ixgoog',
    'cum-sancta-mater-ecclesia': 'https://archive.org/details/piiixpontificis00ixgoog',
    'amantissimi-redemptoris': 'https://archive.org/details/piiixpontificis00ixgoog',
    'cum-nuper': 'https://archive.org/details/piiixpontificis00ixgoog',
    'singulari-quidem': 'https://archive.org/details/ActaPiiIXII',
    'optime-noscitis-1855': 'https://archive.org/details/ActaPiiIXII',
    'apostolicae-nostrae-caritatis': 'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme',
    'optime-noscitis-1854': 'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme',
    'neminem-vestrum': 'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme',
    'probe-noscitis-venerabiles': 'https://archive.org/details/1846-1878-ss-pius-ix-pontificis-maximi-acta-pars-i-vol-01-lt',
    'ex-aliis-nostris': 'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme',
    'quibus-quantisque': 'https://archive.org/details/actassdnpiippixe00romeuoft',
    'ubi-primum-1849': 'https://archive.org/details/atti-del-sommo-pontefice-pio-ix-feliceme',
    'inter-ea': 'https://archive.org/details/actagregoriipapa0003vinc',
    'quas-vestro': 'https://archive.org/details/actagregoriipapa0003vinc',
    'augustissimam-beatissimi': 'https://archive.org/details/actagregoriipapa0003vinc',
    'probe-nostis': 'https://archive.org/details/actagregoriipapa0003vinc',
    'quo-graviora-1833': 'https://archive.org/details/actagregoriipapa0001vinc',
    'cum-primum-1832': 'https://archive.org/details/actagregoriipapa0001vinc',
    'le-armi-valorose': 'https://archive.org/details/actagregoriipapa0001vinc',
    'quel-dio': 'https://archive.org/details/actagregoriipapa0001vinc',
    'quo-graviora-1825': 'https://archive.org/details/bub_gb_LyRTtyaBPxoC',
    'charitate-christi': 'https://archive.org/details/bub_gb_LyRTtyaBPxoC',
    'ad-plurimas': 'https://archive.org/details/bub_gb_LyRTtyaBPxoC',
    'quod-hoc-ineunte': 'https://archive.org/details/bub_gb_LyRTtyaBPxoC',
    'il-trionfo': 'https://archive.org/details/bub_gb_GT2zfL2aP9UC',
    'diu-satis': 'https://archive.org/details/BRC-Tomo-11',
    'ad-nostras-manus': 'https://archive.org/details/BRC-Tomo-09',
    'ignotae-nemini': 'https://archive.org/details/bub_gb_OUU--dWw46EC',
    'ubi-lutetiam': 'https://archive.org/details/bub_gb_OUU--dWw46EC',
    'dum-nos': 'https://archive.org/details/BRC-Tomo-09',
    'in-gravissimis': 'https://archive.org/details/BRC-Tomo-09',
    'novae-hae-litterae': 'https://archive.org/details/BRC-Tomo-09',
    'adeo-nota': 'https://archive.org/details/BRC-Tomo-09',
    'charitas': 'https://archive.org/details/BRC-Tomo-09',
    'inscrutabile-divinae-sapientiae': 'https://archive.org/details/BRC-Tomo-05',
    'salutis-nostrae': 'https://archive.org/details/BRC-Tomo-04',
    'cum-summi-apostolatus': 'https://archive.org/details/BRC-Tomo-04',
    'quam-graviter': 'https://archive.org/details/BRC-Tomo-03',
    'quanta-auxilii': 'https://archive.org/details/BRC-Tomo-03',
    'ubi-primum-accepimus': 'https://archive.org/details/BRC-Tomo-02',
    'quanto-in-dolore': 'https://archive.org/details/BRC-Tomo-02',
    'in-dominico-agro': 'https://archive.org/details/BRC-Tomo-02',
    'inscrutabili-divinae-sapientiae': 'https://archive.org/details/BRC-Tomo-04',
    'decet-quam-maxime': 'https://archive.org/details/BRC-Tomo-04',
    'accedamus-cum-fiducia': 'https://archive.org/details/BRC-Tomo-03',
    'summa-quae': 'https://archive.org/details/BRC-Tomo-03',
    'christianae-reipublicae': 'https://archive.org/details/BRC-Tomo-03',
    'appetente-sacro': 'https://archive.org/details/BRC-Tomo-01',
    'cum-primum-1759': 'https://archive.org/details/BRC-Tomo-01',
    'pastoralis-officii-1759': 'https://archive.org/details/BRC-Tomo-01',
    'a-quo-die': 'https://archive.org/details/BRC-Tomo-01',
    'venimus-in-altitudinem': 'https://archive.org/details/BRC-Tomo-01',
    'quod-provinciale': 'https://archive.org/details/benedictixivdela0003unse',
    'cum-religiosi-aeque': 'https://archive.org/details/benedictixivdela0003unse',
    'a-quo-primum': 'https://archive.org/details/A210106',
    'magno-cum-animi': 'https://archive.org/details/A210106',
    'elapso-proxime-anno': 'https://archive.org/details/A210106',
    'quam-grave': 'https://archive.org/details/benedictixivdela0003unse',
    'ex-omnibus-christiani': 'https://archive.org/details/benedictixivdela0003unse',
    'ex-quo-primum': 'https://archive.org/details/benedictixivdela0003unse',
    'allatae-sunt': 'https://archive.org/details/benedictixivdela0003unse',
    'peregrinantes': 'https://archive.org/details/benedictixivdela0003unse',
}


def meta(doc):
    tit, sub, tipo, papa, data, ano, lingua, cod, citacao, url, pdf = DOCS[doc]
    numeracao = NUMERACAO.get(doc, 'A pequena marca à margem dá a numeração dos parágrafos mais usada nas '
                                   'citações, a da versão inglesa do site do Vaticano.')
    abertura = ABERTURA.get(doc, f'{tipo} de {papa}, de {data}.')
    if doc in BASE:     # documento anterior às Acta (ou que não está nelas): a frase e as fontes vêm prontas
        base, fontes = BASE[doc]
    else:
        acta = ACTA[citacao[:3]]
        base = (f'O texto de base é o {lingua} oficial, publicado nas {acta} ({citacao}), ' + (
                'na transcrição do site da Santa Sé. ' if url else
                'transcrito da versão digital do volume no site da Santa Sé (o site não tem página com o texto). ') + (
                'Tudo foi conferido com o fac-símile do volume. ' if doc in FACSIMILE else ''))
        fontes = [{'nome': f'Site da Santa Sé, texto em {lingua}', 'url': url}] * bool(url) + [
                  {'nome': f'{acta.strip("_")}, {citacao}', 'url': pdf,
                   'nota': 'o texto oficial, em fac-símile' if 'archive.org' in pdf else
                           'o texto oficial, em versão digital (o texto relido por máquina, sem a imagem das páginas)'}] + [
                  {'nome': f'{acta.strip("_")}, {citacao}', 'url': FACSIMILE[doc], 'nota': 'o texto oficial, em fac-símile'}
                  for _ in [1] if doc in FACSIMILE]
    texto = f'**O documento.** {abertura} ' + base + CORRECOES.get(doc, '')
    return {
        'id': doc, 'autor': 'igreja-catolica', 'titulo': tit, 'subtitulo': sub,
        'ano': ano, 'datas': DATAS.get(doc, f'{papa}, {ano}'), 'genero': 'Magistério', 'grupo': papa, 'documento': True,
        'traducao': {'lingua': lingua, 'codigo': cod, 'titulo': TITULO_ORIGINAL.get(doc, tit)},
        'original_ao_lado': True,
        'edicao': {
            'titulo': 'Sobre esta tradução',
            'apresentacao': (
                texto.strip() + '\n\n'
                '**A tradução.** Nossa, feita do ' + lingua + ', em português do Brasil. As citações da Escritura e de '
                'outros documentos foram traduzidas como o documento as dá' + ('. ' if doc in SEM_NOTAS else
                ', e as notas são as dele. ') + numeracao + '\n\n'
                f'**O original ao lado.** O botão «{lingua.capitalize()}», no alto da página de leitura, mostra o texto '
                f'{ADJETIVO[cod]} junto da tradução.'),
            'fontes': fontes,
        },
    }


def gravar(doc):
    pasta = os.path.join(RAIZ, doc)
    os.makedirs(pasta, exist_ok=True)
    with open(os.path.join(pasta, 'obra.py'), 'w', encoding='utf-8') as f:
        f.write(f'"""{DOCS[doc][0]} — dados para ferramentas/traducoes.py. Gerado por edicoes/magisterio/obras.py;\n'
                'não edite à mão."""\n\n')
        f.write('META = ' + pprint.pformat(meta(doc), width=110, sort_dicts=False) + '\n\n')
        f.write(f"PARTES = [('', '', ['{doc}.txt'])]\n")
    print('gravado:', os.path.relpath(os.path.join(pasta, 'obra.py'), RAIZ))


if __name__ == '__main__':
    for d in sys.argv[1:] or DOCS:
        gravar(d)
