# Iron Man Mark II — Minecraft Bedrock

Addon da armadura Iron Man Mark II (2008), para Minecraft Bedrock/Android.

## Versão 1.0.13 — Player Fit + Thruster Pixels

A versão 1.0.13 foi construída diretamente sobre o pacote 1.0.12. Resource Pack e Behavior Pack foram atualizados em conjunto.

### Alterações

- **Capacete:** correção da exportação que havia deixado a parte principal com cerca de 7,24 unidades de altura. O conjunto da cabeça foi ampliado proporcionalmente, mantendo a faceplate e as peças articuladas alinhadas.
- **Braços:** aumento moderado e simétrico dos bones de braço superior e antebraço.
- **Pernas:** aumento moderado e simétrico de coxas e canelas.
- **Propulsores das botas:** textura própria em pixel art, com ciano menos saturado e sem o halo circular liso anterior.
- **Repulsores das mãos:** não foram modificados nesta revisão.

### Referência de proporções

O modelo padrão Bedrock usa cabeça 8×8×8, tronco 8×12×4 e braços/pernas clássicos 4×12×4; o braço slim usa 3×12×4. A geometria foi comparada com as dimensões do player e com o projeto v11.2 no Blockbench.

Referências:
- Mojang Bedrock Samples — geometry.humanoid: https://github.com/Mojang/bedrock-samples/blob/main/resource_pack/models/mobs.json
- Mojang Bedrock Samples — player armor: https://github.com/Mojang/bedrock-samples/blob/main/resource_pack/models/entity/player_armor.json
- Bedrock Wiki — Player Geometry: https://wiki.bedrock.dev/visuals/player-geometry.html

### Verificações

- 17 JSONs do Resource Pack e 6 JSONs do Behavior Pack analisados sem erros.
- Header e módulos dos dois manifests em [1, 0, 13].
- Dependência do Behavior Pack para o Resource Pack sincronizada em [1, 0, 13].
- Os quatro attachables continuam apontando para geometrias existentes.
- Pacote interno e arquivos .mcpack passaram no teste CRC do ZIP.
- Textura dos propulsores: PNG RGBA 64×64, pixel art gerada com ampliação nearest-neighbor.

**Limitação:** não foi possível testar a build dentro do Minecraft Bedrock com um jogador real. As verificações são estruturais e geométricas; não confirmam que todo clipping foi eliminado.

Arquivo entregue nesta conversa: `Mark_II_v1.0.13_Download.mcaddon`.
SHA-256: `61e8701c32239243c84b71532e6d98c0fe1bc488b9acad85968d83eb76039dbe`.

O repositório contém o registro e a verificação desta revisão. O binário .mcaddon não foi anexado ao GitHub porque as ações GitHub disponíveis nesta conexão não oferecem envio de assets binários.
