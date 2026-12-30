# Exercise L6.E2 - Generate 10-digit NIC numbers from a person-records input file
import sys
from pathlib import Path


def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def days_to_birthday(birth_date):
    """Return the 1-based day-of-year count from January 1st."""
    year, month, day = map(int, birth_date.split("-"))
    month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if is_leap_year(year):
        month_days[1] = 29
    return sum(month_days[: month - 1]) + day


def generate_nic(birth_date, gender, year_counts):
    """Build the 10-digit NIC number (YYYY + DDD + SSS)."""
    year = birth_date.split("-")[0]
    days = days_to_birthday(birth_date)
    if gender.upper() == "F":
        days += 500

    year_counts[year] = year_counts.get(year, 0) + 1
    order = year_counts[year]
    return f"{year}{days:03d}{order:03d}"


def process_file(input_path, output_path):
    year_counts = {}
    output_lines = []

    with open(input_path, "r", encoding="utf-8") as infile:
        for line in infile:
            line = line.strip()
            if not line:
                continue
            name, birth_date, gender = line.split()
            nic = generate_nic(birth_date, gender, year_counts)
            output_lines.append(f"{name} {nic}")

    with open(output_path, "w", encoding="utf-8") as outfile:
        outfile.write("\n".join(output_lines) + ("\n" if output_lines else ""))


def main():
    default_input = Path(__file__).resolve().parent.parent / "data" / "input.txt"
    default_output = Path(__file__).resolve().parent.parent / "data" / "output.txt"

    if len(sys.argv) >= 2:
        input_path = Path(sys.argv[1])
        output_path = Path(sys.argv[2]) if len(sys.argv) >= 3 else input_path.parent / "output.txt"
    else:
        entered = input(f"Enter input file name [{default_input}]: ").strip()
        input_path = Path(entered) if entered else default_input
        output_path = default_output if not entered else input_path.parent / "output.txt"

    process_file(input_path, output_path)
    print(f"NIC records written to {output_path}")


if __name__ == "__main__":
    main()
