"""Build docs/test_cases.csv from the test docstrings."""
import ast
import csv
from pathlib import Path

root = Path(__file__).resolve().parent.parent
rows = []
for file in sorted((root / "tests").glob("test_*.py")):
    for node in ast.parse(file.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_"):
            lines = [line.strip() for line in ast.get_docstring(node).splitlines()]
            case_id, title = [part.strip() for part in lines[0].split("|")]
            fields = dict(line.split(": ", 1) for line in lines[1:] if ": " in line)
            source = ast.unparse(node)
            kind = "Known defect (xfail)" if "pytest.mark.xfail" in source else "Pass expected"
            rows.append([case_id, title, fields["Steps"], fields["Expected"], kind, f"{file.name}::{node.name}"])

with open(root / "docs" / "test_cases.csv", "w", newline="", encoding="utf-8") as out:
    writer = csv.writer(out)
    writer.writerow(["ID", "Title", "Steps", "Expected result", "Automation status", "Script"])
    writer.writerows(sorted(rows))
print(len(rows), "test cases written")
