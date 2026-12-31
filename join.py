from pathlib import Path
import zlib,struct,hashlib
a=Path('WeedGrowImperium-0.1.186-test.apk').read_bytes()
assert hashlib.sha256(a).hexdigest()=='c241edac22b9c6529346b9c33baa5cb59fbcd3c2cb91657d6ee9a41177272493'
d=zlib.decompress(Path('update.bin').read_bytes())
b=bytearray()
p=0
while p<len(d):
    m,i,n=struct.unpack_from('<III',d,p)
    p+=12
    b.extend(d[p:p+m])
    b.extend(a[i:i+n])
    p+=m
assert hashlib.sha256(b).hexdigest()=='9aa2ac5a5238ba2eaa1ef81861d55cd60a656ed9e697445393017fe8a126ea45'
Path('WeedGrowImperium-0.1.187-test.apk').write_bytes(b)
