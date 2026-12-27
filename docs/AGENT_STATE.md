# AGENT_STATE

## Phase
- Переписан плагин по реальным сигнатурам SDK 1.4.4.3.

## Last commit
- `909e4df` fix: make on_send_message hook defensive.

## Known facts
- Причина «команда не работает»: хук назывался on_send_message, но SDK вызывает
  **on_send_message_hook(self, account, params)**; текст — **params.message**.
  Хук не срабатывал → .table ничего не делал.
- Переписано по официальным докам: add_on_send_message_hook() (no args),
  CANCEL через HookResult(strategy=HookStrategy.CANCEL).
- UI: ui.alert.AlertDialogBuilder + android EditText/LinearLayout,
  контекст — get_last_fragment().getParentActivity(); настройки — create_settings
  + get_setting/set_setting (вместо on_settings_loaded).
- Меню: add_menu_item + MenuItemData(MESSAGE_CONTEXT_MENU) защитно.
- Save: self.client(account).get_user_config().getCurrentUser(); send_text(me.id, body).
- carsi.plugin: UTF-8, `__requirements__=[]`. 10/10 тестов.
- sha256 `6c7d3285a95a178754af415d93ed5b2f543f05d71737ef4d1ab2024c34c80af8`, 12755 B.
- extera-plugins.json обновлён. Release v1.0.0: ассет не прикреплён.

## Next step
- Коммит+пуш; скачать carsi.plugin, установить, проверить .table.
