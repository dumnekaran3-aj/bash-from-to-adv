import requests
from concurrent.futures import ThreadPoolExecutor

def place_order(base, token, pid):
    headers = {"Authorization": f"Bearer {token}"}
    res = requests.post(
        f"{base}/api/physical_product/order",
        headers=headers,
        json={"productId": pid}
    )
    return (res.status_code, res.json())


base = input("enter a url :: ")
buyer_token = input("enter buyer token :: ")
pid = input("enter product id :: ")

with ThreadPoolExecutor(max_workers=10) as ex:
    futures = [ex.submit(place_order, base, buyer_token, pid) for _ in range(10)]
    results = [f.result() for f in futures]


for status, data in results:
    print(status, data)
