"""TalkCode CLI entry point. Exit codes: 0 success, 1 lexical, 2 syntax, 3 file/usage."""
import argparse, pathlib, sys
from compiler import Compiler

DEMO = '''# TalkCode demonstration program
yo score make 10
make score = score plus 5
show "Current score:"
show score
if score bigger than 10 then
    show "Good progress"
    if score is equal to 15 then
        show "Exactly fifteen"
    otherwise
        show "Another score"
    end if
otherwise
    show "Keep practicing"
end if
make counter = 0
while counter smaller than 3 do
    show counter
    make counter = counter plus 1
end loop
'''

def run(source, title='SOURCE PROGRAM'):
    print(f'===== {title} =====')
    print(source.rstrip() or '(empty source)')
    tokens, ast, errors, status = Compiler().compile(source)
    print('\n===== TOKEN STREAM =====')
    for token in tokens: print(token)
    print(f'\n===== PARSING RESULT: {status} =====')
    if errors:
        for error in errors: print(error)
    if ast:
        print('\n===== ABSTRACT SYNTAX TREE (AST) =====')
        print(ast.pretty())
    return 1 if status == 'LEXICAL ERROR' else 2 if status == 'SYNTAX ERROR' else 0

def main():
    ap=argparse.ArgumentParser(description='CAIPLC - TalkCode Phase 1 compiler front end')
    ap.add_argument('file', nargs='?', help='TalkCode source file (.talk)')
    ap.add_argument('--demo', action='store_true', help='run the built-in demonstration')
    args=ap.parse_args()
    if args.demo or not args.file: code=run(DEMO, 'BUILT-IN DEMONSTRATION')
    else:
        path=pathlib.Path(args.file)
        try: source=path.read_text(encoding='utf-8')
        except OSError as exc: print(f'File error: {exc}', file=sys.stderr); return 3
        code=run(source, f'SOURCE PROGRAM: {path.name}')
    return code
if __name__ == '__main__': sys.exit(main())
