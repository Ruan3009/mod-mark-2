# Iron Man Mark II — Minecraft Bedrock

Projeto em desenvolvimento de uma armadura inspirada na Mark II (2008), para Minecraft Bedrock/Android.

## Estado atual

**Etapa 2 — modelagem e preparação do rig: em andamento.**

A etapa 2 ainda não está concluída. O trabalho atual é aumentar o nível de detalhe, preparar as peças para animações independentes e validar a aparência antes de iniciar a implementação dos sistemas de voo e montagem.

### Fonte atual do Blockbench

- 19 grupos e 123 cubos.
- 4 locators técnicos para os repulsores das palmas e propulsores das solas.
- Duas texturas incorporadas: titânio escovado e ciano emissivo.
- Resolução UV de 256×256.
- Esqueleto com grupos independentes para braço superior, antebraço, mão, coxa, perna inferior e pé.
- Reforços visuais adicionados às lentes dos repulsores das palmas, às saídas de propulsão das botas e às grelhas traseiras.
- Quatro geometrias de equipamento: capacete, peitoral, leggings e botas.

## Validação e limitações

- Validação estrutural: 0 erros; há avisos de interseção em juntas e encaixes que ainda precisam de revisão visual.
- Simetria esquerda/direita aprovada pelo validador.
- A validação de animações da única animação existente não aponta erros, mas ainda não existem animações de voo ou de montagem.
- A renderização headless não funciona neste ambiente Android ARM64 porque o módulo `android-arm64.dawn.node` do WebGPU não está disponível.
- A inspeção visual dentro do Minecraft ainda não foi concluída.
- Ainda não existe pacote final `.mcaddon` testado.

## O que falta na etapa 2

1. Refinar as proporções e silhueta comparando com referências da Mark II do filme.
2. Melhorar detalhes mecânicos: juntas, pistões, painéis, recortes, parafusos e acabamento das placas.
3. Revisar UVs e textura para evitar repetição simples e dar aspecto de titânio metálico mais convincente.
4. Verificar visualmente todas as vistas, especialmente costas, mãos, botas e encaixes entre peças.
5. Conferir alinhamento das quatro peças equipáveis no jogador Bedrock.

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
