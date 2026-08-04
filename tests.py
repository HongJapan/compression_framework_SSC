from __future__ import annotations

"""
tests.py

Regression tests for compression_framework.
"""

from compression_framework.reader import extract_text
from compression_framework.parser import parse_text
from compression_framework.cleaner import clean_sections
from compression_framework.budget import allocate_budget
from compression_framework.builder import build_text


# ==========================================================
# Test PDF
# ==========================================================

import os

TEST_PDF = os.getenv(
    "TEST_PDF",
    None
)

if TEST_PDF is None:
    raise RuntimeError(
        "Please set TEST_PDF environment variable "
        "to a PDF file before running tests."
    )


# ==========================================================
# Utilities
# ==========================================================

def ok(name):
    print(f"✅ {name}")


# ==========================================================
# Reader
# ==========================================================

def test_reader():

    text = extract_text(TEST_PDF)

    assert isinstance(text, str)
    assert len(text) > 1000

    ok("reader")


# ==========================================================
# Parser
# ==========================================================

def test_parser():

    text = extract_text(TEST_PDF)

    paper = parse_text(
        text,
        paper_id="304"
    )

    assert len(paper.sections) >= 8
    assert paper.total_words > 1000

    ok("parser")


# ==========================================================
# Cleaner
# ==========================================================

def test_cleaner():

    text = extract_text(TEST_PDF)

    paper = parse_text(
        text,
        paper_id="304"
    )

    before = len(paper.sections)

    paper = clean_sections(paper)

    after = len(paper.sections)

    assert after < before

    titles = [
        s.title.upper()
        for s in paper.sections
    ]

    assert all(
        "ACKNOWLEDG" not in t
        for t in titles
    )

    ok("cleaner")


# ==========================================================
# Budget
# ==========================================================

def test_budget():

    text = extract_text(TEST_PDF)

    paper = parse_text(
        text,
        paper_id="304"
    )

    paper = clean_sections(paper)

    paper = allocate_budget(
        paper,
        version="6page"
    )

    total = sum(
        s.target_words
        for s in paper.sections
    )

    from compression_framework.config import TARGET_WORDS

    # allow small rounding error
    assert abs(
        total - TARGET_WORDS["6page"]
    ) <= 5

    ok("budget")


# ==========================================================
# Builder
# ==========================================================

def test_builder():

    text = extract_text(TEST_PDF)

    paper = parse_text(
        text,
        paper_id="304"
    )

    paper = clean_sections(paper)

    for s in paper.sections:

        s.compressed_text = (
            "compressed text"
        )

    paper.version = "6page"
    paper.model_name = "gpt-4o"

    paper = build_text(paper)

    assert isinstance(
        paper.final_text,
        str
    )

    assert len(
        paper.final_text
    ) > 100

    assert "compressed text" in paper.final_text

    ok("builder")


# ==========================================================
# Run all
# ==========================================================

def run_all_tests():

    print("=" * 60)
    print("Compression Framework Tests")
    print("=" * 60)

    test_reader()
    test_parser()
    test_cleaner()
    test_budget()
    test_builder()

    print()
    print("🎉 All tests passed.")
