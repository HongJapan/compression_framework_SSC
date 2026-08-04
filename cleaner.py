from __future__ import annotations

"""
cleaner.py

Post-processing after parsing.

Input:
    Paper

Output:
    Paper
"""

import re

from compression_framework.models import Paper
import compression_framework.roles as roles


# ==========================================================
# Rules
# ==========================================================

DROP_TITLES = {

    "ACKNOWLEDGMENTS",
    "ACKNOWLEDGEMENTS",
    "REFERENCES",
    "APPENDIX",

}


TRACE_PATTERN = re.compile(

    r"^\d+\s+[A-Z0-9_ ]+$"

)



# ==========================================================
# Helpers
# ==========================================================

def looks_like_program_trace(title: str) -> bool:

    title = title.strip().upper()

    if not TRACE_PATTERN.match(title):
        return False

    # Do not merge real academic headings.
    # Examples:
    # 1 I NTRODUCTION
    # 4 E XPERIMENTS
    # 5 C ONCLUSION
    if roles.classify_role(title) != "other":
        return False

    parts = title.split()

    if len(parts) < 2:
        return False

    tokens = parts[1:]

    return len(tokens) <= 4



# ==========================================================
# Main
# ==========================================================

def clean_sections(
    paper: Paper
) -> Paper:

    cleaned = []

    for sec in paper.sections:

        title = sec.normalized_title.upper()

        # --------------------------------------------------
        # Drop acknowledgments / appendix
        # --------------------------------------------------

        if any(
            title.startswith(x)
            for x in DROP_TITLES
        ):
            continue

        # --------------------------------------------------
        # Merge algorithm traces
        # --------------------------------------------------

        if (

            looks_like_program_trace(title)

            and

            len(cleaned) > 0

        ):

            prev = cleaned[-1]

            prev.content += "\n\n" + sec.content

            prev.word_count = len(
                prev.content.split()
            )

            prev.compressed_text = ""
            prev.compressed_words = 0

            continue

        cleaned.append(sec)

    paper.sections = cleaned

    return paper
