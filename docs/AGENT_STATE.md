# AGENT_STATE

## Phase
- CArsi exteraGram plugin implemented; tests passing; PR pending.

## Last commit
- `d38a3c1` docs: initialize AGENT_STATE contract tracking (pre-task).

## Known facts
- Branch `arena/63762f53-extera-carsi` active, from `main` (`b84cf6b`).
- Plugin metadata: id `carsi`, name `CArsi`, author `Nanashi-Arsi`, v `1.0.0`,
  sdk `>=1.4.4.3`, app `>=12.5.1`.
- `plugin.py`: SDK wiring — `on_send_message_hook` (HookStrategy.CANCEL),
  `MenuItemType.CHAT_ACTION_MENU` "CArsi", BottomSheet UI via exteragram-alib.
- `carsi_calc.py`: pure Python calc (parse, totals, Markdown); no SDK/network.
- Command default `.table`, stored in config, editable via Settings "Command".
- Results only in BottomSheet; "Save to Saved Messages" targets `me.id` only.
- `tests/test_carsi_calc.py`: 8 tests, all passing; both modules compile.

## Open questions
- Exact exteragram SDK import paths/signatures unverified (SDK not in sandbox).

## Next step
- Commit, push, open PR against `Nanashi-arsi/extera-carsi` main.
