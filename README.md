# MMM Language Simulator

- Detects manual memory management errors in a custom mini-language via a compiler frontend pipeline.

## Tech Stack

- Python 3.6+
- Standard library only (`re`, `enum`, `sys`)

## Core Features

- Tokenizes `.mmm` source files into a typed token stream via regex-based lexical analysis
- Parses token stream into an Abstract Syntax Tree using a Recursive Descent (LL(1)) parser
- Tracks variable state through a symbol table and detects **memory leak**, **double free**, **dangling pointer**, and **use-before-initialization**
- Reports all errors and warnings with exact line numbers
- Continues analysis after semantic errors to report all issues in one pass

## Quick Start

```bash
git clone https://github.com/YOUR_USERNAME/mmm-simulator.git
cd mmm-simulator/mmm_project
python main.py tests/test1_correct.mmm
python main.py tests/test2_double_free.mmm
python main.py tests/test5_uninit.mmm
```

## Architecture / Structure

```
mmm_project/
├── main.py          # Entry point — connects Lexer → Parser → Semantic
├── lexer.py         # Phase 1: regex tokenizer, produces token stream
├── ast_nodes.py     # AST node class definitions
├── parser.py        # Phase 2: recursive descent parser, builds AST
├── semantic.py      # Phase 3: symbol table + state machine error detection
└── tests/
    ├── test1_correct.mmm       # Happy path — no errors
    ├── test2_double_free.mmm   # Double free detection
    ├── test3_dangling.mmm      # Dangling pointer detection
    ├── test4_leak.mmm          # Memory leak detection
    └── test5_uninit.mmm        # Use-before-initialization detection
```

- **Pointer state machine:** `declared` → `allocated` → `freed` — illegal transitions trigger errors
- **Memory leak check** runs after all statements are processed, not inline
- No third-party dependencies — runs on any Python 3.6+ installation