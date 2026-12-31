from pathlib import Path
import zlib,struct,hashlib
a=Path('WeedGrowImperium-0.1.185-test.apk').read_bytes()
assert hashlib.sha256(a).hexdigest()=='8fa395c5f2df05c47eec3f8168aaa111cfec99577f86f6a39363e53a20d7338c'
d=zlib.decompress(Path('update.bin').read_bytes())
b=bytearray()
p=0
while p<len(d):
    m,i,n=struct.unpack_from('<III',d,p)
    p+=12
    b.extend(d[p:p+m])
    b.extend(a[i:i+n])
    p+=m
assert hashlib.sha256(b).hexdigest()=='c241edac22b9c6529346b9c33baa5cb59fbcd3c2cb91657d6ee9a41177272493'
Path('WeedGrowImperium-0.1.186-test.apk').write_bytes(b)
