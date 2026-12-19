

import requests
from concurrent.futures import ThreadPoolExecutor

base = input("inter a url with endpoint ::")
email = input("inter a email :: ")
worker = int(input("how much worker thread ::; "))
def resend_otp(base,email,worker):

    res = requests.post(
          f"{base}",
          json={"email":email}
          )

    status = res.status_code
    body = res.text

    print(status,body)
    
result = resend_otp(base,email,worker)

with ThreadPoolExecutor(max_workers=worker) as ex:

    futures = [ex.submit(resend_otp, base, email) for _ in range(worker)]
    results = [f.result() for f in futures]

    for R in results:

        if R == 200:

           print(f"status is {status}\n result is {R}")
       
