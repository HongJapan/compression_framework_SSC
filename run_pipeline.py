
"""
run_pipeline.py

Complete compression pipeline.
"""

from compression_framework.reader import extract_text
from compression_framework.parser import parse_text
from compression_framework.cleaner import clean_sections
from compression_framework.budget import allocate_budget
from compression_framework.compressor import compress_paper
from compression_framework.builder import build_text
from compression_framework.pdf import build_pdf


# ============================================================
# Main pipeline
# ============================================================

def run_pipeline(

    pdf_path,

    paper_id,

    version,

    generator,

    output_dir,

    model_name="gpt-4o",

    verbose=True,

):

    # ------------------------------------------
    # Read PDF
    # ------------------------------------------

    paper_text = extract_text(

        pdf_path

    )

    # ------------------------------------------
    # Parse
    # ------------------------------------------

    paper = parse_text(

        paper_text,

        paper_id=paper_id,

    )

    # ------------------------------------------
    # Clean sections
    # ------------------------------------------

    paper = clean_sections(
        paper
    )

    # ------------------------------------------
    # Allocate budget
    # ------------------------------------------

    paper = allocate_budget(

        paper,

        version,

    )

    # ------------------------------------------
    # Compress
    # ------------------------------------------

    compressed = compress_paper(

        paper=paper,

        version=version,

        model_name=model_name,

        generator=generator,

        verbose=verbose,

    )

    print("DEBUG type:", type(compressed))
    print("DEBUG object:", compressed)

    # ------------------------------------------
    # Build paper
    # ------------------------------------------

    print(">>> Before build_text")

    compressed = build_text(

        compressed

    )

    print(">>> After build_text")

    # ------------------------------------------
    # Export
    # ------------------------------------------

    print(">>> Before build_pdf")

    compressed = build_pdf(

        compressed,

        output_dir,

    )

    print(">>> After build_pdf")

    return compressed
