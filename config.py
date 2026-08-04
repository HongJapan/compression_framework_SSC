from pathlib import Path

# ============================================================
# ROOT PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent

FRAMEWORK_ROOT = PROJECT_ROOT / "compression_framework"

OUTPUT_ROOT = PROJECT_ROOT / "compression_outputs"

CACHE_ROOT = PROJECT_ROOT / "compression_cache"

OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
CACHE_ROOT.mkdir(parents=True, exist_ok=True)

# ============================================================
# MODEL CONFIG
# ============================================================

DEFAULT_MODEL = "gpt-4o"
DEFAULT_TEMPERATURE = 0.2
DEFAULT_MAX_TOKENS = 2500

# ============================================================
# TARGET WORD COUNTS
# ============================================================

TARGET_WORDS = {
    "8page": 3500,
    "6page": 2800,
    "4page": 1900,
    "2page": 1000,
}



# ============================================================
# FIXED BUDGETS
# ============================================================

FIXED_SECTION_BUDGETS = {

    "8page":{
        "abstract":220,
        "conclusion":180,
        "limitations":180,
    },

    "6page":{
        "abstract":180,
        "conclusion":150,
        "limitations":150,
    },

    "4page":{
        "abstract":170,
        "conclusion":120,
        "limitations":120,
    },

    "2page":{
        "abstract":120,
        "conclusion":80,
        "limitations":80,
    },

}


# ============================================================
# ROLE WEIGHTS BY VERSION
# ============================================================

ROLE_WEIGHTS = {
    "8page": {
        "abstract": 1.2,
        "introduction": 1.3,
        "related_work": 0.8,
        "method": 3.0,
        "experiments": 2.8,
        "results": 2.2,
        "discussion": 1.0,
        "limitations": 0.8,
        "conclusion": 0.7,
        "other": 0.6,
    },

    "6page": {
        "abstract": 1.1,
        "introduction": 1.1,
        "related_work": 0.5,
        "method": 3.2,
        "experiments": 3.0,
        "results": 2.3,
        "discussion": 0.8,
        "limitations": 0.8,
        "conclusion": 0.6,
        "other": 0.5,
    },

    "4page": {
        "abstract": 1.0,
        "introduction": 0.9,
        "related_work": 0.2,
        "method": 3.5,
        "experiments": 3.2,
        "results": 2.5,
        "discussion": 0.5,
        "limitations": 0.8,
        "conclusion": 0.5,
        "other": 0.3,
    },

    "2page": {
        "abstract": 0.8,
        "introduction": 0.7,
        "related_work": 0.0,
        "method": 4.0,
        "experiments": 3.5,
        "results": 2.8,
        "discussion": 0.2,
        "limitations": 0.8,
        "conclusion": 0.4,
        "other": 0.1,
    },
}

# ============================================================
# SECTION PARSING
# ============================================================

MIN_SECTION_CHARS = 300
MAX_SECTION_CHARS = 6000

VALID_ROLES = [
    "abstract",
    "introduction",
    "related_work",
    "method",
    "experiments",
    "results",
    "discussion",
    "limitations",
    "conclusion",
    "other",
]
