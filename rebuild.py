from pathlib import Path
import zlib,base64,json,hashlib
a=Path('WeedGrowImperium-0.1.187-test.apk').read_bytes()
assert hashlib.sha256(a).hexdigest()=='9aa2ac5a5238ba2eaa1ef81861d55cd60a656ed9e697445393017fe8a126ea45'
d=json.loads(zlib.decompress(base64.b64decode(Path('delta').read_bytes())))
b=b''.join(a[k[0]:k[0]+k[1]] if isinstance(k,list) else base64.b64decode(k) for k in d)
assert hashlib.sha256(b).hexdigest()=='35f1f167d075daa07c7638c4aefe7ba397d54a701c7329e2c41b349a04e4b278'
Path('WeedGrowImperium-0.1.188-test.apk').write_bytes(b)
