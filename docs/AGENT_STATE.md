# AGENT_STATE

## Phase
- CArsi v1.0.0: init(context) lifecycle fix added; .plugin rebuilt.

## Last commit
- `2e130e9` fix: remove alib dep, use ui.* dialogs, fix __requirements__ dunder.

## Known facts
- Fixed TypeError: `CArsi.init()` missing context. `__init__(context, *args, **kwargs)`
  delegates to `init(context, *args, **kwargs)`, which calls `super().__init__(...)`
  and loads the configured command.
- No `exteragram.*`/`alib` imports. `CArsi(BasePlugin)`; hook in `on_plugin_load`.
- `__requirements__ = []` dunder; UI via `ui.input`/`ui.alert`/`ui.confirm`.
- Calculator logic + tests unchanged (10 pass). `carsi.plugin` compiles, UTF-8.
- New sha256 `30c91a1c20d6a5b4ed41d8869481a0b8014a28067a08c4da5dce6feda8978080`, 7820 B.
- `extera-plugins.json` updated. Release v1.0.0 exists; asset not attached
  (uploads.github.com egress-blocked). PR #1 open.

## Open questions
- ExteraGram `init`/`__init__` lifecycle and ui.* signatures still assumed.

## Next step
- Commit + push; attach corrected .plugin to Release v1.0.0 from unblocked host.
