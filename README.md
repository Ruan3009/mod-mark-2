# Iron Man Mark II — Minecraft Bedrock

Projeto em desenvolvimento de uma armadura inspirada na Mark II (2008), com destino ao Minecraft Bedrock/Android.

## Estado do projeto

<badge>Etapa 2 concluída</badge>

A modelagem-base foi considerada concluída e o projeto avançou para a etapa 3: animações e sistemas da armadura.

- Fonte editável do Blockbench: 7 grupos, 103 cubos, resolução UV 256×256.
- Textura procedural de titânio prateado escovado (256×256), com área ciano reservada aos olhos e ao reator.
- Material PBR de titânio incorporado ao arquivo-fonte.
- Capacete com placas laterais, sobrancelha, mandíbula, crista central e acabamento traseiro.
- Tronco com placas de clavícula e peitoral, aberturas/vents, costelas laterais, segmentos abdominais e painéis traseiros.
- Ombros, bíceps, cotovelos, antebraços, punhos e mãos com placas adicionais; dedos e polegares modelados individualmente.
- Pernas com placas de quadril, coxas, joelheiras, canelas, trilhos laterais, tornozelos e biqueiras.
- Quatro geometrias separadas: capacete, peitoral (incluindo braços e mãos completos), leggings e botas.
- Quatro definições iniciais de itens equipáveis, quatro attachables, manifests e nomes pt-BR/en-US.
- IDs de geometria e slots dos itens conferidos estruturalmente.

## Validação e limitações conhecidas

- Validação estrutural do Blockbench: 0 erros e 0 avisos nos gates executados.
- Validação da animação existente: 0 erros e 0 avisos nos gates executados.
- A validação estrutural não substitui inspeção visual nem teste dentro do Minecraft.
- Renderização headless falhou no Android ARM64 porque o módulo nativo `android-arm64.dawn.node` não está disponível no pacote WebGPU instalado.
- Ainda não existe pacote final `.mcaddon` nem teste in-game documentado.

## Arquivos principais

- `models/mark2_core.bbmodel`: fonte editável do Blockbench, com texturas e animação.
- `development/resource_pack/models/entity/mark2.geo.json`: geometria completa com 103 cubos.
- `development/resource_pack/models/entity/mark2_armor.geo.json`: quatro geometrias separadas para as peças equipáveis.
- `development/resource_pack/animations/mark2.animation.json`: animação Bedrock atual.
- `development/resource_pack/attachables/`: attachables do capacete, peitoral, leggings e botas.
- `development/resource_pack/textures/entity/mark2_titanium.png`: atlas prateado/ciano.
- `development/behavior_pack/items/`: quatro definições de itens equipáveis.

## Etapa 3 — animações e sistemas

Prioridade atual: voo da Mark II. O objetivo é um voo tridimensional controlável, com postura horizontal, inclinação progressiva nas curvas, aceleração suave, desaceleração e efeitos dos propulsores nas mãos e nos pés.

A arquitetura em avaliação usa uma entidade voadora montável com `minecraft:input_air_controlled`, enquanto as animações do modelo representam inclinação, rotação e poses de voo. A documentação está em [docs/FLIGHT_SYSTEM.md](docs/FLIGHT_SYSTEM.md).

A implementação ainda depende de confirmar a versão do Minecraft Bedrock alvo e testar como o jogador e as peças equipáveis serão renderizados durante a montaria. Não considerar giros completos/barrel rolls como resolvidos até esse protótipo ser testado.

Depois do voo: montagem por comando e estação, efeitos de propulsão, HUD/alertas, falha por altitude, validação dos packs, geração do `.mcaddon` e testes no Bedrock Android.
