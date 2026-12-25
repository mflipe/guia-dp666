# Antenas

O DP-666 não tem antena interna: tudo entra pelo conector SMA, no topo. A telescópica que vem na caixa dá conta do FM e é um bom começo no resto. Aqui está qual antena usar para cada coisa que você quer ouvir, como montar e como ligar sem estragar o rádio.

!!! note "De onde vêm estas indicações"
    Há poucos testes de antena publicados com o DP-666. O principal é o do SWLing Post, de março de 2026. Os comparativos de loop e mini-whip foram feitos com outros receptores, e as medidas de telescópica e dipolo são calculadas. Ninguém daqui testou todas as antenas no rádio.

## Qual antena para cada uso

<!--ANTENA:mapa-->

Nenhuma antena é boa em tudo. Quem ouve de tudo costuma ter duas: a telescópica e um fio ou um loop.

- **Só FM:** a telescópica que veio na caixa basta.
- **Primeira melhoria:** alguns metros de fio. Custa pouco e muda as ondas curtas.
- **Ondas médias:** um loop, porque o que atrapalha ali é o ruído da casa, e o loop dá para girar.
- **Aviação e VHF:** a telescópica na medida certa, em pé, perto de uma janela.

| O que você quer ouvir | Comece com | Para ir além |
| --- | --- | --- |
| FM das emissoras | [telescópica](#antenas--telescópica) toda aberta | [dipolo](#antenas--dipolo-de-fm) perto da janela |
| FM distante (DX) | [dipolo](#antenas--dipolo-de-fm) deitado, que dá para girar | [Yagi](#antenas--yagi-de-fm) apontada para a emissora |
| FM estendido, de 76 a 87 MHz | [telescópica](#antenas--telescópica) toda aberta | dipolo cortado para 82 MHz, com 87 cm de cada lado |
| Ondas curtas, em casa | [5 a 14 m de fio](#antenas--fio-comum) no alto do cômodo | [loop ativo](#antenas--loop-ativo) do lado de fora |
| Radioamadores em SSB (v3.0) | o mesmo fio | loop ativo para 20 metros e acima; [mini-whip](#antenas--mini-whip) para 40 e 80 metros |
| Ondas médias e longas | [loop passivo](#antenas--loop-passivo), ligado por cabo | mini-whip no alto, longe da casa |
| Aviação (v3.0) | telescópica em pé, com 60 cm, perto da janela | a mesma antena num lugar mais alto |
| Radioamadores em VHF (v3.0) | telescópica em pé, com 51 cm | a mesma antena num lugar mais alto |
| Tudo um pouco, em viagem | telescópica e 7 m de fio com garra jacaré | loop passivo, que se desmonta |

## Telescópica

<!--ANTENA:medidas-->

A que vem com o rádio tem 75 cm (29½ polegadas), um quarto de onda de 100 MHz. Por isso ela já nasce boa para o FM.

- **Comprimento certo:** em metros, é 75 dividido pela frequência em MHz. Em 125 MHz, na aviação, dá 60 cm: recolha a ponta até chegar nessa medida.
- **Posição:** em pé, para aviação e radioamadores em VHF. No FM, experimente em pé e deitada, e fique com a melhor.
- **VHF pede vista livre:** as ondas vão quase em linha reta. Uma janela ou um andar mais alto rende mais que uma antena cara.
- **Nas ondas curtas e médias:** é curta demais para render tudo, mas traz as emissoras fortes. Abra inteira e, se puder, prenda um fio nela.
- **Cuidado com o conector:** aberta, ela faz alavanca no SMA. Se o sinal sumir de repente, o cabinho interno pode ter se soltado (veja [Problemas comuns](problemas.md)).

## Fio comum

<!--ANTENA:fio-->

É a melhoria mais barata para ondas curtas: de 5 a 14 m de fio fino encapado e uma garra jacaré.

- **O que esperar:** num cômodo cheio de aparelhos, 14 m de fio em volta das janelas e estantes fizeram um Qodosen DX-286, que usa o mesmo chip do DP-666, achar 20 emissoras de ondas curtas. Com a telescópica, foram 8. No DP-666, o mesmo autor usa uma volta de 15 m de fio dentro de casa.
- **Como montar:** descasque a ponta, prenda com a garra na telescópica e leve o resto pelo alto do cômodo, passando por uma janela. Não precisa de medida exata.
- **Se piorar:** fio demais pode sobrecarregar o rádio, ainda mais perto de emissoras fortes de ondas médias. O sinal disso é ouvir ondas médias no meio das curtas. Encurte o fio.
- **Não serve para FM nem VHF:** nessas faixas, tire o fio.

## Dipolo de FM

<!--ANTENA:dipolo-->

São duas hastes ou fios em linha, com o cabo saindo do meio. Cada lado tem 71,5 dividido pela frequência em MHz: 73 cm para 98 MHz, o centro da faixa.

- **Deitado, tem direção:** capta mais de frente e de costas e quase nada pelas pontas. Vire uma ponta para a emissora que atrapalha e ela enfraquece.
- **Em pé, capta de todos os lados:** bom para quem não quer girar nada. O sinal também muda, porque cada emissora transmite deitada, em pé ou das duas formas. Fique com a posição que pega melhor.
- **Como ligar:** cabo coaxial, com o fio do meio num lado e a malha no outro.
- **Pronto para comprar:** as antenas de FM em T, de fita, vendidas para aparelhos de som, são dipolos. Precisam de adaptador para SMA.

## Yagi de FM

<!--ANTENA:yagi-->

É a antena de quem persegue emissoras distantes. As hastes a mais concentram a recepção para a frente e enfraquecem o que vem de trás.

- **Quanto ganha:** uma Yagi de 3 elementos rende, no máximo, cerca de 6 dB a mais que um dipolo. As de 5, uns 8 a 9 dB.
- **Onde:** no alto e ao ar livre, com um jeito de girar. Leia antes a parte de [segurança](#antenas--segurança).
- **Quando não vale:** se você só ouve as emissoras da sua cidade, ela não faz falta.

## Loop passivo

<!--ANTENA:loop_passivo-->

Um aro ligado por cabo, sem pilha nem amplificador. É pequeno, vale dentro de casa e capta menos ruído elétrico, o que mais atrapalha as ondas médias.

- **No DP-666:** um ouvinte do interior do estado de Nova York usa um YouLoop e pega, em ondas médias, emissoras mexicanas a mais de 3.200 km. O autor do teste no SWLing Post prefere o Terk AM Advantage, um loop com botão de sintonia, também ligado por cabo.
- **A ressalva:** o fabricante do YouLoop avisa que a maioria dos rádios de outras marcas não tem sensibilidade para ele. O sinal chega mais fraco. Compare pela clareza do som, não pelo S-meter.
- **Gire o aro:** a face virada para a fonte de ruído quase a apaga.
- **Também no FM e no VHF:** o YouLoop funciona até 300 MHz, como um dipolo dobrado.
- **Precisa de cabo:** loops que só se encostam no rádio passam o sinal para a barra de ferrite interna, que o DP-666 não tem.

## Loop ativo

<!--ANTENA:loop_ativo-->

Um aro com amplificador, como o MLA-30+. É a escolha para ondas curtas quando dá para pôr algo do lado de fora, numa varanda ou janela.

- **Onde brilha:** acima de 10 MHz. Num teste de campo, trouxe sinal forte e pouco ruído nas faixas de 25, 19, 16 e 13 metros.
- **Onde decepciona:** nas ondas médias, só pegou as emissoras locais mais fortes; em 49 e 60 metros, ficou bem atrás da mini-whip.
- **Aro maior:** melhora as faixas baixas, mas pode sobrecarregar perto de emissoras fortes. Num teste perto de Chicago, 25 m de fio foram demais e 12 m resolveram.
- **Confira o injetor:** a saída para a antena leva energia. Só a saída do receptor vai ao rádio.

## Mini-whip

<!--ANTENA:miniwhip-->

Uma antena ativa de poucos centímetros, como a PA0RDT. No mesmo teste de campo, foi a melhor em ondas médias e nas curtas mais baixas, de 60 e 49 metros.

- **Onde decepciona:** acima de uns 10 MHz, traz sinal fraco e ruído.
- **Lugar:** no alto, ao ar livre e longe da casa. Perto dos aparelhos, ela amplifica o ruído deles junto.
- **Energia:** bateria ou fonte, com um injetor, como no loop ativo.

## Como ligar no SMA

<!--ANTENA:conexoes-->

- **Aperte só com os dedos.** Alicate pode estragar a rosca e o cabinho interno.
- **Cabo pesado:** use um rabicho fino e curto entre o cabo e o rádio, para o peso não ficar no conector.
- **RP-SMA:** é o conector das antenas de Wi-Fi. A rosca é igual, mas falta o pino, e o rádio fica sem antena.

| A antena ou o cabo termina em | O que usar |
| --- | --- |
| SMA macho, com pino | nada: rosqueie direto |
| BNC macho | adaptador de SMA macho para BNC fêmea |
| F macho, de antena de TV | adaptador de SMA macho para F fêmea |
| fio solto | garra jacaré na telescópica |

## Menos ruído, sem gastar nada

- **Ande com o rádio:** ele funciona a bateria. Tire o carregador e procure o canto mais silencioso da casa.
- **Desligue os suspeitos:** carregadores, lâmpadas LED e adaptadores que levam a internet pela rede elétrica.
- **Sinal forte demais:** no Megatron, use o atenuador AM ATT. Na linha oficial, com antena ativa, informe o ganho dela em AM Ganho da antena. Os dois estão em [Ajustes do rádio](#ajustes).

## Segurança

!!! danger "Antena do lado de fora: rede elétrica e raios matam"
    - **Longe dos fios da rua:** pelo menos 3 metros, e num lugar onde, mesmo caindo, ela não chegue perto deles. Se encostar, não toque em nada e chame a distribuidora.
    - **Não instale com chuva, vento ou raios,** nem use o cano do padrão de energia como apoio.
    - **Antes da tempestade, desconecte a antena externa do rádio.** Se já há trovões, não mexa no cabo.
    - **O rádio não tem proteção contra raio.** O diodo da entrada só segura eletricidade estática.

Um fio comprido ao ar livre também junta eletricidade estática. Antes de ligar, encoste a ponta por um instante num objeto metálico grande ou aterrado.

## Fontes

As fotos de cada antena estão nas páginas abaixo.

- [SWLing Post — The Deepelec DP-666, com as antenas usadas nele (março de 2026)](https://swling.com/blog/2026/03/the-deepelec-dp-666-a-very-interesting-radio/)
- [SWLing Post — a diferença de um fio de 14 m dentro de casa, com o DX-286 (outubro de 2025)](https://swling.com/blog/2025/10/a-huge-difference/)
- [SWLing Post — Don Moore compara a mini-whip PA0RDT e o MLA-30+, parte 1](https://swling.com/blog/2025/12/portable-antennas-for-serious-dxing-dons-field-tests-from-parks-to-the-open-road-part-1/)
- [SWLing Post — Don Moore, parte 2: o tamanho do aro e a sobrecarga](https://swling.com/blog/2025/12/don-pushes-portable-antennas-further-loop-size-performance-and-real-world-limits-part-2/)
- [Airspy — YouLoop](https://airspy.com/youloop)
- [OneSDR — comprimento da antena de FM](https://www.onesdr.com/fm-antenna-length-calculator/)
- [OneSDR — comprimento do dipolo](https://www.onesdr.com/dipole-antenna-length-calculator/)
- [L. B. Cebik, W4RNL — antenas de FM: dipolo e Yagi, com os diagramas](https://antenna2.github.io/cebik/content/vhf/fm1.html)
- [NeoTeo — dipolos de FM, em pé e deitados](https://www.neoteo.com/en/fm-dipole-antennas-88-108-mhz)
- [Silicon Chip — Yagi de 5 elementos para FM (1998)](https://siliconchip.com.au/Issue/1998/March/Build+A+5-Element+FM+Antenna)
- [WiMo — antenas de VHF: alcance e polarização](https://www.wimo.com/en/antennas/vhf-uhf-shf-antennas?p=7)
- [RadioReference — comprimento seguro de fio para rádio portátil](https://forums.radioreference.com/threads/diy-safe-antenna-wire-length-for-clip-on-to-portable-sw-receiver-c-crane-cc-skywave.437578/)
- [Cipher Machines and Cryptology — escuta de ondas curtas e a estática do fio](https://www.ciphermachinesandcryptology.com/en/swl.htm)
- [Oscar Liang — SMA e RP-SMA](https://oscarliang.com/fpv-antenna-connectors/)
- [Agência Minas — Cemig: segurança para instalar antena externa](https://www.agenciaminas.mg.gov.br/noticia/cemig-da-dicas-de-seguranca-para-quem-vai-instalar-antena-externa-2015)
- [Canal Rural — por que desconectar a antena antes da tempestade](https://www.canalrural.com.br/alem-do-agro/?p=5203)
- [DEEPELEC — esquema elétrico V2.5.3 (cópia no device.report)](https://device.report/m/c8b05dfa698c6509bcbf880e0996877211eb1dd541aa5d5131874db1b65809c9)
