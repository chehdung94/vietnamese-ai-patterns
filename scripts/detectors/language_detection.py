import re

VI_WORDS = {"va", "la", "cua", "trong", "voi", "khong", "duoc", "nhung", "cac", "thi", "ma", "day"}
EN_WORDS = {"the", "and", "of", "to", "in", "for", "with", "is", "are", "that", "this"}
VI_DIACRITIC_RE = re.compile(r"[\u0103\u00e2\u0111\u00ea\u00f4\u01a1\u01b0\u00e1\u00e0\u1ea3\u00e3\u1ea1]", re.IGNORECASE)


def detect_language(text):
    low = text.lower()
    words = set(re.findall(r"[a-zA-Z]+", low))
    vi_score = len(words & VI_WORDS) + (4 if VI_DIACRITIC_RE.search(low) else 0)
    en_score = len(words & EN_WORDS)
    if vi_score > en_score:
        return "vi"
    return "en"
