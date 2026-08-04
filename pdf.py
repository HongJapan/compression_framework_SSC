
"""
pdf.py

Export compressed papers to PDF.
"""

import subprocess
import shutil
from pathlib import Path

from compression_framework.models import CompressedPaper


# ============================================================
# Escape latex
# ============================================================

def latex_escape(text):

    replacements = {

        "\\": r"\textbackslash{}",

        "&": r"\&",

        "%": r"\%",

        "$": r"\$",

        "#": r"\#",

        "_": r"\_",

        "{": r"\{",

        "}": r"\}",

    }

    for k,v in replacements.items():

        text = text.replace(k,v)

    return text


# ============================================================
# Latex template
# ============================================================

LATEX_TEMPLATE = r"""
\documentclass[11pt]{article}

\usepackage[a4paper,margin=1in]{geometry}

\usepackage[utf8]{inputenc}

\usepackage[T1]{fontenc}

\begin{document}

%s

\end{document}
"""


# ============================================================
# Build latex
# ============================================================

def build_latex(

    compressed: CompressedPaper,

):

    parts = []

    for sec in compressed.paper.sections:

        if sec.role == "front_matter":
            continue

        if not sec.compressed_text.strip():
            continue

        title = latex_escape(
            sec.title
        )

        text = latex_escape(
            sec.compressed_text
        )

        parts.append(

            "\\section{%s}\n\n%s"

            % (

                title,

                text,

            )

        )

    body = "\n\n".join(

        parts

    )

    return LATEX_TEMPLATE % body



# ============================================================
# Save tex
# ============================================================

def save_tex(

    compressed: CompressedPaper,

    output_dir,

):

    output_dir = Path(output_dir)

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    tex = build_latex(
        compressed
    )

    tex_path = output_dir / "compressed.tex"

    tex_path.write_text(
        tex,
        encoding="utf8"
    )

    compressed.output_tex = str(
        tex_path
    )

    return compressed


# ============================================================
# Compile pdf
# ============================================================

def compile_pdf(

    compressed: CompressedPaper,

):

    if compressed.output_tex == "":

        raise RuntimeError(
            "No tex file found."
        )

    if shutil.which("pdflatex") is None:

        print(
            "⚠️ pdflatex is not installed. PDF generation skipped."
        )

        return compressed

    tex_path = Path(
        compressed.output_tex
    )

    output_dir = tex_path.parent

    subprocess.run(

        [

            "pdflatex",

            "-interaction=nonstopmode",

            "-output-directory",

            str(output_dir),

            str(tex_path),

        ],

        stdout=subprocess.DEVNULL,

        stderr=subprocess.DEVNULL,

        check=False,

    )

    pdf_path = output_dir / "compressed.pdf"

    if pdf_path.exists():

        compressed.output_pdf = str(
            pdf_path
        )

    return compressed


# ============================================================
# Full pipeline
# ============================================================

def build_pdf(

    compressed: CompressedPaper,

    output_dir,

):

    compressed = save_tex(

        compressed,

        output_dir,

    )

    compressed = compile_pdf(

        compressed

    )

    return compressed

