from pathlib import Path
import zlib,base64,json,hashlib
a=Path('WeedGrowImperium-0.1.193-test.apk').read_bytes()
assert hashlib.sha256(a).hexdigest()=='3f5601ba4bee03ead16903bc95b3af1346597c412d97bc7df7c16b8fbe3005fb'
d=json.loads(zlib.decompress(base64.b64decode(Path('delta').read_bytes())))
b=b''.join(a[k[0]:k[0]+k[1]] if isinstance(k,list) else base64.b64decode(k) for k in d)
assert hashlib.sha256(b).hexdigest()=='c5b1f3cdbad02d062b8cbda33e1dab1ac648b7563d1d45ddb0eebdee37d31b08'
Path('WeedGrowImperium-0.1.194-test.apk').write_bytes(b)
