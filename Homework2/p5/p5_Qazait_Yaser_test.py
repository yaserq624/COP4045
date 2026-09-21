import csv
import os
import tempfile
import unittest
from datetime import date

from p5_Qazait_Yaser import (
    read_observations,
    station_outliers,
    station_statistics,
    write_statistics,
)


class TestWeatherStationAnalyzer(unittest.TestCase):

    def make_csv(self, content):
        file_descriptor, filename = tempfile.mkstemp(suffix=".csv")
        os.close(file_descriptor)
        with open(filename, "w", encoding="utf-8", newline="") as output_file:
            output_file.write(content)
        self.addCleanup(lambda: os.remove(filename))
        return filename

    def test_valid_data_is_grouped_and_sorted(self):
        filename = self.make_csv(
            "station,date,temperature\n"
            "Beta,2024-01-02,12\n"
            "Alpha,2024-01-03,8.5\n"
            "Beta,2024-01-01,10\n"
        )

        observations, errors = read_observations(filename)

        self.assertEqual(errors, [])
        self.assertEqual(
            observations["Beta"],
            [(date(2024, 1, 1), 10.0), (date(2024, 1, 2), 12.0)],
        )

    def test_invalid_data_reports_line_numbers(self):
        filename = self.make_csv(
            "station,date,temperature\n"
            "A,not-a-date,20\n"
            "B,2024-01-01,151\n"
            "C,2024-01-01\n"
        )

        observations, errors = read_observations(filename)

        self.assertEqual(observations, {})
        self.assertEqual([error[0] for error in errors], [2, 3, 4])
        self.assertIn("invalid date", errors[0][1])
        self.assertIn("temperature outside", errors[1][1])
        self.assertIn("malformed row", errors[2][1])

    def test_duplicate_observation_is_rejected(self):
        filename = self.make_csv(
            "A,2024-01-01,10\n"
            "A,2024-01-01,11\n"
        )

        observations, errors = read_observations(filename)

        self.assertEqual(observations["A"], [(date(2024, 1, 1), 10.0)])
        self.assertEqual(errors, [(2, "duplicate observation")])

    def test_station_statistics(self):
        observations = [(date(2024, 1, 1), 10.0), (date(2024, 1, 2), 14.0)]

        self.assertEqual(station_statistics(observations), (10.0, 14.0, 12.0))

    def test_station_outliers_uses_latest_temperature(self):
        observations = {
            "A": [(date(2024, 1, 1), 10.0), (date(2024, 1, 2), 15.0)],
            "B": [(date(2024, 1, 1), 15.0), (date(2024, 1, 2), 10.0)],
        }

        self.assertEqual(station_outliers(observations), {"A": 15.0})

    def test_write_statistics_is_sorted_and_formatted(self):
        observations = {
            "Zulu": [(date(2024, 1, 1), 2.0)],
            "Alpha": [(date(2024, 1, 1), 1.25), (date(2024, 1, 2), 2.0)],
        }
        output_filename = self.make_csv("")

        write_statistics(output_filename, observations)

        with open(output_filename, "r", newline="", encoding="utf-8") as input_file:
            rows = list(csv.reader(input_file))

        self.assertEqual(rows, [
            ["station", "minimum", "maximum", "mean"],
            ["Alpha", "1.2", "2.0", "1.6"],
            ["Zulu", "2.0", "2.0", "2.0"],
        ])


if __name__ == "__main__":
    unittest.main()