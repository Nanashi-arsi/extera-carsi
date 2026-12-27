# AGENT_STATE

## Phase
- CArsi v1.0.0: код и упаковка готовы; Release-описание обновлено; ассет не прикреплён.

## Last commit
- `acf8b9f` fix: drop init/__init__, register hook/menu in on_plugin_load only.

## Known facts
- Финальный carsi.plugin: UTF-8 текст, `__requirements__=[]`, импорты base_plugin/
  ui.settings/ui; без exteragram.*/alib. on_plugin_load + ui.* диалоги. 10/10 тестов.
- sha256 `52090014a426144830af8357450c1f127fed668fb4da98ffbd61031d786d9a14`, 7508 B.
- Release v1.0.0 (id 498847536): описание переписано (убран «BottomSheet», диалоги).
- Ассет carsi.plugin НЕ прикреплён — uploads.github.com эгрессом блокируется (EOF);
  api.github.com POST /assets → 404. Нужен ручной аплейд (GitHub UI) или raw/main.
- Локальная ветка приведена к удалённой (acf8b9f); работа также в main.

## Open questions
- SDK-сигнатуры не проверены на устройстве (add_on_send_message_hook без аргументов,
  add_chat_action_menu_item, self.config, ui.*, event.me.id).

## Next step
- Ручное прикрепление carsi.plugin к Release v1.0.0; установка на устройство и
  проверка .table (при ошибке SDK — скинуть лог для доработки).
