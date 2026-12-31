from pathlib import Path
import zlib,base64,json,hashlib
a=Path('WeedGrowImperium-0.1.190-test.apk').read_bytes()
assert hashlib.sha256(a).hexdigest()=='b2c2db9bdf3eb924c2c1b4d483bdaa50d18e69946f46ca122f501ed1d8554f3c'
d=json.loads(zlib.decompress(base64.b64decode(Path('delta').read_bytes())))
b=b''.join(a[k[0]:k[0]+k[1]] if isinstance(k,list) else base64.b64decode(k) for k in d)
assert hashlib.sha256(b).hexdigest()=='1fb52ab51c6f9546119fada1bfc2781711e183cd9beaf7db3f4a243a55c3a16e'
Path('WeedGrowImperium-0.1.191-test.apk').write_bytes(b)
