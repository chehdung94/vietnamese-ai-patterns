# Multilingual AI Patterns Design

Chosen architecture: Core + Language Packs.

Core:

- Shared scoring
- Report format
- False-positive guidance
- Language routing
- Common workflow

Language packs:

- Pattern catalog markdown
- JSON pattern data
- Context guides
- Scoring adjustments
- Detector module if special logic is needed

Current packs:

- Vietnamese (`vi`)
- English (`en`, beta)

Future language onboarding:

1. Add `scripts/data/{lang}_patterns.json`.
2. Add `scripts/detectors/{language}.py`.
3. Add language route in `scripts/analyze_text.py`.
4. Add docs under `references/languages/{lang}/`.
5. Add tests and sanitized samples.
