# Uso da linha oficial

Botões, teclado, modos de recepção, espectro, memórias, scanner de DX e logbook do firmware oficial do PE5PVB. O menu completo está em [Ajustes do rádio](#ajustes--oficial). A base é o código da v3.0.0, lançada em 23/12/2026, e a [wiki do projeto](https://github.com/PE5PVB/TEF6686_ESP32/wiki). Onde as duas diferem, o guia segue o código e avisa. Para o Megatron, veja [Uso do rádio](uso.md).

!!! note "v3.0 ou v2.20?"
    O pacote do site da DEEPELEC ainda é o v2.20.8, e muitos rádios estão nele. A v3.0 sai na página de releases do PE5PVB, com uma versão pronta para o DP-66X. O que só existe a partir dela traz **v3.0** no nome ou no texto. Para saber a sua versão, olhe a tela de abertura ou o item Sobre, no menu. Como gravar está em [Firmwares](firmwares.md).

Este guia leu o código da v3.0, mas ninguém daqui testou cada função num DP-666. O firmware vem sem garantia, a wiki ainda está incompleta, segundo o próprio autor, e quem grava assume o risco.

## O que a linha oficial faz

- **Faixas na v2.20:** FM de 65 a 108 MHz e AM de 144 kHz a 27 MHz.
- **Faixas na v3.0:** as mesmas, mais VHF de 108 a 327 MHz, e um AM que vai de 5 kHz a 32,7 MHz. A NXP só especifica o sintonizador de 144 kHz a 27 MHz, então espere menos sensibilidade fora disso.
- **Modos na v3.0:** além de AM e FM, SSB (USB e LSB), CW, AM síncrono (SAM) e FM estreito, com decodificadores de Morse, RTTY e PSK31.
- **Conexões:** RDS Spy, XDR-GTK, fm-dx-webserver e StationList pelo Wi-Fi (veja [Computador e conectividade](computador.md)).
- **Recursos:** quase todo o RDS, com uma tela de RDS avançado; busca automática e manual; squelch; bateria, S-meter e medidor de modulação na tela; temas; vários idiomas, entre eles o português; troca automática para a frequência alternativa (AF); 99 memórias; e registro de estações (logbook).
- **Melhoria de estéreo FMSI:** até a v2.20, só existia nos chips TEF6687 e TEF6689. A v3.0 a liga em todos, inclusive no TEF6686 do DP-666.
- **Não existe no DP-666:** a busca completa de RDS (FullSearch RDS), que pede um sintonizador da versão 205. O do DP-666 é o V102.

## Botões

Toque longo é segurar por 1 segundo. O encoder é o knob TUNING.

| Botão | Toque curto | Toque longo |
| --- | --- | --- |
| BAND | Troca de faixa. Nas telas de AF e de estatísticas, volta ao RDS avançado; no RDS avançado, sai dele. | No FM, abre o RDS avançado e, de dentro dele, a tela de AF. Nas outras faixas, ativa na hora a proteção de tela. |
| MODE | Alterna entre MAN, AUTO e MEM. No menu, sai. Na tela de AF, passa as páginas. | Abre o menu. |
| BW | Abre o seletor de largura de banda e, na v3.0, de modo. | No FM, alterna entre mono forçado e estéreo automático. Nas outras faixas, abre o seletor. |
| Encoder | Em MAN, troca o passo. Em MEM, entra no modo de gravação. | No FM, grava a estação no logbook. No SW, liga e desliga a busca por bandas métricas. No VHF, troca entre canais de 25 e de 8,33 kHz. |

- **BAND segurado por 2,5 s:** executa a ação escolhida em "Pressione o botão banda por 5 seg.": nada, desligar ou apagar a tela. Apesar do nome, o código usa 2,5 s.
- **Com a proteção de tela ativa:** apertar BAND ou girar o encoder só acende a tela.
- **Jogos:** na v3.0, são o último item do menu. Até a v2.20, ficam escondidos: segure MODE por 3 s dentro do menu.

### Dois botões juntos (v3.0)

| Botões | Onde | Efeito |
| --- | --- | --- |
| MODE + BAND, segurados por 1,5 s | qualquer faixa | trava os controles, e a tela mostra LOCK; o mesmo gesto destrava |
| BW + MODE | qualquer faixa | abre o [espectro](#oficial--espectro-v30) da faixa |
| BW + BAND | FM | abre o espectro do sinal MPX da emissora |
| BW + BAND | SW | abre a grade de bandas, de 160 a 11 metros |

### Toques na tela

- **Frequência:** abre o teclado na tela.
- **Largura de banda:** abre o seletor.
- **MAN, AUTO e MEM, à esquerda:** troca o modo de sintonia.
- **iMS e EQ, à direita:** ligam e desligam esses filtros no FM. No AM da v3.0, o mesmo lugar traz a redução de ruído (NR).
- **Bateria:** alterna entre ícone, tensão e porcentagem.
- **Rótulo da banda métrica, no SW:** abre a grade de bandas (v3.0).

!!! note "Onde a wiki está desatualizada"
    A página inicial da wiki inverte os toques do BW e diz que o toque longo no encoder alterna iMS e EQ. No código atual, o toque curto do BW abre a largura de banda, o longo alterna mono e estéreo, e o toque longo no encoder grava no logbook, como a própria página do logbook descreve.

## Teclado físico

O teclado do DP-666 funciona na linha oficial quando o firmware foi compilado para ele. A wiki não descreve as teclas; estas vêm do código da v3.0.0.

- **Digitar uma frequência:** digite os números e aperte Enter. DX apaga o último dígito, a única função dessa tecla aqui.
- **Número que serve para mais de uma faixa:** a tela pergunta qual. Escolha pelo número da linha ou com o knob, e confirme com Enter.
- **No modo MEM:** os números levam à memória daquela posição. O 0 sozinho volta à memória anterior.
- **No VHF (v3.0):** dá para digitar o canal como ele é falado. O 118.02, por exemplo, leva a 118,025 MHz.

## Modos e filtros

Na v3.0, o BW curto abre uma tela com os filtros, os modos e as opções de cada modo. Gire para escolher, aperte para marcar e vá até OK para guardar; MODE sai sem guardar.

| Modo | Para ouvir | Onde |
| --- | --- | --- |
| AM | emissoras de ondas médias e curtas, aviação | todas, menos FM |
| SAM | emissoras de AM com desvanecimento (fading); trava na portadora e deixa escolher o lado mais limpo do sinal | todas, menos FM |
| USB e LSB | radioamadores e serviços em SSB | SW e VHF |
| CW | código Morse, com o texto na tela | SW e VHF |
| RTTY e PSK | textos digitais de radioamadores; o PSK31 só no SW | SW e VHF |
| NFM | FM estreito: radioamadores e serviços em VHF | SW e VHF |

- **Filtros de AM:** 14 larguras, de 1,8 a 17 kHz. Na v2.20 são quatro: 3, 4, 6 e 8 kHz.
- **Filtros de FM:** as larguras da v2.20, de 56 a 311 kHz, mais cinco estreitas, de 28 a 48 kHz, para separar emissoras coladas.
- **Sintonia fina:** em SSB e CW, o toque curto no encoder passa por 100 Hz, 10 Hz, 1 kHz e os passos maiores. No FM, a v3.0 ganhou o passo de 1 kHz.
- **Qual lado usar:** por convenção dos radioamadores, LSB abaixo de 10 MHz e USB acima. A aviação e os serviços usam USB em qualquer frequência.
- **AGC slow e AGC fast:** aparecem no SSB, mas o código só os aplica aos sintonizadores V205. O do DP-666 é V102.

## Sua primeira escuta em SSB (v3.0)

1. **Antena.** Estique a telescópica e, se puder, prenda nela alguns metros de fio, perto de uma janela e longe de carregadores e lâmpadas LED. O passo a passo do fio está em [Antenas](#antenas--fio-comum).
2. **Teste a antena em 10 MHz.** Com o BAND em SW, digite 10000 e aperte Enter, no modo AM. O Observatório Nacional, no Rio, transmite a hora nessa frequência: voz e bipes. Se ele chega, mesmo fraco, a antena serve.
3. **Escolha a faixa pela hora.** De noite e no começo da manhã, comece em 7100 kHz (40 metros). De dia, em 14200 kHz (20 metros).
4. **Mude o modo.** Aperte BW e escolha LSB em 40 e 80 metros, ou USB de 20 metros para cima. Marque o filtro de 2,7 kHz e vá até OK.
5. **Procure uma voz.** Gire de 1 em 1 kHz. Voz em SSB fora do ponto soa embolada, como a de um pato: é o sinal de que você achou alguém.
6. **Afine.** Aperte o encoder até o passo de 100 Hz e gire devagar até a voz ficar natural. Termine com o passo de 10 Hz.
7. **Guarde.** Em MEM, a v3.0 grava a frequência e o modo.

As faixas do Brasil e o que mais há para ouvir estão em [Configuração para o Brasil](#brasil--ondas-curtas-aviação-e-radioamadores).

## Ondas curtas (v3.0)

- **Grade de bandas:** BW + BAND mostra as bandas de 160 a 11 metros. Escolha uma e o rádio volta à última frequência usada nela.
- **Nome da emissora:** baixe a tabela do EiBi uma vez, em Configurações AM → Baixar horário EiBi, com o Wi-Fi ligado. Depois, o rádio mostra quem está no ar na frequência, com horário, país, idioma e região de destino. Precisa da hora certa.
- **Limites das bandas:** o firmware usa os da região 1 da UIT (Europa e África). No Brasil, os 40 metros dos radioamadores vão até 7300 kHz, e os 80, até 4000 kHz; a grade corta antes. A sintonia manual vai a qualquer lugar.

## VHF (v3.0)

De 108 a 327 MHz, logo acima da faixa de FM. Se ela não aparece no BAND, inclua VHF em Configurações principais → Selecionar faixa AM.

- **Aviação:** de 108,1 a 137 MHz, o rádio muda sozinho para AM, em canais de 8,33 kHz. O toque longo no encoder escolhe entre canais de 25 kHz, usados na maior parte do mundo, e de 8,33 kHz, os da Europa. Essa troca só existe com a Região em Europa.
- **Acima de 137 MHz:** o rádio passa para NFM. Nos dois trechos, dá para trocar o modo no BW. Acima de 210,3 MHz, o código avisa que há falhas na cobertura do sintonizador.
- **O que esperar:** o chip foi feito para FM de radiodifusão, e a entrada do DP-666 não tem filtros para essas faixas. Faltam testes publicados de sensibilidade no DP-666.

O que há para ouvir no Brasil, e o que a lei diz, está em [Configuração para o Brasil](#brasil--ondas-curtas-aviação-e-radioamadores).

## Espectro (v3.0)

BW + MODE varre a faixa e desenha o nível de cada frequência.

| Controle | No espectro |
| --- | --- |
| Encoder | sintoniza; aperte para mudar o zoom, segure para guardar os picos |
| BW | varre de novo; segure para varrer sem parar |
| BAND | muda de faixa; segure para alternar entre escala automática e fixa, de 0 a 80 dBµV |
| MODE | fecha |

- **Na varredura de DX:** o desenho aparece sozinho. Cinza marca uma memória, amarelo um sinal e verde um PI confirmado.
- **MPX (BW + BAND, no FM):** mostra o que a emissora transmite além do som, como o piloto estéreo e o RDS.

## RDS

- **Tela de AF:** gire para escolher uma frequência alternativa e aperte para ir até ela; segure para voltar à primeira.
- **Logo da emissora (v3.0):** o rádio recebe as imagens do RDS2. Quando há uma, o primeiro toque no BW mostra o logo em tela cheia, e o segundo abre o seletor. Só funciona com emissoras que transmitem RDS2.

## Ao ligar segurando

| Botões | Efeito |
| --- | --- |
| BW | inverte o sentido do encoder |
| MODE | gira a tela em 180° |
| BAND | calibra o medidor analógico, só em montagens que têm um |
| Encoder | alterna entre encoder comum e óptico |
| BW + MODE | calibra o toque |
| BW + BAND | inverte as cores da tela |
| MODE + encoder | troca o tipo de painel (ARS ou comum), para quando o menu fica ilegível |
| BW + encoder | volta ao padrão de fábrica |

!!! danger "O padrão de fábrica apaga as memórias e o logbook"
    A restauração pelo BW + encoder também esvazia as 99 memórias e recria o logbook vazio. Faça o [backup](backup.md) antes.

- **Pelo menu:** esses ajustes também estão em Configurações principais → Definições do aparelho, o que a wiki ainda não mostra. Na v2.20.12, a tela girada e a calibração do toque ficam em Configurações de exibição → Definições do ecrã.
- **Compilado para o DP-666:** com a opção `DEEPELEC_DP_66X`, o padrão de fábrica já vem com o modelo Portable touch, a tela girada, o encoder invertido e as cores sem inversão. O passo a passo está em [Backup e gravação](backup.md).

## Memórias

- **Capacidade:** 99 posições, cada uma em qualquer faixa: FM, OIRT, LW, MW, SW e, na v3.0, VHF. No SW e no VHF, a v3.0 guarda também o modo.
- **Gravar:** sintonize a estação, aperte MODE até aparecer MEM e aperte o encoder (MEM fica vermelho). Gire até a posição: número vermelho indica posição ocupada, verde indica livre. Aperte o encoder de novo para gravar.
- **Pular uma posição:** com MEM vermelho, escolha a posição e aperte BAND. O código grava nela a frequência 0, o valor que o firmware usa para posições que devem ser puladas.
- **Memória automática:** preenche as memórias sozinha, numa faixa de frequências e num intervalo de posições. Dá para gravar só estações com RDS, evitar PI repetido (Off, Range ou Full), ajustar a sensibilidade e limpar as memórias. A wiki só cita a função; as opções vêm do código.

## Scanner de DX

Existe desde a v2.10 e fica em Opções FM DX. Ele procura DX em frequências vazias, varrendo a faixa ou passando pelas memórias.

- **Comece a pesquisar DX (Start DX scanning):** inicia a varredura. Fora do menu, aperte MODE até aparecer MEM e depois BAND. Durante a varredura, MEM pisca.
- **Comece e Pare de pesquisar canais de memória:** primeira e última memória do intervalo. Só entram memórias de FM e OIRT.
- **Tempo de espera (Wait time):** quanto tempo o rádio fica em cada frequência antes de seguir, a partir de 0,5 s.
- **Canais memorizados (Memory channels):** em Only, passa só pelas memórias do intervalo. Em Exclude, varre a faixa e pula as frequências gravadas no intervalo. A faixa varrida é a da primeira memória do intervalo: se ela for OIRT, a varredura é no OIRT.
- **Cancelar automaticamente (Auto cancel scan):** Off nunca para; Correct PI para quando decodifica um PI correto; Signal para quando encontra sinal, com o limiar de Configurações FM → Sensibilidade da varredura.
- **Mudo áudio enquanto procura:** deixa o áudio mudo durante a varredura.
- **Parar (v3.0):** segure o BW. MODE só esconde o desenho do espectro, e a varredura segue.
- **Fora da wiki:** Registrador automático (Autologger), que grava sozinho no logbook as estações em que o rádio decodificou um PI correto durante a varredura; Espera tempo apenas quando sinal; e Limpar livro de registro.

## Logbook

Existe desde a v2.20.

- **Registrar:** no FM, segure o encoder por mais de 1 s. Com os sinais sonoros ligados, o rádio bipa. Se faltar espaço no armazenamento, a tela avisa.
- **Ler no computador:** pelo navegador, no IP do rádio ou em http://tef.local, ou pelo cabo USB, com o comando `L`, que devolve o logbook em CSV. O passo a passo está em [Computador e conectividade](#computador--logbook-memórias-e-hora).
- **Apagar:** Opções FM DX → Limpar livro de registro.
- **Ao passar para a v3.0:** ela guarda o logbook em outro lugar do flash, então ele começa vazio. Baixe o CSV antes.

## Menu completo

<!-- No site, esta seção vira um aviso que leva a Ajustes do rádio. A lista continua aqui porque alimenta o explorador de ajustes: o nome usado pela wiki e a marca "Fora da wiki" vêm dela. -->

Cada opção aparece com o nome do menu em português e, entre parênteses, o nome em inglês usado pela wiki. Os valores vêm da wiki e foram conferidos no código da v3.0.0. "Fora da wiki" marca opções que a wiki não descreve. A ordem de cada lista, os passos e os padrões de fábrica estão em [Ajustes do rádio](#ajustes).

### Configurações principais

| Opção | Valores | O que faz |
| --- | --- | --- |
| Definições do aparelho (Device settings) | submenu | Fora da wiki. Modelo (Base, Portable ou Portable touch), sentido do encoder, encoder óptico, cores invertidas, tela girada, painel ARS, medidor analógico, calibração do toque, padrão de fábrica, velocidade SPI e Sobre. No DP-666, use Portable touch e calibre o toque. |
| Parar tela de despertar ao sintonizar (Stop screen wake on tune) | Ligado, Desligado | Ligado mantém a proteção de tela ativa enquanto você sintoniza. |
| Desligamento automático (Auto Power off) | Desligado, 15, 30, 60 ou 90 min | Põe o sintonizador, a tela e o processador em espera depois do tempo sem uso. |
| Usar squelch (Use squelch) | Desligado, Ligado, Auto, Fixo | Ligado usa o botão de squelch, que o DP-666 tem (SQL). Auto controla o squelch sozinho. Fixo, da v3.0, usa um nível escolhido no menu. |
| FM AGC | 84 a 92 dBµV | Limiar do controle automático de ganho no FM. |
| AM AGC | 94 a 102 dBµV | O mesmo, no AM. |
| Selecionar faixa FM (Select FM Band) | FM e OIRT, juntas ou separadas, ou nenhuma | Quais faixas de FM o BAND percorre. |
| Selecionar faixa AM (Select AM Band) | LW, MW, SW e, na v3.0, VHF, juntas ou separadas, ou nenhuma | Quais dessas faixas o BAND percorre. |
| Pressione o botão banda por 5 seg. (5 sec. bandbutton press) | desligar, apagar a tela, nada | Ação de segurar o BAND, que no código dispara com 2,5 s. |
| Região (Region) | Europe, USA DB, USA, Canada | Ajusta o RDS à região. Nos EUA e no Canadá, mostra os indicativos das emissoras. No Brasil, use Europe. Até a v2.20, fica em Configurações RDS. |
| Velocidade dinâmica de SPI (Dynamic SPI speed) | Default, 10 a 60 MHz, Auto | Velocidade de comunicação com a tela, ajustável para evitar ruído causado por ela. A wiki recomenda Auto. |

### Configurações de áudio

| Opção | Valores | O que faz |
| --- | --- | --- |
| Definir volume (Set volume) | −10 a +10 dB | Volume padrão. Em rádios com botão de volume, como o DP-666, deixe em 0 dB. |
| Sinais sonoros (Audio feedback) | Desligado, Ligado, Ligado + morse | Sons de navegação pensados para quem não enxerga ou enxerga pouco. Em Ligado + morse, números e letras também tocam em código Morse. Inclui o bipe de fim de faixa e o de registro no logbook, que a wiki chama de Beep at band edge. |
| Saída de áudio (Audio output) | Stereo, MPX | MPX manda o áudio mono no canal esquerdo e o sinal MPX completo no direito, para analisar o RDS e o estéreo. |
| Limiar de separação estéreo (Stereo separation threshold) | Desligado, 30 a 60 dBµV | Abaixo desse nível de sinal, o rádio reduz a separação estéreo, o que melhora a recepção no TEF6686. |
| Frequência do canto de corte alto (High cut corner frequency) | 1500 a 7000 Hz | A partir de que frequência os agudos são reduzidos quando o limiar é atingido. |
| Definir limiar de corte alto (High cut threshold) | Desligado, 20 a 60 dBµV | Abaixo desse nível de sinal, o corte de agudos entra. |
| Desênfase FM (FM deemphasis) | Desligado, 50, 75 µs | A wiki indica 75 µs nas Américas e 50 µs no resto do mundo, mas o Brasil usa 50 µs (veja [Configuração para o Brasil](brasil.md)). |
| Squelch PI (PI squelch) | Ligado, Desligado | Fora da wiki. Só na v3.0. |

### Configurações de exibição

| Opção | Valores | O que faz |
| --- | --- | --- |
| Idioma (Language) | lista | Idioma do menu, inclusive português. |
| Definir brilho da tela (Display brightness) | 1 a 100% | Brilho da tela. |
| Medidor de modulação (Audio level meter) | Ligado, Desligado | Desligue para reduzir a interferência da tela com sinal fraco. |
| Proteção de tela (Screensaver) | Desligado, 3, 10, 30 ou 60 s | Tempo sem uso até a proteção de tela. |
| Opções de proteção de tela (Screensaver options) | tela apagada; brilho de 1%, 25% ou 50% | Como a tela fica na proteção. |
| Opções de bateria (Battery options) | Desligado, tensão, porcentagem | Como a bateria aparece. |
| Unidade de medidor de sinal (Signalmeter unit) | dBµV, dBf, dBm | Unidade do medidor de sinal. |
| Mostrar relógio (Show clock) | Ligado, Desligado | Mostra o relógio quando há hora disponível. |
| Tema (Theme) | 17 temas | Tema de cores. O padrão é o Essence, e o Whiteout é o único tema claro. O pacote v2.20.8 da DEEPELEC tem 14: Aurora, Ember e Glacier vieram depois. Na v3.0, Editar tema guarda até 3 temas seus. |
| Fonte de frequência (Frequency font) | 5 fontes | Fora da wiki. Fonte dos números grandes. |
| Definições do ecrã (Screen settings) | submenu | Fora da wiki. Só até a v2.20. Fonte da frequência, tela girada em 180°, teclado de frequência e calibração do toque. |

### Configurações RDS

| Opção | Valores | O que faz |
| --- | --- | --- |
| Mostrar erros RDS (Show RDS errors) | Desligado, Small, Large | Limite de erros aceito na decodificação do RDS. |
| Comutação EON TA e Mostrar RT bruto (EON TA switch e Show raw RT) | Ligado, Desligado | Fora da wiki. Só na v3.0. |
| Mostrar sublinhado no RDS (Show underscore in RDS) | Ligado, Desligado, só PS | Troca os espaços por sublinhado no PS e no RT. |
| Filtro RDS (RDS filter) | Ligado, Desligado | Liga um filtro com buffer na decodificação do RDS. |
| Mostrar erros PI (Show PI errors) | Ligado, Desligado | Mostra os erros no código PI quando o sinal está fraco. |
| Usar AF (Use AF) | Desligado, Ligado com REG, Ligado sem REG | Troca automática para a frequência alternativa, para manter a recepção. |
| Classificar AF automaticamente (Auto sort AF) | Ligado, Desligado | Ordena a lista de AF por frequência. |
| Buffering RT, PS rápido e Mostrar PS longo | PS rápido: Off, Initial ou Always | Fora da wiki. As duas primeiras também existem no Megatron. Na v3.0, Mostrar RT bruto substitui Buffering RT, com o sentido invertido. |

### Configurações FM

| Opção | Valores | O que faz |
| --- | --- | --- |
| Definir deslocamento do conversor (Converter offset) | 0 (sem conversor) ou 200 a 2400 MHz | Só para quem usa conversor de RF externo. |
| Definir borda da faixa baixa e alta (Low e High band edge) | 65 a 107,9 MHz; 66 a 108 MHz | Limites da faixa de FM. Na v3.0, vão de 46 a 327,1 MHz. |
| Definir deslocamento de nível (Level offset) | −25 a +15 dB | Compensa perda ou ganho de sinal antes do rádio. |
| Definir limiar de nível baixo (Low level threshold) | −15 a +30 dBµV | Fora da wiki. |
| Silenciamento suave FM (Softmute FM) | Ligado, Desligado | Baixa o volume quando detecta chiado. |
| Supressor de ruído FM (FM Noise blanker) | Desligado, 50 a 150% | Reduz a interferência de ruído. |
| Passo padrão FM (FM default stepsize) | 50, 100 ou 200 kHz | Fora da wiki. Passo do encoder no FM. |
| FMSI melhoria do som estéreo (FMSI stereo improvement) | Ligado, Desligado | Até a v2.20, só funciona nos TEF6687 e TEF6689. Na v3.0, age também no DP-666. |
| Sensibilidade da varredura (Scan sensitivity) | 1 a 30 | Sensibilidade da busca automática. |

### Configurações AM

| Opção | Valores | O que faz |
| --- | --- | --- |
| Silenciamento suave AM (Softmute AM) | Ligado, Desligado | Baixa o volume quando detecta chiado. |
| Supressor de ruído AM (AM Noise blanker) | Desligado, 50 a 150% | Reduz a interferência de ruído. |
| Deslocamento de nível de RF AM (AM RF Level offset) | −41 a +15 dB | Fora da wiki. |
| Mostrar comprimento de onda SW (Show SW wavelength) | Ligado, Desligado | Fora da wiki. |
| Detector CoChannel e seu limiar (CoChannel Detector) | Desligado ou 50 a 150%; 1 a 15 | Fora da wiki. |
| AM Ganho da antena (AM Antenna gain) | Desligado, 6 a 36 dB | Ganho de uma antena ativa de SW, para evitar sobrecarga. |
| Tamanho padrão da etapa LW/MW (LW/MW default stepsize) | 9, 10 kHz | Passo das ondas médias. Nas Américas, 10 kHz. Até a v2.20, o nome é MW default stepsize. |
| Sensibilidade da varredura (Scan sensitivity) | 1 a 30 | Sensibilidade da busca automática. |
| Baixar horário EiBi (Download EiBi schedule) | ação | Fora da wiki. Só na v3.0. |

### Conectividade e relógio

| Opção | Valores | O que faz |
| --- | --- | --- |
| Modo USB (USB mode) | XDRGTK, RDS Spy | Modo da porta USB, já com a velocidade de cada programa. |
| Wi-Fi | Ligado, Desligado | Liga o Wi-Fi. |
| Configurar Wi-Fi (Configure Wi-Fi) | assistente | Conecta o rádio a uma rede. Só funciona com redes de 2,4 GHz. |
| IP do cliente e ID da lista de estações (Stationlist client IP e ID) | 1 a 254; 1 a 10 | Fora da wiki. Pelo código, o último número do IP do computador com o StationList e o número deste rádio. |
| Tela mudo na conexão XDRGTK (Mute screen on XDRGTK connection) | Ligado, Desligado | Fora da wiki. |
| Definir deslocamento de tempo NTP (Set NTP time offset) | fuso em relação ao GMT | Fuso aplicado à hora que vem da internet. |
| DST automático no horário NTP (Auto DST on NTP time) | Ligado, Desligado | Horário de verão automático. A wiki trata fuso e horário de verão como um item só. |
| Modo de relógio (Clock mode) | 12 h, 24 h | Fora da wiki. |
| PI bloqueado CT sync (PI locked CT sync) | Ligado, Desligado | Vincula o acerto pela hora do RDS (CT) ao código PI recebido, para mais precisão. |

### Opções FM DX, Memória automática e Jogos

- **Opções FM DX:** veja [Scanner de DX](#oficial--scanner-de-dx) e [Logbook](#oficial--logbook), acima.
- **Memória automática:** veja [Memórias](#oficial--memórias), acima.
- **Jogos:** item do menu desde a v3.0. O Sobre passou para Definições do aparelho.

## Montagens caseiras

Não se aplica ao DP-666, mas está na wiki para quem monta o próprio receptor:

- **Medidor analógico:** do IO27, um resistor de 1 kΩ e um trimpot de 5 kΩ em série até o medidor. A calibração é ligar o rádio segurando BAND.
- **Cristal do TEF668x:** a tensão no IO15, definida por um divisor de resistores, diz ao firmware qual cristal a placa usa: 0 V para 9,216 MHz, 1 V para 12 MHz, 2 V para 55,466 MHz e entre 2 V e 3,3 V para 4 MHz.

## Fontes

- [PE5PVB — releases do TEF6686_ESP32, com a v3.0 e as notas](https://github.com/PE5PVB/TEF6686_ESP32/releases)
- [Radio World — FMDX.org releases firmware 3.0 for TEF6686 receivers (23/12/2026)](https://www.radioworld.com/tech-and-gear/products/fmdx-org-releases-firmware-3-0-for-tef6686-receivers)
- [PPE, Observatório Nacional em 10 MHz (Shortwave DXer, 2014)](https://shortwavedxer.blogspot.com/2014/03/ppe-observatorio-nacional.html)
- [ShortwaveHQ — emissoras da tabela B-26, com a PPE](https://hqshortwaveradio.com/stations/)
- [4X4XM — as faixas de HF dos radioamadores, de dia e de noite](https://www.qsl.net/4x4xm/HF-Bands/Radio-Amateurs-HF-Bands-Charactaristics.htm)
- [SWLing Post — Major firmware update for DP-666 radios (dezembro de 2026)](https://swling.com/blog/2026/12/major-firmware-update-for-dp-666-radios/)
- [Wiki do TEF6686_ESP32 — página inicial](https://github.com/PE5PVB/TEF6686_ESP32/wiki)
- [Wiki — Menu options explained](https://github.com/PE5PVB/TEF6686_ESP32/wiki/Menu-options-explained)
- [Wiki — How to use the FM DX scanner](https://github.com/PE5PVB/TEF6686_ESP32/wiki/How-to-use-the-FM-DX-scanner)
- [Wiki — How to use memory channels](https://github.com/PE5PVB/TEF6686_ESP32/wiki/How-to-use-memory-channels)
- [Wiki — How to use the logbook](https://github.com/PE5PVB/TEF6686_ESP32/wiki/How-to-use-the-logbook)
- [Wiki — Using the software](https://github.com/PE5PVB/TEF6686_ESP32/wiki/Using-the-software)
- [PE5PVB — TEF6686_ESP32.ino: botões, combinações e padrão de fábrica](https://github.com/PE5PVB/TEF6686_ESP32/blob/main/TEF6686_ESP32.ino)
- [PE5PVB — gui.cpp: estrutura do menu](https://github.com/PE5PVB/TEF6686_ESP32/blob/main/src/gui.cpp)
- [PE5PVB — language.h: nomes do menu em português](https://github.com/PE5PVB/TEF6686_ESP32/blob/main/src/language.h)
- [PE5PVB — audiocues.h: sinais sonoros e Morse](https://github.com/PE5PVB/TEF6686_ESP32/blob/main/src/audiocues.h)
