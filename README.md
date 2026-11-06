# Iron Man Mark II — Minecraft Bedrock

Projeto em desenvolvimento de uma armadura inspirada na Mark II (2008), com destino ao Minecraft Bedrock/Android.

## Estado atual
- Repositório inicializado após inspeção: estava vazio, sem arquivos anteriores.
- Blockbench MCP respondeu e criou o projeto-fonte em formato Bedrock.
- Blockout inicial: capacete, tronco, reator, braços, mãos, pernas, joelhos e botas.
- Exportação inicial de geometria Bedrock gerada; nenhum elemento foi omitido.
- Renderização automática headless bloqueada no ambiente atual: falta o módulo nativo WebGPU Dawn para Android ARM64.
- Ainda não há texturas finais, animações, itens/attachables, scripts ou pacote .mcaddon.
- A geometria é um blockout de proporções, não uma versão final nem validada visualmente no jogo.

## Arquivos
- `models/mark2_core.bbmodel`: fonte editável do Blockbench.
- `development/resource_pack/models/entity/mark2.geo.json`: exportação inicial Bedrock.

## Próximas etapas
1. Corrigir escala/limites e refinar a silhueta com referência visual.
2. Criar UVs e textura metálica prateada 256×256 ou superior.
3. Separar geometrias por equipamento/attachable e ajustar ao esqueleto do jogador.
4. Criar animações, render controllers, partículas e itens.
5. Montar Behavior Pack e Resource Pack, validar manifests e empacotar.
6. Testar no Minecraft Bedrock Android; não declarar teste in-game antes da execução real.

## Limitações conhecidas
O renderizador headless do Blockbench não iniciou neste ambiente Android ARM64 porque o pacote WebGPU/Dawn nativo não está disponível. A edição, inspeção estrutural e exportação JSON do modelo funcionaram.
