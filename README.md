# Iron Man Mark II — Minecraft Bedrock

Projeto em desenvolvimento de uma armadura inspirada na Mark II (2008), com destino ao Minecraft Bedrock/Android.

## Estado atual
- Fonte editável do Blockbench: 7 grupos, 28 cubos, resolução UV 256×256.
- Coordenadas ajustadas para a orientação vertical do jogador, com cerca de 32,1 unidades de altura.
- Textura procedural de titânio prateado escovado (256×256), com área ciano reservada aos olhos e ao reator.
- Textura ciano separada mantida no projeto-fonte para referência de material emissivo.
- Material PBR de titânio incorporado ao arquivo de origem.
- Animação animation.mark2.idle: movimento sutil do tronco em loop de 2 segundos.
- Geometria Bedrock completa exportada e quatro geometrias separadas: capacete, peitoral, leggings e botas.
- Definições iniciais dos quatro itens equipáveis e respectivos attachables criadas.
- Manifests de Behavior Pack e Resource Pack e nomes pt-BR/en-US adicionados.
- Validação estrutural do modelo: 0 erros e 0 avisos nos gates executados.
- Validação da animação: 0 erros e 0 avisos nos gates executados.
- A validação de limites de bloco não foi aplicada: o modelo é uma entidade/armadura, não um modelo de bloco.
- Renderização headless indisponível no ambiente Android ARM64 por falta do módulo WebGPU/Dawn.
- Ainda não existe pacote final .mcaddon nem teste dentro do Minecraft.

## Arquivos principais
- models/mark2_core.bbmodel: fonte editável com texturas e animação.
- development/resource_pack/models/entity/mark2.geo.json: geometria completa.
- development/resource_pack/models/entity/mark2_armor.geo.json: quatro geometrias separadas para os itens.
- development/resource_pack/animations/mark2.animation.json: animação Bedrock.
- development/resource_pack/attachables/: attachables do capacete, peitoral, leggings e botas.
- development/resource_pack/textures/entity/mark2_titanium.png: atlas prateado/ciano.
- development/behavior_pack/items/: quatro definições de itens equipáveis.
- development/behavior_pack/manifest.json e development/resource_pack/manifest.json: manifests dos packs.

## Pendências importantes
1. Refinar a silhueta e os detalhes mecânicos com referências visuais da Mark II de 2008.
2. Criar ícones individuais para cada peça; por enquanto, os quatro itens apontam para a mesma textura metálica como placeholder.
3. Implementar brilho emissivo real no jogo; o detalhe ciano atual é cor na textura, não iluminação dinâmica.
4. Revisar alinhamento e encaixe dos attachables no jogador.
5. Validar os JSONs com o jogo e corrigir incompatibilidades de versão, se houver.
6. Empacotar Behavior Pack + Resource Pack em .mcaddon e testar no Minecraft Bedrock Android.

## Limitações conhecidas
O renderizador headless do Blockbench não iniciou neste ambiente Android ARM64 porque o módulo nativo WebGPU/Dawn não está disponível. A edição, inspeção estrutural, texturas incorporadas, animações e exportação JSON funcionaram sem esse renderizador. A validação estrutural não substitui a inspeção visual nem o teste dentro do jogo.
