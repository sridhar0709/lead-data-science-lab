"""Refresh the offline dashboard from adjacent, independently cloned studies."""
from pathlib import Path
import json
import re

here = Path(__file__).resolve().parent
projects = {"experiment":"offer-experiment", "forecast":"demand-forecasting",
            "monitor":"model-drift-monitoring"}
data = {key: json.loads((here.parent/name/"results.json").read_text())
        for key, name in projects.items()}
payload = json.dumps(data, indent=2, allow_nan=False).replace("<", r"\u003c")
page = here/"review.html"
html, count = re.subn(r"const data=.*?;\nconst el=", lambda _: "const data="+payload+";\nconst el=",
                      page.read_text(encoding="utf8"), flags=re.S)
if count != 1:
    raise ValueError("Expected a single data block")
page.write_text(html, encoding="utf8")
(here/"results.json").write_text(payload+"\n", encoding="utf8")
