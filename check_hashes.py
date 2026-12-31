import hashlib
import json
import os
import zipfile

TARGET = "9e197e76303449f31f54eeaed6473848e9fafecfc5b9418abbdf655accfa7143"


def describe(path):
    size = os.path.getsize(path)
    with open(path, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    print("FILE", path, size, digest, "TARGET_MATCH=%s" % (digest == TARGET))
    if not zipfile.is_zipfile(path):
        return
    zf = zipfile.ZipFile(path)
    names = zf.namelist()
    if "manifest.json" in names:
        try:
            info = json.loads(zf.read("manifest.json"))
            print(
                "   XAPK pkg=%s versionName=%s versionCode=%s minSdk=%s splits=%s"
                % (
                    info.get("package_name"),
                    info.get("version_name"),
                    info.get("version_code"),
                    info.get("min_sdk_version"),
                    [n for n in names if n.endswith(".apk")],
                )
            )
        except Exception as exc:
            print("   manifest.json parse error", exc)
    else:
        print("   APK entries=%d lib_present=%s sample=%s" % (len(names), any(n.startswith("lib/") for n in names), names[:8]))


for root in ("out", "single", "ack"):
    if not os.path.isdir(root):
        continue
    for dirpath, _dirnames, files in os.walk(root):
        for name in sorted(files):
            describe(os.path.join(dirpath, name))
