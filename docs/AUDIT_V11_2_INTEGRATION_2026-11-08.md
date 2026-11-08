# Auditoria de integração — Mark II v11.2 + animações v3.1

Data: 08/11/2026  
Branch: audit/v11-2-integration-2026-11-08  
Repositório: Ruan3009/mod-mark-2

## Fontes e exportações

- Fonte integrada: mark2_v11_2_animation_v3_1_recovered.bbmodel
- Revisão anterior: models/mark2_core_review.bbmodel
- Fonte anterior: models/mark2_core.bbmodel
- Geometria unificada: development/resource_pack/models/entity/mark2.geo.json
- Geometrias dos quatro slots: development/resource_pack/models/entity/mark2_v11_2_armor.geo.json
- Animações: development/resource_pack/animations/mark2.animation.json

A fonte integrada foi aberta no workspace do Blockbench: Bedrock 5.0, resolução 256×256, 54 grupos, 225 cubos, 3 texturas incorporadas e 461 animações. As fontes anteriores foram preservadas.

## Auditoria da geometria no Blockbench

Resultado: 0 erros e 20 avisos.

| Grupo | Quantidade | Observação |
|---|---:|---|
| Elementos finos | 11 | Lentes, rebaixos, guias e detalhes abaixo de 0,2 unidade |
| Elementos sem contato com o corpo | 4 | Lentes e elementos da máscara; revisar intenção |
| Interpenetração | 2 | Canelas e botas, profundidade de 0,67 unidade |
| Simetria | 3 | Trilho da bota, guia e came da máscara |

Os avisos não foram corrigidos automaticamente na fonte .bbmodel: alguns detalhes finos podem ser intencionais e precisam de revisão visual. A prévia frontal, traseira e três-quartos foi renderizada pelo Blockbench; isso não substitui testes no Minecraft.

## Integração dos quatro slots

As quatro geometrias Bedrock específicas existem e os attachables apontam para seus IDs corretos:

| Item | Geometry ID | Bones | Cubos |
|---|---|---:|---:|
| mark2:mark2_helmet | geometry.mark2.v11_2.helmet | 6 | 62 |
| mark2:mark2_chestplate | geometry.mark2.v11_2.chestplate | 32 | 113 |
| mark2:mark2_leggings | geometry.mark2.v11_2.leggings | 30 | 40 |
| mark2:mark2_boots | geometry.mark2.v11_2.boots | 22 | 10 |

### Correção aplicada nesta revisão

A comparação entre os quatro slots encontrou 63 definições de cubos do torso repetidas em peitoral, leggings e botas: 61 no bone body e uma em cada hinge traseira. Isso poderia desenhar a mesma superfície várias vezes ao vestir o conjunto completo.

Removi os cubos desses bones apenas nas geometrias de leggings e botas. Os bones e as relações de parentesco foram mantidos para preservar a hierarquia. O peitoral continua sendo o responsável por renderizar o torso. Após a alteração, uma comparação por bone, origem, tamanho, UV e rotação encontrou zero definições de cubo idênticas repetidas entre os quatro slots.

Os quatro attachables foram lidos novamente e cada item referencia uma geometria que existe no arquivo. Essa checagem é estrutural: não confirma ainda o encaixe visual no jogador nem elimina a necessidade de teste in-game.

## Integração dos ciclos de movimento

Foram adicionados quatro arquivos de animação, um por slot:
- animations/mark2_helmet.animation.json
- animations/mark2_chestplate.animation.json
- animations/mark2_leggings.animation.json
- animations/mark2_boots.animation.json

Cada arquivo contém três ciclos extraídos da biblioteca original: idle, walk e sprint. Os canais foram filtrados para os bones presentes na geometria daquele slot. Os nomes do rig foram remapeados para a hierarquia Bedrock de armadura: torso → body, helmet → head, left_arm/right_arm → leftArm/rightArm, left_leg/right_leg → leftLeg/rightLeg e root → waist.

