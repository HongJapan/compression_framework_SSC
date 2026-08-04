from __future__ import annotations

"""
budget.py

Allocate compression budgets to paper sections.
"""

from collections import defaultdict

from compression_framework.config import (
    TARGET_WORDS,
    ROLE_WEIGHTS,
    FIXED_SECTION_BUDGETS,
)

from compression_framework.models import Paper


# ==========================================================
# Allocate budget
# ==========================================================


def allocate_budget(
    paper: Paper,
    version: str,
) -> Paper:

    if version not in TARGET_WORDS:
        raise ValueError(version)

    target_total = TARGET_WORDS[version]

    role_weights = ROLE_WEIGHTS[version]

    fixed_budget = FIXED_SECTION_BUDGETS[version]

    role_budget = {}

    used = 0

    for role,b in fixed_budget.items():

        if any(s.role==role for s in paper.sections):

            role_budget[role]=b

            used += b

    remain = target_total-used

    role_words = defaultdict(int)

    for s in paper.sections:

        if s.role in fixed_budget:
            continue

        role_words[s.role]+=s.word_count

    weighted = {}

    for role,words in role_words.items():

        weighted[role]=(
            words*
            role_weights.get(role,1.0)
        )

    total_weight=sum(weighted.values())

    for role,v in weighted.items():

        role_budget[role]=round(
            remain*v/total_weight
        )

    role_sections=defaultdict(list)

    for s in paper.sections:

        if s.role == "front_matter":
            continue

        role_sections[s.role].append(s)

    for role,secs in role_sections.items():

        budget=role_budget.get(role,0)

        total=sum(x.word_count for x in secs)

        allocated=0

        for i,s in enumerate(secs):

            if i==len(secs)-1:

                s.target_words=budget-allocated

            else:

                b=round(
                    budget*
                    s.word_count/
                    total
                )

                s.target_words=b

                allocated+=b

    return paper



# ==========================================================
# Print budget
# ==========================================================

def print_budget(
    paper: Paper
):

    print("=" * 60)

    print("Compression Budget")

    print("=" * 60)

    print(
        f"{'ROLE':15s}"
        f"{'ORIG':>8s}"
        f"{'TARGET':>10s}"
    )

    print("-" * 60)

    role_orig = defaultdict(int)
    role_target = defaultdict(int)

    for s in paper.sections:

        role_orig[s.role] += s.word_count
        role_target[s.role] += s.target_words

    for role in sorted(role_orig):

        print(
            f"{role:15s}"
            f"{role_orig[role]:8d}"
            f"{role_target[role]:10d}"
        )

    print("-" * 60)

    print(
        f"{'TOTAL':15s}"
        f"{paper.total_words():8d}"
        f"{paper.total_target_words():10d}"
    )

    print("=" * 60)
