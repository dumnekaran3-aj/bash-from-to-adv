import requests

response = requests.get(
    "https://services.nvd.nist.gov/rest/json/cves/2.0",
    params={"keywordSearch": "express 4.18"},
    timeout=15


)

data = response.json()
vulnerabilities = data["vulnerabilities"]
print(f"Total results: {len(vulnerabilities)}")

print(response.status_code)
