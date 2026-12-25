# Verificação das páginas — dezembro de 2026

Registro da conferência feita em 06/12/2026 (Fase 2 do plano de melhorias): cada página do guia foi conferida,
afirmação por afirmação, contra as fontes que cita. Para cada página: o que foi reaberto, o que conferiu ("OK"), o que
foi corrigido, com a fonte, e o que não deu para reabrir daqui. As datas de conferência ficam em
`site/verificacao.json`, e o resumo para quem lê o guia, na página Atualizações.

Clones locais usados: PE5PVB/TEF6686_ESP32 (v2.20.12, último commit de 13/11/2026), PE5PVB v2.00, wiki do PE5PVB
(cópia de 12/11/2026) e FM-DX Webserver (clone de 06/12/2026).


## firmwares (Megatron × oficial)
Fontes reabertas: página DP-666 da DEEPELEC (06/12/2026), post de lançamento da DEEPELEC (07/09/2024), manual Megatron Mod17 (PDF da DEEPELEC), código PE5PVB/TEF6686_ESP32 (clone de 06/12/2026, v2.20.12), discussão #885 (cópia de 09/10/2026).
- OK: Megatron mod15 (20241022 e 20241103), mod16 (20250218), mod17 (20250405, RTC) — página DEEPELEC.
- OK: Megatron suporta teclado físico, reduz interferência da tela, melhor MW/SW, só chinês e inglês — página DEEPELEC; manual Mod17 (idiomas).
- OK: pacotes oficiais DEEPELEC v2.11.3 (22/08/2024) … v2.20.8 (21/02/2026, RTC) — tabela da DEEPELEC.
- OK: GPLv3, 23 idiomas com português, v2.20.12 de 13/11/2026 — código.
- OK: v2.00 de 06/12/2023 (base do Megatron); v2.10 (14/06/2024) com os comandos XDR-GTK/FM-DX — tags e commits.
- OK: correções do teclado do DP-666 em 11/11/2026 (6 commits) e recuperação do sintonizador em 13/11/2026 (6d90a22) — código.
- OK: teclado detectado ao ligar (keypadpresent, sonda I2C) — código.
- OK: logbook e protocolo de memórias pelo PC (docs/Memory channel protocol.pdf) — código.
- OK: DEEPELEC_DP_66X define Portable touch, tela girada, sentido do encoder e inversão de cores — código.
- OK: BW + MODE ao ligar = calibração do toque (linha oficial) — código.
- OK: My ATS scheme, My receive plan, troca automática de tema, tela parada (Auto still screen) — manual Mod17.
- Não reconferível daqui: TTM, notificações, nomes por frequência, comandos XDR do Mod17, comando `s` — vêm dos textos internos do firmware (pacote .rar não abre daqui); o guia já marca a origem.
- OK com ressalva: pergunta de 09/10/2026 sem resposta — cópia da discussão do próprio dia; não deu para reabrir ao vivo.
Correções: nenhuma.

## mod17 (Recursos ocultos do Mod17)
Fontes reabertas: manual Megatron Mod17 (EN), anúncio do Mod16 na DEEPELEC, protocolo de memórias do PE5PVB (docs/Memory channel protocol.pdf), código PE5PVB v2.00.
- OK (o que o manual diz, que o guia compara): Search & save mode só Overwrite/Append; Wi-Fi auto disconnect 1–1440 min; RDS Show underscore só Off/On; Keep BAND key 3 sec. só Power off; "Long press Rotary key" duas vezes e nenhum "Long press Band key"; as 7 opções de toque longo; Set first page; "Color bar display mode" (New, Classic); Wi-Fi "under development"; Region com USA (DB); Set UI round sem valores.
- OK: protocolo de memórias: `s` lê, `S` grava — PDF do PE5PVB.
- OK: XDR-GTK na porta TCP 7373, RDS Spy por TCP e StationList por UDP (envio 9030, escuta 9031) no código-base v2.00.
- OK: assistente depois do reset de fábrica (idioma, calibração, modo de uso) e mudo com toque curto no 0 — anúncio do Mod16.
- Não reconferível daqui: os itens tirados dos ~500 textos internos do firmware, os comandos seriais do pacote ($time, $name, $reboot, 115200 baud) e os itens do changelog do autor que vem no pacote; o pacote .rar não abre daqui. O guia já marca cada item com ✅ 🟡 ❓.
Correções: nenhuma.

