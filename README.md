# Iron Man Mark II — Minecraft Bedrock

Projeto em desenvolvimento de uma armadura inspirada na Mark II (2008), para Minecraft Bedrock/Android.

## Estado atual — 08/11/2026

A fonte integrada Geometry v11.2 + Animation Library v3.1 já está preservada no repositório:
- mark2_v11_2_animation_v3_1_recovered.bbmodel: fonte editável integrada do Blockbench.
- 54 grupos/bones, 225 cubos, 3 texturas incorporadas e 461 animações.
- development/resource_pack/models/entity/mark2.geo.json: geometria unificada, geometry.mark2.armor, com 54 bones.
- development/resource_pack/animations/mark2.animation.json: exportação Bedrock com 461 clipes.

As fontes anteriores foram mantidas: models/mark2_core.bbmodel e models/mark2_core_review.bbmodel. O PR #1 de refinamento visual foi incorporado à branch principal.

## Integração pendente

O pacote ainda não usa a geometria v11.2 nos quatro equipamentos. Os attachables apontam para geometry.mark2.helmet, geometry.mark2.chestplate, geometry.mark2.leggings e geometry.mark2.boots. Esses IDs ainda existem em mark2_armor.geo.json, mas essa geometria veio da estrutura anterior (20/125/97/69 cubos). A geometria integrada declara somente geometry.mark2.armor.

Não basta trocar os quatro IDs pelo ID unificado: cada equipamento poderia desenhar a armadura inteira, gerando sobreposição. A geometria nova precisa ser repartida por slot, mantendo bones e pivôs compatíveis com o esqueleto do jogador. Os attachables atuais também não declaram animations nem scripts.animate, então a biblioteca de clipes ainda não está ligada a eles.

## Auditoria de geometria

A validação da fonte integrada no Blockbench encontrou 0 erros e 20 avisos:
- 11 avisos de espessura inferior a 0,2 unidade em lentes, rebaixos e peças decorativas.
- 4 avisos de peças que não tocam o corpo principal, incluindo lentes e elementos faciais.
- 2 interpenetrações entre canelas e botas, com profundidade de 0,67 unidade.
- 3 avisos de simetria envolvendo trilho da bota e peças da máscara.

A validação passou sem erros críticos, mas os avisos pedem revisão visual. Alguns detalhes finos podem ser intencionais; não devem ser engrossados automaticamente.

Uma prévia frontal foi renderizada pelo Blockbench. Isso não substitui testes dentro do Minecraft Bedrock.

## Animações

O JSON exportado contém 461 clipes. Os 54 nomes de bones usados pelo catálogo também existem na geometria unificada. A validação temporal densa das 461 animações excedeu o limite de execução desta sessão; portanto, a biblioteca está confirmada estruturalmente, mas não integralmente validada em movimento.

## Pacotes e compatibilidade

Os Behavior/Resource Packs já contêm os quatro itens e attachables. Os manifests declaram mínimo 1.20.30. O plano de voo registra que minecraft:input_air_controlled exige formato 1.21.90 ou superior. Não elevar o mínimo do addon sem confirmar a versão-alvo.

A última execução conhecida do workflow de empacotamento do addon ocorreu antes da recuperação da fonte integrada v11.2. É necessária uma nova compilação depois de sincronizar as geometrias dos quatro slots. Não foi feito teste real dentro do Minecraft Android e ainda não há confirmação de que o pacote atual apresente v11.2 corretamente no jogador.

## Próximas etapas

1. Separar a geometria v11.2 em capacete, peitoral/braços, leggings e botas, preservando a hierarquia e os pivôs necessários.
2. Atualizar os quatro attachables para os novos IDs e conferir o alinhamento no esqueleto do jogador.
3. Ligar seletivamente as animações úteis aos attachables e organizar os controladores/condições.
4. Revisar os avisos de geometria em vistas frontal, traseira e laterais.
5. Gerar novamente o pacote e validar JSON, referências, manifests e arquivos gerados.
6. Só depois avançar para voo, propulsores e efeitos.

O planejamento técnico do voo está em docs/FLIGHT_SYSTEM.md. A implementação aguarda a integração visual básica e a confirmação da versão-alvo do Bedrock.