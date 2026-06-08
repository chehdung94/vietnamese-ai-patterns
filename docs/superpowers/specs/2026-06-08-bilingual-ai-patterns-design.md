# Bilingual AI patterns design

Date: 2026-06-08
Status: approved design, written as implementation spec
Project: ai-writing-patterns

## Goal

Extend the current AI Writing Patterns skill so it can detect AI-like writing patterns in both Vietnamese and English now, while staying ready for more languages later.

The chosen direction is Core plus Language Packs:

- Keep the current repository for now.
- Do not rename or rebrand in the first phase.
- Add English as the second language pack.
- Move shared workflow, scoring, reporting, semantic analysis, and false-positive rules into core docs.
- Keep old file paths working for backward compatibility.

The system must describe pattern density, not claim definite authorship. Reports should say things like "strong AI-like pattern density" instead of "this was written by AI".

## Non-goals for first phase

- Do not rename the repository yet.
- Do not remove existing Vietnamese files.
- Do not require a machine-learning model.
- Do not make a binary AI/not-AI classifier.
- Do not rewrite the whole script stack before the English documentation module is usable.

## Current context

At design start, the existing repo had:

- SKILL.md
- WORKFLOW.md
- README.md
- legacy root-level reference docs
- scripts/analyze_text.py
- scripts/generate_report.py

After implementation, public references are organized under `references/core/` and `references/languages/`. Vietnamese remains stable; English starts as beta.

## Target architecture

Use this layout over time:

```text
ai-writing-patterns/
  SKILL.md
  WORKFLOW.md
  README.md
  references/
    core/
      detection-workflow.md
      severity-framework.md
      semantic-analysis.md
      language-routing.md
      false-positive-guidelines.md
      report-format.md
    languages/
      vi/
        ai-patterns-catalog.md
        scoring-adjustments.md
        before-after-examples.md
        context-guides/
          technical-writing.md
          business-communication.md
          academic-papers.md
          creative-writing.md
      en/
        ai-patterns-catalog.md
        scoring-adjustments.md
        before-after-examples.md
        context-guides/
          technical-writing.md
          business-communication.md
          academic-writing.md
          creative-writing.md
          wikipedia-editing.md
  scripts/
    analyze_text.py
    generate_report.py
    data/
      vi_patterns.json
      en_patterns.json
    detectors/
      __init__.py
      base.py
      vietnamese.py
      english.py
      language_detection.py
```

### Core docs

Core docs contain language-neutral guidance:

- document review workflow
- severity framework
- semantic analysis
- language routing
- report format
- false-positive guidance

### Language packs

Each language pack contains language-specific material:

- pattern catalog
- scoring adjustments
- context guides
- examples and before-after rewrites

Vietnamese remains the first stable pack. English starts as beta and can become stable after sample validation.

## Backward compatibility

The public package now prefers modular paths:

```text
references/core/
references/languages/vi/
references/languages/en/
WORKFLOW.md
```

The old command must still work:

```bash
python scripts/analyze_text.py input.txt
```

It should behave as:

```bash
python scripts/analyze_text.py input.txt --language auto
```

## English language pack

The English pack must not be a direct translation of the Vietnamese catalog. It should use English-specific signals from the Humanizer guide and Wikipedia Signs of AI Writing.

### Content patterns

High-severity patterns:

- Significance inflation: "pivotal moment", "testament to", "transformative potential", "marks a significant milestone", "plays a crucial role".
- Notability name-dropping: listing media outlets or authorities without tying them to a specific claim.
- Superficial analysis: "symbolizing", "reflecting", "showcasing" without evidence.
- Promotional language: "nestled within", "breathtaking", "seamless", "powerful and intuitive", "world-class".
- Vague attribution: "experts believe", "many argue", "it is widely recognized", "observers note".
- Formulaic challenges and future prospects: "Despite challenges... continues to thrive", "The future looks bright", "Exciting times lie ahead".

### Language and grammar patterns

Usually medium severity, high when dense:

