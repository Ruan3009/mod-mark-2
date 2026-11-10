# Iron Man Mark II — Minecraft Bedrock

Projeto em desenvolvimento de uma armadura inspirada na Mark II (2008), para Minecraft Bedrock/Android.

## Atualização local — 10/11/2026

Foi preparada a versão `Iron_Man_Mark_II_v1.0.10_PlayerFit.mcaddon` usando como base direta o arquivo enviado pelo usuário `Iron_Man_Mark_II_Test(5).mcaddon`, cujos manifests Resource e Behavior foram conferidos em `[1, 0, 9]`.

Alterações aplicadas ao pacote derivado:
- Capacete: pequena elevação do topo e folga frontal, sem alargamento global.
- Braços e pernas: margens geométricas discretas para reduzir a passagem do modelo do Steve, sem escalar a armadura inteira.
- Acabamento: titânio ligeiramente mais claro; texturas do reator e dos emissores refeitas em pixel art branco/ciano.
- Compatibilidade interna: mantidos os IDs dos quatro attachables e os identificadores das quatro geometrias v11.2.
- Manifests Resource/Behavior atualizados em conjunto para `[1, 0, 10]`; dependência entre os packs sincronizada.

Validação executada no pacote: todos os JSONs foram analisados, os dois manifests conferidos, e cada attachable foi verificado contra uma geometria existente. O arquivo `.mcaddon` foi empacotado e reaberto com sucesso. **Ainda não houve teste visual dentro do Minecraft Bedrock/Android**, então o encaixe perfeito no Steve não está confirmado. O modelo Blockbench editável não foi alterado nesta etapa; as correções foram aplicadas à geometria Bedrock incluída no `.mcaddon` enviado.

## Fonte e histórico do projeto

A fonte integrada Geometry v11.2 + Animation Library v3.1 e o pipeline de validação continuam preservados no repositório. Não usar builds antigas como substitutas da versão-base enviada pelo usuário. Para esta atualização, a base foi exclusivamente o pacote 1.0.9 anexado nesta conversa.
