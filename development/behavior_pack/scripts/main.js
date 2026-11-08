import { world, ItemStack } from "@minecraft/server";
import { ActionFormData } from "@minecraft/server-ui";

const DIAGNOSTIC_BOOK = "mark2:diagnostic_book";
const ARMOR_IDS = [
  ["Capacete", "mark2:mark2_helmet"],
  ["Peitoral", "mark2:mark2_chestplate"],
  ["Calças", "mark2:mark2_leggings"],
  ["Botas", "mark2:mark2_boots"]
];

function check(label, ok, detail) {
  return { label, ok, detail };
}

function runChecks(player, usedItem) {
  const results = [];

  results.push(check(
    "Livro de diagnóstico",
    usedItem?.typeId === DIAGNOSTIC_BOOK,
    usedItem?.typeId === DIAGNOSTIC_BOOK
      ? "O jogo reconheceu o item correto."
      : "O evento foi recebido, mas o item não corresponde ao livro."
  ));

  results.push(check(
    "Script do addon",
    true,
    "O evento de uso do item foi executado; o script está ativo."
  ));

  let inventory;
  try {
    inventory = player.getComponent("minecraft:inventory")?.container;
    results.push(check(
      "Inventário do jogador",
      !!inventory,
      inventory ? "O container do inventário foi acessado." : "O componente de inventário não foi encontrado."
    ));
  } catch (error) {
    results.push(check("Inventário do jogador", false, String(error)));
  }

  for (const [label, id] of ARMOR_IDS) {
    try {
      // Construction checks whether the custom item identifier is registered.
      const probe = new ItemStack(id, 1);
      results.push(check(
        label,
        probe.typeId === id,
        probe.typeId === id ? id + " foi reconhecido pelo jogo." : "O identificador retornado não corresponde."
      ));
    } catch (error) {
      results.push(check(label, false, "O jogo não conseguiu criar o item: " + String(error)));
    }
  }

  results.push(check(
    "Evento de interação",
    true,
    "world.afterEvents.itemUse disparou para este livro."
  ));

  results.push({
    label: "Modelos, attachables e visibilidade",
    ok: null,
    detail: "O Script API não consegue ler o resultado final do renderizador. É necessário conferir visualmente se a armadura aparece no personagem."
  });

  results.push({
    label: "Texturas e ícones",
    ok: null,
    detail: "O jogo não expõe ao script uma consulta confiável para confirmar se cada PNG foi carregado. Verifique os ícones e a textura no jogo."
  });

  return results;
}

function renderReport(player, results) {
  const passed = results.filter((entry) => entry.ok === true).length;
  const failed = results.filter((entry) => entry.ok === false).length;
  const pending = results.filter((entry) => entry.ok === null).length;

  const lines = [
    "§l§6IRON MAN MARK II — DIAGNÓSTICO§r",
    "",
    "§aOK: " + passed + "§r   §cFALHOU: " + failed + "§r   §eVERIFICAR: " + pending + "§r",
    ""
  ];

  for (const entry of results) {
    const status = entry.ok === true ? "§a[OK]§r" : entry.ok === false ? "§c[FALHOU]§r" : "§e[VERIFICAR]§r";
    lines.push(status + " §l" + entry.label + "§r");
    lines.push("§7" + entry.detail + "§r");
    lines.push("");
  }

  lines.push("§8Dica: copie o texto do relatório ou tire uma captura de tela para enviar o resultado.");

  const form = new ActionFormData()
    .title("Diagnóstico Mark II")
    .body(lines.join("\n"))
    .button("Executar diagnóstico novamente")
    .button("Fechar")
    .button("Enviar relatório no chat");

  form.show(player).then((response) => {
    if (response.canceled) return;
    if (response.selection === 0) {
      renderReport(player, runChecks(player, { typeId: DIAGNOSTIC_BOOK }));
      return;
    }
    if (response.selection === 2) {
      player.sendMessage("§6===== RELATÓRIO DE DIAGNÓSTICO MARK II =====");
      for (const entry of results) {
        const status = entry.ok === true ? "[OK]" : entry.ok === false ? "[FALHOU]" : "[VERIFICAR]";
        player.sendMessage(status + " " + entry.label + " — " + entry.detail);
      }
      player.sendMessage("§6===== FIM DO RELATÓRIO =====");
    }
  }).catch((error) => {
    player.sendMessage("§c[Mark II] Não foi possível abrir o menu: " + String(error));
  });
}

world.afterEvents.itemUse.subscribe((event) => {
  if (event.itemStack?.typeId !== DIAGNOSTIC_BOOK) return;
  const player = event.source;
  if (!player || player.typeId !== "minecraft:player") return;

  renderReport(player, runChecks(player, event.itemStack));
});
