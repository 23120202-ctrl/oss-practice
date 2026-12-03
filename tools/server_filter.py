import csv
import argparse


def filter_servers(csv_path):
    """Return only online servers located in Asia."""

    with open(csv_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required_columns = {"name", "status", "region"}
        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("CSV must contain name, status, and region columns")

        servers = [
            server for server in reader
            if server["status"].strip().lower() == "online"
            and server["region"].strip().lower() == "asia"
        ]

    return servers


def main():
    parser = argparse.ArgumentParser(
        description="Filter online servers located in Asia."
    )
    parser.add_argument("csv_path", help="Path to the server CSV file")
    args = parser.parse_args()

    servers = filter_servers(args.csv_path)

    print("\nOnline Servers in Asia")
    print("-" * 50)

    if not servers:
        print("No matching servers found.")
        return

    for server in servers:
        print(
            f"{server['name']} | "
            f"Status: {server['status']} | "
            f"Region: {server['region']}"
        )

    print("-" * 50)
    print(f"Total matching servers: {len(servers)}")


if __name__ == "__main__":
    main()