- AI vocabulary overuse: "delve", "landscape", "realm", "underscore", "showcase", "foster", "leverage", "robust", "holistic", "dynamic".
- Copula avoidance: "serves as", "stands as", "functions as", "acts as" when "is" or "has" would work.
- Negative parallelism: "not just X, but Y", "not merely X, but also Y", "not only X, but also Y".
- Rule of three: repeated triads such as "speed, scale, and security".
- Synonym cycling: rotating words for the same concept to avoid normal repetition.
- False ranges: broad "from X to Y" formulas that imply scope without adding facts.
- Passive or subjectless fragments: "No setup required", "Designed to empower teams", "Built for scale". These need context checks because technical docs may use them normally.

### Style patterns

Usually low or medium severity:

- Em dash overuse.
- Boldface overuse.
- Inline-header lists such as "**Speed:** ...".
- Title Case headings where sentence case is expected.
- Emoji used as formatting in formal documents.
- Hyphenated word-pair stacking: "cross-functional, data-driven, customer-centric, end-to-end".
- Fragmented headers where the next sentence repeats the heading.

### Communication artifacts

High severity in formal documents, medium in chat-like contexts:

- Chatbot closers: "I hope this helps", "Let me know if you'd like me to expand", "Feel free to ask".
- Sycophantic openers: "Great question", "You're absolutely right", "That's an excellent point".
- Knowledge-cutoff disclaimers: "As of my last update", "While details are limited", "I don't have access to real-time information".
- Signposting announcements: "Let's dive in", "Here's what you need to know", "In this article, we'll explore".

### Markup and citation artifacts

Usually high severity because these are strong generation residues:

- Tool or citation residue: turn0search0, contentReference, oaicite, oai_citation, attached_file, grok_card.
- Broken citation patterns: fake DOI, fake ISBN, unrelated citations, generated reference markup.
- Unwanted Markdown leakage into non-Markdown contexts.

## Context guides for English

Create these guides first:

```text
technical-writing.md
business-communication.md
academic-writing.md
creative-writing.md
wikipedia-editing.md
```

### Technical writing

Allow concise fragments, standard headings, and some passive voice. Penalize marketing adjectives, vague claims, and fake authority.

### Business communication

Allow polite structure. Penalize generic warmth, excessive positivity, and template-heavy openings or closers.

### Academic writing

Allow formal tone, passive voice, and evidence-based hedging. Penalize vague attribution, source-free claims, fake citations, and claims like "scholars argue" without sources.

### Creative writing

Allow metaphor, rhythm, and unusual structure. Penalize manufactured profundity, aphorism formulas, and fake staccato drama.

### Wikipedia editing

Use Wikipedia-specific checks: markup artifacts, fake citations, notability name-dropping, promotional tone, title case, skipped heading levels, and section formatting issues.

## Scoring framework

Keep the 0-100 score scale.

Base points:

```text
High pattern    +15
Medium pattern  +8
Low pattern     +3
```

Shared adjustments:

```text
Low burstiness or uniform sentence lengths          +8
No concrete examples in explanatory text            +8
High abstract language density                      +5
Repeated template structure across paragraphs       +8
Excessive formatting density                        +5
```

English-specific adjustments:

```text
AI vocabulary cluster, 5+ terms in 500 words        +10
Repeated em dash rhythm                             +5
Rule-of-three repeated 3+ times                     +5
Chatbot artifacts in formal document                +15
Citation or tool residue                            +20
```

Vietnamese-specific adjustments remain from the existing framework:

```text
Missing particles                                   +5
Missing reduplication                               +3
Abstract noun ratio                                 +5
Perfect grammar or too-smooth prose                 +3
Unnatural classifier usage                          +3
```

Levels:

```text
0-19     Natural
20-39    Minor suspicion
40-59    AI signs present
60-79    Significant AI-like pattern density
80-100   Strong AI-like pattern density
```

Reports must include a limitation note: pattern detection is not definitive proof of AI authorship.