## oficial (Uso da linha oficial)
Fonte: código PE5PVB/TEF6686_ESP32 (v2.20.12; nenhum commit depois de 13/11/2026, a versão que o guia documenta) e PDF do protocolo de memórias.
- OK: toque longo de 1 s; BAND (curto: troca de faixa, sai das telas de AF/estatística e do RDS avançado; longo: RDS avançado/AF no FM, proteção de tela no AM; 2,5 s: ação de "5 seg."); BW (curto: largura; longo: mono/estéreo no FM); MODE segurado 3 s no menu abre os jogos — TEF6686_ESP32.ino.
- OK: as 8 combinações ao ligar (BW, MODE, BAND, encoder, BW+MODE, BW+BAND, MODE+encoder, BW+encoder) e o padrão de fábrica reescrevendo as 99 memórias — TEF6686_ESP32.ino.
- OK: 99 memórias; pular posição grava a frequência 0 (EE_PRESETS_FREQUENCY) — constants.h.
- OK (amostra das tabelas do menu): AGC FM 84–92 e AM 94–102; volume −10 a +10; separação estéreo 30–60 ou desligado; corte alto 1500–7000 Hz e 20–60 dBµV; brilho 1–100%; proteção de tela 0/3/10/30/60 s; bordas da faixa 65–107,9 e 66–108 MHz; deslocamento de nível −25 a +15; limiar −15 a +30; supressores de ruído 50–150%; varredura 1–30; deslocamento AM −50 a +15; CoChannel 50–150% e 1–15; ganho AM até 36 dB; Stationlist IP 1–254 e ID 1–10; erros de RDS com 3 opções — gui.cpp.
- CORRIGIDO: deslocamento do conversor: o código aceita 0 (sem conversor) ou 200 a 2400 MHz (gui.cpp, FMSETTINGS item 1), não "0 a 2400 MHz".
- CORRIGIDO (precisão): o FM começa em 64 MHz quando o sintonizador é da versão 205 (comms.cpp e gui.cpp: TEF == 205); 65 MHz nos demais.

## brasil (Configuração para o Brasil)
Fontes reabertas: Ato Anatel 8.104/2022 (texto no portal da Anatel), Resolução 721/2020 (texto consolidado no portal da Anatel), Ato 3.116/2020, Res. 680/2017 e Ato 14.448/2017 (via resultados de busca), UIT-R BS.450-3, Decreto 8.139/2013 e alterações, Lei 4.117/1962 (arts. 56–58), Lei 9.472/1997 (art. 183), Lei 12.876/2013, NTP.br (apresentação do NIC.br), Wikipedia (FM estendido, cópia de 04/09/2026), Portaria MC 290/2010 (portal da Anatel), código PE5PVB (padrões de fábrica), página DP-666 da DEEPELEC (modo avançado).
- OK: Ato 8.104/2022 em vigor em 01/08/2022; pré-ênfase "preferencialmente" de "50 ms" (item 1.1.3 do Anexo I); canais 141 = 76,1, 197 = 87,3, 201 = 88,1 e 300 = 107,9 MHz (Tabela 7); picos de 110% (82,5 kHz); subportadoras 20–99 kHz e 53–99 kHz em estéreo; pré-ênfase estéreo idêntica; PI de 16 bits distribuído pela Anatel ou entidade credenciada; PTY "até 31 tipos"; tabela das ondas médias "espaçamento de 10 kHz" (Tabela 9).
- OK: BS.450-3 lista o Brasil com 200 kHz, 50 µs e ±75 kHz.
- OK: primeiras emissoras do FM estendido em 07/05/2021; faixa 76,1–87,3 MHz.
- OK: Decreto 8.139/2013 alterado em 2018, 2020 e 2021; transmissão simultânea por até cinco anos.
- OK: Lei 4.117/1962, art. 57, parágrafo único, e art. 56; art. 151 do Código Penal citado no art. 58; LGT art. 183; Lei 12.876/2013 (DF e SP em Greenwich −3); NTP.br com relógios de césio do Observatório Nacional e a.st1.ntp.br; Res. 680/2017 e Ato 14.448/2017 (radiação restrita).
- OK: padrões da linha oficial: passo de AM 9 kHz, NTP em GMT+1, DST automático ligado; borda baixa sobe 0,1 e desce 1 MHz por clique — código.
- OK: modo avançado pelo chinês — página da DEEPELEC.
- CORRIGIDO: a Resolução 721/2020 destinou as faixas (FM 76–108 MHz, RadCom 87,4–88 MHz, OM 525–1705 kHz, OT 2300–2495 kHz) em 2020, mas esses artigos (3º a 9º) foram revogados pela Resolução 759/2023: desde então as destinações ficam no Plano de Atribuição, Destinação e Distribuição de Faixas (PDFF). O regulamento de canalização da 721 segue em vigor. O guia dizia "destina" e "mantém", no presente.
- LINK: Portaria 290/2010: o repositório do MCTIC saiu do ar (o domínio não existe mais); trocado pelo texto no portal da Anatel, que a marca como vigente.
- LINK: resposta do MCom de 2024: o arquivo em orelha2.radiolivre.org saiu do ar (erro do site em 06/12/2026). A afirmação confere com a cópia do buscador (NUP 53125.000306/2024-00, resposta de 11/03/2024); o link fica marcado como fora do ar, com o NUP.
- DATADO: homologação Anatel: a busca foi feita até 16/11/2026 (texto do primeiro commit) e não foi refeita: a base da Anatel não abre daqui.
- Não reconferível daqui: "50 ms" herdado das versões anteriores e a origem na Res. 67/1998; 75 µs só para o áudio da TV analógica; os itens do Mod17 que vêm dos textos internos (GMT+8, cn.pool.ntp.org).

