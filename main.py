from src.network import run_diagnostics, save_report
import argparse
from urllib.parse import urlparse

def valid_url(value):
    parsed = urlparse(value)

    if parsed.scheme not in ("http", "https"):
        raise argparse.ArgumentTypeError(
            "URL must use http:// or https://"
        )

    if not parsed.hostname:
        raise argparse.ArgumentTypeError(
            "Invalid URL: hostname is missing"
        )

    return value
def valid_port(value):
    port = int(value)

    if not 1 <= port <= 65535:
        raise argparse.ArgumentTypeError(
            "Port must be between 1 and 65535"
        )

    return port
def parse_arguments():
    parser = argparse.ArgumentParser(
        description="NetCheck - Network Diagnostics Tool"
    )

    parser.add_argument(
        "--domain",
        default="google.com",
        help="Domain for DNS check"
    )

    parser.add_argument(
        "--host",
        default="google.com",
        help="Host for TCP check"
    )

    parser.add_argument(
        "--port",
        type=valid_port,
        default=443,
        help="TCP port to check (1-65535)"
    )

    parser.add_argument(
        "--url",
	type=valid_url,
        default="https://google.com",
        help="URL for HTTP check"
    )

    return parser.parse_args()
def main():
    args = parse_arguments()

    print("=" * 40)
    print("          NetCheck")
    print("      Network Diagnostics")
    print("=" * 40)

    print("\n[INFO] Starting diagnostics...\n")

    report = run_diagnostics(
        domain=args.domain,
        host=args.host,
        port=args.port,
        url=args.url
    )

    print("--- Diagnostic Results ---")

    for check, result in report.items():
        if check != "status":
            print(f"[RESULT] {check}: {result}")

    print("\n--- Network Status ---")

    for check, status in report["status"].items():
        print(f"[{status}] {check}")

    save_report(report)

    print("\n[INFO] Report saved to reports/report.json")
    print("[INFO] Diagnostics completed.")

if __name__ == "__main__":
    main()
