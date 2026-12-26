"""Reproduce the index from the public December 2026 English release."""

import json, hashlib, sys, unicodedata
from pathlib import Path


def ascii_text(s):
    return (
        unicodedata.normalize("NFKD", s.replace("–", "-").replace("’", "'"))
        .encode("ascii", "ignore")
        .decode()
        .lower()
    )


data = Path(sys.argv[1]).read_bytes()
assert (
    hashlib.sha256(data).hexdigest()
    == "e5893a6f698a80565b469494e0b1a382dab2b17a71d9b130f221189a01fa49d1"
)
out = {}
for line in data.splitlines():
    x = json.loads(line)["facts"]
    if not x["definitions"]:
        continue
    out[ascii_text(x["title"])] = [
        [j["from"], j["revId"], " ".join(ascii_text(j["head"]).split()[:7])]
        for j in x["definitions"]
    ]
out["democracy"] = [
    ["2004", 9010988, "citizens can change laws"],
    ["2014", 640278523, "equal participation"],
    ["2024", 1265626262, "power rests with people"],
]
Path("history.json").write_text(json.dumps(out, indent=1) + "\n")
