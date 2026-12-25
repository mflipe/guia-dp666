"""Glossário do guia, nos dois idiomas lado a lado (para não sair de sincronia).

Cada termo: o id (vira a âncora #glossario--id), e para cada idioma o nome, a expressão que acha o termo no texto das
outras páginas e a definição, em Markdown curto, com links para a página do guia que explica mais. As definições só
dizem o que o guia já diz, com as mesmas fontes (listadas no fim de site/docs/glossario.md).

ligar(html, rota, idioma) liga a primeira vez que cada termo aparece no texto de uma página ao glossário: só em texto
corrido (parágrafos, itens de lista, células e definições), nunca em títulos, links, código, desenhos, nomes de opção em
negrito, etiquetas ou na primeira coluna das tabelas (os nomes: de opções, de mensagens da tela, de rádios), e nunca
quando o termo é sozinho o conteúdo do trecho (aí não seria uma palavra no meio de uma
frase, e o link ficaria pequeno demais para o toque).
"""
import html as _html
import re

import markdown

# (id, {"pt": (nome, expressão, definição), "en": (...)})
TERMOS = [
    ("rds", {
        "pt": ("RDS", r"(?<![\w-])RDS(?![\w-]| Spy)",
               "Radio Data System: dados digitais que a emissora de FM manda junto com o áudio, como o nome, um texto, "
               "o tipo de programa, a hora e outras frequências da mesma rede. No Brasil, segue o modelo europeu. "
               "Veja [Configuração para o Brasil](brasil.md)."),
        "en": ("RDS", r"(?<![\w-])RDS(?![\w-]| Spy)",
               "Radio Data System: digital data an FM station sends along with the audio, such as its name, a text, "
               "the programme type, the time and other frequencies of the same network. Brazil follows the European "
               "model. See [Setup for Brazil](brasil.md)."),
    }),
    ("rbds", {
        "pt": ("RBDS", r"(?<![\w-])RBDS(?![\w-])",
               "A versão americana do RDS, com outra tabela de tipos de programa. No rádio, é a opção Region USA."),
        "en": ("RBDS", r"(?<![\w-])RBDS(?![\w-])",
               "The American version of RDS, with a different programme type table. On the radio it is the Region "
               "USA option."),
    }),
    ("pi", {
        "pt": ("PI", r"(?<![\w-])PI(?![\w-])",
               "O código de identificação da emissora no RDS, com 16 bits. No Brasil, é distribuído pela Anatel ou por "
               "entidade credenciada. [Códigos da tela](codigos.md) reconhece um código PI."),
        "en": ("PI", r"(?<![\w-])PI(?![\w-])",
               "The station's identification code in RDS, 16 bits long. In Brazil it is assigned by Anatel or an "
               "accredited body. [Screen messages and codes](codigos.md) recognises a PI code."),
    }),
    ("ps", {
        "pt": ("PS", r"(?<![\w-])PS(?![\w-])", "O nome da emissora no RDS, com até 8 caracteres."),
        "en": ("PS", r"(?<![\w-])PS(?![\w-])", "The station name in RDS, up to 8 characters."),
    }),
    ("rt", {
        "pt": ("RT (RadioText)", r"(?<![\w-])(?:RadioText|RT)(?![\w+-])",
               "O texto livre da emissora no RDS, com até 64 caracteres, como o nome da música."),
        "en": ("RT (RadioText)", r"(?<![\w-])(?:RadioText|RT)(?![\w+-])",
               "The station's free text in RDS, up to 64 characters, such as the song title."),
    }),
    ("pty", {
        "pt": ("PTY", r"(?<![\w-])PTY(?![\w-])",
               "O tipo de programa no RDS (notícias, esporte, música), escolhido numa tabela de até 31 tipos."),
        "en": ("PTY", r"(?<![\w-])PTY(?![\w-])",
               "The programme type in RDS (news, sport, music), picked from a table of up to 31 types."),
    }),
    ("af", {
        "pt": ("AF", r"(?<![\w-])AF(?![\w-])",
               "Frequências alternativas: a lista, mandada pelo RDS, das outras frequências da mesma rede. Com AF "
               "ligado, o rádio pode trocar sozinho para a que chega melhor."),
        "en": ("AF", r"(?<![\w-])AF(?![\w-])",
               "Alternative frequencies: the list, sent over RDS, of the other frequencies of the same network. With "
               "AF on, the radio may switch by itself to the one that comes in best."),
    }),
    ("fm-estendido", {
        "pt": ("FM estendido (eFM)", r"(?<![\w-])(?:FM estendido|eFM)(?![\w-])",
               "A faixa de 76,1 a 87,3 MHz, com emissoras no Brasil desde 2021. Para ouvi-la, a borda baixa da faixa "
               "de FM precisa ir a 76,1 MHz. Veja [Configuração para o Brasil](brasil.md)."),
        "en": ("Extended FM (eFM)", r"(?<![\w-])(?:extended FM|eFM)(?![\w-])",
               "The 76.1 to 87.3 MHz band, with stations in Brazil since 2021. To hear it, the low edge of the FM "
               "band must go down to 76.1 MHz. See [Setup for Brazil](brasil.md)."),
    }),
    ("oirt", {
        "pt": ("OIRT (FML)", r"(?<![\w-])OIRT(?![\w-])",
               "A faixa de FM baixa usada no Leste Europeu, que o rádio sintoniza em passos de 30 kHz."),
        "en": ("OIRT (FML)", r"(?<![\w-])OIRT(?![\w-])",
               "The low FM band used in Eastern Europe, which the radio tunes in 30 kHz steps."),
    }),
    ("lw", {
        "pt": ("LW (ondas longas)", r"(?<![\w-])LW(?![\w-])", "Ondas longas: no DP-666, de 144 a 513 kHz."),
        "en": ("LW (long wave)", r"(?<![\w-])LW(?![\w-])", "Long wave: on the DP-666, 144 to 513 kHz."),
    }),
    ("mw", {
        "pt": ("MW (ondas médias)", r"(?<![\w-])MW(?![\w-])",
               "Ondas médias, a faixa do AM: no DP-666, de 522 a 1791 kHz em passos de 9 kHz, ou de 520 a 1720 kHz "
               "em passos de 10 kHz, a grade usada no Brasil."),
        "en": ("MW (medium wave)", r"(?<![\w-])MW(?![\w-])",
               "Medium wave, the AM band: on the DP-666, 522 to 1791 kHz in 9 kHz steps, or 520 to 1720 kHz in "
               "10 kHz steps, the grid used in Brazil."),
    }),
    ("sw", {
        "pt": ("SW (ondas curtas)", r"(?<![\w-])SW(?![\w-])",
               "Ondas curtas: no DP-666, de 1700 a 27000 kHz, em passos de 5 kHz."),
        "en": ("SW (shortwave)", r"(?<![\w-])SW(?![\w-])",
               "Shortwave: on the DP-666, 1700 to 27000 kHz, in 5 kHz steps."),
    }),
    ("dx", {
        "pt": ("DX", r"(?<![\w-])DX(?![\w-])",
               "Ouvir emissoras distantes ou fracas. FM-DX é o DX na faixa de FM, muitas vezes com o rádio ligado ao "
               "computador. Não confunda com a tecla DX do teclado do rádio."),
        "en": ("DX", r"(?<![\w-])DX(?![\w-])",
               "Listening to distant or weak stations. FM-DX is DX on the FM band, often with the radio connected to a "
               "computer. Not to be confused with the DX key on the radio's keypad."),
    }),
    ("squelch", {
        "pt": ("Squelch (SQ)", r"(?<![\w-])squelch(?![\w-])",
               "Silencia o áudio quando o sinal fica abaixo de um nível, para não ouvir chiado entre emissoras. No "
               "rádio, a roda SQL ajusta esse nível."),
        "en": ("Squelch (SQ)", r"(?<![\w-])squelch(?![\w-])",
               "Mutes the audio when the signal drops below a level, so you don't hear hiss between stations. On the "
               "radio, the SQL wheel sets that level."),
    }),
    ("desenfase", {
        "pt": ("Desênfase (deemphasis)", r"(?<![\w-])desênfase(?![\w-])",
               "O corte de agudos que o receptor faz para desfazer o reforço de agudos da transmissão de FM e reduzir o "
               "chiado. O Brasil usa 50 µs."),
        "en": ("De-emphasis", r"(?<![\w-])de-?emphasis(?![\w-])",
               "The treble cut the receiver applies to undo the treble boost of the FM transmission and reduce hiss. "
               "Brazil uses 50 µs."),
    }),
    ("largura-de-banda", {
        "pt": ("Largura de banda (BW)", r"(?<![\w-])largura de banda(?![\w-])",
               "Quanto do sinal em volta da frequência o rádio deixa passar. Mais estreita corta a interferência de "
               "emissoras vizinhas; mais larga dá mais qualidade. O botão BW troca a largura."),
        "en": ("Bandwidth (BW)", r"(?<![\w-])bandwidth(?![\w-])",
               "How much of the signal around the frequency the radio lets through. Narrower cuts interference from "
               "neighbouring stations; wider gives better quality. The BW button changes it."),
    }),
    ("agc", {
        "pt": ("AGC", r"(?<![\w-])AGC(?![\w-])",
               "Controle automático de ganho: reduz a amplificação na entrada quando o sinal é forte, para o rádio não "
               "saturar. Um valor mais alto deixa o rádio mais sensível."),
        "en": ("AGC", r"(?<![\w-])AGC(?![\w-])",
               "Automatic gain control: reduces the input amplification when the signal is strong, so the radio "
               "doesn't overload. A higher value makes the radio more sensitive."),
    }),
    ("lna", {
        "pt": ("LNA", r"(?<![\w-])LNA(?![\w-])",
               "Amplificador de baixo ruído, logo depois da antena. Nos rádios com TEF6686 em caixa metálica, os "
               "relatos dizem que a versão com LNA não compensa o preço extra."),
        "en": ("LNA", r"(?<![\w-])LNA(?![\w-])",
               "Low-noise amplifier, right after the antenna. On TEF6686 radios in metal cases, reports say the LNA "
               "version is not worth the extra cost."),
    }),
    ("dbuv", {
        "pt": ("dBµV", r"(?<![\w-])dBµV(?![\w-])",
               "Unidade do nível de sinal na antena, em decibéis acima de 1 microvolt. É a unidade do medidor de sinal "
               "e de vários ajustes."),
        "en": ("dBµV", r"(?<![\w-])dBµV(?![\w-])",
               "Unit of the signal level at the antenna, in decibels above 1 microvolt. It is the unit of the signal "
               "meter and of several settings."),
    }),
    ("u-fl", {
        "pt": ("U.FL (IPEX)", r"(?<![\w-])(?:U\.FL|IPEX)(?![\w-])",
               "Um conector de antena bem pequeno, de encaixe. No DP-666, o cabinho que vem do conector SMA chega à "
               "placa num U.FL, que aguenta cerca de 30 encaixes. Veja [Hardware](hardware.md)."),
        "en": ("U.FL (IPEX)", r"(?<![\w-])(?:U\.FL|IPEX)(?![\w-])",
               "A very small push-on antenna connector. On the DP-666, the short cable from the SMA connector reaches "
               "the board at a U.FL, which lasts about 30 matings. See [Hardware](hardware.md)."),
    }),
    ("tef6686", {
        "pt": ("TEF6686", r"(?<![\w-])TEF6686(?![\w-])",
               "O sintonizador da NXP, feito para rádios de carro, que recebe e processa o sinal no DP-666. Veja "
               "[Hardware](hardware.md)."),
        "en": ("TEF6686", r"(?<![\w-])TEF6686(?![\w-])",
               "NXP's tuner chip, made for car radios, that receives and processes the signal in the DP-666. See "
               "[Hardware](hardware.md)."),
    }),
    ("esp32", {
        "pt": ("ESP32", r"(?<![\w-])ESP32(?![\w-])",
               "O processador da Espressif que cuida da tela, dos botões, do Wi-Fi e da conversa com o computador. "
               "Quem recebe e processa o sinal é o TEF6686."),
        "en": ("ESP32", r"(?<![\w-])ESP32(?![\w-])",
               "Espressif's processor that handles the screen, buttons, Wi-Fi and the link to the computer. Receiving "
               "and processing the signal is the TEF6686's job."),
    }),
    ("firmware", {
        "pt": ("Firmware", r"(?<![\w-])firmware(?![\w-])",
               "O programa gravado no ESP32. O DP-666 tem duas linhas: o Megatron e a linha oficial. Veja "
               "[Megatron × oficial](firmwares.md)."),
        "en": ("Firmware", r"(?<![\w-])firmware(?![\w-])",
               "The program stored in the ESP32. The DP-666 has two lines: Megatron and the official firmware. See "
               "[Megatron vs. official](firmwares.md)."),
    }),
    ("megatron", {
        "pt": ("Megatron", r"(?<![\w-])Megatron(?![\w-])",
               "Firmware de terceiros, de código fechado, focado no toque na tela, construído sobre o código do PE5PVB "
               "da época da v2.00. O Mod17, de 05/04/2025, é a versão que o guia cobre."),
        "en": ("Megatron", r"(?<![\w-])Megatron(?![\w-])",
               "Third-party, closed-source firmware focused on the touch screen, built on the PE5PVB code from the "
               "v2.00 era. Mod17, from April 5, 2025, is the version this guide covers."),
    }),
    ("linha-oficial", {
        "pt": ("Linha oficial (PE5PVB)", r"(?<![\w-])linha oficial(?![\w-])",
               "O firmware de código aberto TEF6686_ESP32, de Sjef Verhoeven (PE5PVB), sob a licença GPLv3, com "
               "suporte ao DP-666 e menus em português. Veja [Uso da linha oficial](oficial.md)."),
        "en": ("Official firmware (PE5PVB)", r"(?<![\w-])official (?:firmware|line)(?![\w-])",
               "The open-source TEF6686_ESP32 firmware by Sjef Verhoeven (PE5PVB), under the GPLv3, with DP-666 "
               "support and menus in Portuguese. See [Using the official firmware](oficial.md)."),
    }),
    ("ch340", {
        "pt": ("CH340", r"(?<![\w-])CH340N?(?![\w-])",
               "O chip que transforma a USB-C numa porta serial: é por ele que o computador grava o firmware e fala "
               "com o rádio. Veja [Computador e conectividade](computador.md)."),
        "en": ("CH340", r"(?<![\w-])CH340N?(?![\w-])",
               "The chip that turns the USB-C port into a serial port: the computer uses it to flash the firmware and "
               "talk to the radio. See [Computer and connectivity](computador.md)."),
    }),
    ("xdr-gtk", {
        "pt": ("XDR-GTK", r"(?<![\w-])XDR-GTK(?![\w-])",
               "Programa de computador que controla o rádio e mostra sinal e RDS, pelo cabo ou pela rede (porta TCP "
               "7373). Veja [Computador e conectividade](computador.md)."),
        "en": ("XDR-GTK", r"(?<![\w-])XDR-GTK(?![\w-])",
               "A computer program that controls the radio and shows signal and RDS, over the cable or the network "
               "(TCP port 7373). See [Computer and connectivity](computador.md)."),
    }),
    ("fm-dx-webserver", {
        "pt": ("FM-DX Webserver", r"(?<![\w-])(?:FM-DX Webserver|fm-dx-webserver)(?![\w-])",
               "Servidor que põe o rádio no navegador: outras pessoas sintonizam e ouvem pela internet. Veja "
               "[Computador e conectividade](computador.md)."),
        "en": ("FM-DX Webserver", r"(?<![\w-])(?:FM-DX Webserver|fm-dx-webserver)(?![\w-])",
               "A server that puts the radio in a web browser: other people tune and listen over the internet. See "
               "[Computer and connectivity](computador.md)."),
    }),
    ("rtc", {
        "pt": ("RTC", r"(?<![\w-])RTC(?![\w-])",
               "Relógio de tempo real: um chip que guarda a hora com o rádio desligado. As unidades enviadas desde "
               "01/04/2025 têm um. Veja [Hardware](hardware.md)."),
        "en": ("RTC", r"(?<![\w-])RTC(?![\w-])",
               "Real-time clock: a chip that keeps the time while the radio is off. Units shipped since April 1, 2025 "
               "have one. See [Hardware](hardware.md)."),
    }),
    ("ntp", {
        "pt": ("NTP", r"(?<![\w-])NTP(?![\w-])",
               "O protocolo que acerta a hora pela internet. No Brasil, o NTP.br tem servidores como a.st1.ntp.br."),
        "en": ("NTP", r"(?<![\w-])NTP(?![\w-])",
               "The protocol that sets the time over the internet. In Brazil, NTP.br runs servers such as "
               "a.st1.ntp.br."),
    }),
    ("esptool", {
        "pt": ("esptool", r"(?<![\w-])esptool(?![\w-])",
               "A ferramenta da Espressif que lê e grava o flash do ESP32: serve para o backup completo e para gravar "
               "firmware. Veja [Backup e gravação](backup.md)."),
        "en": ("esptool", r"(?<![\w-])esptool(?![\w-])",
               "Espressif's tool that reads and writes the ESP32's flash: used for the full backup and for flashing "
               "firmware. See [Backup and flashing](backup.md)."),
    }),
    ("ssb", {
        "pt": ("SSB (USB e LSB)", r"(?<![\w-])SSB(?![\w-])",
               "Um jeito econômico de transmitir voz, usado por radioamadores, navios e aviões em ondas curtas: vai só um lado do sinal. USB é o lado de cima, LSB o de baixo. Num rádio comum, a voz sai embolada. No DP-666, precisa da linha oficial v3.0."),
        "en": ("SSB (USB and LSB)", r"(?<![\w-])SSB(?![\w-])",
               "An economical way to transmit voice, used by amateur radio, ships and aircraft on shortwave: only one side of the signal is sent. USB is the upper side, LSB the lower one. On an ordinary radio the voice comes out garbled. On the DP-666, it needs the official firmware v3.0."),
    }),
    ("sam", {
        "pt": ("SAM (AM síncrono)", r"(?<![\w-])SAM(?![\w-])",
               "Recepção de AM em que o rádio acompanha a portadora da emissora. Distorce menos quando o sinal sobe e desce, comum à noite em ondas curtas."),
        "en": ("SAM (synchronous AM)", r"(?<![\w-])SAM(?![\w-])",
               "AM reception in which the radio follows the station’s carrier. It distorts less when the signal rises and falls, which is common at night on shortwave."),
    }),
    ("cw", {
        "pt": ("CW", r"(?<![\w-])CW(?![\w-])",
               "O código Morse no rádio: a portadora liga e desliga. É um dos modos dos radioamadores."),
        "en": ("CW", r"(?<![\w-])CW(?![\w-])",
               "Morse code on the radio: the carrier turns on and off. It is one of the amateur radio modes."),
    }),
    ("nfm", {
        "pt": ("NFM (FM estreito)", r"(?<![\w-])NFM(?![\w-])",
               "FM com canal estreito, para voz: radioamadores em VHF, serviços e parte da faixa do cidadão. O FM das emissoras é o largo."),
        "en": ("NFM (narrow FM)", r"(?<![\w-])NFM(?![\w-])",
               "FM with a narrow channel, for voice: amateur radio on VHF, services and part of the citizens band. Broadcast stations use wide FM."),
    }),
    ("rds2", {
        "pt": ("RDS2", r"(?<![\w-])RDS2(?![\w-])",
               "A evolução do RDS, com mais dados. Permite mandar o logo da emissora, que a linha oficial v3.0 mostra na tela."),
        "en": ("RDS2", r"(?<![\w-])RDS2(?![\w-])",
               "The evolution of RDS, with more data. It can carry the station’s logo, which the official firmware v3.0 shows on the screen."),
    }),
    ("eibi", {
        "pt": ("EiBi", r"(?<![\w-])EiBi(?![\w-])",
               "Tabela pública de horários das emissoras de ondas longas, médias e curtas, mantida por Eike Bierwirth. A linha oficial v3.0 baixa essa tabela e mostra quem está no ar."),
        "en": ("EiBi", r"(?<![\w-])EiBi(?![\w-])",
               "A public schedule of longwave, medium wave and shortwave stations, kept by Eike Bierwirth. The official firmware v3.0 downloads it and shows who is on the air."),
    }),
    ("fmsi", {
        "pt": ("FMSI", r"(?<![\w-])FMSI(?![\w-])",
               "Recurso do sintonizador que reduz o estéreo por partes do som quando o sinal enfraquece, em vez de passar tudo para mono. No DP-666, funciona a partir da linha oficial v3.0."),
        "en": ("FMSI", r"(?<![\w-])FMSI(?![\w-])",
               "A tuner feature that reduces stereo in parts of the sound when the signal weakens, instead of turning everything to mono. On the DP-666, it works from the official firmware v3.0 on."),
    }),
    ("vhf", {
        "pt": ("VHF", r"(?<![\w-])VHF(?![\w-])",
               "A parte do rádio de 30 a 300 MHz, onde já fica o FM comum. No DP-666, o nome indica a faixa que a linha oficial v3.0 acrescentou, de 108 a 327 MHz, com aviação, radioamadores e outros serviços. Veja [VHF](#oficial--vhf-v30)."),
        "en": ("VHF", r"(?<![\w-])VHF(?![\w-])",
               "The part of the radio spectrum from 30 to 300 MHz, where ordinary FM already sits. On the DP-666, the name means the band that the official firmware v3.0 added, from 108 to 327 MHz, with aviation, amateur radio and other services. See [VHF](#oficial--vhf-v30)."),
    }),
    ("espectro", {
        "pt": ("Espectro", r"(?<![\w-])[Ee]spectro(?![\w-])",
               "Um gráfico da faixa inteira, com a força do sinal em cada frequência: cada pico é uma emissora. Mostra onde há sinal sem girar o knob. A linha oficial v3.0 desenha na tela do rádio; o XDR-GTK, no computador. Veja [Espectro](#oficial--espectro-v30)."),
        "en": ("Spectrum", r"(?<![\w-])[Ss]pectrum(?![\w-])",
               "A graph of the whole band, with the signal strength at each frequency: each peak is a station. It shows where there is a signal without turning the knob. The official firmware v3.0 draws it on the radio’s screen; XDR-GTK, on the computer. See [Spectrum](#oficial--spectrum-v30)."),
    }),
    ("portadora", {
        "pt": ("Portadora", r"(?<![\w-])portadora(?![\w-])",
               "A onda de rádio que leva o som da emissora. No AM comum, ela está no ar mesmo quando ninguém fala; no SSB, não é transmitida, e por isso o rádio precisa refazê-la para a voz ficar natural."),
        "en": ("Carrier", r"(?<![\w-])carrier(?![\w-])",
               "The radio wave that carries the station’s sound. In ordinary AM it is on the air even when nobody speaks; in SSB it is not transmitted, so the radio has to recreate it for the voice to sound natural."),
    }),
    ("rtty-psk", {
        "pt": ("RTTY e PSK", r"(?<![\w-])(?:RTTY|PSK31|PSK)(?![\w-])",
               "Textos digitais de radioamadores. No alto-falante são só tons; a linha oficial v3.0 mostra as letras na tela. Veja [Modos e filtros](#oficial--modos-e-filtros)."),
        "en": ("RTTY and PSK", r"(?<![\w-])(?:RTTY|PSK31|PSK)(?![\w-])",
               "Digital text from amateur radio. From the speaker it is only tones; the official firmware v3.0 shows the letters on the screen. See [Modes and filters](#oficial--modes-and-filters)."),
    }),
    ("px", {
        "pt": ("PX (faixa do cidadão)", r"(?<![\w-])(?:PX|[Ff]aixa do cidadão)(?![\w-])",
               "Rádio de voz em ondas curtas, de 26,960 a 27,860 MHz. O canal 19, das estradas, fica em 27,185 MHz. O DP-666 só chega lá com a linha oficial v3.0. Veja [Configuração para o Brasil](#brasil--ondas-curtas-aviação-e-radioamadores)."),
        "en": ("Citizens band (PX)", r"(?<![\w-])(?:PX|[Cc]itizens band)(?![\w-])",
               "Voice radio on shortwave, from 26.960 to 27.860 MHz in Brazil, where it is called PX. Channel 19, used on the roads, is at 27.185 MHz. The DP-666 only gets there with the official firmware v3.0. See [Setup for Brazil](#brasil--shortwave-aviation-and-amateur-radio)."),
    }),
    ("logbook", {
        "pt": ("Logbook", r"(?<![\w-])[Ll]ogbook(?![\w-])",
               "O registro das emissoras captadas, com data, hora, frequência e RDS. Na linha oficial, segure o encoder para registrar a emissora de FM em que você está. Veja [Logbook](#oficial--logbook)."),
        "en": ("Logbook", r"(?<![\w-])[Ll]ogbook(?![\w-])",
               "The record of stations received, with date, time, frequency and RDS. On the official firmware, hold the encoder to log the FM station you are on. See [Logbook](#oficial--logbook)."),
    }),
    ("dx-scan", {
        "pt": ("DX scan (varredura de DX)", r"(?<![\w-])(?:DX scan|[Ss]canner de DX|[Vv]arredura de DX)(?![\w-])",
               "O rádio percorre sozinho a faixa ou as memórias, à procura de emissoras distantes em frequências que costumam ficar vazias. Veja [Uso do rádio](#uso--dx-scan-frequency-scanning), no Megatron, e [Uso da linha oficial](#oficial--scanner-de-dx)."),
        "en": ("DX scan", r"(?<![\w-])DX (?:scan|scanner)(?![\w-])",
               "The radio goes through the band or the memory channels on its own, looking for distant stations on frequencies that are usually empty. See [Using the radio](#uso--dx-scan-frequency-scanning), on Megatron, and [Using the official firmware](#oficial--dx-scanner)."),
    }),
    ("mpx", {
        "pt": ("MPX", r"(?<![\w-])MPX(?![\w-])",
               "O sinal completo que a emissora de FM transmite: o som, o estéreo e o RDS juntos. Serve para decodificadores e para análise, não para ouvir."),
        "en": ("MPX", r"(?<![\w-])MPX(?![\w-])",
               "The full signal an FM station transmits: sound, stereo and RDS together. It is for decoders and analysis, not for listening."),
    }),
    ("multipercurso", {
        "pt": ("Multipercurso", r"(?<![\w-])[Mm]ultipercurso(?![\w-])",
               "O sinal chega por dois caminhos ao mesmo tempo, direto e refletido em prédios ou morros, e se embaralha. Causa chiado e distorção."),
        "en": ("Multipath", r"(?<![\w-])[Mm]ultipath(?![\w-])",
               "The signal arrives by two paths at once, direct and reflected off buildings or hills, and gets scrambled. It causes hiss and distortion."),
    }),
    ("encoder", {
        "pt": ("Encoder", r"(?<![\w-])[Ee]ncoder(?![\w-])",
               "O knob TUNING, que gira sem fim e também aperta. Girar sintoniza; apertar e segurar têm funções próprias em cada firmware."),
        "en": ("Encoder", r"(?<![\w-])[Ee]ncoder(?![\w-])",
               "The TUNING knob, which turns endlessly and can also be pressed. Turning tunes; pressing and holding have their own functions in each firmware."),
    }),
    ("sma", {
        "pt": ("SMA", r"(?<![\w-])SMA(?![\w-])",
               "O conector de rosca da antena, no topo do rádio. O do DP-666 é fêmea, então a antena precisa ser SMA macho, com um pino no meio. Veja [Como ligar no SMA](#antenas--como-ligar-no-sma)."),
        "en": ("SMA", r"(?<![\w-])SMA(?![\w-])",
               "The threaded antenna connector on top of the radio. The DP-666’s is female, so the antenna must be SMA male, with a pin in the middle. See [How to connect to the SMA](#antenas--how-to-connect-to-the-sma)."),
    }),
    ("loop", {
        "pt": ("Loop", r"(?<![\w-])[Ll]oop(?![\w-])",
               "Antena em forma de aro. Capta menos ruído elétrico que um fio e tem direção: girar o aro enfraquece a interferência. Pode ser passivo ou ter amplificador. Veja [Antenas](antenas.md)."),
        "en": ("Loop", r"(?<![\w-])[Ll]oop(?![\w-])",
               "A ring-shaped antenna. It picks up less electrical noise than a wire and is directional: turning it weakens interference. It can be passive or have an amplifier. See [Antennas](antenas.md)."),
    }),
    ("dipolo", {
        "pt": ("Dipolo", r"(?<![\w-])[Dd]ipolo(?![\w-])",
               "Antena de duas hastes em linha, com o cabo no meio. O tamanho depende da frequência: para o FM, 1,46 m de ponta a ponta. Veja [Dipolo de FM](#antenas--dipolo-de-fm)."),
        "en": ("Dipole", r"(?<![\w-])[Dd]ipole(?![\w-])",
               "An antenna made of two rods in line, with the cable in the middle. Its size depends on the frequency: for FM, 1.46 m from tip to tip. See [FM dipole](#antenas--fm-dipole)."),
    }),
]

