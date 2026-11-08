# Auditoria de integração — Mark II v11.2 + animações v3.1

Data: 08/11/2026
Branch: audit/v11-2-integration-2026-11-08
Repositório: Ruan3009/mod-mark-2

## Fontes e exportações localizadas

- Fonte integrada: mark2_v11_2_animation_v3_1_recovered.bbmodel
- Revisão anterior: models/mark2_core_review.bbmodel
- Fonte anterior: models/mark2_core.bbmodel
- Geometria integrada: development/resource_pack/models/entity/mark2.geo.json
- Geometrias atuais dos attachables: development/resource_pack/models/entity/mark2_armor.geo.json
- Animações: development/resource_pack/animations/mark2.animation.json

A fonte integrada foi lida no workspace do Blockbench: Bedrock 5.0, resolução 256×256, 54 grupos, 225 cubos, 3 texturas incorporadas e 461 animações. O arquivo-fonte também consta no tree da branch main do GitHub.

## Auditoria da geometria

Resultado do Blockbench: 0 erros, 20 avisos. A validação passou sem erros críticos.

| Grupo | Quantidade | Observação |
|---|---:|---|
| Espessura/elementos finos | 11 | Lentes, rebaixos, guias e detalhes abaixo de 0,2 unidade |
| Elementos sem contato com o corpo | 4 | Lentes e elementos da máscara; revisar intenção |
| Interpenetração | 2 | Canelas e botas, 0,67 unidade |
| Simetria | 3 | Trilho da bota, guia e came da máscara |

Os avisos não foram corrigidos automaticamente: alterar dimensões sem conferir o modelo poderia piorar a silhueta ou a articulação.

Uma prévia frontal foi renderizada pelo Blockbench com sucesso. Isso não substitui validação no Minecraft.

## Auditoria das animações

- A exportação Bedrock contém 461 clipes.
- 54 nomes de bones aparecem no catálogo.
- Todos os 54 nomes também existem na geometria unificada.
- A validação temporal densa de todas as animações excedeu o limite de execução; não registrar como aprovada.

## Bloqueio de integração dos equipamentos

A geometria unificada declara somente geometry.mark2.armor. Os quatro attachables continuam solicitando geometry.mark2.helmet, geometry.mark2.chestplate, geometry.mark2.leggings e geometry.mark2.boots.

Esses quatro IDs continuam presentes no arquivo mark2_armor.geo.json, cujas contagens são 20, 125, 97 e 69 cubos. Portanto, o pacote atual ainda aponta para a geometria anterior, mesmo com a nova fonte e exportação completa versionadas.

Não resolver isso fazendo os quatro attachables apontarem diretamente para geometry.mark2.armor: cada slot poderia desenhar o modelo inteiro, causando duplicações. A próxima implementação precisa separar a fonte nova por slot e preservar bones/pivôs compatíveis com a hierarquia do jogador.

Os attachables atuais também não incluem animations e scripts.animate. A biblioteca de 461 clipes está presente no pack, mas ainda não está selecionada/ativada pelos attachables. A documentação oficial descreve essas propriedades: https://learn.microsoft.com/en-us/minecraft/creator/documents/attachables?view=minecraft-bedrock-stable

## Compatibilidade e testes

- Behavior Pack e Resource Pack possuem manifests e dependência RP/BP.
- Os quatro IDs são mark2:mark2_helmet, mark2:mark2_chestplate, mark2:mark2_leggings e mark2:mark2_boots.
- Os manifests declaram mínimo 1.20.30.
- O plano de voo registra que minecraft:input_air_controlled exige formato 1.21.90 ou superior. Não elevar o mínimo sem decidir a versão-alvo.
- O workflow de empacotamento foi executado nesta branch em 08/11/2026 e terminou com sucesso: manifests, JSONs, quatro itens/attachables, geometria unificada v11.2, 461 animações e referências aos 54 bones validados; dois `.mcpack` empacotados e um `.mcaddon` gerado.
- Artefato `Iron-Man-Mark-II-MCAddon`: 84.450 bytes, SHA-256 `396cbbd5e47bed4f578648b6b15177bd9cd35f341b081e0dd9f440c29da9a0a7`. Link da execução: https://github.com/Ruan3009/mod-mark-2/actions/runs/42505901864
- O `.mcaddon` de teste ainda usa as geometrias antigas nos attachables; o build bem-sucedido não significa que a v11.2 já esteja visível no personagem.
- Não foi feito teste real dentro do Minecraft Android.

## Próxima sequência de trabalho

1. Criar quatro geometrias específicas a partir da fonte v11.2, sem modificar a fonte original.
2. Preservar a hierarquia e os pivôs que vinculam cada parte ao jogador.
3. Atualizar attachables para os novos IDs.
4. Vincular apenas animações necessárias e criar controladores/condições.
5. Corrigir avisos de geometria após revisão visual.
6. Executar workflow de empacotamento e validar o arquivo mcaddon.
7. Fazer testes no Bedrock Android quando houver ambiente disponível.