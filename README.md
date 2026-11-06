# Iron Man Mark II — Minecraft Bedrock

Projeto em desenvolvimento de uma armadura inspirada na Mark II (2008), com destino ao Minecraft Bedrock/Android.

## Estado atual
- Projeto-fonte Blockbench em formato Bedrock.
- Blockout corporal inicial com 7 grupos e 28 cubos.
- Coordenadas reorientadas e ajustadas para a postura vertical do jogador: altura aproximada de 32,1 unidades.
- Textura prateada de titânio escovado (256×256) incorporada ao modelo.
- Textura ciano emissiva (64×64) aplicada aos olhos e ao núcleo do reator.
- Material PBR de titânio.
- Animação `animation.mark2.idle`: respiração sutil do tronco em loop de 2 segundos.
- Validação estrutural: 0 erros e 0 avisos nos gates executados (o gate de limites de bloco foi deixado desativado porque este é um modelo de entidade/equipamento, não um modelo de bloco).
- Validação da animação: 0 erros e 0 avisos nos gates executados.
- Geometria e animação Bedrock exportadas.
- Renderização automática headless continua indisponível no ambiente Android ARM64 por ausência do módulo WebGPU/Dawn.
- Ainda não há attachables, itens equipáveis, scripts, manifests finais nem pacote .mcaddon.
- O modelo permanece um blockout técnico, sem aprovação visual nem teste dentro do Minecraft.

## Arquivos
- `models/mark2_core.bbmodel`: fonte editável do Blockbench, com texturas e animação.
- `development/resource_pack/models/entity/mark2.geo.json`: geometria Bedrock.
- `development/resource_pack/animations/mark2.animation.json`: animação Bedrock.
- `development/resource_pack/textures/entity/mark2_titanium.png`: textura de titânio.
- `development/resource_pack/textures/entity/mark2_arc_cyan.png`: textura emissiva.

## Próximas etapas
1. Refinar silhueta, placas e articulações com referências visuais.
2. Separar geometrias específicas para capacete, peitoral, calças e botas e ajustar ao esqueleto do jogador.
3. Criar attachables, itens, render controllers e ícones.
4. Montar Behavior Pack e Resource Pack, manifests, partículas e efeitos.
5. Empacotar o addon e validar a estrutura.
6. Testar no Minecraft Bedrock Android; não declarar teste in-game antes da execução real.

## Limitações conhecidas
O renderizador headless do Blockbench não iniciou neste ambiente Android ARM64 porque o módulo nativo WebGPU/Dawn não está disponível. A edição, inspeção estrutural, texturas incorporadas, animações e exportação JSON funcionaram sem esse renderizador.