ROTA = "glossario"
FECHAM = {"a", "code", "pre", "kbd", "h1", "h2", "h3", "h4", "h5", "h6", "svg", "script", "style", "button", "summary",
          "strong", "b", "dt", "label", "select", "textarea", "figcaption", "title"}
TRECHOS = {"p", "li", "td", "dd"}


def _md_inline(texto, ligar_md):
    h = markdown.markdown(texto).strip()
    h = re.sub(r"^<p>(.*)</p>$", r"\1", h, flags=re.S)
    return ligar_md(h)


def html_glossario(idioma, ligar_md):
    """A lista do glossário, em ordem alfabética pelo nome. ligar_md troca os links .md pelas rotas do guia."""
    itens = sorted(TERMOS, key=lambda t: t[1][idioma][0].casefold())
    out = ['<dl class="glossario">']
    for id_, lingua in itens:
        nome, _, definicao = lingua[idioma]
        out.append(f'<dt id="{ROTA}--{id_}">{_html.escape(nome)}</dt><dd>{_md_inline(definicao, ligar_md)}</dd>')
    out.append("</dl>")
    return "\n".join(out)


def ligar(html_pagina, rota, idioma):
    """Liga a primeira ocorrência de cada termo ao glossário (veja a descrição do módulo)."""
    if rota == ROTA:
        return html_pagina
    pendentes = [(id_, re.compile(l[idioma][1])) for id_, l in TERMOS]
    partes = re.split(r"(<[^>]+>)", html_pagina)
    fechado, trecho, rotulo = 0, 0, 0   # dentro de algo que não se liga, de um trecho de texto, de uma etiqueta
    pilha_rotulo = []
    coluna, nome = -1, False   # a coluna da célula atual; nome: dentro da primeira coluna de uma tabela
    for i, p in enumerate(partes):
        if p.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)([^>]*)>", p)
            if not m:
                continue
            fecha, tag, attrs = m.group(1) == "/", m.group(2).lower(), m.group(3)
            if tag == "span":   # as etiquetas de origem e de certeza (span.src, span.st) e os selos (span.tag) não se ligam
                if fecha:
                    if pilha_rotulo and pilha_rotulo.pop():
                        rotulo -= 1
                elif not attrs.rstrip().endswith("/"):
                    e = bool(re.search(r'class="(?:src|st|tag)\b', attrs))
                    pilha_rotulo.append(e)
                    rotulo += e
                continue
            if tag == "tr" and not fecha:
                coluna = -1
            elif tag == "td":
                if not fecha:
                    coluna += 1
                nome = not fecha and coluna == 0
            if tag in FECHAM:
                fechado += -1 if fecha else 1
            elif tag in TRECHOS:
                trecho += -1 if fecha else 1
            continue
        if not pendentes or fechado > 0 or trecho <= 0 or rotulo > 0 or nome or not p.strip():
            continue
        partes[i] = _ligar_no(p, pendentes)
    return "".join(partes)


def _ligar_no(texto, pendentes):
    """Liga, num pedaço de texto puro (sem tags), cada termo ainda não ligado na página, na ordem em que aparecem."""
    out, resto = "", texto
    while pendentes:
        melhor = None
        for par in pendentes:
            m = par[1].search(resto)
            if m and (melhor is None or m.start() < melhor[1].start()):
                melhor = (par, m)
        if not melhor:
            break
        par, m = melhor
        # o termo sozinho no trecho não vira link (ficaria pequeno demais para o toque)
        if not out and len(_html.unescape(texto).strip()) <= len(m.group(0)) + 3:
            break
        out += resto[:m.start()] + f'<a class="gl" href="#{ROTA}--{par[0]}">{m.group(0)}</a>'
        resto = resto[m.end():]
        pendentes.remove(par)
    return out + resto