## hardware
Fontes reabertas: esquema V2.5.4 da DEEPELEC (texto do PDF), post de lançamento da DEEPELEC (07/09/2024), post do RTC (09/04/2025), manual Mod17, código PE5PVB.
- OK: peças do esquema: Q1 SI2305, U1 EC8D-01B (botão POWER), U20 TP4056 com R104 de 1,3 kΩ (≈0,92 A pela fórmula do TP4056), resistores de 5,1 kΩ no USB-C, U10 CH340N, U4 MAX97220, U2 TPA6211A1, JK2 PJ-3270 e QA3 WNM2030, reguladores U5/U32/U6 RT9193-33, J7 U.FL, D4 de proteção, divisor de 100 kΩ no ADC2-4 (o GPIO 13), RTC U11 RS4C8010 (compatível com RX8010SJ), teclado U12 XL9555, LED azul e vermelho.
- OK: medidas 142×30×80 mm e 300 g; bateria 3,7 V 5000 mAh (18,5 Wh), ≈350 mA e ≈15 h (dado da DEEPELEC: post de lançamento e manual Mod17).
- OK: faixas e passos (LW 144–513, MW 522–1791 em 9 kHz ou 520–1720 em 10 kHz, SW a partir de 1700 até 27000 kHz em 5 kHz, OIRT em 30 kHz) e pinos (encoder 34/36/39, BAND/BW/MODE 4/25/26, squelch 35, bateria 13, luz 2, IRQ 14, S-meter 27) — código.
- OK: teclado em 0x20, RTC RX8010, sintonizador em 0x64 ou 0x65, leitura do cristal no GPIO 15 com "TEF668X XTAL : 9.216M / 12M" só em depuração — código.
- OK: RTC nas unidades enviadas desde 01/04/2025; instalação por conta própria; firmware mod17 de 05/04/2025 — post do RTC.
- Não reaberto: as fotos de desmontagem no wijnants.info (a busca não devolveu a página; o link responde, pelo verificador); os pinos da tela e do toque (o PDF do esquema não traz as ligações em texto).
- MARCADO (pedido da Fase 2): "cerca de 15 h" passa a dizer que é dado da DEEPELEC, no Início e no Hardware, com o post de lançamento como fonte.
Correções: nenhuma.

## uso (Uso do rádio, Mod17)
Fontes reabertas: manual Mod17, anúncio do Mod16, código PE5PVB v2.00.
- OK: dígitos digitam a frequência; Enter confirma; DX longo inicia o scan; metades da área de sinal (atalhos/menu) e do volume; frequência, barra de passo e faixa abrem o teclado na tela; SQ fica verde e o knob ajusta; larguras de banda de FM (AUTO a 311 kHz) e AM (3/4/6/8 kHz); Arrange stations (Only defrag, Defrag and sort); Auto search com sensibilidade FM 1–15 e AM 1–20 e prioridade Quality/Quantity; DX scan com Exclude/Only, Signal/Off/Correct PI e Stay/Break — manual Mod17.
- OK: dígitos em verde e mudo no 0 curto — anúncio do Mod16. 99 memórias no código-base.
- Marcado (firmware) e não reconferível daqui: DX apagando dígito e alternando frequência/memória (o manual diz só "salvar ou apagar o valor digitado"), cores do sinal e da bateria, Delete stations esvaziando a faixa, a dependência do Rotary adjust squelch, "99 Free".
Correções: nenhuma.

