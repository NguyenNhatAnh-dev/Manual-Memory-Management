class Program:
    def __init__(self, statements):
        self.statements = statements

    def __repr__(self):
        return f"Program({len(self.statements)} statements)"


class DeclareStmt:
    def __init__(self, type_name, var_name, line):
        self.type_name = type_name
        self.var_name = var_name
        self.line = line

    def __repr__(self):
        return f"Declare({self.type_name} {self.var_name}, line={self.line})"


class AllocStmt:
    def __init__(self, var_name, line):
        self.var_name = var_name
        self.line = line

    def __repr__(self):
        return f"Alloc({self.var_name}, line={self.line})"


class FreeStmt:
    def __init__(self, var_name, line):
        self.var_name = var_name
        self.line = line

    def __repr__(self):
        return f"Free({self.var_name}, line={self.line})"


class AssignStmt:
    def __init__(self, var_name, value, line):
        self.var_name = var_name
        self.value = value
        self.line = line

    def __repr__(self):
        return f"Assign({self.var_name} = {self.value}, line={self.line})"


class DerefStmt:
    def __init__(self, var_name, line):
        self.var_name = var_name
        self.line = line

    def __repr__(self):
        return f"Deref({self.var_name}, line={self.line})"
