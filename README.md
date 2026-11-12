# Iron Man Mark II — Minecraft Bedrock

Projeto em desenvolvimento de uma armadura inspirada na Mark II (2008), para Minecraft Bedrock/Android.

## Base confirmada

A referência original desta linha é a versão `1.0.9`, no arquivo enviado `Iron_Man_Mark_II_Test(5).mcaddon`. Builds antigas 98 e 1.0.1 não devem ser usadas como base.

## Atualização 1.0.12 — Ajuste de proporções e ícones

A build `Iron_Man_Mark_II_v1.0.12_Fit_Refinement.mcaddon` foi gerada a partir da versão 1.0.11.

Alterações:
- Ícone das botas: removidos os dois pontos de brilho branco-azulado que ainda restavam; a área foi convertida para tons metálicos neutros.
- Ícone do capacete: o brilho grande em cruz foi reduzido de 16 pixels para quatro pixels compactos, deslocados um pixel para baixo e alinhados à altura dos olhos.
- Geometria do capacete: ajuste prioritário de proporção, com escala X 0,97, Y 1,07 e Z 0,98 ao redor do centro vertical; a faceplate não foi redesenhada.
- Braços, ombros, coxas, canelas e pés: pequenos ajustes simétricos de X 0,98 e Z 0,97 para reduzir o volume sem mudar o desenho.

Validação local:
- 23 arquivos JSON analisados sem erros.
- Manifests Resource e Behavior sincronizados em `[1, 0, 12]`.
- Dependência entre os packs conferida.
- Os quatro attachables continuam referenciando geometrias existentes.
- O ícone das botas não contém pixels azul/ciano saturados; o ícone do capacete contém exatamente os quatro pixels planejados.

**Limitação:** esta build ainda não foi testada dentro do Minecraft Bedrock com um jogador real. A validação acima é estrutural e visual dos PNGs, não confirma que todo clipping do Steve foi eliminado.

O pacote instalável foi entregue como arquivo nesta conversa. O repositório contém o script de reprodução e o relatório de validação; o binário `.mcaddon` não foi anexado ao commit.
 
## Fonte e histórico

A fonte Geometry v11.2 + Animation Library v3.1 e o histórico anterior continuam preservados. Para a revisão 1.0.12, a base imediata foi a 1.0.11 — não voltar à 1.0.9 para revisões subsequentes.
