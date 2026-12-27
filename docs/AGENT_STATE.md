# AGENT_STATE

## Phase
- Плагин не запускается по .table — усиление хука.

## Last commit
- `164ff7f` fix: defensive chat-menu registration.

## Known facts
- Проблема: `.table` ничего не открывает. Шторки не при чем (нет настроек).
- Причина: хук on_send_message падал на event.message.text; engine глушит
  исключение, сообщение уходит CONTINUE — видно «ничего не происходит».
- Фикс 1: on_send_message в try/except, текст читается защитно, фолбэк → CONTINUE.
- Фикс 2: защитная регистрация `_register_send_hook` (с callback, потом без).
- carsi.plugin: UTF-8, `__requirements__=[]`, без self.config. 10/10 тестов.
- Новый sha256 `fe188f66410f10c5537263ac725594adf2be85e0a790e05c8b633de3f8cd02ee`, 9771 B.
- extera-plugins.json обновлён. Release v1.0.0: ассет не прикреплён.

## Open questions
- add_on_send_message_hook сигнатура + ui.* проверятся на устройстве.

## Next step
- Коммит+пуш; скачать carsi.plugin, установить, проверить .table.
