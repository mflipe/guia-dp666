# Firmwares: Megatron × oficial

O DP-666 aceita duas linhas de firmware. Trocar de uma para a outra não é uma atualização: muda menus e recursos e zera as configurações.

## As duas linhas

- **Megatron:** firmware de terceiros, com código fechado, focado no toque. Segundo a DEEPELEC, suporta o teclado físico, reduz a interferência da tela, melhora MW e SW e só tem chinês e inglês. Versões publicadas: mod15 (22/10 e 03/11/2024), mod16 (18/02/2025) e mod17 (05/04/2025, com suporte a RTC). Pelos textos internos, foi construído sobre o código do PE5PVB da época da v2.00, de dezembro de 2023.
- **Linha oficial (PE5PVB):** código aberto (GPLv3), com 23 idiomas, entre eles o português. Os pacotes da DEEPELEC vão da v2.11.3 (agosto de 2024) até a v2.20.8 (fevereiro de 2026, com RTC). A versão mais nova é a v3.0, que o PE5PVB lançou no GitHub em 23/12/2026, com uma compilação pronta para o DP-66X.

## Qual escolher

| Você quer | Firmware |
| --- | --- |
| Ouvir radioamadores (SSB e CW), aviação e outros serviços, ou ver o espectro da faixa | linha oficial v3.0 |
| O pacote da linha oficial que o fabricante publica no site dele, com meses de uso | linha oficial v2.20.8 |
| Planos de recepção com hora marcada, memórias por horário e os outros [recursos exclusivos](mod17.md) | Megatron Mod17 |

Em qualquer troca, faça antes o [backup completo](backup.md). Com ele, voltar atrás leva poucos minutos.

## O que a v3.0 trouxe

- **SSB, CW, SAM e FM estreito:** o rádio passa a receber radioamadores e serviços, com Morse, RTTY e PSK31 em texto na tela. Antes, nenhuma versão fazia isso.
- **VHF de 108 a 327 MHz:** aviação, radioamadores e serviços de VHF.
- **Espectro na tela:** da faixa inteira ou do sinal de uma emissora de FM.
- **AM com 14 filtros,** de 1,8 a 17 kHz, e redução de ruído. Na v2.20 são quatro filtros.
- **FMSI no DP-666:** a melhoria de estéreo que antes só existia em outros chips.
- **RDS refeito,** com logos por RDS2, e a tabela do EiBi, que dá o nome da emissora em ondas curtas.

**O que pesar:** a versão tem poucos dias, e ainda não há testes publicados de SSB e VHF num DP-666. O primeiro relato de um dono do rádio, no SWLing Post, elogia os novos filtros de AM e diz que o resto ainda seria testado. Os controles novos estão em [Uso da linha oficial](oficial.md).

## Preciso modificar o rádio?

Não. Tudo o que a v3.0 trouxe é programa: não precisa abrir o rádio, soldar nem comprar módulo. A gravação é pelo cabo USB. O código da v3.0.0 tem suporte ao V102, o sintonizador do DP-666, em SSB, SAM, CW, RTTY, PSK31, FM estreito, VHF e espectro. Essas funções são carregadas no sintonizador cada vez que o rádio liga, então nada muda nele de forma permanente.

| Recurso | No DP-666 |
| --- | --- |
| SSB, SAM, CW, RTTY, PSK31 e FM estreito | funciona sem modificação |
| VHF e espectro | funciona sem modificação; acima de 210,3 MHz, o código avisa que há falhas |
| Nome das emissoras de ondas curtas (EiBi) | precisa de Wi-Fi uma vez, para baixar a tabela, e da hora certa |
| Logo da emissora | depende de a emissora transmitir RDS2 |
| AGC rápido e lento no SSB | a opção aparece, mas só tem efeito no sintonizador V205 |
| Busca completa de RDS (FullSearch RDS) | não existe: pede o V205 |

