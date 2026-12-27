# AGENT_STATE

## Phase
- Лог не виден — усилены каналы записи + фильтр tag.

## Last commit
- `5c540bb` fix: log dialog build steps + bulletins fallback.

## Known facts
- Скинутый лог — только системные graphics/UI-строки, ни одной CArsi.
  Фильтр plugin.carsi не применён либо self.logger не пишет в этот tag.
- Фикс: _log() теперь пробует 3 канала: self.logger.info -> android.util.Log.i
  (tag plugin.carsi) -> android_utils.log. Так строка гарантированно в logcat.
- Хук срабатывает (CANCEL), но диалог не появляется — подозрение:
  get_last_fragment/getParentActivity отдаёт None.
- carsi.plugin: UTF-8, `__requirements__=[]`. 10/10 тестов.
- sha256 `350448454d101b16d0521764292acca5d25d7eba6fabf669d2b5a2397e06fe76`, 15089 B.
- extera-plugins.json обновлён. Release v1.0.0: ассет не прикреплён.

## Next step
- Коммит+пуш. Попросить фильтр logcat по CArsi и скинуть строки CArsi.
