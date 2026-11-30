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
        'Concílio Vaticano I', '24 de abril de 1870', 1870, 'latim', 'la', 'ASS 5 (1869-1870), p. 481-493',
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
}
TITULO_ORIGINAL = {  # id: o título do original, quando não é o de DOCS
    'profissao-de-fe-tridentina': 'Iniunctum Nobis',
    'trento-sessao-22': 'Concilium Tridentinum, Sessio XXII',
    'trento-sessao-13': 'Concilium Tridentinum, Sessio XIII',
    'trento-sessao-6': 'Concilium Tridentinum, Sessio VI',
    'trento-sessao-4': 'Concilium Tridentinum, Sessio IV',
}
ADJETIVO = {'la': 'latino', 'it': 'italiano', 'de': 'alemão'}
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
}
SEM_NOTAS = {'lamentabili', 'lacrimabili-statu', 'sacra-tridentina-synodus', 'vix-pervenit',
             'immensa-pastorum', 'unigenitus', 'profissao-de-fe-tridentina', 'trento-sessao-22', 'trento-sessao-13',
             'trento-sessao-6', 'trento-sessao-4', 'sublimis-deus', 'exsurge-domine'}  # documentos sem notas próprias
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
    'ad-beatissimi': ('Os erros evidentes de digitalização do site (uns quarenta) foram corrigidos. Num caso, no '
                      '§ 19, a palavra estragada foi lida como _immortalitatis_ («imortalidade»), conjectura nossa.'),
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
    'sacra-tridentina-synodus': ('Os erros evidentes da leitura do PDF (OCR) e um da impressão foram corrigidos pelo '
                                 'fac-símile e pela reimpressão oficial nas _Acta Apostolicae Sedis_ (AAS 2 (1910), '
                                 'p. 894-898); nenhum muda o sentido.'),
    'e-supremi': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros '
                  'dele; os evidentes (uns trinta) foram corrigidos pela gramática e pelos textos citados. O site '
                  'junta vários parágrafos num só e perdeu muitos itálicos; aqui os parágrafos e os itálicos são '
                  'os das _Acta_, e as notas, numeradas em sequência. Uma correção muda o sentido: no § 5, os '
                  '«males» (_malorum_) que se esperam no fim dos tempos, onde o site tem _maiorum_.'),
    'acerbo-nimis': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros '
                     'dele; os evidentes (uns vinte e cinco) foram corrigidos pela gramática e pelos textos citados. '
                     'As referências, que o site põe entre parênteses no corpo do texto, voltaram a ser notas, '
                     'como nas _Acta_, numeradas em sequência. Nenhuma correção muda o sentido.'),
    'ad-diem-illum': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros '
                      'dele; os evidentes (uns quinze) foram corrigidos pela gramática e pelos textos citados. As '
                      'referências, que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como nas '
                      '_Acta_, numeradas em sequência. Duas correções mudam o sentido: no § 4 e no § 33, «o extremo dos '
                      'males» e o «dilúvio de males» (_malorum_), onde o site tem _maiorum_; e no § 15, não se encontra '
                      'o Menino senão «com» Maria (_cum_), onde o site tem _eum_.'),
    'mirae-caritatis': ('A transcrição do site e o reconhecimento de texto das _Acta_ têm erros diferentes; os do '
                        'site (uns quarenta) foram corrigidos pelas _Acta_, pela gramática e pelos textos citados. O '
                        'site junta quase todo o documento num só parágrafo e põe as referências entre parênteses no '
                        'corpo do texto, perdendo algumas; aqui os parágrafos são os das _Acta_, e as referências '
                        'voltaram a ser notas, numeradas em sequência. Uma correção muda o sentido: no § 7, o Senhor '
                        '«deu alimento aos que o temem» (_timentibus_, como no Salmo), onde o site e as _Acta_ têm '
                        '_amentibus_ («aos loucos»); e uma referência errada, também nas _Acta_, foi corrigida (nota 31).'),
    'annum-sacrum': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; '
                     'os evidentes (uma dezena) foram corrigidos pela gramática e pelos textos citados. As referências, '
                     'que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como nas _Acta_, '
                     'numeradas em sequência. A fórmula da consagração, que o site não traz, vem das _Acta_. Uma '
                     'correção muda o sentido: no § 11, a «massa de males» (_malorum_), onde o site tem _maiorum_; e '
                     'uma referência errada, também nas _Acta_, foi corrigida (nota 10).'),
    'divinum-illud-munus': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete muitos erros '
                            'dele; os evidentes (uns trinta) foram corrigidos pelas _Acta_, pela gramática e pelos textos '
                            'citados. As referências, que o site põe entre parênteses no corpo do texto, voltaram a ser '
                            'notas, como nas _Acta_, numeradas em sequência, e os parágrafos são os das _Acta_. Uma '
                            'correção muda o sentido: no § 2, São Basílio fala do «grande Deus e Salvador nosso Jesus '
                            'Cristo» (_Servatore_), onde o site e as _Acta_ têm _Senatore_; e duas referências erradas, '
                            'também nas _Acta_, foram corrigidas (notas 2 e 41).'),
    'apostolicae-curae': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete alguns erros '
                          'dele; os evidentes (uns vinte) foram corrigidos pelas _Acta_ e pela gramática. As '
                          'referências, que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como '
                          'nas _Acta_, e os parágrafos são os das _Acta_; as assinaturas dos cardeais, que o site não '
                          'traz, vêm delas. Nenhuma correção muda o sentido.'),
    'satis-cognitum': ('Os erros evidentes da leitura do PDF (OCR), mais de cem, foram corrigidos pela '
                       'gramática e pelos textos citados; os parágrafos e os itálicos são os das _Acta_, e as notas, que '
                       'nelas recomeçam a cada página, vão numeradas em sequência. Uma correção é conjectura nossa: no '
                       '§ 10, os bens imortais «mais excelentes» (_praestabiliora_) que as coisas perecíveis, onde o '
                       'PDF tem _praestabilem_, que não concorda com nada; e duas referências erradas das notas foram '
                       'corrigidas (notas 30 e 42).'),
    'providentissimus-deus': ('Os erros de digitalização do site (uns cinquenta) foram corrigidos pelas _Acta_, cuja '
                              'divisão em parágrafos seguimos; no § 14, o site repetia uma frase inteira e perdia a '
                              'palavra _aeque_ («igualmente»). As referências, que o site põe entre parênteses no corpo do texto, voltaram a ser '
                              'notas, como nas _Acta_, numeradas em sequência; e uma referência errada, também nas '
                              '_Acta_, foi corrigida (nota 63: o Salmo CXVIII, não o XVIII).'),
    'lacrimabili-statu': ('Os erros evidentes da leitura do PDF (OCR), uma dúzia, foram corrigidos pela gramática; '
                          'nenhum muda o sentido.'),
    'libertas': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros dele; '
                 'os evidentes (uns quarenta de palavra e uns quinze de pontuação) foram corrigidos pela gramática e por outra edição das '
                 'cartas de Leão XIII. '
                 'As referências, que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como '
                 'nas _Acta_, numeradas em sequência. Três correções mudam o sentido: no § 44, a Igreja não '
                 'rejeita «nenhuma» (_nullum_) forma de governo, onde o site tem _ullum_; e no § 18 e no § 30, '
                 '«entrar em conflito» (_confligere_, _confligitur_), onde o site tem _confugere_ e _confugitur_ '
                 '(«refugiar-se»). Na nota 2, a referência a Santo Agostinho, que as _Acta_ dão como n. 11, '
                 'foi corrigida para n. 15.'),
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
    'pastor-aeternus': ('A transcrição do site vem do mesmo reconhecimento de texto das _Acta_ e repete os erros '
                        'dele; os evidentes (uns quinze, quase todos nas notas) foram corrigidos pela gramática e pela '
                        'edição das atas do Concílio (_Acta et decreta sacrosancti et oecumenici Concilii Vaticani_, '
                        'Friburgo, 1871, p. 181-187), de onde vêm também o título completo e a data no fim, que o site '
                        'e as _Acta_ não trazem. No capítulo III, o site repetia o fim do cânon anterior. As '
                        'referências, que o site põe entre parênteses no corpo do texto, voltaram a ser notas, como '
                        'nas _Acta_, numeradas em sequência. Uma correção muda o sentido: no proêmio, os fiéis '
                        '«unidos» (_continerentur_) pelo vínculo da fé e da caridade, onde o site e as _Acta_ têm '
                        '_contuerentur_ («contemplassem»); e uma referência errada foi corrigida (nota 7: a carta XI '
                        'de Santo Ambrósio, não a XL).'),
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
                'transcrito do PDF do volume (o site da Santa Sé não tem página com o texto). '))
        fontes = [{'nome': f'Site da Santa Sé, texto em {lingua}', 'url': url}] * bool(url) + [
                  {'nome': f'{acta.strip("_")}, {citacao}', 'url': pdf, 'nota': 'o texto oficial, em fac-símile'}]
    texto = f'**O documento.** {abertura} ' + base + CORRECOES.get(doc, '')
    return {
        'id': doc, 'autor': 'igreja-catolica', 'titulo': tit, 'subtitulo': sub,
        'ano': ano, 'datas': f'{papa}, {ano}', 'genero': 'Magistério', 'grupo': papa, 'documento': True,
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
