import csv
from collections import defaultdict
from pathlib import Path


def format_hours(hours):
    return f"{hours:g}"


def main():
    csv_path = Path(__file__).with_name("Class survey.csv")
    sleep_by_section = defaultdict(list)

    with csv_path.open(encoding="utf-8-sig", newline="") as survey_file:
        reader = csv.DictReader(survey_file)
        required_columns = {"Section", "Hours of sleep last night"}
        missing_columns = required_columns.difference(reader.fieldnames or [])
        if missing_columns:
            raise ValueError(f"CSV is missing required columns: {', '.join(sorted(missing_columns))}")

        for row in reader:
            section = (row["Section"] or "").strip()
            sleep_hours = (row["Hours of sleep last night"] or "").strip()
            if not section or not sleep_hours:
                continue

            try:
                sleep_by_section[section].append(float(sleep_hours))
            except ValueError as error:
                raise ValueError(
                    f"Invalid sleep value on CSV line {reader.line_num}: {sleep_hours!r}"
                ) from error

    if not sleep_by_section:
        print("No sleep-hour responses found.")
        return

    for section in sorted(sleep_by_section):
        hours = sleep_by_section[section]
        least = min(hours)
        most = max(hours)
        difference = most - least
        print(
            f"Section {section}: difference = {format_hours(difference)} hours "
            f"(range {format_hours(least)}-{format_hours(most)}); "
            f"least = {format_hours(least)} hours"
        )

    overall_least = min(min(hours) for hours in sleep_by_section.values())
    sections_with_least = sorted(
        section
        for section, hours in sleep_by_section.items()
        if overall_least in hours
    )
    print(
        f"Overall least: {format_hours(overall_least)} hours "
        f"(Section {', '.join(sections_with_least)})"
    )


if __name__ == "__main__":
    main()
