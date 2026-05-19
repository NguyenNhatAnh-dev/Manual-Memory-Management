from lexer import TokenType
from ast_nodes import (
    Program, DeclareStmt, AllocStmt, FreeStmt, AssignStmt, DerefStmt
)


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current_token(self):
        return self.tokens[self.pos]

    def eat(self, expected_type):
        token = self.current_token()
        if token.type != expected_type:
            raise SyntaxError(
                f"Expected {expected_type.name} but got "
                f"{token.type.name} ({token.value!r}) at line {token.line}"
            )
        self.pos += 1
        return token

    def parse(self):
        statements = []
        while self.current_token().type != TokenType.EOF:
            stmt = self.parse_statement()
            statements.append(stmt)
        return Program(statements)

    def parse_statement(self):
        token = self.current_token()

        if token.type == TokenType.KEYWORD and token.value in ("int", "ptr"):
            return self.parse_declare()
        elif token.type == TokenType.KEYWORD and token.value == "alloc":
            return self.parse_alloc()
        elif token.type == TokenType.KEYWORD and token.value == "free":
            return self.parse_free()
        elif token.type == TokenType.KEYWORD and token.value == "deref":
            return self.parse_deref()
        elif token.type == TokenType.IDENT:
            return self.parse_assign()
        else:
            raise SyntaxError(
                f"Unexpected token {token.value!r} at line {token.line}"
            )

    def parse_declare(self):
        type_token = self.eat(TokenType.KEYWORD)
        name_token = self.eat(TokenType.IDENT)
        self.eat(TokenType.SEMICOLON)
        return DeclareStmt(type_token.value, name_token.value, type_token.line)

    def parse_alloc(self):
        kw = self.eat(TokenType.KEYWORD)
        self.eat(TokenType.LPAREN)
        name_token = self.eat(TokenType.IDENT)
        self.eat(TokenType.RPAREN)
        self.eat(TokenType.SEMICOLON)
        return AllocStmt(name_token.value, kw.line)

    def parse_free(self):
        kw = self.eat(TokenType.KEYWORD)
        self.eat(TokenType.LPAREN)
        name_token = self.eat(TokenType.IDENT)
        self.eat(TokenType.RPAREN)
        self.eat(TokenType.SEMICOLON)
        return FreeStmt(name_token.value, kw.line)

    def parse_deref(self):
        kw = self.eat(TokenType.KEYWORD)
        self.eat(TokenType.LPAREN)
        name_token = self.eat(TokenType.IDENT)
        self.eat(TokenType.RPAREN)
        self.eat(TokenType.SEMICOLON)
        return DerefStmt(name_token.value, kw.line)

    def parse_assign(self):
        name_token = self.eat(TokenType.IDENT)
        self.eat(TokenType.EQUALS)
        if self.current_token().type == TokenType.NUMBER:
            val_token = self.eat(TokenType.NUMBER)
            value = int(val_token.value)
        elif self.current_token().type == TokenType.IDENT:
            val_token = self.eat(TokenType.IDENT)
            value = val_token.value
        else:
            t = self.current_token()
            raise SyntaxError(
                f"Expected expression but got {t.type.name} ({t.value!r}) "
                f"at line {t.line}"
            )
        self.eat(TokenType.SEMICOLON)
        return AssignStmt(name_token.value, value, name_token.line)
