#!/usr/bin/env python3
"""
check_coverage.py - ATS Keyword Coverage and Gap Analyzer.

Compares a job description against customized application documents (DOCX or text).
Calculates keyword density, matching percentage, and highlights missing competencies.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# Common stop words to exclude
STOPWORDS = {
    "a", "about", "above", "after", "again", "against", "all", "am", "an", "and", "any", "are",
    "as", "at", "be", "because", "been", "before", "being", "below", "between", "both", "but", "by",
    "can", "could", "did", "do", "does", "doing", "down", "during", "each", "few", "for", "from",
    "further", "had", "has", "have", "having", "he", "her", "here", "hers", "herself", "him", "himself",
    "his", "how", "i", "if", "in", "into", "is", "it", "its", "itself", "just", "me", "more", "most",
    "my", "myself", "no", "nor", "not", "now", "of", "off", "on", "once", "only", "or", "other",
    "our", "ours", "ourselves", "out", "over", "own", "same", "she", "should", "so", "some", "such",
    "than", "that", "the", "their", "theirs", "them", "themselves", "then", "there", "these", "they",
    "this", "those", "through", "to", "too", "under", "until", "up", "very", "was", "we", "were",
    "what", "when", "where", "which", "while", "who", "whom", "why", "with", "would", "you", "your",
    "yours", "yourself", "yourselves", "role", "years", "experience", "work", "candidate", "responsibilities",
    "requirements", "opportunity", "team", "ideal", "successful", "ability", "skills", "must", "plus",
    "preferred", "qualifications", "including", "across", "using", "support", "help", "join", "working"
}


def extract_text_from_file(file_path: Path) -> str:
    if file_path.suffix.lower() == ".docx":
        import zipfile
        import xml.etree.ElementTree as ET
        with zipfile.ZipFile(file_path, "r") as z:
            if "word/document.xml" in z.namelist():
                tree = ET.fromstring(z.read("word/document.xml"))
                W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
                return " ".join(t.text for t in tree.iter(f"{W}t") if t.text)
        return ""
    else:
        return file_path.read_text(encoding="utf-8", errors="ignore")


def extract_keywords(text: str) -> list[str]:
    # Extract candidate multi-word and single-word keywords
    words = re.findall(r"\b[A-Za-z0-9][A-Za-z0-9\+\#\.\-]*\b", text.lower())
    freq: dict[str, int] = {}
    for w in words:
        if len(w) > 2 and w not in STOPWORDS and not w.isdigit():
            freq[w] = freq.get(w, 0) + 1

    # Sort by frequency
    sorted_keywords = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    return [k for k, count in sorted_keywords[:50]]


def analyze_coverage(jd_text: str, doc_text: str) -> dict:
    jd_keywords = extract_keywords(jd_text)
    doc_lower = doc_text.lower()

    matched: list[str] = []
    missing: list[str] = []

    for kw in jd_keywords:
        if re.search(r"\b" + re.escape(kw) + r"\b", doc_lower):
            matched.append(kw)
        else:
            missing.append(kw)

    total = len(jd_keywords)
    score = int((len(matched) / total * 100)) if total > 0 else 0

    return {
        "score": score,
        "total_keywords": total,
        "matched_count": len(matched),
        "missing_count": len(missing),
        "matched": matched,
        "missing": missing,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Check ATS keyword match coverage.")
    parser.add_argument("--jd", required=True, help="Path to job description text file")
    parser.add_argument("--doc", required=True, help="Path to customized document (.docx or .txt)")
    parser.add_argument("--json", action="store_true", help="Output results as JSON")

    args = parser.parse_args()
    jd_path = Path(args.jd)
    doc_path = Path(args.doc)

    if not jd_path.exists():
        print(f"Error: JD file not found: {jd_path}", file=sys.stderr)
        sys.exit(1)
    if not doc_path.exists():
        print(f"Error: Document file not found: {doc_path}", file=sys.stderr)
        sys.exit(1)

    jd_text = extract_text_from_file(jd_path)
    doc_text = extract_text_from_file(doc_path)

    results = analyze_coverage(jd_text, doc_text)

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(f"==================================================")
        print(f"ATS Keyword Match Score: {results['score']}%")
        print(f"Matched Keywords ({results['matched_count']}/{results['total_keywords']}):")
        print(f"  {', '.join(results['matched'][:15])}")
        if results['missing']:
            print(f"Missing Keywords ({results['missing_count']}):")
            print(f"  {', '.join(results['missing'][:10])}")
        print(f"==================================================")


if __name__ == "__main__":
    main()
