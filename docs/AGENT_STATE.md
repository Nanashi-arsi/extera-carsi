# AGENT_STATE

## Phase
- CArsi v1.0.0: init/__init__ removed; lifecycle via on_plugin_load only.

## Last commit
- `7f9b036` fix: add init(context) lifecycle to CArsi, delegate from __init__.

## Known facts
- Removed `__init__`/`init` (SDK instantiates with no args, calls on_plugin_load).
  `class CArsi(BasePlugin)` with `command = DEFAULT_COMMAND` class attr.
- `on_plugin_load(self)`: loads command from config, calls `add_on_send_message_hook()`
  (no args) and `add_chat_action_menu_item(PLUGIN_NAME, self.chat_action)`.
- `on_send_message` returns HookResult.CANCEL/CONTINUE. HookStrategy import retained.
- No `exteragram.*`/`alib` imports. `__requirements__ = []`. UI via ui.* dialogs.
- Calculator logic + tests unchanged (10 pass). `carsi.plugin` compiles, UTF-8.
- New sha256 `52090014a426144830af8357450c1f127fed668fb4da98ffbd61031d786d9a14`, 7508 B.
- `extera-plugins.json` updated. Release v1.0.0 exists; asset not attached. PR #1 open.

## Open questions
- ExteraGram BasePlugin method names (`add_on_send_message_hook` no-arg,
  `add_chat_action_menu_item`, `self.config`) still assumed — verify.

## Next step
- Commit + push; attach corrected .plugin to Release v1.0.0 from unblocked host.