## ajustes (Ajustes do rádio)
Fontes: as mesmas de oficial e mod17 (o conteúdo está em menuspec.py e didatica.py).
- OK: as opções do manual citadas no guia (ver mod17) e as faixas de valores da linha oficial (ver oficial).
- CORRIGIDO: deslocamento do conversor da linha oficial: 0 ou 200 a 2400 MHz (o mesmo erro de "oficial"). O rádio mostra "0", não "Desligado", para o valor sem conversor (gui.cpp desenha String(ConverterSet)).
- CORRIGIDO: no Mod17, o guia dava 0 a 2400 MHz, como a wiki da linha oficial. O manual não dá a faixa; no código-base v2.00 (gui.cpp, FMSETTINGS item 1), depois de 0 o valor pula para 200 MHz. A faixa passa a ser 0 ou 200 a 2400 MHz, com a diferença da wiki anotada.

## computador (Computador e conectividade)
Fontes reabertas: código PE5PVB, README e código do FM-DX Webserver (clone de 06/12/2026), protocolo de memórias do PE5PVB.
- OK: porta USB a 115200 baud em XDRGTK e 19200 em RDS Spy; senha XDRGTK de até 8 caracteres na página de Configurar Wi-Fi, padrão "password"; tef.local (mDNS "tef"); `L`/`l` devolve o logbook; `s`/`S` do protocolo de memórias; XDR-GTK na porta TCP 7373; StationList por UDP 9030/9031; a linha oficial não usa Bluetooth — código.
- OK: FM-DX Webserver com `npm run webserver`, porta 8080 e página /setup; suporte declarado ao TEF668x com o firmware do PE5PVB — código e README do projeto.
- CORRIGIDO: o README do FM-DX Webserver lista Linux, macOS e Windows; o guia dizia "Windows ou Linux".
- Não reaberto: TEF Logger App (exigência da v2.20), limitação do iPhone com o CH340, porta 7376 do repasse do XDR-GTK ao RDS Spy, comandos $time/$name/$reboot do pacote do Mod17.

## problemas (Problemas comuns)
Fontes reabertas: páginas de suporte da DEEPELEC (alto-falante, SQ, conector de antena, clones), código PE5PVB, discussão #885 (cópia de 09/10/2026), manual Mod17.
- OK: alto-falante mudo: PJ-3270, PIN6 e PIN2, EN_MAX97220 e #SHUTDOWN_SPK; SQ pelo knob (Use squelch On, Rotary adjust squelch On); antena: trocar o adaptador IPEX1-SMA ou ressoldar o fio central — DEEPELEC.
- OK: "Tuner: !None!" e a correção de 13/11/2026; combinações ao ligar da linha oficial; padrão de fábrica esvaziando memórias — código.
- OK: relato de USB de unidades antigas que não grava — discussão #885 (lvxc88, 07/12/2025, e 4Hanan, 09/10/2026).
- CORRIGIDO: clones. A DEEPELEC separa a cópia 1:1 do DP-666 (placa V2.5 contra V2.5.3, toque que não funciona, sem antena de Wi-Fi) do SPARKELEC DP-666 (copia o desenho e o nome, sem RTC, hardware antigo, anunciado com capturas copiadas). A página não diz que clones do DP-666 "não recebem atualizações" (isso é dito de um clone do DeepSDR 101); diz só que clones não têm garantia de pós-venda. O mesmo ajuste em hardware ("Clones").
- Não reconferível daqui: o manual V2.0 da Raddy igual ao repositório da SPARKELEC (sem fonte citada na página; a API do GitHub não lista contas de terceiros desta sessão); o mod14 e o ligamento automático (changelog do pacote).

## codigos (Mensagens e códigos da tela)
Fonte: textos do firmware oficial (src/language.h e demais arquivos, v2.20.12) e v2.00.
- OK: todas as mensagens "só da linha oficial" e as "nos dois firmwares" existem no código atual, em inglês e em português (comparação automática, ignorando as quebras de linha).
- CORRIGIDO: "Release button when ready" saiu da linha oficial em 02/02/2025 (commit 8e0c843); lá o aviso é "Please release button". A mensagem continua no código-base v2.00, de onde vem o Mod17.
- Não reconferível daqui: as mensagens só do Mod17 (textos internos do pacote).

