# Iron Man Mark II — Minecraft Bedrock

Projeto em desenvolvimento de uma armadura inspirada na Mark II (2008), para Minecraft Bedrock/Android.

## Base confirmada

A versão de referência fornecida pelo usuário é `1.0.9`, no arquivo `Iron_Man_Mark_II_Test(5).mcaddon`. Os manifests originais de Resource Pack e Behavior Pack foram conferidos como `[1, 0, 9]`. Builds anteriores 98 e 1.0.1 não devem ser usadas como base para esta linha de trabalho.

## Atualização 1.0.11 — Player Fit e ícones

Foi gerado localmente `Iron_Man_Mark_II_v1.0.11_PlayerFit_Icons.mcaddon`, derivado diretamente do pacote 1.0.9 anexado nesta conversa.

Alterações:
- Folga geométrica pequena e localizada no capacete, preservando largura e faceplate.
- Margem adicional controlada nos shells dos braços, ombros, coxas, canelas e pés para reduzir a passagem do modelo do Steve.
- Ícone das botas: removido o efeito azul/branco dos emissores, substituindo os pixels por tons metálicos neutros.
- Ícone do capacete: os pixels luminosos foram deslocados 2 pixels para baixo, para aproximá-los da linha dos olhos em vez da testa.
- Manifests Resource e Behavior atualizados em conjunto para `[1, 0, 11]`; UUIDs e dependência entre packs preservados.

Validação automatizada local: todos os JSONs foram analisados; os manifests foram conferidos; os quatro attachables continuam apontando para geometrias existentes; os PNGs dos ícones foram reabertos com sucesso. **Não foi possível testar renderização/oclusão dentro do Minecraft Bedrock nem validar o encaixe com um player real nesta etapa.** Portanto, a redução de clipping é uma tentativa geométrica controlada, não uma confirmação de que o Steve deixou de atravessar a armadura.

O pacote `.mcaddon` gerado foi disponibilizado como artefato nesta conversa. O arquivo binário ainda não foi commitado no GitHub; este README registra as alterações e a validação realizada.

## Fonte e histórico do projeto

A fonte integrada Geometry v11.2 + Animation Library v3.1 e o pipeline de validação continuam preservados no repositório. Não substituir a base 1.0.9 por builds antigas.