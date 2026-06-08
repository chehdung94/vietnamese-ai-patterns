# Language Routing

Supported languages:

- `vi`: Vietnamese
- `en`: English
- `auto`: simple heuristic routing

Routing signals:

- Vietnamese diacritics increase Vietnamese score.
- Common Vietnamese function words increase Vietnamese score.
- Common English function words increase English score.

Future language packs should add their own detector module and `{lang}_patterns.json` file.
