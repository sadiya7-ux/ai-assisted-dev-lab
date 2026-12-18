import csv
from collections import Counter, defaultdict
from pathlib import Path


def main():
    csv_path = Path(__file__).with_name("Class survey.csv")
    language_by_section = defaultdict(Counter)

    with csv_path.open(encoding="utf-8-sig", newline="") as survey_file:
        reader = csv.DictReader(survey_file)
        required_columns = {"Section", "Favourite programming language"}
        missing_columns = required_columns.difference(reader.fieldnames or [])
        if missing_columns:
            raise ValueError(f"CSV is missing required columns: {', '.join(sorted(missing_columns))}")

        for row in reader:
            section = (row["Section"] or "").strip()
            language = (row["Favourite programming language"] or "").strip()
            if section and language:
                language_by_section[section][language] += 1

    if not language_by_section:
        print("No programming language responses found.")
        return

    for section, counts in language_by_section.items():
        highest_count = max(counts.values())
        most_liked = sorted(
            language for language, count in counts.items() if count == highest_count
        )
        print(f"Section {section}: {', '.join(most_liked)} ({highest_count} votes)")


if __name__ == "__main__":
    main()
