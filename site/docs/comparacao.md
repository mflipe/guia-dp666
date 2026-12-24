# Comparação com outros rádios TEF

O DP-666 não é o melhor em tudo. Para FM e RDS, está entre os melhores portáteis com TEF6686 e tem o melhor suporte de firmware: a linha oficial suporta as teclas do DP-666 e, desde dezembro de 2026, recebe SSB e VHF; e há o Megatron, teclado, toque, Wi-Fi e RTC. O ponto fraco é o AM. Sem antena interna para LW e MW, ele vai bem com fio externo, mas fica bem atrás com a antena telescópica.

## Alternativas

| Rádio | Ponto forte | Atenção |
| --- | --- | --- |
| Qodosen DX-286 | referência para AM e MW portátil, com antena de ferrite interna, chave de LNA, atenuador e chave de antena | sem SSB; muito sensível a interferência dentro de casa; segundo um usuário, a própria tela gera um chiado, que some quando ela é apagada |
| ATS125 | TEF6686 com ESP32 em caixa de alumínio, teclado e Bluetooth nos dois sentidos (caixa do celular e envio do áudio para fones) | bateria de 2500 mAh |
| HamGeek NXP-NANO | TEF6686 com ESP32 em formato de bolso, com tela de toque IPS | pouca informação independente disponível |
| TEF6686 em caixa metálica (vários vendedores) | robusto | usuários relatam que a versão "com LNA" não compensa o preço extra |
| Headless TEF Lite (FMDX.org) | STM32 com sintonizador TEF668X versão 205 numa placa de 55×25 mm, para DX de FM pelo computador ou pelo fm-dx-webserver; o projeto recomenda o TEF6687, que tem busca completa de RDS | não é portátil, precisa de computador |

## Lado a lado

| Característica | DP-666 | Qodosen DX-286 | ATS125 | HamGeek NXP-NANO | Headless TEF Lite |
| --- | --- | --- | --- | --- | --- |
| Sintonizador | TEF6686 | TEF6686 | TEF6686 | TEF6686 | TEF668X versão 205 (TEF6687 recomendado) |
| Processador | ESP32-WROOM-32U | — | ESP32-WROOM-32U | ESP32 | STM32F072 |
| Tela | 2,8", 320×240, IPS, toque resistivo | LCD | 2,4", 320×240, IPS, toque resistivo | 2,4", IPS, toque | sem tela: usa o computador |
| Bateria | 5000 mAh, interna | 18650, trocável | 2500 mAh | 2000 mAh | sem bateria: liga na USB |
| Antena interna para MW | não | sim | — | — | não: uma entrada de antena AM/FM |
| Antena externa | SMA | sim | entrada de 3,5 mm | — | uma entrada AM/FM |
| Bluetooth de áudio | não | — | sim, nos dois sentidos | — | não |
| SSB | sim, com a linha oficial v3.0 | não | — | — | — |

"—": a fonte consultada não informa.

## Preços

Faixas vistas em anúncios na busca de 06/12/2026. Os preços mudam com frequência, variam muito entre lojas e podem estar desatualizados no buscador. Confira na loja antes de comprar.

| Rádio | Preços vistos | Onde |
| --- | --- | --- |
| DP-666 | cerca de US$ 78 a 85, € 74 a 79 e £ 64 | eBay |
| DP-666 | C$ 149, mais C$ 14 de frete | Fruugo Canadá |
| Qodosen DX-286 | US$ 166 a 179 | Desertcart e Newegg |
| ATS125 | € 129, mais € 7,49 de frete | Fruugo Irlanda |
| HamGeek NXP-NANO | € 112,18 | Passion Radio |
| TEF6686 em caixa metálica | cerca de US$ 60 | eBay |
| Headless TEF Lite | cerca de € 50, mais frete: preço previsto no lançamento, em 21/05/2025; o atual não foi conferido | DXC.cz, a loja indicada pelo FMDX.org |

## Resumo por uso