## backup (Backup e gravação)
Fontes: código PE5PVB (partitions.csv e histórico, cabeçalho do .ino), página DP-666 da DEEPELEC, manual Mod17.
- OK: o aviso sobre o mapa de partições do código atual (mudou em 16/02/2026; na v2.20.12, nvs 16 KB, firmware 3.776 KB, coredump 64 KB, arquivos 192 KB) — partitions.csv e histórico.
- OK: modo de gravação com BOOT ao ligar — manual Mod17; DEEPELEC_DP_66X — código.
- CORRIGIDO: a compilação pede, além de TFT_eSPI (na versão do PE5PVB, TFT_eSPI_DynamicSpeed), ESP32Time e Hash, também as bibliotecas Time (TimeLib, de volta desde 18/09/2024) e RX8010SJ (desde 16/02/2026), listadas no começo do TEF6686_ESP32.ino.
- Não reconferível daqui: o que o flash.bat do pacote faz (endereços e velocidade) e o mapa de partições dos pacotes analisados.

## comparacao (Comparação com outros rádios TEF)
Fontes reabertas: Blog or Die (as duas comparações), anúncio do ATS125 na Fruugo, página do NXP-NANO na Passion Radio, MediaSpy (The TEF Gang, página 8), artigo de lançamento do Headless TEF Lite (FMDX.org) e o repositório dele no GitHub, language.h do PE5PVB.
- OK: DP-666 sem antena interna de LW/MW; com antena externa, LW e MW do DX-286 são notáveis; os dois são muito bons em FM (78 × 71 emissoras, diferença não significativa) — Blog or Die.
- OK: DX-286 com antena interna de MW, amplificador de antena (AMP ON) e atenuador (ATT); SSB em branco na tabela dos dois — Blog or Die.
- OK: ATS125 com TEF6686 e ESP32, teclado numérico, bateria de 2500 mAh, Bluetooth nos dois sentidos, caixa de liga de alumínio — Fruugo.
- OK: NXP-NANO com TEF6686 e ESP32, ultracompacto, tela IPS de toque; 112,18 € — Passion Radio.
- OK: a versão "com LNA" não compensa, segundo os relatos — MediaSpy (página 8; a citação estava na página 13, que não reabri). Fonte da página 8 acrescentada.
- OK: Headless TEF Lite com 55 × 25 mm, uma entrada de antena AM/FM — FMDX.org.
- CORRIGIDO (precisão): a placa usa STM32F072 e sintonizador TEF668X versão 205; o projeto recomenda o TEF6687 (V205) para ter FMSI e a busca completa de RDS. O guia dizia "STM32 com TEF6687". Fonte do GitHub acrescentada.
- Não reconferível daqui: a chave de antena do DX-286 e a sensibilidade a interferência dentro de casa (a página da thewearify não aparece na busca; o link responde, pelo verificador).

## laboratorio (Laboratório)
Fontes reabertas: datasheets da Espressif (WROOM-32D/32U, WROOM-32E/32UE, WROVER-E/IE, S3-WROOM-1/1U, C5-WROOM-1/1U), código PE5PVB v2.20.12 (pinos, sprites, partitions.csv), wiki do PE5PVB (Installing the software, cópia de 12/11/2026), fm-dx-console, Can I use (Web Serial), web-features (Web Bluetooth), projetos do Wokwi com o FT6206.
- OK: WROOM-32U com 18 × 19,2 × 3,2 mm, 4 MB e NRND; WROOM-32UE com ESP32-D0WD-V3, N4/N8/N16 e pinos 17 a 22 sem conexão; nas versões com PSRAM, o IO16 vai para a PSRAM — Espressif.
- OK: WROVER-IE com 18 × 31,4 × 3,3 mm, até 16 MB de flash e 8 MB de PSRAM; os pinos onde ficariam o IO16 e o IO17 aparecem como NC — Espressif.
- OK: S3-WROOM-1U com 18 × 19,2 × 3,2 mm, 41 pinos, até 16 MB de flash e 16 MB de PSRAM, 10 canais no ADC1, USB nativo — Espressif.
- OK: C5-WROOM-1U com 18 × 21,2 × 3,3 mm, núcleo único, Wi-Fi 6 em 2,4 e 5 GHz, Bluetooth só LE, até 32 MB de flash, até 22 GPIOs — Espressif.
- OK: área do programa de 3.776 KB e de arquivos de 192 KB (partitions.csv); maior sprite é o da frequência, 200 × 50; pinos da tela 5/17/16 e toque 32; GPIO 12 livre — código e wiki.
- OK: SPI da tela a 7,5 MHz e baixar se houver ruído perto de 90 MHz — wiki do PE5PVB.
- OK: Wokwi com tela de toque capacitiva FT6206; fm-dx-console fala com o fm-dx-webserver; Web Bluetooth no Chrome e no Edge, não no Safari nem no iOS.
- CORRIGIDO: Web Serial também funciona nas versões novas do Firefox (151) e do Chrome do Android (158), segundo o Can I use (consulta de 06/12/2026). O guia dizia só "Chrome e Edge do computador". Fonte acrescentada.
- Não reaberto: QEMU e SPI (fórum), USB-serial e MFi no iPhone (fóruns da Apple), documentação do Claude Code (MCP e modo não interativo).

