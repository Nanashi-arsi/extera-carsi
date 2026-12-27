# AGENT_STATE

## Phase
- CArsi v1.0.0: меню регистрируется защитно (_register_chat_menu).

## Last commit
- `f7508a5` fix: replace self.config with on_settings_loaded lifecycle.

## Known facts
- Исправлено `AttributeError: 'CArsi' object has no attribute
  'add_chat_action_menu_item'`. Метод не существует в SDK. Регистрация меню теперь
  защитная: `_register_chat_menu()` перебирает candidate-имена через getattr и
  пропускает при несовпадении — плагин не падает, команда .table — основной триггер.
- `add_on_send_message_hook()` отрабатывает (валидный метод SDK).
- carsi.plugin: UTF-8, `__requirements__=[]`, без self.config. 10/10 тестов.
- Новый sha256 `904668d49ac4d5670c5dcba1eb33acaadfea61c0c476af82a98135d549af3aca`, 8579 B.
- extera-plugins.json обновлён. Release v1.0.0: ассет не прикреплён (эгресс-блок).

## Open questions
- Истинное имя метода меню SDK и сигнатуры ui.* / event.me.id не проверены на устройстве.

## Next step
- Коммит+пуш; скачать новый carsi.plugin, установить, проверить .table.
