from pathlib import Path
import zlib,base64,json,hashlib
a=Path('WeedGrowImperium-0.1.188-test.apk').read_bytes()
assert hashlib.sha256(a).hexdigest()=='35f1f167d075daa07c7638c4aefe7ba397d54a701c7329e2c41b349a04e4b278'
d=json.loads(zlib.decompress(base64.b64decode(Path('delta').read_bytes())))
b=b''.join(a[k[0]:k[0]+k[1]] if isinstance(k,list) else base64.b64decode(k) for k in d)
assert hashlib.sha256(b).hexdigest()=='03db0f4e416191613339787114a41d1089e7ad591213639417cc07decefa05cd'
Path('WeedGrowImperium-0.1.189-test.apk').write_bytes(b)
