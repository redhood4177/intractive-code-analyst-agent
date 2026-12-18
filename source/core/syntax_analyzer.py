
import ast


def check_syntax(source_code: str, filename: str = "<input>") -> dict:
    """
    Check whether the provided Python source code
    can be parsed successfully.
    """

    try:
        tree = ast.parse(source_code, filename=filename)

        return {
            "valid": True,
            "filename": filename,
            "message": "Syntax is valid.",
            "line_count": len(source_code.splitlines()),
            "node_count": sum(1 for _ in ast.walk(tree))
        }

    except SyntaxError as error:
        return {
            "valid": False,
            "filename": filename,
            "message": error.msg,
            "line": error.lineno,
            "column": error.offset,
            "error_type": "SyntaxError"
        }
