# AGENT_STATE

## Phase
- Перепроверен механизм логирования; добавлены лог на earliest стадиях.

## Last commit
- `69ce262` fix: multi-channel logcat logging.

## Known facts
- _log(): android.util.Log.i("plugin.carsi") -> self.logger.info -> android_utils.log.
- Добавлены точки логирования: on_plugin_load (loaded/hook registered/menu),
  начало on_send_message_hook (hook fired + message repr), skip-логи.
- Теперь видно: загрузился ли плагин, вызван ли хук, какой текст пришёл,
  сработала ли команда — даже если диалог не открывается.
- Если после фильтра по plugin.carsi строк CArsi нет вовсе — значит
  установлена старая версия без _log; переустановка обязательна.
- carsi.plugin: UTF-8, `__requirements__=[]`. 10/10 тестов.
- sha256 `88893c087324b356204fb4e12e307f3035bcf64a0300ed43c9fadddd934c152e`, 15891 B.
- extera-plugins.json обновлён. Release v1.0.0: ассет не прикреплён.

## Next step
- Коммит+пуш. Установить, фильтровать logcat по plugin.carsi, скинуть строки.
