"""Validate an official capture and regenerate the standalone Skill page."""

import argparse
import base64
import html
import json
import os
from pathlib import Path
import re
import tempfile
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CHARTS = {"BASIC": "B", "ADVANCED": "A", "EXTREME": "E", "MASTER": "M"}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def hundredths(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]+\.[0-9]{2}", value):
        raise ValueError(f"Expected a number with two decimal places: {value!r}")
    return int(value.replace(".", ""))


def points(value):
    return f"{value // 100:,}.{value % 100:02}"


def script_json(value):
    return json.dumps(value, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")


def build(capture, manifests):
    profile = capture["profile"]
    expected = hundredths(profile["Skill"])
    groups, chart_codes, covers, totals = [], {}, {}, {}
    for category, manifest in manifests.items():
        rows = capture[category]["rows"]
        if capture[category]["category"] != category or len(rows) > 25:
            raise ValueError(f"Unexpected {category} category or row count")
        assets = {asset["url"]: asset for asset in read_json(manifest)["assets"]}
        records, images, charts, scores = [], [], [], []
        song_names = set()
        for row in rows:
            title = row["title"]
            if not title.strip() or title in song_names or re.search(r"[|\r\n]", title):
                raise ValueError(f"Invalid or duplicate title in {category}: {title!r}")
            song_names.add(title)
            scores.append(hundredths(row["skill"]))
            if hundredths(row["rate"]) > 10000 or hundredths(row["level"]) > 999:
                raise ValueError(f"Invalid rate or level for {title}")
            records.append("|".join(row[key] for key in ("title", "skill", "rate", "level")))
            charts.append(CHARTS[row["chart"]])
            url = urlsplit(row["cover"])
            if url.scheme != "https" or url.netloc != "p.eagate.573.jp":
                raise ValueError(f"Unexpected cover source for {title}")
            asset = assets[row["cover"]]
            asset_path = manifest.parent / Path(asset["path"]).name
            data = asset_path.read_bytes()
            if asset["contentType"] != "image/jpeg" or not data.startswith(b"\xff\xd8\xff") or not data.endswith(b"\xff\xd9"):
                raise ValueError(f"Invalid JPEG for {title}")
            images.append("data:image/jpeg;base64," + base64.b64encode(data).decode("ascii"))
        if scores != sorted(scores, reverse=True):
            raise ValueError(f"{category} scores are out of order")
        totals[category] = sum(scores)
        groups.append(dict(name=category, total=points(totals[category]), records="\n".join(records)))
        chart_codes[category] = "".join(charts)
        covers[category] = images
    actual = sum(totals.values())
    if actual != expected:
        raise ValueError(f"HOT + OTHER = {points(actual)}, official Skill = {points(expected)}")

    values = {
        "PLAYER": html.escape(capture["player"]),
        "TITLE": html.escape(capture.get("title", "")),
        "SKILL": points(expected),
        "HOT": points(totals["HOT"]),
        "OTHER": points(totals["OTHER"]),
        "ALL": points(hundredths(profile["全曲Skill"])),
        "CLEARS": f'{int(profile["クリア曲数"]):,}',
        "MAX_CLEAR": points(hundredths(profile["最高クリア難度"])),
        "FC": f'{int(profile["フルコンボ曲数"]):,}',
        "MAX_FC": points(hundredths(profile["最高フルコンボ難度"])),
        "GROUPS": script_json(groups),
        "CHARTS": script_json(chart_codes),
        "COVERS": script_json(covers),
    }
    template = (ROOT / "scripts/skill.template.html").read_text(encoding="utf-8")
    return re.sub(r"@@([A-Z_]+)@@", lambda token: values[token[1]], template), totals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("hot_manifest", type=Path)
    parser.add_argument("other_manifest", type=Path)
    parser.add_argument("--output", type=Path, default=ROOT / "outputs/drummania-skill.html")
    args = parser.parse_args()
    try:
        page, totals = build(read_json(args.capture), {"HOT": args.hot_manifest, "OTHER": args.other_manifest})
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=args.output.parent, delete=False) as file:
            temporary = Path(file.name)
            file.write(page)
        try:
            os.replace(temporary, args.output)
        finally:
            temporary.unlink(missing_ok=True)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"Update failed: {error}\n")
    print(f'HOT {points(totals["HOT"])} + OTHER {points(totals["OTHER"])} = {points(sum(totals.values()))}')
    print(args.output)


if __name__ == "__main__":
    main()
