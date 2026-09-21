"""Analyze weather-station temperature observations."""

import argparse
import csv
from collections import defaultdict
from datetime import datetime


def read_observations(filename):
	"""Read observations grouped by station and return parsing errors.

	Each valid observation is stored as ``(date, temperature)``, where date
	is a ``datetime.date`` and temperature is a float.  Errors are returned
	as ``(line_number, message)`` tuples instead of stopping the whole read.
	"""
	observations = defaultdict(list)
	errors = []
	seen = set()

	with open(filename, "r", newline="", encoding="utf-8-sig") as input_file:
		reader = csv.reader(input_file)

		for row in reader:
			line_number = reader.line_num

			if not row or all(not field.strip() for field in row):
				continue

			if line_number == 1 and [field.strip().lower() for field in row] == [
				"station", "date", "temperature"
			]:
				continue

			if len(row) != 3:
				errors.append((line_number, "malformed row: expected 3 fields"))
				continue

			station, date_text, temperature_text = (field.strip() for field in row)

			if not station:
				errors.append((line_number, "malformed row: station is empty"))
				continue

			try:
				observation_date = datetime.strptime(date_text, "%Y-%m-%d").date()
			except ValueError:
				errors.append((line_number, "invalid date"))
				continue

			try:
				temperature = float(temperature_text)
			except ValueError:
				errors.append((line_number, "invalid temperature"))
				continue

			if not -100 <= temperature <= 150:
				errors.append((line_number, "temperature outside -100 to 150"))
				continue

			key = (station, observation_date)
			if key in seen:
				errors.append((line_number, "duplicate observation"))
				continue

			seen.add(key)
			observations[station].append((observation_date, temperature))

	for station in observations:
		observations[station].sort(key=lambda item: item[0])

	return dict(observations), errors


def station_statistics(observations):
	"""Return minimum, maximum, and mean temperature for observations."""
	temperatures = [temperature for _, temperature in observations]
	if not temperatures:
		raise ValueError("station has no observations")

	return min(temperatures), max(temperatures), sum(temperatures) / len(temperatures)


def station_outliers(observations):
	"""Return stations whose latest temperature exceeds their mean."""
	return {
		station: observations_for_station[-1][1]
		for station, observations_for_station in observations.items()
		if observations_for_station
		and observations_for_station[-1][1]
		> station_statistics(observations_for_station)[2]
	}


def write_statistics(filename, observations):
	"""Write alphabetical station statistics to a CSV file."""
	with open(filename, "w", newline="", encoding="utf-8") as output_file:
		writer = csv.writer(output_file)
		writer.writerow(["station", "minimum", "maximum", "mean"])

		for station in sorted(observations):
			minimum, maximum, mean = station_statistics(observations[station])
			writer.writerow([
				station,
				f"{minimum:.1f}",
				f"{maximum:.1f}",
				f"{mean:.1f}",
			])


def main():
	"""Read an input CSV file and write station statistics."""
	parser = argparse.ArgumentParser(description="Analyze weather observations")
	parser.add_argument("input_filename", help="input observations CSV file")
	parser.add_argument("output_filename", help="output statistics CSV file")
	arguments = parser.parse_args()

	try:
		observations, errors = read_observations(arguments.input_filename)
		write_statistics(arguments.output_filename, observations)
	except (OSError, csv.Error) as error:
		print(f"File error: {error}")
		return 1

	for line_number, message in errors:
		print(f"Line {line_number}: {message}")

	return 0


if __name__ == "__main__":
	raise SystemExit(main())