O controlador compartilhado controller.animation.mark2.armor_movement seleciona idle, walking ou sprinting com query.is_moving e query.is_sprinting. Os quatro attachables declaram os aliases e executam o controlador em scripts.animate.

A checagem estática confirmou que todos os bones usados pelos 12 clipes existem na geometria do respectivo slot, que todos os aliases apontam para clipes existentes e que os quatro attachables executam o controlador. Isso não prova a qualidade visual das transições no jogo; é necessária validação in-game.

## Abertura e fechamento da faceplate

O attachable do capacete recebeu três clipes específicos: abertura (38°), pose aberta constante e fechamento (retorno a 0°). O controlador controller.animation.mark2.helmet_faceplate usa query.is_sneaking: ao agachar, executa a abertura e mantém a faceplate aberta; ao levantar, executa o fechamento. O estado aberto usa um clipe de pose constante para evitar que a máscara volte ao repouso após o fim da abertura.

A checagem estrutural confirmou que os três clipes usam apenas o bone faceplate_hinge, presente na geometria do capacete, e que o attachable referencia o controlador e os aliases. O comportamento de input ainda precisa ser confirmado no Minecraft Android.

## Auditoria das animações

- A exportação Bedrock contém 461 clipes.
- 54 nomes de bones aparecem no catálogo e todos existem na geometria unificada.
- A auditoria inicial do Blockbench, amostrada a 8 fps, encontrou 0 erros e 23 avisos de `ground_sink`.
- A branch de correção acrescenta o script `scripts/fix_animation_ground_sink.py`, que corrige os keyframes na cópia de build da fonte e sincroniza a exportação Bedrock.
- O script percorre os 225 cubos a 24 fps nas 23 animações afetadas e interrompe o build se encontrar pontos abaixo de `y=0`.
- Mantém 461 clipes, 54 bones/grupos e 225 cubos; preserva rotações das articulações e move as pernas lateralmente na sequência de montagem.
- A validação oficial do Blockbench ainda precisa ser repetida; a conexão MCP ficou indisponível durante esta revisão.

A validação amostrada não equivale a inspeção visual de cada animação nem a teste no jogo.

## Compatibilidade e testes

- Behavior Pack e Resource Pack possuem manifests e dependência RP/BP.
- Os quatro IDs de itens são mark2:mark2_helmet, mark2:mark2_chestplate, mark2:mark2_leggings e mark2:mark2_boots.
- Os manifests declaram mínimo 1.20.30.
- O plano de voo registra que minecraft:input_air_controlled exige formato 1.21.90 ou superior. Não elevar o mínimo sem decidir a versão-alvo.
- O workflow de empacotamento foi executado após a correção de slots e a integração dos ciclos de movimento e terminou com sucesso: https://github.com/Ruan3009/mod-mark-2/actions/runs/42510750710
- O workflow validou manifests, itens, attachables, geometrias por slot, geometria unificada, 461 clipes, referências aos 54 bones, os 12 clipes filtrados por slot, o controlador de movimento, o controlador da faceplate e seus três clipes.
- Não foi feito teste real dentro do Minecraft Android.

## Próximas etapas

1. Revisar o alinhamento das quatro geometrias no esqueleto do jogador.
2. Ligar seletivamente as animações úteis aos attachables e criar controladores/condições.
3. Revisar visualmente as 23 animações corrigidas e os 20 avisos de geometria; repetir a validação oficial de animações no Blockbench.
4. Gerar novo pacote após cada integração de animação e validar JSON, referências e manifests.
5. Testar no Bedrock Android quando houver ambiente disponível.
6. Só então avançar para voo, propulsores e efeitos.

## Estado

A fonte .bbmodel original permanece preservada no repositório. Na branch de correção, um script aplica os keyframes corrigidos à cópia de build da fonte integrada e sincroniza o JSON Bedrock; o artefato de build inclui o .bbmodel corrigido. A verificação geométrica independente é executada no CI, mas a validação oficial do Blockbench e o teste dentro do Minecraft Android ainda estão pendentes.
