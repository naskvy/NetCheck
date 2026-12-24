NetCheck

NetCheck is a Python-based network diagnostics tool designed to check network connectivity and identify common connection issues.

Features

* Local IPv4 address detection
* DNS resolution
* TCP port connectivity checks
* HTTP/HTTPS availability checks
* Network status evaluation (SUCCESS, WARNING, FAILED)
* JSON diagnostic reports
* Command-line arguments validation
* Automated tests using pytest and mock

Project Structure

NetCheck/
├── src/
│   ├── __init__.py
│   └── network.py
├── tests/
│   └── test_network.py
├── reports/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore

Installation

Clone the repository:

git clone https://github.com/naskvy/NetCheck.git
cd NetCheck

Create a virtual environment:

python3 -m venv .venv
source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Usage

Run all network diagnostics:

python main.py

Check a specific domain:

python main.py --domain github.com

Check a TCP port:

python main.py --host github.com --port 22

Check an HTTP/HTTPS URL:

python main.py --url https://github.com

View available arguments:

python main.py --help

Diagnostic Reports

NetCheck generates a JSON report at:

reports/report.json

The report contains diagnostic results and their statuses.

Testing

Run automated tests:

python -m pytest -v

The project uses pytest and mock testing to verify network functions and error handling.

Technologies

* Python 3
* Socket
* Requests
* Argparse
* JSON
* Pytest
* Git

Project Goals

This project was created as a practical learning project focused on Python networking, Linux administration, automated testing, and DevOps fundamentals.

⸻

Author: naskvy
