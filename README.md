# Iron Man Mark II — Minecraft Bedrock

Projeto em desenvolvimento de uma armadura inspirada na Mark II (2008), com destino ao Minecraft Bedrock/Android.

## Estado atual
- Projeto-fonte Blockbench em formato Bedrock.
- Blockout corporal inicial com 7 grupos e 28 cubos: capacete, tronco, reator, braços, mãos, pernas, joelhos e botas.
- Textura procedural prateada de titânio escovado (256×256) incorporada ao modelo.
- Textura ciano emissiva (64×64) aplicada aos olhos e ao núcleo do reator.
- Material PBR `mark2_titanium` com parâmetros metálicos/roughness.
- Animação `animation.mark2.idle`: respiração sutil do tronco em loop de 2 segundos.
- Validação estrutural: 0 erros e 0 avisos nos gates executados.
- Validação da animação: 0 erros e 0 avisos nos gates executados.
- Geometria e animação Bedrock exportadas; renderização automática não foi usada porque o ambiente Android ARM64 não carregou o módulo WebGPU/Dawn.
- Ainda não há attachables, itens equipáveis, scripts, manifests finais nem pacote .mcaddon.
- O modelo ainda é um blockout técnico, não uma versão final aprovada visualmente nem testada no Minecraft.

## Arquivos
- `models/mark2_core.bbmodel`: fonte editável do Blockbench com texturas incorporadas e animação.
- `development/resource_pack/models/entity/mark2.geo.json`: geometria Bedrock exportada.
- `development/resource_pack/animations/mark2.animation.json`: animação Bedrock exportada.
- `development/resource_pack/textures/entity/mark2_titanium.png`: textura de titânio.
- `development/resource_pack/textures/entity/mark2_arc_cyan.png`: textura emissiva dos olhos e reator.

## Próximas etapas
1. Refinar escala, silhueta e detalhes da armadura com referências visuais.
2. Separar geometrias específicas para capacete, peitoral, calças e botas.
3. Criar attachables, itens e render controllers para o sistema de equipamento do Bedrock.
4. Criar Behavior Pack, Resource Pack, manifests, partículas e efeitos.
5. Empacotar o addon e validar a estrutura.
6. Testar no Minecraft Bedrock Android; não declarar teste in-game antes da execução real.

## Limitações conhecidas
O renderizador headless do Blockbench não iniciou neste ambiente Android ARM64 porque o módulo nativo WebGPU/Dawn não está disponível. A edição, inspeção estrutural, texturas incorporadas, animações e exportação JSON funcionaram sem esse renderizador.
