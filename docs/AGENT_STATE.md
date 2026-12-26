# AGENT_STATE

## Phase
- CArsi v1.0.0: .plugin rebuilt as single-text file; catalog updated.

## Last commit
- `3d4bc65` docs: note release v1.0.0 created and asset upload blocked.

## Known facts
- `carsi.plugin` is now a single UTF-8 Python text file (was ZIP): plugin.py
  + carsi_calc.py merged, metadata dunders at top. Compiles; no binary.
- sha256 `e147ecdf4581bcd700318bb6ef15dbb7cccbedc325b6cb554ece1d43d331d57c`, 7893 B.
- `extera-plugins.json` updated (sha256/size); file URL unchanged.
- Release v1.0.0 exists (id 498847536): releases/tag/v1.0.0. Asset still not
  attached — uploads.github.com egress-blocked; api.github.com POST 404.
- Source still split as `plugin.py` + `carsi_calc.py`; tests unchanged (10 pass).
- PR #1 open on branch `arena/63762f53-extera-carsi`.

## Open questions
- Need uploads.github.com access to attach the corrected .plugin to the release.

## Next step
- Upload corrected carsi.plugin to Release v1.0.0 from an unblocked host.
