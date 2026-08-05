# Structured Section-wise Compression (SSC)

Official implementation of the **Structured Section-wise Compression (SSC)** framework for compressing scientific papers while preserving AI-based peer review quality.

---

## Overview

Structured Section-wise Compression (SSC) compresses scientific papers by processing each section independently.

Instead of rewriting the manuscript globally, SSC preserves the original document organization and applies compression to individual sections according to predefined budgets. This design maintains the logical structure of the paper while substantially reducing document length.

The framework is designed for AI-assisted scientific paper screening and large-scale scientific document processing.

---

## Features

- Section-wise compression
- Preservation of document structure
- Independent section budgets
- Modular compression pipeline
- Model-agnostic LLM adapter
- Flexible prompt construction

---

## Repository Structure

```text
compression_framework_SSC/
├── adapters/
│   ├── base.py               # Base LLM interface
│   ├── gpt4o.py              # GPT-4o implementation
│   └── __init__.py
│
├── budget.py                 # Section budget allocation
├── builder.py                # Prompt builder
├── cleaner.py                # Output cleaning
├── compressor.py             # Compression engine
├── config.py                 # Configuration
├── models.py                 # Data models
├── parser.py                 # Paper parser
├── pdf.py                    # PDF utilities
├── prompts.py                # Prompt templates
├── reader.py                 # Document reader
├── roles.py                  # Prompt roles
├── run_pipeline.py           # Main pipeline
├── tests.py
├── requirements.txt
└── LICENSE
```

---

## Installation

```bash
git clone https://github.com/USERNAME/compression_framework_SSC.git

cd compression_framework_SSC

pip install -r requirements.txt
```

---

## Quick Start

Run the compression pipeline

```bash
python run_pipeline.py
```

Configuration options can be modified in

```
config.py
```

---

## How It Works

The SSC pipeline consists of the following stages:

```
Scientific Paper
        │
        ▼
Document Reader
        │
        ▼
Paper Parser
        │
        ▼
Section Budget Allocation
        │
        ▼
Prompt Builder
        │
        ▼
LLM Adapter
        │
        ▼
Section-wise Compression
        │
        ▼
Output Cleaning
        │
        ▼
Compressed Paper
```

---

## Compression Strategy

SSC preserves the original document organization throughout the compression process.

Each section is compressed independently using dedicated prompts and section-specific compression budgets. The compressed sections are then assembled to reconstruct the complete manuscript.

Compared with holistic rewriting approaches, SSC prioritizes structural consistency and minimizes unnecessary document reorganization.

---

## Requirements

- Python 3.10+
- OpenAI API
- Dependencies listed in `requirements.txt`

---

## Citation



## License

MIT License
