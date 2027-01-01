from pathlib import Path
import zlib,base64,json,hashlib
a=Path('WeedGrowImperium-0.1.196-test.apk').read_bytes()
assert hashlib.sha256(a).hexdigest()=='8b255d6ca877b341538198eefc3772d61e33ed8b0e7b35d6f106dc57b1309768'
d=json.loads(zlib.decompress(base64.b64decode(Path('delta').read_bytes())))
b=b''.join(a[k[0]:k[0]+k[1]] if isinstance(k,list) else base64.b64decode(k) for k in d)
assert hashlib.sha256(b).hexdigest()=='7b5d23ed562aef5860dadb2ccc6600676f6051d90ed928b762f75a5b32917afb'
Path('WeedGrowImperium-0.1.197-test.apk').write_bytes(b)
