"""Render a literature summary with one row per publication."""

import csv
import re
from collections import defaultdict
from html import escape
from pathlib import Path

REPORTS = Path(__file__).resolve().parents[1] / "reports"
FOCUS = {
    "Benin",
    "Brazil",
    "Burkina Faso",
    "Colombia",
    "India",
    "Mexico",
    "Philippines",
    "Sierra Leone",
    "Uganda",
}


def distinct(rows, field):
    return list(dict.fromkeys(row[field] for row in rows if row[field]))


def lines(values):
    return "".join(f"<p>{escape(item)}</p>" for item in values) or "—"


def link(url, label):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def comparison(row):
    number = row["estimate"].replace("-", "−")
    if float(row["estimate"]) > 0 and not row["unit"].startswith("percent "):
        number = "+" + number
    if row["interpretation"].startswith("Approximately zero"):
        number = "≈" + number
    unit = "pp" if row["unit"] == "percentage points" else row["unit"]
    endpoint = row["outcome"]
    detail_keys = (
        "design",
        "timing",
        "population_or_denominator",
        "interpretation",
        "source_version",
    )
    details = lines([row[key] for key in detail_keys if row[key]])
    return (
        '<div class="result">'
        f"<strong>{escape(number)} {escape(unit)}</strong> "
        f'{escape(row["exposure_vs_comparator"])}. {escape(endpoint)}. '
        f'<small>{escape(row["precision"])}</small> '
        f'{link(row["source_url"], row["source_location"])}'
        f"<details><summary>Design and interpretation</summary>"
        f"{details}"
        "</details></div>"
    )


def study_row(rows):
    first = rows[0]
    locations = sorted({c for r in rows for c in r["location"].split(", ")})
    paper = link(first["source_url"], f'{first["study"]} ({first["year"]})')
    pdfs = distinct(rows, "local_pdf")
    if pdfs:
        paper += "<br>" + link(pdfs[0], "Local PDF")
    note_texts = distinct(rows, "notes")
    notes = lines(p for note in note_texts for p in note.split("\n\n"))
    for sources in distinct(rows, "notes_source"):
        for entry in sources.splitlines():
            label, _, url = entry.rpartition("\t")
            source_link = link(url, label or "Evidence for this note")
            notes += f"<p>{source_link}</p>"
    fields = [
        paper,
        notes,
        lines(distinct(rows, "population_or_denominator")),
        lines(locations),
        lines(distinct(rows, "election_years")),
        lines(distinct(rows, "outcome_data_source")),
        lines(
            [
                f"{x} primary domains"
                for x in distinct(rows, "n_primary_outcome_domains")
            ]
        ),
        lines(distinct(rows, "outcome")),
        "".join(comparison(row) for row in rows),
    ]
    cells = "".join(f"<td>{cell}</td>" for cell in fields)
    countries = escape("|".join(locations), quote=True)
    focused = int(bool(FOCUS.intersection(locations)))
    study_id = re.sub(r"[^\w]+", "-", first["study"].lower()).strip("-")
    attrs = (
        f'id="{study_id}-{first["year"]}" '
        f'data-locations="{countries}" data-focus="{focused}"'
    )
    return f"<tr {attrs}>{cells}</tr>"


def main():
    with (REPORTS / "vote_choice_estimates.csv").open(newline="") as file:
        rows = list(csv.DictReader(file))
    studies = defaultdict(list)
    for row in rows:
        studies[row["study"], row["year"]].append(row)
    countries = sorted({c for r in rows for c in r["location"].split(", ")})
    template = Path(__file__).with_name("evidence_template.html").read_text()
    options = "".join(f"<option>{escape(c)}</option>" for c in countries)
    body = "\n".join(study_row(studies[k]) for k in sorted(studies))
    rendered = (
        template.replace("{{row_count}}", str(len(rows)))
        .replace("{{publication_count}}", str(len(studies)))
        .replace("{{countries}}", options)
        .replace("{{rows}}", body)
    )
    (REPORTS / "vote_choice_estimates.html").write_text(rendered)


if __name__ == "__main__":
    main()
