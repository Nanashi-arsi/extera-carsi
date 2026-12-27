# AGENT_STATE

## Phase
- CArsi v1.0.0: убран self.config; настройки через on_settings_loaded.

## Last commit
- `ffaa8de` docs: update state after release notes edit and asset-attach attempt.

## Known facts
- Исправлено `AttributeError: 'CArsi' object has no attribute 'config'` — в реальном
  SDK нет self.config. Настройки через lifecycle `on_settings_loaded(settings)`
  (dict из config/settings.json); `on_settings_changed` обновляет self.command.
- `on_plugin_load`: только add_on_send_message_hook() + add_chat_action_menu_item.
- carsi.plugin: UTF-8, `__requirements__=[]`, без self.config. 10/10 тестов.
- Новый sha256 `a2030bad23d6b3a72e8413f47bd08dbc66dc732debd8872fca6f4c05afccec42`, 7702 B.
- extera-plugins.json обновлён. Release v1.0.0: ассет не прикреплён (эгресс-блок).

## Open questions
- Persist-ли настройки автоматически в on_settings_changed (или нужен save);
  сигнатуры ui.* и event.me.id всё ещё не проверены на устройстве.

## Next step
- Коммит+пуш; скачать новый carsi.plugin, установить, проверить .table.
