import os,json,subprocess,sys
from pathlib import Path
targets={
 'CREDIT RISK.pdf':('credit-risk','2026-credit-risk.pdf'),
 'probability theory 2.pdf':('discrete-probability-distributions','2026-discrete-probability-distributions.pdf'),
 'fixed_income_antonopoulos_last.pdf':('introduction-to-fixed-income','2026-introduction-to-fixed-income.pdf')
}
transfers=json.loads(os.environ['PRESENTATION_TRANSFERS'])
assert len(transfers)==3 and {t['file_name'] for t in transfers}==set(targets)
for t in transfers:
 for k in ('download_url','completion_token'):
  if t.get(k): print('::add-mask::'+t[k],flush=True)
 pid,name=targets[t['file_name']]
 p=Path('presentations')/name
 r=subprocess.run([sys.executable,'.github/scripts/library_file_transfer.py','materialize',str(p.resolve())],input=json.dumps(t),text=True,capture_output=True)
 if r.returncode: raise SystemExit('Presentation transfer failed: '+name)
 assert p.read_bytes()[:5]==b'%PDF-'
 subprocess.run(['pdftoppm','-f','1','-singlefile','-scale-to','800','-png',str(p),str(Path('assets/thumbnails')/pid)],check=True)
 print('Imported '+name,flush=True)
