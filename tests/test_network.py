from src.network import get_local_ip
from src.network import check_dns
from src.network import check_http
from src.network import check_tcp_port
from src.network import run_diagnostics, save_report
from src.network import evaluate_status
from unittest.mock import patch, MagicMock
import ipaddress, socket, requests

def test_get_local_ip():
    ip = get_local_ip()

    assert ip is not None
    assert isinstance(ip, str)

    parsed_ip = ipaddress.ip_address(ip)

    assert parsed_ip.version == 4
def test_check_dns():
    ip = check_dns("google.com")

    assert ip is not None
    assert isinstance(ip, str)

def test_check_dns_invalid_domain():
    ip = check_dns("this-domain-does-not-exist-12345.com")

    assert ip is None

def test_check_tcp_port():
    result = check_tcp_port("google.com", 443)

    assert result is True
def test_get_local_ip_mock():
    mock_socket = MagicMock()

    mock_socket.getsockname.return_value = ("192.168.1.100", 12345)

    with patch("src.network.socket.socket", return_value=mock_socket):
        ip = get_local_ip()

    assert ip == "192.168.1.100"
    mock_socket.connect.assert_called_once_with(("8.8.8.8", 80))
    mock_socket.close.assert_called_once()
def test_check_dns_mock_error():
    with patch(
        "src.network.socket.gethostbyname",
        side_effect=socket.gaierror
    ):
        ip = check_dns("invalid.example")

    assert ip is None

def test_check_tcp_port_mock_error():
    mock_socket = MagicMock()
    mock_socket.connect.side_effect = OSError

    with patch(
        "src.network.socket.socket",
        return_value=mock_socket
    ):
        result = check_tcp_port("127.0.0.1", 9999)

    assert result is False
    mock_socket.close.assert_called_once()
def test_check_http_mock():
    mock_response = MagicMock()
    mock_response.status_code = 200

    with patch(
        "src.network.requests.get",
        return_value=mock_response
    ) as mock_get:

        status = check_http("https://example.com")

    assert status == 200
    mock_get.assert_called_once_with(
        "https://example.com",
        timeout=5
    )

def test_check_http_mock_error():
    with patch(
        "src.network.requests.get",
        side_effect=requests.RequestException
    ):
        status = check_http("https://example.com")

    assert status is None
def test_run_diagnostics_mock():
    with patch("src.network.get_local_ip", return_value="192.168.1.100"), \
         patch("src.network.check_dns", return_value="8.8.8.8"), \
         patch("src.network.check_tcp_port", return_value=True), \
         patch("src.network.check_http", return_value=200):

        report = run_diagnostics()

    assert report["local_IP"] == "192.168.1.100"
    assert report["DNS"] == "8.8.8.8"
    assert report["TCP_Port"] is True
    assert report["HTTP"] == 200
def test_save_report(tmp_path):
    import json

    report = {
        "local_IP": "192.168.1.100",
        "DNS": "8.8.8.8",
        "TCP_Port": True,
        "HTTP": 200
    }

    filename = tmp_path / "report.json"

    save_report(report, filename)

    with open(filename, encoding="utf-8") as file:
        saved_report = json.load(file)

    assert saved_report == report
def test_evaluate_status_success():
    report = {
        "local_IP": "192.168.1.100",
        "DNS": "8.8.8.8",
        "TCP_Port": True,
        "HTTP": 200
    }

    status = evaluate_status(report)

    assert all(value == "SUCCESS" for value in status.values())

def test_evaluate_status_failure():
    report = {
        "local_IP": None,
        "DNS": None,
        "TCP_Port": False,
        "HTTP": None
    }

    status = evaluate_status(report)

    assert all(value == "FAILED" for value in status.values())

def test_evaluate_status_http_warning():
    report = {
        "local_IP": "192.168.1.100",
        "DNS": "8.8.8.8",
        "TCP_Port": True,
        "HTTP": 503
    }

    status = evaluate_status(report)

    assert status["http"] == "WARNING"
