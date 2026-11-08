# Iron Man Mark II — Minecraft Bedrock

Projeto em desenvolvimento de uma armadura inspirada na Mark II (2008), para Minecraft Bedrock/Android.

## Estado atual

## Atualização técnica — 08/11/2026

O workspace de modelagem contém o arquivo integrado **Iron Man Mark II — Geometry v11.2 + Animation Library v3.1**. A auditoria do arquivo registrou 54 grupos, 225 cubos, 3 texturas e 461 animações.

Foram atualizados e conferidos no GitHub:
- `development/resource_pack/models/entity/mark2.geo.json`: geometria completa exportada, 54 bones, 225 cubos, identificador `geometry.mark2.armor`.
- `development/resource_pack/animations/mark2.animation.json`: 461 clipes Bedrock.

**Atenção à diferença entre fonte e exportação:** `models/mark2_core.bbmodel` continua sendo o arquivo-fonte anterior (197 cubos). O arquivo integrado v11.2 + v3.1 ainda não foi enviado como `.bbmodel`; o conector de modelagem permitiu exportar os JSONs, mas não forneceu o conteúdo binário/textual bruto do projeto para transferi-lo ao GitHub. Portanto, não tratar o arquivo antigo como se fosse a versão integrada.

A geometria completa exportada também ainda precisa ser ligada à estrutura de quatro attachables: os attachables existentes apontam para geometrias separadas (`geometry.mark2.helmet`, `geometry.mark2.chestplate`, `geometry.mark2.leggings` e `geometry.mark2.boots`), enquanto o novo arquivo completo declara `geometry.mark2.armor`. A versão atual do pacote não deve ser considerada pronta para teste in-game até essa integração, os controladores de animação e a lógica de voo serem concluídos.

**Etapa 2 — modelagem e preparação do rig: em andamento.**

A etapa 2 ainda não está concluída. O trabalho atual é aumentar o nível de detalhe, preparar as peças para animações independentes e validar a aparência antes de iniciar a implementação dos sistemas de voo e montagem.

### Fonte atual do Blockbench

Auditoria dos arquivos no GitHub em 06/11/2026:

- 19 grupos e 197 cubos (201 elementos no total: 197 cubos + 4 locators).
- 4 locators técnicos para os repulsores das palmas e propulsores das solas.
- Duas texturas incorporadas: titânio escovado (256×256) e ciano emissivo (64×64).
- Resolução UV do projeto: 256×256; as 1.182 faces de cubos possuem coordenadas UV.
- Esqueleto com grupos independentes para braço superior, antebraço, mão, coxa, perna inferior e pé.
- Reforços mecânicos e visuais presentes em capacete, tórax, ombros, braços, mãos, pernas, joelhos, canelas e botas.
- Uma animação idle em loop de 2 segundos, com três keyframes de posição no grupo do torso.
- Quatro geometrias de equipamento: capacete, peitoral, leggings e botas. Contagem por geometria exportada: capacete 20, peitoral 125, leggings 97 e botas 69 cubos. Essas contagens não são aditivas: partes do torso são compartilhadas entre equipamentos.

## Validação e limitações

- Auditoria JSON/estrutural dos arquivos no GitHub: JSON válido; 0 UUIDs duplicados; 0 referências ausentes no outliner; 0 cubos degenerados; 1.182/1.182 faces com UV.
- As geometrias completas e separadas exportadas contêm, respectivamente, 197 cubos e 20/125/97/69 cubos por peça.
- Na última validação registrada pelo Blockbench, a estrutura passou sem erros e restaram 7 avisos de interseção em juntas/encaixes que exigem revisão visual. Essa validação não pôde ser repetida nesta revisão porque a conexão do Blockbench/MCP retornou falha de conexão.
- Nenhuma alteração de geometria foi feita nesta revisão: sem acesso à sessão/arquivo no Blockbench, não seria seguro ajustar silhueta, proporções ou UVs sem conferir o resultado.
- A renderização headless anteriormente falhou neste ambiente Android ARM64 pela ausência do módulo `android-arm64.dawn.node` do WebGPU.
- A inspeção visual dentro do Minecraft ainda não foi concluída; não há confirmação de fidelidade visual ou compatibilidade in-game.
- Ainda não existe pacote final `.mcaddon` validado dentro do jogo.

## O que falta na etapa 2

1. Refinar as proporções e silhueta comparando com referências da Mark II do filme.
2. Revisar visualmente capacete, tórax, ombros, juntas, mãos, pernas, botas e encaixes entre placas.
3. Melhorar detalhes mecânicos: pistões, articulações, painéis, recortes, parafusos e acabamento das placas, removendo interseções indevidas.
4. Revisar UVs e texturas por peça para reduzir repetição e dar aspecto de titânio metálico mais convincente.
5. Verificar visualmente todas as vistas e conferir o alinhamento das quatro peças equipáveis no jogador Bedrock.

## Planejamento da etapa 3

A pesquisa técnica de voo está documentada em [docs/FLIGHT_SYSTEM.md](docs/FLIGHT_SYSTEM.md), mas a implementação permanece aguardando a conclusão da etapa 2. A meta é voo tridimensional com postura horizontal, inclinação natural, aceleração progressiva, rotação visual, propulsores e frenagem.

## Arquivos principais

- `models/mark2_core.bbmodel`: fonte editável atual do Blockbench.
- `development/resource_pack/models/entity/mark2.geo.json`: geometria completa exportada.
- `development/resource_pack/models/entity/mark2_armor.geo.json`: geometrias separadas para as quatro peças equipáveis.
- `development/resource_pack/animations/mark2.animation.json`: animação Bedrock atual.
- `development/resource_pack/attachables/`: attachables das quatro peças.
- `development/resource_pack/textures/entity/mark2_titanium.png`: textura do material prateado/ciano.
- `development/behavior_pack/items/`: definições dos itens equipáveis.
