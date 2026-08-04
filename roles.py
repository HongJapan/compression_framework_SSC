
"""
roles.py

Section role classification.
"""

import re


# ==========================================================
# Heading normalization (same behavior as parser.py)
# ==========================================================

def normalize_heading(title: str):

    title = title.strip()

    title = re.sub(r"\s+", " ", title)

    while True:

        new_title = re.sub(

            r"\b([A-Z])\s([A-Z]{2,})\b",

            r"\1\2",

            title,

        )

        if new_title == title:
            break

        title = new_title

    return title


def remove_heading_number(title: str):

    return re.sub(

        r"^\d+(\.\d+)*\.?\s*",

        "",

        title,

    ).strip()



# ==========================================================
# Normalize
# ==========================================================

def normalize_role_title(title: str) -> str:

    title = normalize_heading(title)

    title = remove_heading_number(title)

    title = title.lower()

    title = re.sub(
        r"\s+",
        " ",
        title
    )

    return title.strip()


# ==========================================================
# Keyword dictionaries
# ==========================================================

ROLE_KEYWORDS = {

    "abstract": [
        "abstract",
    ],

    "introduction": [
        "introduction",
        "motivation",
        "overview",
        "problem",
    ],

    "related_work": [
        "related work",
        "background",
        "background:",
        "background :",
        "previous work",
        "prior work",
        "literature review",
        "background and related work",
    ],

    "method": [
        "method",
        "methods",
        "approach",
        "framework",
        "architecture",
        "algorithm",
        "algorithms",
        "training",
        "learning",
        "optimization",
        "objective",
        "model",
        "models",
        "implementation",
        "formulation",
        "inference",
    ],

    "experiments": [
        "experiment",
        "experiments",
        "experimental",
        "evaluation",
        "benchmark",
        "dataset",
        "datasets",
        "setup",
    ],

    "results": [
        "results",
        "analysis",
        "ablation",
        "performance",
        "case study",
    ],

    "discussion": [
        "discussion",
        "limitations",
    ],

    "conclusion": [
        "conclusion",
        "future work",
    ],

}


# ==========================================================
# Classify
# ==========================================================

def classify_role(title: str) -> str:

    title_norm = normalize_role_title(title)

    # Ưu tiên keyword dài trước
    candidates = []

    for role, keywords in ROLE_KEYWORDS.items():

        for kw in keywords:

            candidates.append(
                (len(kw), role, kw)
            )

    candidates.sort(reverse=True)

    for _, role, kw in candidates:

        if kw in title_norm:

            return role

    return "other"

