


import requests

def rate_limit():
    target = input("Enter a target :: ")
    statusbox = []
    rate_limit = False

    for rate in range(1, 101):
        try:
            with open("sample.jpg", "rb") as img:
                 req = requests.post(
                 target,
                 files={"image": ("sample.jpg", img, "image/jpeg")},
                    timeout=10
                  )


            status = res.status_code
            body = res.text
            print(body)
            statusbox.append(status)

            print(f"Request {rate} | Status: {status}")

            if status == 429:
                rate_limit = True
                print("Rate limit detected!")
                break

        except requests.RequestException as e:
            print(f"Request error: {e}")
            break

    if rate_limit:
        print("Site has rate limiting enabled.")
    else:
        print("No 429 response received during the test.")

if __name__ == "__main__":
    rate_limit()
