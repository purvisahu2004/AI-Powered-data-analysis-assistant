
import sqlglot
from sqlglot import exp


FORBIDDEN_NODES = {
    "Insert",
    "Update",
    "Delete",
    "Create",
    "Drop",
    "Alter",
    "TruncateTable",
    "Command",
    "Into",
    "Lock",
    "Grant",
    "Revoke",
    "Merge",
}


def validate_sql(query: str):

    if not query or not query.strip():
        return {
            "valid": False,
            "message": "SQL query cannot be empty."
        }

    try:
        # Parse SQL using MySQL dialect
        statements = sqlglot.parse(query, read="mysql")

        # Allow exactly one SQL statement
        if len(statements) != 1 or statements[0] is None:
            return {
                "valid": False,
                "message": "Only one SQL statement is allowed."
            }

        parsed_query = statements[0]

        # Allow SELECT queries only
        if not isinstance(parsed_query, exp.Select):
            return {
                "valid": False,
                "message": "Only SELECT queries are allowed."
            }

        # Inspect all AST nodes
        for node in parsed_query.walk():

            if node.__class__.__name__ in FORBIDDEN_NODES:
                return {
                    "valid": False,
                    "message": (
                        f"Forbidden SQL operation: "
                        f"{node.__class__.__name__}"
                    )
                }

        return {
            "valid": True,
            "message": "SQL query passed basic validation."
        }

    except Exception as error:
        return {
            "valid": False,
            "message": f"Invalid SQL syntax: {str(error)}"
        }
