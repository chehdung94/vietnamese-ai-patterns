# Core Detection Workflow

1. Identify language (`auto`, `vi`, or `en`).
2. Load matching language pack from `scripts/data/{language}_patterns.json`.
3. Count high, medium, and low severity pattern matches.
4. Add structural signals such as very long sentences.
5. Convert weighted findings into a 0-100 AI-like pattern density score.
6. Report findings as pattern density, not proof of authorship.
