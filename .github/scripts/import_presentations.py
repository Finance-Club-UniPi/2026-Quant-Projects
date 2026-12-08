"""Import only the ten expected PDFs using authorized, expiring transfers."""
import json
import os
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
projects = json.loads((root / 'data/projects.json').read_text())['projects']
expected = {p['filename']: p for p in projects}
transfers = json.loads(os.environ['PRESENTATION_TRANSFERS'])
if len(transfers) != len(expected):
    raise SystemExit('Expected exactly ten presentation transfers.')
seen = set()
for transfer in transfers:
    name = transfer.get('file_name')
    if name not in expected or name in seen:
        raise SystemExit('Unexpected or duplicate presentation filename.')
    seen.add(name)
    for field in ('download_url', 'completion_token'):
        if transfer.get(field):
            print('::add-mask::' + transfer[field], flush=True)
    destination = root / 'presentations' / name
    destination.parent.mkdir(exist_ok=True)
    result = subprocess.run([sys.executable, str(root / '.github/scripts/library_file_transfer.py'), 'materialize', str(destination)], input=json.dumps(transfer), text=True, capture_output=True)
    if result.returncode:
        raise SystemExit('Presentation download failed: ' + name)
    if destination.read_bytes()[:5] != b'%PDF-':
        raise SystemExit('Invalid PDF: ' + name)
    thumbnails = root / 'assets/thumbnails'
    thumbnails.mkdir(parents=True, exist_ok=True)
    subprocess.run(['pdftoppm','-f','1','-singlefile','-scale-to','800','-png',str(destination),str(thumbnails/expected[name]['id'])], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print('Imported ' + name, flush=True)
