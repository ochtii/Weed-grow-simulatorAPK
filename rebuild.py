from pathlib import Path
import zlib,base64,json,hashlib
a=Path('WeedGrowImperium-0.1.194-test.apk').read_bytes()
assert hashlib.sha256(a).hexdigest()=='c5b1f3cdbad02d062b8cbda33e1dab1ac648b7563d1d45ddb0eebdee37d31b08'
d=json.loads(zlib.decompress(base64.b64decode(Path('delta').read_bytes())))
b=b''.join(a[k[0]:k[0]+k[1]] if isinstance(k,list) else base64.b64decode(k) for k in d)
assert hashlib.sha256(b).hexdigest()=='a1f77babba8d64325eea4192f19889827798ee74d9f7e2f5bc38f1f71beca766'
Path('WeedGrowImperium-0.1.195-test.apk').write_bytes(b)
