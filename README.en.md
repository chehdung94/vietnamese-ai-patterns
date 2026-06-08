<p align="right">
  <a href="./README.md">Tiếng Việt</a>
  |
  <a href="./README.en.md"><strong>English</strong></a>
</p>

<div align="center">

# Vietnamese AI Patterns

**AI writing pattern detection skill for Vietnamese, with English beta and multilingual-ready language packs**

[![Version](https://img.shields.io/badge/version-1.3.0-blue.svg)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)](LICENSE)
[![Languages](https://img.shields.io/badge/languages-vi%20stable%20%7C%20en%20beta-orange.svg)](references/languages/)
[![Architecture](https://img.shields.io/badge/architecture-core%20%2B%20language%20packs-purple.svg)](docs/architecture/multilingual-ai-patterns-design.md)

[Docs](#docs) - [Install](#install) - [Usage](#usage) - [Contributing](#contributing)

</div>

---

## Overview

**Vietnamese AI Patterns** helps detect the density of AI-like writing signs. Vietnamese is the stable language pack; English is beta; the repo uses a Core + Language Packs architecture for future multilingual expansion.

### Highlights

- **20+ Vietnamese patterns** - detect AI-like signs across three severity levels
- **English beta language pack** - detect English AI-like writing signs based on public pattern guidance
- **Multilingual-ready architecture** - shared workflow plus language packs
- **Semantic analysis guidance** - deeper checks beyond regex matching
- **Scoring framework** - 0-100 AI-likeness score with confidence notes
- **Full review workflow** - paragraph-level and document-level review
- **Context guides** - Technical, Business, Academic, Creative, and Wikipedia-style review

### Supported languages

| Language | Status | Main docs |
|----------|--------|-----------|
| Vietnamese (`vi`) | Stable | `references/languages/vi/` |
| English (`en`) | Beta | `references/languages/en/` |
| Auto routing (`auto`) | Basic heuristic | `references/core/language-routing.md` |

### Repository layout

```text
references/core/              Shared workflow, scoring, false-positive guidance
references/languages/vi/      Vietnamese pattern catalog and context guides
references/languages/en/      English beta pattern catalog and context guides
scripts/data/                 Machine-readable JSON/regex pattern packs
scripts/detectors/            Language-specific detector modules
tests/                        Public sanitized tests and samples
```

### Script quick use

Create or provide a UTF-8 text file, then run:

```bash
python scripts/analyze_text.py input.txt --language auto
python scripts/analyze_text.py input.txt --language vi
python scripts/analyze_text.py input.txt --language en
python scripts/analyze_text.py input.txt --language en | python scripts/generate_report.py - quick
python scripts/analyze_text.py input.txt --language en | python scripts/generate_report.py - detailed
```

Supported `--language` values:

- `auto` - basic heuristic routing
- `vi` - Vietnamese language pack
- `en` - English beta language pack

**Safety note:** this repository is intended for public skill code, documentation, and sanitized samples only. Do not commit private reports, exports, logs, prompts, client data, or organization-specific materials. The score describes pattern density, not proof of AI authorship.

---

## Quick start for users and AI agents

Use this section when reading the repository from a fresh clone.

### 1. Clone

```bash
git clone https://github.com/yourusername/vietnamese-ai-patterns.git
cd vietnamese-ai-patterns
```

### 2. Check runtime

The core scripts use Python standard library modules only. Python 3.10+ is recommended.

```bash
python --version
```

For running tests, install `pytest` if it is not already available:

```bash
python -m pip install pytest
```

### 3. Run an analysis

```bash
python scripts/analyze_text.py tests/samples/en/ai_like.txt --language en
python scripts/analyze_text.py tests/samples/vi/ai_like.txt --language vi
python scripts/analyze_text.py tests/samples/en/ai_like.txt --language auto
```

### 4. Generate a report

```bash
python scripts/analyze_text.py tests/samples/en/ai_like.txt --language en | python scripts/generate_report.py - quick
python scripts/analyze_text.py tests/samples/vi/ai_like.txt --language vi | python scripts/generate_report.py - detailed
```

### 5. Run tests

```bash
python -m pytest
```

### 6. Use as an AI-agent skill

AI agents should read these files in order:

1. `SKILL.md` - activation rules, output style, and detection layers
2. `WORKFLOW.md` - document review workflow
3. `references/core/language-routing.md` - choose `vi`, `en`, or `auto`
4. `references/core/severity-framework.md` - scoring semantics
5. `references/languages/vi/ai-patterns-catalog.md` or `references/languages/en/ai-patterns-catalog.md` - selected language patterns
6. Context guide under `references/languages/<language>/context-guides/` if the user provides a specific writing context

Agent rule of thumb: provide a quick assessment by default, and generate a detailed markdown report only when the user requests it.

---

## Install

### Option A: Use the command-line tools

```bash
git clone https://github.com/yourusername/vietnamese-ai-patterns.git
cd vietnamese-ai-patterns
python scripts/analyze_text.py tests/samples/en/ai_like.txt --language en
```

Basic analysis does not require package installation because the scripts use Python standard library modules.

### Option B: Use as an AI-agent skill

1. Clone or download this repository.
2. Add the repository folder to your agent's skill/rules/knowledge location according to that agent's documentation.
3. Ensure the agent can read at least:
   - `SKILL.md`
   - `WORKFLOW.md`
   - `references/core/`
   - `references/languages/`
4. Restart or reload the agent session if required by your tool.
5. Ask the agent to use `vietnamese-ai-patterns` for Vietnamese or English AI-writing-pattern review.

### Option C: Use in Cursor-style rules

1. Clone or download this repository.
2. Open your assistant or editor rule settings.
3. Add [`SKILL.md`](SKILL.md) as the main rule or skill instruction.
4. Keep the `references/` and `scripts/` folders available so the agent can inspect catalogs, workflow, and examples.

---

## Usage

### Basic assistant prompts

After setup, ask your AI assistant:

```text
"Check whether this paragraph has AI-like writing signs."
"Review this email and make it sound more natural."
"Analyze this report."
"Does this document look AI-written?"
```

### Full workflow

The skill follows [WORKFLOW.md](WORKFLOW.md) with **language routing + pattern review**:

```text
0. LANGUAGE ROUTING
   - Choose vi / en / auto
   - For mixed or very short text: report low confidence

1. DOCUMENT ANALYSIS
   - Identify document type + initial scan
   - Choose the matching context guide

2. PARAGRAPH REVIEW
   - Pattern detection by language pack
   - Semantic analysis + false-positive check

3. DOCUMENT-LEVEL ASSESSMENT
   - Summarize pattern-density score
   - Clarify that score is not proof of AI authorship

4. REVISION SUGGESTIONS
   - Must fix / Should fix / Optional
   - Human-style rewrite suggestions
```

[See detailed workflow](WORKFLOW.md) | [See examples](EXAMPLE_USAGE.md)

## Docs

### Main docs

| File | Description |
|------|-------------|
| [`SKILL.md`](SKILL.md) | Main skill instructions and detection layers |
| [`WORKFLOW.md`](WORKFLOW.md) | Full document review workflow |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history |

### References

| File | Description |
|------|-------------|
| [`EXAMPLE_USAGE.md`](EXAMPLE_USAGE.md) | Detailed usage examples |
| [`references/research-foundation.md`](references/research-foundation.md) | Research source summary |
| [`references/core/detection-workflow.md`](references/core/detection-workflow.md) | Shared detection workflow |
| [`references/core/severity-framework.md`](references/core/severity-framework.md) | Shared scoring framework |
| [`references/core/semantic-analysis.md`](references/core/semantic-analysis.md) | Shared semantic analysis guidance |
| [`references/languages/vi/ai-patterns-catalog.md`](references/languages/vi/ai-patterns-catalog.md) | Vietnamese pattern catalog |
| [`references/languages/en/ai-patterns-catalog.md`](references/languages/en/ai-patterns-catalog.md) | English beta pattern catalog |
| [`references/videtect-research.md`](references/videtect-research.md) | ViDetect Dataset notes |

### Context guides

| Context | File |
|---------|------|
| VI Technical | [`technical-writing.md`](references/languages/vi/context-guides/technical-writing.md) |
| VI Business | [`business-communication.md`](references/languages/vi/context-guides/business-communication.md) |
| VI Academic | [`academic-papers.md`](references/languages/vi/context-guides/academic-papers.md) |
| VI Creative | [`creative-writing.md`](references/languages/vi/context-guides/creative-writing.md) |
| EN Technical | [`technical-writing.md`](references/languages/en/context-guides/technical-writing.md) |
| EN Business | [`business-communication.md`](references/languages/en/context-guides/business-communication.md) |
| EN Academic | [`academic-writing.md`](references/languages/en/context-guides/academic-writing.md) |
| EN Creative | [`creative-writing.md`](references/languages/en/context-guides/creative-writing.md) |
| EN Wikipedia | [`wikipedia-editing.md`](references/languages/en/context-guides/wikipedia-editing.md) |

---

## Supported patterns

Vietnamese stable pack includes high, medium, and low severity patterns such as puffery, marketing speak, rigid contrast structures, over-smooth rhythm, connector overuse, missing particles, missing reduplication, and classifier issues.

English beta pack includes general AI-like writing signs and Wikipedia-style review signs such as unsupported notability claims, authority stacking, generic disclaimers, citation artifacts, and heading artifacts.

[View Vietnamese catalog](references/languages/vi/ai-patterns-catalog.md) | [View English beta catalog](references/languages/en/ai-patterns-catalog.md)

## Research foundation

This skill combines several public research and practice sources:

| Source | Contribution | Details |
|--------|--------------|---------|
| **ViDetect Dataset** | 20 patterns, top features | [Details](references/videtect-research.md) |
| **Multilingual-E5 & BERT** | Cross-lingual embeddings | Semantic analysis |
| **Wikipedia** | English AI-writing signs | English beta context guides |
| **Stylometry Research** | Writing style analysis | Deep semantic detection |
| **Vietnamese NLP** | Linguistic features | Particles, reduplication, classifiers |

The skill does not claim authorship attribution. It detects pattern density and asks reviewers to consider context and false positives.

[See full research summary](references/research-foundation.md)

---

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

### Ways to contribute

- **Bug reports** - missed patterns, false positives, documentation issues
- **Feature proposals** - new language packs, context guides, scoring improvements
- **Documentation** - examples, clearer explanations, public-safe samples
- **Research** - sanitized datasets, papers, evaluation notes

### Safety for public examples

Only submit sanitized or synthetic examples. Do not include client data, internal documents, logs, prompts, exports, private messages, names, emails, account IDs, or confidential context.

---

## Contributors

See [CONTRIBUTORS.md](CONTRIBUTORS.md).

---

## License

[Apache License 2.0](LICENSE) (c) 2026 Vietnamese AI Patterns Contributors

---

<div align="center">

**[Back to top](#vietnamese-ai-patterns)**

Made for multilingual AI-writing-pattern review

</div>

