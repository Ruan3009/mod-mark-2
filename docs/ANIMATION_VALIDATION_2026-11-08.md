# Validação de animações e revisão visual — 08/11/2026

Fonte auditada: `mark2_v11_2_animation_v3_1_recovered.bbmodel`
Revisão Blockbench: `291720b9884117da`
Formato: Bedrock 5.0 · UV 256×256 · 54 grupos · 225 cubos · 3 texturas · 461 animações

## Resultado da validação estrutural

A validação de geometria do Blockbench retornou **0 erros e 20 avisos**. O outliner e os UUIDs passaram sem violações. Os avisos conhecidos estão detalhados na auditoria de integração do PR #2; não foram corrigidos automaticamente porque alguns detalhes finos podem ser intencionais e as alterações exigem conferência visual.

A validação de animações, amostrada a 8 fps, retornou **0 erros e 23 avisos**:
- Nenhum animator aponta para bone inexistente.
- Nenhum keyframe está fora da duração do clipe ou em colisão temporal.
- Nenhuma referência de hierarquia animada foi marcada como destacada do pai.
- O validador detectou 23 ocorrências de partes atravessando o plano do chão, principalmente em clipes de pouso, recuperação e sequências de resgate.

## Ocorrências de ground-sink

| Animação | Parte | Profundidade máxima reportada |
|---|---|---:|
| rescue_hover_below_player | left_boot | 0,99 |
| rescue_controlled_descent_root | left_boot | 18,00 |
| rescue_player_fall_full_sequence | left_boot | 18,00 |
| flight_vertical_drop_brake | left_boot | 8,36 |
| flight_emergency_stabilize | left_boot | 1,82 |
| landing_two_stage | left_boot | 1,00 |
| landing_three_point | left_boot | 2,67 |
| landing_one_knee_left | left_boot | 2,46 |
| landing_one_knee_right | left_boot | 2,75 |
| landing_soft_stagger_left | left_boot | 1,00 |
| landing_soft_stagger_right | left_boot | 0,89 |
| landing_reverse_brace | left_boot | 0,80 |
| landing_side_drop_left | left_boot | 2,75 |
| landing_side_drop_right | left_boot | 3,00 |
| landing_rooftop_stick | left_boot | 0,89 |
| landing_platform_short_hop | left_boot | 0,80 |
| landing_low_hover_touchdown | left_boot | 0,88 |
| landing_uneven_ground_left | left_boot | 1,00 |
| landing_uneven_ground_right | left_boot | 0,89 |
| landing_recovery_from_roll | left_boot | 2,46 |
| evade_crouch | left_boot | 1,82 |
| recovery_after_balance_loss | left_boot | 2,00 |
| assembly_sequence | left_boot | 7,00 |

Os valores são os relatados pelo validador para o ponto amostrado, não uma medição dentro do jogo. Em animações aéreas e de montagem, atravessar y=0 pode ser intencional dependendo do referencial e da sequência; as animações de pouso e recuperação devem ser revisadas primeiro. Não aplicar um deslocamento global automático: isso poderia quebrar as poses aéreas e de montagem.

## Limitação do self-test

O self-test do validador discriminou corretamente referências inválidas, nós não listados, interpenetração e assimetria. Os testes de degeneração e peças flutuantes não discriminaram uma nova falha porque a fonte já contém 11 e 4 avisos dessas categorias, respectivamente. O gate de limites de bloco não foi executado, pois requer o modo `java_block` ou `bedrock_block`; a fonte é uma entidade Bedrock e não deve ser validada com limites de bloco.

## Prévia visual

O Blockbench renderizou as vistas frontal, traseira e três-quartos da fonte integrada. As imagens confirmam que a renderização headless funciona neste ambiente. A prévia é uma revisão de forma geral, não uma aprovação de fidelidade cinematográfica, encaixe no jogador ou funcionamento no Minecraft.

## Próximas correções recomendadas

1. Revisar primeiro `rescue_controlled_descent_root`, `rescue_player_fall_full_sequence`, `flight_vertical_drop_brake` e `assembly_sequence`: são os maiores deslocamentos negativos.
2. Revisar as animações de pouso individualmente, mantendo as poses de joelho/impacto sem enterrar as botas.
3. Confirmar o referencial de chão das animações aéreas e de montagem antes de alterar keyframes.
4. Corrigir as divergências de simetria e a interpenetração canela/bota após inspeção das vistas e poses.
5. Reexecutar validação estrutural e animações depois de cada lote pequeno de mudanças.

## Estado

Nenhuma geometria ou animação foi alterada dentro da fonte .bbmodel. Em uma revisão posterior, a exportação JSON separada por slots recebeu uma correção controlada: 63 cubos duplicados do torso foram removidos das geometrias de leggings e botas, preservando os bones e pivôs. A fonte original permaneceu intacta. Este documento registra os avisos de animação que ainda precisam de revisão.