## fontes (Fontes e links)
- Links da Fase 0: 8 quebrados.
  - Portaria 290 (repositório do MCTIC): trocado pelo portal da Anatel.
  - Resposta do MCom (orelha2): marcado como fora do ar, com o NUP no texto.
  - pl.fmdx.org/?p=13425: trocado pelo language.h do PE5PVB.
  - Glossário do RDS Forum: sem substituto encontrado; marcado como fora do ar (códigos e computador).
  - NXP TEF668X: a página mudou de endereço; trocado pelo novo, conferido.
  - NXP PCA9555 (PDF): trocado pela página do produto, que leva ao datasheet (Rev. 10), conferida.
  - analog.com MAX97220 (dois links): os endereços existem (aparecem na busca); o site não respondeu ao verificador a tempo. Mantidos.
- O verificador agora separa os links já marcados como fora do ar.

## index (Início)
Fontes: as mesmas de firmwares e hardware.
- OK: TEF6686, ESP32-WROOM-32U, tela IPS de 2,8" e 320 × 240 com toque, faixas, 5000 mAh e cerca de 15 h (dado da DEEPELEC), USB-C, SMA e Wi-Fi; versões cobertas (2.00.15 Mod17 de 05/04/2025, v2.20.8 de 21/02/2026, v2.20.12 de 13/11/2026).
Correções: nenhuma.

## primeiros-passos (Primeiros passos, página nova da Fase 3)
Fonte: manual Megatron Mod17 V1.1 (o PDF é uma imagem; o texto foi lido por OCR das páginas 4, 5 e 15).
- OK: carga pela USB-C com 5 V e 1 A ou mais, no máximo 5 W, sem carga rápida, de preferência desligado; LED vermelho carregando e verde carregado (página 15).
- OK: chave geral (Main Switch) desliga a bateria em OFF, para longos períodos sem uso; POWER com toque curto liga e desliga (página 5).
- OK: BAND troca LW/MW/SW/FML (OIRT)/FM; TUNING gira a frequência, toque curto troca o passo, toque longo trava; teclado com Enter para confirmar; MODE longo abre o menu; guardar memória com MODE até MEM, knob, posição (vermelho ocupado, verde livre) e knob de novo (página 5).
- OK: antena telescópica com SMA (páginas 4 e 15). Sem antena interna para LW e MW: Blog or Die, já conferido em Comparação.
- Os três ajustes para o Brasil repetem Configuração para o Brasil, já conferida.

## glossario (Glossário, página nova da Fase 3)
- Cada definição repete o que outra página do guia já diz, com as mesmas fontes (já conferidas acima): RDS, PI, PS, RT e PTY (Ato 8.104 e Códigos da tela), faixas (manual Mod17), desênfase (BS.450-3), U.FL (Hardware), LNA (MediaSpy), Megatron e linha oficial (Megatron × oficial), XDR-GTK e FM-DX Webserver (Computador), RTC (DEEPELEC), NTP (NTP.br).
- 24/12/2026, com a v3.0, 17 termos novos. SSB, SAM, CW, NFM, RDS2, EiBi e FMSI na volta 1; VHF, espectro, portadora, RTTY e PSK, PX, logbook, DX scan, MPX, multipercurso e encoder depois. Repetem Uso da linha oficial, Computador e Brasil, menos dois pontos com fonte própria: VHF de 30 a 300 MHz (UIT V.431-9, 10/2025) e a portadora suprimida no SSB (classe J do Apêndice 1 do Regulamento de Radiocomunicações da UIT; a UIT BS.640-3 descreve o receptor que a refaz).