## Language routing

Routing rules:

1. If the user specifies a language, use that language pack.
2. If no language is specified, auto-detect using characters and stopwords.
3. If mixed language is detected, split by paragraph and analyze each segment separately.
4. If input is too short, mark confidence low and avoid strong conclusions.

Vietnamese signals:

```text
Vietnamese diacritics such as ă, â, đ, ê, ô, ơ, ư, á, à, ả, ã, ạ; common words such as và, là, của, trong, với, không, được, những, các, thì, mà.
```

English signals:

```text
the, and, of, to, in, that, with, for, as, is, are.
```

Mixed-language output should include per-segment scores and an overall score.

## Script design

Target CLI:

```bash
python scripts/analyze_text.py input.txt --language auto
python scripts/analyze_text.py input.txt --language vi
python scripts/analyze_text.py input.txt --language en
python scripts/generate_report.py results.json quick
python scripts/generate_report.py results.json detailed
```

Target single-language JSON fields:

- language_detected
- language_confidence
- mode
- ai_likeness_score
- level
- findings grouped by high, medium, low
- summary counts
- limitations

Target mixed-language JSON fields:

- mode: mixed-language
- segments with segment_id, language_detected, score, findings
- overall_score

Pattern data should move from hard-coded Python dictionaries into JSON files:

```text
scripts/data/vi_patterns.json
scripts/data/en_patterns.json
```

Each pattern entry should include:

- id
- name
- severity
- regex
- examples
- suggestion
- rationale
- context_notes

## Report format

Default output is quick summary. Detailed report is generated only when user asks.

Quick report sections:

- detected language
- AI-likeness score
- level
- confidence
- key findings
- main issues
- recommended fixes
- limitations

Detailed report sections:

1. Document profile
2. Language detection
3. Pattern findings by severity
4. Paragraph-level review
5. Semantic assessment
6. False-positive considerations
7. Suggested rewrite
8. Limitations

## Implementation phases

### Phase 1: Documentation module

Add core docs and the English language pack. Update SKILL.md, README.md, and WORKFLOW.md so the assistant can route Vietnamese and English requests. Scripts do not need full refactor yet.

Done when:

- SKILL.md describes language routing.
- English catalog has at least 30 patterns.
- English scoring adjustments exist.
- English before-after examples exist.
- English context guides exist.
- Vietnamese docs still work.

### Phase 2: Pattern data files

Add JSON pattern files and refactor analyze_text.py enough to support language selection.

Done when:

- analyze_text.py supports --language auto, vi, en.
- Existing command without --language still works.
- Patterns are loaded from scripts/data.

### Phase 3: Detector modules

Split detector logic into reusable modules.

Done when:

- base.py defines shared interfaces.
- vietnamese.py and english.py contain language-specific logic.
- language_detection.py handles auto routing.

### Phase 4: Samples and regression checks

Add small sample set and tests.

Done when:

- AI-like VI and EN samples score high.
- Human-like VI and EN samples do not score too high.
- Formal technical and academic samples are not over-penalized.
- Citation/tool residue is caught strongly.

### Phase 5: Rebrand for public multilingual scope

Repo public name is `ai-writing-patterns`, while Vietnamese remains the stable language pack and English remains beta.

## Risks and mitigations

### Over-mechanical detection

Mitigation: include false-positive guidance and limitation notes in every report.

### English as translated Vietnamese

Mitigation: build English catalog from Humanizer and Wikipedia, not from Vietnamese translations.

### Breaking existing Vietnamese skill

Mitigation: keep old files, add new modular files, and preserve default script behavior.

### Premature rename

Mitigation: rebrand only after English and Vietnamese packs are both stable.

## Acceptance criteria for first implementation plan

- New modular docs are created.
- English language pack is usable by the skill.
- Existing Vietnamese files remain available.
- SKILL.md routes VI, EN, mixed, and short low-confidence inputs.
- README explains current bilingual status and future multilingual direction.
- No definitive AI-authorship claims are introduced.
