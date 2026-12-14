import pytest

from edition_comparison_sheet.drafts import summarize


def test_draft_totals() -> None:
    rows = [{"section": "One", "category": "Research", "before": 2, "after": 0, "delta": -2}]
    data = {"format": "forge-draft-counts.v1", "changes": rows}
    assert summarize(data) == {"before": 2, "after": 0, "delta": -2}
    rows.extend(rows)
    with pytest.raises(ValueError):
        summarize(data)
