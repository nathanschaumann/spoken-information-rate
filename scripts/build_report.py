"""Embed results/report-data.json into index.html (the page reads its data from an inline JSON block).

    python3 scripts/analyze.py && python3 scripts/build_report.py
    python3 scripts/build_report.py --check    # fail if index.html is out of date
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
PAGE = ROOT / "index.html"
PAT = re.compile(r'(<script id="data" type="application/json">)(.*?)(</script>)', re.S)


def main():
    data = json.loads((ROOT / "results" / "report-data.json").read_text())
    html = PAGE.read_text()
    m = PAT.search(html)
    if not m:
        sys.exit("no data block found in index.html")
    if "--check" in sys.argv:
        if json.loads(m.group(2)) != data:
            sys.exit("index.html is out of date: run scripts/build_report.py")
        print("index.html matches results/report-data.json")
        return
    block = json.dumps(data, indent=1, ensure_ascii=False).replace("</", "<\\/")
    PAGE.write_text(html[:m.start(2)] + block + html[m.end(2):])
    print("index.html updated")


if __name__ == "__main__":
    main()
