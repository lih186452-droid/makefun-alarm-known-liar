import ast
from pathlib import Path

line = "I buzzed at 6:00 AM, 6:09, and 6:18 while you promised God you'd \"go to bed at 9 tonight\"; by 6:27 I shut down because I refuse to enable a known liar."
tree = ast.parse((Path(__file__).parent / 'main.py').read_text(encoding='utf-8'))
source_line = next(node.value.value for node in tree.body if isinstance(node, ast.Assign) and any(isinstance(target, ast.Name) and target.id == 'line' for target in node.targets))
assert source_line == line
assert len(line) <= 200
print('OK')
