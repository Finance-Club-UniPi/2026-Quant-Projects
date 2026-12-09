import os,json,subprocess,sys
from pathlib import Path
t=json.loads(os.environ['PCA_TRANSFER'])
for k in ('download_url','completion_token'):
 if t.get(k): print('::add-mask::'+t[k],flush=True)
p=Path('presentations/2026-principal-component-analysis.pdf')
r=subprocess.run([sys.executable,'.github/scripts/library_file_transfer.py','materialize',str(p.resolve())],input=json.dumps(t),text=True,capture_output=True)
if r.returncode: raise SystemExit('PCA file transfer failed')
assert p.read_bytes()[:5]==b'%PDF-'
subprocess.run(['pdftoppm','-f','1','-singlefile','-scale-to','800','-png',str(p),'assets/thumbnails/principal-component-analysis'],check=True)
