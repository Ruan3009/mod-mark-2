# Sistema de voo — Iron Man Mark II

## Objetivo visual e de controle

O voo deve ser o destaque da armadura e não pode parecer a animação padrão de corrida do jogador ou um voo simples de Elytra.

Requisitos já definidos:
- Movimento tridimensional, com direção controlada pela visão e pelos controles de movimento.
- Postura predominantemente horizontal durante o voo rápido.
- Inclinação corporal progressiva ao virar, com retorno suave ao centro.
- Aceleração gradual até a velocidade máxima e desaceleração cinematográfica.
- Propulsão visível nas palmas das mãos e nas solas dos pés.
- Frenagem com as palmas voltadas para a frente e os repulsores ativados.
- Possibilidade visual de ficar invertido, fazer rotações completas e manobras contínuas, não apenas uma animação isolada acionada por botão.
- Aviso de altitude elevada e sequência de falha/perda de controle inspirada no voo de teste da Mark II.
- Deve funcionar em Android e, se possível, em multiplayer.

## Arquitetura em avaliação

1. **Controle de movimento:** entidade voadora montável usando `minecraft:rideable` e `minecraft:input_air_controlled`. A documentação estável da Microsoft informa que esse componente permite controlar uma entidade montável em três dimensões e exige formato de entidade 1.21.90 ou superior.
2. **Movimento e velocidade:** componentes de movimento e, se necessário, Script API para administrar aceleração, velocidade máxima, frenagem, limites e estados de voo.
3. **Apresentação da armadura:** animações Bedrock para postura horizontal, inclinação, membros, mãos e propulsores.
4. **Efeitos:** partículas e sons associados aos locators das palmas e dos pés, ativados conforme o estado e a intensidade do voo.
5. **Estados:** parado/solo, decolagem, voo, curva, aceleração, frenagem, pouso e falha por altitude.

## Limitações que precisam ser testadas

- `minecraft:input_air_controlled` entrega controle de movimento em 3D, mas não documenta um eixo independente de roll manual como o controle de mouse do Do a Barrel Roll.
- A API de rotação de entidades não deve ser presumida como suporte a roll independente. A rotação visual pode precisar ser feita nas animações dos ossos do modelo.
- O maior risco técnico é a representação do jogador montado: precisamos evitar que o modelo normal do jogador apareça separado da armadura ou que a armadura seja desenhada duas vezes.
- Um roll visual na geometria não garante que a física, a câmera ou a orientação de colisão acompanhem o giro.
- Câmera, sincronização multiplayer e controles touch precisam de teste real no Bedrock Android.

## Ordem de implementação

### Protótipo A — movimento
- Criar uma entidade de teste montável e invisível/sem geometria própria.
- Testar entrada, saída, movimento para frente, para trás, lateral, subida e descida.
- Medir comportamento em primeira pessoa, terceira pessoa e multiplayer.
- Não substituir os itens equipáveis atuais antes de validar a experiência.

### Protótipo B — integração visual
- Verificar se os attachables continuam presos ao jogador durante a montaria.
- Verificar se é possível esconder ou substituir corretamente o modelo vanilla do jogador.
- Testar inclinação e rotação visual sem desalinhar capacete, tronco, braços e pernas.

### Protótipo C — dinâmica
- Implementar aceleração e desaceleração progressivas.
- Adicionar inclinação nas curvas e postura horizontal em velocidade.
- Testar rotações completas e orientação invertida; separar claramente rotação visual de física real.
- Adicionar propulsores, efeitos e frenagem.

### Protótipo D — estabilidade
- Testar Android touch, multiplayer, colisões, desmontagem e reconexão.
- Só então integrar o sistema ao addon principal.

## Dependência antes do primeiro protótipo

Confirmar a versão exata do Minecraft Bedrock que será usada no Android. O componente de controle aéreo documentado exige formato 1.21.90 ou superior; o projeto atual ainda declara `min_engine_version` 1.20.30. Aumentar esse requisito pode excluir instalações mais antigas, então não fazer essa alteração sem confirmar a versão-alvo.

## Referências técnicas

- Microsoft Learn — [minecraft:input_air_controlled](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/entityreference/examples/entitycomponents/minecraftcomponent_input_air_controlled?view=minecraft-bedrock-stable)
- Bedrock Wiki — [Riding Flying Entities](https://wiki.bedrock.dev/entities/flying-entities)
- Referência de inspiração visual: Do a Barrel Roll (Minecraft Java). O objetivo é aproveitar a ideia de orientação e rotação corporal livre, sem assumir que a implementação Java possa ser portada diretamente para Bedrock.
