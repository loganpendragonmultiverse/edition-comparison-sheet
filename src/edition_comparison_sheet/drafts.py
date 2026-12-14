"""Read a Manuscript Placeholder Collector count report and print revision totals."""

import json
import sys
from pathlib import Path


def summarize(data: object) -> dict[str, int]:
    if (
        not isinstance(data, dict)
        or data.get("format") != "forge-draft-counts.v1"
        or not isinstance(data.get("changes"), list)
    ):
        raise ValueError("Choose a draft count report")
    totals = {"before": 0, "after": 0}
    seen = set()
    for row in data["changes"]:
        if (
            not isinstance(row, dict)
            or any(type(row.get(k)) is not int or row[k] < 0 for k in totals)
            or any(not isinstance(row.get(k), str) for k in ("section", "category"))
        ):
            raise ValueError("Invalid draft row")
        key = (row["section"], row["category"])
        if key in seen or row["after"] - row["before"] != row.get("delta"):
            raise ValueError("Duplicate or inconsistent draft row")
        seen.add(key)
        for k in totals:
            totals[k] += row[k]
    return dict(**totals, delta=totals["after"] - totals["before"])


if __name__ == "__main__":
    print(json.dumps(summarize(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")))))
