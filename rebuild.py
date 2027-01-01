from pathlib import Path
import zlib,base64,json,hashlib
a=Path('WeedGrowImperium-0.1.197-test.apk').read_bytes()
assert hashlib.sha256(a).hexdigest()=='7b5d23ed562aef5860dadb2ccc6600676f6051d90ed928b762f75a5b32917afb'
d=json.loads(zlib.decompress(base64.b64decode(Path('delta').read_bytes())))
b=b''.join(a[k[0]:k[0]+k[1]] if isinstance(k,list) else base64.b64decode(k) for k in d)
assert hashlib.sha256(b).hexdigest()=='c856422d675f537254f13356f9de9b8e36592872848ee34b7a63a39509cfdab7'
Path('WeedGrowImperium-0.1.198-test.apk').write_bytes(b)
