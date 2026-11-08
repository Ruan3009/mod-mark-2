# Iron Man Mark II — Minecraft Bedrock

Projeto em desenvolvimento de uma armadura inspirada na Mark II (2008), para Minecraft Bedrock/Android.

## Estado atual — 08/11/2026

A fonte integrada Geometry v11.2 + Animation Library v3.1 já está preservada no repositório:
- mark2_v11_2_animation_v3_1_recovered.bbmodel: fonte editável integrada do Blockbench.
- 54 grupos/bones, 225 cubos, 3 texturas incorporadas e 461 animações.
- development/resource_pack/models/entity/mark2.geo.json: geometria unificada, geometry.mark2.armor, com 54 bones.
- development/resource_pack/animations/mark2.animation.json: exportação Bedrock com 461 clipes.

As fontes anteriores foram mantidas: models/mark2_core.bbmodel e models/mark2_core_review.bbmodel. O PR #1 de refinamento visual foi incorporado à branch principal.

## Integração dos quatro equipamentos

A branch de auditoria já contém quatro geometrias Bedrock separadas, derivadas da fonte v11.2, e os quatro attachables apontam para os IDs correspondentes:
- `geometry.mark2.v11_2.helmet`
- `geometry.mark2.v11_2.chestplate`
- `geometry.mark2.v11_2.leggings`
- `geometry.mark2.v11_2.boots`

Na revisão das geometrias separadas, encontrei 63 cubos de torso repetidos entre peitoral, leggings e botas. Removi os cubos duplicados apenas das geometrias de leggings e botas, mantendo os bones e a hierarquia de ligação. Contagens atuais: capacete 62 cubos, peitoral 113, leggings 40 e botas 10. A comparação das definições de cubos agora não encontra duplicações idênticas entre os quatro slots.

Os quatro attachables foram conferidos: cada identificador de item aponta para uma geometria existente. Também foram criados quatro arquivos de animação específicos por slot e um controlador compartilhado (`controller.animation.mark2.armor_movement`). Os attachables agora mapeiam os ciclos idle, walk e sprint para o controlador, usando `query.is_moving` e `query.is_sprinting`. As animações foram filtradas para bones existentes em cada geometria e os nomes do rig foram adaptados para a hierarquia Bedrock do equipamento. O vínculo passou na validação estrutural e no workflow; ainda precisa de teste visual dentro do jogo. No capacete, também foi conectado um controlador de abertura/fechamento da faceplate: agachar abre a máscara, levantar fecha. Ele usa clipes específicos de abertura, pose aberta e fechamento, e passou na validação estrutural.

## Auditoria de geometria

A validação da fonte integrada no Blockbench encontrou 0 erros e 20 avisos:
- 11 avisos de espessura inferior a 0,2 unidade em lentes, rebaixos e peças decorativas.
- 4 avisos de peças que não tocam o corpo principal, incluindo lentes e elementos faciais.
- 2 interpenetrações entre canelas e botas, com profundidade de 0,67 unidade.
- 3 avisos de simetria envolvendo trilho da bota e peças da máscara.

A validação passou sem erros críticos, mas os avisos pedem revisão visual. Alguns detalhes finos podem ser intencionais; não devem ser engrossados automaticamente.

Uma prévia frontal foi renderizada pelo Blockbench. Isso não substitui testes dentro do Minecraft Bedrock.

## Animações

A biblioteca completa mantém os 461 clipes e os 54 bones. A branch de correção trata os 23 avisos de *ground-sink* da auditoria inicial por meio de um script repetível executado no build: deslocamentos negativos do osso `root` deixam de empurrar a armadura para baixo do plano das solas; as descidas terminam no chão; rotações e flexões dos membros são preservadas; e, em `assembly_sequence`, as pernas entram pelos lados em vez de surgirem debaixo do piso.

O script faz uma amostragem geométrica independente a 24 fps, percorrendo os 225 cubos e as 23 animações afetadas, e interrompe o build se encontrar pontos abaixo de `y=0`. Também sincroniza a fonte Blockbench com o JSON Bedrock. O artefato do build inclui o `.bbmodel` corrigido. A validação oficial do Blockbench ainda precisa ser repetida quando o MCP estiver disponível; isso não substitui a revisão visual nem o teste no Minecraft.

## Pacotes e compatibilidade

Os Behavior/Resource Packs já contêm os quatro itens e attachables. Os manifests declaram mínimo 1.20.30. O plano de voo registra que minecraft:input_air_controlled exige formato 1.21.90 ou superior. Não elevar o mínimo do addon sem confirmar a versão-alvo.

A compilação do addon foi executada após a correção das geometrias por slot e terminou com sucesso. O workflow validou manifests, quatro itens, attachables ligados às quatro geometrias v11.2, geometria unificada e 461 clipes com referências aos 54 bones. Gerou os dois `.mcpack` e o artefato `Iron-Man-Mark-II-MCAddon` (103.072 bytes; SHA-256 `807009756c06f23e7fc08be1903c23888c333e7ac29bb8ba5f03dfae030cdd93`). Execução: https://github.com/Ruan3009/mod-mark-2/actions/runs/42510336155.

**Limite deste build:** a validação estrutural confirma os quatro mapeamentos para geometrias v11.2, a remoção das duplicações de torso e o vínculo dos ciclos de movimento. Isso ainda não comprova alinhamento visual, transições corretas ou renderização no personagem. Não foi feito teste real dentro do Minecraft Android.

## Próximas etapas

1. Separar a geometria v11.2 em capacete, peitoral/braços, leggings e botas, preservando a hierarquia e os pivôs necessários.
2. Atualizar os quatro attachables para os novos IDs e conferir o alinhamento no esqueleto do jogador.
3. Ligar seletivamente as animações úteis aos attachables e organizar os controladores/condições.
4. Revisar os avisos de geometria em vistas frontal, traseira e laterais.
5. Gerar novamente o pacote e validar JSON, referências, manifests e arquivos gerados.
6. Só depois avançar para voo, propulsores e efeitos.

O planejamento técnico do voo está em docs/FLIGHT_SYSTEM.md. A implementação aguarda a integração visual básica e a confirmação da versão-alvo do Bedrock.