Trocar o sintonizador por causa dos dois últimos não compensa. O que melhora a recepção de verdade é a antena: veja [Antenas](antenas.md). "Funciona" quer dizer que o código tem suporte; a qualidade de SSB e VHF no DP-666 ainda não tem teste publicado.

## Megatron Mod17

### Prós

- **Pontos destacados pela DEEPELEC:** suporte ao teclado físico, menos interferência da tela e melhor escuta em MW e SW.
- **Recursos que a linha oficial não tem:** esquemas de busca automática, planos de recepção com hora para ligar e desligar, memórias por horário (TTM), nomes por frequência, notificações, troca automática de tema e tela estática. Veja [Recursos ocultos do Mod17](mod17.md).

### Contras

- **Código fechado e sem atualizações:** a versão mais nova publicada é a mod17, de 05/04/2025. Em 09/10/2026, um dono de DP-666 perguntou no GitHub onde achar um Megatron mais novo e ficou sem resposta.
- **Idiomas:** só chinês e inglês.
- **Sem recuperação do sintonizador travado:** a linha oficial ganhou essa correção em 13/11/2026 (veja "Tuner: !None!" em [Problemas comuns](problemas.md)).
- **Integrações incertas:** a compatibilidade com o fm-dx-webserver entrou na linha oficial na v2.10, depois da base do Megatron. O Mod17 tem parte desses comandos, mas o uso com XDR-GTK e fm-dx-webserver não foi confirmado.

## Linha oficial

### Prós

- **Código aberto e desenvolvimento ativo,** com menu em português.
- **Suporte ao DP-666:** o firmware detecta o teclado sozinho ao ligar, o pacote v2.20.8 trouxe o RTC, em novembro de 2026 entraram várias correções para o teclado e a v3.0 tem uma compilação própria para o DP-66X.
- **Recursos que o Megatron não tem:** SSB, VHF e espectro (v3.0), registro de estações (logbook), gravação das memórias pelo PC e suporte declarado a XDR-GTK e fm-dx-webserver.
- **Recuperação do sintonizador travado:** está no código desde 13/11/2026, portanto na v3.0.

### Contras

- **Perde os recursos exclusivos do Megatron.**
- **Outra interface:** telas, menus e áreas de toque mudam, e o toque precisa ser calibrado de novo.
- **Nada migra:** configurações e memórias não passam de um firmware para o outro. Se o Mod17 responder ao comando `s` pelo USB, dá para exportar a lista de memórias antes.
- **O site da DEEPELEC parou na v2.20.8,** de 21/02/2026. A v3.0 vem direto do PE5PVB, e o fabricante ainda não a publicou (conferido em 24/12/2026).

