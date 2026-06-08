# Contributing to Vietnamese AI Patterns

Thank you for your interest in contributing! This document provides guidelines for contributing to the Vietnamese AI Patterns skill.

---

## Ways to Contribute

### 1. Report New Patterns

Found a new AI writing pattern in Vietnamese? Please share!

**How to report:**
1. Open an issue with label `new-pattern`
2. Include:
   - The pattern (e.g., "bước ngoặt quan trọng")
   - Example AI text
   - Suggested human alternative
   - Context where you found it

### 2. Submit Examples

Have sanitized before/after transformations? We'd love to include them.

**Requirements:**
- Must be sanitized or anonymized before submission
- Do not include client data, internal documents, logs, prompts, exports, private messages, names, emails, account IDs, or confidential context
- Synthetic examples are acceptable when clearly marked as synthetic
- Include both AI-like and human-style versions
- Explain the improvements
- Specify the context (technical, business, etc.)

### 3. Improve Documentation

- Fix typos or unclear explanations
- Add more context-specific guidance
- Translate to other languages
- Improve examples

### 4. Suggest Enhancements

- New features
- Better scoring algorithms
- Additional contexts
- Integration ideas

---

## Contribution Guidelines

### For New Patterns

When suggesting a new pattern, please provide:

```markdown
## Pattern: [Name]

**Severity**: 🔴 High / 🟡 Medium / 🟢 Low

**AI Example**:
> "[Example text]"

**Human Alternative**:
> "[Better version]"

**Why it's AI**: [Explanation]

**Context**: [Where this appears]

**Research basis**: [If any]
```

### For Code Contributions

If modifying Python scripts:

1. Follow PEP 8 style guide
2. Add comments for complex logic
3. Include test cases
4. Update documentation

### For Documentation

- Use clear, concise language
- Provide concrete examples
- Keep formatting consistent
- Update table of contents if needed

---

## Submission Process

### Via GitHub Issues

1. **Check existing issues** first
2. **Open a new issue** with appropriate label:
   - `new-pattern` - For pattern suggestions
   - `enhancement` - For feature requests
   - `documentation` - For doc improvements
   - `bug` - For errors
3. **Provide details** as outlined above
4. **Wait for review** - Maintainers will respond within 7 days

### Via Pull Requests

1. **Fork the repository**
2. **Create a branch**: `git checkout -b feature/your-feature`
3. **Make changes** following guidelines
4. **Test your changes**
5. **Commit**: `git commit -m "Add: description"`
6. **Push**: `git push origin feature/your-feature`
7. **Open Pull Request** with clear description

---

## Pattern Acceptance Criteria

A pattern will be accepted if it meets these criteria:

- [ ] **Observable**: Can be identified in text
- [ ] **Common**: Appears frequently in AI-generated content
- [ ] **Actionable**: Has clear correction guidance
- [ ] **Context-aware**: Severity varies by context
- [ ] **Documented**: Includes examples and rationale

---

## Research Contributions

If you have academic research or datasets related to Vietnamese AI detection:

- Share papers, datasets, or findings
- Suggest improvements based on research
- Help validate patterns with data

---

## Code of Conduct

### Our Standards

- Be respectful and constructive
- Welcome newcomers
- Focus on what's best for the community
- Accept constructive criticism gracefully

### Unacceptable Behavior

- Harassment or discrimination
- Trolling or insulting comments
- Personal attacks
- Publishing others' private information

---

## Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Mentioned in release notes
- Credited in relevant documentation

---

## Questions?

- Open a discussion on GitHub
- Contact maintainers
- Check existing documentation

Thank you for helping improve Vietnamese AI detection!
