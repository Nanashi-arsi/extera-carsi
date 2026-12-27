# AGENT_STATE

## Phase
- Хук срабатывает (CANCEL), но диалог не появляется — добавил логи.

## Last commit
- `f3ae3bc` rewrite: real SDK hook signature + AlertDialogBuilder UI.

## Known facts
- Hook now fires and cancels .table — сигнатура on_send_message_hook верна.
- Проблема: диалог не появляется. Причина: get_last_fragment/getParentActivity
  отдаёт None, или диалог падает на UI-thread и run_on_ui_thread глушит исключение.
- Фикс: добавлена логика в logcat (tag plugin.carsi) на каждом этапе
  (_log: command intercepted / Items dialog shown / error ...) и try/except
  вокруг построения диалогов + BulletinHelper.show_error в фолбэке.
- _activity() логирует, почему не получен Activity.
- carsi.plugin: UTF-8, `__requirements__=[]`. 10/10 тестов.
- sha256 `0988a6ef2fc41f8aecc12f8ddaa6a4e0e9b395aa4d120c5882b1d1fba39ba418`, 14686 B.
- extera-plugins.json обновлён. Release v1.0.0: ассет не прикреплён.

## Next step
- Коммит+пуш; скачать carsi.plugin, установить, отправить .table,
  прочитать лог logcat tag plugin.carsi, по числу строк понять где падает.