!!! note "Compilando para o DP-666"
    No código oficial, os padrões do DP-666 (modelo Portable touch, tela girada, sentido do encoder e cores) só vêm se a compilação definir a opção `DEEPELEC_DP_66X`. A compilação DP-66X da v3.0 já a define. Sem ela, esses itens precisam ser ajustados à mão depois da gravação: veja [Tela de cabeça para baixo](#problemas--inicialização-e-firmware). O passo a passo está em [Backup e gravação](backup.md), e o uso no dia a dia em [Uso da linha oficial](oficial.md).

## Como testar sem risco

1. Carregue a bateria e faça o [backup completo do flash](backup.md).
2. Exporte as memórias com o comando `s` pelo USB ou fotografe a lista.
3. Baixe a linha oficial: a v2.20.8, no site da DEEPELEC, ou a v3.0, na página de releases do PE5PVB. Na v3.0, escolha a compilação para o DP-66X e o pacote completo, porque o mapa da memória mudou. O autor avisa que gravar só o firmware não basta.
4. Grave: chave geral em ON, segure BOOT, aperte POWER e rode o `flash.bat` ou o arquivo de gravação que vier no pacote.
5. Confira se o modelo está em Portable touch (Definições do aparelho), calibre o toque (ligue segurando BW + MODE) e reconfigure o Wi-Fi.
6. Para voltar, grave o backup. O rádio volta exatamente como estava, com o firmware, os ajustes e as memórias de antes.

## Telas dos firmwares

Duas fotos da tela de um DP-666 com o Megatron Mod17, tiradas para este guia:

<div class="fotos">
<figure class="foto foto-larga"><img src="img/dp666-tela-mod17.webp" width="960" height="720" loading="lazy" alt="Tela principal do Megatron Mod17 em FM, sintonizada em 103,50 MHz. Na linha de cima, da esquerda para a direita: indicador de desvio, estéreo, mudo, RDS, largura de banda de 236 kHz, Wi-Fi e bateria em 73%. À esquerda da frequência, MAN, AUTO e MEM; à direita, AUTO BW, iMS e EQ. No meio, os medidores S e M e o sinal de 53,9 dBµV, com C/N de 34 dB. Embaixo, PTY Pop Music, PS, o relógio e RT. O nome e o texto da emissora estão borrados."><figcaption>Tela principal no Megatron Mod17, em FM</figcaption></figure>
<figure class="foto foto-larga"><img src="img/dp666-tela-mod17-rds.webp" width="960" height="720" loading="lazy" alt="Vista avançada de RDS no Megatron Mod17. No alto, largura de banda de 254 kHz. Depois, ERRORS com os blocos A, B, C e D em verde e as marcas TP, TA, AF-B, TMC, RT+, EON e S/M; à direita, 103,50 MHz e 54,0 dBµV. Em seguida, PS, PI vazio, PTY Pop Music e PTYN N/A; uma fileira de pontos; RT+, EON e AF sem dados; Dynamic PTY, Artif. head e Compressed em vermelho e Has stereo em verde; ECC, LIC e PIN N/A; e RT. O nome e o texto da emissora estão borrados."><figcaption>Vista avançada de RDS no Megatron Mod17</figcaption></figure>
</div>

<p class="fotos-credito">Fotos: mflipe, sob a licença CC BY 4.0. O nome e o texto da emissora foram borrados.</p>

As capturas publicadas pela DEEPELEC têm direitos reservados, e a licença das imagens da wiki do PE5PVB não é explícita. Por isso o guia não as copia: cada item abaixo abre a imagem no site de origem. A Radio World mostra uma foto de um DP-666 com a v3.0 na notícia do lançamento.

<!--REFS:telas-->

## Fontes

- [DEEPELEC DP-666 — firmwares e capturas](https://www.deepelec.com/en/dp-666/)
- [PE5PVB/TEF6686_ESP32](https://github.com/PE5PVB/TEF6686_ESP32)
- [PE5PVB — v3.0, notas do lançamento (23/12/2026)](https://github.com/PE5PVB/TEF6686_ESP32/releases/tag/v300)
- [Radio World — FMDX.org releases firmware 3.0 for TEF6686 receivers (23/12/2026)](https://www.radioworld.com/tech-and-gear/products/fmdx-org-releases-firmware-3-0-for-tef6686-receivers)
- [SWLing Post — Major firmware update for DP-666 radios (dezembro de 2026)](https://swling.com/blog/2026/12/major-firmware-update-for-dp-666-radios/)
- [Wiki do TEF6686_ESP32](https://github.com/PE5PVB/TEF6686_ESP32/wiki)
- [PE5PVB — discussão #885](https://github.com/PE5PVB/TEF6686_ESP32/discussions/885)
- [PE5PVB — teclado do DP-666 mais robusto (11/11/2026)](https://github.com/PE5PVB/TEF6686_ESP32/commit/9fadf460892f28f15f4c542a1d6129735b5f1d0d)
- [PE5PVB — correção de detecção do sintonizador (13/11/2026)](https://github.com/PE5PVB/TEF6686_ESP32/commit/6d90a22cefae3f7c9a248cad9f77dc0592b3555d)
- [PE5PVB v2.10 — compatibilidade com o fm-dx-webserver](https://newreleases.io/project/github/PE5PVB/TEF6686_ESP32/release/v2.10)
