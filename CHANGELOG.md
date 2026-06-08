# Changelog

All notable changes to the Vietnamese AI Patterns skill.

## [1.3.0] - 2026-06-08

### Added
- English beta language pack for AI-like writing pattern detection.
- Multilingual-ready Core + Language Packs structure.
- Language routing with `--language auto|vi|en`.
- JSON pattern data under `scripts/data/`.
- Modular detectors under `scripts/detectors/`.
- Pytest coverage for Vietnamese, English, natural samples, business text, Wikipedia-style text, and Vietnamese technical text.
- Pre-publish checklist and sample detailed report.

### Changed
- `scripts/analyze_text.py` now supports Vietnamese and English.
- `scripts/generate_report.py` now supports JSON input from stdin using `-`.


## [1.2.0] - 2026-04-08

### Added
- **Complete Workflow** (`WORKFLOW.md`): 4-step document review process
  - Document Analysis
  - Paragraph-by-Paragraph Review
  - Document-Level Assessment
  - Human-Style Editing Suggestions
- **Semantic Analysis** (`references/core/semantic-analysis.md`): Deep semantic detection
  - Argument depth analysis
  - Human elements detection (personal voice, cultural references, emotional nuance)
  - Argument structure analysis
  - Confidence assessment framework
- **Creative Writing Context** (`references/languages/vi/context-guides/creative-writing.md`)
- **20 AI Patterns** (up from 12): Including Vietnamese-specific indicators
  - Overly Perfect Structure
  - Abstract Over Concrete
  - Overly Formal Connectors
  - Missing Vietnamese Particles
  - Missing Reduplication
  - Missing Classifier Words
  - Perfect Grammar (suspicious)
  - Lack of Personal Voice
- **Research-Based Detection**: ViDetect Dataset, Multilingual-E5/BERT insights
- **8 Before/After Examples**: Covering all contexts

### Changed
- Enhanced scoring system with research-based factors
- Updated severity framework with confidence levels
- Improved documentation structure

## [1.1.0] - 2026-04-08

### Added
- Research foundation section (ViDetect, BERT, Wikipedia)
- Vietnamese-specific indicators (particles, reduplication, classifiers)
- Creative writing context
- Semantic analysis layer

### Changed
- Expanded from 12 to 20 patterns
- Updated README with installation instructions

## [1.0.0] - 2026-04-08

### Added
- Initial release
- 12 core AI patterns
- 3 severity levels (High, Medium, Low)
- 3 context guides (Technical, Business, Academic)
- Pattern catalog with examples
- Severity framework
- Before/after examples
- Python scripts for analysis

---

## Versioning Notes

- **Major (X.0.0)**: Breaking changes, new architecture
- **Minor (0.X.0)**: New features, patterns, contexts
- **Patch (0.0.X)**: Bug fixes, documentation updates
