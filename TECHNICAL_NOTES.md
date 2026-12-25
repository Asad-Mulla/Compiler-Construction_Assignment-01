# TalkCode language definition and grammar

## Design decisions resolving unspecified requirements
1. **Ambiguous informal wording:** accepting arbitrary paraphrases would make parsing unpredictable. Decision: a fixed, documented vocabulary is used; case is ignored. Reason: conversational feel with deterministic grammar.
2. **Statement boundaries:** the assignment does not define separators. Decision: newline separates simple statements; semicolons are not supported. Reason: readable CLI examples and straightforward line diagnostics.
3. **Block termination:** the assignment does not define closing syntax. Decision: `end if` closes an if construct and `end loop` closes a while construct. Reason: explicit, unambiguous nesting.
4. **Declaration initialization:** the example gives `Yo` and `Make` separately but does not specify combined form. Decision: both `yo x` and `yo x make expression` are allowed; assignment uses `make x = expression`. Reason: supports declaration and convenient initialization.
5. **Alternative-condition wording:** no exact else-if phrase is prescribed. Decision: `or if condition then` is else-if and `otherwise` is else. Reason: conversational and mutually distinct.
6. **Comparison wording:** natural language can express comparisons in many ways. Decision: six canonical phrases map to `==`, `!=`, `>`, `<`, `>=`, `<=`. Reason: avoid overlapping interpretations.
7. **Case and identifiers:** decision: keywords are case-insensitive; identifiers preserve spelling in the AST. Identifiers start with a letter/underscore and continue with letters, digits, underscores.

## Informal keyword/expression inventory
| Informal expression | Conventional meaning | Example | Token category |
|---|---|---|---|
| yo | variable declaration | `yo age` | DECLARE |
| make | assignment / initialization marker | `make age = 20` | ASSIGN |
| plus | addition | `a plus 2` | PLUS |
| minus | subtraction | `a minus 2` | MINUS |
| times | multiplication | `a times 2` | STAR |
| over | division | `a over 2` | SLASH |
| show | output | `show age` | SHOW |
| ask | input | `ask age` | ASK |
| if | conditional start | `if age bigger than 18 then` | IF |
| then | condition/body separator | `if x is not 0 then` | THEN |
| otherwise | else branch | `otherwise` | ELSE |
| or if | else-if branch | `or if x is equal to 2 then` | ELIF |
| end if | conditional terminator | `end if` | END_IF |
| while | while-loop start | `while x smaller than 5 do` | WHILE |
| do | loop/body separator | `while x smaller than 5 do` | DO |
| end loop | loop terminator | `end loop` | END_LOOP |
| is equal to | equality | `x is equal to 5` | EQ |
| is not | inequality | `x is not 5` | NE |
| bigger than | greater-than | `x bigger than 5` | GT |
| smaller than | less-than | `x smaller than 5` | LT |
| at least | greater-or-equal | `x at least 5` | GE |
| at most | less-or-equal | `x at most 5` | LE |
| and | logical conjunction | `x bigger than 0 and x smaller than 9` | AND |
| or | logical disjunction | `x is 0 or x is 1` | OR |
| not | logical negation | `not ready` | NOT |
| true / false | Boolean literals | `if true then` | TRUE / FALSE |

## Lexical conventions
- **Identifiers:** `[A-Za-z_][A-Za-z0-9_]*`.
- **Numbers:** integer or decimal (`12`, `3.14`).
- **Strings:** single- or double-quoted; basic escaped characters are accepted by the scanner.
- **Operators:** conversational words for arithmetic and comparison; `and`, `or`, `not` for Boolean composition.
- **Statement boundary:** newline. Blank lines and `#` comments are ignored.
- **Case sensitivity:** keywords and phrases are case-insensitive; identifier spelling is preserved.

## EBNF
```ebnf
program       = { statement | EOL } EOF ;
statement     = declaration | assignment | output | input | if_stmt | while_stmt ;
declaration   = "yo" IDENT [ "make" expression ] EOL ;
assignment    = "make" IDENT "=" expression EOL ;
output        = "show" expression EOL ;
input         = "ask" IDENT EOL ;
if_stmt       = "if" expression "then" EOL block
                { "or if" expression "then" EOL block }
                [ "otherwise" EOL block ] "end if" [ EOL ] ;
while_stmt    = "while" expression "do" EOL block "end loop" [ EOL ] ;
block         = { statement | EOL } ;
expression    = logical_or ;
logical_or    = logical_and { "or" logical_and } ;
logical_and   = relation { "and" relation } ;
relation      = additive [ ("is equal to" | "is not" | "bigger than" |
                "smaller than" | "at least" | "at most") additive ] ;
additive      = multiplicative { ("plus" | "minus") multiplicative } ;
multiplicative= unary { ("times" | "over") unary } ;
unary         = [ "not" | "minus" ] primary ;
primary       = NUMBER | STRING | IDENT | "true" | "false" | "(" expression ")" ;
```

The grammar is implemented with a **recursive-descent parser**. It is suitable because the grammar is small, has explicit block terminators, and uses precedence functions for expressions. The parser is top-down and each grammar level maps to a method. The AST stores declarations, assignments, input/output, if branches, while blocks, and expression operators.