## Fase 5 (Comparação e Uso do rádio, 06/12/2026)
- Tabela lado a lado: DP-666 (manual Mod17 e SWLing Post, que diz que ele não faz SSB); DX-286 (Blog or Die, SWLing Post, Newegg e Desertcart: TEF6686, LCD, 18650, antena interna de MW, chave de antena, atenuador e chave de amplificador); ATS125 (Fruugo: ESP32-WROOM-32U, 2,4" resistiva, 2500 mAh, antena telescópica e entrada de 3,5 mm, Bluetooth nos dois sentidos); NXP-NANO (Passion Radio: 2,4" IPS de toque, 2000 mAh); Headless TEF Lite (GitHub do FMDX.org: STM32F072, TEF668X versão 205, uma entrada AM/FM, sintonizador USB).
- CONFIRMADO: a chave de antena do DX-286 (título do anúncio da Newegg), que antes não tinha sido reconferida.
- Preços: vistos nos resultados de busca e nas páginas das lojas em 06/12/2026; algumas páginas vieram de cópia do buscador, sem data, por isso a página avisa que podem estar desatualizados. O do Headless TEF Lite ficou "a verificar".
- Vídeos: título, idioma e, quando havia, a data vieram do resultado de busca; o conteúdo dos vídeos não foi conferido, e a página diz isso.
- Links da NXP: os endereços novos abriram num navegador em 06/12/2026, mas o verificador no CI recebeu 404 na mesma noite. O site da NXP responde 404 a programas; o verificador passou a contar o 404 de nxp.com como recusa a robôs (`ROBO_404` em `scripts/verificar.py`).

## Fase 6 — pendências reabertas (07/12/2026)

Fontes reabertas: SWLing Post (post de 19/03/2025 sobre o DX-286 e os comentários), fórum RadioReference (dois tópicos sobre o DX-286), Blog or Die (DX-286 e ruído local), artigo de lançamento do Headless TEF Lite e newsletter de julho e agosto de 2025 do FMDX.org, post de Guido Schotmans no wijnants.info (04/08/2025), manual V2.0 da Raddy (PDF).

- CONFIRMADO (relato de usuário): DX-286 sensível a interferência dentro de casa. Comentário de 23/09/2026 no SWLing Post: em MW, a antena telescópica pega muito ruído de aparelhos da casa, e a tela gera um chiado que some ao apagá-la. Um usuário do RadioReference também relata MW melhor ao ar livre. Acrescentado à tabela de Comparação, com a fonte.
- DATADO: Headless TEF Lite, cerca de € 50 mais frete, preço previsto no artigo de lançamento (21/05/2025). A newsletter de 21/09/2025 confirma a venda pela DXC.cz, com IVA incluído. A página da loja não foi aberta (link de outro site, fora do que esta sessão abre), então o preço atual continua sem conferência.
- CONFIRMADO: post do wijnants.info: autor, data (04/08/2025, atualizado em 12/08/2025), quatro fotos do rádio aberto, erro do encoder ao ligar e a solução com uma peça de plástico isolante. A revisão Mini6686-V2.5.3 não aparece no texto, só pode vir das fotos, que não foram reabertas.
- PARCIAL: manual V2.0 da Raddy: o PDF é o "Product Manual V2.0", para o firmware 2.20 do PE5PVB, sem nome de fabricante, com links para os repositórios do PE5PVB e do flyoob. A busca não achou o repositório da SPARKELEC, então a afirmação de que os dois são iguais continua sem reconferência. O link do PDF entrou em Problemas comuns.
- Sem mudança: pacote do Mod17 (o .rar não abre daqui) e homologação da Anatel (a base da Anatel não abre daqui).

## 24/12/2026: a v3.0.0 da linha oficial

Fonte: código PE5PVB/TEF6686_ESP32 na tag v300 (commit b44eed0, `VERSION "v3.0.0"`), comparado com a v2.20.12 (544ce43);
notas do lançamento (página da release v300, 23/12/2026); Radio World (23/12/2026); SWLing Post (dezembro de 2026).

- CORRIGIDO: SSB. O guia dizia que nenhum rádio TEF faz; a v3.0 recebe USB, LSB, CW, RTTY, PSK31, SAM e NFM (TEF668X.cpp,
  DemodNames; SAM e o filtro de tom existem nos sintonizadores V102 e V205, e o do DP-666 é V102).
- CORRIGIDO: faixas (constants.h: LW desde 5 kHz, SW até 32766 kHz, VHF de 108 a 327,1 MHz, FM de 46 a 327,1 MHz).
- CORRIGIDO: FMSI. A v3.0 liga a melhoria em todos os chips (notas do lançamento; `ShowTunerInfo`), e com ela ligada o
  limiar de separação estéreo não age (`setStereoLevel`). A busca completa de RDS continua só na versão 205.
- CORRIGIDO: menus (gui.cpp): Região, Rodar ecrã, Calibração do toque, Velocidade SPI, Sobre e Jogos mudaram de lugar;
  entraram Squelch PI, Comutação EON TA, Mostrar RT bruto, Baixar horário EiBi, squelch fixo e editor de temas.
