from pathlib import Path
import zlib,base64,json,hashlib
a=Path('WeedGrowImperium-0.1.198-test.apk').read_bytes()
assert hashlib.sha256(a).hexdigest()=='c856422d675f537254f13356f9de9b8e36592872848ee34b7a63a39509cfdab7'
d=json.loads(zlib.decompress(base64.b64decode(Path('delta').read_bytes())))
b=b''.join(a[k[0]:k[0]+k[1]] if isinstance(k,list) else base64.b64decode(k) for k in d)
assert hashlib.sha256(b).hexdigest()=='be2a71c4af0eb5a6e57dd760b05dbfa55a467c41007ba54e593300fc7fe94889'
Path('WeedGrowImperium-0.1.199-test.apk').write_bytes(b)
