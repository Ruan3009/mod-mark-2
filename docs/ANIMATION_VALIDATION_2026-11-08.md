# Correção dos avisos de animação — Mark II v11.2 + v3.1

Data: 08/11/2026  
Fonte: `mark2_v11_2_animation_v3_1_recovered.bbmodel`  
Formato: Bedrock 5.0 · UV 256×256 · 54 grupos · 225 cubos · 3 texturas · 461 animações

## Diagnóstico inicial

A validação anterior do Blockbench, amostrada a 8 fps, retornou 0 erros e 23 avisos de `ground_sink`. A parte indicada em todos os casos era `left_boot`; a base da sola no repouso está em `y=0`.

Os avisos eram causados por deslocamentos verticais de ossos/grupos abaixo do plano das solas. A exceção de estrutura era `assembly_sequence`, em que as duas pernas começavam 7 unidades abaixo do modelo.

## Correções aplicadas pelo script de build

- `rescue_hover_below_player`: removido o trecho de oscilação que descia a armadura abaixo do chão; a subida suave foi mantida.
- `rescue_controlled_descent_root`: curva vertical ajustada de 0, -5, -12, -18 para 18, 13, 6, 0. A descida continua com a mesma duração e termina no plano do chão.
- `rescue_player_fall_full_sequence`: mantida a queda a partir da altura inicial; os últimos valores verticais negativos foram limitados a 0, fazendo o personagem alcançar o chão sem atravessá-lo.
- `flight_vertical_drop_brake`: removida a translação vertical negativa do `root`; a postura de frenagem continua nas rotações do tronco e dos membros. O movimento vertical real deve vir do controlador de voo/entidade, não do osso raiz da armadura vestível.
- `flight_emergency_stabilize`, as 15 animações de pouso, `evade_crouch` e `recovery_after_balance_loss`: valores negativos de `root.position` limitados a 0. Os canais de rotação das pernas, braços, tronco e capacete foram mantidos; keyframes positivos de recuperação/rebote também foram preservados.
- `assembly_sequence`: as pernas deixaram de entrar por baixo do chão. `left_leg` agora se aproxima pela esquerda e `right_leg` pela direita, com a mesma temporização original. Capacete, tronco e braços não foram alterados.

Nenhum clipe foi removido. Permanecem 461 animações, 54 grupos/bones e 225 cubos.

## Verificação independente

O script `scripts/fix_animation_ground_sink.py`:
- percorre os 225 cubos da hierarquia;
- amostra as 23 animações afetadas a 24 fps;
- exige que nenhum ponto amostrado fique abaixo de `y=0`;
- confere os valores de posição na fonte Blockbench e no JSON Bedrock;
- confere a entrada lateral das duas pernas na montagem;
- sincroniza `development/resource_pack/animations/mark2.animation.json` com os keyframes corrigidos da fonte.

O build é interrompido se qualquer uma dessas verificações falhar. O pacote de build também disponibiliza uma cópia corrigida de `mark2_v11_2_animation_v3_1_recovered.bbmodel`.

## Limitações

A conexão do MCP do Blockbench falhou durante esta revisão. Portanto, a verificação é uma amostragem geométrica independente, não uma nova execução do validador oficial do Blockbench. Também não equivale a uma inspeção visual quadro a quadro nem a um teste dentro do Minecraft Bedrock/Android. Quando o MCP estiver disponível, repetir `bbmodel_validate_animations` e conferir as poses das 23 sequências.

