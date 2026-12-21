from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
def check(p):
 with p.open('rb') as f:
  h=hashlib.sha256()
  for block in iter(lambda:f.read(1048576),b''): h.update(block)
  return h.hexdigest()
for name,info in json.loads((root/'parts.json').read_text(encoding='utf8')).items():
 dest=root/name
 if dest.exists():
  if check(dest)!=info['sha256']: raise SystemExit('Existing file differs: '+name)
 else:
  dest.parent.mkdir(parents=True,exist_ok=True)
  tmp=dest.with_name(dest.name+'.joining')
  with tmp.open('xb') as f:
   for part in info['parts']: f.write((root/part).read_bytes())
  if check(tmp)!=info['sha256']: raise SystemExit('Checksum mismatch: '+name)
  tmp.rename(dest)
 print('Verified',name)
