# Primeiros passos em 5 minutos

Do carregador à primeira emissora guardada. Os botões e os menus são os do Megatron Mod17, o firmware descrito no manual da DEEPELEC. Na linha oficial, alguns botões mudam: veja [Uso da linha oficial](oficial.md). Para saber qual firmware está no seu rádio, veja [Qual firmware está no meu rádio?](#inicio--qual-firmware-está-no-meu-rádio)

## Os sete passos

1. **Carregue a bateria.** Use a porta USB-C com um carregador de 5 V e pelo menos 1 A. O rádio carrega com no máximo 5 W, sem carga rápida, e o manual recomenda carregar com ele desligado. O LED acima da porta fica vermelho enquanto carrega e muda de cor quando termina: verde, segundo o manual; azul, no esquema V2.5.3 da placa.
2. **Coloque a antena.** Rosqueie a antena telescópica no conector SMA, no topo do rádio. Para ondas longas e médias, uma antena externa faz mais diferença, porque o rádio não tem antena interna para essas faixas (veja [Comparação com outros rádios](comparacao.md)). (manual)
3. **Ligue.** Passe a chave geral, no fundo do rádio, para ON: em OFF, ela desliga a bateria, e o manual pede para deixá-la assim quando o rádio for ficar parado por muito tempo. Depois, um toque curto no POWER liga e desliga o rádio. (manual)
4. **Escolha a faixa e sintonize.** BAND, com toque curto, troca entre LW, MW, SW, FML (OIRT) e FM. Gire o knob TUNING para mudar a frequência: um toque curto no knob troca o passo, e um toque longo trava ou destrava. Também dá para digitar a frequência no teclado e confirmar com Enter. (manual)
5. **Ajuste para o Brasil.** MODE, com toque longo, abre o menu. Os três ajustes que mais fazem diferença são FM deemphasis em 50 µs, Set low band edge em 76,1 MHz, para pegar o FM estendido, e MW default stepsize em 10 kHz. A lista completa, com as normas que justificam cada um, está em [Configuração para o Brasil](brasil.md).
6. **Guarde uma emissora.** Com a emissora sintonizada, toque em MODE até MEM ficar em destaque e aperte o knob TUNING: MEM fica vermelho. Escolha a posição (os números em vermelho já têm emissora; em verde, estão livres) e aperte o knob de novo. (manual)
7. **Antes de trocar o firmware, faça o backup.** Gravar outro firmware pode apagar memórias e ajustes. O passo a passo está em [Backup e gravação](backup.md).

## Se algo não funcionar

- **Rádio que não liga, alto-falante mudo, antena solta:** veja [Problemas comuns](problemas.md), com o assistente que segue os passos.
- **Uma mensagem na tela:** digite o que aparece em [Mensagens e códigos da tela](codigos.md).
- **Um termo desconhecido:** veja o [Glossário](glossario.md).

## Fontes

- [Manual DP-666 Megatron Mod17](https://www.deepelec.com/files/dp-666/DP-666_UM_EN_Megatron_Mod17.pdf)
