
"""
builder.py

Build final documents from a CompressedPaper object.
"""

from __future__ import annotations

from compression_framework.models import CompressedPaper


# ==========================================================
# Plain text
# ==========================================================

def build_text(
    compressed: CompressedPaper,
) -> CompressedPaper:

    blocks = []

    for sec in compressed.paper.sections:

        if sec.role == "front_matter":
            continue

        if not sec.compressed_text.strip():
            continue

        blocks.append(
            sec.title
            + "\n\n"
            + sec.compressed_text
        )

    compressed.final_text = "\n\n".join(blocks)

    return compressed


# ==========================================================
# Markdown
# ==========================================================

def build_markdown(
    compressed: CompressedPaper,
) -> CompressedPaper:

    blocks = []

    for sec in compressed.paper.sections:

        if sec.role == "front_matter":
            continue

        if not sec.compressed_text.strip():
            continue

        blocks.append(
            "# "
            + sec.title
            + "\n\n"
            + sec.compressed_text
        )

    compressed.final_markdown = "\n\n".join(blocks)

    return compressed
