#!/usr/bin/env python3
"""Render commissioning-checklist.md from commissioning-checklist.json.

Run:  python3 -I render_checklist.py          rewrite the readable copy
      python3 -I render_checklist.py --check  fail if the readable copy is out of date
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
METHOD = {"automated": "A", "attested": "T", "both": "A+T"}


def render(doc):
    out = ["# Commissioning checklist (generated from commissioning-checklist.json; edit the JSON)", "",
           "Method: A = automated, T = attested by a named role, A+T = both. All items are mandatory when applicable.",
           "Result states and aggregation rules are defined in the JSON file.", ""]
    for section, title in doc["sections"].items():
        out += [f"## {section} — {title}", "", "| ID | Requirement | Method | Evidence | May await source |",
                "| --- | --- | --- | --- | --- |"]
        out += [f"| {i['id']} | {i['requirement']} | {METHOD[i['verification']]} | {i['evidence_required']} | "
                f"{'yes' if i['deferrable_until_source'] else ''} |" for i in doc["items"] if i["section"] == section]
        out.append("")
    out += ["## Result states", "", "| State | Meaning |", "| --- | --- |"]
    out += [f"| `{k}` | {v} |" for k, v in doc["result_states"].items()]
    out += ["", "## Rules", ""] + [f"- {r}" for r in doc["rules"]] + [""]
    return "\n".join(out)


def main():
    text = render(json.loads((HERE / "commissioning-checklist.json").read_text()))
    target = HERE / "commissioning-checklist.md"
    if sys.argv[1:] == ["--check"]:
        sys.exit(0 if target.read_text() == text else "commissioning-checklist.md is out of date")
    target.write_text(text)


if __name__ == "__main__":
    main()
