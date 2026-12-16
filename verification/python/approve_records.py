"""Task 61a: apply the author's approval to registry records (sets approval_date and approved_by).

  python approve_records.py --by Uxod --date YYYY-MM-DD [--all | --ids ID ...] [--except ID ...]

Run only on the author's explicit decision. Edits the JSON text in place, line by line, so the files'
formatting is kept; then re-run generate_lean.py, lake build and the test suite (the registry hash changes).
"""
from __future__ import annotations

import argparse
import json
import re

import make_approval_list as M
import registry

FILES = {"parameters.json", "equations.json", "epistemic-claims.json", "requirements.json", "bridges.json",
         "hypotheses.json", "blockers.json", "configurations.json"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--by", required=True)
    ap.add_argument("--date", required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--all", action="store_true")
    g.add_argument("--ids", nargs="+")
    ap.add_argument("--except", dest="exclude", nargs="*", default=[])
    a = ap.parse_args()
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", a.date)
    want = None if a.all else set(a.ids)
    done = 0
    for name in FILES:
        p = registry.SPEC / name
        text = p.read_text(encoding="utf-8")
        before = json.loads(text)
        ids = {r["id"] for v in M.groups().values() for r in v}
        for rid in sorted(ids):
            if rid in a.exclude or (want is not None and rid not in want):
                continue
            # An explicit `"approved_by": null` directly after the date is replaced, not duplicated:
            # a duplicate key would silently keep the null on load.
            pat = re.compile(r'("id": "' + re.escape(rid) + r'"(?:(?!"id": ").)*?"approval_date": )null'
                             r'(?:, "approved_by": null)?', re.S)
            text, n = pat.subn(lambda m: m.group(1) + json.dumps(a.date) + ', "approved_by": ' + json.dumps(a.by), text, count=1)
            done += n
        after = json.loads(text)
        assert type(before) is type(after)
        p.write_text(text, encoding="utf-8", newline="\n")
    print(f"approved {done} records")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
