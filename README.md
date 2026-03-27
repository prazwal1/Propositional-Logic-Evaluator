# Propositional Logic Evaluator

**Programming Languages Assignment**  
Master of Science in Computer Science  
Asian Institute of Technology, Thailand  

---

## Overview

A propositional logic evaluator for a small formal language consisting of the Boolean constants `t` (true) and `f` (false) and the binary operators conjunction (`^`) and disjunction (`v`).

Given a well-formed expression, the system produces two outputs:

- **Evaluated truth value** — `t` or `f`
- **Prefix (Polish) notation** — an equivalent parenthesis-free representation

The project is implemented in Python using the [SLY](https://github.com/dabeaz/sly) library for lexing and LALR(1) parsing, with a [PySide6](https://doc.qt.io/qtforpython/) graphical user interface.

---

## Language Specification

| Symbol | Meaning         | Example |
|--------|----------------|---------|
| `t`    | Boolean true    | `t`     |
| `f`    | Boolean false   | `f`     |
| `^`    | Conjunction (∧) | `t ^ f` |
| `v`    | Disjunction (∨) | `t v f` |

**Operator precedence:** `^` binds more tightly than `v`.  
**Associativity:** both operators are left-associative.

### Example expressions

| Input            | Result | Prefix notation   |
|------------------|--------|-------------------|
| `t`              | `t`    | `t`               |
| `f`              | `f`    | `f`               |
| `t ^ f`          | `f`    | `^ t f`           |
| `t v f`          | `t`    | `v t f`           |
| `t v f ^ f`      | `t`    | `v t ^ f f`       |
| `t ^ f v t`      | `t`    | `v ^ t f t`       |

---

## Project Structure

```
.
├── main.py                  # Application entry point
├── src/
│   ├── lexer.py            # SLY lexer - tokenises input
│   ├── parser.py           # SLY LALR(1) parser - builds AST
│   ├── ast_structs.py      # AST node classes (Bool, BinOp)
│   ├── evaluator.py        # Recursive truth-value evaluator
│   └── prefix.py           # Recursive prefix-notation generator
├── gui/
|    ├── project_ui.py      # PySide6 UI class (auto-generated)
|    └── Project UI.ui      # Qt Designer source file
├── report/
│   ├── report.tex          # Report tex
│   ├── gui_idle.png        # Sceenshot of GUI
│   ├── gui_eval.png        # Sceenshot of GUI Evalutation
│   ├── gui_prefix.png      # Sceenshot of GUI Prefix Notation
│   └── gui_error.png       # Sceenshot of GUI Error
├── assets/
│   └── icon.png            # Icons for the APplication
└── README.md   
```

---

## Requirements

- Python 3.10 or later
- [SLY](https://pypi.org/project/sly/)
- [PySide6](https://pypi.org/project/PySide6/)

Install all dependencies with:

```bash
pip install sly PySide6
```

---

## Running the Application

```bash
python main.py
```

---

## Pre-built Release (Linux)

A standalone Linux executable is provided under [Releases](../../releases).  
No Python installation required.

```bash
# Download LogicEvaluator from the latest release, then:
chmod +x LogicEvaluator
./LogicEvaluator
```

> **Note:** Built on Ubuntu 24 (x86-64). The binary includes the Python runtime and all dependencies.

---

## How It Works

The system follows a classical compiler front-end pipeline:

```
Input string
  → Lexer (tokenise)
  → Parser (build AST)
  → Evaluator / Prefix Printer (tree walk)
  → Output
```

1. **Lexer** (`lexer.py`) — scans the input string and emits a token stream of `TRUE`, `FALSE`, `AND`, and `OR` tokens.
2. **Parser** (`parser.py`) — an LALR(1) parser constructs an abstract syntax tree. Operator precedence and left-associativity are enforced via a SLY `precedence` declaration.
3. **AST nodes** (`ast_structs.py`) — two node types: `Bool` (leaf) and `BinOp` (internal node with operator and two children).
4. **Evaluator** (`evaluator.py`) — recursively traverses the AST and returns `t` or `f`.
5. **Prefix printer** (`prefix.py`) — recursively traverses the AST and returns the prefix-notation string.

---

## License

This project was developed as a course assignment and is intended for academic use.