import hashlib
import os
import zipfile

TARGET = "9e197e76303449f31f54eeaed6473848e9fafecfc5b9418abbdf655accfa7143"

for root in ("out", "ack"):
    if not os.path.isdir(root):
        continue
    for dirpath, _dirnames, files in os.walk(root):
        for name in files:
            path = os.path.join(dirpath, name)
            try:
                with open(path, "rb") as fh:
                    data = fh.read()
            except Exception as exc:
                print("ERR", path, exc)
                continue
            digest = hashlib.sha256(data).hexdigest()
            print(
                "FILE",
                path,
                len(data),
                digest,
                "zip=%s" % zipfile.is_zipfile(path),
                "TARGET_MATCH=%s" % (digest == TARGET),
            )
