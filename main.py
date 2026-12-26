from pathlib import Path

line = "I buzzed at 6:00 AM, 6:09, and 6:18 while you promised God you'd \"go to bed at 9 tonight\"; by 6:27 I shut down because I refuse to enable a known liar."
limit = 200
assert len(line) <= limit
output = Path('/output')
output.mkdir(parents=True, exist_ok=True)
(output / 'entry.txt').write_text(line + '\n', encoding='utf-8')
