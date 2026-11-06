# Iron Man Mark II — Minecraft Bedrock

Projeto em desenvolvimento de uma armadura inspirada na Mark II (2008), com destino ao Minecraft Bedrock/Android.

## Estado da etapa 2 — modelagem em andamento
- Fonte editável do Blockbench: 7 grupos, 103 cubos, resolução UV 256×256.
- Coordenadas ajustadas para a orientação vertical do jogador; altura aproximada de 32,1 unidades.
- Textura procedural de titânio prateado escovado (256×256), com área ciano reservada aos olhos e ao reator.
- Material PBR de titânio incorporado ao arquivo-fonte.
- Capacete com placas laterais, sobrancelha, mandíbula, crista central e acabamento traseiro.
- Tronco com placas de clavícula e peitoral, aberturas/vents, costelas laterais, segmentos abdominais e painéis traseiros.
- Ombros, bíceps, cotovelos, antebraços, punhos e mãos com placas adicionais; dedos e polegares modelados individualmente.
- Pernas com placas de quadril, coxas, joelheiras, canelas, trilhos laterais, tornozelos e biqueiras.
- Peças espelhadas conferidas pelo validador estrutural.
- Animação de respiração sutil preservada no arquivo-fonte e exportada para Bedrock.
- Quatro geometrias separadas: capacete, peitoral (incluindo braços e mãos completos), leggings e botas.
- Quatro definições iniciais de itens equipáveis, quatro attachables, manifests e nomes pt-BR/en-US.
- IDs de geometria referenciados pelos quatro attachables conferidos contra o arquivo de geometrias.
- IDs e slots dos quatro itens conferidos estruturalmente.

## Validação
- Validação estrutural do Blockbench: 0 erros e 0 avisos nos gates executados.
- Validação da animação: 0 erros e 0 avisos nos gates executados.
- O gate de limites de bloco foi intencionalmente desativado porque a armadura é uma entidade/equipamento, não um modelo de bloco.
- A validação estrutural não substitui inspeção visual nem teste dentro do Minecraft.
- Renderização headless falhou no Android ARM64 porque o módulo nativo `android-arm64.dawn.node` não está disponível no pacote WebGPU instalado.

## Arquivos principais
- `models/mark2_core.bbmodel`: fonte editável do Blockbench, com texturas e animação.
- `development/resource_pack/models/entity/mark2.geo.json`: geometria completa com 103 cubos.
- `development/resource_pack/models/entity/mark2_armor.geo.json`: quatro geometrias separadas para as peças equipáveis.
- `development/resource_pack/animations/mark2.animation.json`: animação Bedrock.
- `development/resource_pack/attachables/`: attachables do capacete, peitoral, leggings e botas.
- `development/resource_pack/textures/entity/mark2_titanium.png`: atlas prateado/ciano.
- `development/behavior_pack/items/`: quatro definições de itens equipáveis.

## Próximas tarefas ainda dentro da etapa 2
1. Melhorar a silhueta e as proporções comparando com referências visuais da Mark II de 2008.
2. Refinar o volume do capacete, tórax, ombros, cotovelos, joelhos e botas.
3. Melhorar UVs e distribuição de textura por peça, evitando áreas repetidas ou mapeamento genérico.
4. Conseguir uma inspeção visual confiável do modelo antes de considerar a modelagem concluída.

## Etapas posteriores
Depois de concluir a modelagem: finalizar animações e efeitos, revisar compatibilidade dos attachables, validar os packs, gerar o arquivo `.mcaddon` e testar no Minecraft Bedrock Android. Ainda não há pacote final nem teste in-game.
