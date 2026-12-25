"""Regex-based lexer for the case-insensitive TalkCode language."""
import re
from tokens import Token

# Multi-word phrases are matched before ordinary identifiers.
PHRASES = {
    'is equal to': ('EQ', '=='), 'is not': ('NE', '!='),
    'bigger than': ('GT', '>'), 'smaller than': ('LT', '<'),
    'at least': ('GE', '>='), 'at most': ('LE', '<='),
    'or if': ('ELIF', 'or if'), 'end if': ('END_IF', 'end if'),
    'end loop': ('END_LOOP', 'end loop'),
}
WORDS = {
    'yo': 'DECLARE', 'make': 'ASSIGN', 'plus': 'PLUS', 'minus': 'MINUS',
    'times': 'STAR', 'over': 'SLASH', 'show': 'SHOW', 'ask': 'ASK',
    'if': 'IF', 'otherwise': 'ELSE', 'then': 'THEN', 'while': 'WHILE',
    'do': 'DO', 'and': 'AND', 'or': 'OR', 'not': 'NOT',
    'true': 'TRUE', 'false': 'FALSE',
}
STARTERS = set(WORDS) | {'otherwise'}
TOKEN_RE = re.compile(r'''(?P<SPACE>[ \t]+)|(?P<COMMENT>\#.*)|(?P<NUMBER>\d+(?:\.\d+)?)|(?P<STRING>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|(?P<OP>==|!=|>=|<=|[+*/<>=(),-])|(?P<IDENT>[A-Za-z_][A-Za-z0-9_]*)|(?P<INVALID>.)''')

class LexError(Exception):
    pass

class Lexer:
    def tokenize(self, source):
        tokens, errors = [], []
        lines = source.splitlines()
        for line_no, line in enumerate(lines, 1):
            # Newlines are explicit statement separators. Blank/comment-only lines are ignored.
            if not line.strip() or line.lstrip().startswith('#'):
                continue
            # Detect an unknown command word only at statement position.
            first = re.match(r'\s*([A-Za-z_][A-Za-z0-9_]*)', line)
            if first:
                word = first.group(1).lower()
                known_starts = {'yo','make','show','ask','if','while','otherwise','or','end'}
                if word not in known_starts:
                    errors.append(f"Lexical error at line {line_no}, column {first.start(1)+1}: unknown command/keyword {first.group(1)!r}")
                    continue
            pos = 0
            while pos < len(line):
                # Phrase matching uses word boundaries and is case-insensitive.
                phrase_hit = None
                for phrase, (kind, value) in sorted(PHRASES.items(), key=lambda x: -len(x[0])):
                    m = re.match(re.escape(phrase) + r'(?![A-Za-z0-9_])', line[pos:], re.I)
                    if m and (pos == 0 or not (line[pos-1].isalnum() or line[pos-1] == '_')):
                        phrase_hit = (m, kind, value); break
                if phrase_hit:
                    m, kind, value = phrase_hit
                    tokens.append(Token(kind, value, line_no, pos+1)); pos += len(m.group(0)); continue
                m = TOKEN_RE.match(line, pos)
                if not m:
                    errors.append(f"Lexical error at line {line_no}, column {pos+1}: invalid token")
                    pos += 1; continue
                text = m.group(0); kind = m.lastgroup
                if kind in ('SPACE', 'COMMENT'):
                    if kind == 'COMMENT': break
                elif kind == 'INVALID':
                    errors.append(f"Lexical error at line {line_no}, column {pos+1}: invalid token {text!r}")
                elif kind == 'IDENT':
                    word = text.lower()
                    tokens.append(Token(WORDS.get(word, 'IDENT'), text, line_no, pos+1))
                elif kind == 'NUMBER': tokens.append(Token('NUMBER', text, line_no, pos+1))
                elif kind == 'STRING': tokens.append(Token('STRING', text[1:-1], line_no, pos+1))
                elif kind == 'OP':
                    opmap = {'+':'PLUS','-':'MINUS','*':'STAR','/':'SLASH','==':'EQ','!=':'NE','>':'GT','<':'LT','>=':'GE','<=':'LE','=':'EQUAL','(':'LPAREN',')':'RPAREN',',':'COMMA'}
                    tokens.append(Token(opmap[text], text, line_no, pos+1))
                pos = m.end()
            tokens.append(Token('EOL', '\\n', line_no, len(line)+1))
        tokens.append(Token('EOF', '', len(lines)+1, 1))
        return tokens, errors
