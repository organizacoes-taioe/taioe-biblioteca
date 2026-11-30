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
}
ADJETIVO = {'la': 'latino', 'it': 'italiano', 'de': 'alemão'}
ACTA = {'AAS': '_Acta Apostolicae Sedis_', 'ASS': '_Acta Sanctae Sedis_'}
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
}
SEM_NOTAS = {'lamentabili', 'lacrimabili-statu', 'sacra-tridentina-synodus'}  # documentos sem notas próprias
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
}


def meta(doc):
    tit, sub, tipo, papa, data, ano, lingua, cod, citacao, url, pdf = DOCS[doc]
    acta = ACTA[citacao[:3]]
    numeracao = NUMERACAO.get(doc, 'A pequena marca à margem dá a numeração dos parágrafos mais usada nas '
                                   'citações, a da versão inglesa do site do Vaticano.')
    abertura = ABERTURA.get(doc, f'{tipo} de {papa}, de {data}.')
    texto = (f'**O documento.** {abertura} O texto de base é o {lingua} oficial, publicado nas '
             f'{acta} ({citacao}), ' + ('na transcrição do site da Santa Sé. ' if url else
             'transcrito do PDF do volume (o site da Santa Sé não tem página com o texto). ') + CORRECOES.get(doc, ''))
    return {
        'id': doc, 'autor': 'igreja-catolica', 'titulo': tit, 'subtitulo': sub,
        'ano': ano, 'datas': f'{papa}, {ano}', 'genero': 'Magistério', 'grupo': papa, 'documento': True,
        'traducao': {'lingua': lingua, 'codigo': cod, 'titulo': tit},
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
            'fontes': [
                {'nome': f'Site da Santa Sé, texto em {lingua}', 'url': url}] * bool(url) + [
                {'nome': f'{acta.strip("_")}, {citacao}', 'url': pdf, 'nota': 'o texto oficial, em fac-símile'},
            ],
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
