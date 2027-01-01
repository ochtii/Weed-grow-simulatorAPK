from pathlib import Path
import base64
import hashlib
import json
import zlib

source = Path("WeedGrowImperium-0.1.199-test.apk").read_bytes()
assert hashlib.sha256(source).hexdigest() == "be2a71c4af0eb5a6e57dd760b05dbfa55a467c41007ba54e593300fc7fe94889"
encoded = b"".join(Path(f"patch-200/delta-{part}").read_bytes() for part in range(6))
operations = json.loads(zlib.decompress(base64.b64decode(encoded)))
apk = b"".join(
    source[operation[0]:operation[0] + operation[1]]
    if isinstance(operation, list) else base64.b64decode(operation)
    for operation in operations
)
assert len(apk) == 96477338
assert hashlib.sha256(apk).hexdigest() == "0378de9462f663d044032a061ea48b1310c21264f9b4482a053d17d2649d4410"
Path("WeedGrowImperium-0.1.200.apk").write_bytes(apk)
