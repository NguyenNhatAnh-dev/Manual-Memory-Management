import sys
from lexer import tokenize
from parser import Parser
from semantic import SemanticAnalyzer


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <filename.mmm>")
        sys.exit(1)

    filename = sys.argv[1]

    try:
        with open(filename, "r") as f:
            source = f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)

    print(f"Analyzing: {filename}")
    print("=" * 50)

    try:
        tokens = tokenize(source)
        print(f"[LEXER] Tokenizing... {len(tokens) - 1} tokens found.")
    except SyntaxError as e:
        print(f"[LEXER] {e}")
        sys.exit(1)

    try:
        parser = Parser(tokens)
        ast = parser.parse()
        print(f"[PARSER] Building AST... {len(ast.statements)} statements parsed.")
    except SyntaxError as e:
        print(f"[PARSER] {e}")
        sys.exit(1)

    print("[SEMANTIC] Analyzing memory safety...")
    print()

    analyzer = SemanticAnalyzer()
    errors, warnings = analyzer.analyze(ast)

    for w in warnings:
        print(f"  {w}")
    for e in errors:
        print(f"  {e}")

    print()
    if not errors and not warnings:
        print("No memory errors found.")
    else:
        print(
            f"Analysis complete: {len(errors)} error(s), "
            f"{len(warnings)} warning(s)."
        )


if __name__ == "__main__":
    main()
