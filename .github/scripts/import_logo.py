import os,json,subprocess,sys,base64,struct
from pathlib import Path
t=json.loads(os.environ['LOGO_TRANSFER'])
for k in ('download_url','completion_token'):
 if t.get(k): print('::add-mask::'+t[k],flush=True)
p=Path('assets/finance-club-logo.png')
r=subprocess.run([sys.executable,'.github/scripts/library_file_transfer.py','materialize',str(p.resolve())],input=json.dumps(t),text=True,capture_output=True)
if r.returncode: raise SystemExit('Logo transfer failed')
raw=p.read_bytes()
assert raw[:8]==b'\x89PNG\r\n\x1a\n'
w,h=struct.unpack('>II',raw[16:24])
# Display the original artwork in a tight SVG viewport, without modifying its pixels.
vb=f'{w*.14} {h*.34} {w*.70} {h*.30}'
svg='<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="'+vb+'"><image width="'+str(w)+'" height="'+str(h)+'" xlink:href="data:image/png;base64,'+base64.b64encode(raw).decode()+'"/></svg>'
Path('assets/club-logo.svg').write_text(svg)
print('Original logo imported and display viewport created.')
