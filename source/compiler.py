"""Coordinates TalkCode lexical and syntax analysis."""
from lexer import Lexer
from parser import Parser, ParseError

class Compiler:
    def compile(self, source):
        tokens, lex_errors = Lexer().tokenize(source)
        if lex_errors: return tokens, None, lex_errors, 'LEXICAL ERROR'
        try:
            ast = Parser(tokens).parse()
            return tokens, ast, [], 'PARSING SUCCESS'
        except ParseError as exc:
            return tokens, None, [str(exc)], 'SYNTAX ERROR'
