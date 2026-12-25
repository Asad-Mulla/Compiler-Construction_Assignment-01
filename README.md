# CAIPLC — TalkCode Compiler Front End

**Course:** CS-310T Compiler Construction · **Assignment:** #01, Phase 1 · **Semester:** Fall 2026

CAIPLC is a beginner-friendly Python 3 command-line compiler front end for **TalkCode**, a small conversational programming language. It implements regular-expression lexical analysis, recursive-descent syntax analysis, and readable AST construction.

> **Scope:** This is a Phase 1 front end. It does not execute TalkCode, perform semantic analysis, or generate target code.

## Requirements
- Python 3.9 or newer
- Visual Studio Code (recommended)
- No third-party Python packages are required to run the compiler.

## Run in VS Code
1. Extract `CAIPLC_Source.zip`.
2. Open the extracted `CAIPLC` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Change directory to `source`:
   ```bash
   cd source
   ```
5. Run the built-in demonstration:
   ```bash
   python main.py --demo
   ```
6. Run any supplied test program:
   ```bash
   python main.py ../tests/valid_declaration.talk
   ```

On Windows, use `py` instead of `python` if that is how Python is configured:
```powershell
py main.py --demo
py main.py ..\tests\valid_loop.talk
```

## Exit codes
| Code | Meaning |
|---:|---|
| 0 | Lexing and parsing succeeded; AST generated |
| 1 | Lexical error |
| 2 | Syntax error |
| 3 | File/usage error |

## TalkCode quick reference
| TalkCode | Meaning |
|---|---|
| `yo name` | Declare variable |
| `yo name make expression` | Declare and initialize |
| `make name = expression` | Assign/update variable |
| `plus`, `minus`, `times`, `over` | Arithmetic operators |
| `is equal to`, `is not`, `bigger than`, `smaller than`, `at least`, `at most` | Relational operators |
| `show expression` | Output |
| `ask name` | Input into a variable |
| `if condition then` … `otherwise` … `end if` | Conditional / alternative |
| `or if condition then` | Alternative condition |
| `while condition do` … `end loop` | While loop |
| `and`, `or`, `not` | Logical operators |

TalkCode is case-insensitive. Identifiers begin with a letter or underscore. Numbers are integers or decimals. Strings use single or double quotes. Each simple statement occupies one line; blocks end with `end if` or `end loop`. `#` begins a comment.

## Project structure
```text
CAIPLC/
├── source/
│   ├── main.py
│   ├── compiler.py
│   ├── lexer.py
│   ├── parser.py
│   ├── tokens.py
│   └── ast_nodes.py
├── tests/
│   ├── valid_declaration.talk
│   ├── unknown_keyword.talk
│   ├── missing_operand.talk
│   ├── invalid_conditional.talk
│   ├── nested_conditional.talk
│   └── valid_loop.talk
├── outputs/                 # Actual CLI logs from verification
├── screenshots/             # Actual terminal screenshots
├── README.md
├── Technical_Report.docx
└── Technical_Report.pdf
```

## Architecture
`main.py` reads a `.talk` file and calls `Compiler`. The compiler runs `Lexer` first. If lexical analysis succeeds, `Parser` validates the token stream and builds AST nodes. The CLI prints the source, full token stream, status, errors (if any), and AST (on success).

## Test suite
The six assignment-mandated cases are in `tests/`. To rerun them from the project root:
```bash
python source/main.py tests/valid_declaration.talk
python source/main.py tests/unknown_keyword.talk
python source/main.py tests/missing_operand.talk
python source/main.py tests/invalid_conditional.talk
python source/main.py tests/nested_conditional.talk
python source/main.py tests/valid_loop.talk
```

## Known Phase 1 limitations
- No runtime evaluation, symbol table, type checking, or undeclared-variable checking.
- No functions, arrays, user-defined procedures, or code generation.
- Unknown command detection is intentionally performed at the beginning of a statement; ordinary words in expression positions are treated as identifiers.
- Input/output are represented in the AST only; they are not executed.
