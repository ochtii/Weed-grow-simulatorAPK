from pathlib import Path
import zlib,base64,json,hashlib
a=Path('WeedGrowImperium-0.1.192-test.apk').read_bytes()
assert hashlib.sha256(a).hexdigest()=='09e0643af688aa818be8938f5e30671e498b102f8817c320f8a66c259f43d931'
d=json.loads(zlib.decompress(base64.b64decode(Path('delta').read_bytes())))
b=b''.join(a[k[0]:k[0]+k[1]] if isinstance(k,list) else base64.b64decode(k) for k in d)
assert hashlib.sha256(b).hexdigest()=='3f5601ba4bee03ead16903bc95b3af1346597c412d97bc7df7c16b8fbe3005fb'
Path('WeedGrowImperium-0.1.193-test.apk').write_bytes(b)
