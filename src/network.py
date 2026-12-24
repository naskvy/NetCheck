import socket, requests, json
from pathlib import Path

def get_local_ip():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        sock.connect(("8.8.8.8", 80))
        local_ip = sock.getsockname()[0]
        return local_ip

    except OSError:
        return None

    finally:
        sock.close()
def check_dns(domain):
    try:
        ip = socket.gethostbyname(domain)
        return ip

    except socket.gaierror:
        return None
def check_tcp_port(host, port, timeout=3):
	sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
	sock.settimeout(timeout)
	try: 
		sock.connect((host, port))
		return True
	except (OSError, socket.timeout):
		return False
	finally:
		sock.close()
def check_http(url, timeout=5):
	try:
		response = requests.get(url, timeout=timeout)
		return response.status_code
	except requests.RequestException:
		return None
def run_diagnostics(domain="google.com", host="google.com",
                    port=443, url="https://google.com"):

    report = {
        "local_IP": get_local_ip(),
        "DNS": check_dns(domain),
        "TCP_Port": check_tcp_port(host, port),
        "HTTP": check_http(url)
    }

    report["status"] = evaluate_status(report)

    return report
def save_report(report, filename="reports/report.json"):
	path = Path(filename)
	path.parent.mkdir(parents=True, exist_ok=True)
	with open(path,"w",encoding="utf-8") as file:
		json.dump(report,file,indent=4,ensure_ascii=False)
def evaluate_status(report):
    results = {}

    results["local_IP"] = (
        "SUCCESS" if report["local_IP"] else "FAILED"
    )

    results["DNS"] = (
        "SUCCESS" if report["DNS"] else "FAILED"
    )

    results["TCP_Port"] = (
        "SUCCESS" if report["TCP_Port"] else "FAILED"
    )

    http_status = report["HTTP"]

    if http_status is None:
        results["HTTP"] = "FAILED"
    elif 200 <= http_status < 400:
        results["http"] = "SUCCESS"
    else:
        results["http"] = "WARNING"

    return results
