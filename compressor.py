
"""
compressor.py

Role-aware scientific paper compression.
"""

from typing import Callable

from compression_framework.models import (
    Paper,
    Section,
    CompressedPaper,
)

from compression_framework.prompts import (
    build_prompt,
)


# ============================================================
# Utilities
# ============================================================

def count_words(text: str) -> int:

    return len(text.split())


def within_tolerance(
    actual: int,
    target: int,
    tolerance: float = 0.05,
):

    lower = int(target * (1 - tolerance))

    upper = int(target * (1 + tolerance))

    return lower <= actual <= upper


# ============================================================
# Retry prompt
# ============================================================

def build_retry_prompt(
    previous_output: str,
    target_words: int,
):

    return f"""
The previous rewritten section contains approximately
{count_words(previous_output)} words.

Rewrite YOUR PREVIOUS OUTPUT into approximately
{target_words} words.

Preserve all technical information.

Do not re-introduce information that has already been removed.

Compress wording instead of deleting technical content.

Previous rewritten section:

{previous_output}
"""


# ============================================================
# Compress one section
# ============================================================

def compress_section(

    paper: Paper,

    section: Section,

    generator: Callable[[str], str],

    tolerance: float = 0.05,

    max_retry: int = 2,

    verbose: bool = True,

):

    prompt = build_prompt(

        paper,

        section,

    )

    response = generator.generate(prompt)

    if response is None:

        raise RuntimeError("Generator returned None.")

    words = count_words(response)

    retry = 0

    while (

        not within_tolerance(

            words,

            section.target_words,

            tolerance,

        )

        and

        retry < max_retry

    ):

        if verbose:

            print(

                f"[Retry {retry+1}] "

                f"{words} -> "

                f"{section.target_words}"

            )

        retry_prompt = build_retry_prompt(

            response,

            section.target_words,

        )

        response = generator.generate(

            retry_prompt

        )

        words = count_words(

            response

        )

        retry += 1

    section.compressed_text = response

    section.compressed_words = count_words(
        response
    )

    section.retry_count = retry

    return section



# ============================================================
# Compress whole paper
# ============================================================

def compress_paper(

    paper: Paper,

    version: str,

    model_name: str,

    generator: Callable[[str], str],

    tolerance: float = 0.05,

    max_retry: int = 2,

    verbose: bool = True,

):

    if verbose:
        print("=" * 80)
        print(f"Compressing paper {paper.paper_id}")
        print(f"Version: {version}")
        print(f"Model: {model_name}")
        print("=" * 80)

    for idx, section in enumerate(paper.sections, start=1):

        if section.target_words <= 0:

            if verbose:
                print(f"[{idx}/{len(paper.sections)}] SKIP {section.title}")

            section.compressed_text = ""
            continue

        if verbose:
            print()
            print("-" * 80)
            print(f"[{idx}/{len(paper.sections)}] {section.title}")
            print(f"Role: {section.role}")
            print(f"Original words: {section.word_count}")
            print(f"Target words: {section.target_words}")

        section = compress_section(
            paper=paper,
            section=section,
            generator=generator,
            tolerance=tolerance,
            max_retry=max_retry,
            verbose=verbose,
        )

        if verbose:
            print(f"Compressed words: {count_words(section.compressed_text)}")

    compressed = CompressedPaper(

        version=version,

        model_name=model_name,

        paper=paper,

    )

    compressed.total_words = (
        paper.total_compressed_words()
    )


    return compressed


# ============================================================
# Compression report
# ============================================================

def compression_report(
    paper: Paper,
):

    print("=" * 80)
    print("Compression Report")
    print("=" * 80)

    print(
        f"{'ROLE':15s}"
        f"{'ORIG':>8s}"
        f"{'TARGET':>10s}"
        f"{'ACTUAL':>10s}"
    )

    print("-" * 80)

    total_orig = 0
    total_target = 0
    total_actual = 0

    for sec in paper.sections:

        actual = count_words(sec.compressed_text)

        total_orig += sec.word_count
        total_target += sec.target_words
        total_actual += actual

        print(
            f"{sec.role:15s}"
            f"{sec.word_count:8d}"
            f"{sec.target_words:10d}"
            f"{actual:10d}"
        )

    print("-" * 80)

    print(
        f"{'TOTAL':15s}"
        f"{total_orig:8d}"
        f"{total_target:10d}"
        f"{total_actual:10d}"
    )

    print("=" * 80)

