from enum import Enum, auto
import re


class TokenType(Enum):
    KEYWORD = auto()
    IDENT = auto()
    NUMBER = auto()
    LPAREN = auto()
    RPAREN = auto()
    SEMICOLON = auto()
    EQUALS = auto()
    EOF = auto()


class Token:
    def __init__(self, type, value, line):
        self.type = type
        self.value = value
        self.line = line

    def __repr__(self):
        return f"Token({self.type.name}, {self.value!r}, line={self.line})"


KEYWORDS = {"int", "ptr", "alloc", "free", "deref"}

TOKEN_SPEC = [
    ("KEYWORD",   r"\b(?:int|ptr|alloc|free|deref)\b"),
    ("NUMBER",    r"\d+"),
    ("IDENT",     r"[a-zA-Z_][a-zA-Z0-9_]*"),
    ("LPAREN",    r"\("),
    ("RPAREN",    r"\)"),
    ("SEMICOLON", r";"),
    ("EQUALS",    r"="),
    ("NEWLINE",   r"\n"),
    ("SKIP",      r"[ \t]+"),
    ("MISMATCH",  r"."),
]

MASTER_PATTERN = re.compile(
    "|".join(f"(?P<{name}>{pattern})" for name, pattern in TOKEN_SPEC)
)


def tokenize(source_code):
    tokens = []
    line_num = 1

    for match in MASTER_PATTERN.finditer(source_code):
        kind = match.lastgroup
        value = match.group()

        if kind == "NEWLINE":
            line_num += 1
        elif kind == "SKIP":
            continue
        elif kind == "MISMATCH":
            raise SyntaxError(f"Unexpected character {value!r} at line {line_num}")
        else:
            token_type = TokenType[kind]
            tokens.append(Token(token_type, value, line_num))

    tokens.append(Token(TokenType.EOF, None, line_num))
    return tokens
