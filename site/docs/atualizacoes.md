# Atualizações

O que mudou no guia e quando cada página foi conferida contra as fontes que cita. O histórico completo, com cada mudança, fica no [repositório do guia](https://github.com/mflipe/guia-dp666/commits/main).

## Versões de firmware cobertas

| Linha | Versão | Data da versão |
| --- | --- | --- |
| Megatron | 2.00.15 Mod17 | 05/04/2025 |
| Oficial, pacote da DEEPELEC | v2.20.8 | 21/02/2026 |
| Oficial, código no GitHub | v3.0.0 | 23/12/2026 |

## Verificação das páginas

Em 06/12/2026, todas as páginas foram conferidas; em 24/12/2026, Uso da linha oficial foi conferida de novo, contra o código da v3.0.0. Cada página foi conferida, afirmação por afirmação, contra as fontes que cita: os manuais e as páginas da DEEPELEC, o código do PE5PVB, os esquemas, as normas da Anatel e as demais fontes de cada página. O que estava errado ou impreciso foi corrigido, sempre com a fonte.

| Página | Conferida em | O que mudou |
| --- | --- | --- |
| [Início](index.md) | 06/12/2026 | A duração da bateria passou a dizer que é dado da DEEPELEC. |
| [Primeiros passos](primeiros-passos.md) | 06/12/2026 | Página nova, com os passos do manual do Mod17. |
| [Configuração para o Brasil](brasil.md) | 06/12/2026 | A Resolução 721 passou para o passado: desde 2023, as faixas ficam no Plano de Atribuição, Destinação e Distribuição de Faixas (PDFF). A consulta à homologação da Anatel ganhou data. Dois links foram trocados ou marcados como fora do ar. |
| [Hardware](hardware.md) | 06/12/2026 | Clones descritos como a DEEPELEC descreve. Bateria marcada como dado do fabricante. |
| [Uso do rádio](uso.md) | 06/12/2026 | Nada. |
| [Ajustes do rádio](ajustes.md) | 06/12/2026 | Deslocamento do conversor: 0 (sem conversor) ou 200 a 2400 MHz na linha oficial; no Mod17, a mesma faixa do código-base, com a diferença da wiki anotada. |
| [Computador e conectividade](computador.md) | 06/12/2026 | O FM-DX Webserver também roda no macOS. |
| [Problemas comuns](problemas.md) | 06/12/2026 | Clones: a cópia 1:1 e o SPARKELEC DP-666 separados, e só o que a DEEPELEC afirma. |
| [Mensagens e códigos da tela](codigos.md) | 06/12/2026 | "Release button when ready" saiu da linha oficial em 2025 e continua no Mod17. |
| [Megatron × oficial](firmwares.md) | 06/12/2026 | Nada. |
| [Uso da linha oficial](oficial.md) | 24/12/2026 | Refeita para a v3.0.0: SSB, VHF, espectro, teclado físico, atalhos com dois botões e o menu novo. A FMSI passou a valer no DP-666. |
| [Recursos ocultos do Mod17](mod17.md) | 06/12/2026 | Nada. |
| [Backup e gravação](backup.md) | 06/12/2026 | Lista completa das bibliotecas para compilar a linha oficial. |
| [Comparação com outros rádios](comparacao.md) | 06/12/2026 | Headless TEF Lite: sintonizador TEF668X versão 205, com o TEF6687 recomendado. Uma fonte fora do ar foi trocada. Entram a tabela lado a lado e os preços vistos em anúncios. |
| [Antenas](antenas.md) | 25/12/2026 | Página nova, com as fontes listadas nela. As medidas são calculadas, e os testes citados são de outras pessoas. |
| [Laboratório](laboratorio.md) | 06/12/2026 | O Web Serial também funciona nas versões novas do Firefox e do Chrome do Android. |
| [Glossário](glossario.md) | 06/12/2026 | Página nova: as definições repetem o que as outras páginas já dizem, com as mesmas fontes. |
| [Fontes](fontes.md) | 06/12/2026 | Links quebrados trocados ou marcados como fora do ar. |

### O que não deu para conferir de novo

Estes pontos continuam no guia com a origem marcada, mas não foram reabertos nesta verificação:

- Os textos internos, os comandos e o changelog do pacote do Mod17: o arquivo do pacote não abre aqui.
- Que o manual da Raddy é o mesmo do repositório da SPARKELEC: o [repositório](https://github.com/SDRRADIO001/TEF6686_DP666) foi achado em 24/12/2026, com uma pasta de instruções, mas os arquivos dela não foram abertos. O PDF da Raddy foi reaberto em 07/12/2026: é o V2.0, para o firmware 2.20 do PE5PVB, e não diz quem fabrica o rádio.
- A revisão da placa nas fotos de desmontagem do wijnants.info: ela não aparece no texto do post, só nas fotos. O resto do post foi reaberto em 07/12/2026.
- O preço atual do Headless TEF Lite: a loja não abre daqui. Fica o preço previsto no lançamento.
- A homologação da Anatel: a última consulta foi até 16/11/2026.

### A v3.0 da linha oficial, em 24/12/2026

- **O que foi lido:** o código da v3.0.0 (botões, teclado, menus, padrões de fábrica, faixas, modos, filtros e partições), as notas do lançamento, a notícia da Radio World e o relato do SWLing Post.
- **O que ainda não foi testado num DP-666:** a gravação do pacote, a recepção de SSB e de VHF e se os ajustes e as memórias da v2.20 sobrevivem à troca. O guia diz isso onde importa.
- **Páginas atualizadas, sem conferência completa:** Início, Primeiros passos, Brasil, Hardware, Ajustes, Problemas comuns, Mensagens e códigos, Megatron × oficial, Backup, Comparação, Laboratório e Glossário. Elas mostram as duas datas.
- **Corrigido no mesmo dia:** a primeira versão desta atualização citava a Resolução Anatel nº 697/2018 como em vigor. Ela foi revogada em 2023; as faixas de radioamador estão hoje no PDFF e no Ato nº 926/2024, com os mesmos limites.
- **Corrigido junto:** o LED de carga no fim da carga, que o guia dizia verde numa página e azul em outras. As duas fontes diferem, e agora as três páginas dizem isso.

### Reaberto em 07/12/2026

- **DX-286 e interferência dentro de casa:** confirmado por relatos de usuários. Num comentário no SWLing Post, um dono de três unidades conta que, em MW, a antena telescópica pega muito ruído dos aparelhos da casa e que a própria tela gera um chiado, que some quando ela é apagada. A chave de antena já tinha sido confirmada no anúncio da Newegg.
- **Fotos de desmontagem (wijnants.info):** Guido Schotmans, 04/08/2025, atualizado em 12/08/2025; quatro fotos do rádio aberto. O erro do encoder e a solução, uma pecinha de plástico entre as soldas do encoder e os contatos atrás da tela, conferem com o que o guia diz.
- **Headless TEF Lite:** o artigo de lançamento do FMDX.org (21/05/2025) previa cerca de € 50, mais frete, com variação entre vendedores. A newsletter de julho e agosto de 2025 confirma a venda pela DXC.cz, com o imposto europeu já no preço.

## Links das fontes

Em 06/12/2026, o verificador abriu os 130 links que as páginas tinham. Oito estavam quebrados:

- **Trocados:** a Portaria 290/2010 (agora no portal da Anatel), a nota do FMDX.org sobre FMSI (agora o código do PE5PVB) e as duas páginas da NXP (TEF668X e PCA9555), que mudaram de endereço.
- **Marcados como fora do ar:** a resposta do Ministério das Comunicações de 2024 e o glossário do RDS Forum. A fonte continua listada, com o aviso.
- **Sem resposta a tempo:** os dois links da Analog Devices (MAX97220). Os endereços existem; o site só demorou a responder ao verificador.

Toda semana, uma verificação automática abre os links de novo e avisa quando sai versão nova de firmware.

## Histórico

- **25/12/2026:** página nova de Antenas, com nove ilustrações próprias: qual usar para cada faixa, medidas, como montar, como ligar no SMA e segurança. Em Megatron × oficial, a resposta para "Preciso modificar o rádio?": não. Loop e dipolo entraram no Glossário.
- **24/12/2026:** o guia passou a cobrir a v3.0 da linha oficial, lançada na véspera: SSB, VHF, espectro, teclado físico, atalhos novos, menus e ajustes, com a etiqueta "Novo na 3.0". Seção nova no Brasil, com radioamadores, faixa do cidadão e aviação. Tabela de qual firmware escolher. Passo a passo da primeira escuta em SSB e lista das emissoras brasileiras em ondas curtas. Índice em cada página de leitura e página própria para endereço que não existe. Busca que entende perguntas comuns, "O rádio não liga" em Problemas comuns e o que esperar ao trocar a v2.20 pela v3.0. A verificação automática passou de mensal a semanal. Glossário com 17 termos novos, entre eles SSB, VHF e espectro.
- **07/12/2026:** fotos da tela do Megatron Mod17 em Uso do rádio e em Megatron × oficial, com o nome e o texto da emissora borrados; pendências da verificação reabertas: o DX-286 e a interferência dentro de casa, o preço previsto do Headless TEF Lite e as fotos de desmontagem do wijnants.info; link para o manual da Raddy em Problemas comuns.
- **06/12/2026:** Comparação com os rádios lado a lado e os preços vistos em anúncios nesse dia; vídeos de outras pessoas em Uso do rádio; o CI agora reprova um PR com link quebrado sem aviso e roda um teste de fumaça antes dos demais. Diretrizes da Apple revistas: teclas do simulador com 44 × 44, área segura de cima no guia interativo, texto até 310% sem cortes e um retorno visual ao toque. Filtro "Seu rádio" em Códigos da tela, Problemas comuns e Ajustes, que mostra só o que vale para o firmware do seu rádio; "Encontrou um erro?" no fim de cada página; selo de testado nas seções de backup e gravação; botão de imprimir e o [guia completo em PDF](guia-completo/). Primeiros passos, com um atalho no alto do Início; glossário com 32 termos, ligado à primeira vez que cada um aparece nas outras páginas; imagens fixas no lugar do 3D quando o navegador não tem WebGL. Páginas conferidas contra as fontes; esta página. Títulos, descrições e dados para buscadores em cada página. Inventário do site. Uma só barra no alto, a mesma em todas as páginas.
- **04 e 05/12/2026:** diretrizes de design da Apple (áreas de toque, texto, área segura), ajustes para Mac e iPad e os temas do rádio no guia.
- **28/11/2026:** verificação mensal automática dos links e das versões de firmware.
- **21/11/2026:** página de códigos da tela; guia instalável que funciona sem internet; páginas de leitura com endereço próprio; testes automáticos e publicação.
- **20/11/2026:** rádio virtual.
- **19/11/2026:** temas claro e escuro e catálogo de componentes.
- **18/11/2026:** hardware conferido no esquema V2.5.3; navegação pelo menu; explorador de menus.
- **17/11/2026:** fotos do rádio e visão 3D.
- **16/11/2026:** primeira publicação, com a licença CC BY 4.0 e a versão em inglês.
