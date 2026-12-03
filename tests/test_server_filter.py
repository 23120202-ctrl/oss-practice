import csv
import tempfile
import unittest
from pathlib import Path

from tools.server_filter import filter_servers


class TestServerFilter(unittest.TestCase):

    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(
            mode="w",
            newline="",
            encoding="utf-8",
            suffix=".csv",
            delete=False
        )

        writer = csv.DictWriter(
            self.temp_file,
            fieldnames=["name", "status", "region"]
        )
        writer.writeheader()

        writer.writerows([
            {"name": "web-01", "status": "online", "region": "Asia"},
            {"name": "db-01", "status": "offline", "region": "Asia"},
            {"name": "app-01", "status": "online", "region": "Europe"},
            {"name": "vpn-01", "status": "online", "region": "Asia"},
        ])

        self.temp_file.close()

    def tearDown(self):
        Path(self.temp_file.name).unlink()

    def test_only_online_asia_servers(self):
        result = filter_servers(self.temp_file.name)

        names = [server["name"] for server in result]

        self.assertEqual(names, ["web-01", "vpn-01"])

    def test_all_results_are_online_and_asia(self):
        result = filter_servers(self.temp_file.name)

        for server in result:
            self.assertEqual(server["status"], "online")
            self.assertEqual(server["region"], "Asia")

    def test_empty_result(self):
        with tempfile.NamedTemporaryFile(
            mode="w",
            newline="",
            encoding="utf-8",
            suffix=".csv",
            delete=False
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["name", "status", "region"]
            )
            writer.writeheader()
            writer.writerow({
                "name": "db-01",
                "status": "offline",
                "region": "Asia"
            })
            empty_file = file.name

        try:
            result = filter_servers(empty_file)
            self.assertEqual(result, [])
        finally:
            Path(empty_file).unlink()


if __name__ == "__main__":
    unittest.main()