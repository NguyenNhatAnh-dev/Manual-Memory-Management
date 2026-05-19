from ast_nodes import (
    Program, DeclareStmt, AllocStmt, FreeStmt, AssignStmt, DerefStmt
)


class SemanticAnalyzer:
    def __init__(self):
        self.symbol_table = {}
        self.errors = []
        self.warnings = []

    def analyze(self, program):
        for stmt in program.statements:
            if isinstance(stmt, DeclareStmt):
                self.handle_declare(stmt)
            elif isinstance(stmt, AllocStmt):
                self.handle_alloc(stmt)
            elif isinstance(stmt, FreeStmt):
                self.handle_free(stmt)
            elif isinstance(stmt, AssignStmt):
                self.handle_assign(stmt)
            elif isinstance(stmt, DerefStmt):
                self.handle_deref(stmt)

        self.check_memory_leaks()
        return self.errors, self.warnings

    def handle_declare(self, stmt):
        if stmt.var_name in self.symbol_table:
            self.errors.append(
                f"Line {stmt.line}: ERROR - Variable '{stmt.var_name}' "
                f"is already declared"
            )
            return
        self.symbol_table[stmt.var_name] = {
            "type": stmt.type_name,
            "status": "declared",
            "declared_line": stmt.line,
            "last_op_line": stmt.line,
        }

    def handle_alloc(self, stmt):
        if stmt.var_name not in self.symbol_table:
            self.errors.append(
                f"Line {stmt.line}: ERROR - Undeclared variable "
                f"'{stmt.var_name}'"
            )
            return

        entry = self.symbol_table[stmt.var_name]

        if entry["type"] != "ptr":
            self.errors.append(
                f"Line {stmt.line}: ERROR - Cannot allocate memory for "
                f"non-pointer variable '{stmt.var_name}' (type: {entry['type']})"
            )
            return

        if entry["status"] == "allocated":
            self.warnings.append(
                f"Line {stmt.line}: WARNING - Memory leak: '{stmt.var_name}' "
                f"is reallocated without being freed first "
                f"(allocated at line {entry['last_op_line']})"
            )

        entry["status"] = "allocated"
        entry["last_op_line"] = stmt.line

    def handle_free(self, stmt):
        if stmt.var_name not in self.symbol_table:
            self.errors.append(
                f"Line {stmt.line}: ERROR - Undeclared variable "
                f"'{stmt.var_name}'"
            )
            return

        entry = self.symbol_table[stmt.var_name]

        if entry["type"] != "ptr":
            self.errors.append(
                f"Line {stmt.line}: ERROR - Cannot free non-pointer "
                f"variable '{stmt.var_name}' (type: {entry['type']})"
            )
            return

        if entry["status"] == "freed":
            self.errors.append(
                f"Line {stmt.line}: ERROR - Double free of pointer "
                f"'{stmt.var_name}' (already freed at line {entry['last_op_line']})"
            )
            return

        if entry["status"] == "declared":
            self.errors.append(
                f"Line {stmt.line}: ERROR - Freeing unallocated pointer "
                f"'{stmt.var_name}' (never allocated)"
            )
            return

        entry["status"] = "freed"
        entry["last_op_line"] = stmt.line

    def handle_assign(self, stmt):
        if stmt.var_name not in self.symbol_table:
            self.errors.append(
                f"Line {stmt.line}: ERROR - Undeclared variable "
                f"'{stmt.var_name}'"
            )
            return

        if isinstance(stmt.value, str):
            if stmt.value not in self.symbol_table:
                self.errors.append(
                    f"Line {stmt.line}: ERROR - Undeclared variable "
                    f"'{stmt.value}'"
                )
                return
            rhs_entry = self.symbol_table[stmt.value]
            if rhs_entry["status"] == "declared":
                self.errors.append(
                    f"Line {stmt.line}: ERROR - Use before initialization: "
                    f"variable '{stmt.value}' has not been assigned a value"
                )
                return

        entry = self.symbol_table[stmt.var_name]
        entry["status"] = "initialized"
        entry["last_op_line"] = stmt.line

    def handle_deref(self, stmt):
        if stmt.var_name not in self.symbol_table:
            self.errors.append(
                f"Line {stmt.line}: ERROR - Undeclared variable "
                f"'{stmt.var_name}'"
            )
            return

        entry = self.symbol_table[stmt.var_name]

        if entry["type"] != "ptr":
            self.errors.append(
                f"Line {stmt.line}: ERROR - Cannot dereference non-pointer "
                f"variable '{stmt.var_name}' (type: {entry['type']})"
            )
            return

        if entry["status"] == "declared":
            self.errors.append(
                f"Line {stmt.line}: ERROR - Use before initialization: "
                f"pointer '{stmt.var_name}' has not been allocated"
            )
            return

        if entry["status"] == "freed":
            self.errors.append(
                f"Line {stmt.line}: ERROR - Dangling pointer: "
                f"'{stmt.var_name}' was freed at line {entry['last_op_line']}"
            )
            return

    def check_memory_leaks(self):
        for name, entry in self.symbol_table.items():
            if entry["type"] == "ptr" and entry["status"] == "allocated":
                self.warnings.append(
                    f"Line {entry['declared_line']}: WARNING - Memory leak: "
                    f"pointer '{name}' was allocated but never freed"
                )
