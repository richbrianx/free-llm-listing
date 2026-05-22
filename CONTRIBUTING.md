# Contributing

Thanks for considering a contribution. This repo is **data-driven**: all provider info lives in [`data/providers.json`](data/providers.json). Both READMEs and the model matrix are auto-generated from that file via CI.

## Quick rules

- Don't edit `README.md`, `README.id.md`, or `docs/model-matrix.md` by hand. They are regenerated.
- Edit `data/providers.json` only.
- Run validation and build locally before opening a PR.
- Translations (English/Indonesian wording) live in `scripts/build_readme.py` under `I18N`.

## Adding a new provider

1. Open `data/providers.json` and append a new entry. See the schema in any existing entry — required keys are `id`, `name`, `homepage`, `free_tier`.

2. Use one of these `free_tier.type` values:
   - `free_forever` — no card, no expiration
   - `free_credits` — finite credits but no expiration
   - `trial` — credits or access expire after N days
   - `discontinued` — was free, no longer

3. For each model, include at minimum `id` and `context` (in tokens).

4. Validate locally:
   ```bash
   python scripts/validate.py
   ```

5. Build:
   ```bash
   python scripts/build_readme.py
   python scripts/build_matrix.py
   ```

6. Commit `data/providers.json` AND the regenerated `README.md`, `README.id.md`, `docs/model-matrix.md`.

## Updating an existing provider

Edit the entry in `data/providers.json` and follow steps 4–6 above.

## Reporting outdated info

Open an issue with the provider name and what changed. PRs preferred.

## Translation

To add another language:
1. Add a new key to `I18N` in `scripts/build_readme.py` (e.g. `"ja"`)
2. Translate every key
3. Add a `build("ja")` call and write to `README.ja.md` in `main()`
4. Update CI workflow to commit the new README

## License

Code: MIT. Data: CC-BY-4.0. See `LICENSE`.