- CORRIGIDO: partições (partitions.csv: nvs 16 KB, app 3776 KB em 0x10000, spiffs 256 KB em 0x3C0000, sem coredump).
- NOVO: teclado físico na linha oficial, que o guia não descrevia (`BandChoice` e a leitura do XL9555 no .ino).
- NOVO: compilação pronta para o DP-66X (notas do lançamento; ambiente `dp666` no platformio.ini).
- OK: combinações ao ligar, toque longo de 1 s, BAND por 2,5 s, comandos do cabo e portas de rede: iguais aos da v2.20.12.
- SEM CONFERÊNCIA: o nome dos arquivos da release (a página não os mostrou), a gravação e a recepção num DP-666.
- CORRIGIDO no mesmo dia: a Resolução Anatel 697/2018 (faixas de radioamador) foi revogada pela 759/2023 (portal da Anatel). Valem o PDFF e o
  Ato 926/2024, com os mesmos limites (Antena Ativa); o Ato 3.448/2026 trata de provas e operação (Anatel).
- Emissoras brasileiras em ondas curtas: SWLing Post (16/11/2025) e a lista B-26 do ShortwaveHQ (aberta em 24/12/2026).
- Observatório Nacional em 10 MHz: Shortwave DXer (2014) e a lista B-26; a página do ON não informa a frequência.
- Brasil: canais PX na antiga Resolução 444/2006 (revogada); faixa aérea
  na Wikipedia; PDFF em vigor: Resolução 789/2026, publicada em 13/07/2026 (Teletime).

## 25/12/2026: antenas (página nova) e "Preciso modificar o rádio?"

- DP-666 sem antena interna, SMA fêmea, telescópica de 29½ polegadas (75 cm), YouLoop e Terk AM Advantage em MW, volta de 50 pés (15 m) em SW: SWLing Post, março de 2026.
- Fio de 45 pés (14 m) contra a telescópica no DX-286, 20 contra 8 emissoras: SWLing Post, outubro de 2025. O autor avisa que havia aparelhos ligados por perto, e o texto diz "cômodo cheio de aparelhos".
- Mini-whip PA0RDT e MLA-30+ por faixa: SWLing Post, Don Moore, parte 1. Aro de 25 m sobrecarregado e 12 m resolvendo: parte 2. Nenhum dos dois testes usou o DP-666, e a página diz isso.
- YouLoop: 10 kHz a 30 MHz, até 300 MHz como dipolo dobrado, e o aviso de que a maioria dos rádios de terceiros não tem sensibilidade para ele: Airspy. O diâmetro de cerca de 60 cm vem da loja do RTL-SDR Blog.
- Medidas: calculadas (75 ÷ MHz para um quarto de onda; 143 ÷ MHz para o dipolo inteiro, a fórmula 468/f em pés). A OneSDR dá 76 cm e de 132 a 162 cm para o FM.
- Yagi: até cerca de 6 dB (3 elementos) e de 8 a 9 dB (5 elementos) acima do dipolo: Silicon Chip. Direção e nulos do dipolo deitado, e cerca de 5 dB a mais da Yagi: L. B. Cebik. Recepção em volta quando em pé, e a perda quando a posição não combina com a da emissora: NeoTeo. (A página do FMDX.org usada primeiro respondeu 404 ao verificador.)
- SMA fêmea com RP-SMA macho não faz contato: Oscar Liang e a página SMA da Wikipedia.
- Segurança: 3 m da rede, sem chuva, vento ou raios e fora do padrão de energia: Cemig, na Agência Minas. Desconectar antes da tempestade e não mexer no cabo durante os trovões: Canal Rural, com a orientação da Defesa Civil. O diodo D4 da entrada, só contra estática: esquema V2.5.3.
- A figura "Qual antena serve para cada faixa" é um resumo dessas fontes, não uma medição. A legenda diz isso.
- As nove ilustrações são próprias, desenhadas em código (`site/antenas.py` e `site/isometrico.py`). O rádio é um portátil genérico, que não reproduz o DP-666. Só as medidas da telescópica estão em escala; casa, móveis e aros são ilustrativos.
- "Preciso modificar o rádio?": lido no código da v3.0.0. `hasSAM()` e `hasToneFilter()` valem para os patches 102 e 205; `setSSBAGC()` só tem efeito no 205; `fullsearchrds` pede o 205; o patch é carregado a cada partida.
