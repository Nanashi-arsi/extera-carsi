# AGENT_STATE

## Phase
- CArsi v1.0.0: imports fixed for real SDK; single-text .plugin rebuilt.

## Last commit
- `7670801` fix: rebuild carsi.plugin as single UTF-8 text file (not ZIP).

## Known facts
- Imports now: `base_plugin` (BasePlugin/HookResult/HookStrategy),
  `ui.settings` (Header/Input/Text), `alib` (BottomSheet widgets).
  No `exteragram.sdk`/`exteragram.alib` imports. `requirements=["exteragram-alib"]`.
- `CArsi(BasePlugin)`; hook registered via `add_on_send_message_hook()` in
  `on_plugin_load`; menu via `add_chat_action_menu_item()`.
- Calculator logic + tests unchanged (10 pass). `carsi.plugin` compiles, UTF-8.
- New sha256 `7818676982aded4054b77a18af387d48d9a8390033c7a4879fe650e990517a42`, 7894 B.
- `extera-plugins.json` updated. Release v1.0.0 exists; asset still not attached
  (uploads.github.com egress-blocked). PR #1 open.

## Open questions
- BasePlugin method names (`get_settings`, `add_chat_action_menu_item`,
  `event.me.id`) assumed — verify against real SDK.

## Next step
- Commit + push; then attach corrected .plugin to Release v1.0.0.
