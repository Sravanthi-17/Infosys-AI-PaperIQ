import time
import json
import urllib.request


def wait_health(url, tries=30):
    for i in range(tries):
        try:
            r = urllib.request.urlopen(url, timeout=3)
            print("HEALTH:", r.read().decode())
            return True
        except Exception as e:
            print("health wait", i, str(e))
            time.sleep(1)
    return False


if __name__ == '__main__':
    base = "http://127.0.0.1:8000"
    ok = wait_health(base + "/health")
    if not ok:
        raise SystemExit("backend not reachable after retries")

    payload = {
        "text": (
            "This is a short test document to verify the analyze endpoint. "
            "It contains several sentences. The purpose is connectivity test."
        )
    }

    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(base + "/analyze", data=data, headers={'Content-Type': 'application/json'})
    try:
        resp = urllib.request.urlopen(req, timeout=10)
        body = resp.read().decode()
        print("ANALYZE RESPONSE (truncated):", body[:1000])
    except Exception as e:
        print("Analyze failed:", e)
        raise SystemExit(1)

    print("Smoke tests passed")
