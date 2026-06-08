# Pre-publish Checklist

Before pushing to GitHub:

- Confirm you are publishing only this repository, not a parent workspace or unrelated project folder.
- Do not push organization-specific, client-specific, or private working directories.
- Check `.gitignore` excludes private inputs, generated reports, CSV/XLSX/PDF/DOCX files, logs, and `.cursor/`.
- Run tests: `python -m pytest`.
- Validate JSON files: `python -m json.tool scripts/data/en_patterns.json` and `python -m json.tool scripts/data/vi_patterns.json`.
- Review staged files before commit.
- If distributing manually as a ZIP/archive, do not include the `.git/` directory.
- Remove local caches such as `.pytest_cache/` and `__pycache__/` before packaging.
- Treat scores as pattern-density indicators, not authorship proof.
