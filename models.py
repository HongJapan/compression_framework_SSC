from dataclasses import dataclass, field
from typing import List, Optional
from collections import Counter


# ==========================================================
# SECTION
# ==========================================================

@dataclass
class Section:
    """
    One logical section detected from the paper.
    """

    title: str
    normalized_title: str

    role: str

    level: int

    number: Optional[str]

    content: str

    word_count: int

    target_words: int = 0

    compressed_text: str = ""

    compressed_words: int = 0

    retry_count: int = 0


    @property
    def compression_ratio(self):

        if self.word_count == 0:
            return 0.0

        return self.compressed_words / self.word_count


# ==========================================================
# PAPER
# ==========================================================

@dataclass
class Paper:

    paper_id: str

    title: str = ""

    sections: List[Section] = field(default_factory=list)

    # ------------------------------------------------------

    @property
    def total_words(self):

        return sum(

            s.word_count

            for s in self.sections

        )

    # ------------------------------------------------------

    def total_target_words(self):

        return sum(

            s.target_words

            for s in self.sections

        )

    # ------------------------------------------------------

    def get_sections(

        self,

        role=None

    ):

        if role is None:

            return self.sections

        return [

            s

            for s in self.sections

            if s.role == role

        ]


    # ------------------------------------------------------

    def total_compressed_words(self):

        return sum(

            s.compressed_words

            for s in self.sections

        )

    # ------------------------------------------------------

    @property
    def overall_compression_ratio(self):

        total = self.total_words()

        if total == 0:

            return 0.0

        return self.total_compressed_words() / total


    # ------------------------------------------------------

    def role_statistics(self):

        stats = {}

        for sec in self.sections:

            stats.setdefault(

                sec.role,

                0

            )

            stats[sec.role] += sec.word_count

        return stats

    # ------------------------------------------------------

    def role_counts(self):

        return Counter(

            s.role

            for s in self.sections

        )

    # ------------------------------------------------------

    def summary(self):

        print("=" * 60)

        print(

            f"Paper: {self.paper_id}"

        )

        print(

            f"Sections: {len(self.sections)}"

        )

        print(

            f"Total words: {self.total_words()}"

        )

        print()

        print(

            "Role statistics"

        )

        print("-" * 60)

        for k,v in self.role_statistics().items():

            print(

                f"{k:15s} {v:6d}"

            )

        print("=" * 60)


# ==========================================================
# COMPRESSED PAPER
# ==========================================================

@dataclass
class CompressedPaper:

    version: str

    model_name: str

    paper: Paper

    final_text: str = ""

    output_pdf: str = ""

    output_tex: str = ""

    total_words: int = 0
