"""Create three Datawrapper bar charts from the D.C. Council bill sample."""

import argparse
import csv
import os
from collections import Counter
from getpass import getpass
from pathlib import Path

CATEGORIES = ("Housing", "Education", "Business")
SOURCE_URL = (
    "https://github.com/shmcminn/au-datajour-fall26/blob/master/"
    "class12/bill_categories_sample.csv"
)


def summarize_bills(csv_path):
    counts = {category: Counter() for category in CATEGORIES}
    statuses = set()

    with csv_path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        missing = {"Status", *CATEGORIES} - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Missing CSV columns: {', '.join(sorted(missing))}")

        for row in reader:
            status = row["Status"].strip()
            if status.casefold() == "withdrawn":
                continue
            statuses.add(status)

            # A bill can belong to more than one category.
            for category in CATEGORIES:
                if row[category].strip().lower() == "true":
                    counts[category][status] += 1

    return (
        "New",
        "Under Council Review",
        "Enacted",
        "Under Congressional Review",
        "Official Law",
    ), counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "csv_path",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("bill_categories_sample.csv"),
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="Print counts locally.")
    mode.add_argument("--publish", action="store_true", help="Publish the new charts.")
    args = parser.parse_args()

    try:
        statuses, counts = summarize_bills(args.csv_path)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    if args.dry_run:
        writer = csv.writer(os.sys.stdout)
        writer.writerow(["Legislative status", *CATEGORIES])
        for status in statuses:
            writer.writerow([status, *(counts[category][status] for category in CATEGORIES)])
        return

    from datawrapper import BarChart
    from pandas import DataFrame

    token = os.environ.get("DATAWRAPPER_ACCESS_TOKEN") or getpass("Datawrapper API token: ")
    token = token.strip()
    if not token:
        parser.error("A Datawrapper API token is required.")

    for category in CATEGORIES:
        intro = f"DC Council Data for {category} Bills"
        if category == "Housing":
            title = "DC Council still reviewing the majority of housing bills"
        elif category == "Education":
            title = "The majority of DC Council bills are still under review"
        else:
            title = "DC business council bills out number those that have become law"

        chart = BarChart(
            title=title,
            intro=intro,
            sort_bars=False,
            data=DataFrame({
                "Legislative status": statuses,
                "Bills": [counts[category][status] for status in statuses],
            }),
            byline="Emma Whisman",
            notes="A bill can be counted in more than one category.",
            source_name="DC Council",
            source_url=SOURCE_URL,
        )
        chart.create(access_token=token)
        print(f"{category} editor: https://app.datawrapper.de/chart/{chart.chart_id}/")

        if args.publish:
            chart.publish(access_token=token)
            print(f"{category} public chart: https://datawrapper.dwcdn.net/{chart.chart_id}/")


if __name__ == "__main__":
    main()
