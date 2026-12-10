"""Regenerate the standalone clean edition after editing index.html."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
page = (root / 'index.html').read_text(encoding='utf8')
for old, new in [
    ('<html lang="ru">', '<html lang="ru" data-glitches="off">'),
    ('<title>KÖZ</title>', '<title>KÖZ · Без гличей</title>'),
]:
    if page.count(old) != 1:
        raise ValueError(f'Expected exactly one {old}')
    page = page.replace(old, new)
target = root / 'clean.html'
if '--check' in sys.argv:
    if target.read_text(encoding='utf8') != page:
        sys.exit('Run python tools/sync_clean.py to update clean.html')
else:
    target.write_bytes(page.encode('utf8'))
