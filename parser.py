from __future__ import annotations

"""
parser.py

Convert extracted paper text into a structured Paper object.

Pipeline

Raw text
    ↓
Normalize
    ↓
Remove PDF noise
    ↓
Detect section headings
    ↓
Classify section roles
    ↓
Build Paper object
"""

import re
from typing import List

from compression_framework.models import Paper, Section
import compression_framework.roles as roles
from compression_framework.config import MIN_SECTION_CHARS

# ============================================================
# Heading keywords
# ============================================================

ROLE_KEYWORDS = {

    "abstract":[
        "abstract"
    ],

    "introduction":[
        "introduction",
        "overview",
        "motivation"
    ],

    "related_work":[
        "related work",
        "background",
        "preliminary",
        "preliminaries",
        "previous work",
        "literature review"
    ],

    "method":[

        "method",

        "methods",

        "approach",

        "framework",

        "architecture",

        "algorithm",

        "optimization",

        "objective",

        "loss",

        "training",

        "network",

        "encoder",

        "decoder",

        "transform",

        "model",

        "entropy code",

        "entropy coding",

    ],

    "experiments":[

        "experiment",

        "experimental",

        "evaluation",

        "dataset",

        "benchmark",

        "implementation",

        "implementation details",

        "evaluation details",

        "setup",

    ],

    "results":[

        "results",

        "analysis",

        "comparison",

        "ablation",

        "case study",

        "qualitative",

        "quantitative",

    ],

    "discussion":[

        "discussion",

        "future work"

    ],

    "limitations":[

        "limitation",

        "limitations"

    ],

    "conclusion":[

        "conclusion",

        "conclusions"

    ],
}


# ============================================================
# Noise
# ============================================================

NOISE_PATTERNS = [

    "Published as a conference paper",

    "Under review as a conference paper",

    "Proceedings of",

    "ICLR",

    "NeurIPS",

    "Copyright",

    "arXiv",

]


# ============================================================
# Basic cleaning
# ============================================================

def normalize_text(text: str) -> str:

    text = text.replace("\r\n","\n")
    text = text.replace("\r","\n")

    text = re.sub(r"[ \t]+"," ",text)

    text = re.sub(r"\n{3,}","\n\n",text)

    return text.strip()


def is_noise(line:str)->bool:

    s=line.strip()

    if not s:
        return True

    if s.isdigit():
        return True

    for p in NOISE_PATTERNS:

        if p.lower() in s.lower():
            return True

    return False


# ============================================================
# Heading utilities
# ============================================================

def normalize_heading(title:str)->str:

    title=title.strip()

    title=re.sub(r"\s+"," ",title)

    while True:

        new_title=re.sub(

            r"\b([A-Z])\s([A-Z]{2,})\b",

            r"\1\2",

            title

        )

        if new_title==title:
            break

        title=new_title

    return title


def remove_heading_number(title:str):

    return re.sub(

        r"^\d+(\.\d+)*\.?\s*",

        "",

        title

    ).strip()


def heading_level(title:str):

    m=re.match(

        r"^(\d+(\.\d+)*)",

        title

    )

    if not m:

        return 0

    return m.group(1).count(".")+1


def heading_number(title:str):

    m=re.match(

        r"^(\d+(\.\d+)*)",

        title

    )

    if m:

        return m.group(1)

    return None


# ============================================================
# Heading detection
# ============================================================

def is_heading(line: str) -> bool:
    """
    Detect whether a line is a section heading.
    """

    s = line.strip()

    if len(s) < 5:
        return False

    if len(s) > 120:
        return False

    if is_noise(s):
        return False

    # Standalone headings
    if s.upper() in {
        "ABSTRACT",
        "REFERENCES",
        "ACKNOWLEDGMENTS",
        "ACKNOWLEDGEMENTS",
        "APPENDIX",
    }:
        return True

    # Numbered headings
    m = re.match(r"^(\d+(\.\d+)*)\s+(.+)$", s)

    if not m:
        return False

    title = normalize_heading(m.group(3).strip())

    letters = [c for c in title if c.isalpha()]

    if len(letters) == 0:
        return False

    upper_ratio = sum(c.isupper() for c in letters) / len(letters)

    if upper_ratio < 0.55:
        return False

    return True


# ============================================================
# Role classification
# ============================================================

def classify_role(title: str) -> str:

    if title == "FRONT_MATTER":
        return "abstract"

    t = normalize_heading(title)

    t = remove_heading_number(t)

    t = t.lower()

    priority = [
        "abstract",
        "introduction",
        "related_work",
        "method",
        "experiments",
        "results",
        "discussion",
        "limitations",
        "conclusion",
    ]

    for role in priority:

        for kw in ROLE_KEYWORDS[role]:

            if kw in t:

                return role

    return "other"


# ============================================================
# Detect sections
# ============================================================

def detect_sections(text: str):

    text = normalize_text(text)

    lines = text.split("\n")

    sections = []

    current_title = "FRONT_MATTER"

    current_lines = []

    for line in lines:

        if is_heading(line):

            if normalize_heading(line).upper() == "REFERENCES":
                break

            content = "\n".join(current_lines).strip()

            if len(content) >= MIN_SECTION_CHARS:

                sections.append(

                    Section(

                        title=current_title,

                        normalized_title=normalize_heading(current_title),

                        role=roles.classify_role(current_title),

                        level=heading_level(current_title),

                        number=heading_number(current_title),

                        content=content,

                        word_count=len(content.split())

                    )

                )

            current_title = line.strip()

            current_lines = []

        else:

            current_lines.append(line)

    # Last section
    content = "\n".join(current_lines).strip()

    if len(content) >= MIN_SECTION_CHARS:

        sections.append(

            Section(

                title=current_title,

                normalized_title=normalize_heading(current_title),

                role=roles.classify_role(current_title),

                level=heading_level(current_title),

                number=heading_number(current_title),

                content=content,

                word_count=len(content.split())

            )

        )

    return sections



# ============================================================
# Build Paper
# ============================================================

def build_paper(
    paper_text: str,
    paper_id: str,
    title: str = ""
) -> Paper:
    """
    Build a Paper object from raw paper text.
    """

    paper = Paper(
        paper_id=paper_id,
        title=title
    )

    paper.sections = detect_sections(paper_text)

    return paper


# ============================================================
# Main API
# ============================================================

def parse_text(
    paper_text: str,
    paper_id: str = "unknown",
    title: str = ""
) -> Paper:
    """
    Parse a paper into a structured Paper object.

    Parameters
    ----------
    paper_text : str
        Raw extracted paper text.

    paper_id : str
        Paper identifier.

    title : str
        Optional paper title.

    Returns
    -------
    Paper
    """

    return build_paper(
        paper_text=paper_text,
        paper_id=paper_id,
        title=title
    )

