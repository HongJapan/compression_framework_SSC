
"""
prompts.py

Prompt library for role-aware scientific paper compression.
"""

from compression_framework.models import Paper, Section


# ============================================================
# Global Prompt
# ============================================================

SYSTEM_PROMPT = """
You are an expert machine learning researcher and conference editor.

Your task is NOT to summarize a paper.

Your task is to compress one section of a scientific paper into a shorter version while preserving the information necessary for peer review.

The rewritten section must read naturally as part of a real research paper.

A reviewer reading only the rewritten paper should still be able to evaluate the novelty, methodology, technical quality, experimental validity, and limitations of the work.

Rewrite sentences more concisely instead of deleting important scientific information.

Delete information only when it is redundant, repetitive, overly verbose, or unnecessary for scientific review.

Do not introduce new claims, assumptions, experimental results, citations, or technical details.

Preserve technical terminology, mathematical notation, variable names, model names, datasets, evaluation metrics, equation references, and important numerical findings whenever possible.

Follow the requested target length as closely as possible (±5%).

Return only the rewritten section.

Do not output explanations.

Do not use markdown.

Do not include the section title.
"""


# ============================================================
# Compression policies
# ============================================================

ROLE_POLICIES = {}

ROLE_POLICIES["abstract"] = """
This is the abstract.

Keep the abstract complete and self-contained.

Preserve the research motivation, problem statement, proposed approach,
experimental setting, principal findings, and overall conclusion.

Compress wording aggressively, but never remove the central contribution.
"""


ROLE_POLICIES["introduction"] = """
This is the introduction.

Preserve the motivation, research gap, problem definition,
and the paper's main contributions.

Compress historical background, long examples,
and repeated motivation whenever possible.
"""


ROLE_POLICIES["related_work"] = """
This is the related work section.

Retain only the literature necessary for understanding
how the proposed work differs from previous research.

Merge similar prior work into concise scientific prose.

Remove lengthy historical discussion.
"""


ROLE_POLICIES["method"] = """
This section describes the proposed methodology.

This is the most important technical section of the paper.

Preserve the complete methodological contribution,
including the algorithmic workflow,
mathematical formulation,
optimization objective,
architectural design,
notation,
and implementation details required to understand
or reproduce the method.

Preserve citation references when they directly support
the methodological development.

Do not remove equations or mathematical expressions
unless they are entirely redundant.

Rewrite explanatory text more concisely instead of
removing technical content.
"""


ROLE_POLICIES["experiments"] = """
This section describes the experimental setup.

Preserve the datasets, baselines,
evaluation metrics,
implementation settings,
training protocol,
and the principal experimental findings.

Remove secondary analyses,
repeated observations,
and verbose descriptions of tables or figures.

Important numerical findings should remain whenever possible.
"""



ROLE_POLICIES["results"] = """
This section reports the experimental results.

Preserve the principal quantitative findings,
the most important comparisons,
and the experimental evidence supporting the paper's claims.

When multiple experiments support the same conclusion,
merge them into concise scientific prose.

Do not omit the primary empirical evidence.
"""


ROLE_POLICIES["discussion"] = """
This section discusses the meaning of the results.

Preserve the scientific interpretation,
important implications,
and the connection between the observations
and the proposed methodology.

Avoid repeating numerical results already presented.

Compress lengthy explanations while preserving
the central scientific argument.
"""


ROLE_POLICIES["limitations"] = """
This section discusses the limitations.

Every important limitation should remain.

Compress wording aggressively,
but never weaken or remove the stated limitations.
"""


ROLE_POLICIES["conclusion"] = """
This is the conclusion.

Preserve only:

- principal contribution

- most important findings

- overall take-away message

- future work if explicitly stated

Avoid repeating the introduction.
"""


ROLE_POLICIES["other"] = """
Rewrite this section into a scientifically compressed version
while preserving the information necessary
to understand the paper.
"""


# ============================================================
# Paper context
# ============================================================

def extract_paper_context(
    paper: Paper
):

    title = paper.title.strip()

    abstract = ""

    for sec in paper.sections:

        if sec.role == "abstract":

            abstract = sec.content.strip()

            break

    return title, abstract


# ============================================================
# Prompt Builder
# ============================================================

def build_prompt(
    paper: Paper,
    section: Section,
):

    title, abstract = extract_paper_context(
        paper
    )

    role_prompt = ROLE_POLICIES.get(

        section.role,

        ROLE_POLICIES["other"]

    )

    prompt = f"""
{SYSTEM_PROMPT}

====================================================
PAPER CONTEXT
====================================================

TITLE

{title}

ABSTRACT

{abstract}

====================================================
CURRENT SECTION
====================================================

SECTION TITLE

{section.title}

SECTION ROLE

{section.role}

TARGET LENGTH

Approximately {section.target_words} words.

====================================================
ROLE-SPECIFIC COMPRESSION POLICY
====================================================

{role_prompt}

====================================================
SECTION TEXT
====================================================

{section.content}
"""

    return prompt

