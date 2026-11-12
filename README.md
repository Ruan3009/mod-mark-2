# Iron Man Mark II — Minecraft Bedrock

Addon da armadura Iron Man Mark II (2008), para Minecraft Bedrock/Android.

## Versão 1.0.12 — Helmet Fit

A versão 1.0.12 foi construída diretamente sobre o pacote 1.0.11. Os dois packs foram atualizados juntos para [1, 0, 12].

### Alterações

- **Capacete (prioridade):** redução de 12% na largura e 10% na profundidade; altura praticamente preservada (redução de 2%). A mesma proporção foi aplicada à geometria de brilho do capacete. A faceplate não foi redesenhada.
- **Braços:** redução de 18% na largura do braço superior e 16% no antebraço; profundidade reduzida em 16%. Altura praticamente preservada.
- **Pernas:** coxas e canelas reduzidas em 12% na largura e profundidade, mantendo quase toda a altura.
- **Ícone das botas:** removidos os pixels azul/ciano e neutralizados os brilhos claros na região inferior.
- **Ícone do capacete:** o brilho foi reduzido para quatro pixels ciano compactos, simétricos e alinhados à linha dos olhos.

### Verificações realizadas

- 17 JSONs do Resource Pack e 6 JSONs do Behavior Pack analisados sem erros.
- Manifests dos dois packs sincronizados em [1, 0, 12].
- Os quatro attachables continuam apontando para as geometrias correspondentes.
- Ícone das botas sem pixels azul/ciano saturados; ícone do capacete com apenas os quatro pixels de luz planejados.
- SHA-256 do pacote entregue: ced5f5a1a27b1c04104dd444165d163080cbefd62f8d440a977f455ae0ab7afc.

**Limitação do teste:** não foi possível executar o addon dentro do Minecraft Bedrock com um jogador real nesta revisão. As mudanças de proporção são ajustes geométricos calculados; não afirmo que eliminaram todo o clipping do Steve.

O arquivo instalável .mcaddon foi gerado e entregue na conversa. Este repositório registra as alterações e verificações; o binário ainda não foi anexado ao GitHub.

## Continuidade

A base imediata desta revisão é a versão 1.0.11. Não usar builds antigas como substitutas. A geometria v11.2 e a Animation Library v3.1 foram mantidas como referência do projeto.