- **FM e RDS no dia a dia e em DX:** DP-666.
- **AM portátil sem antena externa:** DX-286.
- **Bluetooth de áudio:** ATS125.
- **FM-DX fixo, pelo computador ou pela internet:** Headless TEF Lite com fm-dx-webserver.
- **SSB (radioamador e utilitárias):** o DP-666, com a [linha oficial v3.0](firmwares.md). Segundo o projeto, os rádios com TEF6686 que já rodavam o firmware do PE5PVB também. Ainda não há comparação publicada com rádios que já nascem com SSB, como o Tecsun PL-330.
- **Evite clones** como o "Sparkelec DP-666" (veja [Clones](#ajuda--clones), em Problemas comuns).

## Fontes

- [Blog or Die — DX-286 × DP-666](https://www.blogordie.com/?p=7848)
- [Blog or Die — comparação de dois rádios com TEF6686](https://www.blogordie.com/?p=7748)
- [Qodosen DX-286](https://thewearify.com/?p=166272)
- [ATS125](https://www.fruugo.ie/upgrade-ats125-esp32-65-108mhz-portable-radio-receiver-fmswmwlw-with-nxp-tef6686-chip-dual-mode/p-417769892-881101664)
- [HamGeek NXP-NANO](https://www.passion-radio.com/emergency-radio/97430-3115.html)
- [MediaSpy — The TEF Gang](https://forums.mediaspy.org/t/the-tef-gang/24674?page=13)
- [MediaSpy — The TEF Gang, sobre a versão com LNA](https://forums.mediaspy.org/t/the-tef-gang/24674?page=8)
- [FMDX.org — Headless TEF Lite (lançamento, 21/05/2025, com o preço previsto)](https://fmdx.org/articles/headless-tef-lite-release.php)
- [FMDX.org — Headless TEF Lite no GitHub (STM32F072, TEF668X versão 205)](https://github.com/FMDX-org/headless-tef-lite)
- [PE5PVB — v3.0, com SSB e FMSI em todos os chips (notas do lançamento)](https://github.com/PE5PVB/TEF6686_ESP32/releases/tag/v300)
- [Radio World — firmware 3.0 para os receptores com TEF6686 (23/12/2026)](https://www.radioworld.com/tech-and-gear/products/fmdx-org-releases-firmware-3-0-for-tef6686-receivers)
- [SWLing Post — The Deepelec DP-666](https://swling.com/blog/2026/03/the-deepelec-dp-666-a-very-interesting-radio/)
- [SWLing Post — primeiras impressões do Qodosen DX-286 (bateria 18650)](https://swling.com/blog/tag/qodosen-dx-286/)
- [SWLing Post — o DX-286 com programas falados; nos comentários, um usuário relata ruído de aparelhos da casa na antena telescópica em MW e o chiado da tela](https://swling.com/blog/2025/03/jeff-finds-that-the-qodosen-dx-286-struggles-with-talk-radio)
- [Newegg — Qodosen DX-286 (chave de antena, atenuador e chave de amplificador)](https://www.newegg.com/p/0X6-0FA2-00651)
- [Desertcart — Qodosen DX-286 (tela LCD)](https://www.desertcart.us/products/727954196-dx-286-portable-short-wave-radio-am-fm-lw-sw)
- [Fruugo Canadá — ATS125 (ESP32-WROOM-32U, tela de 2,4" e entrada de antena)](https://www.fruugo.ca/ats125-esp32-65-108mhz-portable-radio-receiver-fmswmwlw-with-nxp-tef6686-chip-dual-mode-bluetooth-stereo/p-447603985)
- [Fruugo Canadá — DP-666](https://www.fruugo.ca/dp-666-radio-high-sensitivity-tef6686-full-band-fm-am-lw-mw-sw-shortwave-esp32-rds-28-inch-ips-tou/p-418383175)
- [eBay — DP-666](https://www.ebay.de/itm/156900542345)
- [eBay — TEF6686 em caixa metálica](https://www.ebay.de/itm/267382832238)
- [FMDX.org — onde comprar o Headless TEF Lite](https://fmdx.org/articles/newsletter-jul-aug-2025.php)
