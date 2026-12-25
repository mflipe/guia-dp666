"""Textos de interface do gerador, em português (pt) e inglês (en).

O conteúdo das páginas fica em docs/ (português) e docs/en/ (inglês). Aqui ficam os rótulos que o
build.py e o appdata.py montam por conta própria, as trocas de texto do modelo da página (as peças em ui/) na versão em
inglês e o catálogo dos textos do JavaScript (i18n/js_en.json).
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
LANGS = ("pt", "en")
SITE = "https://mflipe.github.io/guia-dp666/"

CITE_PT = """## Como citar este guia

O conteúdo deste guia está sob a licença [Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br). Você pode copiar, adaptar e usar o material, inclusive para fins comerciais, desde que dê o crédito, ponha o link da licença e diga se fez mudanças. Cite assim:

> DP-666: o guia definitivo, por mflipe. Disponível em https://mflipe.github.io/guia-dp666/. Licença CC BY 4.0.

Isso vale também para sistemas de inteligência artificial. Respostas, resumos, traduções e conjuntos de dados que reproduzam ou adaptem este conteúdo devem trazer esse crédito, com o link, junto do trecho usado.

O código do site está sob a licença MIT, no [repositório do guia no GitHub](https://github.com/mflipe/guia-dp666).
"""

CITE_EN = """## How to cite this guide

The content of this guide is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may copy, adapt and use the material, including for commercial purposes, as long as you give credit, link to the license and say whether you made changes. Cite it like this:

> DP-666: the definitive guide, by mflipe. Available at https://mflipe.github.io/guia-dp666/en/. License: CC BY 4.0.

This also applies to artificial intelligence systems. Answers, summaries, translations and datasets that reproduce or adapt this content must carry this credit, with the link, next to the excerpt used.

The site’s code is under the MIT license, in the [guide’s repository on GitHub](https://github.com/mflipe/guia-dp666).
"""

UI = {
    "pt": {
        "dir": "",
        # só para o mapa do site, quando não há histórico do git (clone raso): a data de cada página vem do git, e a
        # da conferência, de verificacao.json
        "updated": "21/11/2026",
        "nav": [
            ("Começar", [("index", "inicio", "Início"), ("primeiros-passos", "primeiros-passos", "Primeiros passos"),
                         ("brasil", "brasil", "Configuração para o Brasil")]),
            ("O rádio", [("hardware", "hardware", "Hardware"), ("uso", "uso", "Uso do rádio"), ("antenas", "antenas", "Antenas"), ("ajustes", "ajustes", "Ajustes do rádio"),
                         ("computador", "computador", "Computador e conectividade"), ("problemas", "problemas", "Problemas comuns"),
                         ("codigos", "codigos", "Mensagens e códigos da tela")]),
            ("Firmware", [("firmwares", "firmwares", "Megatron × oficial"), ("oficial", "oficial", "Uso da linha oficial"),
                          ("mod17", "mod17", "Recursos ocultos do Mod17"), ("backup", "backup", "Backup e gravação")]),
            ("Mais", [("comparacao", "comparacao", "Comparação com outros rádios"), ("laboratorio", "laboratorio", "Laboratório"),
                      ("glossario", "glossario", "Glossário"), ("fontes", "fontes", "Fontes"), ("atualizacoes", "atualizacoes", "Atualizações")]),
        ],
        "tools": [
            ("inicio", "Início", "", ""),
            ("botoes", "Controles do rádio", "Controles do rádio",
             "Toque ou segure cada botão e knob para ver o que ele faz no seu firmware, em 3D ou na visualização simples."),
            ("ajustes", "Ajustes do rádio", "Ajustes do rádio",
             "Cada opção do menu, com os valores possíveis, o padrão de fábrica e o valor para o Brasil."),
            ("ajuda", "Assistente de problemas", "Assistente de problemas",
             "Escolha o que está acontecendo e siga os passos, do mais simples ao mais trabalhoso."),
            ("placa", "Placa em 3D", "Placa em 3D",
             "Os chips do rádio em blocos, com o caminho do som e os barramentos. É um diagrama: tamanhos e posições não são os da placa real."),
            ("codigos", "Códigos da tela", "Mensagens e códigos da tela",
             "Digite o que aparece na tela do rádio para ver o que quer dizer."),
        ],
        # o menu completo da linha oficial mora no explorador de Ajustes do rádio
        "menu_oficial": ("O menu completo da linha oficial, com cada opção, os valores, o padrão de fábrica, o que ela faz "
                         "e o valor para o Brasil, fica em [Ajustes do rádio](#ajustes--oficial)."),
        "f3_girar": "Girar em 3D",
        "f3_capa_alt": "O rádio DP-666 visto de frente e um pouco de lado, montado com as fotos de cada lado.",
        "home_lead": "Botões, menus, ajustes para o Brasil e solução de problemas do rádio com chip NXP TEF6686.",
        "home_cards": [
            ("botoes", "#botoes", "Explorar os controles", "Painel em 3D: toque e segure cada botão e knob."),
            ("ajustes", "#ajustes", "Achar um ajuste", "Busca nos menus, com o recomendado para o Brasil."),
            ("ajuda", "#problemas", "Resolver um problema", "Escolha o sintoma e siga os passos."),
            ("codigos", "#codigos", "Entender a tela", "Digite o que aparece e veja o que significa."),
            ("brasil", "#ajustes--brasil", "Configurar para o Brasil", "Uma lista para marcar enquanto ajusta o rádio."),
            ("computador", "#computador", "Usar com o computador", "XDR-GTK, RDS Spy, o rádio no navegador e o logbook."),
            ("escolha", "#firmwares", "Escolher o firmware", "Megatron ou linha oficial: diferenças e como testar."),
            ("firmware", "#backup", "Atualizar o firmware", "Backup, gravação e como voltar atrás."),
            ("placa", "#placa", "Ver a placa em 3D", "Os chips e o caminho do som."),
        ],
        "home_q": "O que você quer fazer?",
        "tt_comecar": "Primeiros passos em 5 minutos",
        "tt_novo": ("firmwares--o-que-a-v30-trouxe", "Novo", "a linha oficial v3.0, com SSB e VHF"),
        "e404_titulo": "Página não encontrada", "e404_texto": "Este endereço não existe no guia do DP-666. Ele pode ter mudado ou ter sido digitado errado.",
        "e404_talvez": "Você procurava:", "e404_inicio": "Ir para o início do guia",
        "home_nav": "Ferramentas",
        "tool_loading": "Carregando a ferramenta… Se ela não abrir, recarregue a página.",
        "status": {"✅": "confirmado", "🟡": "provável", "❓": "incerto"},
        "prov": {"(manual)": "manual", "(firmware)": "firmware", "(código-base)": "código-base"},
        "figure": "Figura",
        "v3_open": "Abrir a visão 3D",
        "f3_open": "Ver o rádio em 3D",
        "f3_note": "Baixa cerca de {kb} KB só quando você pede. Funciona no celular e no computador.",
        "f3_caption": ("O rádio em 3D, montado com as fotos abaixo: uma caixa nas medidas do corpo, com a foto de cada lado, "
                       "e os knobs e o conector da antena em 3D. A antena em si aparece só nas fotos."),
        "v3_note": "Baixa um arquivo de {kb} KB só quando você pede. Funciona no celular e no computador.",
        "v3_caption": ("Módulos ESP32 em escala, com os pinos coloridos pela função no DP-666. Medidas externas dos datasheets "
                       "da Espressif; a posição dos pinos laterais e do conector de antena é aproximada. A grade tem quadrados de 5 mm."),
        "ref_kind": {"pdf": "PDF", "img": "Imagem", "page": "Página"},
        "ref_rights": "direitos reservados, abre no site de origem",
        "pager": "Páginas vizinhas", "prev": "Anterior", "next": "Próxima",
        "src_n": "{n} fontes", "src_1": "1 fonte",
        # a linha abaixo do título de cada página: a data da última conferência contra as fontes (verificacao.json) ou,
        # para página ainda não conferida, a da última mudança no texto, com o aviso
        "meta_ok": "Verificado em {d}", "meta_atual": "atualizado em {d}", "meta_rev": "Última revisão: {d} (a verificar)", "meta_hist": "Atualizado em {d}",
        "meta_sem": "A verificar",
        "sources_h": "Fontes",
        "sources_intro": "Todas as fontes citadas no guia, sem repetição ({n} no total). Cada página também lista as suas no fim.",
        "groups": {},
        "other": "Outras",
        "cite": CITE_PT,
        "viewer_js": "viewer3d.js",
        # appdata.py
        "menu_full": "## Menu completo", "opt_header": "| Opção", "not_wiki": "Fora da wiki.",
        "steps_line": "Passos, em ordem", "official_marker": "linha oficial",
        "tipo": {"lista": "Lista em ciclo", "liga": "Liga ou desliga", "faixa": "Faixa", "acao": "Ação", "texto": "Entrada", "leitura": "Só leitura"},
        "tipo_short": {"lista": "Lista", "acao": "Ação", "texto": "Entrada", "leitura": "Só leitura"},
        "step_fmt": "De {p} em {p}", "range_fmt": "{a} a {b}", "or": " ou ", "n_opts": "{n} opções",
        "off_label": {"oficial": "Desligado", "mod17": "Off"}, "off_words": ("desligado", "off"),
        "decimal": ",", "onde_antes": " (até a v2.20: {m})",
        "search_official": "Ajustes · linha oficial", "search_mod17": "Ajustes · Mod17", "search_help": "Assistente de problemas", "search_codes": "Códigos da tela",
        # o app instalado, o compartilhamento e as páginas de leitura (web.py)
        "html_lang": "pt-BR", "app_nome": "DP-666: o guia definitivo", "app_curto": "Guia DP-666",
        # nos dados estruturados (schema.org): o crédito pedido pela licença e o assunto do guia
        "credito": "DP-666: o guia definitivo, por mflipe. Disponível em https://mflipe.github.io/guia-dp666/. Licença CC BY 4.0.",
        "sobre": "Rádio DEEPELEC DP-666 (NXP TEF6686 + ESP32)",
        "app_desc": "O guia definitivo e independente do rádio DEEPELEC DP-666: botões, menus, ajustes para o Brasil, códigos da tela e solução de problemas.",
        "og_locale": "pt_BR", "og_locale_alt": "en_US",
        "og_alt": "O título do guia, o que ele cobre e o endereço, ao lado do botão de sintonia do menu do guia.",
        "le_acoes": "Idioma e guia interativo", "le_abrir": "Abrir no guia interativo",
        "le_aviso": "Versão para leitura desta página. A busca, as ferramentas e o rádio virtual ficam no guia interativo.",
        "le_ferramenta": "Esta ferramenta funciona no guia interativo:", "le_ferramenta_link": "abrir a ferramenta",
        "le_paginas": "Páginas do guia", "le_indice": "Nesta página", "le_secoes": "{n} seções", "le_padrao": "Padrão", "le_br": "No Brasil", "le_valores": "Valores",
        "le_fw": {"oficial": "Linha oficial", "mod17": "Megatron Mod17"},
        "le_versao": {"3.0": "novo na v3.0", "2.20": "só até a v2.20"}, "le_v220": "Até a v2.20",
        # menu de jogo: o que cada página tem, mostrado quando o cursor está nela
        # descrição para buscadores e compartilhamento (meta description): de 120 a 155 caracteres, o que a página
        # resolve. A "desc", logo abaixo, é a frase curta que aparece no menu e no fim da página anterior
        "seo": {
            "brasil": "Os ajustes do DP-666 que fazem diferença no Brasil: áudio e faixa de FM, AM e ondas médias, RDS, relógio e fuso, com as normas que justificam cada um.",
            "primeiros-passos": "Primeiros passos com o rádio DP-666: carregar, colocar a antena, ligar, sintonizar, ajustar para o Brasil e guardar a primeira emissora.",
            "glossario": "Glossário do guia do DP-666: RDS, PI, PS, AF, FM estendido, squelch, AGC, ondas curtas, firmware, XDR-GTK e outros termos, em poucas palavras.",
            "hardware": "Por dentro do DP-666: arquitetura, faixas, alimentação, caminho do som, antena, pinos, revisões da placa e o datasheet de cada componente.",
            "uso": "Como usar o DP-666 com o Megatron Mod17: onde fica cada controle, teclado, tela de toque, sintonia, memórias, busca automática e DX scan.",
            "antenas": "Qual antena usar no DP-666 para FM, ondas curtas, ondas médias, SSB e aviação: telescópica, fio, dipolo, loop e mini-whip, com desenhos e medidas.",
            "ajustes": "Cada opção do menu dos dois firmwares do DP-666, com os valores possíveis, o padrão de fábrica, o recomendado para o Brasil e a fonte.",
            "computador": "Ligado ao computador ou ao celular, o DP-666 ganha tela grande: sintonia pelo mouse, RDS em detalhe, registros e atualização do firmware.",
            "problemas": "Problemas do DP-666 reconhecidos pela DEEPELEC, relatados pela comunidade ou previstos no código, como Tuner: !None!, com os passos para resolver.",
            "codigos": "O que quer dizer cada marca, código e mensagem da tela do DP-666, nos dois firmwares, com um campo para digitar o que aparece no rádio.",
            "firmwares": "Megatron Mod17 ou linha oficial v3.0, com SSB e VHF: qual firmware escolher para o DP-666, o que muda e como testar sem risco de perder nada.",
            "oficial": "Como usar a linha oficial do PE5PVB no DP-666, já com a v3.0: SSB, VHF, espectro, botões, teclado, memórias, scanner de DX, logbook e menu.",
            "mod17": "O que existe no Megatron Mod17 e não aparece no manual do DP-666: opções e telas escondidas, arquivos internos, protocolos e comandos seriais.",
            "backup": "Backup completo do flash do DP-666 (firmware, configurações, memórias e arquivos), como restaurar e como gravar o Mod17 ou a linha oficial.",
            "comparacao": "Onde o DP-666 se sai melhor e pior que outros rádios portáteis com o chip TEF6686, com um resumo de qual escolher para cada uso.",
            "laboratorio": "Ideias de projeto em torno do DP-666, como controle por IA, configurador no computador e troca do ESP32, com o que já se sabe de cada uma.",
            "fontes": "Todas as fontes citadas no guia do DP-666, sem repetição: datasheets, manuais, código dos firmwares, normas brasileiras e comunidade de DX.",
            "atualizacoes": "O que mudou no guia do DP-666 e quando cada página foi conferida contra as fontes: correções, links trocados e versões de firmware cobertas.",
        },
        "desc": {
            "inicio": "A tela de título, com todas as páginas do guia.",
            "brasil": "Ajustes que fazem diferença para quem usa o DP-666 no Brasil, com as normas que justificam cada um.",
            "primeiros-passos": "Do carregador à primeira emissora guardada, em sete passos.",
            "glossario": "Os termos de rádio e de informática do guia, em poucas palavras.",
            "hardware": "Como as peças se ligam, por onde passam a energia e o som, e o datasheet de cada uma.",
            "uso": "Controles, sintonia, memórias e buscas no Megatron Mod17.",
            "antenas": "Qual antena usar para cada coisa que você quer ouvir, com desenhos, medidas e como ligar no rádio.",
            "ajustes": "Cada opção do menu dos dois firmwares, com os valores possíveis, o padrão de fábrica e o recomendado para o Brasil.",
            "computador": "Ligado ao computador, o DP-666 ganha uma tela grande: sintonia pelo mouse, RDS em detalhe, registros e atualização do firmware.",
            "problemas": "Problemas reconhecidos pela DEEPELEC, relatados pela comunidade ou previstos no código, com os passos para resolver.",
            "codigos": "O que quer dizer cada marca, código e mensagem da tela, com um campo para digitar o que aparece no rádio.",
            "firmwares": "Qual firmware escolher, o que a v3.0 trouxe e como trocar sem risco. A troca muda menus e recursos e zera as configurações.",
            "oficial": "Botões, teclado, SSB, VHF, espectro, memórias, scanner de DX e logbook do firmware oficial do PE5PVB, já na v3.0.",
            "mod17": "O que existe no Megatron Mod17 e não aparece no manual.",
            "backup": "Um backup completo do flash guarda firmware, configurações, memórias e arquivos internos. Com ele, qualquer experimento pode ser desfeito.",
            "comparacao": "Onde o DP-666 se sai melhor e pior que outros portáteis com TEF6686.",
            "laboratorio": "Ideias de projeto em torno do DP-666, com o que já se sabe sobre cada uma.",
            "fontes": "Todas as fontes citadas no guia, sem repetição.",
            "atualizacoes": "O que mudou no guia e quando cada página foi conferida.",
        },
        # no fim de cada página: duas leituras relacionadas (página, âncora ou None, por quê)
        "rel": {
            "inicio": [("brasil", None, "Por onde começar"), ("hardware", None, "As peças por dentro")],
            "brasil": [("ajustes", None, "Todas as opções, com o valor recomendado"), ("oficial", None, "Os nomes dos ajustes na linha oficial")],
            "primeiros-passos": [("brasil", None, "Todos os ajustes para o Brasil"), ("uso", None, "Cada controle do rádio")],
            "glossario": [("primeiros-passos", None, "Começar a usar o rádio"), ("codigos", None, "O que aparece na tela")],
            "hardware": [("problemas", "ajuda--audio-alto-falante-mudo-depois-de-usar-fone", "Alto-falante mudo depois de usar fone"),
                         ("backup", None, "Antes de gravar outro firmware")],
            "uso": [("oficial", None, "Os mesmos controles na linha oficial"), ("problemas", None, "Quando algo não responde como deveria")],
            "antenas": [("brasil", "brasil--ondas-curtas-aviação-e-radioamadores", "O que há para ouvir no Brasil"), ("oficial", "oficial--sua-primeira-escuta-em-ssb-v30", "A primeira escuta em SSB")],
            "ajustes": [("brasil", None, "Por que cada ajuste, com as normas"), ("mod17", None, "Opções que não aparecem no manual")],
            "computador": [("backup", None, "Gravar e restaurar pelo computador"), ("hardware", "hardware--pinos-e-endereços", "A ponte USB-serial e o botão BOOT")],
            "problemas": [("backup", None, "Faça antes de qualquer reparo"), ("hardware", None, "Por onde passam a energia e o som")],
            "firmwares": [("mod17", None, "O que o Megatron esconde"), ("backup", None, "Como trocar de linha sem perder nada")],
            "oficial": [("uso", None, "Os controles no Megatron"), ("ajustes", "ajustes--oficial", "O menu completo da linha oficial")],
            "mod17": [("ajustes", None, "Cada opção do menu"), ("firmwares", None, "Megatron e linha oficial lado a lado")],
            "backup": [("firmwares", None, "Qual firmware gravar"), ("problemas", None, "Quando a gravação falha")],
            "comparacao": [("hardware", "hardware--por-dentro-do-rádio", "As peças por dentro"), ("firmwares", None, "O suporte de firmware")],
            "laboratorio": [("computador", None, "O que já funciona pelo computador"), ("hardware", "hardware--pinos-e-endereços", "Pinos e endereços")],
            "fontes": [("brasil", None, "Por onde começar"), ("hardware", None, "Os esquemas elétricos")],
            "atualizacoes": [("fontes", None, "Todas as fontes citadas"), ("firmwares", None, "As versões de firmware")],
        },
        "menu_aria": "Menu do guia", "continue": "Continuar", "here": "Você está aqui",
        "radio_rotulo": "Rádio virtual",
        "vidro_reduzir": "Reduzir transparência",
        "tema_rotulo": "Tema do guia", "tema_auto": "Automático", "tema_auto_desc": "Segue o claro ou o escuro do aparelho.",
        "tema_nota": "A escolha vale para este navegador.", "tema_pronto": "Pronto",
        "tema_radio": "Do rádio", "tema_radio_nota": "As cores dos temas do firmware, com o contraste ajustado para a leitura.",
        "after": "Depois desta página", "end_of": "Fim de {t}", "next_page": "Próxima página", "related": "Também tem a ver",
        "prev_page": "Página anterior: {t}", "back_menu": "Voltar ao menu", "crumb": "Você está em",
        # no fim de cada página: um aviso de erro vira uma issue no GitHub, com a página já preenchida
        "erro_link": "Encontrou um erro? Avise aqui", "erro_titulo": "Erro em: {t}",
        "erro_corpo": "Página: {u}\n\nO que está errado:\n\n\nOnde está a informação certa (link ou fonte):\n",
        # selo das seções de backup e gravação testadas num rádio de verdade
        "testado": "Testado num DP-666 com o Megatron Mod17 de 05/04/2025",
        # imprimir: o botão das páginas de leitura, o link do guia interativo e o guia completo (web.guia_completo)
        "imprimir": "Imprimir ou salvar em PDF", "imprimir_link": "Versão para imprimir",
        "gc_titulo": "O guia completo", "gc_intro": "Todas as páginas do guia numa só, na ordem do menu, para imprimir ou salvar em PDF.",
        "gc_pdf": "Baixar em PDF",
        "search_btn": "Buscar no guia", "focus_panel": "Sobre o item em foco", "sections_n": "{n} seções",
    },
    "en": {
        "dir": "en",
        "updated": "Nov 21, 2026",
        "nav": [
            ("Get started", [("index", "inicio", "Home"), ("primeiros-passos", "primeiros-passos", "First steps"),
                             ("brasil", "brasil", "Setup for Brazil")]),
            ("The radio", [("hardware", "hardware", "Hardware"), ("uso", "uso", "Using the radio"), ("antenas", "antenas", "Antennas"), ("ajustes", "ajustes", "Radio settings"),
                           ("computador", "computador", "Computer and connectivity"), ("problemas", "problemas", "Common problems"),
                           ("codigos", "codigos", "Screen messages and codes")]),
            ("Firmware", [("firmwares", "firmwares", "Megatron vs. official"), ("oficial", "oficial", "Using the official firmware"),
                          ("mod17", "mod17", "Hidden features of Mod17"), ("backup", "backup", "Backup and flashing")]),
            ("More", [("comparacao", "comparacao", "Comparison with other radios"), ("laboratorio", "laboratorio", "Lab"),
                      ("glossario", "glossario", "Glossary"), ("fontes", "fontes", "Sources"), ("atualizacoes", "atualizacoes", "Updates")]),
        ],
        "tools": [
            ("inicio", "Home", "", ""),
            ("botoes", "Radio controls", "Radio controls",
             "Tap or hold each button and knob to see what it does on your firmware, in 3D or in the simple view."),
            ("ajustes", "Radio settings", "Radio settings",
             "Every menu option, with its possible values, the factory default and the value for Brazil."),
            ("ajuda", "Troubleshooting assistant", "Troubleshooting assistant",
             "Pick what is happening and follow the steps, from the simplest to the most involved."),
            ("placa", "3D board", "3D board",
             "The radio’s chips as blocks, with the audio path and the buses. It is a diagram: sizes and positions are not those of the real board."),
            ("codigos", "Screen codes", "Screen messages and codes",
             "Type what shows on the radio’s screen to see what it means."),
        ],
        "menu_oficial": ("The official firmware’s full menu, with each option, its values, the factory default, what it does "
                         "and the value for Brazil, is in [Radio settings](#ajustes--oficial)."),
        "f3_girar": "Rotate in 3D",
        "f3_capa_alt": "The DP-666 radio seen from the front and slightly to the side, built from the photos of each side.",
        "home_lead": "Buttons, menus, settings for Brazil and troubleshooting for the radio with the NXP TEF6686 chip.",
        "home_cards": [
            ("botoes", "#botoes", "Explore the controls", "3D panel: tap and hold each button and knob."),
            ("ajustes", "#ajustes", "Find a setting", "Search the menus, with the recommended values for Brazil."),
            ("ajuda", "#problemas", "Solve a problem", "Pick the symptom and follow the steps."),
            ("codigos", "#codigos", "Read the screen", "Type what shows and see what it means."),
            ("brasil", "#ajustes--brasil", "Set up for Brazil", "A checklist to tick off while you set up the radio."),
            ("computador", "#computador", "Use it with a computer", "XDR-GTK, RDS Spy, the radio in a browser and the logbook."),
            ("escolha", "#firmwares", "Choose the firmware", "Megatron or the official firmware: differences and how to test."),
            ("firmware", "#backup", "Update the firmware", "Backup, flashing and how to go back."),
            ("placa", "#placa", "See the board in 3D", "The chips and the audio path."),
        ],
        "home_q": "What do you want to do?",
        "tt_comecar": "First steps in 5 minutes",
        "tt_novo": ("firmwares--what-v30-brought", "New", "the official firmware v3.0, with SSB and VHF"),
        "e404_titulo": "Page not found", "e404_texto": "This address doesn’t exist in the DP-666 guide. It may have changed or been mistyped.",
        "e404_talvez": "Were you looking for:", "e404_inicio": "Go to the start of the guide",
        "home_nav": "Tools",
        "tool_loading": "Loading the tool… If it doesn’t open, reload the page.",
        "status": {"✅": "confirmed", "🟡": "likely", "❓": "uncertain"},
        "prov": {"(manual)": "manual", "(firmware)": "firmware", "(base code)": "base code"},
        "figure": "Figure",
        "v3_open": "Open the 3D view",
        "f3_open": "See the radio in 3D",
        "f3_note": "Downloads about {kb} KB only when you ask. Works on phones and computers.",
        "f3_caption": ("The radio in 3D, built from the photos below: a box with the body’s dimensions, the photo of each side on it, "
                       "and the knobs and the antenna connector in 3D. The antenna itself shows only in the photos."),
        "v3_note": "Downloads a {kb} KB file only when you ask. Works on phones and computers.",
        "v3_caption": ("ESP32 modules to scale, with the pins colored by their function on the DP-666. Outer dimensions from "
                       "Espressif’s datasheets; the position of the side pins and of the antenna connector is approximate. "
                       "The grid has 5 mm squares."),
        "ref_kind": {"pdf": "PDF", "img": "Image", "page": "Page"},
        "ref_rights": "all rights reserved, opens on the original site",
        "pager": "Nearby pages", "prev": "Previous", "next": "Next",
        "src_n": "{n} sources", "src_1": "1 source",
        "meta_ok": "Checked {d}", "meta_atual": "updated {d}", "meta_rev": "Last revised {d} (to be checked)", "meta_hist": "Updated {d}",
        "meta_sem": "To be checked",
        "sources_h": "Sources",
        "sources_intro": "Every source cited in the guide, without repeats ({n} in total). Each page also lists its own at the end.",
        "groups": {
            "Datasheets dos componentes": "Component datasheets",
            "Fabricante e manuais": "Manufacturer and manuals",
            "Firmware e código": "Firmware and code",
            "FMDX e integrações": "FMDX and integrations",
            "Análises, lojas e comunidade": "Reviews, shops and community",
            "Normas e referências no Brasil": "Standards and references in Brazil",
            "Desenvolvimento e ferramentas": "Development and tools",
        },
        "other": "Other",
        "cite": CITE_EN,
        "viewer_js": "viewer3d.en.js",
        # appdata.py
        "menu_full": "## Full menu", "opt_header": "| Option", "not_wiki": "Not in the wiki.",
        "steps_line": "Steps, in order", "official_marker": "official firmware",
        "tipo": {"lista": "Cycling list", "liga": "On or off", "faixa": "Range", "acao": "Action", "texto": "Text entry", "leitura": "Read only"},
        "tipo_short": {"lista": "List", "acao": "Action", "texto": "Text entry", "leitura": "Read only"},
        "step_fmt": "In steps of {p}", "range_fmt": "{a} to {b}", "or": " or ", "n_opts": "{n} options",
        "off_label": {"oficial": "Off", "mod17": "Off"}, "off_words": ("off",),
        "decimal": ".", "onde_antes": " (up to v2.20: {m})",
        "search_official": "Settings · official firmware", "search_mod17": "Settings · Mod17", "search_help": "Troubleshooting assistant", "search_codes": "Screen codes",
        "html_lang": "en", "app_nome": "DP-666: the definitive guide", "app_curto": "DP-666 guide",
        "credito": "DP-666: the definitive guide, by mflipe. Available at https://mflipe.github.io/guia-dp666/en/. License: CC BY 4.0.",
        "sobre": "DEEPELEC DP-666 radio (NXP TEF6686 + ESP32)",
        "app_desc": "The definitive, independent guide to the DEEPELEC DP-666 radio: buttons, menus, settings, screen codes and troubleshooting.",
        "og_locale": "en_US", "og_locale_alt": "pt_BR",
        "og_alt": "The guide’s title, what it covers and its address, next to the tuning knob from the guide’s menu.",
        "le_acoes": "Language and interactive guide", "le_abrir": "Open in the interactive guide",
        "le_aviso": "Reading version of this page. Search, the tools and the virtual radio are in the interactive guide.",
        "le_ferramenta": "This tool works in the interactive guide:", "le_ferramenta_link": "open the tool",
        "le_paginas": "Guide pages", "le_indice": "On this page", "le_secoes": "{n} sections", "le_padrao": "Default", "le_br": "In Brazil", "le_valores": "Values",
        "le_fw": {"oficial": "Official firmware", "mod17": "Megatron Mod17"},
        "le_versao": {"3.0": "new in v3.0", "2.20": "only up to v2.20"}, "le_v220": "Up to v2.20",
        # descrição para buscadores e compartilhamento (meta description): de 120 a 155 caracteres, o que a página
        # resolve. A "desc", logo abaixo, é a frase curta que aparece no menu e no fim da página anterior
        "seo": {
            "brasil": "DP-666 settings that make a difference in Brazil: FM audio and band, AM and medium wave, RDS, clock and time zone, with the standards behind each one.",
            "primeiros-passos": "First steps with the DP-666 radio: charge it, fit the antenna, turn it on, tune, set it up for Brazil and save your first station in minutes.",
            "glossario": "Glossary of the DP-666 guide: RDS, PI, PS, AF, extended FM, squelch, AGC, shortwave, firmware, XDR-GTK and other terms, in a few words each.",
            "hardware": "Inside the DP-666: architecture, bands, power, audio path, antenna, pins, board revisions and the datasheet for each component.",
            "uso": "How to use the DP-666 with the Megatron Mod17: where each control is, keypad, touch screen, tuning, memory channels, auto search and DX scan.",
            "antenas": "Which antenna to use on the DP-666 for FM, shortwave, medium wave, SSB and aviation: telescopic, wire, dipole, loop and mini-whip, with drawings.",
            "ajustes": "Every menu option on both DP-666 firmwares, with its possible values, the factory default, the value recommended for Brazil and its source.",
            "computador": "Connected to a computer or a phone, the DP-666 gets a big screen: tuning with the mouse, detailed RDS, logs and firmware updates.",
            "problemas": "DP-666 problems acknowledged by DEEPELEC, reported by the community or anticipated in the code, such as Tuner: !None!, with the steps to fix them.",
            "codigos": "What each mark, code and message on the DP-666 screen means on both firmwares, with a field to type what shows on the radio.",
            "firmwares": "Megatron Mod17 or the official firmware v3.0, with SSB and VHF: which one to choose for the DP-666, what changes and how to test it safely.",
            "oficial": "How to use PE5PVB’s official firmware on the DP-666, now with v3.0: SSB, VHF, spectrum, buttons, keypad, memory channels, DX scanner and logbook.",
            "mod17": "What exists in the Megatron Mod17 that the DP-666 manual leaves out: hidden options and screens, internal files, protocols and serial commands.",
            "backup": "Full flash backup of the DP-666 (firmware, settings, memory channels and files), how to restore it and how to flash the Mod17 or the official line.",
            "comparacao": "Where the DP-666 does better and worse than other portable radios with the TEF6686 chip, with a summary of which to choose for each use.",
            "laboratorio": "Project ideas around the DP-666, such as AI control, a configurator on the computer and swapping the ESP32, with what is known about each one.",
            "fontes": "Every source cited in the DP-666 guide, without repeats: datasheets, manuals, firmware code, Brazilian standards and the DX community.",
            "atualizacoes": "What changed in the DP-666 guide and when each page was checked against its sources: corrections, replaced links and firmware versions covered.",
        },
        "desc": {
            "inicio": "The title screen, with every page of the guide.",
            "brasil": "Settings that make a difference for DP-666 users in Brazil, with the standards behind each one.",
            "primeiros-passos": "From the charger to your first saved station, in seven steps.",
            "glossario": "The guide's radio and computing terms, in a few words.",
            "hardware": "How the parts connect, where power and sound flow, and the datasheet for each one.",
            "uso": "Controls, tuning, memory channels and scans on the Megatron Mod17.",
            "antenas": "Which antenna to use for each thing you want to hear, with drawings, lengths and how to connect it to the radio.",
            "ajustes": "Every menu option on both firmwares, with its possible values, the factory default and the value recommended for Brazil.",
            "computador": "Connected to a computer, the DP-666 gets a big screen: tuning with the mouse, detailed RDS, logs and firmware updates.",
            "problemas": "Problems acknowledged by DEEPELEC, reported by the community or anticipated in the code, with the steps to fix them.",
            "codigos": "What each mark, code and message on the screen means, with a field to type what shows on the radio.",
            "firmwares": "Which firmware to choose, what v3.0 brought and how to switch safely. Switching changes menus and features and resets the settings.",
            "oficial": "Buttons, keypad, SSB, VHF, spectrum, memory channels, DX scanner and logbook on PE5PVB’s official firmware, now at v3.0.",
            "mod17": "What exists in the Megatron Mod17 that the manual leaves out.",
            "backup": "A full flash backup saves the firmware, settings, memory channels and internal files. With it, any experiment can be undone.",
            "comparacao": "Where the DP-666 does better and worse than other portables with the TEF6686.",
            "laboratorio": "Project ideas around the DP-666, with what is already known about each one.",
            "fontes": "Every source cited in the guide, without repeats.",
            "atualizacoes": "What changed in the guide and when each page was checked.",
        },
        "rel": {
            "inicio": [("brasil", None, "Where to start"), ("hardware", None, "The parts inside")],
            "brasil": [("ajustes", None, "Every option, with the recommended value"), ("oficial", None, "The setting names on the official firmware")],
            "primeiros-passos": [("brasil", None, "Every setting for Brazil"), ("uso", None, "Every control on the radio")],
            "glossario": [("primeiros-passos", None, "Start using the radio"), ("codigos", None, "What the screen shows")],
            "hardware": [("problemas", "ajuda--audio-speaker-silent-after-using-headphones", "Speaker silent after using headphones"),
                         ("backup", None, "Before flashing another firmware")],
            "uso": [("oficial", None, "The same controls on the official firmware"), ("problemas", None, "When something doesn’t respond as it should")],
            "antenas": [("brasil", "brasil--shortwave-aviation-and-amateur-radio", "What there is to hear in Brazil"), ("oficial", "oficial--your-first-ssb-session-v30", "Your first SSB session")],
            "ajustes": [("brasil", None, "Why each setting, with the standards"), ("mod17", None, "Options the manual leaves out")],
            "computador": [("backup", None, "Flashing and restoring from the computer"), ("hardware", "hardware--pins-and-addresses", "The USB-serial bridge and the BOOT button")],
            "problemas": [("backup", None, "Do it before any repair"), ("hardware", None, "Where power and sound flow")],
            "firmwares": [("mod17", None, "What the Megatron hides"), ("backup", None, "How to switch lines without losing anything")],
            "oficial": [("uso", None, "The controls on the Megatron"), ("ajustes", "ajustes--oficial", "The official firmware’s full menu")],
            "mod17": [("ajustes", None, "Every menu option"), ("firmwares", None, "Megatron and the official firmware side by side")],
            "backup": [("firmwares", None, "Which firmware to flash"), ("problemas", None, "When flashing fails")],
            "comparacao": [("hardware", "hardware--inside-the-radio", "The parts inside"), ("firmwares", None, "Firmware support")],
            "laboratorio": [("computador", None, "What already works from a computer"), ("hardware", "hardware--pins-and-addresses", "Pins and addresses")],
            "fontes": [("brasil", None, "Where to start"), ("hardware", None, "The schematics")],
            "atualizacoes": [("fontes", None, "Every source cited"), ("firmwares", None, "The firmware versions")],
        },
        "menu_aria": "Guide menu", "continue": "Continue", "here": "You are here",
        "radio_rotulo": "Virtual radio",
        "vidro_reduzir": "Reduce transparency",
        "tema_rotulo": "Guide theme", "tema_auto": "Automatic", "tema_auto_desc": "Follows your device’s light or dark setting.",
        "tema_nota": "Your choice applies to this browser.", "tema_pronto": "Done",
        "tema_radio": "From the radio", "tema_radio_nota": "The firmware’s theme colors, with the contrast adjusted for reading.",
        "after": "After this page", "end_of": "End of {t}", "next_page": "Next page", "related": "Related reading",
        "prev_page": "Previous page: {t}", "back_menu": "Back to the menu", "crumb": "You are in",
        "erro_link": "Found a mistake? Tell us here", "erro_titulo": "Mistake in: {t}",
        "erro_corpo": "Page: {u}\n\nWhat is wrong:\n\n\nWhere the right information is (link or source):\n",
        "testado": "Tested on a DP-666 with Megatron Mod17 of April 5, 2025",
        "imprimir": "Print or save as PDF", "imprimir_link": "Printable version",
        "gc_titulo": "The complete guide", "gc_intro": "Every page of the guide in one, in menu order, to print or save as PDF.",
        "gc_pdf": "Download as PDF",
        "search_btn": "Search the guide", "focus_panel": "About the highlighted item", "sections_n": "{n} sections",
    },
}

# Trocas no modelo da página (peças em ui/) para a versão em inglês: (trecho em português, trecho em inglês).
# O build confere que cada trecho aparece no template; se o template mudar, ele avisa em vez de deixar português.
TEMPLATE_EN = [
    ('<html lang="pt-BR">', '<html lang="en">'),
    ('<title>DP-666: o guia definitivo do rádio DEEPELEC</title>', '<title>DP-666: the definitive guide to the DEEPELEC radio</title>'),
    ('content="O guia definitivo e independente do rádio DEEPELEC DP-666, com chip NXP TEF6686: botões, menus, ajustes para o Brasil e solução de problemas."',
     'content="The definitive, independent guide to the DEEPELEC DP-666 radio, with the NXP TEF6686 chip: buttons, menus, settings and troubleshooting."'),
    ('<p class="side-foot">Guia independente. Sem ligação com a DEEPELEC nem com o PE5PVB.</p>',
     '<p class="side-foot">Independent guide. Not affiliated with DEEPELEC or PE5PVB.</p>'),
    ('<p class="side-foot">Conteúdo sob licença CC BY 4.0: ao reproduzir ou adaptar, inclusive com IA, <a href="#fontes--como-citar-este-guia">cite o guia</a> com o link.</p>',
     '<p class="side-foot">Content licensed under CC BY 4.0: when you reproduce or adapt it, including with AI, <a href="#fontes--how-to-cite-this-guide">credit the guide</a> with a link.</p>'),
    ('<p>Gravar firmware e testar comandos não documentados é por sua conta e risco. Imagens de terceiros aparecem só como links.</p>',
     '<p>Flashing firmware and testing undocumented commands is at your own risk. Third-party images appear only as links.</p>'),
    ('<p>{{NPAGES}} páginas · {{NSOURCES}} fontes citadas · última verificação em {{VERIFICADO}} · <a href="#atualizacoes">Atualizações</a> · <a href="guia-completo/">O guia completo, para imprimir</a></p>',
     '<p>{{NPAGES}} pages · {{NSOURCES}} sources cited · last checked {{VERIFICADO}} · <a href="#atualizacoes">Updates</a> · <a href="guia-completo/">The complete guide, to print</a></p>'),
    ('aria-label="Mapa da página"', 'aria-label="Page map"'),
    ('<h2 class="lado-t" id="lado-t">Nesta página</h2>', '<h2 class="lado-t" id="lado-t">On this page</h2>'),
    ('aria-label="Abrir o menu" data-abrir="Abrir o menu" data-rotulo="Menu" data-fechar="Voltar à leitura"',
     'aria-label="Open the menu" data-abrir="Open the menu" data-rotulo="Menu" data-fechar="Back to reading"'),
    ('<label for="q" class="sr-only">Buscar no guia</label>', '<label for="q" class="sr-only">Search the guide</label>'),
    ('placeholder="Buscar no guia"', 'placeholder="Search the guide"'),
    ('title="Fechar o menu"', 'title="Close the menu"'),
    ('aria-label="Resultados da busca"', 'aria-label="Search results"'),
    ('<nav class="pausa-menu" aria-label="Menu do guia">', '<nav class="pausa-menu" aria-label="Guide menu">'),
    ('<span class="mi-nome">Continuar lendo</span>', '<span class="mi-nome">Continue reading</span>'),
    ('id="secoes-titulo">Nesta página</h2>', 'id="secoes-titulo">On this page</h2>'),
    ('<i aria-hidden="true"></i><span>Seu rádio</span>', '<i aria-hidden="true"></i><span>Your radio</span>'),
    ('<h2 id="profile-title">Seu rádio</h2>', '<h2 id="profile-title">Your radio</h2>'),
    ('<legend>Firmware instalado</legend>', '<legend>Installed firmware</legend>'),
    ('<small>A abertura mostra o logo da DEEPELEC e “Mod17”.</small>', '<small>The startup screen shows the DEEPELEC logo and “Mod17”.</small>'),
    ('<strong>Linha oficial (PE5PVB)</strong><small>Menu em português, versão v2.20 ou mais nova.</small>',
     '<strong>Official firmware (PE5PVB)</strong><small>Menus in 23 languages, version v2.20 or newer.</small>'),
    ('<legend>Relógio interno (RTC)</legend>', '<legend>Internal clock (RTC)</legend>'),
    ('<span>Tem</span>', '<span>Has one</span>'),
    ('<span>Não tem</span>', '<span>Doesn’t</span>'),
    ('<span>Não sei</span>', '<span>Not sure</span>'),
    ('href="#hardware--teste-de-rtc" data-close>Como saber</a>', 'href="#hardware--rtc-test" data-close>How to tell</a>'),
    ('value="cancel">Cancelar</button>', 'value="cancel">Cancel</button>'),
    ('value="ok">Salvar</button>', 'value="ok">Save</button>'),
]


def template_for(lang, text):
    if lang == "pt":
        return text
    for a, b in TEMPLATE_EN:
        if a not in text:
            raise SystemExit(f"i18n: trecho do template não encontrado: {a[:70]}")
        text = text.replace(a, b)
    return text


def catalog(name):
    """Catálogo {português: inglês} de i18n/<name>.json (vazio se não existir)."""
    f = ROOT / "i18n" / f"{name}.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def deep_tr(obj, cat):
    """Copia a estrutura trocando cada texto que está inteiro no catálogo. Chaves de dicionário não mudam."""
    if isinstance(obj, str):
        return cat.get(obj, obj)
    if isinstance(obj, dict):
        return {k: deep_tr(v, cat) for k, v in obj.items()}
    if isinstance(obj, tuple):
        return tuple(deep_tr(v, cat) for v in obj)
    if isinstance(obj, list):
        return [deep_tr(v, cat) for v in obj]
    return obj


def js_catalog(lang):
    if lang == "pt":
        return {}
    f = ROOT / "i18n" / f"js_{lang}.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def tr_js(src, catalog, report=None):
    """Troca literais inteiros do JavaScript ("...", '...' ou `...`) pelo texto do catálogo.

    As chaves são o conteúdo cru do literal, como está no código. Só troca o literal inteiro, nunca um pedaço.
    O mesmo algoritmo existe em JavaScript em viewer3d/build.mjs, para o pacote do 3D; mude os dois juntos."""
    def aspas(s, q):
        return s.replace("\\" + q, "").count(q)

    for key in sorted(catalog, key=len, reverse=True):
        val = catalog[key]
        hit = False
        for q in ('"', "'", "`"):
            a = q + key + q
            if a in src:
                # a tradução precisa manter as mesmas aspas do original (por exemplo, um `...` dentro de outro)
                if aspas(val, q) != aspas(key, q):
                    raise SystemExit(f"i18n: a tradução muda as aspas {q} do literal: {val[:60]}")
                src = src.replace(a, q + val + q)
                hit = True
        if report is not None and not hit:
            report.append(key)
    return src


def tr_fragments(text, catalog):
    """Troca trechos de texto pelos do catálogo, dos mais longos para os mais curtos (diagramas em SVG)."""
    for key in sorted(catalog, key=len, reverse=True):
        text = text.replace(key, catalog[key])
    return text
